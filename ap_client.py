#!/usr/bin/env python3
"""Archipelago client for Blinx (xemu), modelled on apClient.js.

Needs:  pip install websockets

Usage:
    python3 ap_client.py --server host[:port] --name SLOT --game GAME \\
        --mask-addr 0x1d7b40 --collect-addr 0x1d7b80 \\
        --location-format "{level} Collectible {n}" [--password P] [--death-link]

What it does:
  * Connects like apClient.js (wss first, falls back to ws, remembers which worked).
  * Level items: any received item whose name contains "W-S" (for example "Level 1-1")
    unlocks that level. The unlock mask written by install_level_select_gate.py is kept
    in sync with the items received so far (it is rewritten if the game reverts it, for
    example after loading a savestate).
  * Location checks: the bit array written by install_collect_tracker.py is polled; each
    newly set bit (level * 4 + collectible index) becomes a location check, named with
    --location-format ({level} = "1-1", {n} = 1..4).
  * State (last received item, sent checks, wss preference) is saved to --state-file.

Not wired to the game yet: DeathLink effects, goal completion, boss rush and any item
that isn't a level item (a warning is printed for those).
"""

import argparse
import asyncio
import json
import os
import re
import sys
import time
import uuid

import websockets

sys.path.insert(0, ".")
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "./lib")))
from fastmem import FastMemWriter # noqa: E402

COLORS: dict[str, int] = {"red": 31, "green": 32, "yellow": 33, "blue": 34, "magenta": 35, "cyan": 36}

# Level ids as the game numbers them (world-stage -> id)
WORLD_BASE = {1: 0, 2: 4, 3: 8, 4: 16, 5: 12, 6: 20, 7: 28, 8: 32}
LEVEL_IDS = {f"{w}-{s}": base + s - 1 for w, base in WORLD_BASE.items() for s in range(1, 5)}
LEVEL_LABELS = {level_id: label for label, level_id in LEVEL_IDS.items()}
LEVEL_ITEM_RE = re.compile(r"level:([1-8])-([1-4])")
LEVEL_COUNT = 36
COLLECT_ARRAY_BYTES = 24


class ADDR:
  retryHolderCount = 0x9E370D
  timeHolderCount = 0x9E3712
  trashMaxHoldCount = 0x9E3710


def paint(text, color):
  return f"\033[{COLORS[color]}m{text}\033[0m"


def ap_log(message):
  print(f"{paint('[ARCHIPELAGO]', 'blue')} {message}", flush=True)


def ap_warn(message):
  print(f"{paint('[ARCHIPELAGO]', 'blue')} {paint('[WARNING]', 'yellow')} {message}", flush=True)


def ap_error(message):
  print(f"{paint('[ARCHIPELAGO]', 'blue')} {paint('[ERROR]', 'red')} {message}", flush=True)


def load_state(path):
  if not os.path.exists(path):
    return {"seed": None, "last_received_item": 0, "sent_bits": [], "use_wss": True}

  with open(path) as f:
    state = json.load(f)

  state.setdefault("seed", None)
  state.setdefault("last_received_item", 0)
  state.setdefault("sent_bits", [])
  state.setdefault("use_wss", True)
  return state


def save_state(path, state):
  tmp = f"{path}.tmp"
  with open(tmp, "w") as f:
    json.dump(state, f)

  os.replace(tmp, path)


class ArchipelagoClient:
  def __init__(self, host, port, game, name, password, death_link, state_path):
    self.host = host
    self.port = port
    self.game = game
    self.name = name
    self.password = password
    self.death_link = death_link
    self.state_path = state_path
    self.state = load_state(state_path)

    self.ws = None
    self.is_authenticated = False
    self.items_synced = False
    self.goal_complete_sent = False
    self.team = None
    self.slot = None
    self.missing_locations = []
    self.checked_locations = set()
    self.slot_info = {}
    self.players = []
    self.slot_data = {}
    self.item_id_to_name = {} # game -> {id: name}
    self.location_id_to_name = {} # game -> {id: name}
    self.location_name_to_id = {} # game -> {name: id}
    self.received_items = {} # index -> (item name, NetworkItem)
    self.scouted_items = {}
    self.hints = []
    self.last_death_link_time = None

    self.on_connected = []
    self.on_received_items = []
    self.on_room_update = []
    self.on_new_item = [] #  called with (index, name, item) once per newly received item
    self.on_death_link = [] # called with (source, cause)

  def url(self, scheme):
    return f"{scheme}://{self.host}{f':{self.port}' if self.port else ''}"

  def save(self):
    save_state(self.state_path, self.state)

  async def run(self):
    while True:
      try:
        await self.session()

      except (OSError, websockets.exceptions.WebSocketException) as err:
        ap_warn(f"Disconnected from Archipelago server: {err}")

      await asyncio.sleep(3)


  async def session(self):
    schemes = ["wss", "ws"] if self.state["use_wss"] else ["ws", "wss"]
    last_error = None
    for scheme in schemes:
      url = self.url(scheme)
      connected = False
      try:
        async with websockets.connect(url) as ws:
          connected = True
          self.ws = ws
          self.state["use_wss"] = scheme == "wss"
          self.save()
          ap_log(f"WebSocket connection established ({scheme}). Awaiting {paint('RoomInfo', 'green')} from server...")
          async for raw in ws:
            for packet in json.loads(raw):
              await self.handle_packet(packet)



        return

      except (OSError, websockets.exceptions.WebSocketException) as err:
        if connected:
          raise

        last_error = err
        ap_warn(f"{url} connection failed: {err}")

      finally:
        self.ws = None
        self.is_authenticated = False
        self.items_synced = False


    raise ConnectionError(f"Could not connect over wss or ws: {last_error}")

  async def send_packets(self, packets):
    if self.ws is None:
      ap_error("Cannot send packet; WebSocket connection is closed.")
      return

    await self.ws.send(json.dumps(packets))

  async def handle_packet(self, packet):
    handlers = {
      "RoomInfo": self.on_room_info,
      "Connected": self.on_connected_packet,
      "DataPackage": self.on_data_package,
      "ConnectionRefused": self.on_connection_refused,
      "ReceivedItems": self.on_received_items_packet,
      "PrintJSON": self.on_print_json,
      "RoomUpdate": self.on_room_update_packet,
      "LocationInfo": self.on_location_info,
      "Bounced": self.on_bounced,
      "Retrieved": self.on_retrieved,
      "SetReply": self.on_set_reply,
      "InvalidPacket": self.on_invalid_packet,
    }
    handler = handlers.get(packet["cmd"])
    if handler is None:
      ap_log(f"Received unhandled protocol command: {packet['cmd']}")
      return

    await handler(packet)

  async def on_room_info(self, packet):
    seed = packet["seed_name"]
    if self.state["seed"] not in (None, seed):
      ap_warn("seed changed since the saved state; resetting received-item and sent-check history")
      self.state["last_received_item"] = 0
      self.state["sent_bits"] = []

    self.state["seed"] = seed
    self.save()
    ap_log(f"RoomInfo received. Multiworld Seed: {paint(seed, 'green')}")

    connect_payload = {
      "cmd": "Connect",
      "password": self.password,
      "game": self.game,
      "name": self.name,
      "uuid": uuid.uuid4().hex,
      "version": {"major": 0, "minor": 6, "build": 8, "class": "Version"},
      "items_handling": 7,
      "tags": ["DeathLink"] if self.death_link else [],
      "slot_data": True,
    }
    ap_log("Authenticating with server...")
    await self.send_packets([{"cmd": "GetDataPackage", "games": packet["games"]}, connect_payload])

  async def on_data_package(self, packet):
    for game, game_data in packet["data"]["games"].items():
      self.item_id_to_name[game] = {int(i): n for n, i in game_data["item_name_to_id"].items()}
      self.location_id_to_name[game] = {int(i): n for n, i in game_data["location_name_to_id"].items()}
      self.location_name_to_id[game] = dict(game_data["location_name_to_id"])

    ap_log(f"Received DataPackage for games: {', '.join(paint(g, 'green') for g in packet['data']['games'])}")

  def get_item_name(self, item_id, sending_slot):
    game = (self.slot_info.get(str(sending_slot)) or {}).get("game")
    name = game and self.item_id_to_name.get(game, {}).get(int(item_id))
    return name or f"Unknown Item {game} - ({item_id})"

  async def on_connected_packet(self, packet):
    ap_log(f"{paint('Successfully connected!', 'green')} Team: {packet['team']}, Slot ID: {packet['slot']}")
    self.is_authenticated = True
    self.team = packet["team"]
    self.slot = packet["slot"]
    self.missing_locations = list(packet["missing_locations"])
    self.checked_locations = set(packet["checked_locations"])
    self.slot_info = packet["slot_info"]
    self.players = packet["players"]
    self.slot_data = packet.get("slot_data") or {}
    for callback in self.on_connected:
      callback()

    await self.send_status_update(10) # CLIENT_READY
    await self.request_hints()

  async def on_connection_refused(self, packet):
    raise RuntimeError(f"Authentication rejected by server. Errors: {packet.get('errors')}")

  async def on_invalid_packet(self, packet):
    ap_error(f"Archipelago Server rejected payload: {packet.get('type')} {packet.get('text')} ({packet.get('original_cmd')})")

  def player_alias(self, slot):
    for player in self.players:
      if str(player["slot"]) == str(slot):
        return player.get("alias") or player.get("name")


    return f"Player {slot}"

  async def on_received_items_packet(self, packet):
    start = packet["index"]
    old_count = 0
    for offset, item in enumerate(packet["items"]):
      index = start + offset
      name = self.get_item_name(item["item"], self.slot)
      self.received_items[index] = (name, item)
      if index < self.state["last_received_item"]:
        old_count += 1
        continue

      if index != self.state["last_received_item"]:
        ap_warn(f"something went wrong with sending items! expected index {self.state['last_received_item']}, got {index}")

      ap_log(f"{paint('[Item Received]', 'magenta')} {paint(name, 'green')} - sent by {paint(self.player_alias(item['player']), 'blue')} (index {index})")
      for callback in self.on_new_item:
        callback(index, name, item)

      self.state["last_received_item"] = index + 1

    if old_count:
      ap_log(f"{old_count} previously received item(s) re-synced")

    self.save()
    self.items_synced = True
    for callback in self.on_received_items:
      callback()


  async def on_room_update_packet(self, packet):
    for location in packet.get("checked_locations", []):
      self.checked_locations.add(location)
      if location in self.missing_locations:
        self.missing_locations.remove(location)


    for callback in self.on_room_update:
      callback()


  def format_part(self, part):
    kind = part.get("type")
    text = part.get("text", "")
    if kind == "player_id":
      return paint(self.player_alias(text), "magenta")

    if kind == "item_id":
      game = (self.slot_info.get(str(part.get("player"))) or {}).get("game")
      name = self.item_id_to_name.get(game, {}).get(int(text), f"Item #{text}")
      flags = part.get("flags", 0)
      color = "red" if flags & 4 else "magenta" if flags & 1 else "blue" if flags & 2 else "cyan"
      return paint(name, color)

    if kind == "location_id":
      game = (self.slot_info.get(str(part.get("player"))) or {}).get("game")
      return paint(self.location_id_to_name.get(game, {}).get(int(text), f"Location #{text}"), "green")

    if kind in ("player_name", "entrance_name"):
      return paint(text, "yellow")

    return text

  async def on_print_json(self, packet):
    ap_log("".join(self.format_part(part) for part in packet["data"]))

  async def send_location_checks(self, location_ids):
    if not self.is_authenticated:
      ap_error("Cannot send checks yet. Waiting for server authentication handshake to complete.")
      return

    await self.send_packets([{"cmd": "LocationChecks", "locations": list(location_ids)}])
    self.checked_locations.update(location_ids)

  async def send_location_scouts(self, location_ids, create_as_hint=1):
    if not self.is_authenticated:
      ap_error("Cannot scout locations yet. Waiting for authentication.")
      return

    await self.send_packets([{"cmd": "LocationScouts", "locations": list(location_ids), "create_as_hint": create_as_hint}])

  async def on_location_info(self, packet):
    my_game = (self.slot_info.get(str(self.slot)) or {}).get("game")
    for entry in packet.get("locations", []):
      location_name = self.location_id_to_name.get(my_game, {}).get(entry["location"], f"Unknown Location ({entry['location']})")
      self.scouted_items[entry["location"]] = {
        "itemName": self.get_item_name(entry["item"], entry["player"]),
        "itemPlayer": entry["player"],
        "locationName": location_name,
        "flags": entry["flags"],
      }


  async def send_status_update(self, status):
    if not self.is_authenticated:
      ap_error("Cannot send status update yet. Waiting for server authentication handshake to complete.")
      return

    if status == 30:
      if self.goal_complete_sent:
        return

      self.goal_complete_sent = True

    await self.send_packets([{"cmd": "StatusUpdate", "status": status}])

  async def request_item_hint(self, search):
    if not self.is_authenticated:
      ap_error("Cannot request hint yet. Waiting for authentication.")
      return

    await self.send_packets([{"cmd": "Say", "text": f"!hint {search}"}])

  async def request_hints(self):
    key = f"_read_hints_{self.team}_{self.slot}"
    await self.send_packets([{"cmd": "Get", "keys": [key]}, {"cmd": "SetNotify", "keys": [key]}])

  async def on_retrieved(self, packet):
    key = f"_read_hints_{self.team}_{self.slot}"
    if key in packet.get("keys", {}):
      self.hints = packet["keys"][key] or []


  async def on_set_reply(self, packet):
    if packet.get("key") == f"_read_hints_{self.team}_{self.slot}":
      self.hints = packet.get("value") or []


  async def send_death_link(self, cause):
    if not self.death_link:
      return

    await self.send_packets([{"cmd": "Bounce", "tags": ["DeathLink"], "data": {"time": time.time(), "cause": cause, "source": self.name}}])

  async def on_bounced(self, packet):
    if "DeathLink" not in packet.get("tags", []) or not self.death_link:
      return

    data = packet.get("data") or {}
    if self.last_death_link_time == data.get("time"):
      return

    self.last_death_link_time = data.get("time")
    source = data.get("source")
    cause = data.get("cause")
    ap_log(f"{paint('[DeathLink]', 'red')} {cause or f'{source} died mysteriously'}")
    if source == self.name:
      return

    for callback in self.on_death_link:
      callback(source, cause)



class BlinxGlue:
  """Connects the AP client to the game's RAM (unlock mask, collect-tracker array)."""

  def __init__(self, client, mask_addr, collect_addr, poll_seconds):
    self.client = client
    self.mask_addr = mask_addr
    self.collect_addr = collect_addr
    self.poll_seconds = poll_seconds
    self.retryHolderCount = 0
    self.timeHolderCount = 0
    self.mem: FastMemWriter = None
    self.sent_playing = False
    self.announced_levels = set()
    self.warned_bits = set()
    self.last_game_warning = 0.0
    client.on_new_item.append(self.new_item)
    client.on_death_link.append(self.death_link)

  def new_item(self, index, name, item):
    match name:
      case "filler:nothing":
        return

      case "move:fdm":
        start_mouse_hook_fast.fdm = True
        return

      case "sweeper:flame":
        print("TODO can now use sweeper 08")
        return

      case "sweeper:t3":
        print("TODO can now use sweeper 05/06")
        return

      case "sweeper:t2":
        print("TODO can now use sweeper 01/02/03/?04?")
        return

      case "sweeper:water":
        print("TODO can now use sweeper 09")
        return

      case "sweeper:sand":
        print("TODO can now use sweeper 0a")
        return

      case "upg:retryHolder":
        self.retryHolderCount += 1
        self.mem.write(ADDR.retryHolderCount, (3 + self.retryHolderCount).to_bytes(2, byteorder="little"))
        return

      case "upg:timeHolder":
        self.timeHolderCount += 1
        self.mem.write(ADDR.timeHolderCount, (3 + self.timeHolderCount).to_bytes(2, byteorder="little"))
        return

      case "upg:moreTrash":
        self.mem.write(ADDR.trashMaxHoldCount, (10).to_bytes(2, byteorder="little"))
        return


    if not LEVEL_ITEM_RE.search(name):
      ap_warn(f"no game effect implemented for item {name!r}")


  def death_link(self, source, cause):
    ap_warn(f"DeathLink from {source} received, but killing the player isn't wired to the game yet")

  def unlocked_levels(self):
    levels = set()
    for name, _ in self.client.received_items.values():
      match = LEVEL_ITEM_RE.search(name)
      if match:
        levels.add(LEVEL_IDS[f"{match.group(1)}-{match.group(2)}"])


    return levels

  def ensure_game(self):
    if self.mem is not None:
      return self.mem

    try:
      self.mem = FastMemWriter()
      self.mem.write(ADDR.retryHolderCount, (3).to_bytes(2, byteorder="little"))
      self.mem.write(ADDR.timeHolderCount, (3).to_bytes(2, byteorder="little"))
      self.mem.write(ADDR.trashMaxHoldCount, (5).to_bytes(2, byteorder="little"))
      print(self.unlocked_levels())

    except Exception as err:
      if time.time() - self.last_game_warning > 10:
        ap_warn(f"cannot attach to xemu yet: {err}")
        self.last_game_warning = time.time()


    return self.mem

  def close_game(self):
    if self.mem is not None:
      self.mem.close()

    self.mem = None

  async def run(self):
    while True:
      await self.poll()
      await asyncio.sleep(self.poll_seconds)


  async def poll(self):
    mem = self.ensure_game()
    if mem is None:
      return

    try:
      current_mask = int.from_bytes(mem.read(self.mask_addr, 8), "little")
      collected = mem.read(self.collect_addr, COLLECT_ARRAY_BYTES)

    except Exception as err:
      ap_warn(f"game memory read failed ({err}); will reattach")
      self.close_game()
      return

    client = self.client
    if client.is_authenticated and not self.sent_playing:
      await client.send_status_update(20) # CLIENT_PLAYING
      self.sent_playing = True

    if not client.is_authenticated:
      self.sent_playing = False
      return

    if client.items_synced:
      levels = self.unlocked_levels()
      print(levels)
      desired = sum(1 << level_id for level_id in levels)
      if current_mask != desired:
        mem.write_verified(self.mask_addr, desired.to_bytes(8, "little"), "unlock mask")

      for level_id in sorted(levels - self.announced_levels):
        ap_log(f"Level unlocked: {paint(LEVEL_LABELS.get(level_id, str(level_id)), 'green')}")

      self.announced_levels |= levels

    await self.send_new_checks(collected)

  async def send_new_checks(self, collected):
    client = self.client
    game_locations = client.location_name_to_id.get(client.game)
    if not game_locations:
      return

    sent = set(client.state["sent_bits"])
    batch = []
    new_bits = []
    for bit in range(LEVEL_COUNT * 4):
      if not collected[bit >> 3] >> (bit & 7) & 1 or bit in sent:
        continue

      label = LEVEL_LABELS.get(bit // 4)
      name = f"{label} - cat:{(['gold', 'silver', 'red', 'blue'][bit % 4])}"
      print(name, bit, label)
      location_id = game_locations.get(name)
      if location_id is None:
        if bit not in self.warned_bits:
          ap_warn(f"no location named {name!r} in the data package (bit {bit});")
          self.warned_bits.add(bit)

        continue

      new_bits.append(bit)
      if location_id not in client.checked_locations:
        batch.append(location_id)
        ap_log(f"Collected {paint(name, 'green')}")


    if batch:
      await client.send_location_checks(batch)

    if new_bits:
      client.state["sent_bits"] = sorted(sent | set(new_bits))
      client.save()



def parse_server(text):
  text = re.sub(r"^wss?://", "", text)
  host, _, port = text.rpartition(":")
  if host and port.isdigit():
    return host, port

  return text, ""


import start_mouse_hook_fast


async def main_async(args):

  start_mouse_hook_fast.clientConnected = True
  start_mouse_hook_fast.fdm = False
  host, port = parse_server(args.server)
  state_path = args.state_file or f"ap_state_{args.name}.json"
  client = ArchipelagoClient(host, port, args.game, args.name, args.password, args.death_link, state_path)
  glue = BlinxGlue(client, int(args.mask_addr, 0), int(args.collect_addr, 0), args.poll)

  # Do not include sys.argv[0] here since parse_args(args=...) parses every item in the list directly
  mouse_hook_args = [args.pitch_addr, args.yaw_addr, f"--sensitivity={args.sensitivity}", f"--rate={args.rate}"]
  if args.invert_y:
    mouse_hook_args.append("--invert-y")

  mouse_task = asyncio.to_thread(start_mouse_hook_fast.main, mouse_hook_args)

  await asyncio.gather(client.run(), glue.run(), mouse_task)


def main():
  parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
  parser.add_argument("--server", required=True, help="host or host:port")
  parser.add_argument("--name", required=True, help="slot name")
  parser.add_argument("--game", required=True, help="the game name in the apworld")
  parser.add_argument("--password", default="")
  parser.add_argument("--mask-addr", required=True, help="unlock mask address (install_level_select_gate.py cave)")
  parser.add_argument("--collect-addr", required=True, help="collect bit array address (install_collect_tracker.py cave)")
  parser.add_argument("--death-link", action="store_true")
  parser.add_argument("--state-file", default="")
  parser.add_argument("--poll", type=float, default=0.25, help="seconds between game memory polls")

  # Add these missing arguments so ap_client.py doesn't throw unrecognized arguments error:
  parser.add_argument("pitch_addr", help="hex address of pitch_value scratch float")
  parser.add_argument("yaw_addr", help="hex address of yaw_value scratch float")
  parser.add_argument("--sensitivity", type=float, default=0.003, help="radians per raw mouse-delta unit")
  parser.add_argument("--rate", type=float, default=120.0, help="max write flush rate in Hz")
  parser.add_argument("--invert-y", action="store_true")

  args = parser.parse_args()
  try:
    asyncio.run(main_async(args))

  except KeyboardInterrupt:
    print("\nStopped.")
    os._exit(0)


if __name__ == "__main__":
  main()

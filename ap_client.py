#!/usr/bin/env python3
"""Archipelago client for Blinx (xemu), modelled on apClient.js.

Needs:  pip install websockets

Usage:
    python3 ap_client.py --server host[:port] --name SLOT --game GAME \\
        --mask-addr 0x1d7b40 --collect-addr 0x1d7b80 --shop-addr 0x1d7c1a \\
        PITCH_ADDR YAW_ADDR [--password P] [--death-link]

What it does:
  * Connects like apClient.js (wss first, falls back to ws, remembers which worked).
  * Level items ("level:W-S") unlock levels. The unlock mask written by
    install_level_select_gate.py starts at 0 (nothing unlocked, 1-1 included) when the
    client attaches to the game, and is then kept in sync with the items received.
  * Collectibles: the bit array from install_collect_tracker.py becomes
    "<level> - cat:<colour>" checks.
  * Levels beaten: a level's fastest time (record array at 0x9e4758) being non-zero sends the
    unlock location of the NEXT level ("menu - level:<next>"); "menu - level:1-1" is sent on
    connect because nothing unlocks it.
  * Shop purchases: events from install_shop_tracker.py become "<n>-shop - upg:..." and
    "<n>-shop - sweeper:..." checks. The shop number comes from [0x9e70fc] through
    SHOP_SCREENS below.
  * State (last received item, sent checks, wss preference) is saved to --state-file.

"""

type Packet = dict[str, Any]
from typing import Any, Literal, TypedDict, cast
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
ENABLE_BUTTON_ADDR = bytes.fromhex("752c")
DISABLE_BUTTON_ADDR = bytes.fromhex("eb2c")
ENABLE_TARGET_ADDR = bytes.fromhex("568b74")
# DISABLE_TARGET_ADDR = bytes.fromhex("33c0c3")
# TODO find real target, this is door
DISABLE_TARGET_ADDR = bytes.fromhex("568b74")

# Fastest-time records: one 0x2c-byte record per level id, the first dword is the fastest
# time (0 = not beaten). Level id 36 is "9-1".
BEST_TIME_STRIDE = 0x2C
BEST_TIME_COUNT = 37
LEVEL_ORDER = [f"{w}-{s}" for w in range(1, 9) for s in range(1, 5)] + ["9-1"]
BEATEN_IDS = {**LEVEL_IDS, "9-1": 36}

# Shop purchase events (install_shop_tracker.py): 16-bit words, low byte = kind, high byte = arg
SHOP_RING_WORDS = 16
SHOP_UPGRADES = {1: "upg:retryHolder", 2: "upg:timeHolder", 3: "upg:moreTrash"}
SHOP_SWEEPER_KIND = 0x10
# sweeper variant id (the event's arg) -> sweeper item name
SWEEPER_TYPES = {1: "t2", 2: "t2", 3: "t2", 4: "t2", 5: "t3", 6: "t3", 8: "flame", 9: "water", 0xA: "sand"}
# value of ADDR.LAST_MAP_SCREEN -> shop number. Fill in as you learn the values: the client prints
# the value it saw whenever a purchase happens on a screen that isn't listed here.
SHOP_SCREENS: dict[int, int] = {0: 1, 1: 2, 2: 3, 8: 8, 7: 7, 5: 6, 3: 5, 4: 4, 9: 9}


from typing import final


@final
class ADDR:
  SHOP_TRACKER_CAVE = 0x1D7C1A
  PITCH = 0x00141FB5
  YAW = 0x00141FB9
  PI = 0x00141FBD
  LEVEL_SELECT_GATE_CAVE = 0x1D7E78
  COLLECT_TRACKER_CAVE = 0x1D7B80
  DBJUMP_CAVE = 0x1D7CAA
  DBJUMP_FLAG = 0x1D7CAA
  TIME_CAVE = 0x1D7F34
  DEATHLINK_CAVE = 0x1D7FFC
  WRITE_DEATHLINK = 0x1D7FFC
  DETECT_DEATHLINK = 1933312
  CUTSCENE_GATE_CAVE = 0x1D80E6
  CRYSTAL_BLOCK_CAVE = 0x1D8118
  RETRY_HOLDER_COUNT = 0x9E370D
  TIME_HOLDER_COUNT = 0x9E3712
  TIME_CONTROL_COUNT = 0x009E373C
  TIME_CONTROL_ARR_START = 0x009E3728
  OUTFIT = 0x9E3714
  SWEEPER = 0x9E374C
  TRASH_HOLD_COUNT = 0x009E374D
  TRASH_MAX_HOLD_COUNT = 0x009E3710
  TIME_UNLOCKED_FLAG = 0x1D7F34
  TIME_CANDROP_FLAG = 0x1D8118
  LAST_MAP_SCREEN = 0x009E70FC
  GOLD_ADDR = 0x009E3740
  BUTTON_ADDR = 0xAFE5D
  LEVEL_UNLOCKED_ADDR = 0x009E4780
  LEVEL_IS_NEW_ADDR = 0x9E4764
  LEVEL_BEST_TIME_BASE = 0x9E4758
  IS_RESTARTING_LEVEL_WATCH_ADDR = 0x00509728
  IS_ENTERING_LEVEL_WATCH_ADDR = 0x0050987C
  SELECTED_LEVEL_ID = 0x9E70F0
  TARGET_ADDR = 0xB0E00


def levelNameToIndex(w: Literal[1] | Literal[2] | Literal[3] | Literal[4] | Literal[5] | Literal[6] | Literal[7] | Literal[8], l: Literal[1] | Literal[2] | Literal[3] | Literal[4], remap: bool) -> int:
  if remap:
    match w:
      case 1 | 2 | 3 | 6:
        return (w - 1) * 4 + (l - 1)

      case 5:
        return ((w - 1) - 1) * 4 + (l - 1)

      case 4 | 7 | 8 | 9:
        return ((w - 1) + 1) * 4 + (l - 1)



  return (w - 1) * 4 + (l - 1)


# for i in range(1, 10):
#   a = ["1-1", "1-2", "1-3", "1-4", "2-1", "2-2", "2-3", "2-4", "3-1", "3-2", "3-3", "3-4", "5-1", "5-2", "5-3", "5-4", "4-1", "4-2", "4-3", "4-4", "6-1", "6-2", "6-3", "6-4", "rush1", "rush2", "rush3", "rush4", "7-1", "7-2", "7-3", "7-4", "8-1", "8-2", "8-3", "8-4", "9-1"]
#   print(i)
#   id = levelNameToIndex(i, 1, remap=True)
#   print(id)
#   print(a[id])
#   print("\n\n")

# os._exit(0)


def paint(text: str, color: str):
  return f"\033[{COLORS[color]}m{text}\033[0m"


def ap_log(message: str):
  print(f"{paint('[ARCHIPELAGO]', 'blue')} {message}", flush=True)


def ap_warn(message: str):
  print(f"{paint('[ARCHIPELAGO]', 'blue')} {paint('[WARNING]', 'yellow')} {message}", flush=True)


def ap_error(message: str):
  print(f"{paint('[ARCHIPELAGO]', 'blue')} {paint('[ERROR]', 'red')} {message}", flush=True)


class State(TypedDict):
  seed: None | str
  last_received_item: int
  sent_bits: list[int]
  use_wss: bool


def load_state(path: str) -> State:
  if not os.path.exists(path):
    return {"seed": None, "last_received_item": 0, "sent_bits": [], "use_wss": True}

  with open(path) as f:
    state = cast(State, json.load(f))

  _ = state.setdefault("seed", None)
  _ = state.setdefault("last_received_item", 0)
  # NOTE must resend all items, they're not going to be saved in the game
  state["last_received_item"] = 0
  _ = state.setdefault("sent_bits", [])
  _ = state.setdefault("use_wss", True)
  return state


def save_state(path: str, state: State):
  tmp = f"{path}.tmp"
  with open(tmp, "w") as f:
    json.dump(state, f)

  os.replace(tmp, path)


@final
class ArchipelagoClient:
  def __init__(self, host: str, port: str, game: str, name: str, password: str | None, death_link: str, state_path: str):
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
    self.team: int | None = None
    self.slot: int | None = None
    self.missing_locations = []
    self.checked_locations: set[int] = set()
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

  def url(self, scheme: Literal["wss"] | Literal["ws"]):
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
    schemes: list[Literal["wss"] | Literal["ws"]] = ["wss", "ws"] if self.state["use_wss"] else ["ws", "wss"]
    last_error = None
    for scheme in schemes:
      url = self.url(scheme)
      connected = False
      try:
        # The DataPackage reply is larger than websockets' default 1 MiB frame limit.
        async with websockets.connect(url, max_size=None) as ws:
          connected = True
          self.ws: websockets.ClientConnection | None = ws
          self.state["use_wss"] = scheme == "wss"
          self.save()
          ap_log(f"WebSocket connection established ({scheme}). Awaiting {paint('RoomInfo', 'green')} from server...")
          async for raw in ws:
            for packet in json.loads(cast(str, raw)): # pyright: ignore[reportAny]
              await self.handle_packet(cast(Packet, packet))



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

  async def send_packets(self, packets: list[Packet]):
    if self.ws is None:
      ap_error("Cannot send packet; WebSocket connection is closed.")
      return

    await self.ws.send(json.dumps(packets))

  async def handle_packet(self, packet: Packet):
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

  async def on_room_info(self, packet: Packet):
    seed = cast(str, packet["seed_name"])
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

  async def on_data_package(self, packet: Packet):
    for game, game_data in packet["data"]["games"].items(): # pyright: ignore[reportAny]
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
    # print(self.slot_data)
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
    # TODO
    msg = "".join(self.format_part(part) for part in packet["data"])
    if "RESTART THE CLIENT NOW:" in msg:
      time.sleep(1)
      os._exit(0)

    ap_log(msg)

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

  async def on_retrieved(self, packet: Packet):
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



@final
class BlinxGlue:
  """Connects the AP client to the game's RAM (unlock mask, collect tracker, shop tracker, best times)."""

  def __init__(self, client, mask_addr, collect_addr, shop_addr, write_deathlink, detect_deathlink, poll_seconds):
    self.canUseButton = False
    self.client = client
    self.mask_addr = mask_addr
    self.collect_addr = collect_addr
    self.shop_addr = shop_addr
    self.write_deathlink = write_deathlink
    self.detect_deathlink = detect_deathlink
    self.poll_seconds = poll_seconds
    self.retryHolderCount = 0
    self.timeHolderCount = 0
    self.moveDbjump = 0
    self.targetUnlocked = 0
    self.moreTrash = False
    self.lastDeathVal = 999
    self.mem: FastMemWriter | None = None
    self.sent_playing = False
    self.announced_levels = set()
    self.infinite_gold: bool = True
    self.warned_bits = set()
    self.warned_names = set()
    self.shop_seen = None
    self.last_game_warning = 0.0
    client.on_new_item.append(self.new_item)
    client.on_connected.append(self.readOpts)
    client.on_received_items.append(self.resyncStats)
    client.on_death_link.append(self.death_link)

  def readOpts(self):
    inventory.allowSettingTimeControls = self.client.slot_data["specific_time_controls"]
    self.infinite_gold = self.client.slot_data["infinite_gold"]
    self.resyncStats()

  def resyncStats(self):
    self.ensure_game()
    if not self.mem:
      return

    levels: set[int] = self.unlocked_levels()
    self.mem.write(ADDR.RETRY_HOLDER_COUNT, (3 + self.retryHolderCount).to_bytes(2, byteorder="little"))
    self.mem.write(ADDR.TIME_HOLDER_COUNT, (3 + self.timeHolderCount).to_bytes(2, byteorder="little"))
    print(self.timeHolderCount, "self.timeHolderCount", self.mem.read(ADDR.TIME_HOLDER_COUNT, 1))
    self.mem.write(ADDR.TRASH_MAX_HOLD_COUNT, (10 if self.moreTrash else 5).to_bytes(2, byteorder="little"))
    self.mem.write(ADDR.DBJUMP_FLAG, (self.moveDbjump).to_bytes(2, byteorder="little"))
    c1 = self.mem.read(ADDR.BUTTON_ADDR, 2) != (ENABLE_BUTTON_ADDR if self.canUseButton else DISABLE_BUTTON_ADDR)
    c2 = self.mem.read(ADDR.TARGET_ADDR, 3) != (ENABLE_TARGET_ADDR if self.targetUnlocked else DISABLE_TARGET_ADDR)
    if c1 or c2 or True:
      # NOTE xemu is caching instructions so a normal mem.write doesn't work, this forces it to reload the instructions correctly
      import gdb_rsp

      sock = gdb_rsp.connect()
      if c1:
        gdb_rsp.write_memory(sock, ADDR.BUTTON_ADDR, ENABLE_BUTTON_ADDR if self.canUseButton else DISABLE_BUTTON_ADDR)

      if c2:
        gdb_rsp.write_memory(sock, ADDR.TARGET_ADDR, ENABLE_TARGET_ADDR if self.targetUnlocked else DISABLE_TARGET_ADDR)

      gdb_rsp.cmd_continue(sock)

    timeAvail = 0
    timeCanDrop = 0
    if inventory.TIME_UNLOCKED["02"]:
      timeAvail |= 0x02
      timeCanDrop |= 0x01

    if inventory.TIME_UNLOCKED["03"]:
      timeAvail |= 0x04
      timeCanDrop |= 0x20

    if inventory.TIME_UNLOCKED["04"]:
      timeAvail |= 0x08
      timeCanDrop |= 0x04

    if inventory.TIME_UNLOCKED["05"]:
      timeAvail |= 0x20
      timeCanDrop |= 0x10

    if inventory.TIME_UNLOCKED["06"]:
      timeAvail |= 0x40
      timeCanDrop |= 0x02

    # retry
    timeCanDrop |= 0x08
    inventory.reload()
    self.mem.write(ADDR.TIME_CANDROP_FLAG, timeCanDrop.to_bytes(2, byteorder="little"))
    self.mem.write(ADDR.TIME_UNLOCKED_FLAG, timeAvail.to_bytes(2, byteorder="little"))
    if self.infinite_gold:
      self.mem.write_float(ADDR.GOLD_ADDR, (99999))

    # Nothing is unlocked (1-1 included) until the level items arrive.
    self.mem.write(self.mask_addr, bytes(8))
    # unlock all levels
    for id in range(0, 35):
      addr = ADDR.LEVEL_UNLOCKED_ADDR + id * 0x2C
      print(addr)
      self.mem.write(addr, (1).to_bytes(2, byteorder="little"))

    # mark levels as new if the level is really unlocked
    for id in range(0, 35):
      addr = ADDR.LEVEL_IS_NEW_ADDR + id * 0x2C
      self.mem.write(addr, (0 if id in levels else 1).to_bytes(2, byteorder="little"))

    inventory.checkUpdate()

  def new_item(self, index, name, item):
    self.ensure_game()
    if not self.mem:
      return

    try:
      if name in ("level:2-shop", "level:3-shop", "level:4-shop", "level:5-shop", "level:6-shop", "level:7-shop", "level:8-shop"):
        inventory.TRASH_UNLOCKED["4d"] = True

      if name in ("level:4-shop", "level:5-shop", "level:6-shop", "level:7-shop", "level:8-shop"):
        inventory.TRASH_UNLOCKED["4f"] = True

      if name in ("level:7-shop", "level:8-shop"):
        inventory.TRASH_UNLOCKED["54"] = True

      match name:
        case "filler:nothing":
          return

        case "level:1-shop" | "level:2-shop" | "level:3-shop" | "level:4-shop" | "level:5-shop" | "level:6-shop" | "level:7-shop" | "level:8-shop" | "level:9-shop":
          # TODO
          ap_warn("TODO - add shop lock and unlock here")
          return

        case "move:button":
          self.canUseButton = True
          inventory.buttonUnlocked = True
          return

        case "move:fdm":
          start_mouse_hook_fast.fdm = True
          inventory.fdmUnlocked = True
          return

        case "move:dbjump":
          self.moveDbjump = 1
          inventory.dbjumpUnlocked = True
          return

        case "move:target":
          self.targetUnlocked = 1
          inventory.targetUnlocked = True
          ap_error("TODO - make move target work!!!")
          return

        case "sweeper:flame":
          inventory.SWEEPER_UNLOCKED["flame"] = True
          return

        case "sweeper:t3":
          inventory.SWEEPER_UNLOCKED["t3"] = True
          return

        case "sweeper:t2":
          inventory.SWEEPER_UNLOCKED["t2"] = True
          return

        case "sweeper:water":
          inventory.SWEEPER_UNLOCKED["water"] = True
          return

        case "sweeper:sand":
          inventory.SWEEPER_UNLOCKED["sand"] = True
          return

        case "move:pause":
          inventory.TIME_UNLOCKED["02"] = True
          return

        case "move:slow":
          inventory.TIME_UNLOCKED["03"] = True
          return

        case "move:ff":
          inventory.TIME_UNLOCKED["04"] = True
          return

        case "move:rew":
          inventory.TIME_UNLOCKED["05"] = True
          return

        case "move:rec":
          inventory.TIME_UNLOCKED["06"] = True
          return

        case "upg:retryHolder":
          if self.retryHolderCount < 250:
            self.retryHolderCount += 1

          self.mem.write(ADDR.RETRY_HOLDER_COUNT, (3 + self.retryHolderCount).to_bytes(2, byteorder="little"))
          return

        case "upg:timeHolder":
          if self.timeHolderCount < 250:
            self.timeHolderCount += 1

          self.mem.write(ADDR.TIME_HOLDER_COUNT, (3 + self.timeHolderCount).to_bytes(2, byteorder="little"))
          return

        case "upg:moreTrash":
          self.moreTrash = True
          self.mem.write(ADDR.TRASH_MAX_HOLD_COUNT, (10).to_bytes(2, byteorder="little"))
          return


      print(self.timeHolderCount, "self.timeHolderCount")
      if LEVEL_ITEM_RE.search(name):
        return

      ap_warn(f"no game effect implemented for item {name!r}")

    except Exception as e:
      ap_error(f"ERROR RECEIVING ITEM {e}")

    print(self.timeHolderCount, "self.timeHolderCount")

  def death_link(self, source, cause):
    self.ensure_game()
    if not self.mem:
      return

    ap_log(f"DeathLink from {source} received {cause}")
    self.mem.write(self.write_deathlink, b"01")

  def unlocked_levels(self) -> set[int]:
    levels = set()
    for name, _ in self.client.received_items.values():
      match = LEVEL_ITEM_RE.search(name)
      if match:
        levels.add(LEVEL_IDS[f"{match.group(1)}-{match.group(2)}"])


    return levels

  def markLevelNew(self, w: Literal[1] | Literal[2] | Literal[3] | Literal[4] | Literal[5] | Literal[6] | Literal[7] | Literal[8], l: Literal[1] | Literal[2] | Literal[3] | Literal[4], new: Literal[1] | Literal[0]) -> None:
    self.ensure_game()
    if not self.mem:
      return

    id = levelNameToIndex(w, l, remap=True)
    addr = ADDR.LEVEL_IS_NEW_ADDR + id * 0x2C
    self.mem.write(addr, new.to_bytes(2, byteorder="little"))

  def lockLevel(self, w: Literal[1] | Literal[2] | Literal[3] | Literal[4] | Literal[5] | Literal[6] | Literal[7] | Literal[8], l: Literal[1] | Literal[2] | Literal[3] | Literal[4], locked: Literal[1] | Literal[0]) -> None:
    self.ensure_game()
    if not self.mem:
      return

    id = levelNameToIndex(w, l, remap=True)
    addr = ADDR.LEVEL_UNLOCKED_ADDR + id * 0x2C
    self.mem.write(addr, locked.to_bytes(2, byteorder="little"))

  def ensure_game(self):
    if self.mem is not None:
      return self.mem

    try:
      self.mem = FastMemWriter()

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


  def hook_target(self, addr, opcode):
    self.ensure_game()
    if not self.mem:
      return

    b = self.mem.read(addr, 5)
    if b[0] != opcode:
      return None

    rel = int.from_bytes(b[1:], "little", signed=True)
    return (addr + 5 + rel) & 0xFFFFFFFF

  def patches_installed(self):
    # collect: `call cave+24` at 0xc3a40, shop: `jmp cave+36` at 0xe4ec0
    return self.hook_target(0xC3A40, 0xE8) == self.collect_addr + 24 and self.hook_target(0xE4EC0, 0xE9) == self.shop_addr + 36

  async def poll(self):
    mem = self.ensure_game()
    if mem is None:
      return

    try:
      installed = self.patches_installed()

    except Exception as err:
      ap_warn(f"game memory read failed ({err}); will reattach")
      self.close_game()
      return

    if not installed:
      print("asdasasd")
      self.shop_seen = None
      if time.time() - self.last_game_warning > 10:
        ap_warn("tracker patches not installed (game restarted?); run install_collect_tracker.py and install_shop_tracker.py")
        self.last_game_warning = time.time()

      return

    try:
      self.ensure_game()
      if not self.mem:
        return

      current_mask = int.from_bytes(self.mem.read(self.mask_addr, 8), "little")
      collected = self.mem.read(self.collect_addr, COLLECT_ARRAY_BYTES)
      shop_header = self.mem.read(self.shop_addr, 4 + SHOP_RING_WORDS * 2)
      map_screen = int.from_bytes(self.mem.read(ADDR.LAST_MAP_SCREEN, 4), "little")
      best_times = self.mem.read(ADDR.LEVEL_BEST_TIME_BASE, BEST_TIME_COUNT * BEST_TIME_STRIDE)

    except Exception as err:
      ap_warn(f"game memory read failed ({err}); will reattach1")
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
      newDeathVal = int.from_bytes(self.mem.read(self.detect_deathlink, 1))
      if newDeathVal > self.lastDeathVal:
        await client.send_death_link(cause=f"{client.name} died")

      self.lastDeathVal = newDeathVal
      levels = self.unlocked_levels()
      # print(levels)
      desired = sum(1 << level_id for level_id in levels)
      if current_mask != desired:
        self.mem.write_verified(self.mask_addr, desired.to_bytes(8, "little"), "unlock mask")

      for level_id in sorted(levels - self.announced_levels):
        ap_log(f"Level unlocked: {paint(LEVEL_LABELS.get(level_id, str(level_id)), 'green')}")

      self.announced_levels |= levels

    await self.send_new_checks(collected)
    await self.send_beaten_checks(best_times)
    await self.send_shop_checks(shop_header, map_screen)

  async def send_locations_by_name(self, names):
    client = self.client
    game_locations = client.location_name_to_id.get(client.game)
    if not game_locations:
      return

    batch = []
    for name in names:
      location_id = game_locations.get(name)
      if location_id is None:
        if name not in self.warned_names:
          ap_warn(f"no location named {name!r} in the data package")
          self.warned_names.add(name)

        continue

      if location_id not in client.checked_locations and location_id not in batch:
        batch.append(location_id)
        ap_log(f"Check: {paint(name, 'green')}")


    if batch:
      await client.send_location_checks(batch)


  async def send_beaten_checks(self, best_times):
    # "menu - level:1-1" has nothing to unlock it, so it is sent as soon as we connect. Each beaten
    # level sends the unlock location of the next level in LEVEL_ORDER.
    names = ["menu - level:1-1"]
    for position, label in enumerate(LEVEL_ORDER[:-1]):
      offset = BEATEN_IDS[label] * BEST_TIME_STRIDE
      if int.from_bytes(best_times[offset : offset + 4], "little"):
        names.append(f"{LEVEL_ORDER[position]} - level:{LEVEL_ORDER[position + 1]}")
        if LEVEL_ORDER[position].endswith("-2"):
          names.append(f"{LEVEL_ORDER[position]} - level:{LEVEL_ORDER[position + 1].replace('-3', '-shop')}")



    await self.send_locations_by_name(names)
    if len(names) == 41 and self.client.slot_data["all_levels_complete"]:
      # NOTE all levels beat
      await self.client.send_status_update(30)


  def shop_location_name(self, kind, arg, map_screen):
    shop = SHOP_SCREENS.get(map_screen)
    if shop is None:
      ap_warn(f"purchase while the map screen value was {map_screen:#x}, which isn't in SHOP_SCREENS; add `{map_screen:#x}: <shop number>` to name this shop")

      return None

    if kind in SHOP_UPGRADES:
      return f"{shop}-shop - {SHOP_UPGRADES[kind]}"

    if kind == SHOP_SWEEPER_KIND:
      sweeper = SWEEPER_TYPES.get(arg)
      if sweeper is None:
        ap_warn(f"bought a sweeper with unknown variant id {arg:#x}; add it to SWEEPER_TYPES")

        return None

      print(sweeper, " from ", shop)
      return f"null-shop - sweeper:{sweeper}"

    ap_warn(f"unknown shop event kind {kind:#x}")

    return None

  async def send_shop_checks(self, shop_header, map_screen):
    if not self.client.location_name_to_id.get(self.client.game):
      return

    count = int.from_bytes(shop_header[:4], "little")
    if self.shop_seen is None or count < self.shop_seen:
      # The game restarted or a savestate was loaded; the old events are meaningless.
      self.shop_seen = count
      return

    if count - self.shop_seen > SHOP_RING_WORDS:
      ap_warn(f"{count - self.shop_seen - SHOP_RING_WORDS} shop purchase event(s) were overwritten before they were read")
      self.shop_seen = count - SHOP_RING_WORDS

    names = []
    for index in range(self.shop_seen, count):
      offset = 4 + (index % SHOP_RING_WORDS) * 2
      word = int.from_bytes(shop_header[offset : offset + 2], "little")
      name = self.shop_location_name(word & 0xFF, word >> 8, map_screen)
      if name:
        names.append(name)


    self.shop_seen = count
    await self.send_locations_by_name(names)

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



def parse_server(text: str):
  text = re.sub(r"^wss?://", "", text)
  host, _, port = text.rpartition(":")
  if host and port.isdigit():
    return host, port

  return text, ""


import start_mouse_hook_fast
import inventory


async def main_async(args: argparse.Namespace):
  start_mouse_hook_fast.clientConnected = True
  start_mouse_hook_fast.fdm = False
  host, port = parse_server(cast(str, args.server))
  state_path: str = cast(str, args.state_file) or f"ap_state_{cast(str, args.name)}.json"
  client = ArchipelagoClient(host, port, cast(str, args.game), cast(str, args.name), cast(str | None, args.password), cast(str, args.death_link), state_path)
  glue = BlinxGlue(client, int(cast(str, args.mask_addr), 0), int(cast(str, args.collect_addr), 0), int(cast(str, args.shop_addr), 0), int(cast(str, args.write_deathlink), 0), int(cast(str, args.detect_deathlink), 0), cast(str, args.poll))

  # Do not include sys.argv[0] here since parse_args(args=...) parses every item in the list directly
  mouse_hook_args: list[str] = [cast(str, args.pitch_addr), cast(str, args.yaw_addr), f"--sensitivity={cast(str, args.sensitivity)}", f"--rate={cast(str, args.rate)}"]
  if cast(bool, args.invert_y):
    mouse_hook_args.append("--invert-y")

  mouse_task = asyncio.to_thread(start_mouse_hook_fast.main, mouse_hook_args)

  _ = await asyncio.gather(client.run(), glue.run(), mouse_task)


def main():
  parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
  _ = parser.add_argument("--server", required=True, help="host or host:port")
  _ = parser.add_argument("--name", required=True, help="slot name")
  _ = parser.add_argument("--game", required=True, help="the game name in the apworld")
  _ = parser.add_argument("--password", default="")
  _ = parser.add_argument("--mask-addr", required=True, help="unlock mask address (install_level_select_gate.py cave)")
  _ = parser.add_argument("--collect-addr", required=True, help="collect bit array address (install_collect_tracker.py cave)")
  _ = parser.add_argument("--shop-addr", required=True, help="shop event ring address (install_shop_tracker.py cave)")
  _ = parser.add_argument("--write-deathlink", required=True, help="shop event ring address (install_shop_tracker.py cave)")
  _ = parser.add_argument("--detect-deathlink", required=True, help="shop event ring address (install_shop_tracker.py cave)")
  _ = parser.add_argument("--death-link", action="store_true")
  _ = parser.add_argument("--state-file", default="")
  _ = parser.add_argument("--poll", type=float, default=1, help="seconds between game memory polls")

  # Add these missing arguments so ap_client.py doesn't throw unrecognized arguments error:
  _ = parser.add_argument("pitch_addr", help="hex address of pitch_value scratch float")
  _ = parser.add_argument("yaw_addr", help="hex address of yaw_value scratch float")
  _ = parser.add_argument("--sensitivity", type=float, default=0.003, help="radians per raw mouse-delta unit")
  _ = parser.add_argument("--rate", type=float, default=30.0, help="max write flush rate in Hz")
  _ = parser.add_argument("--invert-y", action="store_true")

  args = parser.parse_args()
  try:
    asyncio.run(main_async(args))

  except KeyboardInterrupt:
    print("\nStopped.")
    os._exit(0)


if __name__ == "__main__":
  main()

#!/usr/bin/env python3
"""Fast mouse-look & virtual gamepad hook: reads real mouse motion and keyboard/mouse
inputs via the IMan filter socket, maintains absolute yaw/pitch state (writing to
xemu guest RAM via /proc/pid/mem), and creates a virtual Xbox gamepad via evdev
to map WASD to the Left Analog Stick and buttons to standard Xbox inputs.

Requires install_asia_mouselook.py to already be installed.

Usage:
    python3 mouse_hook_fast.py <hex_pitch_value_addr> <hex_yaw_value_addr>
        [--sensitivity 0.003] [--rate 120] [--invert-y]

"""

import subprocess
import argparse
import math
import os
import sys
import threading
from typing import final
from collections.abc import Iterable

sys.path.insert(0, ".")
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "./lib")))
from iman_client import FilterConnection
from fastmem import FastMemWriter # noqa: E402

PIDFILE = "/tmp/virtual_xbox_controller.pid"
FIFO_PATH = "/tmp/virtual_xbox_controller.fifo"

import keymap as km

PITCH_MIN = -1.5
PITCH_MAX = 1.5

# When the byte at RESET_WATCH_ADDR changes to RESET_WATCH_VALUE, the view is reset to pitch 0 / yaw 0.
# 89 is when in level
IS_RESTARTING_LEVEL_WATCH_VALUE = 0x09
IS_ENTERING_LEVEL_WATCH_VALUE = 0x89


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


LEVEL_LOOK_MAP = {
  "0": {"pitch": 0.30900000000000016, "yaw": 3.060000000000038},
  # "0-0": {"pitch": 0.30900000000000016, "yaw": 3.060000000000038},
  "1": {"pitch": 0.2460000000000001, "yaw": 1.9470000000000454},
  # "0-1": {"pitch": 0.2460000000000001, "yaw": 1.9470000000000454},
  "2": {"pitch": 0.21000000000000024, "yaw": 2.889000000000081},
  # "0-3": {"pitch": 0.21000000000000024, "yaw": 2.889000000000081},
  "3": {"pitch": 0.17100000000000015, "yaw": -0.9641853071795303},
  # "0+4": {"pitch": 0.17100000000000015, "yaw": -0.9641853071795303},
  "4": {"pitch": 0.37200000000000033, "yaw": -2.0321853071795406},
  # "4+0": {"pitch": 0.29700000000000026, "yaw": -2.761185307179523},
  "5": {"pitch": 0.7260000000000006, "yaw": 2.2140000000000306},
  # "4+1": {"pitch": 0.3390000000000003, "yaw": 1.6998146928204925},
  "6": {"pitch": 0.3390000000000003, "yaw": 1.6998146928204925},
  "6": {"pitch": 0.4409999994635584, "yaw": -0.8549999998956945}, # fdm+dbj
  # "4+3": {"pitch": 0.16500000000000026, "yaw": -0.5063706143590387},
  "7": {"pitch": 0.3450000000000004, "yaw": 0.8646293856409724},
  # "4+4": {"pitch": 0.3120000000000004, "yaw": 0.24962938564094728},
  "8": {"pitch": 0.3120000000000004, "yaw": 0.24962938564094728},
  # "8+0": {"pitch": 0.4500000000000005, "yaw": -2.634555921538585},
  "8": {"pitch": 0.4500000000000005, "yaw": -2.634555921538585},
  # "8+1": {"pitch": 0.5250000000000006, "yaw": 2.548814692820475},
  "9": {"pitch": 0.5250000000000006, "yaw": 2.548814692820475},
  "10": {"pitch": 0.5250000000000006, "yaw": 2.548814692820475},
  # "8+3": {"pitch": 0.4200000000000005, "yaw": 2.842814692820486},
  "11": {"pitch": 0.4200000000000005, "yaw": 2.842814692820486},
  # "8+4": {"pitch": 0.48600000000000054, "yaw": 0.2328146928204884},
  "12": {"pitch": 0.48600000000000054, "yaw": 0.2328146928204884},
  # "16+0": {"pitch": 0.3330000000000004, "yaw": 2.8548146928205185}, # gold medal skip
  "16": {"pitch": 0.3330000000000004, "yaw": 2.8548146928205185}, # gold medal skip
  # "16+0": {"pitch": 0.4290000000000005, "yaw": 0.016814692820485533}, # no gold medal skip
  "16": {"pitch": 0.4290000000000005, "yaw": 0.016814692820485533}, # no gold medal skip
  # "16+1": {"pitch": 0.5160000000000006, "yaw": -2.0273706143590484},
  "17": {"pitch": 0.7350000000000008, "yaw": -2.6153706143590485},
  "18": {"pitch": 0.7350000000000008, "yaw": -2.6153706143590485},
  # "16+3": {"pitch": 0.3300000000000004, "yaw": 2.8428146928205322},
  "19": {"pitch": 0.3300000000000004, "yaw": 2.8428146928205322},
  # "16+3": {"pitch": 0.3300000000000004, "yaw": 2.8428146928205322},
  "19": {"pitch": 0.3300000000000004, "yaw": 2.8428146928205322},
  # "16+4": {"pitch": 0.40500000000000047, "yaw": 0.0408146928204971},
  "20": {"pitch": 0.40500000000000047, "yaw": 0.0408146928204971},
  # "12+0": {"pitch": 0.5160000000000006, "yaw": 2.9538146928205364},
  "12": {"pitch": 0.5160000000000006, "yaw": 2.9538146928205364},
  "13": {"pitch": 0.25200000786781296, "yaw": 1.7208146935701354},
  "14": {"pitch": 0.6630000078678133, "yaw": 0.2406293863905553},
  "15": {"pitch": 0.309000007867813, "yaw": -0.06237061360945173},
  "20": {"pitch": 0.315000007867813, "yaw": -1.4753706136094458},
  "21": {"pitch": 0.324000007867813, "yaw": -2.198370613609441},
  "22": {"pitch": 0.4170000078678131, "yaw": -1.8923706136094118},
  "23": {"pitch": 0.324000007867813, "yaw": 0.1326293863905761},
  "28": {"pitch": 0.37500000786781307, "yaw": 1.0788146935701217},
  "29": {"pitch": 0.4080000078678131, "yaw": 2.551814693570165},
  "30": {"pitch": 0.4110000078678131, "yaw": 2.002814693570194},
  "31": {"pitch": 0.4260000078678131, "yaw": -0.6743706136093515},
  "32": {"pitch": 0.3630000078678133, "yaw": 1.838444079211115},
  "33": {"pitch": 0.22800000786781316, "yaw": -2.248741227968438},
  "34": {"pitch": 0.4710000078678134, "yaw": 0.11225877203154688},
  "35": {"pitch": 0.46500000786781337, "yaw": 2.3352587720315547},
  "36": {"pitch": 0.23400000786781316, "yaw": -0.01792653514801046}, # 1
  "36": {"pitch": 0.4710000078678134, "yaw": -0.4559265351479844}, # 2
}


@final
class GamepadClient:
  """Grabs the virtual Xbox gamepad already created by plug_controller.py and
  relays write()/syn() calls to it over its command FIFO. Does not create or
  destroy the underlying device - that's plug_controller.py's / unplug_controller.py's
  job."""

  def __init__(self):
    if not os.path.exists(PIDFILE):
      sys.exit("No virtual controller is plugged in. Run plug_controller.py first.")

    try:
      os.kill(int(open(PIDFILE).read().strip()), 0)

    except ProcessLookupError:
      sys.exit(f"{PIDFILE} points at a dead process. Run unplug_controller.py, then plug_controller.py again.")

    if not os.path.exists(FIFO_PATH):
      sys.exit(f"Controller pidfile exists but {FIFO_PATH} is missing. Run unplug_controller.py, then plug_controller.py again.")

    self.fifo = open(FIFO_PATH, "w")

  def write(self, etype: int, code: int, value: int):
    _ = self.fifo.write(f"{etype} {code} {value}\n")
    self.fifo.flush()

  def syn(self):
    self.write(km.EV_SYN, km.SYN_REPORT, 0)

  def close(self):
    self.fifo.close()


clientConnected = False
fdm = True


def main(_args: Iterable[str] | None = None):
  parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
  _ = parser.add_argument("pitch_addr", help="hex address of pitch_value scratch float")
  _ = parser.add_argument("yaw_addr", help="hex address of yaw_value scratch float")
  _ = parser.add_argument("--sensitivity", type=float, default=0.003, help="radians per raw mouse-delta unit")
  _ = parser.add_argument("--rate", type=float, default=30.0, help="max write flush rate in Hz")
  _ = parser.add_argument("--invert-y", action="store_true")
  args = parser.parse_args(args=_args)
  paused = True
  pitch_addr = int(args.pitch_addr, 16)
  yaw_addr = int(args.yaw_addr, 16)

  writer = FastMemWriter()
  print(f"xemu PID: {writer.pid}  RAM base: 0x{writer.ram_base:x}")
  gamepad = GamepadClient()

  pitch = writer.read_float(pitch_addr)
  yaw = writer.read_float(yaw_addr)
  print(f"Initial pitch (raw, pre-clamp)={pitch:.4f} yaw={yaw:.4f}")

  if abs(pitch) > PITCH_MAX:
    print(f"  (raw pitch {pitch:.4f} is out of the sane range, resetting to 0.0 instead of clamping to an edge)")
    pitch = 0.0
  else:
    pitch = max(PITCH_MIN, min(PITCH_MAX, pitch))

  print(f"Initial pitch (final)={pitch:.4f} yaw={yaw:.4f}")
  writer.write_float(pitch_addr, pitch)

  # Track pressed km.keys for analog stick calculation
  key_states = {
    km.KEY_W: False,
    km.KEY_A: False,
    km.KEY_S: False,
    km.KEY_D: False,
  }

  try:
    conn = FilterConnection(
      name="xemu-mouselook-fast",
      keyboards=True,
      mice=True,
      keycodes=[],
    )

  except (ConnectionRefusedError, FileNotFoundError) as err:
    print(f"Could not connect to IMan daemon ({err}) - is it running?")
    sys.exit(1)

  print("Connected to IMan filter socket with Virtual Controller active. Ctrl-C to stop.")

  state_lock = threading.Lock()
  state = {"pitch": pitch, "yaw": yaw, "dirty": False}
  storedangle = {"pitch": 0.3240000000000002, "yaw": -2.5331853071795454}
  stop_event = threading.Event()
  y_sign = -1.0 if args.invert_y else 1.0
  TWO_PI = 2 * math.pi

  STRAFE_SIGN = 1.0

  def update_left_stick():
    heading_addr = yaw_addr + 12

    side = int(key_states[km.KEY_D]) - int(key_states[km.KEY_A])
    fwd = int(key_states[km.KEY_W]) - int(key_states[km.KEY_S])

    # When no movement keys are held, center the analog stick completely (0, 0)
    # This frees up the stick so menus work normally.
    # free player movement
    writer.write(0x9DF000, bytes([0x0]))
    # allow recording to start
    if writer.read(0x509D24, 1) == b"1":
      writer.write(0x509D24, b"00")

    if side == 0 and fwd == 0:
      # writer.write_float(heading_addr, 0.0)
      gamepad.write(km.EV_ABS, km.ABS_X, 0)
      gamepad.write(km.EV_ABS, km.ABS_Y, 0)
      gamepad.syn()
      return

    # 1. Calculate movement angle relative to the mouse camera view
    movement_angle = math.atan2(STRAFE_SIGN * side, fwd)
    writer.write_float(heading_addr, movement_angle)

    # 2. Map WASD directly to the analog stick axes (lx, ly)
    # A/D -> X axis (-32767 to 32767)
    # W/S -> Y axis (-32767 for forward/W, +32767 for backward/S)
    lx = side * 32767
    ly = -fwd * 32767

    # Normalize diagonal movement vector
    if clientConnected and not fdm:
      if lx != 0 and ly != 0:
        lx = int(lx * 0.7071)
        ly = int(ly * 0.7071)


    gamepad.write(km.EV_ABS, km.ABS_X, lx)
    gamepad.write(km.EV_ABS, km.ABS_Y, ly)
    gamepad.syn()

  def flush_loop():
    interval = 1.0 / args.rate
    is_restarting_level_last_watch = writer.read(ADDR.IS_RESTARTING_LEVEL_WATCH_ADDR, 1)[0]
    is_entering_level_last_watch = writer.read(ADDR.IS_ENTERING_LEVEL_WATCH_ADDR, 1)[0]
    while not stop_event.wait(interval):
      is_restarting_level_watch = writer.read(ADDR.IS_RESTARTING_LEVEL_WATCH_ADDR, 1)[0]
      is_entering_level_watch = writer.read(ADDR.IS_ENTERING_LEVEL_WATCH_ADDR, 1)[0]
      # print(watch, RESET_WATCH_VALUE)
      # NOTE update when exiting level so it is set when entering next level
      isRestarting = is_restarting_level_watch == IS_RESTARTING_LEVEL_WATCH_VALUE
      wasRestarting = is_restarting_level_last_watch == IS_RESTARTING_LEVEL_WATCH_VALUE
      isEntering = is_entering_level_watch == IS_ENTERING_LEVEL_WATCH_VALUE
      wasEntering = is_entering_level_last_watch == IS_ENTERING_LEVEL_WATCH_VALUE
      if isRestarting and not wasRestarting or isEntering and not wasEntering:
        print(is_entering_level_watch, "is_entering_level_watch", clientConnected)

      if not isEntering and wasEntering:
        if clientConnected:
          import inventory

          print("asdasdsadasas", is_entering_level_watch, is_entering_level_last_watch)
          inventory.checkUpdate()
          inventory.update()

        # NOTE fill max retrys
        writer.write(0x9E370C, writer.read(0x9E370D, 1))

      if isRestarting and not wasRestarting or isEntering and not wasEntering:
        if clientConnected:
          import inventory

          print("asdasdsadasas", is_entering_level_watch, is_entering_level_last_watch, "zzz")
          inventory.checkUpdate()
          inventory.update()

        print("is_restarting_level_watch", is_restarting_level_watch, is_restarting_level_last_watch)
        print("is_restarting_level_watch", is_entering_level_watch, is_entering_level_last_watch)
        with state_lock:
          print("level loaded")
          # level_id = f"{writer.read(ADDR.MAP_SCREEN, 1)[0]}-{writer.read(ADDR.SELECTED_LEVEL_ID, 1)[0]}"
          level_id = f"{writer.read(ADDR.SELECTED_LEVEL_ID, 1)[0]}"
          print(level_id, "level_idlevel_idlevel_id")
          state["pitch"], state["yaw"] = LEVEL_LOOK_MAP[level_id]["pitch"], LEVEL_LOOK_MAP[level_id]["yaw"]
          state["dirty"] = True


      is_restarting_level_last_watch = is_restarting_level_watch
      is_entering_level_last_watch = is_entering_level_watch

      with state_lock:
        if not state["dirty"]:
          continue

        p, y = state["pitch"], state["yaw"]
        state["dirty"] = False

      writer.write_float(pitch_addr, p)
      writer.write_float(yaw_addr, y)


  def iman_loop():
    nonlocal paused
    nonlocal conn
    while not stop_event.is_set():
      try:
        while not stop_event.is_set():
          ev = conn.read_event()
          block = False
          if ev["type"] == km.EV_KEY and ev["code"] == km.KEY_PAGEDOWN and ev["value"] == 1:
            paused = not paused
            conn.block_input(ev["seq"], True)
            continue

          if paused:
            conn.block_input(ev["seq"], False)
            continue

          # Mouse Look Motion
          if ev["type"] == km.EV_REL:
            if ev["code"] == 0: # REL_X
              with state_lock:
                state["yaw"] += ev["value"] * args.sensitivity
                state["yaw"] = (state["yaw"] + TWO_PI) % TWO_PI
                if state["yaw"] > math.pi:
                  state["yaw"] -= TWO_PI

                state["dirty"] = True

              block = True
            elif ev["code"] == 1: # REL_Y
              with state_lock:
                state["pitch"] += y_sign * ev["value"] * args.sensitivity
                state["pitch"] = max(PITCH_MIN, min(PITCH_MAX, state["pitch"]))
                state["dirty"] = True

              block = True


          # Keyboard & Mouse Button Input
          elif ev["type"] == km.EV_KEY:
            code = ev["code"]
            pressed = bool(ev["value"])

            # WASD -> Left Stick
            if code in key_states:
              key_states[code] = pressed
              update_left_stick()
              block = True

            elif code == km.KEY_KP7 and not clientConnected:
              _ = subprocess.Popen(args=["./call/il_superbomb"], executable="./call/il_superbomb")
            elif code == km.KEY_KP9:
              storedangle["pitch"], storedangle["yaw"] = state["pitch"], state["yaw"]
              print(f'\n\nstoredangle = {"{"}"pitch": {storedangle["pitch"]}, "yaw": {storedangle["yaw"]}{"}"}\n\n')

            # LButton -> Controller X
            elif code == km.BTN_LEFT or code == km.KEY_X:
              # with open("./a", "w") as f:
              #   f.write("1" if (pressed) else "0")

              gamepad.write(km.EV_KEY, km.BTN_NORTH, 1 if pressed else 0)
              gamepad.syn()
              block = True

            # Space -> Controller A
            elif code == km.KEY_SPACE:
              gamepad.write(km.EV_KEY, km.BTN_SOUTH, 1 if pressed else 0)
              gamepad.syn()
              block = True

            # RButton -> Controller B
            elif code == km.BTN_RIGHT or code == km.KEY_ESC:
              gamepad.write(km.EV_KEY, km.BTN_EAST, 1 if pressed else 0)
              gamepad.syn()
              block = True

            # E Key -> Controller Y
            elif code == km.KEY_E:
              gamepad.write(km.EV_KEY, km.BTN_WEST, 1 if pressed else 0)
              gamepad.syn()
              block = True

            # Q Key -> Left Bumper (LB)
            elif code == km.KEY_Q:
              gamepad.write(km.EV_KEY, km.BTN_TL, 1 if pressed else 0)
              gamepad.syn()
              block = True

            # Middle Mouse / R Key -> Right Bumper (RB)
            elif code in (km.BTN_MIDDLE, km.KEY_R):
              gamepad.write(km.EV_KEY, km.BTN_TR, 1 if pressed else 0)
              gamepad.syn()
              block = True

            # Left Shift -> Left Trigger (LT / Aim)
            elif code == km.KEY_LEFTSHIFT:
              gamepad.write(km.EV_ABS, km.ABS_Z, 255 if pressed else 0)
              gamepad.syn()
              block = True

            # Right Shift -> Right Trigger (RT / Shoot)
            elif code == km.KEY_RIGHTSHIFT:
              gamepad.write(km.EV_ABS, km.ABS_RZ, 255 if pressed else 0)
              gamepad.syn()
              block = True

            # Left Control -> L3 (Left Stick Click)
            elif code == km.KEY_LEFTCTRL:
              gamepad.write(km.EV_KEY, km.BTN_THUMBL, 1 if pressed else 0)
              gamepad.syn()
              block = True

            # Tab -> Back / Select
            elif code == km.KEY_TAB:
              gamepad.write(km.EV_KEY, km.BTN_SELECT, 1 if pressed else 0)
              gamepad.syn()
              block = True
            elif code == km.KEY_ENTER:
              gamepad.write(km.EV_KEY, km.BTN_START, 1 if pressed else 0)
              gamepad.syn()
              block = True


          conn.block_input(ev["seq"], block)


      except ConnectionError as err:
        print(f"IMan connection lost: {err}")
        for code in key_states:
          key_states[code] = False

        gamepad.write(km.EV_ABS, km.ABS_RZ, 0)
        gamepad.write(km.EV_ABS, km.ABS_X, 0)
        gamepad.write(km.EV_ABS, km.ABS_Y, 0)
        gamepad.write(km.EV_ABS, km.ABS_Z, 0)
        gamepad.write(km.EV_KEY, km.BTN_EAST, 0)
        gamepad.write(km.EV_KEY, km.BTN_NORTH, 0)
        gamepad.write(km.EV_KEY, km.BTN_SELECT, 0)
        gamepad.write(km.EV_KEY, km.BTN_SOUTH, 0)
        gamepad.write(km.EV_KEY, km.BTN_START, 0)
        gamepad.write(km.EV_KEY, km.BTN_THUMBL, 0)
        gamepad.write(km.EV_KEY, km.BTN_TL, 0)
        gamepad.write(km.EV_KEY, km.BTN_TR, 0)
        gamepad.write(km.EV_KEY, km.BTN_WEST, 0)
        gamepad.syn()
        conn = FilterConnection(
          name="xemu-mouselook-fast",
          keyboards=True,
          mice=True,
          keycodes=[],
        )



  flush_thread = threading.Thread(target=flush_loop, daemon=True)
  iman_thread = threading.Thread(target=iman_loop, daemon=True)
  flush_thread.start()
  iman_thread.start()

  try:
    while not stop_event.is_set():
      stop_event.wait(0.5)
      if clientConnected:
        break



  except KeyboardInterrupt:
    print("\nStopped.")
    stop_event.set()
    flush_thread.join(timeout=2)
    conn.close()
    gamepad.close()
    writer.close()
    os._exit(0)


if __name__ == "__main__":
  main()

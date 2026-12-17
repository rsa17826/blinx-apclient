#!/usr/bin/env python
import sys, os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "./lib")))
from fastmem import FastMemWriter
from typing import final


@final
class ADDR:
  SHOP_TRACKER_CAVE = 0x1d7c1a
  PITCH = 0x00141fb5
  YAW = 0x00141fb9
  PI = 0x00141fbd
  LEVEL_SELECT_GATE_CAVE = 0x1d7e78
  COLLECT_TRACKER_CAVE = 0x1d7b80
  DBJUMP_CAVE = 0x1d7caa
  DBJUMP_FLAG = 0x1d7caa
  TIME_CAVE = 0x1d7f34
  DEATHLINK_CAVE = 0x1d7ffc
  WRITE_DEATHLINK = 0x1d7ffc
  DETECT_DEATHLINK = 1933312
  CUTSCENE_GATE_CAVE = 0x1d80e6
  CRYSTAL_BLOCK_CAVE = 0x1d8118
  RETRY_HOLDER_COUNT = 0x9e370d
  TIME_HOLDER_COUNT = 0x9e3712
  TRASH_MAX_HOLD_COUNT = 0x9e3712
  TIME_UNLOCKED_FLAG = 0x1d7f34
  TIME_CANDROP_FLAG = 0x1d8118
  LAST_MAP_SCREEN = 0x009e70fc
  GOLD_ADDR = 0x009e3740
  BUTTON_ADDR = 0xafe5d
  LEVEL_UNLOCKED_ADDR = 0x009e4780
  LEVEL_IS_NEW_ADDR = 0x9e4764
  LEVEL_BEST_TIME_BASE = 0x9e4758
  IS_RESTARTING_LEVEL_WATCH_ADDR = 0x00509728
  IS_ENTERING_LEVEL_WATCH_ADDR = 0x0050987c
  SELECTED_LEVEL_ID = 0x9e70f0
  TARGET_ADDR = 0xb0e00


SWEEPER_UNLOCKED = {
  "t1": True,
  "t2": False,
  "t3": False,
  "sand": False,
  "flame": False,
  "water": False,
}
TRASH_UNLOCKED = {
  "4d": False,
  "4f": False,
  "54": False,
}
TIME_UNLOCKED = {
  "02": False,
  "03": False,
  "04": False,
  "05": False,
  "06": False,
}

fdmUnlocked = False
dbjumpUnlocked = False
targetUnlocked = False
buttonUnlocked = False


def reload():
  with open("./blinx-ap-overlay/inventory.json", "w") as f:
    I["seq"] += 1
    I["unlocked"] = {"trash": TRASH_UNLOCKED, "sweeper": SWEEPER_UNLOCKED, "time": TIME_UNLOCKED}
    I["retryHolder"] = read_int(ADDR.RETRY_HOLDER_COUNT)
    I["timeHolder"] = read_int(ADDR.TIME_HOLDER_COUNT)
    I["fdm"] = fdmUnlocked
    I["dbjump"] = dbjumpUnlocked
    I["target"] = targetUnlocked
    I["button"] = buttonUnlocked
    I["moretrash"] = read_int(ADDR.TRASH_MAX_HOLD_COUNT) == 10
    if I["seq"] > 10000:
      I["seq"] -= 9998

    json.dump(I, f)


import json

I = {}
if os.path.isfile("./blinx-ap-overlay/inventory.json"):
  with open("./blinx-ap-overlay/inventory.json", "r") as f:
    I = json.load(f)
    I["seq"] = I.get("seq", 1)


def byte_value(value):
  number = int(value, 16)
  if not 0 <= number <= 0xFF:
    raise ValueError(f"{value!r} is not a single byte")

  return number


def read_int(address):
  mem = FastMemWriter()
  try:
    return int.from_bytes(mem.read(address, 1))

  finally:
    mem.close()


def update() -> None:
  # print("UPDATING", I["seq"])
  mem = FastMemWriter()
  try:
    if len(I["trash"]) > 0:
      mem.write(0x009E374D, (len(I["trash"])).to_bytes(2, byteorder="little"))
      max = read_int(ADDR.TRASH_MAX_HOLD_COUNT)
      for i, value in enumerate([byte_value(v) for v in I["trash"][:max][::-1]], start=1):
        mem.write(0x009E374D + i, bytes([value]))


    if len(I["time"]) > 0:
      max = read_int(ADDR.TIME_HOLDER_COUNT)
      mem.write(0x009E373C, len(I["time"][:max]).to_bytes(2, byteorder="little"))
      for i, value in enumerate([byte_value(v) for v in I["time"][:max]], start=0):
        mem.write(0x009E3728 + (i * 2), bytes([value, 0x0A]))


    mem.write(0x9E3714, bytes.fromhex(I.get("outfit", "09")))
    mem.write(0x9E374C, bytes.fromhex(I.get("sweeper", "00")))

  except Exception as e:
    print(e)

  finally:
    mem.close()
    with open("inventory.json", "w") as f:
      json.dump(I, f)



def checkUpdate():
  global I
  with open("./blinx-ap-overlay/inventory.json", "r") as f:
    newI = json.load(f)
    unlocks = {"trash": TRASH_UNLOCKED, "sweeper": SWEEPER_UNLOCKED, "time": TIME_UNLOCKED}
    if I["seq"] != newI["seq"] or I["unlocked"] != unlocks:
      I = newI
      I["unlocked"] = unlocks
      update()
      return True


  return False


checkUpdate()

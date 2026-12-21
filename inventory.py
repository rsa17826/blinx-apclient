#!/usr/bin/env python
import sys, os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "./lib")))
from fastmem import FastMemWriter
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
allowSettingTimeControls = False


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

I = {"seq": -1, "unlocked": None}
with open("./blinx-ap-overlay/inventory.json", "w") as f:
  json.dump(I, f)

# if os.path.isfile("./blinx-ap-overlay/inventory.json"):
#   with open("./blinx-ap-overlay/inventory.json", "r") as f:
#     print(f.read(), "zzzzzzzzzz")
#     try:
#       I = json.load(f)

#     except:
#       I = {"seq": -1, "unlocked": None}
#       with open("./blinx-ap-overlay/inventory.json", "w") as f:
#         json.dump(I, f)


#     I["seq"] = I.get("seq", 1)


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
    max = read_int(ADDR.TRASH_MAX_HOLD_COUNT)
    if True not in TRASH_UNLOCKED.values():
      max = 0

    print(I["trash"][:max], max, I, 'asdasasdadsadssdtrash')
    mem.write(ADDR.TRASH_HOLD_COUNT, (len(I["trash"][:max])).to_bytes(2, byteorder="little"))
    for i, value in enumerate([byte_value(v) for v in I["trash"][:max][::-1]], start=1):
      mem.write(ADDR.TRASH_HOLD_COUNT + i, bytes([value]))

    if len(I["time"]) > 0 and allowSettingTimeControls:
      max = read_int(ADDR.TIME_HOLDER_COUNT)
      mem.write(ADDR.TIME_CONTROL_COUNT, len(I["time"][:max]).to_bytes(2, byteorder="little"))
      for i, value in enumerate([byte_value(v) for v in I["time"][:max]], start=0):
        mem.write(ADDR.TIME_CONTROL_ARR_START + (i * 2), bytes([value, 0x0A]))


    mem.write(ADDR.OUTFIT, bytes.fromhex(I.get("outfit", "09")))
    mem.write(ADDR.SWEEPER, bytes.fromhex(I.get("sweeper", "00")))

  except Exception as e:
    print(e)

  finally:
    mem.close()
    with open("./blinx-ap-overlay/inventory.json", "w") as f:
      json.dump(I, f)



def checkUpdate():
  global I
  if not os.path.isfile("./blinx-ap-overlay/inventory.json"):
    return False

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

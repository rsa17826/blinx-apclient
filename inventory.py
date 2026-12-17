#!/usr/bin/env python
import sys, os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "./lib")))
from fastmem import FastMemWriter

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

lastSeq = 0


def reload():
  with open("./blinx-ap-overlay/inventory.json", "w") as f:
    I["seq"] += 1
    I["unlocked"] = {"trash": TRASH_UNLOCKED, "sweeper": SWEEPER_UNLOCKED, "time": TIME_UNLOCKED}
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


def get_limit(address):
  mem = FastMemWriter()
  try:
    return int.from_bytes(mem.read(address, 1))

  finally:
    mem.close()


def update() -> None:
  # print("UPDATING", I["seq"])
  mem = FastMemWriter()
  try:
    mem.write(0x009E374D, (len(I["trash"])).to_bytes(2, byteorder="little"))
    max = get_limit(0x9E3710)
    for i, value in enumerate([byte_value(v) for v in I["trash"][:max][::-1]], start=1):
      mem.write(0x009E374D + i, bytes([value]))

    max = get_limit(0x9E3710)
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
    print(unlocks, "unlocks", newI)
    if I["seq"] != newI["seq"] or I["unlocked"] != unlocks:
      I = newI
      I["unlocked"] = unlocks
      update()
      return True


  return False


checkUpdate()

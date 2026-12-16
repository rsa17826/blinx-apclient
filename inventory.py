#!/usr/bin/env python
import sys, os, threading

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


def reload():
  with open("./blinx-ap-overlay/inventory.json") as f:
    I["seq"] += 1
    json.dump(I, f)


import json

trash_list = []
time_list = []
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


def choose_sweeper(label):
  update(sweeper=label)


def choose_outfit(label):
  update(outfit=label)


def update(sweeper=None, outfit=None) -> None:
  mem = FastMemWriter()
  try:
    I["trash"] = trash_list
    mem.write(0x009E374D, (len(trash_list)).to_bytes(2, byteorder="little"))
    for i, value in enumerate(trash_list[get_limit(0x9E3710) :][::-1], start=1):
      mem.write(0x009E374D + i, bytes([value]))

    I["time"] = time_list
    mem.write(0x009E373C, len(time_list).to_bytes(2, byteorder="little"))
    for i, value in enumerate([byte_value(v) for v in time_list], start=1):
      mem.write(0x009E3728 + ((i - 1) * 2), bytes([value, 0x0A]))

    if outfit is not None:
      mem.write(0x9E3714, bytes.fromhex(outfit))

    if sweeper is not None:
      mem.write(0x9E374C, bytes.fromhex(sweeper))


  finally:
    mem.close()
    with open("inventory.json", "w") as f:
      json.dump(I, f)



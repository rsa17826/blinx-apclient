#!/usr/bin/env python
import sys, os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "./lib")))
from fastmem import FastMemWriter


class ADDR:
  retryHolderCount = 0x9E370D
  timeHolderCount = 0x9E3712
  trashMaxHoldCount = 0x9E3710
  DBJUMP_FLAG = 0x1D7CAA
  lastMapScreen = 0x009E70FC
  gold = 0x009E3740


class unlocked:
  class sweeper:
    t1 = True
    t2 = False
    t3 = False
    sand = False
    fire = False
    water = False

  class time:
    _2 = False
    _3 = False
    _4 = False
    _5 = False
    _6 = False


def loadUi():
  mem = FastMemWriter()
  maxTrash = mem.read(0x9E3710, 1)
  maxTime = mem.read(0x9E3712, 1)
  # show slots up to maxTrash
  mem.close()


def update(trash, time, sweeper, outfit) -> None:
  mem = FastMemWriter()
  try:
    mem.write(0x009E374D, len(trash))
    for i in range(1, len(trash) + 1, 0x1):
      mem.write(0x009E374D + i, bytes.fromhex(trash[i - 1]))

    mem.write(0x009E373C, len(time))
    for i in range(1, len(time) + 1, 0x2):
      mem.write(0x009E3728 + i, bytes([time[i - 1], 0x0A]))

    mem.write(0x9E3714, bytes.fromhex(outfit))
    mem.write(0x9E374C, bytes.fromhex(sweeper))

  finally:
    mem.close()


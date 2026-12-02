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


mem = FastMemWriter()
try:
  thing = bytes.fromhex(sys.argv[1])
  max = mem.read(0x9E3710, 1)
  mem.write(0x009E374D, max)
  for addr in range(1, 12 if max == b"10" else 7, 0x1):
    mem.write(0x009E374D + addr, thing)


finally:
  mem.close()

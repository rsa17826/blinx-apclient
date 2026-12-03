#!/usr/bin/env python3
"""Print every change in the profile record and the shop stock table while you shop.

Usage:
    python3 shop_watch.py

Buy one item at a time. The output shows which stock byte dropped, which record
field changed (retryHolder +0x01, timeHolder +0x06, money +0x34, sweepers +0x40...)
and the current level id, so each shop item can be mapped to what it gives.
Ctrl-C to stop.
"""

import os
import struct
import sys
import time

sys.path.insert(0, ".")
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "./lib")))
from fastmem import FastMemWriter # noqa: E402

RECORD = 0x009E370C
RECORD_SIZE = 0x80
STOCK = 0x009E3A0C
STOCK_SIZE = 0x80
LEVEL = 0x0050246C
MONEY_OFFSET = 0x34
NAMES = {0x01: "retryHolder", 0x04: "record+4 (moreTrash?)", 0x06: "timeHolder", 0x40: "sweepers"}


def main():
  mem = FastMemWriter()
  previous = None
  try:
    while True:
      record = mem.read(RECORD, RECORD_SIZE)
      stock = mem.read(STOCK, STOCK_SIZE)
      level = struct.unpack("<I", mem.read(LEVEL, 4))[0]
      if previous is not None:
        old_record, old_stock, old_level = previous
        if level != old_level:
          print(f"level 0x{old_level:x} -> 0x{level:x}", flush=True)

        old_money = struct.unpack_from("<i", old_record, MONEY_OFFSET)[0]
        money = struct.unpack_from("<i", record, MONEY_OFFSET)[0]
        if money != old_money:
          print(f"money(?) {old_money} -> {money}", flush=True)

        for i, (a, b) in enumerate(zip(old_record, record)):
          if a != b and not MONEY_OFFSET <= i < MONEY_OFFSET + 4:
            label = NAMES.get(i, f"+0x{i:02x}")
            print(f"record {label} (0x{RECORD + i:x}): {a} -> {b}", flush=True)


        for i, (a, b) in enumerate(zip(old_stock, stock)):
          if a != b:
            label = f"item {i - 4}" if i >= 4 else f"header +{i}"
            print(f"stock {label} (0x{STOCK + i:x}): {a} -> {b}", flush=True)



      previous = (record, stock, level)
      time.sleep(0.05)


  except KeyboardInterrupt:
    print("\nStopped.")

  finally:
    mem.close()


if __name__ == "__main__":
  main()

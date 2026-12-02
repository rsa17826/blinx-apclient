#!/usr/bin/env python3
"""Print the fields that decide whether the player can aim/shoot, whenever one changes.

Usage:
    python3 shoot_watch.py

Reproduce a situation where you can't shoot and compare the line to one where you can:
    state  player[2]  (aim/shoot need < 10)
    aim    player[4]  (1 = aim mode on)
    sub    player[0xa] (vacuum sub-state; 3 = shooting)
    surf   player[0x1d] (3/6 and 4/7 block)
    stun   short at player+0x62 (> 0 = stunned)
    stored player[0x175] (objects held)
    mode   [0x509728]  (time control mode; 9 blocks)
    g1/g2  [0x50972c], [0x9df000]

Ctrl-C to stop.
"""

import os
import struct
import sys
import time

sys.path.insert(0, ".")
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "./lib")))
from fastmem import FastMemWriter # noqa: E402

PLAYER = 0x004EAA20
MODE = 0x00509728
G1 = 0x0050972C
G2 = 0x009DF000


def main():
  mem = FastMemWriter()
  previous = None
  try:
    while True:
      obj = mem.read(PLAYER, 0x180)
      mode = struct.unpack("<I", mem.read(MODE, 4))[0]
      g1 = struct.unpack("<I", mem.read(G1, 4))[0]
      g2 = struct.unpack("<I", mem.read(G2, 4))[0]
      with open("a", "r") as f:
        pressed = f.read()

      fields = (
        obj[2],
        obj[4],
        obj[0xA],
        obj[0x1D],
        struct.unpack_from("<h", obj, 0x62)[0],
        obj[0x175],
        mode,
        g1,
        g2,
        pressed,
      )
      if fields != previous:
        names = ("state", "aim", "sub", "surf", "stun", "stored", "mode", "g1", "g2", "pressed")
        print("  ".join(f"{n}={v}" for n, v in zip(names, fields)), flush=True)
        previous = fields

      time.sleep(0.02)


  except KeyboardInterrupt:
    print("\nStopped.")

  finally:
    mem.close()


if __name__ == "__main__":
  main()

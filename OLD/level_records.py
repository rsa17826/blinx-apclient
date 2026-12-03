#!/usr/bin/env python3
"""Print every level's 0x2c-byte record (11 dwords) and per-column summaries.

Usage:
    python3 level_records.py

Run it on a save where you know which levels are selectable on the map, and read the
columns: a column that is non-zero exactly for the selectable levels is the candidate for
"available". Column 0 is the fastest time. Also prints the 0x40 bytes before and after the
table, where global progress values often live.
"""

import os
import struct
import sys

sys.path.insert(0, ".")
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "./lib")))
from fastmem import FastMemWriter # noqa: E402

BASE = 0x009E4758
STRIDE = 0x2C
COUNT = 37
WORLD_BASE = {1: 0, 2: 4, 3: 8, 4: 16, 5: 12, 6: 20, 7: 28, 8: 32}
LABELS = {base + s - 1: f"{w}-{s}" for w, base in WORLD_BASE.items() for s in range(1, 5)}
LABELS.update({24: "rush1", 25: "rush2", 26: "rush3", 27: "rush4", 36: "9-1"})
WORDS = STRIDE // 4


def dwords(data):
  return struct.unpack(f"<{len(data) // 4}I", data)


def main():
  mem = FastMemWriter()
  try:
    before = mem.read(BASE - 0x40, 0x40)
    table = mem.read(BASE, COUNT * STRIDE)
    after = mem.read(BASE + COUNT * STRIDE, 0x40)

  finally:
    mem.close()

  print(f"before the table (0x{BASE - 0x40:x}):")
  print("  " + " ".join(f"{w:08x}" for w in dwords(before)))
  print(f"\nid label  " + " ".join(f"d{i:<7}" for i in range(WORDS)))
  rows = []
  for level_id in range(COUNT):
    words = dwords(table[level_id * STRIDE : (level_id + 1) * STRIDE])
    rows.append(words)
    print(f"{level_id:2d} {LABELS.get(level_id, '?'):>5}  " + " ".join(f"{w:08x}" for w in words))

  print("\ncolumn: levels with a non-zero value / distinct values (first 6)")
  for column in range(WORDS):
    values = [row[column] for row in rows]
    nonzero = sum(1 for v in values if v)
    distinct = sorted(set(values))[:6]
    print(f"  d{column}: {nonzero}/{COUNT} non-zero, values {[hex(v) for v in distinct]}")

  print(f"\nafter the table (0x{BASE + COUNT * STRIDE:x}):")
  print("  " + " ".join(f"{w:08x}" for w in dwords(after)))


if __name__ == "__main__":
  main()

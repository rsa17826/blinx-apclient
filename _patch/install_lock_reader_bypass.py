#!/usr/bin/env python3
"""Lock reader bypass: the player functions ignore the movement lock flag [0x9df000].

Two player functions (ecx = g_player) check busy flags in a chain of
    cmp dword [0x9df000], ebx ; jnz skip
and skip their work while the flag is set. Each `jnz` after the compare of 0x9df000 is
replaced by nops, so those functions never skip because of the lock flag. The flag itself is
left alone, so object sequences still set and read it as before.

    0xa7946  cmp [0x9df000], ebx ; jnz +0x27e
    0xa9458  cmp [0x9df000], ebx ; jnz +0xe35

These two are the likely movement gates, not a proven result. The other readers seen
(0xaaa54, 0x1efb0, 0x23450, 0x76fb0, 0x625b0) are untouched.

Usage:
    python3 install_lock_reader_bypass.py

Load a savestate with original bytes first.
"""

import sys, os

sys.path.insert(0, ".")
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../lib")))
from fastmem import FastMemWriter # noqa: E402

CMP_EXPECTED = bytes.fromhex("391d00f09d00") # cmp dword [0x9df000], ebx
NOPS = b"\x90" * 6

# (name, address of the cmp, expected jnz bytes right after it)
SITES = [
  ("player gate 1", 0x000A7946, bytes.fromhex("0f857e020000")),
  ("player gate 2", 0x000A9458, bytes.fromhex("0f85350e0000")),
]


def main():
  mem = FastMemWriter()
  try:
    for name, cmp_addr, jnz in SITES:
      current = mem.read(cmp_addr, len(CMP_EXPECTED))
      if current != CMP_EXPECTED:
        raise RuntimeError(f"{name}: unexpected bytes at 0x{cmp_addr:x}: {current.hex()}")

      jnz_addr = cmp_addr + len(CMP_EXPECTED)
      current_jnz = mem.read(jnz_addr, len(jnz))
      if current_jnz != jnz:
        raise RuntimeError(f"{name}: unexpected bytes at 0x{jnz_addr:x}: {current_jnz.hex()} (already patched? load the savestate)")

    for name, cmp_addr, jnz in SITES:
      mem.write_verified(cmp_addr + len(CMP_EXPECTED), NOPS, f"{name} jnz")

  finally:
    mem.close()

  print("Lock reader bypass installed.")


if __name__ == "__main__":
  main()

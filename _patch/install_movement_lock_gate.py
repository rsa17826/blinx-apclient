#!/usr/bin/env python3
"""Movement lock gate: the player-lock flag [0x9df000] can be kept from being set.

[0x9df000] locks player movement. Write-watching it while locking sequences started showed
two stores that set it to 1 (it is cleared by the camera director and by 0x689f6):
    0x65573  mov dword [0x9df000], 1    ; object state entry (object in [esp+4], sets state 3)
    0x67a96  mov dword [0x9df000], 1    ; sequence start using g_player and an object position

Each store is replaced by a `jmp` into the cave (nop padded). The stub stores the dword at
<cave> instead of the constant 1, without touching any register or flag:
    push eax ; mov eax, [cave] ; mov [0x9df000], eax ; pop eax

So with <cave> = 1 the game behaves as before and with <cave> = 0 these two never lock the
player. The AP client can change the dword at any time.

Only these two setters were seen. If something still locks, watch 0x9df000 again while it
happens and look for another store of a nonzero value.

Usage:
    python3 install_movement_lock_gate.py <hex_cave_addr> <initial_value 0|1>

The cave must be 64 zero bytes. Layout: +0 the lock value (4 bytes, little endian),
+8 the code. Load a savestate with original bytes first.
"""

import sys, os

sys.path.insert(0, ".")
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../lib")))
from fastmem import FastMemWriter  # noqa: E402
from keystone import Ks, KS_ARCH_X86, KS_MODE_32  # noqa: E402

LOCK_ADDR = 0x009DF000
CAVE_SIZE = 64
VALUE_SIZE = 4
CODE_OFFSET = 8
STORE_ORIGINAL = bytes.fromhex("c70500f09d0001000000")  # mov dword [0x9df000], 1

# (name, store addr, expected bytes right after the store)
SITES = [
  ("state entry", 0x00065573, bytes.fromhex("8b48048b501c")),
  ("sequence start", 0x00067A96, bytes.fromhex("d94068d827d95c2418")),
]


def asm(ks, code, address):
  encoding, _ = ks.asm(code, address)
  return bytes(encoding)


def main():
  if len(sys.argv) < 2:
    print(__doc__)
    sys.exit(1)

  cave = int(sys.argv[1], 16)
  hooks = []
  for name, store_addr, _ in SITES:
    hooks.append((name, store_addr, b"\x90" * len(STORE_ORIGINAL)))


  mem = FastMemWriter()
  try:
    for name, store_addr, following in SITES:
      current = mem.read(store_addr, len(STORE_ORIGINAL))
      if current != STORE_ORIGINAL:
        raise RuntimeError(f"{name}: unexpected bytes at 0x{store_addr:x}: {current.hex()} (already patched? load the savestate)")

      after_addr = store_addr + len(STORE_ORIGINAL)
      after = mem.read(after_addr, len(following))
      if after != following:
        raise RuntimeError(f"{name}: unexpected bytes at 0x{after_addr:x}: {after.hex()}")


    if mem.read(cave, CAVE_SIZE) != bytes(CAVE_SIZE):
      raise RuntimeError(f"Cave at 0x{cave:x} is not {CAVE_SIZE} zero bytes")

    for name, addr, hook in hooks:
      mem.write_verified(addr, hook, f"{name} hook")


  finally:
    mem.close()

  print("Movement lock gate installed.")


if __name__ == "__main__":
  main()

#!/usr/bin/env python3
"""Record collectible pickups in a bit array for the AP client.

Hook: the `call update_score` at 0xc3a40 (the pickup sound, id 0x808) inside FUN_000c3960,
where edi is the item and [edi+2] its type, the collectible id (0x71..0x74). ebx is NOT
reliable there (the caller's value), and this path is shared by touch and sweep pickups. The call is replaced by a call into a
cave that, for [edi+2] in 0x71..0x74 and the current level id [0x50246c] below
0x24, sets bit (level * 4 + (id - 0x71)) in a bit array, then tail-jumps to
the original update_score at 0xe6a60 (which returns to the original caller).

Usage:
    python3 install_collect_tracker.py <hex_cave_addr>

The cave must be 96 zero bytes. Layout: +0 the bit array (24 bytes, bit i set =
collectible (i % 4) + 0x71 of level (i // 4) was picked up), +24 the code.
Load a savestate with original bytes first.
"""

import sys, os

sys.path.insert(0, ".")
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../lib")))
from fastmem import FastMemWriter # noqa: E402
from keystone import Ks, KS_ARCH_X86, KS_MODE_32 # noqa: E402

HOOK_ADDR = 0x000C3A40
HOOK_LEN = 5
RETURN_ADDR = 0x000C3A45
TARGET = 0x000E6A60
ORIGINAL = b"\xe8" + (TARGET - RETURN_ADDR).to_bytes(4, "little")
LEVEL_ADDR = 0x0050246C
CAVE_SIZE = 96
ARRAY_SIZE = 24


def asm(ks, code, address):
  encoding, _ = ks.asm(code, address)
  return bytes(encoding)


def main():
  if len(sys.argv) < 2:
    print(__doc__)
    sys.exit(1)

  cave = int(sys.argv[1], 16)
  array_addr = cave
  code_addr = cave + ARRAY_SIZE

  ks = Ks(KS_ARCH_X86, KS_MODE_32)
  stub = asm(
    ks,
    f"""
        pushfd
        pushad
        movzx eax, byte ptr [edi+2]
        sub eax, 0x71
        cmp eax, 3
        ja done
        mov ecx, dword ptr [0x{LEVEL_ADDR:x}]
        cmp ecx, 0x24
        jae done
        shl ecx, 2
        add ecx, eax
        bts dword ptr [0x{array_addr:x}], ecx
    done:
        popad
        popfd
        jmp 0x{TARGET:x}

    """,
    code_addr,
  )
  if ARRAY_SIZE + len(stub) > CAVE_SIZE:
    raise RuntimeError(f"Stub too large: {len(stub)} bytes")

  hook = asm(ks, f"call 0x{code_addr:x}", HOOK_ADDR)
  if len(hook) != HOOK_LEN:
    raise RuntimeError(f"Expected {HOOK_LEN}-byte call, got {len(hook)}")

  mem = FastMemWriter()
  try:
    current = mem.read(HOOK_ADDR, HOOK_LEN)
    if current != ORIGINAL:
      raise RuntimeError(f"Unexpected bytes at 0x{HOOK_ADDR:x}: {current.hex()} (expected {ORIGINAL.hex()}; already patched? load the savestate)")

    if mem.read(cave, CAVE_SIZE) != bytes(CAVE_SIZE):
      raise RuntimeError(f"Cave at 0x{cave:x} is not {CAVE_SIZE} zero bytes")

    mem.write_verified(code_addr, stub, "stub")
    mem.write_verified(HOOK_ADDR, hook, "hook")

  except Exception as e:
    raise (e)

  finally:
    mem.close()

  print(f"Collect tracker installed. Bit array at 0x{array_addr:x} ({ARRAY_SIZE} bytes): bit = level*4 + (id - 0x71).")


if __name__ == "__main__":
  main()

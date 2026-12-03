#!/usr/bin/env python3
"""Lock the double jump behind a flag byte in RAM.

In the airborne states the game does:
    0xd4cea  test al,1        ; al = player[9]; bit 0 = double jump already used
    0xd4cec  jnz 0xd5020      ; used -> skip
    0xd4cf2  ...checks the jump button, sets bit 0, enters state 1, plays sound 0x203

The hook replaces the test+jnz (8 bytes) with a jump into a cave that does the same
test, and also skips to 0xd5020 when the flag byte is 0 and esi is the player object.
A locked double jump behaves exactly like one that was already used.

Usage:
    python3 install_dbjump_gate.py <hex_cave_addr> <initial_flag: 0 or 1>

The cave must be 48 zero bytes. Layout: +0 the flag byte (1 = double jump allowed),
+4 the code. Load a savestate with original bytes first.
"""

import sys, os

sys.path.insert(0, ".")
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../lib")))
from fastmem import FastMemWriter # noqa: E402
from keystone import Ks, KS_ARCH_X86, KS_MODE_32 # noqa: E402

HOOK_ADDR = 0x000D4CEA
HOOK_LEN = 8
ORIGINAL = bytes.fromhex("a8010f852e030000")
CONTINUE_ADDR = 0x000D4CF2
CONTINUE_EXPECTED = bytes.fromhex("8b0dd4a84e00")
SKIP_ADDR = 0x000D5020
PLAYER_OBJ_PTR = 0x004EAA04
CAVE_SIZE = 48
FLAG_SIZE = 4


def asm(ks, code, address):
  encoding, _ = ks.asm(code, address)
  return bytes(encoding)


def main():
  if len(sys.argv) < 3:
    print(__doc__)
    sys.exit(1)

  cave = int(sys.argv[1], 16)
  initial = int(sys.argv[2])
  if initial not in (0, 1):
    raise RuntimeError("initial_flag must be 0 or 1")

  flag_addr = cave
  code_addr = cave + FLAG_SIZE

  ks = Ks(KS_ARCH_X86, KS_MODE_32)
  stub = asm(
    ks,
    f"""
        test al, 1
        jnz skip
        cmp esi, dword ptr [0x{PLAYER_OBJ_PTR:x}]
        jne go
        cmp byte ptr [0x{flag_addr:x}], 0
        je skip
    go:
        jmp 0x{CONTINUE_ADDR:x}

    skip:
        jmp 0x{SKIP_ADDR:x}

    """,
    code_addr,
  )
  if FLAG_SIZE + len(stub) > CAVE_SIZE:
    raise RuntimeError(f"Stub too large: {len(stub)} bytes")

  hook = asm(ks, f"jmp 0x{code_addr:x}", HOOK_ADDR)
  hook += b"\x90" * (HOOK_LEN - len(hook))

  mem = FastMemWriter()
  try:
    current = mem.read(HOOK_ADDR, HOOK_LEN)
    if current != ORIGINAL:
      raise RuntimeError(f"Unexpected bytes at 0x{HOOK_ADDR:x}: {current.hex()} (already patched? load the savestate)")

    after = mem.read(CONTINUE_ADDR, len(CONTINUE_EXPECTED))
    if after != CONTINUE_EXPECTED:
      raise RuntimeError(f"Unexpected bytes at 0x{CONTINUE_ADDR:x}: {after.hex()}")

    if mem.read(cave, CAVE_SIZE) != bytes(CAVE_SIZE):
      raise RuntimeError(f"Cave at 0x{cave:x} is not {CAVE_SIZE} zero bytes")

    mem.write_verified(flag_addr, bytes([initial]), "double jump flag")
    mem.write_verified(code_addr, stub, "stub")
    mem.write_verified(HOOK_ADDR, hook, "hook")

  except Exception as e:
    raise (e)

  finally:
    mem.close()

  print(f"Double jump gate installed. Flag byte at 0x{flag_addr:x} (1 = allowed), initial {initial}.")


if __name__ == "__main__":
  main()

#!/usr/bin/env python3
"""Cutscene gate: selected cutscene states never start.

Every cutscene start goes through one store: `mov [g_cutscene_flag], edx` at 0x2038d. The
code above it (0x20362..0x20375) loads the new state from the event record (edx = word &
0xfff), compares it with the current state and skips the start with
    0x20373  cmp edx, eax
    0x20375  jl 0x21400                 ; lower priority than the running cutscene: skip
If the start is skipped the flag stays 0, so the scripted camera and the cutscene's
movement lock never engage.

Hook: the `jl` at 0x20375 (6 bytes). The stub keeps the original `jl` (the flags from the
`cmp` survive the jump into the cave), then skips the start unless bit <state> of the mask
is set (states >= 32 are always skipped), and otherwise continues at 0x2037b.

Usage:
    python3 install_cutscene_gate.py <hex_cave_addr> <hex_initial_mask>

The cave must be 64 zero bytes. Layout: +0 the mask (8 bytes, little endian, bit i =
cutscene state i may start), +8 the code. Mask 0 stops every cutscene, 0xffffffff is the
original behavior. Only the low 32 bits are used.
Load a savestate with original bytes first.
"""

import sys, os

sys.path.insert(0, ".")
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../lib")))
from fastmem import FastMemWriter  # noqa: E402
from keystone import Ks, KS_ARCH_X86, KS_MODE_32  # noqa: E402

HOOK_ADDR = 0x00020375
HOOK_LEN = 6
ORIGINAL = bytes.fromhex("0f8c85100000")  # jl 0x21400
CMP_ADDR = 0x00020373
CMP_EXPECTED = bytes.fromhex("3bd0")  # cmp edx, eax
CONTINUE_ADDR = 0x0002037B
CONTINUE_EXPECTED = bytes.fromhex("53e85fe9ffff")  # push ebx ; call 0x1ece0
SKIP_ADDR = 0x00021400
STATE_LIMIT = 0x20
CAVE_SIZE = 64
MASK_SIZE = 8


def asm(ks, code, address):
  encoding, _ = ks.asm(code, address)
  return bytes(encoding)


def main():
  if len(sys.argv) < 3:
    print(__doc__)
    sys.exit(1)

  cave = int(sys.argv[1], 16)
  mask = int(sys.argv[2], 16)
  if not 0 <= mask < 1 << 32:
    raise RuntimeError("initial mask must fit in 32 bits")

  mask_addr = cave
  code_addr = cave + MASK_SIZE

  ks = Ks(KS_ARCH_X86, KS_MODE_32)
  stub = asm(
    ks,
    f"""
        jl 0x{SKIP_ADDR:x}
        cmp edx, 0x{STATE_LIMIT:x}
        jae skip
        bt dword ptr [0x{mask_addr:x}], edx
        jnc skip
        jmp 0x{CONTINUE_ADDR:x}
    skip:
        jmp 0x{SKIP_ADDR:x}

    """,
    code_addr,
  )
  if MASK_SIZE + len(stub) > CAVE_SIZE:
    raise RuntimeError(f"Stub too large: {len(stub)} bytes")

  hook = asm(ks, f"jmp 0x{code_addr:x}", HOOK_ADDR)
  if len(hook) > HOOK_LEN:
    raise RuntimeError(f"Expected at most a {HOOK_LEN}-byte jmp, got {len(hook)}")

  hook += b"\x90" * (HOOK_LEN - len(hook))

  mem = FastMemWriter()
  try:
    current = mem.read(HOOK_ADDR, HOOK_LEN)
    if current != ORIGINAL:
      raise RuntimeError(f"Unexpected bytes at 0x{HOOK_ADDR:x}: {current.hex()} (already patched? load the savestate)")

    before = mem.read(CMP_ADDR, len(CMP_EXPECTED))
    if before != CMP_EXPECTED:
      raise RuntimeError(f"Unexpected bytes at 0x{CMP_ADDR:x}: {before.hex()}")

    after = mem.read(CONTINUE_ADDR, len(CONTINUE_EXPECTED))
    if after != CONTINUE_EXPECTED:
      raise RuntimeError(f"Unexpected bytes at 0x{CONTINUE_ADDR:x}: {after.hex()}")

    if mem.read(cave, CAVE_SIZE) != bytes(CAVE_SIZE):
      raise RuntimeError(f"Cave at 0x{cave:x} is not {CAVE_SIZE} zero bytes")

    mem.write_verified(mask_addr, mask.to_bytes(MASK_SIZE, "little"), "state mask")
    mem.write_verified(code_addr, stub, "stub")
    mem.write_verified(HOOK_ADDR, hook, "hook")

  finally:
    mem.close()

  print(f"Cutscene gate installed. Mask at 0x{mask_addr:x} (bit i = cutscene state i may start).")


if __name__ == "__main__":
  main()

#!/usr/bin/env python3
"""Only allow loading levels whose bit is set in a mask in RAM.

Hook: the first two instructions of LoadLevel (0xbd010):
    mov eax,[esp+4] ; lea ecx,[eax-0x18]

The cave tests bit <raw id> of a 64-bit mask for ids below 0x24 (so the boss-rush
ids 24..27 have their own bits, separate from the x-4 stages they load). If the
bit is clear, the argument is replaced by <fallback_id> before the original code
continues. Ids >= 0x24 are never gated.

Usage:
    python3 install_level_gate.py <hex_cave_addr> <fallback_id> <hex_initial_mask>

The cave must be 64 zero bytes. Layout: +0 the mask (8 bytes, little endian, bit i =
raw id i unlocked), +8 the code. The AP client unlocks a level by setting its
bit at <cave>. Load a savestate with original bytes first.
"""

import sys, os

sys.path.insert(0, ".")
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../lib")))
from fastmem import FastMemWriter # noqa: E402
from keystone import Ks, KS_ARCH_X86, KS_MODE_32 # noqa: E402

HOOK_ADDR = 0x000BD010
HOOK_LEN = 7
RETURN_ADDR = 0x000BD017
ORIGINAL = bytes.fromhex("8b4424048d48e8")
GATE_LIMIT = 0x24
CAVE_SIZE = 64
MASK_SIZE = 8


def asm(ks, code, address):
  encoding, _ = ks.asm(code, address)
  return bytes(encoding)


def main():
  if len(sys.argv) < 4:
    print(__doc__)
    sys.exit(1)

  cave = int(sys.argv[1], 16)
  fallback = int(sys.argv[2], 0)
  mask = int(sys.argv[3], 16)
  if not 0 <= mask < 1 << 64:
    raise RuntimeError("initial mask must fit in 64 bits")

  if not 0 <= fallback < 0x100:
    raise RuntimeError("fallback_id must be a small level id")

  mask_addr = cave
  code_addr = cave + MASK_SIZE

  ks = Ks(KS_ARCH_X86, KS_MODE_32)
  stub = asm(
    ks,
    f"""
        mov eax, dword ptr [esp + 4]
        cmp eax, 0x{GATE_LIMIT:x}
        jae allow
        mov ecx, eax
        bt dword ptr [0x{mask_addr:x}], ecx
        jc allow
        mov eax, {fallback}
        mov dword ptr [esp + 4], eax
    allow:
        lea ecx, [eax - 0x18]
        jmp 0x{RETURN_ADDR:x}

    """,
    code_addr,
  )
  if MASK_SIZE + len(stub) > CAVE_SIZE:
    raise RuntimeError(f"Stub too large: {len(stub)} bytes")

  hook = asm(ks, f"jmp 0x{code_addr:x}", HOOK_ADDR)
  hook += b"\x90" * (HOOK_LEN - len(hook))

  mem = FastMemWriter()
  try:
    current = mem.read(HOOK_ADDR, HOOK_LEN)
    if current != ORIGINAL:
      raise RuntimeError(f"Unexpected bytes at 0x{HOOK_ADDR:x}: {current.hex()} (already patched? load the savestate)")

    if mem.read(cave, CAVE_SIZE) != bytes(CAVE_SIZE):
      raise RuntimeError(f"Cave at 0x{cave:x} is not {CAVE_SIZE} zero bytes")

    mem.write_verified(mask_addr, mask.to_bytes(MASK_SIZE, "little"), "unlock mask")
    mem.write_verified(code_addr, stub, "stub")
    mem.write_verified(HOOK_ADDR, hook, "hook")

  except Exception as e:
    raise (e)

  finally:
    mem.close()

  print(f"Level gate installed. Mask at 0x{mask_addr:x} (bit i = raw id i unlocked), fallback id {fallback}.")


if __name__ == "__main__":
  main()

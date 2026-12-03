#!/usr/bin/env python3
"""Level select gate: selecting a locked level does nothing.

The menu code at 0x1a32d reads the selected level id from [0x9e70f0] and then
(0x1a335..0x1a34d) copies it into [0x509ce8] (the level to load) and sets
[0x5098c4] = 9 and [0x9e7030] = 8. For ids below 0x24 whose bit is clear in the
unlock mask, the cave skips those three stores and jumps to the function's
epilogue (0x1a34e), so no load is ever requested.

Hook: `mov eax,[0x9e70f0]` at 0x1a32d (5 bytes).

Usage:
    python3 install_level_select_gate.py <hex_cave_addr> <hex_initial_mask>

The cave must be 64 zero bytes. Layout: +0 the mask (8 bytes, little endian, bit i =
level id i unlocked), +8 the code. The AP client unlocks a level by setting its
bit at <cave>. Load a savestate with original bytes first (this replaces the
LoadLevel-entry gate; do not install both).
"""

import sys, os

sys.path.insert(0, ".")
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../lib")))
from fastmem import FastMemWriter # noqa: E402
from keystone import Ks, KS_ARCH_X86, KS_MODE_32 # noqa: E402

HOOK_ADDR = 0x0001A32D
HOOK_LEN = 5
ORIGINAL = bytes.fromhex("a1f0709e00")
CONTINUE_ADDR = 0x0001A332
CONTINUE_EXPECTED = bytes.fromhex("83c410a3e89c5000")
EPILOGUE_ADDR = 0x0001A34E
EPILOGUE_EXPECTED = bytes.fromhex("5e5d5b83c40c")
SELECTED_ADDR = 0x009E70F0
GATE_LIMIT = 0x25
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
  if not 0 <= mask < 1 << 64:
    raise RuntimeError("initial mask must fit in 64 bits")

  mask_addr = cave
  code_addr = cave + MASK_SIZE

  ks = Ks(KS_ARCH_X86, KS_MODE_32)
  stub = asm(
    ks,
    f"""
        mov eax, dword ptr [0x{SELECTED_ADDR:x}]
        cmp eax, 0x{GATE_LIMIT:x}
        jae allow
        bt dword ptr [0x{mask_addr:x}], eax
        jc allow
        add esp, 0x10
        jmp 0x{EPILOGUE_ADDR:x}
    allow:
        jmp 0x{CONTINUE_ADDR:x}

    """,
    code_addr,
  )
  if MASK_SIZE + len(stub) > CAVE_SIZE:
    raise RuntimeError(f"Stub too large: {len(stub)} bytes")

  hook = asm(ks, f"jmp 0x{code_addr:x}", HOOK_ADDR)
  if len(hook) != HOOK_LEN:
    raise RuntimeError(f"Expected {HOOK_LEN}-byte jmp, got {len(hook)}")

  mem = FastMemWriter()
  try:
    current = mem.read(HOOK_ADDR, HOOK_LEN)
    if current != ORIGINAL:
      raise RuntimeError(f"Unexpected bytes at 0x{HOOK_ADDR:x}: {current.hex()} (already patched? load the savestate)")

    after = mem.read(CONTINUE_ADDR, len(CONTINUE_EXPECTED))
    if after != CONTINUE_EXPECTED:
      raise RuntimeError(f"Unexpected bytes at 0x{CONTINUE_ADDR:x}: {after.hex()}")

    epilogue = mem.read(EPILOGUE_ADDR, len(EPILOGUE_EXPECTED))
    if epilogue != EPILOGUE_EXPECTED:
      raise RuntimeError(f"Unexpected bytes at 0x{EPILOGUE_ADDR:x}: {epilogue.hex()}")

    if mem.read(cave, CAVE_SIZE) != bytes(CAVE_SIZE):
      raise RuntimeError(f"Cave at 0x{cave:x} is not {CAVE_SIZE} zero bytes")

    mem.write_verified(mask_addr, mask.to_bytes(MASK_SIZE, "little"), "unlock mask")
    mem.write_verified(code_addr, stub, "stub")
    mem.write_verified(HOOK_ADDR, hook, "hook")

  except Exception as e:
    raise (e)

  finally:
    mem.close()

  print(f"Level select gate installed. Mask at 0x{mask_addr:x} (bit i = level id i unlocked).")


if __name__ == "__main__":
  main()

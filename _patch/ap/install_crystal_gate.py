#!/usr/bin/env python3
"""Only spawn unlocked crystal types.

The crystal drop picks its item type at 0xc5cb5:
    cdq; mov ecx, 6; idiv ecx; add edx, 0x59        ; type = random % 6 + 0x59
and then calls the spawn function with it (push edx; ...; call 0xc54f0; mov esi, eax;
test esi, esi; jz 0xc5dd3 = the spawn failed path).

Hook: those 11 bytes are replaced by a jmp into a cave (nop padded). The stub reads the
mask at the start of the cave (bit i = type 0x59 + i is allowed, bits 0..5), counts the
allowed types and picks one of them uniformly with random % count. The random value is
the eax the original code started with. If no type is allowed the stub makes the drop
behave like a failed spawn: esi = 0 and a jump to 0xc5dd3 (the stack depth there is the
same as at the hook, since the pushes for the call come after the hooked bytes).

eax, ecx, edx and esi are free at the hook: the code after it overwrites edx, and eax and
esi (the call result) before reading them. ebx (the owner) is left alone.

Usage:
    python3 install_crystal_gate.py <hex_cave_addr> <hex_initial_mask>

The cave must be 96 zero bytes. Layout: +0 the mask (4 bytes, little endian, bits 0..5),
+8 the code. The AP client unlocks a crystal by setting its bit at <cave>.
Load a savestate with original bytes first.
"""

import sys, os

sys.path.insert(0, ".")
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../lib")))
from fastmem import FastMemWriter # noqa: E402
from keystone import Ks, KS_ARCH_X86, KS_MODE_32 # noqa: E402

HOOK_ADDR = 0x000C5CB5
HOOK_LEN = 11
RETURN_ADDR = HOOK_ADDR + HOOK_LEN
FAIL_ADDR = 0x000C5DD3
BASE_TYPE = 0x59
CRYSTAL_COUNT = 6
CAVE_SIZE = 96
MASK_SIZE = 4
CODE_OFFSET = 8
# the hooked bytes and everything up to and including the spawn-failed `jz`
EXPECTED = bytes.fromhex("99b906000000f7f983c259528d5424245253e824f8ffff8bf083c40c85f60f84fa000000")


def asm(ks, code, address):
  encoding, _ = ks.asm(code, address)
  return bytes(encoding)


def main():
  if len(sys.argv) < 3:
    print(__doc__)
    sys.exit(1)

  cave = int(sys.argv[1], 16)
  mask = int(sys.argv[2], 16)
  if mask & ~((1 << CRYSTAL_COUNT) - 1):
    raise RuntimeError(f"initial mask 0x{mask:x} has bits outside the {CRYSTAL_COUNT} crystal types")

  code_addr = cave + CODE_OFFSET
  ks = Ks(KS_ARCH_X86, KS_MODE_32)
  stub = asm(
    ks,
    f"""
        mov esi, dword ptr [0x{cave:x}]
        and esi, 0x{(1 << CRYSTAL_COUNT) - 1:x}
        jz none
        push eax
        mov edx, esi
        xor ecx, ecx
    count:
        inc ecx
        lea eax, [edx - 1]
        and edx, eax
        jnz count
        pop eax
        xor edx, edx
        div ecx
    find:
        bsf eax, esi
        test edx, edx
        jz picked
        dec edx
        lea ecx, [esi - 1]
        and esi, ecx
        jmp find
    picked:
        lea edx, [eax + 0x{BASE_TYPE:x}]
        jmp 0x{RETURN_ADDR:x}
    none:
        xor esi, esi
        jmp 0x{FAIL_ADDR:x}
    """,
    code_addr,
  )
  if CODE_OFFSET + len(stub) > CAVE_SIZE:
    raise RuntimeError(f"Stub too large: {len(stub)} bytes")

  hook = asm(ks, f"jmp 0x{code_addr:x}", HOOK_ADDR)
  hook += b"\x90" * (HOOK_LEN - len(hook))

  mem = FastMemWriter()
  try:
    current = mem.read(HOOK_ADDR, len(EXPECTED))
    if current != EXPECTED:
      raise RuntimeError(f"Unexpected bytes at 0x{HOOK_ADDR:x}: {current.hex()} (expected {EXPECTED.hex()}; already patched? load the savestate)")

    if mem.read(cave, CAVE_SIZE) != bytes(CAVE_SIZE):
      raise RuntimeError(f"Cave at 0x{cave:x} is not {CAVE_SIZE} zero bytes")

    mem.write_verified(cave, mask.to_bytes(MASK_SIZE, "little"), "crystal mask")
    mem.write_verified(code_addr, stub, "stub")
    mem.write_verified(HOOK_ADDR, hook, "hook")

  finally:
    mem.close()

  print(f"Crystal gate installed. Mask at 0x{cave:x} (bit i = type 0x{BASE_TYPE:x}+i allowed).")


if __name__ == "__main__":
  main()

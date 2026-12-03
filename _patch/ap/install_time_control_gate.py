#!/usr/bin/env python3
"""Time control gate: each time control can be disabled separately.

The time control function (prologue at 0x0a6570) dispatches on the requested mode in
[0x509724] (1..6) through a jump table. An out of range request takes the `ja` at
0x0a659e straight to the function's exit at 0x0a6a41 and does nothing. Each valid case
stores its mode in the current mode variable [0x509728] and then does its setup (sounds,
effects, state resets). The five store sites (found by write-watching [0x509728]):
    pause 0x0a65bc  mov dword [0x509728], 1
    slow  0x0a663b  mov dword [0x509728], 2
    ff    0x0a66cf  mov dword [0x509728], 3
    rew   0x0a675c  mov [0x509728], esi   (esi = 5)
    rec   0x0a6855  mov dword [0x509728], 6

Hook: each store is replaced by a `jmp` into the cave (nop padded). The stub does
`test byte [mask], 1 << mode`. If the bit is clear it jumps to the function's exit, exactly
like an out of range request (no mode change, no sounds, no setup). Otherwise it runs the
original store unchanged and continues after it. The stack at every hook site is the same
as at the out of range `ja` (nothing pushed yet), so the jump to the exit is balanced.

Usage:
    python3 install_time_control_gate.py <hex_cave_addr> <hex_initial_mask>

The cave must be 160 zero bytes. Layout: +0 the mask (8 bytes, little endian, bit i =
mode i allowed), +8 the code. The AP client unlocks a control by setting its bit at
<cave>. Bits: pause 0x02, slow 0x04, ff 0x08, rew 0x20, rec 0x40 (all = 0x6e).
Load a savestate with original bytes first (this replaces the earlier store-skipping
version of this patch; do not install both).
"""

import sys, os

sys.path.insert(0, ".")
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../lib")))
from fastmem import FastMemWriter  # noqa: E402
from keystone import Ks, KS_ARCH_X86, KS_MODE_32  # noqa: E402

CAVE_SIZE = 160
MASK_SIZE = 8

# the out of range `ja` of the dispatch; its target (0xa659e + 6 + 0x49d) is the exit
EXIT_JA_ADDR = 0x000A659E
EXIT_JA_EXPECTED = bytes.fromhex("0f879d040000")
EXIT_ADDR = 0x000A6A41

# (name, mode, hook addr, original bytes at hook, expected bytes right after them)
SITES = [
  ("pause", 1, 0x000A65BC, bytes.fromhex("c7052897500001000000"), bytes.fromhex("a3ace36200")),
  ("slow", 2, 0x000A663B, bytes.fromhex("c7052897500002000000"), bytes.fromhex("8915ace36200")),
  ("ff", 3, 0x000A66CF, bytes.fromhex("c7052897500003000000"), bytes.fromhex("890dace36200")),
  ("rew", 5, 0x000A675C, bytes.fromhex("893528975000"), bytes.fromhex("a3ace36200")),
  ("rec", 6, 0x000A6855, bytes.fromhex("c7052897500006000000"), bytes.fromhex("890dace36200")),
]


def asm(ks, code, address):
  encoding, _ = ks.asm(code, address)
  return bytes(encoding)


def main():
  if len(sys.argv) < 3:
    print(__doc__)
    sys.exit(1)

  cave = int(sys.argv[1], 16)
  mask = int(sys.argv[2], 16)
  all_bits = 0
  for _, mode, _, _, _ in SITES:
    all_bits |= 1 << mode

  if mask & ~all_bits:
    raise RuntimeError(f"initial mask 0x{mask:x} has bits outside the controlled modes (0x{all_bits:x})")

  mask_addr = cave
  ks = Ks(KS_ARCH_X86, KS_MODE_32)

  stubs = []
  hooks = []
  cursor = cave + MASK_SIZE
  for name, mode, hook_addr, original, _ in SITES:
    continue_addr = hook_addr + len(original)

    test = asm(ks, f"test byte ptr [0x{mask_addr:x}], 0x{1 << mode:x}", cursor)
    exit_jz = asm(ks, f"jz 0x{EXIT_ADDR:x}", cursor + len(test))  # bit clear: locked
    back = asm(ks, f"jmp 0x{continue_addr:x}", cursor + len(test) + len(exit_jz) + len(original))
    stub = test + exit_jz + original + back

    hook = asm(ks, f"jmp 0x{cursor:x}", hook_addr)
    if len(hook) > len(original):
      raise RuntimeError(f"{name}: hook is {len(hook)} bytes, original is only {len(original)}")

    hook += b"\x90" * (len(original) - len(hook))

    stubs.append((name, cursor, stub))
    hooks.append((name, hook_addr, hook))
    cursor += len(stub)

  if cursor - cave > CAVE_SIZE:
    raise RuntimeError(f"Stubs too large: {cursor - cave} bytes")

  mem = FastMemWriter()
  try:
    ja = mem.read(EXIT_JA_ADDR, len(EXIT_JA_EXPECTED))
    if ja != EXIT_JA_EXPECTED:
      raise RuntimeError(f"Unexpected bytes at 0x{EXIT_JA_ADDR:x}: {ja.hex()}")

    for name, _, hook_addr, original, following in SITES:
      current = mem.read(hook_addr, len(original))
      if current != original:
        raise RuntimeError(f"{name}: unexpected bytes at 0x{hook_addr:x}: {current.hex()} (already patched? load the savestate)")

      after_addr = hook_addr + len(original)
      after = mem.read(after_addr, len(following))
      if after != following:
        raise RuntimeError(f"{name}: unexpected bytes at 0x{after_addr:x}: {after.hex()}")


    if mem.read(cave, CAVE_SIZE) != bytes(CAVE_SIZE):
      raise RuntimeError(f"Cave at 0x{cave:x} is not {CAVE_SIZE} zero bytes")

    mem.write_verified(mask_addr, mask.to_bytes(MASK_SIZE, "little"), "unlock mask")
    for name, addr, stub in stubs:
      mem.write_verified(addr, stub, f"{name} stub")

    for name, addr, hook in hooks:
      mem.write_verified(addr, hook, f"{name} hook")


  finally:
    mem.close()

  print(f"Time control gate installed. Mask at 0x{mask_addr:x} (bit = mode: pause 1, slow 2, ff 3, rew 5, rec 6; set = allowed).")


if __name__ == "__main__":
  main()

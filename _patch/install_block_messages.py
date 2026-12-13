#!/usr/bin/env python3
"""Suppress in-game message boxes except the ones raised from allowed callers.

Hook: the entry of the message function FUN_00026100 at 0x26100. Its first
instructions are `push 0; push 0x256a0` (7 bytes, position independent). They are
replaced by a jmp into a cave that checks the return address [esp]: if it is one of
ALLOWED_CALLERS the displaced instructions run and the function continues at 0x26107,
otherwise the stub returns at once with eax = 0 (cdecl, the caller cleans the stack).

Usage:
    python3 install_block_messages.py <hex_cave_addr>

The cave must be 64 zero bytes. Load a savestate with original bytes first.
To keep another message, find its return address with callers.py 0x26100 and add it to
ALLOWED_CALLERS.
"""

import sys, os

sys.path.insert(0, ".")
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../lib")))
from fastmem import FastMemWriter # noqa: E402
from keystone import Ks, KS_ARCH_X86, KS_MODE_32 # noqa: E402

HOOK_ADDR = 0x00026100
HOOK_LEN = 7
RETURN_ADDR = HOOK_ADDR + HOOK_LEN
ORIGINAL = bytes.fromhex("6a0068a0560200")
CAVE_SIZE = 64
ALLOWED_CALLERS = [0x000A8421, 0x000AD223, 0x000AD258]


def asm(ks, code, address):
  encoding, _ = ks.asm(code, address)
  return bytes(encoding)


def main():
  if len(sys.argv) < 2:
    print(__doc__)
    sys.exit(1)

  cave = int(sys.argv[1], 16)

  checks = "".join(f"cmp dword ptr [esp], 0x{caller:x}\n je original\n" for caller in ALLOWED_CALLERS)
  ks = Ks(KS_ARCH_X86, KS_MODE_32)
  stub = asm(
    ks,
    f"""
        {checks}
        xor eax, eax
        ret
    original:
        push 0
        push 0x256a0
        jmp 0x{RETURN_ADDR:x}
    """,
    cave,
  )
  if len(stub) > CAVE_SIZE:
    raise RuntimeError(f"Stub too large: {len(stub)} bytes")

  hook = asm(ks, f"jmp 0x{cave:x}", HOOK_ADDR)
  hook += b"\x90" * (HOOK_LEN - len(hook))

  mem = FastMemWriter()
  try:
    current = mem.read(HOOK_ADDR, HOOK_LEN)
    if current != ORIGINAL:
      raise RuntimeError(f"Unexpected bytes at 0x{HOOK_ADDR:x}: {current.hex()} (expected {ORIGINAL.hex()}; already patched? load the savestate)")

    if mem.read(cave, CAVE_SIZE) != bytes(CAVE_SIZE):
      raise RuntimeError(f"Cave at 0x{cave:x} is not {CAVE_SIZE} zero bytes")

    mem.write_verified(cave, stub, "stub")
    mem.write_verified(HOOK_ADDR, hook, "hook")

  finally:
    mem.close()

  print(f"Message block installed. Allowed callers: {', '.join(hex(c) for c in ALLOWED_CALLERS)}.")


if __name__ == "__main__":
  main()

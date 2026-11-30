#!/usr/bin/env python3
"""Shop purchase tracker: upgrades and sweepers become checks instead of effects.

Hook A: 0xe4ec0, the `jmp [esi*4+0xe537c]` that applies a purchase's effect
(esi = item type 0..3). Type 0 (retry) runs normally. Types 1..3 (retryHolder,
timeHolder, moreTrash) log an event and skip the effect.

Hook B: 0xe4f2b, `add esp,0x10 ; mov [edi+0x40],al` in the sweeper purchase.
Logs an event (arg = sweeper variant id) and skips the store, so the sweeper is
not equipped.

Events go into a ring buffer: a 16-bit word per event, low byte = kind
(1 retryHolder, 2 timeHolder, 3 moreTrash, 0x10 sweeper), high byte = arg
(sweeper variant id, otherwise 0).

Usage:
    python3 install_shop_tracker.py <hex_cave_addr>

The cave must be 192 zero bytes. Layout: +0 write count (u32), +4 ring of 16
words (32 bytes), +36 the code. The client reads the count, then the words
for events [last_count, count). Load a savestate with original bytes first.
"""

import sys, os

sys.path.insert(0, ".")
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../lib")))
from fastmem import FastMemWriter # noqa: E402
from keystone import Ks, KS_ARCH_X86, KS_MODE_32 # noqa: E402

DISPATCH_ADDR = 0x000E4EC0
DISPATCH_LEN = 7
DISPATCH_ORIGINAL = bytes.fromhex("ff24b57c530e00")
JUMP_TABLE = 0x000E537C
EXIT_ADDR = 0x000E4FFC
SWEEPER_ADDR = 0x000E4F2B
SWEEPER_LEN = 6
SWEEPER_ORIGINAL = bytes.fromhex("83c410884740")
SWEEPER_CONTINUE = 0x000E4F31
SWEEPER_KIND = 0x10
CAVE_SIZE = 192
HEADER_SIZE = 36


def asm(ks, code, address):
  encoding, _ = ks.asm(code, address)
  return bytes(encoding)


def main():
  if len(sys.argv) < 2:
    print(__doc__)
    sys.exit(1)

  cave = int(sys.argv[1], 16)
  count_addr = cave
  ring_addr = cave + 4
  code_addr = cave + HEADER_SIZE

  ks = Ks(KS_ARCH_X86, KS_MODE_32)
  dispatch_stub = asm(
    ks,
    f"""
        test esi, esi
        jnz record
        jmp dword ptr [esi*4 + 0x{JUMP_TABLE:x}]
    record:
        pushfd
        pushad
        mov eax, dword ptr [0x{count_addr:x}]
        and eax, 15
        mov ecx, esi
        mov word ptr [0x{ring_addr:x} + eax*2], cx
        inc dword ptr [0x{count_addr:x}]
        popad
        popfd
        mov edi, dword ptr [esp + 0x10]
        jmp 0x{EXIT_ADDR:x}

    """,
    code_addr,
  )
  sweeper_addr = code_addr + len(dispatch_stub)
  sweeper_stub = asm(
    ks,
    f"""
        pushfd
        pushad
        mov ecx, eax
        and ecx, 0xff
        shl ecx, 8
        or ecx, 0x{SWEEPER_KIND:x}
        mov eax, dword ptr [0x{count_addr:x}]
        and eax, 15
        mov word ptr [0x{ring_addr:x} + eax*2], cx
        inc dword ptr [0x{count_addr:x}]
        popad
        popfd
        add esp, 0x10
        jmp 0x{SWEEPER_CONTINUE:x}
    """,
    sweeper_addr,
  )
  if HEADER_SIZE + len(dispatch_stub) + len(sweeper_stub) > CAVE_SIZE:
    raise RuntimeError("Stubs too large for the cave")

  dispatch_hook = asm(ks, f"jmp 0x{code_addr:x}", DISPATCH_ADDR)
  dispatch_hook += b"\x90" * (DISPATCH_LEN - len(dispatch_hook))
  sweeper_hook = asm(ks, f"jmp 0x{sweeper_addr:x}", SWEEPER_ADDR)
  sweeper_hook += b"\x90" * (SWEEPER_LEN - len(sweeper_hook))

  mem = FastMemWriter()
  try:
    current = mem.read(DISPATCH_ADDR, DISPATCH_LEN)
    if current != DISPATCH_ORIGINAL:
      raise RuntimeError(f"Unexpected bytes at 0x{DISPATCH_ADDR:x}: {current.hex()} (already patched? load the savestate)")

    current = mem.read(SWEEPER_ADDR, SWEEPER_LEN)
    if current != SWEEPER_ORIGINAL:
      raise RuntimeError(f"Unexpected bytes at 0x{SWEEPER_ADDR:x}: {current.hex()} (already patched? load the savestate)")

    if mem.read(cave, CAVE_SIZE) != bytes(CAVE_SIZE):
      raise RuntimeError(f"Cave at 0x{cave:x} is not {CAVE_SIZE} zero bytes")

    mem.write_verified(code_addr, dispatch_stub, "dispatch stub")
    mem.write_verified(sweeper_addr, sweeper_stub, "sweeper stub")
    mem.write_verified(DISPATCH_ADDR, dispatch_hook, "dispatch hook")
    mem.write_verified(SWEEPER_ADDR, sweeper_hook, "sweeper hook")

  except Exception as e:
    raise (e)

  finally:
    mem.close()

  print(f"Shop tracker installed. Event count at 0x{count_addr:x}, ring at 0x{ring_addr:x} (16 words).")


if __name__ == "__main__":
  main()

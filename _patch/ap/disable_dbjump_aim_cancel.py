#!/usr/bin/env python3
"""Keep the aim flag on when you double jump.

After the double-jump sound the game does:
    0xd4d3d  mov al,[esi+4]            ; aim flag
    0xd4d43  cmp al,1
    0xd4d45  jne 0xd5024               ; 0f 85 d9 02 00 00
    0xd4d4b  mov byte [esi+4],0        ; cancels the aim
    0xd4d4f  mov word [esi+0x56],0
    0xd4d53  jmp 0xd5024

This turns the jne into an unconditional jmp 0xd5024 (e9 da 02 00 00 + a nop), so the
cancel never runs and an aim started before the jump can still shoot on release.

Usage:
    python3 disable_dbjump_aim_cancel.py

Needs the ORIGINAL bytes: load a savestate from before this patch.
"""

import sys, os

sys.path.insert(0, ".")
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../lib")))
from fastmem import FastMemWriter # noqa: E402

CONTEXT_ADDR = 0x000D4D3D
CONTEXT_EXPECTED = bytes.fromhex("8a460483c4103c010f85d9020000c646040066896e56e9cc020000")
PATCH_ADDR = 0x000D4D45
PATCH_ORIGINAL = bytes.fromhex("0f85d9020000")
TARGET = 0x000D5024
JMP_END = PATCH_ADDR + 5
PATCH_NEW = b"\xe9" + (TARGET - JMP_END).to_bytes(4, "little") + b"\x90"


def main():
  mem = FastMemWriter()
  try:
    context = mem.read(CONTEXT_ADDR, len(CONTEXT_EXPECTED))
    if context != CONTEXT_EXPECTED:
      raise RuntimeError(f"Unexpected bytes at 0x{CONTEXT_ADDR:x}: {context.hex()} (already patched? load the savestate)")

    mem.write_verified(PATCH_ADDR, PATCH_NEW, "double jump keeps aim")

  except Exception as e:
    raise (e)

  finally:
    mem.close()

  print("Double jump no longer cancels the aim.")


if __name__ == "__main__":
  main()

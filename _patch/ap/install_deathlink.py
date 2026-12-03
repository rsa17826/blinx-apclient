#!/usr/bin/env python3
"""DeathLink hooks: report lost lives, and make a received death cost one life.

How the game loses a life (from the dumps): in the death case at 0xd679e it does
    dec dword [0x5097ec]            ; lives
    jns rewind
    call 0xa2450                    ; negative lives: game over, 0xc2910 is NOT called
    jmp exit
  rewind:
    push (int16)[0x4eaa7e] + 0x3c   ; the argument (esi = 0x4eaa20 there)
    call 0xc2910                    ; the lose-life rewind (sets time-control request 4)
    add esp, 4
The decrement is in the caller, not in 0xc2910, so a received death has to do it too.

Send hook: the `dec` at 0xd679e (only reached when mode != 6). The stub does
`inc dword [cave+4]` first and then the original `dec`, so the flags the following
`jns` reads are the dec's. This also covers the game-over death.

Receive hook: the `call 0xa6570` at 0xaaa73 in the per-frame update. If the receive flag
at [cave] is nonzero the stub clears it, then does what the death case does (decrement
lives, call 0xc2910 with the same argument) and then runs the original call, which
consumes the request in the same frame. Received deaths bypass the send hook, so they
are never echoed back.

Usage:
    python3 install_deathlink.py <hex_cave_addr> <gameover|ignore>

The last argument says what a received death does with no lives left (lives == 0):
    gameover  decrement to -1 and call the game over function, like a real death
    ignore    clear the flag and do nothing

The cave must be 128 zero bytes. Layout: +0 receive flag (dword; the client writes 1
to deliver a death, the stub clears it), +4 send counter (dword; the client polls it and
sends a DeathLink whenever it increases), +8..+15 unused, +16 the code.
The client should only set the flag while a level is running and the player is alive.
Load a savestate with original bytes first.
"""

import sys, os

sys.path.insert(0, ".")
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../lib")))
from fastmem import FastMemWriter # noqa: E402
from keystone import Ks, KS_ARCH_X86, KS_MODE_32 # noqa: E402

CAVE_SIZE = 128
HEADER_SIZE = 16
FLAG_OFFSET = 0
COUNTER_OFFSET = 4

LIVES_ADDR = 0x005097EC
ARG_SRC_ADDR = 0x004EAA7E  # int16 at [esi+0x5e], esi = 0x4eaa20 in the death case
ARG_BIAS = 0x3C
REWIND_FN = 0x000C2910
GAME_OVER_FN = 0x000A2450
TIME_CONTROL_FN = 0x000A6570

SEND_HOOK_ADDR = 0x000D679E
SEND_ORIGINAL = bytes.fromhex("ff0dec975000")  # dec dword [0x5097ec]
SEND_CONTINUE_ADDR = 0x000D67A4
SEND_CONTINUE_EXPECTED = bytes.fromhex("790a")  # jns rewind
# game over call, jmp exit, then the arg setup and the call to 0xc2910 this patch copies
DEATH_CODE_ADDR = 0x000D67A6
DEATH_CODE_EXPECTED = bytes.fromhex("e8a5bcfcff" "e9410a0000" "0fbf4e5e83c13c51e853c1feff")

RECV_HOOK_ADDR = 0x000AAA73
RECV_ORIGINAL = bytes.fromhex("e8f8baffff")  # call 0xa6570
RECV_CONTINUE_ADDR = 0x000AAA78
RECV_CONTINUE_EXPECTED = bytes.fromhex("e8f35effff")  # call 0xa0970


def asm(ks, code, address):
  encoding, _ = ks.asm(code, address)
  return bytes(encoding)


def main():
  if len(sys.argv) < 3:
    print(__doc__)
    sys.exit(1)

  cave = int(sys.argv[1], 16)
  last_life = sys.argv[2]
  if last_life not in ("gameover", "ignore"):
    raise RuntimeError(f"last life behavior must be gameover or ignore, got {last_life!r}")

  flag_addr = cave + FLAG_OFFSET
  counter_addr = cave + COUNTER_OFFSET
  ks = Ks(KS_ARCH_X86, KS_MODE_32)

  # send stub
  send_addr = cave + HEADER_SIZE
  inc = asm(ks, f"inc dword ptr [0x{counter_addr:x}]", send_addr)
  send_back = asm(ks, f"jmp 0x{SEND_CONTINUE_ADDR:x}", send_addr + len(inc) + len(SEND_ORIGINAL))
  send_stub = inc + SEND_ORIGINAL + send_back

  # receive stub
  recv_addr = send_addr + len(send_stub)
  if last_life == "gameover":
    lives_check = f"""
        dec dword ptr [0x{LIVES_ADDR:x}]
        js game_over"""
    game_over_block = f"""
    game_over:
        call 0x{GAME_OVER_FN:x}"""
  else:
    lives_check = f"""
        cmp dword ptr [0x{LIVES_ADDR:x}], 0
        jle normal
        dec dword ptr [0x{LIVES_ADDR:x}]"""
    game_over_block = ""

  recv_stub = asm(
    ks,
    f"""
        cmp dword ptr [0x{flag_addr:x}], 0
        je normal
        mov dword ptr [0x{flag_addr:x}], 0
        {lives_check}
        movsx ecx, word ptr [0x{ARG_SRC_ADDR:x}]
        add ecx, 0x{ARG_BIAS:x}
        push ecx
        call 0x{REWIND_FN:x}
        add esp, 4
        jmp normal
        {game_over_block}
    normal:
        call 0x{TIME_CONTROL_FN:x}
        jmp 0x{RECV_CONTINUE_ADDR:x}
    """,
    recv_addr,
  )

  used = recv_addr + len(recv_stub) - cave
  if used > CAVE_SIZE:
    raise RuntimeError(f"Stubs too large: {used} bytes")

  send_hook = asm(ks, f"jmp 0x{send_addr:x}", SEND_HOOK_ADDR)
  if len(send_hook) > len(SEND_ORIGINAL):
    raise RuntimeError(f"send hook is {len(send_hook)} bytes, original is only {len(SEND_ORIGINAL)}")
  send_hook += b"\x90" * (len(SEND_ORIGINAL) - len(send_hook))

  recv_hook = asm(ks, f"jmp 0x{recv_addr:x}", RECV_HOOK_ADDR)
  if len(recv_hook) != len(RECV_ORIGINAL):
    raise RuntimeError(f"recv hook is {len(recv_hook)} bytes, original is {len(RECV_ORIGINAL)}")

  mem = FastMemWriter()
  try:
    checks = [
      ("send hook", SEND_HOOK_ADDR, SEND_ORIGINAL),
      ("send continue", SEND_CONTINUE_ADDR, SEND_CONTINUE_EXPECTED),
      ("death code", DEATH_CODE_ADDR, DEATH_CODE_EXPECTED),
      ("receive hook", RECV_HOOK_ADDR, RECV_ORIGINAL),
      ("receive continue", RECV_CONTINUE_ADDR, RECV_CONTINUE_EXPECTED),
    ]
    for name, addr, expected in checks:
      current = mem.read(addr, len(expected))
      if current != expected:
        raise RuntimeError(f"{name}: unexpected bytes at 0x{addr:x}: {current.hex()} (already patched? load the savestate)")

    if mem.read(cave, CAVE_SIZE) != bytes(CAVE_SIZE):
      raise RuntimeError(f"Cave at 0x{cave:x} is not {CAVE_SIZE} zero bytes")

    mem.write_verified(send_addr, send_stub, "send stub")
    mem.write_verified(recv_addr, recv_stub, "receive stub")
    mem.write_verified(SEND_HOOK_ADDR, send_hook, "send hook")
    mem.write_verified(RECV_HOOK_ADDR, recv_hook, "receive hook")

  finally:
    mem.close()

  print(f"DeathLink installed ({last_life}). Receive flag at 0x{flag_addr:x}, send counter at 0x{counter_addr:x}.")


if __name__ == "__main__":
  main()

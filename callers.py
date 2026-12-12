#!/usr/bin/env python3
"""Log calls to a function: return address, first stack argument and eax.

Usage:
    python3 callers.py <hex_entry> <num_hits> [<hex_addr>!=<hex_value> | <hex_addr>==<hex_value>] [--ret-offset=<hex>]

Sets a software breakpoint at the function's entry; the guest halts at each hit.
Do the thing you want to observe (start a level, die, finish it, quit to the
menu) while it runs. Ctrl-C ends early. The first stack argument is
[esp+4] at entry, which is the first pushed argument for a cdecl call.

The optional condition reads the dword at <hex_addr> on every halt. Hits that don't
satisfy it are resumed immediately and not logged or counted, so <num_hits> only
counts matching hits. Example, only log calls where a request is pending:
    python3 callers.py a6570 20 509724!=ffffffff

--ret-offset=<hex> is for breakpoints placed after the function's prologue, where
the return address is no longer at [esp]. It is read at [esp+offset] and the first
argument at [esp+offset+4]. Example, break at the dispatch jump, which is only reached
when a request is pending (the prologue has pushed 0x5c bytes by then):
    python3 callers.py a65a4 20 --ret-offset=5c

Each register is also shown with the byte at value+2 (the object type in this
game's records) when the register points at readable memory.
"""

import sys, os

sys.path.insert(0, ".")
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "./lib")))
from gdb_rsp import (
  connect,
  send_packet,
  recv_ack_or_packet,
  wait_for_stop,
  read_memory,
  read_all_registers,
  parse_registers,
  cmd_continue,
)

RET_OFFSET_PREFIX = "--ret-offset="


def read_or_none(sock, addr, length):
  """Read guest memory, or None if it is unmapped.

  gdb_rsp.read_memory resumes the guest ('c') when the read fails, which leaves
  this script waiting on a halt that never comes, so check the reply here instead.
  """
  send_packet(sock, f"m{addr:x},{length:x}".encode())
  payload = recv_ack_or_packet(sock)
  if payload.startswith(b"E"):
    return None

  return bytes.fromhex(payload.decode())


def type_byte(sock, addr):
  """Byte at addr+2 (the object type in this game's records), or None if unreadable."""
  data = read_or_none(sock, addr + 2, 1)
  if data is None:
    return None

  return data[0]


def parse_condition(text):
  """'<hex_addr>!=<hex_value>' or '<hex_addr>==<hex_value>' -> (addr, value, must_equal)."""
  if "!=" in text:
    addr, value = text.split("!=")
    return int(addr, 16), int(value, 16), False
  if "==" in text:
    addr, value = text.split("==")
    return int(addr, 16), int(value, 16), True
  raise ValueError(f"condition must look like <hex_addr>!=<hex_value> or <hex_addr>==<hex_value>, got {text!r}")


args = sys.argv[1:]
ret_offset = 0
for arg in list(args):
  if arg.startswith(RET_OFFSET_PREFIX):
    ret_offset = int(arg[len(RET_OFFSET_PREFIX) :], 16)
    args.remove(arg)

entry = int(args[0], 16)
hits = int(args[1])
condition = parse_condition(args[2]) if len(args) > 2 else None

sock = connect()
send_packet(sock, f"Z0,{entry:x},1".encode())
reply = recv_ack_or_packet(sock)
if reply != b"OK":
  raise RuntimeError(f"Failed to set breakpoint: {reply}")

running = False
try:
  logged = 0
  while logged < hits:
    send_packet(sock, b"c")
    running = True
    wait_for_stop(sock)
    running = False
    cond_text = ""
    if condition is not None:
      cond_addr, cond_value, must_equal = condition
      current = int.from_bytes(read_memory(sock, cond_addr, 4), "little")
      if (current == cond_value) != must_equal:
        continue
      cond_text = f" [0x{cond_addr:x}]=0x{current:08x}"

    regs = parse_registers(read_all_registers(sock))
    ret = int.from_bytes(read_memory(sock, regs["esp"] + ret_offset, 4), "little")
    arg1 = int.from_bytes(read_memory(sock, regs["esp"] + ret_offset + 4, 4), "little")
    parts = []
    for name in ("ecx", "edx", "ebx", "esi", "edi", "ebp"):
      value = regs[name]
      t = type_byte(sock, value)
      parts.append(f"{name}=0x{value:08x}" + (f"(+2=0x{t:02x})" if t is not None else ""))

    print(f"{logged}: ret=0x{ret:08x} arg1=0x{arg1:08x} eax=0x{regs['eax']:08x} " + " ".join(parts) + cond_text, flush=True)
    logged += 1


except KeyboardInterrupt:
  print("\nInterrupted.")
  if running:
    sock.sendall(b"\x03")
    wait_for_stop(sock)


finally:
  send_packet(sock, f"z0,{entry:x},1".encode())
  recv_ack_or_packet(sock)
  cmd_continue(sock)
  sock.close()

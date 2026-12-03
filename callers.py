#!/usr/bin/env python3
"""Log calls to a function: return address, first stack argument and eax.

Usage:
    python3 callers.py <hex_entry> <num_hits>

Sets a software breakpoint at the function's entry; the guest halts at each hit.
Do the thing you want to observe (start a level, die, finish it, quit to the
menu) while it runs. Ctrl-C ends early. The first stack argument is
[esp+4] at entry, which is the first pushed argument for a cdecl call.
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


def type_byte(sock, addr):
  """Byte at addr+2 (the object type in this game's records), or None if unreadable."""
  try:
    return read_memory(sock, addr + 2, 1)[0]

  except RuntimeError:
    return None


entry = int(sys.argv[1], 16)
hits = int(sys.argv[2])

sock = connect()
send_packet(sock, f"Z0,{entry:x},1".encode())
reply = recv_ack_or_packet(sock)
if reply != b"OK":
  raise RuntimeError(f"Failed to set breakpoint: {reply}")

running = False
try:
  for i in range(hits):
    send_packet(sock, b"c")
    running = True
    wait_for_stop(sock)
    running = False
    regs = parse_registers(read_all_registers(sock))
    ret = int.from_bytes(read_memory(sock, regs["esp"], 4), "little")
    arg1 = int.from_bytes(read_memory(sock, regs["esp"] + 4, 4), "little")
    parts = []
    for name in ("ecx", "edx", "ebx", "esi", "edi", "ebp"):
      value = regs[name]
      t = type_byte(sock, value)
      parts.append(f"{name}=0x{value:08x}" + (f"(+2=0x{t:02x})" if t is not None else ""))

    print(f"{i}: ret=0x{ret:08x} arg1=0x{arg1:08x} eax=0x{regs['eax']:08x} " + " ".join(parts), flush=True)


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

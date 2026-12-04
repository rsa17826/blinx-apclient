#!/usr/bin/env python3
"""Memory snapshots and diffs, for finding what a game event changes.

Usage:
    python3 snapshot.py dump <file> <hex_start>:<hex_len> [<hex_start>:<hex_len> ...]
    python3 snapshot.py diff <a> <b> [--ignore <x> <y>]...
    python3 snapshot.py only <before> <played> <skipped> [--ignore <x> <y>]...

dump connects like the other scripts (which assume the guest is paused once connected),
reads every range and resumes the guest. Starts and lengths must be 4-byte aligned. All
snapshots that are compared must cover the same ranges.

diff lists the dwords that differ between two snapshots.

only compares a real run with a skipped one against the state before the event. It lists
the dwords the real run changed that the skip left untouched (the candidates for what the
skip is missing), then the dwords both changed to different values.

--ignore <x> <y> may be repeated. Every dword that differs between snapshots x and y (two
dumps of the same state a moment apart) is treated as noise and left out.

Example:
    python3 snapshot.py dump pre 4ea000:2000 509000:3000 62e000:2000 9dd000:3000 9e3000:1000
    python3 snapshot.py only pre played skipped --ignore pre pre2
"""

import sys, os, json, argparse

sys.path.insert(0, ".")
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "./lib")))
from gdb_rsp import connect, read_memory, cmd_continue

CHUNK = 0x400


def parse_range(text):
  start_text, length_text = text.split(":")
  start = int(start_text, 16)
  length = int(length_text, 16)
  if start % 4 or length % 4:
    raise ValueError(f"range {text} must be 4-byte aligned")
  return start, length


def dump(path, range_texts):
  ranges = [parse_range(text) for text in range_texts]
  words = {}
  sock = connect()
  try:
    for start, length in ranges:
      data = b""
      for offset in range(0, length, CHUNK):
        size = min(CHUNK, length - offset)
        chunk = read_memory(sock, start + offset, size)
        if len(chunk) != size:
          raise RuntimeError(f"short read at 0x{start + offset:x}: wanted {size}, got {len(chunk)}")
        data += chunk
      for i in range(0, length, 4):
        words[start + i] = int.from_bytes(data[i : i + 4], "little")

  finally:
    cmd_continue(sock)
    sock.close()

  with open(path, "w") as f:
    json.dump({f"{addr:x}": value for addr, value in words.items()}, f)
  print(f"Saved {len(words)} dwords to {path}")


def load(path):
  with open(path) as f:
    return {int(key, 16): value for key, value in json.load(f).items()}


def require_same_ranges(*snapshots):
  keys = set(snapshots[0])
  for snapshot in snapshots[1:]:
    if set(snapshot) != keys:
      raise RuntimeError("snapshots do not cover the same ranges")


def noise(pairs):
  ignored = set()
  for path_a, path_b in pairs:
    a = load(path_a)
    b = load(path_b)
    require_same_ranges(a, b)
    ignored |= {addr for addr in a if a[addr] != b[addr]}
  return ignored


def cmd_diff(path_a, path_b, ignore):
  a = load(path_a)
  b = load(path_b)
  require_same_ranges(a, b)
  ignored = noise(ignore)
  rows = [addr for addr in sorted(a) if a[addr] != b[addr] and addr not in ignored]
  for addr in rows:
    print(f"0x{addr:08x}: 0x{a[addr]:08x} -> 0x{b[addr]:08x}")
  print(f"{len(rows)} dwords differ ({len(ignored)} ignored as noise)")


def cmd_only(path_before, path_played, path_skipped, ignore):
  before = load(path_before)
  played = load(path_played)
  skipped = load(path_skipped)
  require_same_ranges(before, played, skipped)
  ignored = noise(ignore)

  untouched = []
  different = []
  for addr in sorted(before):
    if addr in ignored or before[addr] == played[addr]:
      continue
    if skipped[addr] == before[addr]:
      untouched.append(addr)
    elif skipped[addr] != played[addr]:
      different.append(addr)

  print("Changed by the played cutscene, untouched by the skip (before -> played):")
  for addr in untouched:
    print(f"  0x{addr:08x}: 0x{before[addr]:08x} -> 0x{played[addr]:08x}")
  print(f"  {len(untouched)} dwords")

  print("Changed by both, to different values (before, played, skipped):")
  for addr in different:
    print(f"  0x{addr:08x}: 0x{before[addr]:08x}, 0x{played[addr]:08x}, 0x{skipped[addr]:08x}")
  print(f"  {len(different)} dwords ({len(ignored)} ignored as noise)")


def main():
  parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
  commands = parser.add_subparsers(dest="command", required=True)

  dump_parser = commands.add_parser("dump")
  dump_parser.add_argument("file")
  dump_parser.add_argument("ranges", nargs="+")

  diff_parser = commands.add_parser("diff")
  diff_parser.add_argument("a")
  diff_parser.add_argument("b")
  diff_parser.add_argument("--ignore", action="append", nargs=2, default=[], metavar=("X", "Y"))

  only_parser = commands.add_parser("only")
  only_parser.add_argument("before")
  only_parser.add_argument("played")
  only_parser.add_argument("skipped")
  only_parser.add_argument("--ignore", action="append", nargs=2, default=[], metavar=("X", "Y"))

  args = parser.parse_args()
  if args.command == "dump":
    dump(args.file, args.ranges)
  elif args.command == "diff":
    cmd_diff(args.a, args.b, args.ignore)
  else:
    cmd_only(args.before, args.played, args.skipped, args.ignore)


if __name__ == "__main__":
  main()

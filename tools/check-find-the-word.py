"""Check Fairy Tale v1.0c Find the Word counters and optional full-board trace."""

import argparse
from pathlib import Path
import struct


def field(data, guid, name):
    tag = struct.pack(">IH", guid, len(name)) + name
    if data.count(tag) != 1:
        raise ValueError(f"Missing or ambiguous {name.decode()} field {guid:x}")
    offset = data.index(tag) + len(tag)
    if offset + 4 > len(data):
        raise ValueError(f"Truncated {name.decode()} field")
    return struct.unpack_from(">I", data, offset)[0]


def progress(data):
    if not data.startswith(b"mTSV\0\0\0\2"):
        raise ValueError("Expected an mTSV v2 save")
    unlocked = field(data, 0x38196, b"iFTW")
    won = field(data, 0x3C307, b"iNumWins")
    if not (2 <= unlocked <= 10 and won <= unlocked):
        raise ValueError(f"Inconsistent counters: {won} won, {unlocked} available")
    return unlocked, won


def check_trace(lines, expected):
    hits = wins = 0
    for line in lines:
        if b"Object 439b6 " in line and b"(900,193) 'FTW_MUSound' to 46cb1 'Sound Parent' with value true" in line:
            hits += 1
        if b"Object 47a7f " in line and b"(900,186) 'FTW_WonPuzzle' to 45bf3 " in line:
            if hits != 16:
                raise ValueError(f"Win {wins + 1} followed {hits} hits, expected 16")
            hits = 0
            wins += 1
    if hits or wins != expected:
        raise ValueError(f"Expected {expected} wins, saw {wins} and {hits} unmatched hits")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("save", type=Path)
    parser.add_argument("--expect", nargs=2, type=int, metavar=("AVAILABLE", "CURSOR"))
    parser.add_argument("--trace", type=Path, help="One debug level 3 run ending at a board boundary")
    parser.add_argument("--wins", type=int, help="Number of full boards played in the trace, including wraps")
    parser.add_argument("--before", type=Path, help="Save from before that run, otherwise assume zero wins")
    args = parser.parse_args()
    unlocked, won = progress(args.save.read_bytes())
    if args.expect and args.expect != [unlocked, won]:
        parser.error(f"Found {unlocked} available and {won} won")
    if (args.wins is None) != (args.trace is None) or (args.before and not args.trace):
        parser.error("Specify --trace and --wins together, optionally with --before")
    if args.trace:
        previous = progress(args.before.read_bytes())[1] if args.before else 0
        # Proc FTW_WonPuzzle rolls the cursor back to zero at ten.
        total = previous + args.wins
        if args.wins < 1 or (unlocked < 10 and total > unlocked) or total % 10 != won:
            parser.error("Win count does not match the saved board progression")
        with args.trace.open("rb") as lines:
            check_trace(lines, args.wins)
    print(f"Find the Word: {unlocked} available, {won} won this cycle")


if __name__ == "__main__":
    main()

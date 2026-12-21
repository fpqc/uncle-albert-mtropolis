"""Check the three English camera traces and the two-weight Cabin notebook."""

import argparse
from pathlib import Path
import struct


def placements(path, count):
    trace = path.read_bytes()
    place = b"Modifier 19f3cc 'placer_photo0' consumed message (900,655)"
    export = b"Modifier 1a3af4 'Save Bitmap Modifier' consumed message (900,655)"
    events = [line for line in trace.splitlines() if place in line or export in line]
    if len(events) != 2 * count or any(
            marker not in line for line, marker in zip(events, [place, export] * count)):
        raise ValueError(f"Expected {count} placements followed by exports in {path}")
    for guid in (b"19f3cc", b"16762e", b"1a005a"):
        if b"Miniscript error in (" + guid + b" " in trace:
            raise ValueError(f"Photo script {guid.decode()} failed in {path}")


def integers(data, guid, name):
    key = struct.pack(">IH", guid, len(name)) + name
    if data.count(key) != 1:
        raise ValueError(f"Expected one {name!r} list")
    start = data.index(key) + len(key)
    tag, count = struct.unpack_from(">II", data, start)
    if tag != 2 or count > (len(data) - start - 8) // 4:
        raise ValueError(f"Invalid integer list {name!r}")
    return struct.unpack_from(f">{count}i", data, start + 8)


def cabin(path):
    data = path.read_bytes()
    indices = integers(data, 0x1A0CAC, b"indice")
    pages = integers(data, 0x19FFE6, b"page")
    weights = integers(data, 0x85C451, b"poids")
    if sorted(indices) != [6, 7] or pages[:2] != (34, 34) or len(weights) < 7:
        raise ValueError(f"Expected Cabin photos 6 and 7 on page 34 in {path}")
    pair = {i: weights[i - 1] for i in indices}
    if pair != {6: 0, 7: 1}:
        raise ValueError(f"Expected weights 0 and 1 in {path}, got {pair}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("album_log", "voyage_log", "island_log", "before_dat", "after_dat"):
        parser.add_argument(arg, type=Path)
    args = parser.parse_args()
    placements(args.album_log, 1)
    placements(args.voyage_log, 1)
    placements(args.island_log, 2)
    cabin(args.before_dat)
    cabin(args.after_dat)
    print("PASS four photo placements and Cabin weights 6=0, 7=1")


if __name__ == "__main__":
    main()

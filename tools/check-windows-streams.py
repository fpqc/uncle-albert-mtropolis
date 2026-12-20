"""Check private traces from the English Windows point, mask and logo probes."""

import argparse
from pathlib import Path
import struct


def ordered(data, *markers):
    offset = 0
    for marker in markers:
        found = data.find(marker, offset)
        if found < 0:
            raise ValueError(f"Missing {marker!r} after byte {offset}")
        offset = found + len(marker)


def ball(path):
    # This reads only the first L_pos item in the Album Frog checkpoint.
    data = path.read_bytes()
    field = struct.pack(">IH", 0x19ECBE, 5) + b"L_pos"
    start = data.index(field) + len(field)
    tag, count, x, y = struct.unpack_from(">IIhh", data, start)
    if (tag, count) != (4, 45) or start + 8 + count * 4 > len(data):
        raise ValueError(f"Unexpected point list in {path}")
    return x, y


def fitting(path, guid, asset):
    log = path.read_bytes()
    mask = guid + b" 'Mask'"
    ordered(log, b"Image asset " + guid + b" -> " + asset,
            b"'Element Show' to " + mask, b"'Mouse Down' to " + mask,
            b"'Mouse Up' to " + mask, b"'Element Hide' to " + mask)
    # A cached background receives a new asset before its scene starts.
    start = log.index(b"Image asset cde12 -> SHO2WWCU.PICT")
    scene = log.index(b"'Scene Started' to cde12 ", start)
    show = log.index(b"'Element Show' to cde12 ", start)
    if show < scene:
        raise ValueError("Conversation background shown before scene start")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("logo", type=Path)
    parser.add_argument("large", type=Path)
    parser.add_argument("small", type=Path)
    parser.add_argument("notebooks", nargs=3, type=Path,
                        help="Album sauve1 before moving, after moving and after saving again")
    args = parser.parse_args()
    ordered(args.logo.read_bytes(), b"Movie d165 remapped indexed palette",
            b"'At Last Cell' to d165 ")
    fitting(args.large, b"3993f", b"EAnB0")
    fitting(args.small, b"39b88", b"CAntB18")
    before, moved, saved = map(ball, args.notebooks)
    if before != (582, 278) or moved != (2, 233) or saved != moved:
        raise ValueError(f"Unexpected ball coordinates {before}, {moved}, {saved}")
    print("PASS logo, both mask event sequences, delayed scene Show and stable ball coordinates")


if __name__ == "__main__":
    main()

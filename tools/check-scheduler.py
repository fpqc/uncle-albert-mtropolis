"""Validate English Windows scheduling traces without distributing notebook data."""
import argparse
from collections import Counter
from pathlib import Path
import struct


def ordered(log, *markers):
    at = 0
    for marker in markers:
        index = log.find(marker, at)
        if index < 0:
            raise ValueError(f"Missing or out of order after byte {at}: {marker!r}")
        at = index + len(marker)


def garden(log):
    ordered(log, b"Scene Transition Ended' to 19db4c ",
            b"Object 9f8a8 'Miniscript Modifier' posted message (900,51)",
            b"Object 112b57 'check_fin_restaure' posted message (900,199)",
            b"Object 1a2b8f 'tourne_start' posted message (900,200)",
            b"Element Show' to 1a42a8 ", b"Mouse Down' to 1a42a8 ",
            b"Object 1a5082 'clonage_behavior' posted message (900,179)",
            b"Parent Changed' to 19e971 ", b"Kill' to 1a11a4 ",
            b"Object 19fe64 'dispatch_messages' posted message (900,164)")


def pairs(path):
    # Narrow reader for the two named lists in the Secret Cache checkpoint.
    data = path.read_bytes()

    def array(label, kind):
        start = data.index(label) + len(label)
        stored, count = struct.unpack_from(">II", data, start)
        if stored != kind or count != 77:
            raise ValueError(f"Expected the 77-entry {label!r} checkpoint")
        return start + 8

    xy = array(b"l_plat_pos", 4)
    cursor = array(b"l_plat_chemin", 12)
    result = Counter()
    for i in range(77):
        length, = struct.unpack_from(">I", data, cursor)
        cursor += 4
        if not length or cursor + length > len(data):
            raise ValueError("Invalid path length")
        key = data[cursor:cursor + length]
        result[key, struct.unpack_from(">hh", data, xy + 4 * i)] += 1
        cursor += length
    return result


def island(log, before, after):
    tick = b"Modifier 1a0aee 'reset_pos_plat' consumed message (900,45)"
    stop = b"Modifier 19ed8b 'Timer Messenger' consumed message (900,44)"
    restore = b"Modifier 3f9c8 'loop_restaure_plat' consumed message"
    if not (log.count(tick) == log.partition(stop)[0].count(tick) == 78):
        raise ValueError("Expected all 78 callbacks before cancellation")
    ordered(log, tick, stop, restore, b"Modifier 1a15d4 'Save And Restore Modifier' consumed message (900,8)")
    if log.find(restore) < log.find(stop):
        raise ValueError("Page restore preceded timer cancellation")
    if pairs(before) != pairs(after):
        raise ValueError("Saved path and point pairs changed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="case", required=True)
    commands.add_parser("garden").add_argument("log", type=Path)
    check = commands.add_parser("island")
    for name in ("log", "before", "after"):
        check.add_argument(name, type=Path)
    args = parser.parse_args()
    if args.case == "garden":
        garden(args.log.read_bytes())
    else:
        island(args.log.read_bytes(), args.before, args.after)
    print("PASS", args.case)

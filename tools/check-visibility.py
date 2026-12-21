#!/usr/bin/env python3
"""Verify normal-speed diagnostic logs. See notes/visibility-lifecycle.md."""
import argparse
from pathlib import Path


def ordered(path, *markers):
    log = path.read_bytes().decode("latin1")
    pos = 0
    for marker in markers:
        start = log.find(marker, pos)
        if start < 0:
            raise SystemExit(f"{path}: missing {marker!r} after byte {pos}")
        pos = start + len(marker)
    return log[pos:]


def photo(path, album):
    tail = ordered(path, "Object 1a353c 'draguer' posted message (900,115)",
                   "Modifier 1a11a9 'change_scene_cardass' consumed message (900,115)",
                   "'Parent Changed' to 1a2424")
    before, show, after = tail.partition("Object 19ed3a 'cardass' posted message (222,0)")
    if not show:
        raise SystemExit(f"{path}: thumbnail did not show")
    for target in ("1a1c7b 'cadre'", "19f57e 'texte'"):
        if f"Object {target} posted message (223,0)" in before:
            raise SystemExit(f"{path}: unexpected Hide for {target}")
    _, expand, expanded = after.partition("Modifier 19df27 'change_scene_objet' consumed message (900,119)")
    if not expand:
        raise SystemExit(f"{path}: no expansion")
    for marker in ("'Element Show' to 1a1c7b", "'Element Show' to 19f57e"):
        if marker not in expanded:
            raise SystemExit(f"{path}: missing {marker}")
    if album and "'Scene Started' to 527c1" not in expanded:
        raise SystemExit(f"{path}: missing dragon delivery")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("border", "briefing", "album", "voyage", "island"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    reveal = "Object 11f59 'reddoor(t)_mToon' posted message (222,0)"
    end = "Object 11f59 'reddoor(t)_mToon' posted message (805,0)"
    ordered(args.border, "Modifier fef0 ", reveal, "Object 45bdbf ", "Object f8ac ", end,
            "Object 1279c ", "Modifier 13f47 ",
            "Object edcc 'BigDoor(CBt)_mToon' posted message (805,0)", "'Scene Started' to 1504d")
    ordered(args.briefing, "mToon asset 11f59 -> ReddoorRev_mToon", reveal,
            "REPLAY 15c24 click 260 224", "Modifier 150f4 ", end, "cavernview", "'Scene Started' to 13117")
    photo(args.album, True)
    photo(args.voyage, False)
    photo(args.island, False)
    print("Both door directions and all three photo transitions passed")


if __name__ == "__main__":
    main()

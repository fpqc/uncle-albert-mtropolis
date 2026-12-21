#!/usr/bin/env python3
"""Check the two retail comparison routes described in notes/retail-binding.md."""
import argparse
from pathlib import Path


def require(log, *markers):
    for marker in markers:
        _, found, log = log.partition(marker)
        if not found:
            raise SystemExit(f"Missing or out of order: {marker}")
    return log


def check_ball(log, restart):
    show = "Object 1309f4 'cardass' posted message (222,0)"
    move = "'Parent Changed' to 12e457"
    if "Object 1309f4 'cardass' posted message (223,0)" in log:
        raise SystemExit("Unexpected explicit ball card Hide")
    require(log, show, "'Scene Started' to 1a3508", "Modifier b0707 'init_tr_objet'",
            "Modifier b21ce 'change_scene_objet'", move, move, show, "'Scene Started' to 10a153")
    require(restart, show, "'Scene Started' to 1a3508")


def check_bar(log):
    # Start after the restore. Its own 340 would mask a missed return.
    tail = require(log, "REPLAY dbd7d6 click 270 200", "Object 19b8cc ", "Modifier 3d0534 ",
                   "REPLAY 1995e9 click 268 350", "'Scene Started' to dbd7d6")
    enable = "Modifier 3cde50 'enableControlbar->enabled=true' consumed message (900,340)"
    if tail.partition("REPLAY dbd7d6 click 282 403")[0].count(enable) != 1:
        raise SystemExit("Expected exactly one enable after returning from the keypad")
    require(tail, enable, "Modifier 3cef25 'enableControlbar->Show'", "REPLAY dbd7d6 click 282 403",
            "REPLAY dbd7d6 click 524 363", "'Scene Started' to 378ed0")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("ball", "restart", "border_back"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    check_ball(args.ball.read_text("latin1"), args.restart.read_text("latin1"))
    check_bar(args.border_back.read_text("latin1"))
    print("Ball transitions, cold restore and keypad return passed")


if __name__ == "__main__":
    main()

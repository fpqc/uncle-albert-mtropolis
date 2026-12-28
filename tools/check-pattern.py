"""Check Windows 1.1.2 pattern timing and order against an optional local BASIC.X95."""
import argparse
import hashlib
from pathlib import Path
import struct


def order(side):
    if side == 1:
        return [[0]]
    half = side // 2
    prev = order(half)
    return [[prev[y // 2][x // 2] + ((0, 2), (3, 1))[y % 2][x % 2] * half**2
             for x in range(side)] for y in range(side)]


def schedule(steps, rate):
    steps = steps if 1 <= steps <= 64 else 64
    group = 64 // steps
    holds = 64 // group
    duration = (holds * (rate // 100000) * 1000 + 59) // 60
    return group, holds, duration


def check():
    # ScummVM's ordered dither recurrence with x and y swapped.
    ranks = order(8)
    offsets = bytes(sorted((16 * y + x for x in range(8) for y in range(8)),
                           key=lambda pos: ranks[pos % 16][pos // 16]))
    assert hashlib.sha256(offsets).hexdigest() == "ed3222c6169c644a3f0926fe8985de11599beaceef2edda3b00cd921d2504a3c"
    assert schedule(8, 200000) == (8, 8, 267)
    assert schedule(8, 187500) == (8, 8, 134)
    assert schedule(16, 600000) == (4, 16, 1600)
    assert schedule(20, 666666) == (3, 21, 2100)
    for n in range(67):
        for rate in (0, 99999, 100000, 187500, 200000, 600000, 666666, 6000000):
            group, holds, duration = schedule(n, rate)
            # A final partial group has no hold.
            ticks = 0
            for i in range(1, 65):
                if i % group == 0:
                    ticks += rate // 100000
            assert duration == (ticks * 50 + 2) // 3
            assert 0 <= 64 - holds * group < group
    return offsets


def compare(path, offsets):
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != "fcd892715608118b0e926d96209ac8c8986909c991fd8a91a187f72d1485ed6b":
        raise ValueError("Expected Windows 1.1.2 BASIC.X95")
    pe, = struct.unpack_from("<I", data, 60)
    count, = struct.unpack_from("<H", data, pe + 6)
    extra, = struct.unpack_from("<H", data, pe + 20)
    for i in range(count):
        rva, size, start = struct.unpack_from("<III", data, pe + 24 + extra + 40 * i + 12)
        delta = 0x39040 - rva
        if 0 <= delta <= size - 64:
            if data[start + delta:start + delta + 64] != offsets:
                raise ValueError("Unexpected pattern order")
            return
    raise ValueError("Pattern table missing")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("basic", type=Path, nargs="*")
    args = parser.parse_args()
    if not __debug__:
        parser.error("Run with assertions enabled")
    pattern = check()
    for file in args.basic:
        compare(file, pattern)
    print(f"64 positions, 536 timing cases and {len(args.basic)} local binaries passed")

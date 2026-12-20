"""Compare the Windows World Broke live-input log with a supplied reference journal."""
import argparse
import json
from pathlib import Path
import re

EVENT = re.compile(rb"\bINPUT (\d+) (\d+) ([\da-f]+) ([cdmuk]) (\d+) (\d+)$")
CLOSE = b"--- Log closed successfully."


def check(rows, lines, *, partial=False):
    if not rows:
        raise ValueError("Empty reference")
    count = 0
    elapsed = -1
    closed = False
    for line in lines:
        if b"REJECT " in line:
            raise ValueError(f"Rejected input after {count} deliveries")
        if CLOSE in line:
            closed = True
        if b"INPUT " not in line:
            continue
        match = EVENT.search(line.rstrip())
        if not match or closed or count >= len(rows):
            raise ValueError(f"Unexpected input after {count} deliveries")
        ms, serial, scene, op, x, y = match.groups()
        _, ref, *expected = rows[count]
        actual = [scene.decode(), op.decode(), int(x), int(y)]
        if int(serial) != count + 1 or int(ms) < elapsed or actual != expected:
            raise ValueError(f"Mismatch at delivery {count + 1}, reference {ref}: {actual} vs {expected}")
        count += 1
        elapsed = int(ms)
    if not partial and (count != len(rows) or not closed):
        raise ValueError(f"Unfinished run: {count}/{len(rows)}, closed={closed}")
    return count, elapsed, closed


def self_test():
    rows = [[100, 1, "a0", "c", 3, 4], [200, 3, "b0", "u", 5, 6]]
    first = b"[clock] INPUT 103 1 a0 c 3 4"
    second = b"INPUT 210 2 b0 u 5 6"
    if check(rows, [first, second, CLOSE]) != (2, 210, True):
        raise AssertionError("Expected two deliveries despite reference gap")
    if check(rows, [first], partial=True) != (1, 103, False):
        raise AssertionError("Expected a partial run")
    for bad in ([first], [first, second], [first, first, CLOSE], [first, second, second, CLOSE],
                [first, b"REJECT 2", second, CLOSE], [first, second.replace(b"b0", b"a0"), CLOSE],
                [first, second.replace(b"5 6", b"6 5"), CLOSE], [first, CLOSE, second],
                [first, second.replace(b"210", b"99"), CLOSE]):
        try:
            check(rows, bad)
        except ValueError:
            continue
        raise AssertionError(bad)
    print("PASS synthetic input checks")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("journal", type=Path, nargs="?")
    parser.add_argument("log", type=Path, nargs="?")
    parser.add_argument("--partial", action="store_true")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
        return
    if not args.log or not args.journal:
        parser.error("supply the reference JSON and the Windows log")
    rows = json.loads(args.journal.read_text(encoding="utf-8"))["inputs"]
    if len(rows) != 1024:
        parser.error("expected the 1024-input full route")
    with args.log.open("rb") as stream:
        count, elapsed, closed = check(rows, stream, partial=args.partial)
    print(f"{count}/{len(rows)} deliveries, last game time {elapsed} ms, closed={closed}")


if __name__ == "__main__":
    main()

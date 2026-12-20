"""Diagnostic ant steering for the English Windows Island galleries."""
from collections import deque
import random
import re
import struct
import time

# Scene, grid origin, MPX search window, stone/goal pairs, parking cells and exit.
LEVELS = {
    "A": ("1a363d", (111, 84), 0x5423B98, [("96f4a", 28), ("993db", 56), ("97584", 43)],
          [5, 7, 144, 132, 139, 142], (527, 116)),
    "B": ("ec296", (121, 89), 0x56F0FC6, [("ed48a", 88), ("efe08", 74), ("f1d9d", 75)],
          [109, 123, 111], (537, 307)),
    "C": ("a5baf", (103, 86), 0x59C2568, [("d00db", 77)], [40, 135, 114, 9, 27], (519, 246)),
    "D": ("a4653", (105, 85), 0x5C2EEA2, [("a2aeb", 117), ("17bcee", 80)],
          [24, 25, 94, 108, 109, 10], None),
}
SAMPLE = re.compile(rb"COORD (\w+) (-?\d+) (-?\d+) \d+ \d+ 1 (fourmi_galeries|boule1?)\r?\n")


def walls(media, offset):
    with (media / "ile_myst2.MPX").open("rb") as stream:
        stream.seek(offset)
        data = stream.read(9800)
    cells = [struct.unpack_from("<d", data, m.end())[0]
             for m in re.finditer(rb"\x91\x01\0\0\x36\0\x15\0", data)]
    if len(cells) != 154 or b"init_lists_game" not in data:
        raise ValueError("Unexpected gallery program")
    return {i for i, value in enumerate(cells) if value == 1}


def direction(start, target, blocked):
    """First step along a shortest 14-column path. Never wrap left/right."""
    queue = deque([(start, 0)])
    seen = {start}
    while queue:
        cell, first = queue.popleft()
        if cell == target:
            return first
        for step in (1, -1, -14, 14):
            nxt = cell + step
            if 0 <= nxt < 154 and abs(cell % 14 - nxt % 14) <= 1 and nxt not in seen | blocked:
                seen.add(nxt)
                queue.append((nxt, first or step))
    return None


def heading(samples):
    x, y = samples[-1]
    u, v = samples[max(0, len(samples) - 3)]
    if (x, y) == (u, v):
        return 0
    if abs(x - u) > abs(y - v):
        return 1 if x > u else -1
    return 14 if y > v else -14


class Gallery:
    def __init__(self, probe, media, level):
        self.p = probe
        self.level = level
        scene, self.origin, offset, goals, homes, self.exit = LEVELS[level]
        self.goals = list(goals)
        self.blocked = walls(media, offset)
        self.homes = [h for h in homes if h not in self.blocked]
        self.rng = random.Random(88)  # Mouse choices only.
        self.fixed = set()
        self.plate = False
        self.prefer_right = False
        self.p.enter(scene, .6)
        self.start = self.p.cursor

    def xy(self, i):
        return self.origin[0] + (i % 14) * 32, self.origin[1] + (i // 14) * 32

    def cell(self, point):
        return round((point[0] - self.origin[0]) / 32) + 14 * round((point[1] - self.origin[1]) / 32)

    def samples(self):
        ants, stones = {}, {}
        with self.p.log.open("rb") as stream:
            stream.seek(max(self.start, stream.seek(0, 2) - 24000))
            for key, x, y, name in SAMPLE.findall(stream.read()):
                targets = ants if name == b"fourmi_galeries" else stones
                targets.setdefault(key.decode(), []).append((int(x), int(y)))
        return ants, stones

    def move(self, ant, target):
        points = self.samples()[0].get(ant)
        if points:
            self.p.send(*points[-1], "d", .025)
            self.p.send(*target, "m", .03)
            self.p.send(*target, "u", .05)

    def park(self, ant):
        self.move(ant, self.xy(self.rng.choice(self.homes)))

    def leave(self):
        for _ in range(45):
            with self.p.log.open("rb") as stream:
                stream.seek(self.start)
                if b"posted message (900,1478)" in stream.read():
                    return
            for ant, pts in self.samples()[0].items():
                if 80 < pts[-1][0] < 552:
                    self.move(ant, self.exit)
                    time.sleep(.4)
            time.sleep(.5)
        raise TimeoutError("Door opened without a page turn")

    def locked(self, key, event):
        # A second ant can knock a stone into a different hole. The hide event
        # identifies the stone. Use its last visible position to identify the hole.
        with self.p.log.open("rb") as stream:
            start = max(self.start, event - 65536)
            stream.seek(start)
            samples = SAMPLE.findall(stream.read(event - start))
        self.fixed.add(key)
        for obj, x, y, _ in reversed(samples):
            if obj.decode() != key:
                continue
            actual = self.cell((int(x), int(y)))
            planned = dict(self.goals).get(key)
            owner = next((k for k, t in self.goals if t == actual), None)
            if planned is not None and owner and owner not in self.fixed:
                self.goals = [(k, actual if k == key else planned if k == owner else t)
                              for k, t in self.goals]
                print("Retargeted", owner, planned, flush=True)
            return

    def solve(self, mid_save=False):
        tries, turn, last = 0, 0, None
        deadline = time.monotonic() + 480
        offset = self.start
        while time.monotonic() < deadline:
            time.sleep(.035)
            turn += 1
            if self.p.proc.poll() is not None:
                raise RuntimeError("Player stopped in gallery")
            with self.p.log.open("rb") as stream:
                chunk_start = offset
                stream.seek(offset)
                data = stream.read()
                offset += max(0, len(data) - 180)
            for match in re.finditer(rb"posted message \(900,2168\) 'hide_object' to (\w+)", data):
                key = match[1].decode()
                if key not in self.fixed:
                    self.locked(key, chunk_start + match.start())
            if self.exit and b"posted message (900,2170)" in data:
                self.leave()
                return
            if not self.exit and b"posted message (900,2189)" in data:
                self.p.wait("COORD 41379 345 242 75 77 1 stele", 30)
                return
            if self.level == "D" and not self.plate and b"posted message (900,2200)" in data:
                self.plate = True
                self.blocked.difference_update((34, 35, 36, 48, 49, 50))
                if mid_save:
                    self.p.send(618, 449, delay=6)
                    self.p.send(293, 274)
                    self.p.wait("Modifier 1a15d4 'Save And Restore Modifier' consumed message (900,8)", 25)
                    time.sleep(4)
                    self.p.send(383, 271, delay=4)
                    print("Saved after first plate", flush=True)

            ants, stones = self.samples()
            pos = {k: self.cell(v[-1]) for k, v in stones.items() if k not in self.fixed}
            if not ants or not pos:
                continue
            tasks = [self.goals[int(self.plate)]] if self.level == "D" else self.goals
            for key, target in tasks:
                if key not in pos:
                    continue
                cell = pos[key]
                avoid = {v for k, v in pos.items() if k != key}
                if self.level in ("A", "B"):
                    avoid.update(t for other, t in self.goals if other not in self.fixed and t != target)
                # Approach A's center from the right when the stone is below
                # it. The ant cannot stand at 71 to push up from 57.
                if self.level == "A" and target == 43 and cell >= 56 and self.prefer_right:
                    avoid.add(43)
                    target = 44
                # In B the wall at 73 prevents a clean push from 74 into 75.
                # Route the last stone over the top and approach from 76.
                if self.level == "B" and target == 75 and cell not in (75, 76):
                    avoid.add(75)
                    target = 76
                step = direction(cell, target, self.blocked | avoid)
                if step is not None:
                    break
            else:
                continue
            if (key, cell, target) != last:
                last = key, cell, target
                print(self.level, *last, flush=True)
                tries = 0
            step = step or self.rng.choice([-14, -1, 1, 14])
            danger = next((k for k, v in ants.items() if any(
                abs(v[-1][0] - self.xy(i)[0]) + abs(v[-1][1] - self.xy(i)[1]) < 74
                for i in pos.values())), None)
            if danger and tries % 4 != 3 and turn % 4:
                self.park(danger)
                continue
            candidates = [k for k, v in ants.items() if heading(v) == step]
            if not candidates:
                if turn % 8 == 0:
                    self.park(self.rng.choice(list(ants)))
                continue
            ant = self.rng.choice(candidates)
            tries += 1
            x, y = self.xy(cell)
            behind = cell - step
            if (tries % 3 == 1 and cell != target and behind not in self.blocked
                    and behind not in pos.values() and 0 <= behind < 154
                    and abs(cell % 14 - behind % 14) <= 1):
                self.move(ant, self.xy(behind))
            else:
                delta = self.rng.choice([0, 7, 12, 4])
                self.move(ant, (x - step * delta, y) if abs(step) == 1 else (x, y - step // 14 * delta))
            for _ in range(24):
                ants, stones = self.samples()
                if ant not in ants or key not in stones:
                    break
                u, v = stones[key][-1]
                if abs(x - u) + abs(y - v) > 7 or self.cell(ants[ant][-1]) not in (cell, behind):
                    break
                time.sleep(.026)
            self.park(ant)
            time.sleep(.10)
        raise TimeoutError(f"Gallery {self.level} stalled near {last}")


def play(probe, media, first, mid_save, alternate_a):
    for level in {"A": "ACD", "B": "B", "C": "CD", "D": "D"}[first]:
        gallery = Gallery(probe, media, level)
        if level == "A" and alternate_a:
            # Avoid the push from cell 57 into 43 with a wall behind the ant.
            gallery.prefer_right = True
            gallery.goals = [("96f4a", 28), ("993db", 43), ("97584", 56)]
        gallery.solve(mid_save)
        print("Cleared", level, flush=True)
    if first == "B":
        probe.enter("a5baf")

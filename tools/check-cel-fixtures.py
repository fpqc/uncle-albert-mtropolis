"""Smoke test the independent Windows cel fixtures using a patched ScummVM binary."""

import argparse
import hashlib
import os
from pathlib import Path
import re
import struct
import subprocess
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "fixtures" / "cel-events" / "windows"
# Keep the two controls with identical listener GUIDs independent.
CASES = {
    "Log111": ("c35f", "f090", "F", False),
    "PairLog1": ("c35f", "f090", "FL", True),
    "CelOnce": ("77d9", "8924", "FL", False),
    "CelLog": ("77d9", "8924", "FL", True),
    "SpanCap1": ("c35f", "f090", "F", False),
    "ModeFix1": ("c35f", "f090", "F", False),
    "Mode20": ("77d9", "8924", "FL", False),
    "Ints20": ("77d9", "8924", "FL", False),
    "Empty20": ("77d9", "8924", "FL", False),
    "Feed111": ("c35f", "9cdd", "BSASF", False),
    "Feed20": ("c35f", "9cdd", "BSASF", True),
    "Div20": ("77d9", "8924", "FL", False),
    "Order111": ("c35f", "6f1a", "BSA", False),
    "Matte111": (None, None, "ST", False),
    "Plain111": (None, None, "S", False),
    "Matte20": (None, None, "ST", False),
    "Plain20": (None, None, "S", False),
    "Nums20": ("77d9", "8924", "FL", False),
    "Send111": (None, None, "CWRIwrQ", False),
    "Send20": (None, None, "CWRIwrQ", True),
    "Get111": (None, None, "CGPA", False),
    "Get20": (None, None, "CGPA", True),
}
EVENT = re.compile(rb"Modifier ([0-9a-f]+) '[^']*' consumed message \(80([45]),0\)")


def mode_copy(game, directory, variant):
    """Change only a known control, retaining script offsets and branch sizes."""
    old = game.name == "ModeFix1"
    start = 0x8AB if old else 0x2C8E
    segment = game.name + (".MPL" if old else ".mfw")
    expected = ("f390bc7e6a4b38098f866f9b82c7581d65c24da4ed77de516d5d0dcf71327c55" if old else
                "d91bc4d4f2c3019cb759827cd570a9a59492541d2011f8ac3695ddfd8252b8b1")
    data = bytearray((game / segment).read_bytes())
    if hashlib.sha256(data).hexdigest() != expected:
        raise RuntimeError("Recheck gameMode script offsets before varying this export")
    if variant == "wm false":
        data[start + 89] = 0
    if variant.endswith("read only"):
        # Replace the five setter instructions with an equally long text assignment.
        msg = b"READ".ljust(45)
        push = struct.pack("<HHHH", 0x193, 0, len(msg) + 9, len(msg)) + msg + b"\0"
        data[start + 51:start + 135] = data[start:start + 30] + push
    if variant.startswith("system"):
        # Grow the attribute table by four bytes, paid for by the first literal.
        data = data.replace(b"\x03\0wm\0\x09\0gamemode", b"\x07\0system\0\x09\0gamemode", 1)
        data = data.replace(b"\x0f\0\x06\0BEFORE\0", b"\x0b\0\x02\0BE\0", 1)
        struct.pack_into("<I", data, start - 16, 352)
    copy = directory / "standalone"
    copy.mkdir()
    (copy / segment).write_bytes(data)
    (copy / "mtropolis_boot_win.txt").write_bytes((game / "mtropolis_boot_win.txt").read_bytes())
    return copy


# The Set record is independent of the following script's own Seen reference.
ORDER_TARGETS = {
    "missing": (0x7777, b"Lost", True),
    "stale name": (0x819D, b"Lost", True),
    "live wrong ID": (0xC35F, b"Seen", False),
    "zero ID": (0, b"Seen", False),
}


def order_copy(game, directory, variant):
    data = bytearray((game / "Order111.MPL").read_bytes())
    if hashlib.sha256(data).hexdigest() != "3c191c266dfe7291e72d68fe7cd76ebdc52269d62e62affef5668748bb2413c3":
        raise RuntimeError("Recheck Set offsets before varying Order111")
    guid, name, seen = ORDER_TARGETS[variant]
    struct.pack_into("<I", data, 0x949, guid)
    data[0x97B:0x97F] = name
    # Only the unexpected branch divides two strings instead of appending.
    # A wrong readout therefore trips the normal script-error check.
    data[0xAC3 if seen else 0xA5E] = 0xD9
    copy = directory / "standalone"
    copy.mkdir()
    (copy / "Order111.MPL").write_bytes(data)
    (copy / "mtropolis_boot_win.txt").write_bytes((game / "mtropolis_boot_win.txt").read_bytes())
    return copy


FEED_VARIANTS = ("wrong IDs", "missing name", "relay false", "relay true")


def feed_copy(game, directory, variant):
    """Change only the two Sets and put guards in the unexpected branches."""
    if game.name == "Feed111":
        expected = "d78522a410117b44b9985936163b9f80a94466d486a483160d511fee0d76416c"
        segment, first, second, name = "Feed111.MPL", 0xA0E, 0xCE1, 0xA74
    else:
        expected = "9eea3e2ba59a35685fb53bd792f97047069107e6321cab97f0eec5ff1d838cd6"
        segment, first, second, name = "Feed20.mfw", 0x2E1C, 0x310C, 0x2E82
    data = bytearray((game / segment).read_bytes())
    if hashlib.sha256(data).hexdigest() != expected:
        raise RuntimeError("Recheck Feed offsets before varying this export")
    if variant == "wrong IDs":
        struct.pack_into("<I", data, first + 6, 0xC35F)
        struct.pack_into("<I", data, second + 6, 0)
    elif variant == "missing name":
        data[name:name+4] = b"Lost"
    else:
        # First targets incoming data. Second uses it as a source.
        struct.pack_into("<H", data, first + 46, 0x1B)
        struct.pack_into("<H", data, second, 0x1B)
        if variant == "relay true":
            struct.pack_into("<HB", data, first, 0x1A, 1)
    for wrong in (b"TB" if variant == "wrong IDs" else b"FB",
                  b"TC" if variant == "relay false" else b"FC"):
        # As in Order111, fail on the wrong branch without a tracing patch.
        data[data.index(wrong + b"\0\xdb\0\0\0\x06\0") + 3] = 0xD9
    copy = directory / "standalone"
    copy.mkdir()
    (copy / segment).write_bytes(data)
    (copy / "mtropolis_boot_win.txt").write_bytes((game / "mtropolis_boot_win.txt").read_bytes())
    return copy


# Pin the instruction layouts before making a temporary assertion program.
MESSAGES = {
    "Get111": ("b558915d15018beefcc9110c2945e8edbb2e7edef29b40eb8dc4f60cf1553e65", 0xAB1, 0xB59),
    "Get20": ("c4dd42b89b5ed7f04cac429894b5af076b06b38a09d0502254555189283e18f5", 0x2EB6, 0x2F62),
    "Send111": ("d9d9df1d812886f65116ae95864a750e62fbf242d45e080b11f4426e0559592c", 0x9BA, 0xCE6),
    "Send20": ("b93ae10184f727c6a599711dba3e247ab4fb1d06edca6df8c00b49e61b4e265a", 0x2DB7, 0x310D),
}
DELIVERIES = {
    (b"d303", b"1300,1"): "P",
    (b"c35f", b"804,0"): "C", (b"d303", b"804,0"): "G", (b"8508", b"804,0"): "A",
    (b"692b", b"900,2"): "W", (b"8b5e", b"900,2"): "R", (b"9cdd", b"900,2"): "I",
    (b"3458", b"900,3"): "w", (b"7c75", b"900,3"): "r", (b"9145", b"900,3"): "Q",
}


def message_copy(game, directory, variant):
    """Check actual values with the stock level 3 logger, without a player hook."""
    segment = game.name + (".MPL" if game.name.endswith("111") else ".mfw")
    data = bytearray((game / segment).read_bytes())
    digest, flags, start = MESSAGES[game.name]
    if hashlib.sha256(data).hexdigest() != digest:
        raise RuntimeError(f"Recheck message offsets for {game.name}")

    def op(code, body=b""):
        return struct.pack("<HHH", code, 0, 6 + len(body)) + body

    def literal(value):
        return op(0x193, struct.pack("<H", len(value)) + value + b"\0")

    if game.name.startswith("Get"):
        if variant == "posted":
            data[flags + 3] = 0x80
        elif variant != "value":
            ids = {"wrong ID": 0xC35F, "wrong ID 1.1.2": 0xC35F, "missing ID": 0x234567, "zero ID": 0}
            struct.pack_into("<I", data, flags + 38, ids[variant])
        # A post hasn't run yet. The older kit player also accepts an unrelated live ID.
        unchanged = variant == "posted" or (game.name == "Get111" and variant == "wrong ID")
        point = (5, 7) if unchanged else (88, 39)
        spot = data[start + 76:start + 130]
        condition = [spot, op(0x191, struct.pack("<Hhh", 0x10, *point)), op(0xD3)]
    else:
        # Test the field just before the delayed reply. Also require Seen=false.
        if variant == "swap":
            data[flags + 2] = 4
            data[flags + 0x112 + 2] = 0
            expected = b"ABQFC"
        else:
            start = 0xF77 if game.name == "Send111" else 0x33C4
            expected = b"AIFBC"
        seen = data[start:start + 54]
        field = [data[start + i:start + i + 10] for i in (102, 112, 122)]
        condition = field + [literal(expected), op(0xD3), seen, op(0xCF)]

    # Replace only the last readout, retaining its references and exact footprint.
    # A mismatch takes the error arm, where subtracting strings raises a script error.
    size = struct.unpack_from("<I", data, start - 16)[0]
    error = literal(b"mismatch") + op(0xCA)
    padding = size - sum(map(len, condition)) - 18 - 9 - len(error)
    assert padding > 0
    body = literal(b"!" * padding) + error
    branch = op(0x7D3, struct.pack("<III", 2, 18 + len(body), 4))
    code = b"".join(condition) + branch + body
    assert len(code) == size
    data[start:start + size] = code
    struct.pack_into("<I", data, start - 12, len(condition) + 4)
    copy = directory / "standalone"
    copy.mkdir()
    (copy / segment).write_bytes(data)
    boot = (game / "mtropolis_boot_win.txt").read_bytes()
    if variant == "wrong ID 1.1.2":
        boot = b"setRuntimeVersion(kRuntimeVersion112);\n" + boot
    (copy / "mtropolis_boot_win.txt").write_bytes(boot)
    return copy


def check(exe, name, directory, missing=None, variant=""):
    first, last, prefix, loop = CASES[name]
    game = FIXTURES / name
    expected_warning = None
    failed_write = name == "ModeFix1" and not variant.endswith("read only")
    order = name == "Order111"
    feed = name in ("Feed111", "Feed20")
    messages = name in MESSAGES
    if variant and messages:
        game = message_copy(game, directory, variant)
        if variant == "swap":
            prefix = "CwrQWRI"
        elif variant == "posted":
            prefix = "CGAP"
        name += " " + variant
    elif variant:
        make_copy = feed_copy if feed else order_copy if order else mode_copy
        game = make_copy(game, directory, variant)
        name += " " + variant
    if failed_write:
        expected_warning = b"Miniscript error in (c35f 'First'): Can't write to attribute 'gamemode'!"
    if missing:
        # Exercise a deleted slot only in a temporary copy of our own export.
        # No player binaries or original game files are used.
        data = bytearray((game / "PairLog1.MPL").read_bytes())
        offset, expected = (0x831 + 52, 4) if missing == "mToon" else (0x9DA + 46, 3)
        if struct.unpack_from("<I", data, offset)[0] != expected:
            raise RuntimeError("Check PairLog asset offsets before running the missing-media controls")
        struct.pack_into("<I", data, offset, 2)
        script = (game / "mtropolis_boot_win.txt").read_bytes()
        game = directory / "standalone"
        game.mkdir()
        (game / "PairLog1.MPL").write_bytes(data)
        (game / "mtropolis_boot_win.txt").write_bytes(script)
        expected_warning = f"{missing} element references asset 2".encode()
        name += f" without {missing}"
        if missing == "mToon":
            prefix, loop = "F", False

    config = directory / "test.ini"
    config.write_text("[scummvm]\nenable_unsupported_game_warning=false\n", encoding="ascii")
    log = directory / "player.log"
    env = os.environ.copy()
    for key in ("TEMP", "TMP", "TMPDIR", "HOME", "APPDATA", "LOCALAPPDATA",
                "USERPROFILE", "XDG_DATA_HOME", "XDG_CACHE_HOME", "XDG_CONFIG_HOME"):
        env[key] = str(directory)
    for key in ("SDL_VIDEODRIVER", "SDL_VIDEO_DRIVER", "SDL_AUDIODRIVER", "SDL_AUDIO_DRIVER"):
        env[key] = "dummy"
    args = [str(exe), f"--path={game}", f"--config={config}", f"--logfile={log}",
            f"--savepath={directory}", "--gfx-mode=surfacesdl", "--no-fullscreen",
            "--debuglevel=3", "--platform=windows", "mtropolis:mtropolis"]
    events = ""
    first_time = None
    with subprocess.Popen(args, cwd=directory, env=env, stdout=subprocess.DEVNULL,
                          stderr=subprocess.STDOUT) as proc:
        try:
            deadline = time.monotonic() + 30
            while time.monotonic() < deadline:
                time.sleep(0.05)
                data = log.read_bytes() if log.exists() else b""
                if proc.poll() is not None:
                    raise RuntimeError(f"{name} exited early ({proc.returncode})\n{data[-450:]!r}")
                # Only the 1.1 gameMode write must fail. A second error still fails the test.
                checked = data.replace(expected_warning, b"", 1) if failed_write else data
                if b"Miniscript error" in checked or (not missing and b"asset isn't loaded" in data):
                    raise RuntimeError(f"{name} failed to load or update its field\n{data[-450:]!r}")
                if messages:
                    # "posted message" is logged on dispatch, including synchronous sends.
                    hits = re.findall(rb"(?:Modifier|Object) ([0-9a-f]+) '[^']*' (?:consumed|posted) message "
                                      rb"\((804,0|900,[23]|1300,1)\)", data)
                    events = "".join(DELIVERIES.get(hit, "") for hit in hits)
                elif order or feed:
                    roles = {b"c35f": "B", b"692b": "S", b"6f1a": "A"}
                    if feed:
                        roles.update({b"8b5e": "S", b"9cdd": "F"})
                    events = "".join(roles.get(guid, "") for guid, event in EVENT.findall(data) if event == b"4")
                elif first is None:
                    # Static images. Actual mouse clicks are a separate visual check.
                    events = "".join("S" if tag.startswith(b"Scene") else "T" for tag in re.findall(
                        rb"Scene Started' to bec5 |Modifier 6a53 'Table' consumed message \(101,0\)", data))
                else:
                    events = "".join("F" if event == b"4" else "L" for guid, event in EVENT.findall(data)
                                     if (guid.decode(), event) in ((first, b"4"), (last, b"5")))
                expected = prefix * (len(events) // len(prefix) + 1) if loop else prefix
                if not expected.startswith(events):
                    raise RuntimeError(f"{name} unexpected event order {events[:40]}")
                if events and first_time is None:
                    first_time = time.monotonic()
                if first_time is not None and time.monotonic() - first_time > 1:
                    if len(events) >= len(prefix) * (2 if loop else 1):
                        if expected_warning and expected_warning not in data:
                            raise RuntimeError(f"{name} did not report the expected failure")
                        print(f"{name}  {events[:24]}  total={len(events)}")
                        return
            raise RuntimeError(f"{name} timed out with {events[:40]!r}. Check debug logging.")
        finally:
            if proc.poll() is None:
                proc.terminate()
                try:
                    proc.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    proc.kill()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scummvm", type=Path, help="Patched executable with level 3 debug logging")
    args = parser.parse_args()
    exe = args.scummvm.resolve(strict=True)
    private = ROOT / ".private"
    private.mkdir(exist_ok=True)
    for name in CASES:
        with tempfile.TemporaryDirectory(dir=private) as out:
            check(exe, name, Path(out))
    for name in MESSAGES:
        variants = ("value", "swap") if name.startswith("Send") else ("value", "posted", "wrong ID", "missing ID", "zero ID")
        if name == "Get111":
            variants += ("wrong ID 1.1.2",)
        for variant in variants:
            with tempfile.TemporaryDirectory(dir=private) as out:
                check(exe, name, Path(out), variant=variant)
    for name in ("ModeFix1", "Mode20"):
        for variant in ("system write", "system read only", "wm false", "wm read only"):
            if name == "Mode20" and variant.startswith("wm"):
                continue
            with tempfile.TemporaryDirectory(dir=private) as out:
                check(exe, name, Path(out), variant=variant)
    for name in ("Feed111", "Feed20"):
        for variant in FEED_VARIANTS:
            with tempfile.TemporaryDirectory(dir=private) as out:
                check(exe, name, Path(out), variant=variant)
    for variant in ORDER_TARGETS:
        with tempfile.TemporaryDirectory(dir=private) as out:
            check(exe, "Order111", Path(out), variant=variant)
    for missing in ("mToon", "Text"):
        with tempfile.TemporaryDirectory(dir=private) as out:
            check(exe, "PairLog1", Path(out), missing)


if __name__ == "__main__":
    main()

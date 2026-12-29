"""Smoke test the independent Windows cel fixtures using a patched ScummVM binary."""

import argparse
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
}
EVENT = re.compile(rb"Modifier ([0-9a-f]+) '[^']*' consumed message \(80([45]),0\)")


def check(exe, name, directory, missing=None):
    first, last, prefix, loop = CASES[name]
    game = FIXTURES / name
    expected_warning = None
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
                if b"Miniscript error" in data or (not missing and b"asset isn't loaded" in data):
                    raise RuntimeError(f"{name} failed to load or update its field\n{data[-450:]!r}")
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
                            raise RuntimeError(f"{name} did not report the missing reference")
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
    for missing in ("mToon", "Text"):
        with tempfile.TemporaryDirectory(dir=private) as out:
            check(exe, "PairLog1", Path(out), missing)


if __name__ == "__main__":
    main()

"""Validate and run one English Windows player against external game directories."""

import argparse
import hashlib
import os
from pathlib import Path
import subprocess
import tempfile
import time


REPO = Path(__file__).resolve().parents[1]
PRIVATE = REPO / ".private"

ALBUM = {
    "ALBUM.EXE": (757760, "0e513dac9d2a0d7cfcdc670cab2a9bda"),
    "album411.MPL": (17658069, "ad34822a1d7a4fd2c69487566c383b2e"),
    "album412.MPX": (308697831, "a2d01cdbed904f875fde71734b25f8d7"),
}
VOYAGE = {
    "VOYAGE.EXE": (757760, "0e513dac9d2a0d7cfcdc670cab2a9bda"),
    "VOYAGE1.MPL": (25972983, "1859b9507c118f52402ecb248fa4ae9c"),
    "VOYAGE2.MPX": (254333940, "639428214b71e057c825f41402d3694e"),
    "SAUVE": (16695, "8f7093efed2744679192e896269bcfc5"),
}
ISLAND = {
    "Ile_myst.exe": (757760, "0e513dac9d2a0d7cfcdc670cab2a9bda"),
    "ile_myst1.MPL": (22167812, "90a71952e2336bddd30d0bacd59aa510"),
    "ile_myst2.MPX": (277412342, "aa49de0c8337ec97045c6af57ead02a3"),
    "sauve": (17524, "f36bbb4f0d2b7420f0a1beb1e5a6b3ff"),
    "textes_labo.dat": (35298, "679168a6fc7e80d114d863a6b516230d"),
}
TARGETS = {"album": "mtropolis:albert1", "voyage": "mtropolis:albert2", "island": "mtropolis:albert3",
           "worldbroke": "mtropolis:worldbroke"}

WORLD_FILES = {
    "RESOURCE/CURSORS.C95": "78a228958cd9551d138d18cc1ea7d9df684d1c5d568f733759d92ef4548af0a2",
    "RESOURCE/TDTWB.C95": "c2b00e3262ec538371919f6ca1b3bf28074c7d57b31dcb0f7333b78f02ec8f79",
    "TDTWB.EXE": "c5d694b8f1f187db256235623d522fecdf37ba669de519c3585f96f4afea7f91",
    "TDTWB1.MPL": "f68ac3bd4662f5ef98f014224e95523d06a1077a578be38b4a6d9812b106b2bd",
    "TDTWB2.MPX": "7ecf629540a95a97000d44fa6aca991ab605ea2e317d046e4dcc7c1a797842ef",
}


def startup_markers(title):
    if title == "worldbroke":
        return ("Loading scene 'HMI'", "Loading scene 'WNET'", "Scene Started' to 25a75b 'intro'")
    counts = {"album": "1990 paths, 2068 names", "voyage": "39 paths, 39 names",
              "island": "49 paths, 50 names"}[title]
    return (f"Loaded Album page index ({counts})", "using ua-mono-", "Loading scene 'liste_nom'")


def verify_media(media, title):
    if title == "worldbroke":
        for name, expected in WORLD_FILES.items():
            digest = hashlib.sha256()
            with (media / name).open("rb") as stream:
                for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                    digest.update(chunk)
            if digest.hexdigest() != expected:
                raise SystemExit(f"Expected original English Windows file: {media / name}")
        return
    for name, (size, checksum) in {"voyage": VOYAGE, "album": ALBUM, "island": ISLAND}[title].items():
        path = media / name
        with path.open("rb") as stream:
            actual = hashlib.md5(stream.read(5000)).hexdigest()
        if (path.stat().st_size, actual) != (size, checksum):
            raise SystemExit(f"Unexpected game file {path}")
    expected = "c5bc85b9ebc71303174a672d54c151bd1c90e9106916aacc788b03659fa4c65b"
    index = media / "liste_pages"
    if title == "island":
        expected = "324873cf95e3e25a629927438396a90624c0cf88fb606d29113aa6bcc06cadb0"
        for name in ("BASIC.X95", "BITMAP.R95", "CURSORS.C95", "EXTRAS.R95", "ROTATORK.R95"):
            if not (media / "RESOURCE" / name).is_file():
                raise SystemExit(f"Missing Island resource {name}")
        for number in range(1, 14):
            if not (media / "Video" / f"{number}.MOV").is_file():
                raise SystemExit(f"Missing Island video {number}")
    elif title == "voyage":
        expected = "fe21480521b989be338d233d3f2995bd0d1c6045a55e6d2d088c1bca0bf39159"
        if not index.exists():
            index = media / "LISTE_PA.GES"
    if hashlib.sha256(index.read_bytes()).hexdigest() != expected:
        raise SystemExit(f"Unexpected factory page index in {media}")


def verify_build(build):
    manifest = (build / "SHA256SUMS").read_bytes()
    if not (build / "scummvm.exe").is_file():
        raise SystemExit(f"No Windows executable in {build}")
    seen = set()
    for line in manifest.decode("ascii").splitlines():
        checksum, filename = line.split(maxsplit=1)
        filename = filename.removeprefix("*").removeprefix("./")
        if Path(filename).name != filename or filename in seen:
            raise SystemExit(f"Unexpected filename in build checksums: {filename}")
        if hashlib.sha256((build / filename).read_bytes()).hexdigest() != checksum:
            raise SystemExit(f"Windows build checksum mismatch: {filename}")
        seen.add(filename)
    if "scummvm.exe" not in seen or "SDL2.dll" not in seen:
        raise SystemExit("Windows build checksum list is incomplete")
    fonts = {f"ua-mono-{size}{suffix}.bdf" for size in (7, 8, 9, 10, 11, 12, 14, 16) for suffix in ("", "b")}
    if not (fonts | {"OFL.txt"}) <= seen:
        raise SystemExit("Missing Album font files or license in build checksums")
    return hashlib.sha256(manifest).hexdigest()[:12]


def smoke_test(build, game, title, *, auto_detect=False):
    probe = Path(tempfile.mkdtemp(prefix=f"{title}-win64-probe-", dir=PRIVATE))
    for name in ("profile", "saves", "tmp"):
        (probe / name).mkdir()
    logfile = probe / "startup.log"
    env = os.environ.copy()
    system_root = Path(os.environ["SystemRoot"])
    env.update(
        PATH=os.pathsep.join((str(system_root / "System32"), str(system_root))),
        USERPROFILE=str(probe / "profile"),
        APPDATA=str(probe / "profile"),
        LOCALAPPDATA=str(probe / "profile"),
        TMP=str(probe / "tmp"),
        TEMP=str(probe / "tmp"),
        SDL_VIDEODRIVER="dummy",
        SDL_AUDIODRIVER="dummy",
        SDL_VIDEO_DRIVER="dummy",
        SDL_AUDIO_DRIVER="dummy",
    )
    args = [
        str(build / "scummvm.exe"),
        f"--config={probe / 'scummvm.ini'}",
        f"--path={game}",
        f"--extrapath={build}",
        f"--savepath={probe / 'saves'}",
        f"--logfile={logfile}",
        "--gfx-mode=surfacesdl", "--no-fullscreen", "--debuglevel=3",
        "--language=en", "--platform=windows", "--auto-detect" if auto_detect else TARGETS[title],
    ]
    with (probe / "output.txt").open("wb") as output:
        player = subprocess.Popen(
            args, env=env, cwd=probe, stdout=output, stderr=subprocess.STDOUT,
            creationflags=subprocess.CREATE_NO_WINDOW,
        )
        try:
            deadline = time.monotonic() + 180
            markers = startup_markers(title)
            while player.poll() is None and time.monotonic() < deadline:
                trace = logfile.read_text(errors="replace") if logfile.exists() else ""
                if "ERROR:" in trace or any(
                        "Unable to read object indexed attribute 'chemin'" in line
                        and not (title == "voyage" and "(ba33b " in line) for line in trace.splitlines()):
                    break
                if all(marker in trace for marker in markers):
                    print(f"{title} startup passed: {logfile}", flush=True)
                    return
                time.sleep(1)
        finally:
            status = player.poll()
            if status is None:
                player.terminate()
                player.wait(timeout=10)
    exit_note = f" (player exit 0x{status & 0xffffffff:08x})" if status is not None else ""
    raise SystemExit(f"Windows startup check failed{exit_note}. See {probe}")

def play(build, game, title):
    root = PRIVATE / "play" / title
    for name in ("profile", "tmp", "saves", "screenshots"):
        (root / name).mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()
    env.update(APPDATA=str(root / "profile"), LOCALAPPDATA=str(root / "profile"),
               TEMP=str(root / "tmp"), TMP=str(root / "tmp"))
    return subprocess.call([
        str(build / "scummvm.exe"), f"--path={game}", f"--extrapath={build}",
        f"--config={root / 'scummvm.ini'}", f"--savepath={root / 'saves'}",
        f"--screenshotpath={root / 'screenshots'}", f"--logfile={root / 'player.log'}",
        "--gfx-mode=surfacesdl", "--no-fullscreen", "--language=en", "--platform=windows",
        TARGETS[title],
    ], cwd=root, env=env)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("build", type=Path, help="verified stage containing scummvm.exe")
    commands = parser.add_subparsers(dest="command", required=True)
    launch = commands.add_parser("play", help="launch one title with persistent, isolated saves")
    launch.add_argument("title", choices=TARGETS)
    launch.add_argument("media", type=Path)
    check = commands.add_parser("check", help="auto-detect all four games with disposable profiles")
    for title in TARGETS:
        check.add_argument("--" + title, type=Path, required=True)
    args = parser.parse_args()
    if os.name != "nt":
        parser.error("Use Windows Python")
    build = args.build.resolve(strict=True)
    build_id = verify_build(build)
    manifest = (build / "BUILD.txt").read_text(encoding="utf-8")
    titles = [args.title] if args.command == "play" else list(TARGETS)
    games = {}
    for title in titles:
        if f"{title}-win-en-detector.patch" not in manifest:
            parser.error(f"Missing {title} detector in BUILD.txt")
        game = (args.media if args.command == "play" else getattr(args, title)).resolve(strict=True)
        verify_media(game, title)
        games[title] = game
    PRIVATE.mkdir(exist_ok=True)
    if args.command == "play":
        return play(build, games[args.title], args.title)

    from concurrent.futures import ThreadPoolExecutor

    print(f"Build {build_id}: {build / 'scummvm.exe'}", flush=True)
    with ThreadPoolExecutor(max_workers=4) as pool:
        jobs = [pool.submit(smoke_test, build, game, title, auto_detect=True)
                for title, game in games.items()]
        for job in jobs:
            job.result()
    if verify_build(build) != build_id:
        raise SystemExit("Build changed during testing")
    print(f"All four games launched from build {build_id}")


if __name__ == "__main__":
    raise SystemExit(main())

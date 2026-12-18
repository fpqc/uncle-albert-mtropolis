"""Smoke-test and activate a native Windows Uncle Albert preview in this workspace."""

import argparse
import hashlib
import os
from pathlib import Path
import shutil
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
LAUNCHER = r"""@echo off
setlocal
set "root=%~dp0"
if not exist "%root%active-build.txt" goto missing
set /p build=<"%root%active-build.txt"
set "player=%root%builds\%build%\scummvm.exe"
if not exist "%player%" goto missing
if not exist "%root%game\album412.MPX" goto missing
set "APPDATA=%root%profile"
set "LOCALAPPDATA=%root%profile"
set "TEMP=%root%tmp"
set "TMP=%TEMP%"
set "PATH=%SystemRoot%\System32;%SystemRoot%"
set "SDL_VIDEODRIVER="
set "SDL_AUDIODRIVER="
set "SDL_VIDEO_DRIVER="
set "SDL_AUDIO_DRIVER="
if exist "%root%playtest.log" copy /y "%root%playtest.log" "%root%previous.log" >nul
start "" /D "%root%." "%player%" --extrapath="%root%builds\%build%" --config="%root%player.ini" --path="%root%game" --savepath="%root%saves" --screenshotpath="%root%screenshots" --logfile="%root%playtest.log" --gfx-mode=surfacesdl --no-fullscreen --debuglevel=3 --language=en --platform=windows mtropolis:albert1
exit /b
:missing
echo Album Playtest is missing its active player or game files.
pause
exit /b 1
"""
README = """Double-click Play.cmd to start English Windows Magical Album.

The playtest uses the pinned ScummVM build with the local detector override.
This is a development build. Startup through name selection has been checked.
When reporting a problem, note the last screen, the action and whether you
started fresh or loaded a save. Keep playtest.log and active-build.txt.
The previous run's log is kept in previous.log.

saves and player.ini belong to this copy. A refresh can switch the executable
without replacing those files or the staged game data.
"""


def verify_media(media, voyage):
    for name, (size, checksum) in (VOYAGE if voyage else ALBUM).items():
        path = media / name
        with path.open("rb") as stream:
            actual = hashlib.md5(stream.read(5000)).hexdigest()
        if (path.stat().st_size, actual) != (size, checksum):
            raise SystemExit(f"Unexpected game file {path}")
    expected = "c5bc85b9ebc71303174a672d54c151bd1c90e9106916aacc788b03659fa4c65b"
    index = media / "liste_pages"
    if voyage:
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


def smoke_test(build, game, voyage):
    probe = Path(tempfile.mkdtemp(prefix="albert-win64-probe-", dir=PRIVATE))
    for name in ("profile", "saves", "tmp"):
        (probe / name).mkdir()
    logfile = probe / "startup.log"
    env = os.environ.copy()
    system_root = Path(os.environ["SystemRoot"])
    env.update(
        PATH=os.pathsep.join((str(system_root / "System32"), str(system_root))),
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
        "--language=en", "--platform=windows", "mtropolis:albert2" if voyage else "mtropolis:albert1",
    ]
    with (probe / "output.txt").open("wb") as output:
        player = subprocess.Popen(
            args, env=env, cwd=probe, stdout=output, stderr=subprocess.STDOUT,
            creationflags=subprocess.CREATE_NO_WINDOW,
        )
        try:
            deadline = time.monotonic() + (140 if voyage else 90)
            counts = "39 paths, 39 names" if voyage else "1990 paths, 2068 names"
            while player.poll() is None and time.monotonic() < deadline:
                trace = logfile.read_text(errors="replace") if logfile.exists() else ""
                if "ERROR:" in trace or any(
                        "Unable to read object indexed attribute 'chemin'" in line
                        and not (voyage and "(ba33b " in line) for line in trace.splitlines()):
                    break
                if (f"Loaded Album page index ({counts})" in trace
                        and "using ua-mono-" in trace
                        and "Loading scene 'liste_nom'" in trace):
                    print(f"Windows startup passed: {logfile}")
                    return
                time.sleep(1)
        finally:
            status = player.poll()
            if status is None:
                player.terminate()
                player.wait(timeout=10)
    exit_note = f" (player exit 0x{status & 0xffffffff:08x})" if status is not None else ""
    raise SystemExit(f"Windows startup check failed{exit_note}. See {probe}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("staging", type=Path)
    parser.add_argument("--media", type=Path, help="private staged media for the first installation")
    parser.add_argument("--voyage", action="store_true", help="use the separate Fabulous Voyage preview")
    args = parser.parse_args()
    preview = REPO / ("Voyage Playtest" if args.voyage else "Album Playtest")
    launcher, readme = LAUNCHER, README
    if args.voyage:
        launcher = launcher.replace("album412.MPX", "VOYAGE2.MPX").replace("mtropolis:albert1", "mtropolis:albert2")
        launcher = launcher.replace("Album Playtest", "Voyage Playtest")
        readme = readme.replace("Magical Album", "Fabulous Voyage")
    if os.name != "nt":
        raise SystemExit("Run the preview check with Windows Python")
    stage = args.staging.resolve(strict=True)
    if not stage.is_relative_to(PRIVATE.resolve()):
        raise SystemExit("Build staging must be in the workspace's .private directory")
    build_id = verify_build(stage)
    detector = "voyage" if args.voyage else "album"
    if f"{detector}-win-en-detector.patch" not in (stage / "BUILD.txt").read_text():
        raise SystemExit(f"Expected the {detector} developer detector in BUILD.txt")
    if not preview.resolve().is_relative_to(REPO):
        raise SystemExit("The playtest directory must be inside this workspace")

    game = preview / "game"
    if not game.exists():
        if args.media is None or not args.media.resolve().is_relative_to(PRIVATE.resolve()):
            raise SystemExit("Provide staged media under .private for the first installation")
        verify_media(args.media, args.voyage)
        shutil.copytree(args.media, game)
    verify_media(game, args.voyage)

    for name in ("builds", "saves", "screenshots", "tmp", "profile"):
        (preview / name).mkdir(exist_ok=True)
    build = preview / "builds" / build_id
    if not build.exists():
        shutil.copytree(stage, build)
    if verify_build(build) != build_id:
        raise SystemExit(f"Existing preview build differs: {build}")
    smoke_test(build, game, args.voyage)

    for name, content in (("Play.cmd", launcher), ("README.txt", readme)):
        path = preview / name
        if not path.exists():
            with path.open("x", encoding="ascii", newline="\r\n") as stream:
                stream.write(content)
    marker = preview / "active-build.next"
    marker.write_text(build_id + "\n", encoding="ascii")
    marker.replace(preview / "active-build.txt")
    print(f"Activated {build_id}. Launch with {preview / 'Play.cmd'}")


if __name__ == "__main__":
    main()

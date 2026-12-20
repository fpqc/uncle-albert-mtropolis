"""Activate a verified Windows Uncle Albert preview without replacing saves."""

import argparse
import os
from pathlib import Path
import shutil

from windows_player import PRIVATE, REPO, TARGETS, smoke_test, verify_build, verify_media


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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("staging", type=Path)
    parser.add_argument("--media", type=Path, help="private staged media for the first installation")
    titles = parser.add_mutually_exclusive_group()
    for title in ("voyage", "island"):
        titles.add_argument("--" + title, dest="title", action="store_const", const=title,
                            help=f"use the separate {title} preview")
    parser.set_defaults(title="album")
    args = parser.parse_args()
    detector = args.title
    preview = REPO / (detector.title() + " Playtest")
    segment = {"album": "album412.MPX", "voyage": "VOYAGE2.MPX", "island": "ile_myst2.MPX"}[detector]
    game_name = {"album": "Magical Album", "voyage": "Fabulous Voyage", "island": "Mysterious Island"}[detector]
    launcher = LAUNCHER.replace("album412.MPX", segment).replace("mtropolis:albert1", TARGETS[detector])
    launcher = launcher.replace("Album Playtest", preview.name)
    original_readme = README.replace("Magical Album", game_name)
    readme = original_readme + """
The notebook holds 40 photos. If the full warning appears, put the camera
away and remove a print before trying again. Back up older notebooks first.
"""
    previous = original_readme
    if detector == "island":
        previous += """
Gallery D does not write a notebook even after you confirm Save.
Save in Gallery C before entering. After collecting the third fragment,
turn to the stele page and start a new save there. Answer No to any
pending exit prompt if you want to keep playing.
"""
    if os.name != "nt":
        raise SystemExit("Run the preview check with Windows Python")
    stage = args.staging.resolve(strict=True)
    if not stage.is_relative_to(PRIVATE.resolve()):
        raise SystemExit("Build staging must be in the workspace's .private directory")
    build_id = verify_build(stage)
    if f"{detector}-win-en-detector.patch" not in (stage / "BUILD.txt").read_text():
        raise SystemExit(f"Expected the {detector} developer detector in BUILD.txt")
    if not preview.resolve().is_relative_to(REPO):
        raise SystemExit("The playtest directory must be inside this workspace")

    game = preview / "game"
    if not game.exists():
        if args.media is None or not args.media.resolve().is_relative_to(PRIVATE.resolve()):
            raise SystemExit("Provide staged media under .private for the first installation")
        verify_media(args.media, detector)
        shutil.copytree(args.media, game)
    verify_media(game, detector)

    for name in ("builds", "saves", "screenshots", "tmp", "profile"):
        (preview / name).mkdir(exist_ok=True)
    build = preview / "builds" / build_id
    if not build.exists():
        shutil.copytree(stage, build)
    if verify_build(build) != build_id:
        raise SystemExit(f"Existing preview build differs: {build}")
    smoke_test(build, game, detector)

    for name, content in (("Play.cmd", launcher), ("README.txt", readme)):
        path = preview / name
        if not path.exists():
            with path.open("x", encoding="ascii", newline="\r\n") as stream:
                stream.write(content)
        elif name == "README.txt":
            # Update only our stock template. Leave local notes intact.
            if path.read_bytes().replace(b"\r\n", b"\n") in (original_readme.encode("ascii"), previous.encode("ascii")):
                path.write_text(readme, encoding="ascii", newline="\r\n")
    marker = preview / "active-build.next"
    marker.write_text(build_id + "\n", encoding="ascii")
    marker.replace(preview / "active-build.txt")
    print(f"Activated {build_id}. Launch with {preview / 'Play.cmd'}")


if __name__ == "__main__":
    main()

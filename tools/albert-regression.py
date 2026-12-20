"""Play English Windows ending checkpoints with the optional Albert test patch."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import time

from windows_player import PRIVATE, REPO, TARGETS, verify_media


# Single-notebook English Windows saves from playtesting/albert-checkpoints.zip.
CHECKPOINTS = {
    "album": {"Asteroids": "1a2cb5", "Dragon delivery": "1a2af6", "Dragon photo": "1a3508",
              "Scale 120": "1a0720", "Seven statuettes": "19fc47", "Spiderweb": "19e177",
              "Woodlice": "19fc47"},
    "voyage": {"Borneo": "1a0de2", "Cairo": "1a4759", "Crocodile Island": "1a0de2",
               "Five parchments": "a297b"},
    "island": {"Cabin": "1a3e32", "Gallery C": "a5baf", "Third stele fragment": "19e2d4",
               "Triceratops": "7bce0"},
}


class Probe:
    """Read a fresh player's log in order. Never accept an earlier scene twice."""

    def __init__(self, player, game, media, saves, seed):
        verify_media(media, game)
        prefix = TARGETS[game].split(":")[1]
        for suffix in ("sauve1", "photos1.dat", "users.dat"):
            if not (saves / f"{prefix}.{suffix}").is_file():
                raise SystemExit(f"Missing {prefix}.{suffix} in {saves}")
        PRIVATE.mkdir(exist_ok=True)
        self.root = Path(tempfile.mkdtemp(prefix=f"{game}-test-", dir=PRIVATE))
        print(self.root, flush=True)
        save = self.root / "saves"
        save.mkdir()
        for path in saves.glob(prefix + ".*"):
            if path.is_file():
                shutil.copyfile(path, save / path.name)
        self.control = self.root / "input.txt"
        self.control.write_text("")
        self.log = self.root / "startup.log"
        self.cursor = 0
        self.serial = 0
        self.scene = None
        ini = self.root / "probe.ini"
        ini.write_text(f"[scummvm]\nalbum_probe={self.control}\ntestseed={seed}\n", encoding="utf-8")
        env = os.environ.copy()
        for key in ("TEMP", "TMP", "APPDATA", "LOCALAPPDATA"):
            env[key] = str(self.root)
        for key in ("SDL_VIDEODRIVER", "SDL_AUDIODRIVER", "SDL_VIDEO_DRIVER", "SDL_AUDIO_DRIVER"):
            env[key] = "dummy"
        args = [str(player), f"--config={ini}", f"--path={media}", f"--savepath={save}",
                f"--logfile={self.log}", f"--extrapath={REPO / 'fonts'}", "--debuglevel=3",
                "--no-fullscreen", "--gfx-mode=surfacesdl", "--language=en", "--platform=windows",
                TARGETS[game]]
        with (self.root / "console.log").open("wb") as out:
            self.proc = subprocess.Popen(args, cwd=self.root, env=env, stdout=out, stderr=out,
                                         creationflags=subprocess.CREATE_NO_WINDOW)

    def wait(self, marker, timeout=180):
        needle = marker.encode("ascii")
        until = time.monotonic() + timeout
        while time.monotonic() < until:
            if self.proc.poll() is not None:
                raise RuntimeError(f"Player exited {self.proc.returncode} waiting for {marker}")
            if self.log.exists():
                with self.log.open("rb") as stream:
                    stream.seek(self.cursor)
                    part = stream.read()
                at = part.find(needle)
                if at != -1:
                    self.cursor += at + len(needle)
                    return
                self.cursor += max(0, len(part) - len(needle) + 1)
            time.sleep(.08)
        raise TimeoutError(marker)

    def enter(self, scene, settle=2):
        self.wait(f"PROBE FRAME {scene} ")
        self.scene = scene
        print("Scene", scene, flush=True)
        time.sleep(settle)

    def send(self, x, y, op="c", delay=1.5, count=1):
        self.serial += 1
        tmp = self.root / "next.txt"
        tmp.write_text(f"{self.serial} {self.scene} {op} {x} {y} {count}\n")
        for attempt in range(30):
            try:
                tmp.replace(self.control)
                break
            except PermissionError:
                if attempt == 29:
                    raise
                time.sleep(.01)
        self.wait(f"PROBE INPUT {self.serial} {self.scene} {x} {y} {count} {op}", 8)
        time.sleep(delay)

    def drag(self, x, y, u, v, steps=8):
        self.send(x, y, "m", .15)
        self.send(x, y, "d", .15)
        for i in range(1, steps + 1):
            self.send(round(x + (u - x) * i / steps), round(y + (v - y) * i / steps), "m", .12)
        self.send(u, v, "u", 2)

    def restore(self, game):
        if game == "album":
            for scene, x, y, count in (("1a0827", 314, 274, 1), ("dd53b", 320, 282, 1),
                                        ("2a41c", 414, 219, 6), ("13e8a4", 530, 275, 7),
                                        ("1a3d71", 102, 200, 1)):
                self.enter(scene, 2 if scene == "1a3d71" else .4)
                self.send(x, y, count=count, delay=.2)
        else:
            self.enter("73ba7", 10)
            self.send(318, 192)
            self.send(530, 268)

    def close(self):
        if self.proc.poll() is None:
            self.proc.terminate()
            self.proc.wait(timeout=15)


def verify_page_release(log, scene):
    """A restored scene can draw while the notebook toolbar is still locked."""
    _, start, page = log.rpartition(f"'Scene Started' to {scene} ".encode())
    if not start:
        raise ValueError(f"No scene start for {scene}")
    before, turn, after = page.partition(b"'tourne_start' posted message (900,200)")
    for completion in (b"fin_clonage_objet", b"fin_restaure_plat"):
        if b"'" + completion + b"' to " not in before:
            raise ValueError(f"Missing {completion.decode()} before page turn in {scene}")
    if not turn or b"'libere_tourne' to " not in after:
        raise ValueError(f"Notebook controls still locked in {scene}")


def ending(p, game):
    if game == "album":
        p.enter("1a546d", 10)
        p.send(469, 441)
        p.enter("19e2d4", 10)
        p.drag(270, 370, 607, 154)
        p.send(408, 40)
        p.enter("1a546d", 9)
        p.drag(596, 142, 214, 192)
        p.wait("posted message (900,800) 'tresor_trouve'")
        for scene in ("78371", "7ba2c", "1a546d"):
            p.wait(f"'Scene Started' to {scene} ")
    elif game == "voyage":
        p.enter("19ea29", 12)
        p.send(532, 441)
        p.enter("19e177", 12)
        p.drag(601, 311, 490, 196)
        for scene in ("19e177", "19953", "15ff02"):
            p.wait(f"posted message (900,991) 'wingame' to {scene} ")
        p.enter("19e66c", 52)
        p.drag(362, 386, 367, 323)
        p.wait("'Play' to b849d ")
        p.wait("Object b849d 'film5.mov' posted message (805,0)")
    else:
        p.enter("7bce0", 12)
        p.send(531, 441)
        p.enter("19ea29", 12)
        p.drag(610, 170, 323, 337, steps=2)
        p.send(46, 411, delay=4)
        p.send(124, 147)
        p.wait("'Scene Started' to 18ece6 ")
        p.wait("Object 1891e4 'film5.mov' posted message (805,0)")
        p.wait("'Scene Started' to 10a153 ")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("player", type=Path, help="diagnostic scummvm.exe")
    parser.add_argument("game", choices=("album", "voyage", "island"))
    parser.add_argument("media", type=Path)
    parser.add_argument("saves", type=Path, help="directory with a single notebook in slot 1")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--pack", action="store_true", help="saves is the extracted Human tests directory for this title")
    mode.add_argument("--restore", metavar="GUID", help="check this scene instead of playing the ending")
    mode.add_argument("--gallery", choices=list("ABCD"), help="Island gallery checkpoint to steer")
    parser.add_argument("--alternate-a", action="store_true", help="aim for the center hole second in Gallery A")
    parser.add_argument("--mid-save", action="store_true", help="save after the first D plate")
    parser.add_argument("--seed", type=int, default=42, help="Island gallery entry seed")
    args = parser.parse_args()
    if args.gallery and args.game != "island":
        parser.error("--gallery is for Island")
    if args.alternate_a and args.gallery != "A":
        parser.error("--alternate-a requires --gallery A")
    if args.mid_save and args.gallery not in ("A", "C", "D"):
        parser.error("--mid-save requires a route through D")
    cases = CHECKPOINTS[args.game] if args.pack else {"": args.restore}
    for name, target in cases.items():
        p = Probe(args.player.resolve(strict=True), args.game, args.media.resolve(strict=True),
                  (args.saves / name).resolve(strict=True), args.seed)
        try:
            p.restore(args.game)
            if args.gallery:
                from gallery_regression import play
                play(p, args.media, args.gallery, args.mid_save, args.alternate_a)
            elif target:
                scene = f"{int(target, 16):x}"
                p.enter(scene, 5)
                if scene in CHECKPOINTS[args.game].values():
                    verify_page_release(p.log.read_bytes(), scene)
            else:
                ending(p, args.game)
            print("PASS", args.game, name or target or args.gallery or "ending", flush=True)
        finally:
            p.close()


if __name__ == "__main__":
    main()

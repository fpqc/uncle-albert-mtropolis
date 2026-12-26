"""Replay the engine series on a pinned git archive and optionally compare a build tree."""

import argparse
from contextlib import contextmanager
import difflib
import hashlib
import os
from pathlib import Path
import re
import subprocess
import tarfile
import tempfile

ROOT = Path(__file__).resolve().parents[1]
PATCHES = ROOT / "patches"
PIN = "2bbefad4a420d18cb50a67e18749df05638f1c9e"


def series():
    entries = (PATCHES / "series").read_text().splitlines()
    if not entries or entries != sorted(set(entries)):
        raise SystemExit("Expected unique numbered patches in order")
    paths = {}
    for entry in entries:
        if not re.fullmatch(r"engine/[0-9]{2}-[a-z-]+\.patch", entry):
            raise SystemExit(f"Invalid entry: {entry}")
        patch = PATCHES / entry
        names = re.findall(r"^\+\+\+ b/(\S+)", patch.read_text(), re.M)
        if not names or names != sorted(set(names)):
            raise SystemExit(f"Expected sorted file diffs in {entry}")
        for name in names:
            if name != "engines/mtropolis/module.mk" and not re.fullmatch(r"engines/mtropolis/(plugin/)?[a-z_]+\.(cpp|h)", name):
                raise SystemExit(f"Out of scope: {name}")
            if name in paths or name.endswith("/detection_tables.h"):
                raise SystemExit(f"Duplicate or detector: {name}")
            paths[name] = patch
    if set(paths.values()) != set((PATCHES / "engine").glob("*.patch")):
        raise SystemExit("Engine patches must match the manifest")
    return paths


def normalized(path):
    return path.read_bytes().replace(b"\r\n", b"\n")


@contextmanager
def applied(archive_path):
    paths = series()
    private = ROOT / ".private"
    private.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=private) as scratch:
        base = Path(scratch)
        env = dict(os.environ, GIT_CEILING_DIRECTORIES=str(private.resolve()),
                   TEMP=scratch, TMP=scratch, TMPDIR=scratch)
        with archive_path.open("rb") as stream:
            commit = subprocess.check_output(["git", "get-tar-commit-id"], stdin=stream, env=env)
        if commit.decode().strip() != PIN:
            raise SystemExit(f"Expected ScummVM {PIN}")
        original = {}
        with tarfile.open(archive_path, "r:") as archive:
            for name in paths:
                if name == "engines/mtropolis/plugin/opal.cpp" and name not in archive.getnames():
                    original[name] = b""
                    continue
                info = archive.getmember(name)
                if not info.isfile():
                    raise SystemExit(f"Not a regular file: {name}")
                original[name] = archive.extractfile(info).read().replace(b"\r\n", b"\n")
                dest = base / name
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes(original[name])
        for patch in dict.fromkeys(paths.values()):
            subprocess.run(["git", "apply", "--whitespace=error", str(patch)],
                           cwd=base, env=env, check=True)
        yield paths, original, base


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("--compare", type=Path, help="patched source root, excluding detectors")
    parser.add_argument("--export", type=Path, help="write regenerated patches for --compare to a new directory")
    args = parser.parse_args()
    if args.export and not args.compare:
        parser.error("--export requires --compare")
    with applied(args.archive) as (paths, original, base):
        digest = hashlib.sha256()
        changed = []
        regenerated = {}
        for name, patch in paths.items():
            result = normalized(base / name)
            digest.update(name.encode() + b"\0" + hashlib.sha256(result).digest())
            candidate = normalized(args.compare / name) if args.compare else result
            if result != candidate:
                changed.append(name)
            regenerated.setdefault(patch, []).extend(difflib.diff_bytes(
                difflib.unified_diff, original[name].splitlines(True), candidate.splitlines(True),
                b"a/" + name.encode() if original[name] else b"/dev/null", b"b/" + name.encode()))
        print(f"{len(regenerated)} patches, {len(paths)} engine files: {digest.hexdigest()}")
        if args.export:
            args.export.mkdir(parents=True, exist_ok=False)
            for patch, lines in regenerated.items():
                (args.export / patch.name).write_bytes(b"".join(lines))
        if changed:
            print("Different files:", *changed, sep="\n")
            if not args.export:
                raise SystemExit(1)
        else:
            for patch, lines in regenerated.items():
                if b"".join(lines) != normalized(patch):
                    raise SystemExit(f"Noncanonical patch: {patch}")


if __name__ == "__main__":
    main()

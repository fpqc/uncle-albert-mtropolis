#!/usr/bin/env python3
"""Run the asset-free C++ controls on a patched ScummVM source tree."""

import argparse
from pathlib import Path
import subprocess
import sys


CHECKS = (
    "pending-scene",
    "scene-returns",
    "player-controls",
    "media-restart",
    "script-arithmetic",
    "asset-owners",
    "timer-poll",
    "element-geometry",
    "object-slots",
    "messenger-binding",
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tree", type=Path, help="patched ScummVM root")
    parser.add_argument("--cxx", default="c++", help="native C++14 compiler")
    args = parser.parse_args()
    if not (args.tree / "engines/mtropolis/runtime.cpp").is_file():
        parser.error("Expected a ScummVM checkout with the mTropolis engine")
    for check in CHECKS:
        script = Path(__file__).with_name(f"check-{check}.py")
        subprocess.run([sys.executable, "-B", str(script), str(args.tree),
                        "--cxx", args.cxx], check=True)


if __name__ == "__main__":
    main()

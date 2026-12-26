"""Create synthetic Fairy Tale journal pictures in a new test save directory."""

import argparse
from pathlib import Path
import struct


def solid(bgr):
    pixels = bgr * (252 * 364)
    header = struct.pack("<2sIHHIIiiHHIIiiII", b"BM", 54 + len(pixels), 0, 0, 54,
                         40, 252, 364, 1, 24, 0, len(pixels), 0, 0, 0, 0)
    return header + pixels


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="Must not already exist")
    first = parser.add_mutually_exclusive_group()
    first.add_argument("--omit-first", action="store_true", help="Allow the shipped sample to appear")
    first.add_argument("--blank-first", action="store_true", help="Shadow the sample with an empty file")
    args = parser.parse_args()
    args.directory.mkdir(parents=True, exist_ok=False)
    pictures = [solid(bytes((0, 0, 255))), b"", solid(bytes((255, 0, 0))), b"BM"]
    for number, picture in enumerate(pictures, 1):
        if number == 1 and args.omit_first:
            continue
        with (args.directory / f"ftts.bitmap-data-pic{number:03d}.bmp").open("xb") as output:
            output.write(b"" if number == 1 and args.blank_first else picture)


if __name__ == "__main__":
    main()

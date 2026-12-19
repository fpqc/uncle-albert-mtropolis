"""Validate the UA Mono assets and optional unpacked Windows build directories."""
from argparse import ArgumentParser
from pathlib import Path
import re


FONTS = Path(__file__).resolve().parents[1] / "fonts"
CODES = {n for n in range(32, 256)
         if n != 127 and bytes([n]).decode("cp1252", "ignore")}


def check(path, size):
    source = path.read_text(encoding="ascii")
    if f"SIZE {size} 96 96" not in source.splitlines():
        raise ValueError(f"{path}: wrong size or resolution")
    glyphs = source.split("STARTCHAR ")[1:]
    if len(glyphs) != len(CODES) or f"CHARS {len(CODES)}" not in source.splitlines():
        raise ValueError(f"{path}: wrong glyph count")
    seen = set()
    advances = set()
    for glyph in glyphs:
        lines = glyph.splitlines()
        fields = {line.split()[0]: line.split()[1:] for line in lines[:lines.index("BITMAP")]}
        code = int(fields["ENCODING"][0])
        width, height, _, _ = map(int, fields["BBX"])
        rows = lines[lines.index("BITMAP") + 1:lines.index("ENDCHAR")]
        digits = 2 * ((width + 7) // 8)
        if len(rows) != height or not all(re.fullmatch(f"[0-9A-Fa-f]{{{digits}}}", row) for row in rows):
            raise ValueError(f"{path}: malformed bitmap {code}")
        if code not in (32, 160, 173) and not any(int(row, 16) for row in rows):
            raise ValueError(f"{path}: empty glyph {code}")
        seen.add(code)
        advances.add(tuple(map(int, fields["DWIDTH"])))
    if seen != CODES or len(advances) != 1:
        raise ValueError(f"{path}: incomplete encoding or variable advances")
    advance, vertical = advances.pop()
    if advance <= 0 or vertical:
        raise ValueError(f"{path}: invalid advance")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("build", nargs="*", type=Path)
    args = parser.parse_args()
    files = [FONTS / "OFL.txt"]
    for size in (7, 8, 9, 10, 11, 12, 14, 16):
        for suffix in ("", "b"):
            path = FONTS / f"ua-mono-{size}{suffix}.bdf"
            check(path, size)
            files.append(path)
    for source in files:
        expected = source.read_bytes()
        if not expected:
            raise ValueError(f"{source}: empty file")
        for build in args.build:
            if (build / source.name).read_bytes() != expected:
                raise ValueError(f"{build}: mismatched {source.name}")
    print(f"{len(files)-1} strikes, {len(CODES)} codes each, {len(args.build)} packages checked")


if __name__ == "__main__":
    main()

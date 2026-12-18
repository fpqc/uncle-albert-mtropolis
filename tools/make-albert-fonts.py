"""Regenerate the OFL bitmap strikes from the pinned Cousine files in argv[1]."""
from hashlib import sha256
from pathlib import Path
import sys

from PIL import Image, ImageDraw, ImageFont


def strike(path, points, suffix):
    face = ImageFont.truetype(str(path), round(points * 96 / 72))
    advance = round(face.getlength("M"))
    ascent, descent = face.getmetrics()
    height = ascent + descent
    # Preserve overhangs while keeping fixed advances for wrapping.
    width = advance + 2
    glyphs = []
    for code in range(32, 256):
        if code == 127:
            continue
        try:
            char = bytes([code]).decode("cp1252")
        except UnicodeDecodeError:
            continue
        image = Image.new("L", (width, height))
        ImageDraw.Draw(image).text((1, ascent), char, font=face, fill=255, anchor="ls")
        data = image.point(lambda x: 255 if x >= 95 else 0, "1").tobytes()
        stride = (width + 7) // 8
        rows = [data[i:i + stride].hex().upper() for i in range(0, len(data), stride)]
        glyphs.append("\n".join([f"STARTCHAR c{code}", f"ENCODING {code}",
                                 "SWIDTH 600 0", f"DWIDTH {advance} 0",
                                 f"BBX {width} {height} -1 {-descent}", "BITMAP",
                                 *rows, "ENDCHAR"]))
    lines = ["STARTFONT 2.1", "COMMENT Derived from Cousine under SIL OFL 1.1, see OFL.txt",
             f"FONT UA-Mono-{points}{suffix}", f"SIZE {points} 96 96",
             f"FONTBOUNDINGBOX {width} {height} -1 {-descent}", "STARTPROPERTIES 3",
             f"FONT_ASCENT {ascent}", f"FONT_DESCENT {descent}", "DEFAULT_CHAR 63",
             "ENDPROPERTIES", f"CHARS {len(glyphs)}", *glyphs, "ENDFONT", ""]
    output = Path(__file__).resolve().parents[1] / "fonts" / f"ua-mono-{points}{suffix}.bdf"
    output.write_bytes("\n".join(lines).encode("ascii"))


if __name__ == "__main__":
    for style, suffix, digest in [
        ("Regular", "", "1da22250675fc4c42fcf3a9736c44bc0570516105331443b663fd5cfbd1412fe"),
        ("Bold", "b", "17c8a7245156d2253531c9e529474937b09d9f641c5ae7695c5e33f22822eef4"),
    ]:
        source = Path(sys.argv[1]) / f"Cousine-{style}.ttf"
        if sha256(source.read_bytes()).hexdigest() != digest:
            raise SystemExit(f"Wrong Cousine revision for {source}")
        for size in (7, 8, 9, 10, 11, 12, 14, 16):
            strike(source, size, suffix)

#!/usr/bin/env python3
"""Compare element geometry and indexed transparency with the Windows player."""

import argparse
import hashlib
from pathlib import Path
import subprocess
import sys
import tempfile


SETUP = r"""
#define FORBIDDEN_SYMBOL_ALLOW_ALL
#include "common/rect.h"
#include <stdio.h>
#include <initializer_list>
void emit(const Common::Rect &r) {
    printf("%d %d %d %d ", r.left, r.top, int(r.right)-r.left, int(r.bottom)-r.top);
}
"""

KEY = r"""
enum { kProjectPlatformWindows = 1, kRuntimeVersion200 = 200 };
struct Project {
    int platform, version;
    int getPlatform() const { return platform; }
    int getRuntimeVersion() const { return version; }
};
const Project win1{1, 110}, win2{1, 200}, mac{0, 110};

struct ColorRGB8 {
    byte r, g, b;
    ColorRGB8(byte x, byte y, byte z) : r(x), g(y), b(z) {}
    bool operator==(const ColorRGB8 &c) const { return r == c.r && g == c.g && b == c.b; }
};

struct Palette {
    enum { kNumColors = 256 };
    byte entries[3 * kNumColors] = {};
    const byte *getPalette() const { return entries; }
};
"""

TEST = r"""
// Original player, 8-bit row [0,17,42,255] twice. A one bit accepts a hit.
void checkKey(std::initializer_list<int> slots, byte key, byte hits) {
    Palette palette;
    for (int i : slots) {
        palette.entries[3*i] = 31;
        palette.entries[3*i+1] = 79;
        palette.entries[3*i+2] = 93;
    }
    const ColorRGB8 color(31,79,93);
    const byte actual = indexedColorKey(palette, color, &win1);
    assert(actual == key);
    if (slots.size())
        assert(indexedColorKey(palette, color, &win2) == key);
    int mask = 0;
    const byte pixels[] = {0,17,42,255,0,17,42,255};
    for (int i = 0; i < 8; ++i)
        mask |= (pixels[i] != actual) << i;
    assert(mask == hits);
    if (slots.size() == 2 && key == 255)
        assert(indexedColorKey(palette, color, &mac) == 17);
}

// Each line covers the 4096 cell centers in the original table order.
void checkCube(int offset) {
    Palette palette;
    for (int i = 0; i < 256; ++i) {
        int j = i == 192 ? 23 : i;
        palette.entries[3*i] = byte(j * 47 + offset * 3);
        palette.entries[3*i+1] = byte(j * 91 + offset * 29);
        palette.entries[3*i+2] = byte(j * 113 + offset * 77);
    }
    if (offset == 1) {
        // Slot 11 would be closest to the exact RGB. The cell maps to 208.
        assert(indexedColorKey(palette, ColorRGB8(16,10,10), &win2) == 208);
        assert(indexedColorKey(palette, ColorRGB8(16,10,10), &win1) == 0);
    }
    for (int i = 0; i < 4096; ++i) {
        ColorRGB8 color((i & 15)*16+8, ((i >> 4) & 15)*16+8, (i >> 8)*16+8);
        printf("%d ", indexedColorKey(palette, color, &win2));
    }
    puts("");
}

int main() {
    for (int i = 0; i < 3; ++i)
        checkCube(i);
    checkKey({17,42}, 17, 0xdd);
    checkKey({17,255}, 255, 0x77);
    checkKey({0,17,255}, 0, 0xee);
    checkKey({42}, 42, 0xbb);
    checkKey({255}, 255, 0x77);
    checkKey({}, 0, 0xee);
    using Common::Rect;
    VisualElementTransitionProperties p;
    const Rect src[] = {Rect(0,0,169,71), Rect(5,7,18,18), Rect(0,0,640,480), Rect(0,0,2,1)};
    const Rect dst[] = {Rect(28,344,197,415), Rect(-10,-8,35,26), Rect(0,0,640,480), Rect(0,0,11,5)};
    for (int i = 0; i < 4; ++i) {
        for (unsigned total : {8,20}) {
            for (unsigned step = 0; step <= total; ++step) {
                for (bool conceal : {false,true}) {
                    for (bool iris : {true,false}) {
                        Rect s = src[i], d = dst[i];
                        p.setGeometry(conceal ? total-step : step, total, iris);
                        p.applyGeometry(s,d);
                        emit(s);
                        emit(d);
                        puts("");
                    }
                }
            }
        }
    }
    Rect s = src[1], d = dst[1];
    p.setGeometry(3,0,true);
    p.applyGeometry(s,d);
    assert(s == src[1] && d == dst[1]);
}
"""


def harness(source):
    h = (source / "runtime.h").read_text(encoding="utf8")
    cpp = (source / "runtime.cpp").read_text(encoding="utf8")
    start = h.index("class VisualElementTransitionProperties {")
    decl = h[start:h.index("\n};", start) + 3]
    start = cpp.index("VisualElementTransitionProperties::VisualElementTransitionProperties(")
    elements = (source / "elements.cpp").read_text(encoding="utf8")
    key = elements[elements.index("static byte indexedColorKey("):elements.index("static uint32 imageColorKey(")]
    return SETUP + KEY + key + decl + "\n" + cpp[start:cpp.index("bool VisualElementTransitionProperties::isDirty", start)] + TEST


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tree", type=Path, help="patched ScummVM root")
    parser.add_argument("--cxx", default="c++")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as work:
        test = Path(work) / "test.cpp"
        exe = Path(work) / "test.exe"
        test.write_text(harness(args.tree / "engines/mtropolis"), encoding="utf8")
        # These native tests only need the host byte order from configure.
        config = Path(work) / "config.h"
        config.write_text(f"#define SCUMM_{sys.byteorder.upper()}_ENDIAN 1\n", encoding="ascii")
        subprocess.run([args.cxx, "-std=c++14", "-DHAVE_CONFIG_H", "-I", work,
                        "-I", str(args.tree), str(test), "-o", str(exe)], check=True)
        rows = [tuple(map(int, line.split())) for line in subprocess.check_output([str(exe)]).splitlines()]

    # SHA-256 of the three original 2.0 inverse palettes. See notes/set-and-masks.md.
    for expected in ("05e9855649b78f276ef0273de8732dc8aadcd555808830417fd52903bf658ea4",
                     "fc6684f59a660a49ada5f065aff5732d73d063b5cfd1958c178b4e1aca60bfed",
                     "9d4a7769b4a28f626a49ce56d4d83dafd48add5e9efa54521d14bc45aef899ed"):
        assert hashlib.sha256(bytes(rows.pop(0))).hexdigest() == expected

    # Source and destination left, top, width, height at 3/8, including a negative origin.
    assert rows[132] == (9, 11, 4, 3, 3, 4, 14, 9)
    assert rows[133] == (5, 7, 13, 11, 4, 3, 16, 12)
    assert rows[134] == (8, 9, 7, 6, 0, -2, 24, 18)
    assert rows[135] == (5, 7, 13, 11, -1, -1, 27, 20)
    # Each Windows BASIC call was intercepted before the blit. See notes/timer-poll.md.
    data = "\n".join(" ".join(map(str, row)) for row in rows).encode("ascii")
    assert len(rows) == 480 and hashlib.sha256(data).hexdigest() == "cfe65e2729cee28b967227da3cada5ebd8893e5b17e38f975789981f49901e03"
    print("Passed 480 geometric cases, six indexed keys and three inverse palettes")


if __name__ == "__main__":
    main()

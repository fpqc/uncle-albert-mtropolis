#!/usr/bin/env python3
"""Compare the patched element geometry with the Windows BASIC drawing convention."""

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

TEST = r"""
int main() {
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
    return SETUP + decl + "\n" + cpp[start:cpp.index("bool VisualElementTransitionProperties::isDirty", start)] + TEST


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

    # Source and destination left, top, width, height at 3/8, including a negative origin.
    assert rows[132] == (9, 11, 4, 3, 3, 4, 14, 9)
    assert rows[133] == (5, 7, 13, 11, 4, 3, 16, 12)
    assert rows[134] == (8, 9, 7, 6, 0, -2, 24, 18)
    assert rows[135] == (5, 7, 13, 11, -1, -1, 27, 20)
    # Each Windows BASIC call was intercepted before the blit. See notes/timer-poll.md.
    data = "\n".join(" ".join(map(str, row)) for row in rows).encode("ascii")
    assert len(rows) == 480 and hashlib.sha256(data).hexdigest() == "cfe65e2729cee28b967227da3cada5ebd8893e5b17e38f975789981f49901e03"
    print("Passed 480 rectangular iris and zoom checks")


if __name__ == "__main__":
    main()

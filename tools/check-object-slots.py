#!/usr/bin/env python3
"""Test the Windows ListMod object record branch with synthetic streams."""

import argparse
from pathlib import Path
import subprocess
import tempfile


SETUP = r"""
#include <assert.h>
#include <stdint.h>
#include <string.h>
using int64 = int64_t;
using uint8 = uint8_t;
using uint32 = uint32_t;
enum { kDataFormatWindows = 1, kContentsTypeObject = 6 };
enum Status { kDataReadErrorNone, kDataReadErrorReadFailed, tagged };
struct Prefix {
    uint32 subObjectSize;
    int plugInRevision = 3, rev = 1001;
    int getRevision() const { return rev; }
};
struct Reader {
    int64 pos = 1020;
    int64 remain = 72;
    int format = kDataFormatWindows;
    int getDataFormat() const { return format; }
    int64 tell() const { return pos; }
    template<size_t N> bool readBytes(uint8 (&row)[N]) {
        if (remain < int64(N))
            return false;
        memset(row, 0xa5, N);
        pos += N;
        remain -= N;
        return true;
    }
};
struct Data {
    bool hasObjectSlots = false;
    Status parse(Reader &reader, Prefix prefix, uint32 numValues, int contentsType = kContentsTypeObject) {
        int64 privateDataPos = 1000;
"""
TEST = r"""
        return tagged;
    }
};
int main() {
    Reader r;
    Data data;
    Prefix p{92};
    p.plugInRevision = 5;
    assert(data.parse(r,p,2) == tagged);
    p.plugInRevision = 3;
    p.rev = 2001;
    assert(data.parse(r,p,2) == tagged);
    p.rev = 1001;
    r.format = 0;
    assert(data.parse(r,p,2) == tagged);
    r.format = kDataFormatWindows;
    assert(data.parse(r,p,2,5) == tagged);
    assert(data.parse(r,p,1) == kDataReadErrorReadFailed);
    assert(data.parse(r,p,3) == kDataReadErrorReadFailed);
    assert(data.parse(r,p,0x40000002) == kDataReadErrorReadFailed);
    assert(data.parse(r,Prefix{19},0) == kDataReadErrorReadFailed);
    assert(!data.hasObjectSlots && r.pos == 1020);
    Reader cut;
    cut.remain = 71;
    assert(data.parse(cut,p,2) == kDataReadErrorReadFailed);
    assert(!data.hasObjectSlots);
    r.remain += 1;
    assert(data.parse(r,p,2) == kDataReadErrorNone);
    assert(data.hasObjectSlots && r.remain == 1 && r.pos == 1092);
    Data empty;
    Reader start;
    assert(empty.parse(start,Prefix{20},0) == kDataReadErrorNone);
    assert(empty.hasObjectSlots && start.pos == 1020);
}
"""


def harness(source):
    cpp = (source / "plugin/standard_data.cpp").read_text(encoding="utf8")
    begin = cpp.index("if (contentsType == kContentsTypeObject")
    end = cpp.index("values = new PlugInTypeTaggedValue", begin)
    return SETUP + cpp[begin:end] + TEST


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tree", type=Path, help="patched ScummVM root")
    parser.add_argument("--cxx", default="c++")
    args = parser.parse_args()
    source = args.tree / "engines/mtropolis"
    with tempfile.TemporaryDirectory() as work:
        test = Path(work) / "test.cpp"
        exe = Path(work) / "test.exe"
        test.write_text(harness(source), encoding="utf8")
        subprocess.run([args.cxx, "-std=c++14", str(test), "-o", str(exe)], check=True)
        subprocess.run([str(exe)], check=True)
    print("Passed ListMod row bounds, count, truncation and version checks")


if __name__ == "__main__":
    main()

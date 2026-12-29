#!/usr/bin/env python3
"""Compile the actual MiniScript arithmetic instructions against a two-value stack."""
import argparse
from pathlib import Path
import subprocess
import tempfile


SETUP = r"""
#include <assert.h>
#include <stdint.h>
#include <math.h>
#include <limits.h>
using int16 = int16_t;
using int32 = int32_t;
using int64 = int64_t;
using uint32 = uint32_t;
namespace Common { struct Point { int16 x, y; Point(int16 a=0,int16 b=0): x(a),y(b) {} }; }
namespace DynamicValueTypes { enum { kInteger, kFloat, kBoolean, kPoint }; }
using namespace DynamicValueTypes;
enum { kProjectPlatformWindows, kMac, kRuntimeVersion200 = 200 };
enum MiniscriptInstructionOutcome { kMiniscriptInstructionOutcomeContinue, kMiniscriptInstructionOutcomeFailed };
struct DynamicValue {
    int type;
    double n;
    int getType() const { return type; }
    int32 getInt() const { return int32(n); }
    double getFloat() const { return n; }
    bool getBool() const { return n != 0; }
    void setInt(int32 i) { type = kInteger; n = i; }
    void setFloat(double x) { type = kFloat; n = x; }
    Common::Point getPoint() const { assert(false); return {}; }
    void setPoint(Common::Point) { assert(false); }
};
struct Project {
    int platform, version;
    int getPlatform() const { return platform; }
    int getRuntimeVersion() const { return version; }
};
struct MiniscriptThread {
    Project project;
    struct Slot { DynamicValue value; } stack[2];
    int count = 2, errors = 0;
    void error(const char *) { ++errors; }
    int getStackSize() const { return count; }
    MiniscriptThread *getRuntime() { return this; }
    Project *getProject() { return &project; }
    Slot &getStackValueFromTop(int i) { return stack[1-i]; }
    void popValues(int n) { count -= n; }
    MiniscriptInstructionOutcome dereferenceRValue(int) { return kMiniscriptInstructionOutcomeContinue; }
};
struct MiniscriptInstruction {
    virtual MiniscriptInstructionOutcome execute(MiniscriptThread *thread) const = 0;
};
"""

TEST = r"""
void check(const MiniscriptInstruction &op, DynamicValue a, DynamicValue b, int type,
           double expected, int platform=kProjectPlatformWindows, int version=200) {
    MiniscriptThread t = {{platform,version}, {{a},{b}}};
    auto outcome = op.execute(&t);
    if (type < 0) {
        assert(outcome == kMiniscriptInstructionOutcomeFailed && t.errors == 1 && t.count == 2);
    } else {
        assert(outcome == kMiniscriptInstructionOutcomeContinue && !t.errors && t.count == 1);
        assert(t.stack[0].value.type == type && t.stack[0].value.n == expected);
    }
}
int main() {
    DynamicValue a{kInteger,105}, b{kInteger,55};
    check(Add(), a, b, kInteger,160);
    check(Sub(), a, b, kInteger,50);
    check(Mul(), a, b, kInteger,5775);
    check(Add(), a, {kFloat,55}, kFloat,160);
    check(Sub(), {kFloat,105}, b, kFloat,50);
    check(Mul(), {kFloat,105}, {kFloat,55}, kFloat,5775);
    check(Div(), {kInteger,8}, {kInteger,2}, kFloat,4);
    check(DivInt(), {kInteger,-105}, b, kInteger,-1);
    check(Modulo(), {kInteger,-105}, b, kInteger,-50);
    // 2.0 div rounds the individual operands with floor(x + 0.5).
    check(DivInt(), {kFloat,-7.8}, {kFloat,2.8}, kInteger,-2);
    check(DivInt(), {kFloat,-5.5}, {kInteger,2}, kInteger,-2);
    check(DivInt(), {kInteger,5}, {kFloat,-1.5}, kInteger,-5);
    check(DivInt(), {kFloat,5.5}, {kFloat,2}, kInteger,3);
    check(DivInt(), {kFloat,1}, {kFloat,-0.5}, -1,0);
    check(DivInt(), {kInteger,1}, {kFloat,0.499}, -1,0);
    check(DivInt(), {kFloat,1e20}, b, -1,0);
    check(DivInt(), {kFloat,-7.8}, {kFloat,2.8}, kFloat,-3,kMac);
    check(DivInt(), {kFloat,-7.8}, {kFloat,2.8}, kFloat,-3,kProjectPlatformWindows,112);
    // Mixed mod stays floating and floors the quotient, not each operand.
    check(Modulo(), {kFloat,-5.5}, {kInteger,2}, kFloat,0.5);
    check(Modulo(), {kFloat,-7.8}, {kFloat,2.8}, kFloat,0.5999999999999996);
    check(Modulo(), {kInteger,1}, {kFloat,0.1}, kFloat,-5.551115123125783e-17);
    check(Modulo(), {kInteger,1}, {kFloat,0.1}, kFloat,fmod(1.0,0.1),kMac);
    check(Modulo(), a, {kInteger,-55}, kInteger,50);
    check(DivInt(), a, {kInteger,0}, -1,0);
    check(Modulo(), a, {kInteger,0}, -1,0);
    check(Add(), {kInteger,INT32_MAX}, {kInteger,3}, kInteger,-2147483646);
    check(Mul(), {kInteger,INT32_MAX}, {kInteger,3}, kInteger,2147483645);
    check(Modulo(), {kInteger,INT32_MIN}, {kInteger,-1}, kInteger,0);
    check(Add(), a, b, kFloat,160,kMac);
    check(Add(), a, b, kFloat,160,kProjectPlatformWindows,112);
}
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tree", type=Path)
    parser.add_argument("--cxx", default="c++")
    args = parser.parse_args()
    engine = args.tree / "engines/mtropolis"
    header = (engine / "miniscript.h").read_text(encoding="utf8")
    cpp = (engine / "miniscript.cpp").read_text(encoding="utf8")
    classes = header[header.index("class BinaryArithInstruction :"):header.index("class And :")]
    code = cpp[cpp.index("MiniscriptInstructionOutcome BinaryArithInstruction::execute("):
               cpp.index("// Object reference variables retain")]
    with tempfile.TemporaryDirectory() as work:
        source = Path(work) / "math.cpp"
        exe = Path(work) / "math.exe"
        source.write_text(SETUP + classes + code + TEST, encoding="utf8")
        subprocess.run([args.cxx, "-std=c++14", str(source), "-o", str(exe)], check=True)
        subprocess.run([str(exe)], check=True)
    print("Passed integer, mixed, signed division, overflow and platform arithmetic checks")


if __name__ == "__main__":
    main()

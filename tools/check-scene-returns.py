#!/usr/bin/env python3
"""Exercise scene modes and history from a patched source tree without game data."""

import argparse
from pathlib import Path
import subprocess
import tempfile


# Use the production numeric conversion, flag selection and history consumption.
# Skip scene resolution, rendering, and event delivery. The small model below
# supplies an active scene and the queue that would record each transition.
SETUP = r"""
#include <assert.h>
#include <stdint.h>
#include <limits>
#include <initializer_list>
template<class T> struct TestStack {
    T slots[8];
    unsigned count = 0;
    bool empty() const { return !count; }
    unsigned size() const { return count; }
    T &back() { assert(count); return slots[count-1]; }
    void push_back(T entry) { assert(count < 8); slots[count++] = entry; }
    void pop_back() { assert(count); --count; }
};

using int32 = int32_t;
enum { kProjectPlatformWindows, otherPlatform, kRuntimeVersion200 = 200 };
enum MiniscriptInstructionOutcome {
    kMiniscriptInstructionOutcomeContinue, kMiniscriptInstructionOutcomeFailed
};
namespace DynamicValueTypes { enum Type { kInteger, kFloat, kInvalid }; }
struct DynamicValue {
    DynamicValueTypes::Type type;
    double value;
    DynamicValueTypes::Type getType() const { return type; }
    int32 getInt() const { return static_cast<int32>(value); }
    double getFloat() const { return value; }
};
struct SceneReturnListEntry {
    int scene;
    bool overlay;
};
struct Project {
    int platform = kProjectPlatformWindows;
    int version = 110;
    int getPlatform() const { return platform; }
    int getRuntimeVersion() const { return version; }
};
struct MiniscriptThread {
    Project project;
    MiniscriptThread *getRuntime() { return this; }
    Project *getProject() { return &project; }
};
struct WorldManagerInterface : MiniscriptThread {
    int32 _opInt = 0;
    TestStack<SceneReturnListEntry> _sceneReturnList;
    MiniscriptInstructionOutcome setOpInt(MiniscriptThread *, const DynamicValue &);
    void leave(int id);
    SceneReturnListEntry take();
};
"""

TEST = r"""
int main() {
    using namespace DynamicValueTypes;
    struct Mode { double n; int stored; bool remember, overlay; };
    Mode modes[] = {
        {-2.7,-2,true,false}, {-1,-1,true,false}, {0,0,true,false},
        {1,1,true,false}, {1.9,1,true,false}, {2,2,true,false},
        {3,3,true,false}, {3.9,3,true,false}, {4,4,false,false},
        {5,5,false,false}, {6,6,false,false}, {7,7,true,true},
        {7.9,7,true,true}, {8,8,false,false}
    };
    for (int version : {110, 200}) {
        for (auto m : modes) {
            WorldManagerInterface wm;
            wm.project.version = version;
            auto type = m.n == m.stored ? kInteger : kFloat;
            assert(wm.setOpInt(&wm, {type,m.n}) == kMiniscriptInstructionOutcomeContinue);
            wm.leave(1);
            wm.leave(2);
            assert(wm._opInt == m.stored);
            assert(wm._sceneReturnList.size() == (m.remember ? 2u : 0u));
            if (m.remember) {
                for (int id : {2,1}) {
                    auto record = wm.take();
                    assert(record.scene == id && record.overlay == m.overlay);
                }
                assert(wm._sceneReturnList.empty());
            }
        }
    }
    WorldManagerInterface wm;
    wm._opInt = 2;
    for (double bad : {std::numeric_limits<double>::quiet_NaN(),
                       std::numeric_limits<double>::infinity(), 2147483648.0, -2147483649.0})
        assert(wm.setOpInt(&wm, {kFloat,bad}) == kMiniscriptInstructionOutcomeFailed);
    assert(wm.setOpInt(&wm, {kInvalid,0}) == kMiniscriptInstructionOutcomeFailed);
    assert(wm._opInt == 2);
    wm.project.platform = otherPlatform;
    wm.leave(1);
    wm.leave(2);
    assert(wm._opInt == 0 && wm._sceneReturnList.size() == 1);
    assert(wm.take().scene == 1 && wm._sceneReturnList.size() == 1);
    wm.project.version = 200;
    assert(wm.take().scene == 1 && wm._sceneReturnList.empty());
}
"""


def harness(source):
    start = source.index("MiniscriptInstructionOutcome WorldManagerInterface::setOpInt(")
    setter = source[start:source.index("\n}", start) + 2]
    start = source.index("bool addToReturnList;", source.index("WorldManagerInterface::setCurrentScene("))
    flags = source[start:source.index("thread->getRuntime()->addSceneStateTransition(", start)]
    start = source.index("const SceneReturnListEntry sceneReturn", source.index("void Runtime::executeHighLevelSceneReturn("))
    pop = source[start:source.index("if (sceneReturn.scene == _activeSharedScene)", start)]
    return SETUP + setter + """
void WorldManagerInterface::leave(int id) {
    MiniscriptThread *thread = this;
    """ + flags + """
    if (addToDest || addToReturnList)
        _sceneReturnList.push_back({id,addToDest});
}
SceneReturnListEntry WorldManagerInterface::take() {
    """ + pop + """
    return sceneReturn;
}
""" + TEST


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tree", type=Path, help="patched ScummVM root")
    parser.add_argument("--cxx", default="c++")
    args = parser.parse_args()
    source = (args.tree / "engines/mtropolis/runtime.cpp").read_text(encoding="utf8")
    with tempfile.TemporaryDirectory() as work:
        test = Path(work) / "test.cpp"
        exe = Path(work) / "test.exe"
        test.write_text(harness(source), encoding="utf8")
        subprocess.run([args.cxx, "-std=c++14", str(test), "-o", str(exe)], check=True)
        subprocess.run([str(exe)], check=True)
    print("Passed 14 scene modes on both Windows versions, invalid inputs and platform controls")


if __name__ == "__main__":
    main()

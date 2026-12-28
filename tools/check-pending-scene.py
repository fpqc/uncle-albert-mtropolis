#!/usr/bin/env python3
"""Compile the patched queue method with small stand-ins. No game data required."""
import argparse
from pathlib import Path
import subprocess
import sys
import tempfile

STUBS = """
#define FORBIDDEN_SYMBOL_ALLOW_ALL
#include "common/array.h"
#include <initializer_list>
void error(const char *, ...) { abort(); }

enum { kProjectPlatformWindows, otherPlatform, kRuntimeVersion200 = 200 };
struct Project {
    int platform = kProjectPlatformWindows;
    int version = 100;
    int getPlatform() const { return platform; }
    int getRuntimeVersion() const { return version; }
};
struct HighLevelSceneTransition {
    enum Type { kTypeChangeToScene, kTypeChangeSharedScene, kTypeRequestUnloadScene };
    int scene;
    Type type;
    bool addToDestinationScene;
    bool addToReturnList;
};
struct Runtime {
    Project *_project;
    Common::Array<HighLevelSceneTransition> _pendingSceneTransitions;
    void addSceneStateTransition(const HighLevelSceneTransition &);
};
"""

TEST = """
int main() {
    using T = HighLevelSceneTransition;
    Project project;
    Runtime r{&project, {}};
    auto &q = r._pendingSceneTransitions;
    T a{1, T::kTypeChangeToScene, false, false};
    T b{2, T::kTypeChangeToScene, true, false};
    T c{3, T::kTypeChangeToScene, false, true};
    r.addSceneStateTransition(a);
    r.addSceneStateTransition(a);
    assert(q.size() == 1);
    r.addSceneStateTransition(b);
    assert(q.size() == 1 && q[0].scene == 2 && q[0].addToDestinationScene);
    r.addSceneStateTransition(c);
    assert(q.size() == 1 && q[0].scene == 3 && !q[0].addToDestinationScene && q[0].addToReturnList);
    r.addSceneStateTransition(a);
    assert(q.size() == 1 && q[0].scene == 1 && !q[0].addToReturnList);
    for (auto kind : {T::kTypeChangeSharedScene, T::kTypeRequestUnloadScene}) {
        q.clear();
        r.addSceneStateTransition(a);
        r.addSceneStateTransition({4, kind, false, false});
        r.addSceneStateTransition(b);
        assert(q.size() == 3 && q[0].scene == 1 && q[1].type == kind && q[2].scene == 2);
    }
    for (int i = 0; i < 3; ++i) {
        project.platform = i == 0 ? otherPlatform : kProjectPlatformWindows;
        project.version = i == 1 ? 200 : 100;
        if (i == 2) r._project = nullptr;
        q.clear();
        r.addSceneStateTransition(a);
        r.addSceneStateTransition(a);
        assert(q.size() == 2);
    }
}
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tree", type=Path, help="patched ScummVM root")
    parser.add_argument("--cxx", default="c++")
    args = parser.parse_args()
    source = (args.tree / "engines/mtropolis/runtime.cpp").read_text(encoding="utf8")
    start = source.index("void Runtime::addSceneStateTransition(")
    method = source[start:source.index("\n}", start) + 2]
    with tempfile.TemporaryDirectory() as work:
        test = Path(work) / "test.cpp"
        exe = Path(work) / "test.exe"
        test.write_text(STUBS + method + TEST, encoding="utf8")
        # These native tests only need the host byte order from configure.
        config = Path(work) / "config.h"
        config.write_text(f"#define SCUMM_{sys.byteorder.upper()}_ENDIAN 1\n", encoding="ascii")
        subprocess.run([args.cxx, "-std=c++14", "-DHAVE_CONFIG_H", "-I", work,
                        "-I", str(args.tree), str(test), "-o", str(exe)], check=True)
        subprocess.run([str(exe)], check=True)
    print("Pending scene, list flags, barriers and platform controls passed")


if __name__ == "__main__":
    main()

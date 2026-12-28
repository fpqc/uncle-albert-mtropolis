#!/usr/bin/env python3
"""Check Windows media events with a patched tree and synthetic receivers."""

import argparse
from pathlib import Path
import subprocess
import tempfile


SETUP = r"""
#include <assert.h>
#include <initializer_list>
enum { kProjectPlatformWindows, kOtherPlatform, kRuntimeVersion200 = 200 };
enum MiniscriptInstructionOutcome {
    kMiniscriptInstructionOutcomeContinue, kMiniscriptInstructionOutcomeYieldToVThread
};
struct Structural {
    Structural *parent = nullptr;
    Structural *getParent() const { return parent; }
    Structural *get() { return this; }
};
struct Runtime {
    int platform = kProjectPlatformWindows, version = 110;
    Structural main, shared;
    Runtime *getProject() { return this; }
    Runtime *getRuntime() { return this; }
    int getPlatform() { return platform; }
    int getRuntimeVersion() { return version; }
    int getPlayTime() { return 10000; }
    Structural &getActiveMainScene() { return main; }
    Structural &getActiveSharedScene() { return shared; }
};
using MiniscriptThread = Runtime;
struct VisualElement : Structural {
    Runtime *runtime;
    bool _visible, _visibleByDefault, _initiallyVisible, _paused, _initiallyPaused;
    int changes = 0, events = 0;
    Runtime *getRuntime() const { return runtime; }
    void setVisible(Runtime *, bool show) { _visible = show; }
    void onPauseStateChanged() { ++changes; }
    void resetStateOnSceneChange(Runtime *);
    bool canRestartAssignedAsset() const;
    // Record Show (2), Hide (3) and First Cel (4).
    void signal(int digit) { events = events * 10 + digit; }
    void change(bool show) {
        if (show != _visible) {
            setVisible(runtime, show);
            signal(show ? 2 : 3);
        }
    }
    struct ChangeFlagTaskData { Runtime *runtime; bool desiredFlag = false; };
    void changeVisibilityTask(const ChangeFlagTaskData &d) { change(d.desiredFlag); }
    MiniscriptInstructionOutcome restartAssignedAsset(MiniscriptThread *, bool);
};
struct MToonElement : VisualElement {
    bool _isStopped, _contentsDirty = false;
    int _celStartTimeMSec = 6700;
    MiniscriptInstructionOutcome finishAssetAssignment(MiniscriptThread *);
};
#define CORO_IF(c) if (c) {
#define CORO_ELSE } else {
#define CORO_END_IF }
#define CORO_CALL(method,self,rt,flag) self->change(flag)
"""

TEST = r"""
int main() {
    Runtime r;
    for (int flags = 0; flags < 16; ++flags) {
        VisualElement v;
        v._visible = flags & 1;
        v._paused = flags & 2;
        v._initiallyVisible = flags & 4;
        v._initiallyPaused = flags & 8;
        bool changed = v._paused != v._initiallyPaused;
        v.resetStateOnSceneChange(&r);
        assert(v._visible == v._initiallyVisible && v._visibleByDefault == v._visible);
        assert(v._paused == v._initiallyPaused && v.changes == changed && !v.events);
    }
    Structural child;
    for (int version : {110,200}) {
        r.version = version;
        for (int flags = 0; flags < 32; ++flags) {
            MToonElement m;
            m.runtime = &r;
            m.parent = &child;
            child.parent = (flags & 16) ? &r.main : &r.shared;
            bool show = m._visible = flags & 1;
            bool pause = m._paused = flags & 2;
            bool stop = m._isStopped = flags & 4;
            if (flags & 8)
                child.parent = nullptr;
            m.finishAssetAssignment(&r);
            assert(m._paused == pause);
            if (!child.parent)
                assert(m._visible == show && !m.events && !m._contentsDirty);
            else if (stop && !pause)
                assert(!m._visible && m.events == (show && version == 200 ? 3 : 0));
            else {
                assert(m.events == (version == 110 ? 24 : show ? 324 : 243));
                assert(m._visible == (version == 110 || show));
                assert(!m._isStopped && m._contentsDirty && m._celStartTimeMSec == 10000);
                m.events = 0;
                m._visible = show;
                m.restartAssignedAsset(&r, false);
                assert(m.events == (version == 110 ? 2 : show ? 32 : 23));
            }
        }
    }
    r.platform = kOtherPlatform;
    VisualElement v;
    v.runtime = &r;
    v.parent = &r.main;
    assert(!v.canRestartAssignedAsset());
}
"""


def harness(engine):
    runtime = (engine / "runtime.cpp").read_text(encoding="utf8")
    elements = (engine / "elements.cpp").read_text(encoding="utf8")

    def body(source, name):
        start = source.index(name)
        return source[start:source.index("\n}", start) + 2] + "\n"

    # Run the production state changes in order. Replace only the scheduler
    # and dispatch to the modifier tree with synchronous event observers.
    start = runtime.index("CORO_BEGIN_DEFINITION(VisualElement::RestartAssignedAssetCoroutine)")
    coro = runtime[runtime.index("CORO_BEGIN_FUNCTION", start):runtime.index("CORO_END_FUNCTION", start)]
    send = coro.index("Common::SharedPtr<MessageProperties>")
    end = coro.index("CORO_END_IF", send)
    assert "EventIDs::kAtFirstCel" in coro[send:end]
    return (SETUP + body(runtime, "void VisualElement::resetStateOnSceneChange(")
            + body(runtime, "bool VisualElement::canRestartAssignedAsset(")
            + body(elements, "MiniscriptInstructionOutcome MToonElement::finishAssetAssignment(")
            + """
MiniscriptInstructionOutcome VisualElement::restartAssignedAsset(MiniscriptThread *r, bool cel) {
    struct Params { VisualElement *self; Runtime *runtime; bool firstCel; } data{this,r,cel};
    struct Locals { bool restoreHidden = false; } state;
    auto *params = &data;
    auto *locals = &state;
""" + coro[len("CORO_BEGIN_FUNCTION"):send] + "signal(4);\n" + coro[end:] + """
    return kMiniscriptInstructionOutcomeYieldToVThread;
}
""" + TEST)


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
    print("Passed reparent flags and media restart notifications")


if __name__ == "__main__":
    main()

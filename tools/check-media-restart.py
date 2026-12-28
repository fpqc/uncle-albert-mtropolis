#!/usr/bin/env python3
"""Check Windows media events with a patched tree and synthetic receivers."""

import argparse
from pathlib import Path
import subprocess
import tempfile


SETUP = r"""
#include <assert.h>
#include <stddef.h>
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
struct MediaCueState {
    void checkTimestampChange(Runtime *, int, int, bool, bool) { assert(false); }
};
struct MToonElement : VisualElement {
    int _cel = 1;
    bool _loop = false;
    std::initializer_list<MediaCueState *> _mediaCues = {};
    void tick(int maxCel, bool isReversed, size_t framesAdvanced = 1);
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
    for (int version : {110, 200}) {
        r.version = version;
        MToonElement m;
        m.runtime = &r;
        m._cel = 12;
        m._paused = false;
        for (int cel = 11; cel >= 1; --cel) {
            m.events = 0;
            m.tick(8, true);
            assert(m._cel == cel && !m._paused);
            assert(m.events == (cel == 1 ? 5 : version == 200 && cel == 7 ? 4 : 0));
        }
        m.tick(8, true);
        assert(m.events == 51 && m._paused && m._cel == 1);
        m.events = 0;
        m._paused = false;
        m._cel = 12;
        m.tick(8, false);
        assert(m._cel == 12 && m.events == 1 && m._paused);
        for (bool reverse : {false,true}) {
            m._cel = reverse ? 2 : 1;
            m._paused = false;
            m._loop = true;
            m.events = 0;
            m.tick(2, reverse);
            assert(m.events == (version == 200 ? 45 : 5));
            m.events = 0;
            m.tick(2, reverse);
            assert(m.events == 4 && m._cel == (reverse ? 2 : 1));
        }
    }
    r.platform = kOtherPlatform;
    MToonElement control;
    control.runtime = &r;
    control._cel = 12;
    control._paused = false;
    control.tick(8, true);
    assert(control._cel == 8 && control.events == 4);
    r.platform = kProjectPlatformWindows;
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
    # Isolate a tick between the clock and the next deadline. Use short
    # ordered codes for the actual First Cel (4), Last Cel (5) and Pause (1).
    tick = body(elements, "void MToonElement::playMedia(")
    tick = tick[tick.index("bool ranPastEnd = false;"):tick.index("if (_maintainRate")]
    for event, code in [("kAtFirstCel", 4), ("kAtLastCel", 5), ("kPause", 1)]:
        start = tick.index("Common::SharedPtr<MessageProperties>")
        stop = tick.index("runtime->queueMessage(dispatch);", start) + len("runtime->queueMessage(dispatch);")
        assert "EventIDs::" + event in tick[start:stop]
        tick = tick[:start] + f"signal({code});" + tick[stop:]
    tick = """
void MToonElement::tick(int maxCel, bool isReversed, size_t framesAdvanced) {
    int minCel = 1, targetCel = _cel, sanitizeMaxCel = maxCel;
    Runtime *project = runtime;
""" + tick + "}\n"
    return (SETUP + tick + body(runtime, "void VisualElement::resetStateOnSceneChange(")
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
    print("Passed reparenting, restart, reverse traversal and paired cel events")


if __name__ == "__main__":
    main()

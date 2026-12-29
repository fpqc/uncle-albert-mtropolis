#!/usr/bin/env python3
"""Check Windows media events with a patched tree and synthetic receivers."""

import argparse
from pathlib import Path
import subprocess
import tempfile


SETUP = r"""
#include <assert.h>
#include <stddef.h>
#include <stdint.h>
using int32 = int32_t;
using uint32 = uint32_t;
using uint64 = uint64_t;
#include <initializer_list>
#include <stdio.h>
#include <string.h>
#include <ctype.h>
template<class T> T CLIP(T v, T lo, T hi) { return v < lo ? lo : v > hi ? hi : v; }
namespace Common {
struct String {
    char text[64];
    String(const char *s = "") { assert(strlen(s) < sizeof(text)); strcpy(text, s); }
    size_t size() const { return strlen(text); }
    char operator[](size_t i) const { return text[i]; }
    bool contains(char c) const { return strchr(text, c) != nullptr; }
    void operator+=(const String &s) { *this += s.text; }
    void operator+=(const char *s) {
        assert(size() + strlen(s) < sizeof(text));
        strcat(text, s);
    }
    template<class T> static String format(const char *spec, T v) {
        char b[64];
        snprintf(b, sizeof(b), spec, v);
        return String(b);
    }
};
struct Point { int x, y; };
}
bool caseInsensitiveEqual(const Common::String &x, const Common::String &y) {
    if (x.size() != y.size()) return false;
    for (size_t i = 0; i < x.size(); ++i)
        if (tolower(x[i]) != tolower(y[i])) return false;
    return true;
}
struct IntRange {
    int min, max;
    IntRange(int lo, int hi) : min(lo), max(hi) {}
};
struct Label { uint32 superGroupID = 3; };
namespace DynamicValueTypes {
enum { kIntegerRange, kPoint, kLabel, kInteger, kFloat, kBoolean, kString, kOther };
}
struct DynamicValue {
    int type;
    double number = 0;
    const char *text = "";
    int getType() const { return type; }
    int getInt() const { return int(number); }
    double getFloat() const { return number; }
    bool getBool() const { return number != 0; }
    const char *getString() const { return text; }
    Label getLabel() const { return {}; }
    Common::Point getPoint() const { return {3,6}; }
    IntRange getIntRange() const { return {2,7}; }
};
enum { kProjectPlatformWindows, kOtherPlatform, kRuntimeVersion200 = 200 };
enum MiniscriptInstructionOutcome {
    kMiniscriptInstructionOutcomeContinue, kMiniscriptInstructionOutcomeYieldToVThread, kMiniscriptInstructionOutcomeFailed
};
struct Structural {
    Structural *parent = nullptr;
    Structural *getParent() const { return parent; }
    Structural *get() { return this; }
};
struct Runtime {
    void error(const char *) {}
    int platform = kProjectPlatformWindows, version = 110;
    Structural main, shared;
    Runtime *getProject() { return this; }
    Runtime *getRuntime() { return this; }
    int getPlatform() { return platform; }
    int getRuntimeVersion() { return version; }
    uint32 now = 10000;
    uint32 getPlayTime() { return now; }
    bool ignoreMToonMaintainRateFlag = false;
    Runtime &getHacks() { return *this; }
    struct Game {
        const char *(*rangeAlias)(uint32, const Common::String &) = nullptr;
    } game;
    Common::String labelName = "missing";
    const Common::String *findNameOfLabel(const Label &) {
        return labelName.size() ? &labelName : nullptr;
    }
    Structural &getActiveMainScene() { return main; }
    Structural &getActiveSharedScene() { return shared; }
};
using Project = Runtime;
using MiniscriptThread = Runtime;
struct TextLabelElement {
    Runtime *runtime;
    Runtime *getRuntime() const { return runtime; }
    Common::String _text;
    struct { bool cleared = false; void clear() { cleared = true; } } _macFormattingSpans;
    bool _hasCalculatedText = true, _isBitmap = true, _needsRender = false, _contentsDirty = false;
    MiniscriptInstructionOutcome scriptWriteText(Runtime *, const DynamicValue &, bool);
    MiniscriptInstructionOutcome scriptSetText(Runtime *, const DynamicValue &);
    MiniscriptInstructionOutcome scriptAppend(Runtime *, const DynamicValue &);
};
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
    bool _singleCelLoopStarted = false, _isPlaying = true, _maintainRate = false;
    int _rateTimes100000 = 1000000;
    IntRange _playRange{1,1};
    struct Marker { Common::String name; int startFrame, endFrame; };
    struct Meta { struct Frames { int n = 1; int size() const { return n; } } frames;
        Marker frameRanges[4] = {{"1",0,1},{"1.0",2,3},{"true",4,5},{"Spin",6,9}};
    } meta, *_metadata = &meta;
    bool findFrameRange(const Common::String &, int32 &, int32 &) const;
    MiniscriptInstructionOutcome scriptSetRange(Runtime *, const DynamicValue &);
    MiniscriptInstructionOutcome scriptSetRangeTyped(Runtime *, const IntRange &);
    MiniscriptInstructionOutcome scriptSetRangeTyped(Runtime *, const Common::Point &);
    uint32 getStaticGUID() const { return 123; }
    MiniscriptInstructionOutcome scriptSetRangeTyped(Runtime *, const Label &);
    void playMedia(Runtime *, Project *);
    void onPauseStateChanged();
    void tick(int maxCel, bool isReversed) {
        _visible = true;
        _playRange.max = meta.frames.n = maxCel;
        _rateTimes100000 = isReversed ? -1000000 : 1000000;
        runtime->now = _celStartTimeMSec + 100;
        playMedia(runtime, runtime);
    }
    bool _isStopped, _contentsDirty = false;
    uint32 _celStartTimeMSec = 6700;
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
    // Play dispatched First separately. A Windows 1.x clock must not
    // manufacture a second First, a Last, or a Pause on equal endpoints.
    for (int version : {100,110,112}) {
        r.version = version;
        for (bool loop : {false,true}) {
            for (int cel : {1,3}) {
                MToonElement one;
                one.runtime = &r;
                one._visible = true;
                one._paused = false;
                one._loop = loop;
                one.meta.frames.n = cel == 1 ? 1 : 5;
                one._playRange = IntRange(cel,cel);
                one._cel = cel;
                one._celStartTimeMSec = 100;
                for (uint32 t : {100,200,201,2000}) {
                    r.now = t;
                    one.playMedia(&r,&r);
                    assert(!one.events && one._cel == cel && !one._paused);
                }
            }
        }
    }
    r.version = 200;
    MToonElement missing;
    missing._metadata = nullptr;
    assert(missing.scriptSetRangeTyped(&r, IntRange(1,2)) == kMiniscriptInstructionOutcomeFailed);
    missing._metadata = &missing.meta;
    missing.meta.frames.n = 0;
    assert(missing.scriptSetRangeTyped(&r, IntRange(1,2)) == kMiniscriptInstructionOutcomeFailed);
    // Feed the real playback clock the same ten idle turns as the x86 control.
    for (bool loop : {false, true}) {
        MToonElement one;
        one.runtime = &r;
        one._loop = loop;
        one._visible = true;
        one._paused = one._isPlaying = false;
        int calls = 0;
        for (uint32 t : {10110,10209,10210,10210,10210,10211,10212,10220,10245,10310}) {
            r.now = t;
            one.events = 0;
            one.playMedia(&r, &r);
            int expected = calls < 2 ? 0 : calls == 2 ? (loop ? 5 : 51) : (loop ? 45 : 0);
            assert(one.events == expected && one._cel == 1);
            ++calls;
        }
        one._paused = false;
        one.events = 0;
        one.onPauseStateChanged();
        one.playMedia(&r, &r);
        assert(!one.events);
        r.now += 100;
        one.playMedia(&r, &r);
        assert(one.events == (loop ? 5 : 51));
    }
    // Compare the actual text written by the Nums20, Ints20 and Empty20 controls.
    {
        using namespace DynamicValueTypes;
        TextLabelElement field;
        field.runtime = &r;
        r.version = 200;
        auto write = [&](bool append, DynamicValue v) {
            auto out = append ? field.scriptAppend(&r, v) : field.scriptSetText(&r, v);
            assert(out == kMiniscriptInstructionOutcomeContinue);
            assert(field._contentsDirty && field._needsRender && !field._isBitmap && !field._hasCalculatedText);
            field._needsRender = field._contentsDirty = false;
        };
        write(false, {kFloat,0});
        assert(field._macFormattingSpans.cleared);
        field._macFormattingSpans.cleared = false;
        write(true, {kString,0," "});
        write(true, {kInteger,6});
        write(true, {kString,0," "});
        write(true, {kFloat,2.0});
        assert(!strcmp(field._text.text, "0.0 6 2.0") && !field._macFormattingSpans.cleared);
        write(false, {kString,0,""});
        write(true, {kString,0,"A"});
        write(true, {kBoolean,0});
        write(true, {kString,0,"BL"});
        assert(!strcmp(field._text.text, "AfalseBL"));
        assert(field.scriptAppend(&r, {kOther}) == kMiniscriptInstructionOutcomeFailed);
        assert(!strcmp(field._text.text, "AfalseBL") && !field._contentsDirty);
        r.version = 110;
        assert(field.scriptSetText(&r, {kInteger,6}) == kMiniscriptInstructionOutcomeFailed);
        r.version = 200;
    }
    // Handwritten markers use distinct endpoints for 1 and 1.0.
    using namespace DynamicValueTypes;
    MToonElement btn;
    btn.runtime = &r;
    btn.meta.frames.n = 12;
    btn._cel = 5;
    btn._playRange = IntRange(2,7);
    auto check = [&](DynamicValue value, int lo, int hi, int cel) {
        auto result = btn.scriptSetRange(&r, value);
        assert(result == kMiniscriptInstructionOutcomeContinue);
        assert(btn._playRange.min == lo && btn._playRange.max == hi);
        assert(btn._cel == cel && btn.events == 0);
    };
    check({kIntegerRange}, 2,7,2);
    check({kPoint}, 3,6,3);
    check({kInteger,1}, 1,2,1);
    check({kFloat,1.0}, 3,4,3);
    check({kBoolean,1}, 5,6,5);
    check({kString,0,"sPIN"}, 7,10,7);
    btn._cel = 9;
    btn._contentsDirty = false;
    check({kFloat,2.5}, 7,10,9);
    assert(!btn._contentsDirty);
    assert(btn.scriptSetRange(&r, {kOther}) == kMiniscriptInstructionOutcomeFailed);
    for (int version : {110,200}) {
        r.version = version;
        btn._cel = 5;
        btn._singleCelLoopStarted = true;
        btn._playRange = IntRange(2,7);
        btn._contentsDirty = false;
        r.labelName = "missing";
        check({kLabel}, 2,7,5);
        assert(btn._singleCelLoopStarted && !btn._contentsDirty);
        assert(btn.scriptSetRangeTyped(&r, Label{2}) == kMiniscriptInstructionOutcomeFailed);
        r.labelName = "";
        assert(btn.scriptSetRange(&r, {kLabel}) == kMiniscriptInstructionOutcomeFailed);
        r.game.rangeAlias = [](uint32 id, const Common::String &) { assert(id == 123); return "Spin"; };
        r.labelName = "missing";
        check({kLabel}, 7,10,7);
        r.labelName = "1";
        check({kLabel}, 1,2,1);
        r.game.rangeAlias = nullptr;
        btn.scriptSetRangeTyped(&r, IntRange(3,6));
        assert(btn._cel == 3 && btn._contentsDirty && !btn._singleCelLoopStarted);
        btn.scriptSetRangeTyped(&r, IntRange(6,3));
        assert(btn._cel == 6 && btn._rateTimes100000 < 0 && !btn.events);
        btn.scriptSetRangeTyped(&r, IntRange(0,13));
        assert(btn._cel == 1 && btn._rateTimes100000 > 0 && btn._playRange.max == 12);
        if (version == 110)
            assert(btn.scriptSetRange(&r, {kFloat,1.0}) == kMiniscriptInstructionOutcomeFailed);
    }
    r.platform = kOtherPlatform;
    btn._cel = 5;
    check({kIntegerRange}, 2,7,5);
    r.labelName = "missing";
    assert(btn.scriptSetRange(&r, {kLabel}) == kMiniscriptInstructionOutcomeFailed);
    assert(btn.scriptSetRange(&r, {kInteger,1}) == kMiniscriptInstructionOutcomeFailed);
    r.platform = kProjectPlatformWindows;
    r.now = 10000;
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
    # Keep the production clock and deadline checks. Use short
    # ordered codes for the actual First Cel (4), Last Cel (5) and Pause (1).
    tick = body(elements, "void MToonElement::playMedia(")
    for event, code in [("kAtFirstCel", 4), ("kAtLastCel", 5), ("kPause", 1)]:
        start = tick.index("Common::SharedPtr<MessageProperties>")
        stop = tick.index("runtime->queueMessage(dispatch);", start) + len("runtime->queueMessage(dispatch);")
        assert "EventIDs::" + event in tick[start:stop]
        tick = tick[:start] + f"signal({code});" + tick[stop:]
    tick += body(elements, "void MToonElement::onPauseStateChanged(")
    for name in ("static bool formatWindowsScalar(",
                 "MiniscriptInstructionOutcome TextLabelElement::scriptWriteText(",
                 "MiniscriptInstructionOutcome TextLabelElement::scriptSetText(",
                 "MiniscriptInstructionOutcome TextLabelElement::scriptAppend(",
                 "bool MToonElement::findFrameRange(", "MiniscriptInstructionOutcome MToonElement::scriptSetRange(",
                 "MiniscriptInstructionOutcome MToonElement::scriptSetRangeTyped(MiniscriptThread *thread, const IntRange",
                 "MiniscriptInstructionOutcome MToonElement::scriptSetRangeTyped(MiniscriptThread *thread, const Label",
                 "MiniscriptInstructionOutcome MToonElement::scriptSetRangeTyped(MiniscriptThread *thread, const Common::Point"):
        tick += body(elements, name)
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
    print("Passed reparenting, restart, reverse traversal, paired cel events, one-cel polling, text writes and markers")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Run the player’s search, pause state and redraw decisions on synthetic inputs."""

import argparse
from pathlib import Path
import subprocess
import tempfile


SETUP = r"""
#include <assert.h>
#include <stdint.h>
#include <stddef.h>

using int32 = int32_t;
namespace Common {
struct Point { int x, y; };
struct Rect {
    int left, top, right, bottom;
    bool isEmpty() const { return left >= right || top >= bottom; }
    void moveTo(int x, int y) {
        right += x - left;
        bottom += y - top;
        left = x;
        top = y;
    }
    bool intersects(const Rect &r) const {
        return left < r.right && r.left < right && top < r.bottom && r.top < bottom;
    }
};
template<class T> struct Array {
    T items[4];
    size_t count = 0;
    size_t size() const { return count; }
    const T &operator[](size_t i) const { assert(i < count); return items[i]; }
    void add(T item) { assert(count < 4); items[count++] = item; }
};
}

struct VisualElement {
    Common::Point origin{10,20};
    Common::Rect bounds{3,7,8,16};
    bool visible = true, accept = true;
    int layer = 1;
    int tests = 0;
    bool isVisible() const { return visible; }
    int getLayer() const { return layer; }
    Common::Point getCachedAbsoluteOrigin() const { return origin; }
    Common::Rect getRelativeRect() const { return bounds; }
    bool isMouseInsideDrawableArea(int x, int y) const {
        return bounds.left <= x && x < bounds.right && bounds.top <= y && y < bounds.bottom;
    }
    bool isMouseCollisionAtPoint(int, int) { ++tests; return accept; }
};
struct RenderItem { VisualElement *element; };
using Bucket = Common::Array<RenderItem>;

// Provide two already sorted buckets and count presentation and media calls.
struct Runtime {
    Bucket normal, direct;
    Runtime *_worldManagerInterface = this, *_project = this;
    struct Window { bool absent = false; bool expired() const { return absent; } } _mainWindow;
    bool combined = true, postponed = false, transition = false;
    int frames = 0, ticks = 0;
    bool postponesRedraws() const { return postponed; }
    bool combinesRedraws() const { return combined; }
    bool isAwaitingSceneTransition() const { return transition; }
    void onPostRender() { ++ticks; }
    void presentFrame() { ++frames; }
    void drawFrame();
    void redrawAfterMove();
};
void collectRenderItems(Runtime *r, Bucket &normal, Bucket &direct) {
    normal = r->normal;
    direct = r->direct;
}
namespace EventIDs { enum EventID { kPause=801, kUnpause=802, kTogglePause=803, kElementUpdatedCalculated=219 }; }
enum { kProjectPlatformWindows = 1 };
struct Receiver {
    Receiver *self = this, *msg = this;
    int eventType;
    Receiver *runtime = this;
    int platform = kProjectPlatformWindows;
    Receiver *getProject() { return this; }
    int getPlatform() const { return platform; }
    bool _contentsDirty = false;
    int update(int command);
    bool _paused = false;
    int changes = 0;
    void onPauseStateChanged() { ++changes; }
    Receiver &getEvent() { return *this; }
    int send(int command);
};
#define CORO_IF(c) if (c) {
#define CORO_END_IF }
#define CORO_RETURN return 0
"""

TEST = r"""
int main() {
    Runtime r;
    VisualElement first, last, top, capture;
    r.normal.add({&first});
    r.normal.add({&last});
    r.direct.add({&top});
    capture.visible = false;
    r.direct.add({&capture});
    auto at = [&](int x, int y) {
        Common::Point p{x,y};
        return findElement(&r, &p, nullptr);
    };
    auto in = [&](Common::Rect rect) { return findElement(&r, nullptr, &rect); };
    assert(at(10,20) == &top && at(14,28) == &top);
    assert(!at(15,20) && !at(11,29) && !at(9,19));
    assert(in({9,19,11,21}) == &top);
    assert(!in({9,19,10,21}) && !in({10,20,10,29}) && !in({15,21,12,25}));
    top.accept = false;
    assert(at(10,20) == &last);
    assert(in({12,21,13,22}) == &top && top.tests == 3);
    top.accept = true;
    top.layer = 0;
    assert(at(11,21) == &last && in({10,20,11,21}) == &top);
    top.visible = false;
    last.accept = false;
    assert(at(10,20) == &first && in({10,20,11,21}) == &last);
    assert(!capture.tests);
    first.accept = false;
    assert(!at(10,20));
    r.redrawAfterMove();
    assert(!r.frames);
    r.combined = false;
    r.redrawAfterMove();
    assert(r.frames == 1 && !r.ticks);
    r.postponed = true;
    r.redrawAfterMove();
    r.postponed = false;
    r.transition = true;
    r.redrawAfterMove();
    r.transition = false;
    r._mainWindow.absent = true;
    r.redrawAfterMove();
    assert(r.frames == 1);
    r._mainWindow.absent = false;
    r.drawFrame();
    assert(r.frames == 2 && r.ticks == 1);
    Receiver item;
    assert(item.send(802) == 0);
    assert(item.send(801) == 801 && item._paused);
    assert(item.send(801) == 0);
    assert(item.send(802) == 802 && !item._paused);
    assert(item.send(803) == 801 && item._paused);
    assert(item.send(803) == 802 && !item._paused);
    assert(item.update(219) == 0 && item._contentsDirty);
    item._contentsDirty = false;
    assert(item.update(218) == -1 && !item._contentsDirty);
    item.platform = 0;
    assert(item.update(219) == -1 && !item._contentsDirty);
    assert(item.changes == 4);
}
"""


def harness(engine):
    render = (engine / "render.cpp").read_text(encoding="utf8")
    runtime = (engine / "runtime.cpp").read_text(encoding="utf8")
    search = render[render.index("static VisualElement *findInBucket("):render.index("void renderProject(")]
    redraw = runtime[runtime.index("void Runtime::drawFrame("):runtime.index("void Runtime::presentFrame(")]
    # Only run the command body. Return the reply ID in place of message delivery.
    start = runtime.index("CORO_IF((params->msg->getEvent().eventType == EventIDs::kPause")
    state = runtime[start:runtime.index("Common::SharedPtr<MessageProperties>", start)]
    start = runtime.index("CORO_ELSE_IF(params->msg->getEvent().eventType == EventIDs::kElementUpdatedCalculated")
    update = runtime[start:runtime.index("CORO_END_IF", start)].replace("CORO_ELSE_IF", "CORO_IF")
    return SETUP + search + redraw + """
int Receiver::update(int command) {
    Receiver *params = this;
    eventType = command;
    """ + update + """
    CORO_END_IF
    return -1;
}
int Receiver::send(int command) {
    Receiver *params = this;
    eventType = command;
    """ + state + """
    return reply;
}
""" + TEST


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
    print("Passed spatial queries, pause notifications, visual refresh and redraw scheduling")


if __name__ == "__main__":
    main()

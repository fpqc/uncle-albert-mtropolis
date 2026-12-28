#!/usr/bin/env python3
"""Test the patched ScummVM scheduler and Timer Messenger code without game files."""

import argparse
from pathlib import Path
import subprocess
import sys
import tempfile


HEAD = r"""
#define FORBIDDEN_SYMBOL_ALLOW_ALL
#include "common/ptr.h"
#include "common/array.h"
#include <initializer_list>
void error(const char *, ...) { abort(); }
#define debug(...) ((void)0)

class Runtime;
"""

# The scheduler and the two TimerMessengerModifier handlers come from the
# patched source. Substitute only a pair of trigger events, scalar payloads,
# and a small send queue with an optional immediate callback.
SETUP = r"""
enum VThreadState { kVThreadReturn };
namespace DynamicValueTypes { enum { kList = 1 }; }
struct Payload {
    int n;
    int getType() const { return 0; }
    Payload *getList() { return this; }
    Payload clone() const { return *this; }
    void setList(Payload) { assert(false); }
};
struct MessageProperties {
    int event;
    Payload data;
    int getEvent() const { return event; }
    Payload getValue() const { return data; }
    Common::WeakPtr<int> getSource() const { return {}; }
};
struct Event {
    int id;
    bool respondsTo(int incoming) const { return id == incoming; }
};
struct TimerMessengerModifier {
    uint32 _milliseconds = 200;
    bool _looping = true;
    Event _executeWhen{1}, _terminateWhen{2};
    Common::WeakPtr<int> _triggerSource;
    Payload _incomingData;
    Common::SharedPtr<ScheduledEvent> _scheduledEvent;
    VThreadState consumeMessage(Runtime *, const Common::SharedPtr<MessageProperties> &);
    void disable(Runtime *);
    void trigger(Runtime *);
    struct Sender {
        void sendFromMessenger(Runtime *, TimerMessengerModifier *, int *, Payload, void *);
    } _sendSpec;
    void receive(Runtime *runtime, int value) {
        Common::SharedPtr<MessageProperties> msg(new MessageProperties{1,{value}});
        consumeMessage(runtime, msg);
    }
};

struct Runtime {
    Scheduler _scheduler;
    TimerMessengerModifier a,b;
    bool immediate = false, direct = false;
    uint64 _playTime = 0;
    int fired = 0, previous = 0;
    Common::Array<int> posts;
    uint64 getPlayTime() const { return _playTime; }
    Scheduler &getScheduler() { return _scheduler; }
    void other(Runtime *) { assert(posts.empty()); }
    void dispatch(int n) {
        if (n == -1)
            b.receive(this, 100 + _playTime);
        else {
            ++fired;
            previous = n;
        }
    }
    void poll(uint64 time);
};

void TimerMessengerModifier::Sender::sendFromMessenger(
        Runtime *r, TimerMessengerModifier *timer, int *, Payload data, void *) {
    if (timer == &r->a && r->immediate)
        r->direct = true;
    else
        r->posts.push_back(data.n);
}
"""

POLL = r"""
void Runtime::poll(uint64 time) {
    _playTime = time;
    _scheduler.beginPoll();
"""
LOOP = r"""
    for (int steps = 0; steps != 100; ++steps) {
        if (direct) {
            direct = false;
            dispatch(-1);
        }
        if (pollingTimers && activateDue())
            continue;
        if (!posts.empty()) {
            dispatch(posts.remove_at(0));
            continue;
        }
        if (!activateDue())
            return;
    }
    assert(false);
}
"""

TEST = r"""
int main() {
    for (bool immediate : {false,true}) {
        for (int period : {190,200,220}) {
            Runtime r;
            r.immediate = immediate;
            r.b._milliseconds = period;
            r.a.receive(&r, -1);
            r.b.receive(&r, 5);
            for (int now = 0; now <= 1000; ++now) {
                r.poll(now);
                if (now == 200 && period <= 200 && !(immediate && period == 200))
                    assert(r.previous == 5);
            }
            assert(r.fired == ((period < 200 || (!immediate && period == 200)) ? 5 : 0));
        }
        Runtime stop;
        stop.immediate = immediate;
        stop.a.receive(&stop, -1);
        stop.b.receive(&stop, 5);
        stop.b._terminateWhen.id = 1;
        stop.poll(200);
        stop.poll(400);
        assert(stop.fired == (immediate ? 0 : 1));
        assert(!stop.b._scheduledEvent);
    }

    // A different callback ends a batch, even on an equal deadline.
    Runtime mixed;
    mixed.a.receive(&mixed, -1);
    mixed._scheduler.scheduleMethod<Runtime, &Runtime::other>(200, &mixed);
    mixed.b.receive(&mixed, 5);
    mixed.poll(200);
    assert(mixed.fired == 0);
    assert(mixed.b._scheduledEvent->getScheduledTime() == 400);
}
"""


def harness(source):
    header = (source / "runtime.h").read_text(encoding="utf8")
    runtime = (source / "runtime.cpp").read_text(encoding="utf8")
    mods = (source / "modifiers.cpp").read_text(encoding="utf8")
    decl = header[header.index("class Scheduler;\n\nclass ScheduledEvent"):header.index("enum OSEventType {")]
    sched = runtime[runtime.index("void ScheduledEvent::cancel()"):
                    runtime.index("\n}", runtime.index("void Scheduler::removeEvent(")) + 2]
    timer = mods[mods.index("VThreadState TimerMessengerModifier::consumeMessage"):
                 mods.index("void TimerMessengerModifier::linkInternalReferences")]
    start = mods.index("void TimerMessengerModifier::trigger")
    timer += mods[start:mods.index("\n}", start) + 2]
    start = runtime.index("bool pollingTimers = false;")
    poll = runtime[start:runtime.index("\n\n\tfor (;;)", start)]
    step = runtime.index("_vthread->step()", start)
    assert step < runtime.index("if (pollingTimers && activateDue())", step) < runtime.index("_osEventQueue", step)
    return HEAD + decl + sched + SETUP + timer + POLL + poll + LOOP + TEST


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
        # These native tests only need the host byte order from configure.
        config = Path(work) / "config.h"
        config.write_text(f"#define SCUMM_{sys.byteorder.upper()}_ENDIAN 1\n", encoding="ascii")
        subprocess.run([args.cxx, "-std=c++14", "-DHAVE_CONFIG_H", "-I", work,
                        "-I", str(args.tree), str(test), "-o", str(exe)], check=True)
        subprocess.run([str(exe)], check=True)
    print("Passed immediate, queued, rearm, cancellation and mixed timer checks")


if __name__ == "__main__":
    main()

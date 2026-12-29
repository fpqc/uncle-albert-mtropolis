#!/usr/bin/env python3
"""Check the Windows Messenger cache against the patched tree's actual weak pointers."""
import argparse
from pathlib import Path
import subprocess
import sys
import tempfile


# Substitute a single controllable lookup for the host's current scope.
# Exercise the production send block and ObjectReference comparison unchanged.
HARNESS = r"""
#define FORBIDDEN_SYMBOL_ALLOW_ALL
#include "common/ptr.h"
void error(const char *, ...) { abort(); }
struct RuntimeObject {
    uint32 id;
    uint32 getStaticGUID() const { return id; }
};
OBJECT_REFERENCE
struct VarReference { uint32 guid = 1; int source = 0; };
struct Source {
    VarReference ref;
    const VarReference &getVarReference() const { return ref; }
};
struct Packet {
    ObjectReference result;
    Common::WeakPtr<RuntimeObject> candidate;
    int deferred = 0, resolved = 0, direct = 0;
    uint32 requested = 0;
    void setMessengerVariable(Common::WeakPtr<RuntimeObject> value) {
        ++direct;
        result.object = value;
    }
    void deferMessengerVariable(uint32 id, int) { ++deferred; requested = id; }
    void resolveMessengerVariable(int) { ++resolved; result.object = candidate; }
    Packet &getValue() { return *this; }
    ObjectReference &getObject() { return result; }
};
struct Host {
    Host *getProject() { return this; }
    int getRuntimeVersion() { return 0; }
};
struct Sender {
    Common::WeakPtr<RuntimeObject> _boundVariable;
    uint32 _boundGUID = 0;
    Source with;
    void send(Packet *props, bool immediate) {
        Host host, *runtime = &host;
        struct { bool immediate; } messageFlags{immediate};
        SEND_BLOCK
    }
};
int main() {
    Sender sender;
    Packet missing;
    sender.send(&missing, true);
    assert(missing.resolved == 1 && missing.result.object.expired());

    Common::SharedPtr<RuntimeObject> a(new RuntimeObject{2}), b(new RuntimeObject{3});
    Packet post;
    post.candidate = b;
    sender.send(&post, false);
    assert(post.deferred == 1 && !post.resolved && !post.direct);
    post.resolveMessengerVariable(0);
    Packet first;
    first.candidate = a;
    sender.send(&first, true);
    assert(first.requested == 1 && first.result.object.lock() == a);
    Packet again;
    again.candidate = b;
    sender.send(&again, true);
    assert(again.direct == 1 && again.result.object.lock() == a);
    a.reset();
    assert(again.result.object.expired());
    Packet expired;
    expired.candidate = b;
    sender.send(&expired, true);
    assert(expired.direct == 1 && expired.result.object.expired() && !expired.deferred);
    sender._boundVariable.reset();
    Packet fresh;
    fresh.candidate = b;
    sender.send(&fresh, true);
    assert(fresh.requested == 2 && fresh.result.object.lock() == b);
}
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tree", type=Path)
    parser.add_argument("--cxx", default="c++")
    args = parser.parse_args()
    engine = args.tree / "engines/mtropolis"
    header = (engine / "runtime.h").read_text(encoding="utf8")
    cpp = (engine / "runtime.cpp").read_text(encoding="utf8")
    start = header.index("struct ObjectReference {")
    reference = header[start:header.index("\n};", start) + 3]
    send = cpp.index("void MessengerSendSpec::sendFromMessengerWithCustomData")
    start = cpp.index("\n", cpp.index("== kProjectPlatformWindows) {", send))
    block = cpp[start:cpp.index("\n\t\t}", start)]
    private = Path(__file__).resolve().parents[1] / ".private"
    private.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=private) as work:
        test = Path(work) / "binding.cpp"
        test.write_text(HARNESS.replace("OBJECT_REFERENCE", reference).replace("SEND_BLOCK", block), encoding="utf8")
        (Path(work) / "config.h").write_text(f"#define SCUMM_{sys.byteorder.upper()}_ENDIAN 1\n", encoding="ascii")
        exe = Path(work) / "binding.exe"
        subprocess.run([args.cxx, "-std=c++14", "-DHAVE_CONFIG_H", "-I", work,
                        "-I", str(args.tree), str(test), "-o", str(exe)], check=True)
        subprocess.run([str(exe)], check=True)
    print("Passed missing, posted, cached, expired and reset Windows Messenger bindings")


if __name__ == "__main__":
    main()

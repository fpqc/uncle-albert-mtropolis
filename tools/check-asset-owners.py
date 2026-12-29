#!/usr/bin/env python3
"""Compile the asset registration with ScummVM pointers and two simulated scenes. No game data required."""
import argparse
from pathlib import Path
import subprocess
import sys
import tempfile

STUBS = """
#define FORBIDDEN_SYMBOL_ALLOW_ALL
#include "common/array.h"
#include "common/ptr.h"
void error(const char *, ...) { abort(); }
int warnings = 0;
void warning(const char *, ...) { ++warnings; }

struct Asset {
    uint32 id, stream;
    uint32 getAssetID() const { return id; }
};
struct AssetHooks {
    int count = 0;
    void onLoaded(Asset *asset, int name) {
        assert(asset->id == 1 && name == 42);
        ++count;
    }
};
struct Hacks { Common::Array<Common::SharedPtr<AssetHooks> > assetHooks; };
struct Project {
    struct AssetDesc {
        int name = 42;
        Common::Array<Common::WeakPtr<Asset> > instances;
    };
    Common::Array<AssetDesc *> _assetsByID;
    int getAssetNameByID(uint32) const;
    Common::WeakPtr<Asset> getAssetByID(uint32) const;
    void assignAssets(const Common::Array<Common::SharedPtr<Asset> > &, const Hacks &);
};
"""

TEST = """
int main() {
    Project p;
    Project::AssetDesc slot;
    p._assetsByID.push_back(nullptr);
    p._assetsByID.push_back(&slot);
    Hacks h;
    // A deleted catalog slot remains in bounds. Empty and missing
    // names both use the default-constructed value.
    p._assetsByID.push_back(nullptr);
    assert(p.getAssetNameByID(0) == 0 && p.getAssetNameByID(1) == 42);
    assert(p.getAssetNameByID(2) == 0 && p.getAssetNameByID(3) == 0);
    h.assetHooks.push_back(Common::SharedPtr<AssetHooks>(new AssetHooks()));
    using Owner = Common::SharedPtr<Asset>;
    auto load = [&](uint32 id, uint32 stream) {
        Common::Array<Owner> batch;
        batch.push_back(Owner(new Asset{id, stream}));
        p.assignAssets(batch, h);
        return batch[0];
    };
    load(0, 1);
    load(2, 1);
    load(3, 1);
    assert(warnings == 3 && p.getAssetByID(0).expired() && p.getAssetByID(2).expired());
    assert(!h.assetHooks[0]->count);
    Owner a = load(1, 10);
    Owner b = load(1, 20);
    assert(p.getAssetByID(1).lock().get() == a.get());
    Owner hold = a;
    a.reset();
    assert(p.getAssetByID(1).lock()->stream == 10);
    hold.reset();
    assert(p.getAssetByID(1).lock().get() == b.get());
    for (int i = 0; i < 100; ++i) {
        Owner c = load(1, 30);
        assert(slot.instances.size() == 2);
        assert(p.getAssetByID(1).lock().get() == b.get());
    }
    b.reset();
    assert(p.getAssetByID(1).expired());
    Owner d = load(1, 40);
    assert(slot.instances.size() == 1 && p.getAssetByID(1).lock().get() == d.get());
    assert(h.assetHooks[0]->count == 103);
}
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tree", type=Path, help="patched ScummVM root")
    parser.add_argument("--cxx", default="c++")
    args = parser.parse_args()
    source = (args.tree / "engines/mtropolis/runtime.cpp").read_text(encoding="utf8")
    # The stand-in catalog uses integer names. Keep the real lookup and
    # substitute only the name type so this test needs no text libraries.
    start = source.index("Common::String Project::getAssetNameByID(")
    method = source[start:source.index("\n}", start) + 2].replace("Common::String", "int") + "\n"
    for name in ("Common::WeakPtr<Asset> Project::getAssetByID(", "void Project::assignAssets("):
        start = source.index(name)
        method += source[start:source.index("\n}", start) + 2] + "\n"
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
    print("Passed overlapping owners, expiry, reload, hook and invalid ID checks")


if __name__ == "__main__":
    main()

"""Smoke test the independent Windows cel fixtures using a patched ScummVM binary."""

import argparse
import hashlib
import os
from pathlib import Path
import re
import struct
import subprocess
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "fixtures" / "cel-events" / "windows"
# Keep the two controls with identical listener GUIDs independent.
CASES = {
    "Cache111": (None, None, "CGPGP", False),
    "Cache20": (None, None, "CGPGP", False),
    "Move111": (None, None, "CGP", False),
    "Move20": (None, None, "CGP", False),
    "Log111": ("c35f", "f090", "F", False),
    "PairLog1": ("c35f", "f090", "FL", True),
    "CelOnce": ("77d9", "8924", "FL", False),
    "CelLog": ("77d9", "8924", "FL", True),
    "SpanCap1": ("c35f", "f090", "F", False),
    "ModeFix1": ("c35f", "f090", "F", False),
    "Mode20": ("77d9", "8924", "FL", False),
    "Ints20": ("77d9", "8924", "FL", False),
    "Empty20": ("77d9", "8924", "FL", False),
    "Feed111": ("c35f", "9cdd", "BSASF", False),
    "Feed20": ("c35f", "9cdd", "BSASF", True),
    "Div20": ("77d9", "8924", "FL", False),
    "Order111": ("c35f", "6f1a", "BSA", False),
    "Matte111": (None, None, "ST", False),
    "Plain111": (None, None, "S", False),
    "Matte20": (None, None, "ST", False),
    "Plain20": (None, None, "S", False),
    "Nums20": ("77d9", "8924", "FL", False),
    "Send111": (None, None, "CWRIwrQ", False),
    "Send20": (None, None, "CWRIwrQ", True),
    "Get111": (None, None, "CGPA", False),
    "Get20": (None, None, "CGPA", True),
    "Relay111": (None, None, "CFGPTA", False),
    "Tone111": (None, None, "CAaBb", False),
    "Tone20": (None, None, "CAaBb", False),
    "Tree111": (None, None, "CBbAa", False),
    "Tree20": (None, None, "CBbAa", False),
    "Now111": (None, None, "CAaBb", False),
    "Now20": (None, None, "CBbAa", False),
    "Plus111": (None, None, "CabAaBb", False),
    "Plus20": (None, None, "CabBbAa", False),
    "Relay20": (None, None, "CFGPTA", True),
}
EVENT = re.compile(rb"Modifier ([0-9a-f]+) '[^']*' consumed message \(80([45]),0\)")


def mode_copy(game, directory, variant):
    """Change only a known control, retaining script offsets and branch sizes."""
    old = game.name == "ModeFix1"
    start = 0x8AB if old else 0x2C8E
    segment = game.name + (".MPL" if old else ".mfw")
    expected = ("f390bc7e6a4b38098f866f9b82c7581d65c24da4ed77de516d5d0dcf71327c55" if old else
                "d91bc4d4f2c3019cb759827cd570a9a59492541d2011f8ac3695ddfd8252b8b1")
    data = bytearray((game / segment).read_bytes())
    if hashlib.sha256(data).hexdigest() != expected:
        raise RuntimeError("Recheck gameMode script offsets before varying this export")
    if variant == "wm false":
        data[start + 89] = 0
    if variant.endswith("read only"):
        # Replace the five setter instructions with an equally long text assignment.
        msg = b"READ".ljust(45)
        push = struct.pack("<HHHH", 0x193, 0, len(msg) + 9, len(msg)) + msg + b"\0"
        data[start + 51:start + 135] = data[start:start + 30] + push
    if variant.startswith("system"):
        # Grow the attribute table by four bytes, paid for by the first literal.
        data = data.replace(b"\x03\0wm\0\x09\0gamemode", b"\x07\0system\0\x09\0gamemode", 1)
        data = data.replace(b"\x0f\0\x06\0BEFORE\0", b"\x0b\0\x02\0BE\0", 1)
        struct.pack_into("<I", data, start - 16, 352)
    copy = directory / "standalone"
    copy.mkdir()
    (copy / segment).write_bytes(data)
    (copy / "mtropolis_boot_win.txt").write_bytes((game / "mtropolis_boot_win.txt").read_bytes())
    return copy


# The Set record is independent of the following script's own Seen reference.
ORDER_TARGETS = {
    "missing": (0x7777, b"Lost", True),
    "stale name": (0x819D, b"Lost", True),
    "live wrong ID": (0xC35F, b"Seen", False),
    "zero ID": (0, b"Seen", False),
}


def order_copy(game, directory, variant):
    data = bytearray((game / "Order111.MPL").read_bytes())
    if hashlib.sha256(data).hexdigest() != "3c191c266dfe7291e72d68fe7cd76ebdc52269d62e62affef5668748bb2413c3":
        raise RuntimeError("Recheck Set offsets before varying Order111")
    guid, name, seen = ORDER_TARGETS[variant]
    struct.pack_into("<I", data, 0x949, guid)
    data[0x97B:0x97F] = name
    # Only the unexpected branch divides two strings instead of appending.
    # A wrong readout therefore trips the normal script-error check.
    data[0xAC3 if seen else 0xA5E] = 0xD9
    copy = directory / "standalone"
    copy.mkdir()
    (copy / "Order111.MPL").write_bytes(data)
    (copy / "mtropolis_boot_win.txt").write_bytes((game / "mtropolis_boot_win.txt").read_bytes())
    return copy


FEED_VARIANTS = ("wrong IDs", "missing name", "relay false", "relay true")


def feed_copy(game, directory, variant):
    """Change only the two Sets and put guards in the unexpected branches."""
    if game.name == "Feed111":
        expected = "d78522a410117b44b9985936163b9f80a94466d486a483160d511fee0d76416c"
        segment, first, second, name = "Feed111.MPL", 0xA0E, 0xCE1, 0xA74
    else:
        expected = "9eea3e2ba59a35685fb53bd792f97047069107e6321cab97f0eec5ff1d838cd6"
        segment, first, second, name = "Feed20.mfw", 0x2E1C, 0x310C, 0x2E82
    data = bytearray((game / segment).read_bytes())
    if hashlib.sha256(data).hexdigest() != expected:
        raise RuntimeError("Recheck Feed offsets before varying this export")
    if variant == "wrong IDs":
        struct.pack_into("<I", data, first + 6, 0xC35F)
        struct.pack_into("<I", data, second + 6, 0)
    elif variant == "missing name":
        data[name:name+4] = b"Lost"
    else:
        # First targets incoming data. Second uses it as a source.
        struct.pack_into("<H", data, first + 46, 0x1B)
        struct.pack_into("<H", data, second, 0x1B)
        if variant == "relay true":
            struct.pack_into("<HB", data, first, 0x1A, 1)
    for wrong in (b"TB" if variant == "wrong IDs" else b"FB",
                  b"TC" if variant == "relay false" else b"FC"):
        # As in Order111, fail on the wrong branch without a tracing patch.
        data[data.index(wrong + b"\0\xdb\0\0\0\x06\0") + 3] = 0xD9
    copy = directory / "standalone"
    copy.mkdir()
    (copy / segment).write_bytes(data)
    (copy / "mtropolis_boot_win.txt").write_bytes((game / "mtropolis_boot_win.txt").read_bytes())
    return copy


# Pin the instruction layouts before making a temporary assertion program.
MESSAGES = {
    "Cache111": ("fe3e817d6ebbc5ff434ad527afaadc23b2b5bc36958de9657671677d6e9e71d1", 0x10DA, 0x8C4),
    "Cache20": ("7acb5e84f59202ebab917b2491235025d545917fd00a2c0fc9587666ab6588c9", 0x34DF, 0x2CC1),
    "Relay111": ("7df7d129eb18393f17bec680c5dbcc60e94bf5dff2786800dc141f00d4923d58", 0xB49, 0xD68),
    "Relay20": ("302cc64de0d0cbc8fec1e5b61f181d28edc32f2c37cdc9ef15692f85f2a39657", 0x2F52, 0x3179),
    "Get111": ("b558915d15018beefcc9110c2945e8edbb2e7edef29b40eb8dc4f60cf1553e65", 0xAB1, 0xB59),
    "Get20": ("c4dd42b89b5ed7f04cac429894b5af076b06b38a09d0502254555189283e18f5", 0x2EB6, 0x2F62),
    "Send111": ("d9d9df1d812886f65116ae95864a750e62fbf242d45e080b11f4426e0559592c", 0x9BA, 0xCE6),
    "Send20": ("b93ae10184f727c6a599711dba3e247ab4fb1d06edca6df8c00b49e61b4e265a", 0x2DB7, 0x310D),
}
DELIVERIES = {
    (b"4a4c", b"804,0"): "F", (b"74e3", b"804,0"): "A",
    (b"d303", b"900,2"): "G", (b"773c", b"900,2"): "T",
    (b"d303", b"1300,1"): "P",
    (b"c35f", b"804,0"): "C", (b"d303", b"804,0"): "G", (b"8508", b"804,0"): "A",
    (b"692b", b"900,2"): "W", (b"8b5e", b"900,2"): "R", (b"9cdd", b"900,2"): "I",
    (b"3458", b"900,3"): "w", (b"7c75", b"900,3"): "r", (b"9145", b"900,3"): "Q",
}


RELAY_VARIANTS = {
    "value": "CFGPTA",
    "post outer": "CFAGPT",
    "kill after posting": "CFAGPTK",
    "post inner": "CFGTAP",
    "rename": "CFAGPT",
    "keep name": "CFAGPT",
    "keep ID": "CFAGPT",
    "script send": "CGPTA",
    "script write": "CFTA",
    "script send and write": "CTA",
    "set variable": "CFWRT",
    "set object": "CWRT",
    "set next reader": "CWRT",
}


def op(code, body=b"", flags=0):
    return struct.pack("<HHH", code, flags, len(body) + 6) + body


def literal(value):
    return op(0x193, struct.pack("<H", len(value)) + value + b"\0")


def replace_script(data, start, ops):
    # Leave the script's local references, attributes and enclosing record intact.
    size = struct.unpack_from("<I", data, start - 16)[0]
    spare = size - sum(map(len, ops))
    if spare:
        assert spare >= 27
        ops = ops + [op(0x7D3, struct.pack("<III", 1, spare, 2)), literal(b"_" * (spare - 27))]
    data[start:start + size] = b"".join(ops)
    struct.pack_into("<I", data, start - 12, len(ops))


# Digest, Mouse Down on the red disc, sound listener event.
TONES = {
    "Tone111": ("21f1706a14e21d5fda30583d8cb8e04a7e6e02b301a442d6b5c5c1d48e6f6ad0", 0xA42, 0xEBC),
    "Tone20": ("647cfd083cd78b0c56ef5e7ea0dc2b6f59e09a9f3dfeb3c2886162989919c254", 0x2E47, 0x32CD),
}


def sound_callback_copy(data, variant, automatic=True):
    """Rearrange only the digest-checked Tone scripts, preserving stream and asset offsets."""
    data = bytearray(data)
    echo_a, echo_b, before, bye_a, bye_b = [
        m.start() for m in re.finditer(rb"\xc0\x03\0\0(?:\xeb\x03|\xd3\x07)", data)
    ]

    def size(start):
        return struct.unpack_from("<I", data, start + 10)[0]

    def listen(start, event):
        name = start + (34 if data[start + 4] == 235 else 38)
        field = data.index(0, name) + 1
        struct.pack_into("<II", data, field, event, 0)
        return field + 40

    def send(dest, event, info=0):
        return [literal(b"p"), op(0x192, struct.pack("<I", dest)),
                op(0x898, struct.pack("<II", event, info))]

    # Leave EchoA on the scene. Move EchoB and ByeA onto the sound as
    # Played and Stopped listeners. ByeA should append A without sending.
    graphic = bye_a - 59
    sound = bye_b - 57
    disc = before - 68
    assert echo_b + size(echo_b) == disc and bye_a + size(bye_a) == sound
    data[echo_a + 6] = 34
    data[graphic + 6] = 12
    data[bye_a + 6] = data[bye_b + 6] = 32
    listen(echo_b, 201)
    start = listen(bye_a, 202)
    offsets = (0, 10, 20, 30, 40, 50, 60, 70, 76, 82)
    replace_script(data, start, [data[start + i:start + j] for i, j in zip(offsets, offsets[1:])])

    # Each Scene Ended sends Pass to the surviving scene. Guard a single
    # command with the text before the first reply. Automated First Cel
    # runs before autoplay, so its startup b follows IJ instead of preceding I.
    start = listen(bye_b, 102)
    reply = send(7, 900, 2)
    if variant == "play stop":
        instructions = send(1, 201) + send(1, 202) + reply
    else:
        condition = [data[start + i:start + i + 10] for i in (30, 40, 50)]
        condition += [literal(b"IJb" if automatic else b"IJ"), op(0xD2)]
        command = send(1, 201 if variant == "play" else 202)
        branch = op(0x7D3, struct.pack("<III", 2, 18 + sum(map(len, command)), 1 + len(command)))
        if automatic:
            # Fill the record with an ignored payload instead of a 26-byte
            # gap too small for a branch and a padding literal.
            reply[0] = literal(b"p" * 27)
        instructions = condition + [branch] + command + reply
    replace_script(data, start, instructions)
    end = bye_b + size(bye_b)
    data[echo_b:end] = data[disc:bye_a] + data[sound:end] + data[bye_a:sound] + data[echo_b:disc]
    return data


def sound_scene_copy(data, version2):
    """Switch scenes instead of removing BlockA. Start with sound_callback_copy."""
    stride = 42 if version2 else 34

    def field(stream):
        # Last eight bytes in each catalog entry are the Windows stream range.
        return 56 + stride * stream - 8

    def word(offset):
        return struct.unpack_from("<I", data, offset)[0]

    def shared(script):
        # Readout and the recipient of Pass now live on sharedScene (8).
        for flags in (0, 1):
            script = script.replace(op(0x192, struct.pack("<I", 7), flags),
                                    op(0x192, struct.pack("<I", 8), flags))
        return script

    boot, common, main = (word(field(i)) for i in (2, 3, 4))
    echo = main + 38
    disc = echo + word(echo + 10)
    before = disc + 68
    twin = before + word(before + 10)
    text = twin + word(twin + 10)
    assets = data.index(struct.pack("<IH", 15, 1), text)
    text_asset = assets + 204
    assert word(text) == 21 and word(text_asset) == 31

    # Replace Before with Readout.text = "IJ". Add Change Scene (Next)
    # on the same event, Mouse Down for manual controls or First Cel here.
    script = shared(data[before:twin])
    event = script.index(b"Before") + 7
    dest = script.index(literal(b"I")) - 30
    address = [script[dest + i:dest + i + 10] for i in (0, 10, 20)]
    replace_script(script, event + 40, address + [literal(b"IJ"), op(0x834)])
    change = script[:event] + struct.pack("<I", 0x80000000) + script[event:event + 8] + bytes(12)
    struct.pack_into("<IHIII", change, 0, 0x136, 2001 if version2 else 1001, 32, len(change), 0xABC1)

    # Clone the outgoing scene definition for a blank destination. Reuse
    # the empty asset stream slot for its background-only scene stream.
    destination = data[common - 52:common]
    data[common - 52 + 6] = 0  # outgoing scene is no longer the last sibling
    struct.pack_into("<I", destination, 14, 0xABC2)
    destination[44] = 1
    data[56:72] = data[56 + 2 * stride:72 + 2 * stride]
    readout = data[text:text + 66]
    readout[6] = 8  # last sibling
    background = data[common:main]
    surviving = (background[:38] + shared(data[echo:disc]) + background[38:]
                 + readout + data[text_asset:text_asset + 100])
    outgoing = (data[main:echo] + data[disc:before] + script + change + data[twin:text]
                + shared(data[text + 66:assets]) + data[assets:])
    # Append replacement streams to keep all original media offsets valid.
    streams = (background, data[boot:common] + destination, surviving, outgoing)
    for index, stream in enumerate(streams, 1):
        struct.pack_into("<II", data, field(index), len(data), len(stream))
        data.extend(stream)
    return data


SOUND_CALLBACKS = {"play": "CbBbaBa", "stop": "CbBaBa", "play stop": "CbBbAaBbAa", "scene stop": "CbBa"}


def tone_copy(game, directory, variant):
    """Automate our click via First Cel. Keep the one-shot guard."""
    digest, trigger, listener = TONES[game.name]
    segment = next(game.glob("Tone*"))
    data = bytearray(segment.read_bytes())
    if hashlib.sha256(data).hexdigest() != digest:
        raise RuntimeError("Check Tone event offsets against the new export")
    struct.pack_into("<I", data, trigger, 804)
    if variant in SOUND_CALLBACKS:
        data = sound_callback_copy(data, variant)
        if variant == "scene stop":
            data = sound_scene_copy(data, game.name == "Tone20")
    elif variant == "end":
        struct.pack_into("<I", data, listener, 102)
    copy = directory / "standalone"
    copy.mkdir()
    (copy / segment.name).write_bytes(data)
    (copy / "mtropolis_boot_win.txt").write_bytes((game / "mtropolis_boot_win.txt").read_bytes())
    return copy


# Digest, Before bytecode, flags of BlockA, event fields of ByeA and ByeB.
TREES = {
    "Tree111": ("f6df62c8ef299725ee7953326ac612b6181cf0226995776baae20eed28262cbe", 0xA42, 0xD6C, 0xDC8, 0xF03),
    "Tree20": ("14aa82ca0e8a56a0fb25cf030268f522565268f0b2709c46ec8765e7d5a79a92", 0x2E47, 0x3175, 0x31D5, 0x3314),
}
# A and B are the block scripts. a and b are immediate replies from the scene.
TREE_EVENTS = {
    "outer only": (228, 228, "CAa"),
    "inner only": (228, 228, "CBb"),
    "other order": (228, 228, "CAa"),
    "disable": (228, 2002, "CAaBb"),
    "hide": (223, 223, "CAaBb"),
    "already hidden": (223, 223, "CBb"),
    "end": (102, 102, "CAaBbAaBb"),
    "two phases": (102, 2002, "CAaBbAa"),
}


def tree_copy(game, directory, variant):
    """Use the two complete assignment records in our own Tree export."""
    old = game.name == "Tree111"
    segment = game.name + (".MPL" if old else ".mfw")
    data = bytearray((game / segment).read_bytes())
    boot = (game / "mtropolis_boot_win.txt").read_bytes()
    digest, before, flags, bye_a, bye_b = TREES[game.name]
    if hashlib.sha256(data).hexdigest() != digest:
        raise RuntimeError("Check Tree offsets against the new export")
    if variant == "1.1.2":
        boot = b"setRuntimeVersion(kRuntimeVersion112);\n" + boot
        prefix = "CAa"
    else:
        a, b, prefix = TREE_EVENTS[variant]
        assert all(struct.unpack_from("<I", data, off)[0] == 228 for off in (bye_a, bye_b))
        struct.pack_into("<I", data, bye_a, a)
        struct.pack_into("<I", data, bye_b, b)
        start = before + 362
        inner = start if old else start + 90
        outer = start + 100 if old else start
        if variant == "other order":
            # ScummVM only. The original 1.1 player can fail with A first.
            parts = [data[outer:outer + 90], data[inner:inner + 100]]
            data[start:start + 190] = b"".join(parts if old else reversed(parts))
        else:
            # Branch over one assignment. Keep the authored one-shot guard,
            # byte lengths and all following records at their original offsets.
            offset, size, count = (outer, 90, 5) if variant == "inner only" else (inner, 100, 6)
            skip = op(0x7D3, struct.pack("<III", 1, size, 2))
            data[offset:offset + size] = skip + literal(b"_" * (size - 27))
            for field in (before - 12, before + 0x7C + 14):
                n = struct.unpack_from("<I", data, field)[0]
                struct.pack_into("<I", data, field, n - count + 2)
            if variant == "already hidden":
                data[flags + 15] |= 0x80
    copy = directory / "standalone"
    copy.mkdir()
    (copy / segment).write_bytes(data)
    (copy / "mtropolis_boot_win.txt").write_bytes(boot)
    return copy, prefix


BATCHES = {
    "Now111": ("f5b08906b0ffa31187e7ff6ac8407556435431ca432af9835ed930e48b345a42", 0x896, 0xBB5, 0xDE5, 0xF20),
    "Now20": ("a1765239e48f2ff00d94b58e5dbdd9e9edd2bdf55959a40247b746d2f865f880", 0x2C93, 0x2FBA, 0x31F2, 0x3331),
}
BATCH_ROLES = {
    (b"c35f", b"804,0"): "C", (b"9bab", b"228,0"): "A", (b"a126", b"228,0"): "B",
    (b"8f49", b"900,2"): "a", (b"846c", b"900,3"): "b", (b"8f49", b"228,0"): "K",
}


def batch_copy(game, directory, variant):
    """Vary one send path or the kill order on our own two-block project."""
    old = game.name == "Now111"
    segment = game.name + (".MPL" if old else ".mfw")
    data = bytearray((game / segment).read_bytes())
    boot = (game / "mtropolis_boot_win.txt").read_bytes()
    digest, echo, request, a, b = BATCHES[game.name]
    if hashlib.sha256(data).hexdigest() != digest:
        raise RuntimeError("Check Now offsets against the new export")
    if variant.endswith("1.1.2"):
        boot = b"setRuntimeVersion(kRuntimeVersion112);\n" + boot
    if variant == "reverse requests":
        # Swap the attribute indices in Before. The scene tree stays put.
        data[request + 6], data[request + 96] = data[request + 96], data[request + 6]
        prefix = "CBbAa" if old else "CAaBb"
    elif variant == "sender removed":
        # ScummVM-only recovery test. Keep the direct-post variant temporary.
        for start in (a, b):
            struct.pack_into("<H", data, start + 146 + 2, 4)
        prefix = "CAB" if old else "CBA"
    elif variant == "relay":
        # Both notify EchoA immediately. EchoA survives and posts twice to EchoB.
        struct.pack_into("<I", data, b + 146 + 10, 2)
        replace_script(data, echo, [literal(b"p"), op(0x192, struct.pack("<I", 7)),
                                    op(0x898, struct.pack("<II", 900, 3), 4)])
        prefix = "CAaBabb" if old else "CBaAabb"
    elif variant == "move relay":
        # The first callback notifies EchoA and moves it to Readout. The
        # second appends its letter. Only then should EchoB get the post.
        first, last = (a, b) if old else (b, a)
        scene = op(0x192, struct.pack("<I", 7))
        post = [literal(b"p"), scene, op(0x898, struct.pack("<II", 900, 3), 4)]
        replace_script(data, echo, post)
        names = b"\x06\0echoa\0\x07\0parent\0\x08\0readout\0"
        size = 177 - len(names)
        data[first + size:first + 177] = names
        struct.pack_into("<IIII", data, first - 16, size, 0, 0, 3)
        move = [op(0x192, struct.pack("<I", 7), 1), op(0x135, struct.pack("<I", 0), 1),
                op(0x135, struct.pack("<I", 1), 1), scene, op(0x135, struct.pack("<I", 2)), op(0x834)]
        replace_script(data, first, [literal(b"p"), scene, op(0x898, struct.pack("<II", 900, 2))] + move)
        offsets = (0, 10, 20, 30, 40, 50, 60, 70, 76, 82)
        replace_script(data, last, [data[last + i:last + j] for i, j in zip(offsets, offsets[1:])])
        prefix = "CAaBb" if old else "CBaAb"
    elif variant.startswith("third"):
        # Retain B's nine append instructions. Replace its send with
        # scene.EchoA.kill := true. EchoA now listens for Kill.
        struct.pack_into("<II", data, echo - 40, 228, 0)
        extra = b"\x06\0echoa\0\x05\0kill\0"
        code = (op(0x192, struct.pack("<I", 7), 1) + op(0x135, struct.pack("<I", 2), 1)
                + op(0x135, struct.pack("<I", 3), 1) + op(0x191, struct.pack("<HB", 0x1A, 1) + bytes(18))
                + op(0x834))
        assert len(code) + len(extra) == 160 - 82
        data[b + 82:b + 177] = code + data[b + 160:b + 177] + extra
        struct.pack_into("<IIII", data, b - 16, 160 - len(extra), 14, 0, 4)
        prefix = "CBA" if variant.endswith("1.1.2") else "CABK" if old else "CBKA"
    copy = directory / "standalone"
    copy.mkdir()
    (copy / segment).write_bytes(data)
    (copy / "mtropolis_boot_win.txt").write_bytes(boot)
    return copy, prefix


def relay_sets(data, old, after, report):
    """Fit two real Set records from Send into the space used by After."""
    name = "Send111" if old else "Send20"
    source = (FIXTURES / name / (name + (".MPL" if old else ".mfw"))).read_bytes()
    if hashlib.sha256(source).hexdigest() != MESSAGES[name][0]:
        raise RuntimeError("Recheck Set records in Send")
    header, extra = (34, 41) if old else (38, 26)
    records = bytearray()
    for guid in (0x692B, 0x8B5E):
        pos = source.index(struct.pack("<I", guid)) - 14
        size = struct.unpack_from("<I", source, pos + 10)[0]
        record = bytearray(source[pos:pos + size])
        length = struct.unpack_from("<H", record, 32)[0]
        record[header:header + length] = b"Set".ljust(length + extra - 1, b"x") + b"\0"
        struct.pack_into("<H", record, 32, length + extra)
        struct.pack_into("<I", record, 10, size + extra)
        value = header + length + extra + 8
        if guid == 0x692B:
            struct.pack_into("<Hhh", record, value, 0x10, 33, 44)  # Set incoming to (33,44).
        else:
            struct.pack_into("<I", record, value + 46 + 6, 0x296F)  # Set Twin from incoming.
            assert record[-4:] == b"Seen"
            record[-4:] = b"Twin"
        records.extend(record)
    assert len(records) == report - after
    data[after:report] = records


def relay_condition(data, old, forward, report, variant):
    before, after, query = (0x8C4, 0xBF1, 0xACB) if old else (0x2CC1, 0x2FFE, 0x2ED0)
    point = (88, 39)
    setup = []
    spot = data[report + 76:report + 130]
    if variant == "kill after posting":
        # One Parent Enabled delivery, including on the looping 2.0 control.
        for offset in (before - 40, forward + 4, after - 40):
            assert struct.unpack_from("<I", data, offset)[0] == 804
            struct.pack_into("<I", data, offset, 2001)
        data[forward + 3] = 0x80
        pos = data.index(b"text\0", after, report)
        data[pos:pos + 4] = b"kill"
        replace_script(data, after, [data[before:before + 54], op(0x135, struct.pack("<I", 1), 1),
                                     op(0x191, struct.pack("<HB", 0x1A, 1)), op(0x834)])
    elif variant in ("post outer", "rename", "keep name", "keep ID"):
        data[forward + 3] = 0x80
        if variant != "post outer":
            if variant != "keep ID":
                struct.pack_into("<I", data, forward + 38, 0)
            # Rename Spot between posting and delivery. Keep the script's local ID.
            pos = data.index(b"text\0", after, report)
            data[pos:pos + 4] = b"name"
            rename = b"Spot" if variant == "keep name" else b"Else"
            replace_script(data, after, [data[before:before + 54], op(0x135, struct.pack("<I", 1), 1),
                                         literal(rename), op(0x834)])
            if variant == "rename":
                point = (5, 7)
    elif variant == "post inner":
        data[query + 3] = 0x80
        point = (5, 7)
    if variant in ("script send", "script send and write", "set object", "set next reader"):
        # Disable Forward and send Pass with the same local variable from Before.
        struct.pack_into("<I", data, forward + 4, 801)
        offsets = [0, 54, 108, 162, 168, 174, 184, 194, 204]
        init = [data[before + i:before + j] for i, j in zip(offsets, offsets[1:])]
        replace_script(data, before, init + [literal(b"A"), op(0x834), spot,
                                             op(0x192, struct.pack("<I", 1)), op(0x898, struct.pack("<II", 900, 2))])
        point = (5, 7)
    if variant in ("script write", "script send and write"):
        struct.pack_into("<I", data, query + 4, 801)
        point = (33, 44)
        setup = [op(0x192, struct.pack("<I", 4), 1), op(0x191, struct.pack("<Hhh", 0x10, *point) + bytes(42)), op(0x834)]
    elif variant.startswith("set "):
        struct.pack_into("<I", data, query + 4, 801)
        relay_sets(data, old, after - (80 if old else 84), report - (81 if old else 85))
        if variant != "set object":
            point = (33, 44)
        if variant == "set next reader":
            pos = data.index(b"Spot\0", report)
            struct.pack_into("<I", data, pos - 6, 0x296F)
            data[pos:pos + 4] = b"Twin"
    return setup + [spot, op(0x191, struct.pack("<Hhh", 0x10, *point)), op(0xD3)]


def message_copy(game, directory, variant):
    """Check actual values with the stock level 3 logger, without a player hook."""
    segment = game.name + (".MPL" if game.name.endswith("111") else ".mfw")
    data = bytearray((game / segment).read_bytes())
    digest, flags, start = MESSAGES[game.name]
    if hashlib.sha256(data).hexdigest() != digest:
        raise RuntimeError(f"Recheck message offsets for {game.name}")

    skip = 0
    if game.name.startswith("Cache"):
        # The final assignment follows the second Get. Preserve both sends and
        # the original one-shot guard around them. Test the names and both points.
        if variant != "value":
            struct.pack_into("<I", data, flags + 38, 0)
        stable = game.name == "Cache111" or variant == "ID locals"
        if variant == "ID locals":
            # Give both local descriptors unmatched names. The variables and the
            # Messenger still carry the authored names, so the IDs isolate BASIC.
            data[start + 0x78F:start + 0x793] = b"Also"
            data[start + 0x79A:start + 0x79E] = b"Orig"
        skip = 0x687
        tail = start + skip
        condition = [data[tail + i:tail + i + 10] for i in (30, 40, 50)]
        condition += [literal(b"A88,3TwinSpot" if stable else b"A88,3TwinTwin"), op(0xD3)]
        for index, point in ((1, (88, 39) if stable else (3, 4)), (0, (3, 4))):
            condition += [op(0x191, struct.pack("<HI", 0x1F9, index)),
                          op(0x191, struct.pack("<Hhh", 0x10, *point)), op(0xD3), op(0xCF)]
    elif game.name.startswith("Relay"):
        condition = relay_condition(data, game.name == "Relay111", flags, start, variant)
    elif game.name.startswith("Get"):
        if variant == "posted":
            data[flags + 3] = 0x80
        elif variant != "value":
            ids = {"wrong ID": 0xC35F, "wrong ID 1.1.2": 0xC35F, "missing ID": 0x234567, "zero ID": 0}
            struct.pack_into("<I", data, flags + 38, ids[variant])
        # A post hasn't run yet. The older kit player also accepts an unrelated live ID.
        unchanged = variant == "posted" or (game.name == "Get111" and variant == "wrong ID")
        point = (5, 7) if unchanged else (88, 39)
        spot = data[start + 76:start + 130]
        condition = [spot, op(0x191, struct.pack("<Hhh", 0x10, *point)), op(0xD3)]
    else:
        # Test the field just before the delayed reply. Also require Seen=false.
        if variant == "swap":
            data[flags + 2] = 4
            data[flags + 0x112 + 2] = 0
            expected = b"ABQFC"
        else:
            start = 0xF77 if game.name == "Send111" else 0x33C4
            expected = b"AIFBC"
        seen = data[start:start + 54]
        field = [data[start + i:start + i + 10] for i in (102, 112, 122)]
        condition = field + [literal(expected), op(0xD3), seen, op(0xCF)]

    # Replace only the last readout, retaining its references and exact footprint.
    # A mismatch takes the error arm, where subtracting strings raises a script error.
    size = struct.unpack_from("<I", data, start - 16)[0] - skip
    error = literal(b"mismatch") + op(0xCA)
    padding = size - sum(map(len, condition)) - 18 - 9 - len(error)
    assert padding > 0
    body = literal(b"!" * padding) + error
    branch = op(0x7D3, struct.pack("<III", 2, 18 + len(body), 4))
    code = b"".join(condition) + branch + body
    assert len(code) == size
    data[start + skip:start + skip + size] = code
    count = len(condition) + 4
    if skip:
        count += 71
        struct.pack_into("<I", data, start + 0x7C + 14, count - 4)
    struct.pack_into("<I", data, start - 12, count)
    copy = directory / "standalone"
    copy.mkdir()
    (copy / segment).write_bytes(data)
    boot = (game / "mtropolis_boot_win.txt").read_bytes()
    if variant == "wrong ID 1.1.2":
        boot = b"setRuntimeVersion(kRuntimeVersion112);\n" + boot
    (copy / "mtropolis_boot_win.txt").write_bytes(boot)
    return copy


def check(exe, name, directory, missing=None, variant=""):
    first, last, prefix, loop = CASES[name]
    game = FIXTURES / name
    expected_warning = None
    failed_write = name == "ModeFix1" and not variant.endswith("read only")
    order = name == "Order111"
    feed = name in ("Feed111", "Feed20")
    repeated = name.startswith(("Cache", "Move"))
    messages = name in MESSAGES or repeated
    batch = name.startswith(("Now", "Plus"))
    tree = name in TREES
    tone = name in TONES
    if tone:
        game = tone_copy(game, directory, variant)
        if variant in SOUND_CALLBACKS:
            name += " " + variant
            prefix = SOUND_CALLBACKS[variant]
        elif variant == "end":
            name += " end"
            prefix = "CAaBbBb"
    elif variant and tree:
        game, prefix = tree_copy(game, directory, variant)
        name += " " + variant
    elif variant and batch:
        game, prefix = batch_copy(game, directory, variant)
        name += " " + variant
    elif variant and messages:
        game = message_copy(game, directory, variant)
        if name.startswith("Relay"):
            prefix = RELAY_VARIANTS[variant]
            if variant == "kill after posting":
                loop = False
        elif variant == "swap":
            prefix = "CwrQWRI"
        elif variant == "posted":
            prefix = "CGAP"
        name += " " + variant
    elif variant:
        make_copy = feed_copy if feed else order_copy if order else mode_copy
        game = make_copy(game, directory, variant)
        name += " " + variant
    if failed_write:
        expected_warning = b"Miniscript error in (c35f 'First'): Can't write to attribute 'gamemode'!"
    if missing:
        # Exercise a deleted slot only in a temporary copy of our own export.
        # No player binaries or original game files are used.
        data = bytearray((game / "PairLog1.MPL").read_bytes())
        offset, expected = (0x831 + 52, 4) if missing == "mToon" else (0x9DA + 46, 3)
        if struct.unpack_from("<I", data, offset)[0] != expected:
            raise RuntimeError("Check PairLog asset offsets before running the missing-media controls")
        struct.pack_into("<I", data, offset, 2)
        script = (game / "mtropolis_boot_win.txt").read_bytes()
        game = directory / "standalone"
        game.mkdir()
        (game / "PairLog1.MPL").write_bytes(data)
        (game / "mtropolis_boot_win.txt").write_bytes(script)
        expected_warning = f"{missing} element references asset 2".encode()
        name += f" without {missing}"
        if missing == "mToon":
            prefix, loop = "F", False

    config = directory / "test.ini"
    config.write_text("[scummvm]\nenable_unsupported_game_warning=false\n", encoding="ascii")
    log = directory / "player.log"
    env = os.environ.copy()
    for key in ("TEMP", "TMP", "TMPDIR", "HOME", "APPDATA", "LOCALAPPDATA",
                "USERPROFILE", "XDG_DATA_HOME", "XDG_CACHE_HOME", "XDG_CONFIG_HOME"):
        env[key] = str(directory)
    for key in ("SDL_VIDEODRIVER", "SDL_VIDEO_DRIVER", "SDL_AUDIODRIVER", "SDL_AUDIO_DRIVER"):
        env[key] = "dummy"
    args = [str(exe), f"--path={game}", f"--config={config}", f"--logfile={log}",
            f"--savepath={directory}", "--gfx-mode=surfacesdl", "--no-fullscreen",
            "--debuglevel=3", "--platform=windows", "mtropolis:mtropolis"]
    events = ""
    first_time = None
    with subprocess.Popen(args, cwd=directory, env=env, stdout=subprocess.DEVNULL,
                          stderr=subprocess.STDOUT) as proc:
        try:
            deadline = time.monotonic() + 30
            while time.monotonic() < deadline:
                time.sleep(0.05)
                data = log.read_bytes() if log.exists() else b""
                if proc.poll() is not None:
                    raise RuntimeError(f"{name} exited early ({proc.returncode})\n{data[-450:]!r}")
                # Only the 1.1 gameMode write must fail. A second error still fails the test.
                checked = data.replace(expected_warning, b"", 1) if failed_write else data
                if b"Miniscript error" in checked or (not missing and b"asset isn't loaded" in data):
                    raise RuntimeError(f"{name} failed to load or update its field\n{data[-450:]!r}")
                if tree or tone:
                    hits = re.findall(rb"Modifier (c35f|9bab|a126|8f49|846c) '[^']*' consumed message "
                                      rb"\((?:804,0|900,[23]|102,0|201,0|202,0|223,0|228,0|2002,0)\)", data)
                    roles = {b"c35f": "C", b"9bab": "A", b"a126": "B", b"8f49": "a", b"846c": "b"}
                    events = "".join(roles[hit] for hit in hits)
                    if len(events) > 1:
                        events = events[0] + events[1:].rstrip("C")
                elif batch:
                    # A modifier can receive its own Kill. Count only consumption.
                    hits = re.findall(rb"Modifier ([0-9a-f]+) '[^']*' consumed message "
                                      rb"\((804,0|900,[23]|228,0)\)", data)
                    events = "".join(BATCH_ROLES.get(hit, "") for hit in hits)
                    if "A" in events and "B" in events:
                        events = events.rstrip("C")
                elif messages:
                    # "posted message" is logged on dispatch, including synchronous sends.
                    hits = re.findall(rb"(?:Modifier|Object) ([0-9a-f]+) '[^']*' (?:consumed|posted) message "
                                      rb"\((804,0|900,[23]|1300,1|2001,0|228,0)\)", data)
                    roles = DELIVERIES
                    if variant == "kill after posting":
                        roles = dict(DELIVERIES)
                        for guid in (b"c35f", b"4a4c", b"74e3"):
                            roles[guid, b"2001,0"] = roles.pop((guid, b"804,0"))
                        roles[b"6de1", b"228,0"] = "K"
                    events = "".join(roles.get(hit, "") for hit in hits)
                    if repeated and "P" in events:
                        # Single cel polls continue. Extra Gets would still fail.
                        events = events.rstrip("C")
                elif order or feed:
                    roles = {b"c35f": "B", b"692b": "S", b"6f1a": "A"}
                    if feed:
                        roles.update({b"8b5e": "S", b"9cdd": "F"})
                    events = "".join(roles.get(guid, "") for guid, event in EVENT.findall(data) if event == b"4")
                elif first is None:
                    # Static images. Actual mouse clicks are a separate visual check.
                    events = "".join("S" if tag.startswith(b"Scene") else "T" for tag in re.findall(
                        rb"Scene Started' to bec5 |Modifier 6a53 'Table' consumed message \(101,0\)", data))
                else:
                    events = "".join("F" if event == b"4" else "L" for guid, event in EVENT.findall(data)
                                     if (guid.decode(), event) in ((first, b"4"), (last, b"5")))
                expected = prefix * (len(events) // len(prefix) + 1) if loop else prefix
                if not expected.startswith(events):
                    raise RuntimeError(f"{name} unexpected event order {events[:40]}")
                if events and first_time is None:
                    first_time = time.monotonic()
                if first_time is not None and time.monotonic() - first_time > 1:
                    if len(events) >= len(prefix) * (2 if loop else 1):
                        if tone:
                            sends = re.findall(rb"Object 3bb1 'BlockB' posted message \((102|2002|202|228),0\)"
                                               rb" '[^']*' to 3bb1 ", data)
                            if variant in SOUND_CALLBACKS:
                                # Silence counts only if the callback issued the command.
                                commands = re.findall(rb"Object a126 'ByeB' posted message \((201|202),0\)"
                                                      rb" '[^']*' to 3bb1 ", data)
                                expected_commands = {"play": [b"201"], "stop": [b"202"], "scene stop": [b"202"],
                                                     "play stop": [b"201", b"202"] * 2}
                                if commands != expected_commands[variant]:
                                    raise RuntimeError(f"{name} wrong sound commands {commands!r}")
                            expected_sends = [b"102", b"2002", b"102"]
                            if variant == "scene stop":
                                # Only one cascade from the scene, no local removal passes.
                                expected_sends = []
                                if data.count(b"'Scene Ended' to bec5 ") != 1 or b"'Scene Started' to abc2 " not in data:
                                    raise RuntimeError(f"{name} did not complete a single scene change")
                            if variant == "play stop":
                                expected_sends += [b"202", b"202"]
                            if sends != expected_sends:
                                raise RuntimeError(f"{name} wrong sound notifications {sends!r}")
                        if tree:
                            # A single cascading 102 yields the same text but gives the
                            # wrong source.name to the second block. Check self-sends too.
                            sends = re.findall(rb"Object 5b56 'BlockB' posted message \((102|2002|228),0\)"
                                               rb" '[^']*' to 5b56 ", data)
                            expected_sends = [b"102", b"2002", b"102"]
                            if variant in ("", "inner only"):
                                expected_sends.append(b"228")
                            # Dispatch logging records virtual thread pushes in reverse.
                            if sends != expected_sends:
                                raise RuntimeError(f"{name} wrong BlockB sources {sends!r}")
                        if expected_warning and expected_warning not in data:
                            raise RuntimeError(f"{name} did not report the expected failure")
                        print(f"{name}  {events[:24]}  total={len(events)}")
                        return
            raise RuntimeError(f"{name} timed out with {events[:40]!r}. Check debug logging.")
        finally:
            if proc.poll() is None:
                proc.terminate()
                try:
                    proc.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    proc.kill()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scummvm", type=Path, help="Patched executable with level 3 debug logging")
    args = parser.parse_args()
    exe = args.scummvm.resolve(strict=True)
    private = ROOT / ".private"
    private.mkdir(exist_ok=True)
    for name in CASES:
        with tempfile.TemporaryDirectory(dir=private) as out:
            check(exe, name, Path(out))
    for name in TONES:
        for variant in ("end", *SOUND_CALLBACKS):
            with tempfile.TemporaryDirectory(dir=private) as out:
                check(exe, name, Path(out), variant=variant)
    for name in TREES:
        variants = list(TREE_EVENTS)
        if name == "Tree111":
            variants.append("1.1.2")
        for variant in variants:
            with tempfile.TemporaryDirectory(dir=private) as out:
                check(exe, name, Path(out), variant=variant)
    for name in BATCHES:
        variants = ("reverse requests", "sender removed", "relay", "move relay", "third")
        if name == "Now111":
            variants += ("third 1.1.2",)
        for variant in variants:
            with tempfile.TemporaryDirectory(dir=private) as out:
                check(exe, name, Path(out), variant=variant)
    for name in MESSAGES:
        variants = ("value", "swap") if name.startswith("Send") else ("value", "posted", "wrong ID", "missing ID", "zero ID")
        if name.startswith("Relay"):
            variants = RELAY_VARIANTS
        if name.startswith("Cache"):
            variants = ("value", "zero ID", "ID locals")
        if name == "Get111":
            variants += ("wrong ID 1.1.2",)
        for variant in variants:
            with tempfile.TemporaryDirectory(dir=private) as out:
                check(exe, name, Path(out), variant=variant)
    for name in ("ModeFix1", "Mode20"):
        for variant in ("system write", "system read only", "wm false", "wm read only"):
            if name == "Mode20" and variant.startswith("wm"):
                continue
            with tempfile.TemporaryDirectory(dir=private) as out:
                check(exe, name, Path(out), variant=variant)
    for name in ("Feed111", "Feed20"):
        for variant in FEED_VARIANTS:
            with tempfile.TemporaryDirectory(dir=private) as out:
                check(exe, name, Path(out), variant=variant)
    for variant in ORDER_TARGETS:
        with tempfile.TemporaryDirectory(dir=private) as out:
            check(exe, "Order111", Path(out), variant=variant)
    for missing in ("mToon", "Text"):
        with tempfile.TemporaryDirectory(dir=private) as out:
            check(exe, "PairLog1", Path(out), missing)


if __name__ == "__main__":
    main()

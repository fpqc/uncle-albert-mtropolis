"""Inspect original Windows Opal encounter programs without exporting game content."""

import argparse
import collections
import hashlib
from pathlib import Path
import struct


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def directory(data):
    require(len(data) >= 8, "short header")
    signature, count, table = struct.unpack_from(">IHH", data)
    require(signature == 0xc0bb8391 and count and table == 8 + count * 4,
            "unexpected scenes.dat directory")
    require(table + 2 <= len(data), "missing conditions")
    offsets = struct.unpack_from(f">{count}I", data, 8) + (len(data),)
    # On disk the extent includes its own length word. Do not treat
    # the first program's length as an extra predicate instruction.
    size = struct.unpack_from(">H", data, table)[0] - 1
    require(size >= count and table + 2 + size * 2 == offsets[0] <= len(data),
            "bad condition table length")
    tags = struct.unpack_from(f">{size}H", data, table + 2)
    for i, start in enumerate(offsets[:-1], 1):
        end = offsets[i]
        require(start + 2 <= end <= len(data), f"bad offset {i}")
        length = struct.unpack_from(">H", data, start)[0]
        require(0 < length <= 0x43de and start + 2 + length * 2 == end,
                f"bad program size {i}")
        tag = tags[i - 1]
        require(tag >= 0xfff0 or count <= tag < size, f"bad condition {i}")
        yield i, start, tag, struct.unpack_from(f">{length}H", data, start + 2)


def preview(words, pc=0, scalars=None):
    """Follow a setup or answer path until an unknown operation or return."""
    scalars = scalars or {}
    seen = set()
    choices = {}
    fields = {}
    guards = []
    while True:
        require(pc < len(words) and pc not in seen, f"invalid or cyclic PC {pc}")
        seen.add(pc)
        op = words[pc]
        pc += 1
        # Only evaluate a complete, side-effect-free integer guard.
        # Require an explicit input for the variable. Never assume zero.
        if op == 0x440 and pc + 6 <= len(words):
            var, cmp_op, raw, branch, yes, no = words[pc:pc + 6]
            if (var in scalars and (var & 0x8000 or var >> 12 == 4)
                    and cmp_op in (0x833, 0x834) and raw >> 12 == 1 and branch == 0x404):
                rhs = (raw & 0xfff) - (0x1000 if raw & 0x800 else 0)
                less = scalars[var] < rhs
                dest = yes if less == (cmp_op == 0x833) else no
                guards.append((pc - 1, dest))
                fields["guards"] = guards
                pc = pc + 6 if dest == 0xffff else dest
                continue
        if op == 0x207:
            fields["cooldown"] = 9
            continue
        if op in (0x402, 0x203):
            require(pc < len(words), "missing operand")
            value = words[pc]
            pc += 1
            if op == 0x203:
                fields["variant"] = value
            elif value != 0xffff:
                pc = value
            continue
        start = pc - 1
        response = op & 0xfff0 == 0x220
        if op == 0x250:
            # BE32, BE16, BE32, three BE16 fields, then a string reference.
            require(pc + 8 < len(words), "short advice")
            pc += 8
        elif response:
            require(pc < len(words) and words[pc] < len(words), "bad response PC")
            target = words[pc]
            pc += 1
        elif op not in (0x201, 0x202, 0x211, 0x212, 0x213):
            return fields, choices, pc - 1, op
        require(pc < len(words), "missing string reference")
        ref = words[pc]
        if ref & 0xf000 == 0x4000:
            return fields, choices, start, op
        require(ref < len(words) and words[ref] <= 2000 and
                words[ref] <= 2 * (len(words) - ref - 1), "bad string extent")
        if op == 0x250:
            fields["advice"] = fields.get("advice", 0) + 1
        elif response:
            choices[op & 15] = target
        else:
            fields[hex(op)] = words[ref]
        pc += 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("scene", nargs="*", type=int)
    parser.add_argument("--scalar", nargs=2, action="append", default=[],
                        metavar=("VARIABLE", "VALUE"), help="test an integer guard, e.g. 0xb500 -1")
    parser.add_argument("--founding-clan", type=Path, metavar="default.Opal",
                        help="read mood and morale from the original GOG starter clan")
    args = parser.parse_args()
    scalars = {int(key, 0): int(value, 0) for key, value in args.scalar}
    if args.founding_clan:
        template = args.founding_clan.read_bytes()
        require(hashlib.sha256(template).hexdigest() ==
                "dc558d3e4b99c75f4f8301cd858789e1a98f96973cf7e30b713631199cb1c612",
                "unsupported starter snapshot")
        for key, value in zip((0xb500, 0xb600, 0xb700), struct.unpack_from(">hhh", template, 34457)):
            scalars.setdefault(key, value)
    counts = collections.Counter()
    stops = collections.Counter()
    found = set()
    for i, start, tag, words in directory(args.file.read_bytes()):
        counts["predicate" if tag < 0xfff0 else hex(tag)] += 1
        if tag != 0xffff and i not in args.scene:
            continue
        fields, choices, pc, op = preview(words, scalars=scalars)
        if tag == 0xffff:
            stops[hex(op)] += 1
        if i in args.scene:
            found.add(i)
            print(i, hex(start), hex(tag), "words", len(words), "fields", fields,
                  "response PCs", choices, "stop", pc, hex(op))
            for slot, entry in choices.items():
                outcome, _, pos, opcode = preview(words, entry, scalars)
                print("  answer", slot, outcome, "stop", pos, hex(opcode))
    require(found == set(args.scene), "scene ID out of range")
    print("Programs", sum(counts.values()), dict(counts))
    print("Random pool first stop", dict(stops))


if __name__ == "__main__":
    main()

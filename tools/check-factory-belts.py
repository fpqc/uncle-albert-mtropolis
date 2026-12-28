"""Compare the two manual belt scripts with restore on a local English Album disc."""

import argparse
from pathlib import Path
import struct


def program(data, start, expected_guid):
    kind, rev, _, size, guid = struct.unpack_from("<IHIII", data, start)
    if (kind, rev, guid) != (0x3C0, 1003, expected_guid):
        raise ValueError(f"Unexpected MiniScript at {start:x}")
    record = data[start:start + size]
    pos = 54 + struct.unpack_from("<H", record, 32)[0]
    _, length, count, locals_count, field_count = struct.unpack_from("<5I", record, pos)
    pos += 20
    end = pos + length
    code = []
    for _ in range(count):
        op, flags, width = struct.unpack_from("<HHH", record, pos)
        if width < 6 or pos + width > end:
            raise ValueError("Bad opcode size")
        code.append((op, flags, record[pos + 6:pos + width]))
        pos += width
    if pos != end:
        raise ValueError("Incorrect instruction count")

    names = []
    fields = []
    for _ in range(locals_count):
        n = record[pos + 4]
        pos += 6
        names.append(record[pos:pos + n].rstrip(b"\0"))
        pos += n
    for _ in range(field_count):
        n, = struct.unpack_from("<H", record, pos)
        pos += 2
        fields.append(record[pos:pos + n].rstrip(b"\0"))
        pos += n
    if pos != size:
        raise ValueError("Unexpected table length")
    return code[-30:], names, fields


def normalize(code, names, fields):
    # Ignore unused bytes in the tagged union and resolve local table indices.
    out = []
    for op, flags, body in code:
        if op == 0x191:
            tag, = struct.unpack_from("<H", body)
            if tag == 0x1F9:
                body = names[struct.unpack_from("<I", body, 2)[0]]
            elif tag == 0x15:
                body = struct.unpack_from("<d", body, 2)[0]
            else:
                raise ValueError("Unexpected constant")
        elif op == 0x135:
            body = fields[struct.unpack("<I", body)[0]]
        out.append((op, flags, body))
    return out


def check(data):
    code, names, fields = program(data, 0x487DA, 0x19EFE3)
    if fields != [b"etat", b"debug", b"", b"y"]:
        raise ValueError("Restore field signature changed")
    broken = normalize(code, names, fields)
    fields[2] = b"x"  # Only change the decoded names in memory.
    fixed = normalize(code, names, fields)
    if [i for i in range(len(fixed)) if fixed[i] != broken[i]] != [8, 27]:
        raise ValueError("Expected two blank writes")
    for offset, guid in [(0x70E46, 0xFB5A8), (0x71851, 0x69FE9)]:
        if normalize(*program(data, offset, guid)) != fixed:
            raise ValueError(f"Manual script {guid:x} disagrees with restore")
    print("Two blank assignments. Both 30-instruction comparisons agree with x.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("album411", type=Path)
    check(parser.parse_args().album411.read_bytes())

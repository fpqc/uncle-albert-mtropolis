"""Check the English Windows photo-limit comparison sites against local media."""

import argparse
from pathlib import Path
import struct


# Absolute record offsets and static GUIDs. Instruction ordinals are zero-based.
SEARCH = {7: 0xD5}
FULL = {2: 0xD7}
FREE = {2: 0xD4}
SHUTTER = {22: 0xD4, 58: 0xD7}
ALBUM_SHUTTER = {26: 0xD4, 62: 0xD7}
RECORDS = {
    "album411.mpl": [(0xEB29, 0xCD28E, SHUTTER), (0x272E4E, 0x132061, {20: 0xD4})],
    "album412.mpx": [
        (0x1B5E5, 0x18B7D5, ALBUM_SHUTTER), (0x2886A, 0x105A87, SEARCH),
        (0x28CCC, 0x10B190, FULL), (0x28DF3, 0x109AB1, FREE),
        (0x2A8AE, 0x2C5DE, ALBUM_SHUTTER),
    ],
    "voyage1.mpl": [(0x39950, 0x1BB184, SHUTTER)],
    "voyage2.mpx": [
        (0x1B98F, 0x106AE, SHUTTER), (0x29180, 0x105A87, SEARCH),
        (0x295E2, 0x10B190, FULL), (0x29709, 0x109AB1, FREE),
        (0x2AC46, 0x2C5DE, SHUTTER), (0x2F77BD4, 0x5264D, SHUTTER),
        (0x2F80862, 0x18417, SHUTTER), (0xDE6F9EE, 0xA0A62, SHUTTER),
    ],
    "ile_myst1.mpl": [(0x4AB3D, 0x15F16, SHUTTER), (0xDA1C78, 0x888536, SHUTTER)],
    "ile_myst2.mpx": [
        (0x1B504, 0x106AE, SHUTTER), (0x297F7, 0x105A87, SEARCH),
        (0x29C59, 0x10B190, FULL), (0x29D80, 0x109AB1, FREE),
        (0x2B40B, 0x2C5DE, SHUTTER),
    ],
}


def comparisons(record, expected_guid):
    kind, revision, _, size, guid = struct.unpack_from("<IHIII", record)
    if guid != expected_guid or size != len(record):
        raise ValueError("Unexpected GUID or record size")
    if (kind, revision) == (0x3C0, 1003):
        start = 54 + struct.unpack_from("<H", record, 32)[0]
    elif (kind, revision) == (0x2BC, 1002) and size == 295:
        start = 128  # Both fixed-size If Messenger guards in all three editions.
    else:
        raise ValueError("Unexpected modifier")
    _, length, count, references, _ = struct.unpack_from("<5I", record, start)
    pos = start + 20
    end = pos + length
    if end > size:
        raise ValueError("Instruction block exceeds record")
    names = []
    offset = end
    for _ in range(references):
        _, n, _ = struct.unpack_from("<IBB", record, offset)
        offset += 6
        if offset + n > size:
            raise ValueError("Truncated local reference")
        names.append(record[offset:offset+n])
        offset += n

    sites = {}
    previous = None
    for index in range(count):
        opcode, _, width = struct.unpack_from("<HHH", record, pos)
        if width < 6 or pos + width > end:
            raise ValueError("Invalid instruction length")
        if 0xD4 <= opcode <= 0xD7 and previous == b"nbre_max_photo\0":
            sites[index] = opcode
        previous = None
        if opcode == 0x191 and width >= 12:
            kind, ref = struct.unpack_from("<HI", record, pos + 6)
            if kind == 0x1F9:
                if ref >= len(names):
                    raise ValueError("Invalid local reference")
                previous = names[ref]
        pos += width
    if pos != end:
        raise ValueError("Instruction count disagrees with byte length")
    return sites


def check(path):
    total = 0
    with path.open("rb") as stream:
        for offset, guid, expected in RECORDS[path.name.lower()]:
            stream.seek(offset)
            data = stream.read(65536)
            size = struct.unpack_from("<I", data, 10)[0]
            found = comparisons(data[:size], guid)
            if found != expected:
                raise ValueError(f"{path.name} at {offset:x}, script {guid:x}: {found} != {expected}")
            total += len(found)
    return total


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folders", type=Path, nargs="+", help="Game directories containing MPL and MPX files")
    args = parser.parse_args()
    for folder in args.folders:
        files = [f for f in folder.iterdir() if f.name.lower() in RECORDS]
        if len(files) != 2 or len({f.stem.lower()[:-1] for f in files}) != 1:
            parser.error(f"Expected one recognized pair of segments in {folder}")
        for file in sorted(files):
            print(f"{file.name} verified {check(file)} comparisons")

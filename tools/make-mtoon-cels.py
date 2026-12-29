"""Generate two original 64x64 indexed PICT v2 data forks. Python 3, no dependencies."""
import argparse
from pathlib import Path
from struct import pack
from hashlib import sha256

SIZE = 64
RECT = pack('>hhhh', 0, 0, SIZE, SIZE)
DPI = 72 << 16
PALETTE = [(255-k,) * 3 for k in range(256)]
PALETTE[1] = (255, 0, 0)
PALETTE[2] = (0, 0, 255)


def pixel(frame, x, y):
    if x in (0, 63) or y in (0, 63):
        return 255
    if 5 <= y < 9 and (5 <= x < 9 or (frame == 2 and 12 <= x < 16)):
        return 255
    if frame == 1:
        delta = (x - 18)**2 + (y - 32)**2
        return 1 if delta <= 144 else 255 if delta <= 196 else 0
    delta = abs(x - 46) + abs(y - 32)
    return 2 if delta <= 13 else 255 if delta <= 15 else 0


def packbits(row):
    out = bytearray()
    i = 0
    while i < len(row):
        j = i + 1
        while j < len(row) and row[j] == row[i]:
            j += 1
        if j - i >= 2:
            out.extend((257 - (j - i), row[i]))
        else:
            out.extend((0, row[i]))
        i = j
    assert len(out) < 256
    return bytes([len(out)]) + out


def picture(frame):
    pict = bytearray(b'\0\0' + RECT)
    pict += pack('>HHHHHII', 0x0011, 0x02ff, 0x0c00, 0xfffe, 0, DPI, DPI)
    pict += RECT + bytes(4)
    pict += pack('>HH', 1, 10) + RECT  # clip to frame
    pict += pack('>HH', 0x98, 0x8000 | SIZE) + RECT
    pict += pack('>HHIIIHHHHIII', 0, 0, 0, DPI, DPI, 0, 8, 1, 8, 0, 0, 0)
    pict += pack('>IHH', 0x6d540001, 0, 255)
    for i, (red, green, blue) in enumerate(PALETTE):
        pict += pack('>HHHH', i, red * 257, green * 257, blue * 257)
    pict += RECT + RECT + pack('>H', 0)
    for y in range(SIZE):
        pict += packbits(bytes(pixel(frame, x, y) for x in range(SIZE)))
    if len(pict) & 1:
        pict.append(0)
    pict += pack('>H', 0x00ff)
    pict[:2] = pack('>H', len(pict))
    return bytes(512) + pict


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="New output directory for the two PICT files")
    folder = parser.parse_args().directory
    folder.mkdir(parents=True, exist_ok=False)
    for frame in (1, 2):
        target = folder / f'Cel{frame:02d}.pict'
        data = picture(frame)
        with target.open('xb') as out:
            out.write(data)
        print(target.name, len(data), sha256(data).hexdigest())

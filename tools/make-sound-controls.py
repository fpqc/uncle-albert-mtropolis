"""Generate optional sound experiments from the two authored Tree controls."""

import runpy
import struct
import tempfile
from pathlib import Path

controls = runpy.run_path(str(Path(__file__).with_name("check-cel-fixtures.py")))
ROOT = controls["ROOT"]


def derive(game, directory, event):
    old = game.name == "Tree111"
    # This also checks the complete export digest before any edits.
    mode = "inner only" if event == 228 else "outer only"
    with tempfile.TemporaryDirectory(dir=directory) as tmp:
        folder, _ = controls["tree_copy"](game, Path(tmp), mode)
        segment = next(folder.glob("Tree*"))
        data = bytearray(segment.read_bytes())
        boot = (folder / "mtropolis_boot_win.txt").read_bytes()

    def write(pos, fmt, *values):
        struct.pack_into("<" + fmt, data, pos, *values)

    # Exchange the 68-byte animation for a 70-byte graphic at the same
    # location. The 59-byte child becomes a 57-byte sound, keeping the
    # following script, assets and all stream lengths in place.
    before = 0x9F1 if old else 0x2DF2
    child = 0xEA1 if old else 0x32AE
    trigger = data.index(struct.pack("<I", 804), before)
    write(trigger, "I", 301)
    graphic = before - 68
    data[graphic + 28:graphic + 36] = data[graphic + 36:graphic + 44]
    write(graphic, "IH", 8, 1)
    write(graphic + 10, "I", 70)
    write(graphic + 18, "H", 18)
    data[graphic + 44:child + 59] = (
        bytes(8) + b"Click here now!!!\0" + data[before:child + 57]
    )
    write(child + 2, "IH", 10, 3)
    write(child + 12, "I", 57)
    flags = 0 if event == 202 else 0x80000000
    # Preserve the editor's layer word at sound offset +28. A zero
    # here can allow playback while suppressing the listener in Windows.
    write(child + 20, "HIIHHHHhI8x7s", 7, 0x2000, flags, 4, 0, 50, 50, 0, 2, b"BlockB")
    write(0xF03 if old else 0x3314, "I", event)

    # Replace asset 2, move the text definition directly after its new
    # 94-byte header, and fill the remaining data chunk with a test pulse.
    entry = data.index(b"Solo11") - 12
    pos = struct.unpack_from("<I", data, entry)[0]
    text = struct.unpack_from("<I", data, entry + 31)[0]
    if data[pos] != 15 or text != pos + 204 or data[text] != 31:
        raise ValueError("Unexpected media layout")
    write(entry + 4, "II", 0x54, 0x810000)
    samples = len(data) - pos - 208
    write(pos, "IHII4xI20xHB3xBB4s18xH2x10xII", 17, 2, 0x100004B, samples + 94,
          2, 11025, 8, 0, 1, bytes([0, 0, 0, 4]), 11025, pos + 208, samples)
    write(entry + 31, "I", pos + 94)
    data[pos + 94:pos + 194] = data[text:text + 100]
    write(pos + 194, "IHII", 65535, 0, 0, samples + 14)
    data[pos + 208:] = (bytes([120] * 22 + [136] * 22) * (samples // 44 + 1))[:samples]
    (directory / segment.name).write_bytes(data)
    (directory / "mtropolis_boot_win.txt").write_bytes(boot)


if __name__ == "__main__":
    private = ROOT / ".private"
    private.mkdir(exist_ok=True)
    out = Path(tempfile.mkdtemp(prefix="sound-", dir=private))
    for title in ("Tree111", "Tree20"):
        for event in (228, 2002, 202, 201, 102):
            dest = out / f"{title}-{event}"
            dest.mkdir()
            derive(controls["FIXTURES"] / title, dest, event)
    print(out)

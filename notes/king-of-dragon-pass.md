# King of Dragon Pass on mTropolis 2

The English Windows GOG **original** reaches clan creation. The simulation is missing. Play and Tutorial both lead to an empty stockade with year 0000. Do not use this build for a campaign or open existing saves.

## Build and play

Use the [Windows build instructions](../memories.md#build-the-windows-x64-player) at the repository pin. Select `all` or `kodp` as the third argument to tools/build-windows-preview.sh. Apply [the detector](../patches/dev/kodp-win-en-detector.patch) separately if building manually. The existing Mtplay95.exe CD entry remains unsupported.

Use your own kodp_original_installer.zip and install or extract setup_kodp_2.0.0.12.exe into a private directory. Point ScummVM at the directory with KoDP.exe, opal.mfx, KODP5182.mxx and KODP5183.mxx together. Keep MPLUGINS intact alongside default.Opal, default.Opal.txt, map.opm, OErasmus.fon and scenes.dat. The original executables identify the package. ScummVM does not run Opal.r32. Use a fresh empty save directory.

```bat
scummvm.exe --path="Y:\games\KoDP" --savepath="Y:\games\empty-saves" --language=en --platform=windows --no-fullscreen --gfx-mode=surfacesdl mtropolis:kingofdragonpass
```

The detector lists all four 5,000-byte MD5 prefixes and lengths. KoDP.exe is 1,086,976 bytes, prefix 7fdb249c9773a4d94e52439b2864aed6. The project segments match the CD row by these tests only.

## From bytes to screen

Absolute offsets below are hexadecimal in opal.mfx unless specified. Reproduce with [script and data](../patches/engine/02-script-and-data.patch), [elements](../patches/engine/06-elements-and-rendering.patch) and [assets and Opal](../patches/engine/10-opal.patch).

* File signature 08 00 a5 a5 55 aa 00 00 00 02. In the Windows stream, CursorMod at 0xe0839 has type 0xffffffff, revision 2001, size 128, GUID 6c96d5. The 52-byte prefix gains four bytes before 40 name bytes and a repeated little-endian kit revision before 30 payload bytes. Check both revisions before dispatch. Also encountered ObjRefP 3, ListMod 5, Drag at 0xfb7a8, compound gMythList at 0x1727a1 with four additional bytes after the child count, and a counted string without a terminal NUL at 0x172876 (gClanName, 698011).
* Title asset 7 at 0x510b25 points to 0x5a6fa4. The 155 by 39 Windows mToon has big-endian RLE format word 0x81000002 and 16-bit little-endian pixels. Keep the existing depth checks after masking the flag. At 0x1ea592f the indexed stream at 0x1fd6067 uses 0x81000001 with a 1024-byte BGRx palette in codec data. Image 0x1ea9e8a has 244 by 68 pixels at 0x200de09 and a trailing palette. Apply local colors when activating or changing an asset.
* projectInit 69a1fc at 0x1975b6 reads clan.name[1..12]. Opal supplies alternating upper/lower alphabet codes starting at 1, with 53 for a blank. During setup the preview takes its initial name from the project's gClanName variable. Reading native default.Opal state is still pending.
* The 2.0 Quick Reference pp. 15-16 lists the string functions. The project calls them through MiniScript opcode 1002 with two 32-bit operands for attribute table index and argument count. Opcode 312 separates arguments without popping. In 6a0a4a at 0x1e9aba1, instruction 599 calls StringLength(text) with name index 2. In checkKeyEntry 6a3b43 at 0x1e9f7b3, instructions 90 and 92 separate arguments before instruction 93 calls FindStringRange(needle, text, true). It returns one-based inclusive bounds or 0 to 0. The optional case flag defaults to insensitive. Negative occurrence counts search from the end by counting nonoverlapping matches.
* Play 6a616a at 0x1ea4caa uses DeleteString(indexOrRange, text) to remove the cursor. Treat its result as a string despite the Float label in the reference. The script updates clan.name and gClanName. A generic Modifier name write renamed the modifier itself. Giving ClanServer its own string property carried six typed letters through to the stockade banner. Negative indices, invalid ranges, optional search arguments and non-Western input need editor comparison. Length here counts bytes.

## Native boundary

Ghidra, Windows x86 LE32 MPLUGINS/Opal.r32, 1,937,408 bytes, SHA-256 93bec3f66ab572d8f8525ee2548397f5ce6ae36aea28694cf80cba3d120e57ec. Image base 0x10000000, entry RVA 0x9e730. All addresses below are hex RVAs. These are static associations checked against ScummVM project traffic. Retail execution parity is untested.

| Record and offset | Dispatch | Scope |
| --- | --- | --- |
| GameServer 86b7b5 at 170a5c | 554b0, read 55a7f, write 5697f | prefs defaults 0 and 3 for the first two. Store answer[1..10] locally. Native setters have distinct effects still missing. |
| ClanServer 86eb56 at 170ab2 | 49420, read 4999a, write 4c821 | Name read, write and indexed access. Compare alphabet conversion at ec20. |
| EnviroServer 170b08 | 50cc0 | windows flag |
| SceneServer 170b4f and PersonServer 170bfe | 90a20 and 7a210 | Load only |
| KODP5182.mxx MapFunks 152c991 and TransMod 5b303 | 582d0 and 93290 | Load only |

bootProject registers this kit only for the Windows boot ID. Check tagged event pairs where present. Mercury DoubleClick, Repeater and Counter accept observed sizes only. Event effects remain absent. HotText revision 4 at KODP5182.mxx 0x2a0d141 remains unverified.

## Reproduction and next test

1. Instrumented input replay at 640 by 480 used New Game (74,379), Skip All (530,462), Backspace eight times, six letters and Play (566,464). Observed 86c10e, 69d884, 6a2d39 and 6d0c0d. Separate trials exercised the questionnaire and options. Tutorial (60,458) also opens tula. Proceed reaches a Sacred Time screen without usable game state.
2. Both 6a616a and 6cc0a7 report a failed write to initialize. Follow GameServer.initialize = 0 into 5fd97 and compare with 558b4 references to map.opm and scenes.dat. Trace one default clan from retail initialization to first year, population and resources. Compare one changed answer. Identify when Opal consumes default.Opal and runs scene logic before implementing persistence. A successful assignment alone cannot supply that state.
3. A clean, uninstrumented Windows build ran seven isolated 60-second dummy video/audio startup tests. Observed King title 86c10e, Album 1a3d71, Voyage 41044f, Island 73ba7, World Broke ef43, Fairy Tale 3565d and Architecture 4ffad. These check startup only. The deeper input checks used the diagnostic build.

# King of Dragon Pass on mTropolis 2

The English Windows GOG **original** now plays a [limited first season](#first-season) from the supplied default clan. The population, livestock, food, magic and calendar respond to ordinary input. Named people, encounters and campaign saves are missing. Keep retail saves separate. Other screens can show sample data or fail.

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
* projectInit 69a1fc at 0x1975b6 reads clan.name[1..12]. Opal supplies alternating upper/lower alphabet codes starting at 1, with 53 for a blank. The first preview used gClanName as a shortcut. The player now reads the actual founding name in default.Opal.
* The 2.0 Quick Reference pp. 15-16 lists the string functions. The project calls them through MiniScript opcode 1002 with two 32-bit operands for attribute table index and argument count. Opcode 312 separates arguments without popping. In 6a0a4a at 0x1e9aba1, instruction 599 calls StringLength(text) with name index 2. In checkKeyEntry 6a3b43 at 0x1e9f7b3, instructions 90 and 92 separate arguments before instruction 93 calls FindStringRange(needle, text, true). It returns one-based inclusive bounds or 0 to 0. The optional case flag defaults to insensitive. Negative occurrence counts search from the end by counting nonoverlapping matches.
* Play 6a616a at 0x1ea4caa uses DeleteString(indexOrRange, text) to remove the cursor. Treat its result as a string despite the Float label in the reference. The script updates clan.name and gClanName. A generic Modifier name write renamed the modifier itself. Giving ClanServer its own string property carried six typed letters through to the stockade banner. Negative indices, invalid ranges, optional search arguments and non-Western input need editor comparison. Length here counts bytes.

## Native boundary

Ghidra, Windows x86 LE32 MPLUGINS/Opal.r32, 1,937,408 bytes, SHA-256 93bec3f66ab572d8f8525ee2548397f5ce6ae36aea28694cf80cba3d120e57ec. Image base 0x10000000, entry RVA 0x9e730. All addresses below are hex RVAs. These are static associations checked against ScummVM project traffic. Retail execution parity is untested.

| Record and offset | Dispatch | Scope |
| --- | --- | --- |
| GameServer 86b7b5 at 170a5c | 554b0, read 55a7f, write 5697f | Session preferences start at 0 and 3. The kit retains ten answers and applies a subset at initialization. |
| ClanServer 86eb56 at 170ab2 | 49420, read 4999a, write 4c821 | Name read, write and indexed access. Compare alphabet conversion at ec20. |
| EnviroServer 170b08 | 50cc0 | windows and macintosh flags |
| SceneServer 170b4f and PersonServer 170bfe | 90a20 and 7a210 | Numeric OSL reads and ignored diagnostic output on the scene server. Person server loads only. |
| KODP5182.mxx MapFunks 152c991 and TransMod 5b303 | 582d0 and 93290 | Load only |

bootProject registers this kit only for the Windows boot ID. Check tagged event pairs where present. Mercury DoubleClick, Repeater and Counter accept observed sizes only. Event effects remain absent. HotText revision 4 now loads for the spiral controls. See below.

## Initial boot investigation before campaign support

1. Instrumented input replay at 640 by 480 used New Game (74,379), Skip All (530,462), Backspace eight times, six letters and Play (566,464). Observed 86c10e, 69d884, 6a2d39 and 6d0c0d. Separate trials exercised the questionnaire and options. Tutorial (60,458) also opens tula. Proceed reaches a Sacred Time screen without usable game state.
2. Both 6a616a and 6cc0a7 report a failed write to initialize. Follow GameServer.initialize = 0 into 5fd97 and compare with 558b4 references to map.opm and scenes.dat. Trace one default clan from retail initialization to first year, population and resources. Compare one changed answer. Identify when Opal consumes default.Opal and runs scene logic before implementing persistence. A successful assignment alone cannot supply that state.
3. A clean, uninstrumented Windows build ran seven isolated 60-second dummy video/audio startup tests. Observed King title 86c10e, Album 1a3d71, Voyage 41044f, Island 73ba7, World Broke ef43, Fairy Tale 3565d and Architecture 4ffad. These check startup only. The deeper input checks used the diagnostic build.

## First season

Use the original GOG files above. Keep default.Opal and MPLUGINS/Opal.r32 intact. The preview checks the full files before using offsets. The kit reads the plug-in as data and uses no Windows executable code from it. The recap uses the last year in default.Opal.txt. All progress is in memory.

### Repeat the input test

1. New Game, Skip All, Play. The stockade shows homes and the 1329 Sacred Time banner. Choose Proceed. Check the forecast, reputation indicator and seven reserve points.
2. Select Crops and Herds once each. Proceed. Check **Sea 1330** and five points left. The Population screen must total 769 from 415 farmers, 300 children, 10 weaponthanes, 26 nobles, 10 crafters, eight hunters and zero thralls. The seven empty seats reflect the template before person generation. Do not count the artwork in Reorganize as a generated council.
3. Choose the far left Food icon. Check 750 cattle, 1,462 sheep, 50 horses, 1,894 pigs, 2,000 food and estimates of 167 from herds, 812 harvest and 16 hunting. In a separate run drag the lower edge of the wheat thumb from (424,195) to (451,195) then cropland from (218,175) to (200,175). At 70/15/15 and 62 cropland, 98 pastures, 80 wildlands the harvest became 475. Opening the spiral and closing with X preserved it. The horizontal line itself catches higher clicks.
4. With the original mix choose Slaughter, drag the cattle slider from (344,154) to (354,154), then click the panel's Slaughter. With 112 selected this gives 638 cattle, 2,112 food, herd estimate 157 and still Sea. Repeat the same gesture for 95. Check **Fire 1330**, 543 cattle, 2,207 food and herd estimate 150. These are observed script transactions. Ordinary consumption, random events and other clans have not run. The calendar alone does not demonstrate a full annual simulation.

### What the original does

Static evidence uses the Opal.r32 Ghidra image identified above. RVAs are hexadecimal. Snapshot byte offsets below are **decimal** for the 76,344-byte default.Opal, SHA-256 dc558d3e4b99c75f4f8301cd858789e1a98f96973cf7e30b713631199cb1c612. These observations come from the files and ScummVM traces. No retail playthrough was used to verify parity here.

- Loader 62034 checks the Opal signature and version. At 18, big-endian tick 14629 gives 1329 remainder 10. Year is tick divided by 11 (272e0), season is one plus half the remainder rounded down (272c0), first turn uses the low bit of remainder plus one (37500). The five regular seasons have two ticks each, Sacred Time has one. Harvest quality follows at 20.
- 66d04 reads 1,411 OSL entries starting just after the count at 22. 539b6 reads a 32-bit whole part, 16-bit fraction, sign byte and counted string. The numeric path 535e6 adjusts negative fractional values. The stream cursor reaches 12863. OSL index 129 gates expedition mode in script 52c05. Only numeric reads are implemented.
- 07138, 85eeb and 06bba load the clan. The player record begins at 34257. Cattle starts at 34263, fifteen child cohorts at 34273. Four-count groups at 34309, 34323, 34347, 34355, 34473 and 34879 represent crafters, farmers, warriors, hunters, nobles and thralls. See 424e1 and 0ec80 for aggregation. 34331 holds food, fortifications and goods. The counted name at 34463 precedes the nobles. Power at 34505 starts at seven. Ring slots at 34526 are signed shorts, all -1. Starting deity masks and spell flags determine some temple and yield bonuses.
- The current implementation in [plugin/opal.cpp](../patches/engine/10-opal.patch) shares one Campaign per kit. It uses this checksum-specific snapshot instead of trying to parse arbitrary saves. GameServer.initialize accepts the normal mode. Answers 3, 4 and 7 update numeric variables and answer 5 sets clan disposition (886ca). The other answers are retained without their full effects. The founding stockade is partial. 486ee resolves row times 100 plus column via 493f0. 45980 and the split blocks around 46510 distribute households using 37 plots from data RVA db3d8. Field borders, changing density and later construction remain open.
- In KODP5182.mxx, 6f8a56 at 0xe171dc writes powerpoints and stmagic. 6f6612 at 0xe18101 commits the date. 38410 also uses council bonuses absent here. 72d871 at 0x1495e04 performs all four herd subtractions and the food addition itself. It sends advancing (5f6e6), which prepares events without incrementing time. The preview accepts that notification but generates no events. With the queue empty, nextscene is zero and scenetype is **-1**. Returning zero for both sent 6cc0a7 at 0x477b1 to the wrong branch. The separate advanceturn setter (5f413) increments the clock.
- Projections 35462, 356aa and 35804 use x87 arithmetic. Cross-check the floating constants in the instructions because the decompiler omits operands around conversions. The starting model weights barley and wheat at 7.2, rye at 5.6, accounts for labor, existing blessings and allocated magic, and assumes unit land quality. It truncates herd production and rounds harvest and hunting. Ordinary crop sliders write back to the kit. Treasure, advisor and later omen modifiers are outstanding.
- Script 6ca3df at 0x5e284 writes a number straight into a text label. 7305c9 at 0x149a415 does the same with a floating zero. The [shared text setter](../patches/engine/06-elements-and-rendering.patch) formats both for version 2 projects. Script ac84f8 writes wm.clearReturnList before requesting advice. The [World Manager](../patches/engine/01-runtime.patch) clears return history on true. Precise false-write semantics are inferred. Platform buffer hints are ignored by ScummVM.
- Spiral controls previously stopped at gameCredits with an unknown HotText modifier. All 59 revision-four records scanned in KODP5182.mxx fit two tagged events, tagged text, a boolean, counted font IDs and strings, eight colors, 32-byte spans with optional tag-109 paths, and a 96-byte trailer. First example at 0x2a0d141, GUID 7458ce. The loader validates this shape. Credits text, links and other kit behavior remain missing.

### Next investigation

The missing advisor generator is distinct from loading population counts. 5fd97 calls 888a5, which clears the people vector and calls 83470. In normal mode this resets the seven ring IDs and creates 24 minus twice OSL variable 170 regular candidates through 8299a and 7ba70. Follow skill changes at 7c615 and the extra person at 7b8bd. Compare candidate count, jobs, skills, portrait IDs, chief and distinct deities in a retail run before wiring PersonServer. Script 8fddc0 at opal.mfx 0xe180c reads ringmember and then picturem. ClanServer.initialize calls advice selection at fca0. It is separate from GameServer.initialize. Reorganize still lacks sortorder.

Follow this with encounter queue processing and scenes.dat, then consumption and seasonal effects. Recruitment needs SceneServer.getlist. The world map still lacks overlays and the remaining management screens need verification. Do not enable saves until the simulation can round-trip a complete state.

The production build passed fresh-profile startup checks for all seven titles with dummy audio and video over 65 seconds. The replay above used a separate diagnostic executable. The engine series reproduces 38 files at digest b2bdec57fed59234a7304ee96b0e5b5eb2aa519a364ed4679f09477083977474.

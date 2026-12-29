# Small projects from the original editors

[Why count animation events?](idle-and-owners.md#the-bedroom-buttons) · [Open tests](../CHECKLIST.md) · [Diary](dev-diary.md)

See [Tree](removing-elements.md) for simultaneous removal of a container and its contents. See [Now and Plus](kill-callbacks.md) for sends inside Kill and [the earlier controls](queued-kill.md) for posts waiting before deletion. See [renames and moves](remembering-a-variable.md) for four new controls. See [variable relays](message-relays.md) for the earlier pair. See [sending now and later](sending-messages.md) for four projects comparing message order and Get Position. See [two Set assignments and arithmetic](reading-set.md) for three earlier projects. See [Set and the four palette projects](set-and-masks.md) for destination binding, redraws and clickable matte pixels. See [the next six controls](labels-and-numbers.md) for a bounded log, an equal subrange, both game mode spellings, numeric conversion and a styled empty field.

## Results on 906

[Downloadable controls and run instructions](../fixtures/cel-events/README.md) · [Automated test](../tools/check-cel-fixtures.py) · [Engine register](implementation-api.md)

These are four independently authored Windows exports and the corresponding Mac sources. The clean player can run the folders directly. In `boot.cpp`, an explicit Windows boot script naming the main segment can omit the original executable. With no EXE, skip player resource and cursor discovery. Plug-in selection stays explicit. Ordinary game detection is unchanged.

| Export | Windows 95 kit player | ScummVM 906p, short sample of First / Last listeners | Visible result on both |
|---|---|---:|---|
| Log111 | First once | 1 / 0 | Red disc, LogF |
| PairLog1 | alternating | 7 / 6 | Disc and diamond, LogFLFL… |
| CelLog | alternating | 51 / 51 | Red disc, LogFLFL… |
| CelOnce | one pair | 1 / 1 | Red disc, LogFL |

Counts are sample lengths. The test compares the sequence and whether it repeats. All four ran without script errors. Images were checked separately. In Log111, CelLog and CelOnce the 64 × 64 cel matched the PCem capture after aligning the rectangles (offsets 0,−2 for 1.1 and +1,+1 for 2.0) and ignoring the two low bits per color channel for the 6-bit display DAC. Text was readable with the expected letters. Fallback font metrics and rasterization still differ. No exact text pixel match is claimed.

### What changed

1. **Play and the media clock.** Ghidra, Windows x86 `TDTWB.EXE` SHA-256 `c5d694b8f1f187db256235623d522fecdf37ba669de519c3585f96f4afea7f91`, RVA `0x5dbb0`, compares endpoints at +0x140 and +0x144 before advancing time. [Earlier trace](idle-and-owners.md#the-idle-loop). Log111 under MTPLAY95 confirmed one First on entry. In `elements.cpp`, `MToonElement::playMedia` now skips clock work for equal endpoints on Windows before 2.0. Play can still send 804. The separate Windows 2.0 poll path keeps 804 then 805 even on one cel. The automated source test includes an equal range within a longer animation. A native title with this selection is still worth checking.
2. **Writing append.** Ghidra, Windows x86 `Maisy.exe` SHA-256 `a72b353d62932da2f273c495c6df4fc7bb5fdb1de035984bd446951fe218c5b0`. The code span at file offset 0x400, length 0xbc800, matches MTPLAY32 byte for byte (SHA-256 `a4bb27c627e0716128b9f5d94df34b3b261e1699a390f1258fb88dba9c1f175d`). RVA 0x463f0 registers append (0x66, 2). Setter 0x46aa0 compares at 0x46d9f. It shares conversion 0x57fe0 with replacement, uses 0x49bb0 in place of 0x49b00, then refreshes via virtual slot +0x318 on success. CelOnce demonstrates two successive string writes. The 1.1 editor rejected this at runtime. `TextLabelElement::writeRefAttribute` exposes `scriptAppend` from 2.0. `scriptWriteText` shares conversion and invalidation with text replacement and retains existing formatting spans on append. Numeric conversion, new characters’ style inheritance and maximum length still need native edge tests.
3. **Seeing what ran.** An intermediate trace already held LogFL in memory while the page looked black. In `runtime.cpp`, `Runtime::runFrame` selects the initial color table in asset 1 for indexed Windows 2.0 as well as 1.x. The four titles in table order have a revision 0 color table of size 0x428 at absolute offsets 0x28d, 0x2a9, 0x2659 and 0x265a. In `elements.cpp`, `TextLabelElement::render` paints the background of plain Windows fields with default ink before drawing the glyphs. Bitmap labels and explicit transparent ink keep their existing treatment.

### The broken second picture

Two111 crashed twice in the original player. Its Readout f728 at 0x9dd refers to text ID 3 at +46. IDs 2 and 3 have stale stream 1 offsets 0x95e and 0x9e4. ScummVM warned and started with empty text. The listeners could still add FL.

In the 1.1 editor, make a separate copy of Log11, relink Pair11, remove unused assets and build a fresh title. PairLog1.MPL (4,253 bytes, SHA-256 `165c963030857fabfd8f198be4fedbbb19b82471d0f269ca510dc088d5621179`) has stream 4 element a8f9 at 0x831, First c35f at 0x875, Last f090 at 0x928 and Readout f728 at 0x9da. ID 2 is deleted, ID 3 resolves at 0xb20 and animation ID 4 at 0xa1c. The final 1,288 compressed picture bytes match Two111 exactly. Both pictures and the growing log appeared on Windows 95. This favors a catalog problem. The precise fault in the original player remains unknown. Only the working rebuild is distributed.

The test creates two temporary copies of PairLog1. It changes one little-endian ID to 2 in each. At 0x9da + 46 this removes the initial text. Expect a warning and repeating FL without the literal Log. At 0x831 + 52 this removes the animation. 905p exited with 0xc0000005. `Project::getAssetNameByID` checked the index but dereferenced an empty slot. On 906 an absent entry yields an empty name. Missing frame data is guarded in `MToonElement`, including range writes and collision tests. Expect a warning, an empty picture and LogF in scene bec5. The two copies are disposable and only ever use our own artwork. The automated checks cover warnings, liveness, listeners and script errors. The visible strings above come from diagnostic captures.

### Regression evidence

The gameplay runs used existing saves or replay input and diagnostic builds. They cover the changed paths. No complete game replay was attempted in this pass.

- **Alberts, 904p** with the clock, text and palette changes. All 15 cold restores reached the expected pages and passed ordered page and release checks. Across the samples First posts fell from 510 to 384, with zero listeners in either run. Last posts were 255 and 252. All 37 consumptions matched per handler and save. The same missing sound and script warnings remained. In matched five-second windows Album’s Dragon delivery rond_mt (1a2baf) and Spiderweb toile_mt (1a057c) each fell from 68 First posts to one at Play. **905p** added the standalone boot and media guards. Asteroids, Cairo and Gallery C repeated with the same 3, 1 and 19 Last listener calls.
- **World Broke, 905p**, original data at normal speed with audio muted. Both IronWorks combinations, Red Door and the Hall of Records passed over 78 replay inputs. On the return ride Red Door 11f59 posted 222, 804, 802, 805, 801, 223 to itself. Hall reached 137ab. The four IronWorks First listeners still fired 5, 3, 13 and 5 times at 1d3c60, 1c3fb3, 1d6e44 and 1c8155. Sound dispatch was observed. No new warning strings.
- **Maisy, 905p**, Train level 1, seed 42. All five animals and the return to the foyer passed with 14 Last events at 1197b1.
- **906** adds the empty-slot name check to 905. All eight engine checks and six standalone cases passed. The clean Windows executable (SHA-256 `c4a5d5f84e9ebc672ae690501f2cd7219e94614fbfcf439607df744630bf44f0`) passed fresh launches for all eight games. Seven local previews switched to 906 with 889 retained. The ten patches applied to the pin with engine digest `53127d3b6e6d9cd6f927ad79575dc68e10202e2f164026b37f3a6cfed7126bf2`.

## Lab

Use a disposable, offline PowerPC guest. Keep the Mac system, both authoring kits, registration information, disk images, players and traces outside Git. The reviewed [source projects and Windows segments](../fixtures/cel-events/README.md) use only our own artwork and scripts. The [PICT generator](../tools/make-mtoon-cels.py) recreates both input images.

The December 28 run used QEMU 9.2.0 for Windows (2024-12-20), OpenBIOS, Apple Mac OS 9.2.1 and a single 1 GiB raw startup disk. Use a fresh image for Drive Setup. Never point the guest at a physical disk. The relevant [PowerMac](https://www.qemu.org/docs/master/system/ppc/powermac.html) configuration was

```text
-machine mac99,via=pmu -cpu G4 -smp 1 -m 128
-accel tcg,thread=single,tb-size=32 -g 800x600x32
-nic none -audiodev none,id=mute
```

Use IDE index 0 for the disk, 2 for the system CD and 3 for the read-only exchange CD. Boot with `-boot d` for installation. Initialize only the empty disk, install, shut down and boot the disk with `-boot c`. The local headless harness uses QMP screenshots and sends mouse and keyboard input. The Mac pointer accelerates. Checking the QuickDraw mouse position at guest virtual 0x830 (two big-endian shorts, vertical then horizontal) helped with menu drags. A physical memory read at the same address did not track the cursor.

Copy each complete **Power Macintosh** folder to the writable volume. Preserve both forks, file type and creator. Keep the two versions in separate folders even though the applications share a name and Finder signature. Open a project from the intended editor. The bare application file on a Windows filesystem loses important context.

| Source on authoring disc | Companions | Editor data / resource fork lengths | SHA-256 prefixes in the same order |
|---|---|---:|---|
| 1.1, mTropolis Editor/Player → Power Macintosh → mTropolis | Resource | 1,807,587 / 289,965 | `18963c8da2eb3e56` / `cb625cff8d17f199` |
| 2.0, mTropolis Editor & Player → Power Macintosh → mTropolis | mPlugIns | 2,185,230 / 409,454 | `38c2b8f8eb10ded2` / `abb91502c9dea808` |

Both are `APPL` / `MfMf`. The slash in the 1.1 folder name is literal. Hash the original forks before the guest personalizes the local copy.

## Build the cel pair

```powershell
python -B tools/make-mtoon-cels.py .private/my-cels
```

Use a new output directory. Transfer both files as data forks with Macintosh type `PICT`. The fixtures use indexed 8-bit QuickDraw PICT v2 with the same 64 × 64 bounds and palette. A marker in the upper left distinguishes frames even in monochrome.

| Guest name | Picture | Bytes | SHA-256 prefix |
|---|---|---:|---|
| Cel01 | left red disc, one square | 3,360 | `277700a6b0ace83e` |
| Cel02 | right blue diamond, two squares | 3,392 | `19330bf82cfd35a9` |

1. In 1.1 choose **File → New → mToon** in the empty project.
2. Choose **mToon → Import → File** and open Cel01. Confirm cel 1 shows the disc. Save as **Solo11** on a writable volume.
3. Import Cel02 in the same window. Confirm cel 2 shows the diamond. Immediately use **Save As** for **Pair11**. Keep Solo11 unchanged.
4. Keep the fixed image rectangle. Automatic trimming would introduce a change in position as well as time.

Both imports and the change of cel number were visible in the 1.1 editor. Recreating the data forks from the public script matched the guest inputs byte for byte. These input files are safe to regenerate. The saved mToons are included with the source projects.

The guest shut down normally before the host read its HFS Plus catalog. The two files are `Toon` / `MfMf`, both with empty resource forks. These are standalone animation files. Their fields line up with the inner header read by `Data::MToonAsset::load` in `engines/mtropolis/data.cpp`.

| File | Data bytes | SHA-256 prefix | Header value at 0x0a | Cel count at 0x1a |
|---|---:|---|---:|---:|
| Solo11 | 4,289 | `223086606c920f8e` | 122 | 1 |
| Pair11 | 8,484 | `5facc2454d44b05e` | 180 | 2 |

Offsets start at data fork byte zero. Both begin with four zero bytes, ASCII Toon at 4, big-endian version 4 at 8 and a 64 × 64 rectangle at 0x12. The 32-bit quantity at 0x0a increases by 58. Two samples alone do not prove that it always measures a table.

## A visible First and Last log

In a new project, use the first scene. Draw a Graphic rectangle, select it, press Command-L and link Solo11. In Element Info use 15 fps, Loop on, Paused off, Back & Forth off where available, Maintain rate off. Put a Text element alongside it, type `Log` and name the element `Readout`. Open Structure with Command-2 and the Logic palette with Command-Option-1. Drag the small scroll icon twice **onto the animation**, not the scene. Double-click each modifier icon to edit it.

| Modifier | Execute When → Play Control | 1.1 script | 2.0 script |
|---|---|---|---|
| First | At First Cel | `set scene.Readout.text to scene.Readout.text & "F"` | `set scene.Readout.append to "F"` |
| Last | At Last Cel | `set scene.Readout.text to scene.Readout.text & "L"` | `set scene.Readout.append to "L"` |

Save, preview briefly with Command-T, then press Command-T again to return. The string grows without a cap in these short tests. Stop promptly. Check Message Log even if the screen is still. In 1.1 the editor accepted the 2.0 syntax at edit time and reported `First: Can't set append of Readout` at runtime. The unchanged word Log would have hidden a real event. The .text version above is the replacement that ran.

Change **one variable per pair**. In 1.1 use Command-L to relink the same element to Pair11. In 2.0 clear Loop on Solo11. Use Save As for each variation. Record which picture is shown and the prefix of the text. Build each version separately. See 1.1 Reference §§2.24–27, 7.73–74 and 14.260–72 and 2.0 Reference §§1.6–9, 9.4–5, 13.14–17 and 14.20.

### What is in the exports

One segment, four streams, both listeners in scene stream 4, absolute file offsets in hexadecimal. Each pair retains the listener GUIDs. The 1.1 modifiers have revision 1003 and nine instructions apiece, the 2.0 modifiers revision 2003 and five. Events are (804,0) and (805,0) in that order. The files below are local reproductions. Reauthoring can change GUIDs and offsets.

| Windows title | Bytes | SHA-256 prefix | First GUID @ offset | Last GUID @ offset |
|---|---:|---|---|---|
| Log111.MPL | 3,509 | `9bced159ef894c63` | c35f @ 859 | f090 @ 90c |
| Two111.MPL | 4,153 | `44d8078c8b932e55` | c35f @ 878 | f090 @ 92b |
| CelLog.mfw | 12,634 | `aa7529198d07cfa5` | 77d9 @ 2c3a | 8924 @ 2ccf |
| CelOnce.mfw | 12,635 | `e8765698afd61d2f` | 77d9 @ 2c3b | 8924 @ 2cd0 |

### Player comparison

The original Mac editors used Command-T. Windows used the kit players in a 64 MiB PCem v16 Windows 95 guest at 640 × 480 × 8. A startup helper opened one player directory at a time and ended each process after about eight guest seconds. These are **assisted control runs**. No script events were injected. Counts on the right are actual listener consumptions during short diagnostic samples. Compare order and recurrence, not clock speed.

| Title | Mac preview | Original Windows | ScummVM 889 diagnostic |
|---|---|---|---|
| Log111, Solo11 looping, 1.1 | F once, also with Maintain rate on | F once | F repeated, 14 First and zero Last |
| Two111, Pair11 looping, 1.1 | FL repeated, disc and diamond | MTPLAY95 illegal operation, also on a separate fresh boot | FL repeated, 7 pairs |
| CelLog, Solo11 looping, 2.0 | FL repeated | FL repeated | 53 pairs delivered, 106 failed writes |
| CelOnce, Solo11 loop off, 2.0 | FL once | FL once | 1 pair delivered, 2 failed writes, then Pause |

The text starts with Log. F and L are the suffixes. The first Windows run left an error dialog below the readout in the two later controls. The readouts remained legible. A second boot launched Two111 first and still failed. See the [fresh build](#the-broken-second-picture) for the successful Windows comparison.

Kit executables, SHA-256

- MTPLAY95.EXE, Windows 95/NT, `fd7acfff76503a2d4620de5ac2fbe3242b5b88025234d59bc7e092921d8504f3`
- MTPLAY32.EXE, Win32, `ae979e657d73c6885d4bcb26abe00b11011d4706885af333350f43da52a01792`

For ScummVM 889 put a single Windows title, matching player EXE and companion directory in an isolated folder. Add a plain `mtropolis_boot_win.txt` containing `addPlugIn(kPlugInStandard);`. Use `--path=<folder> --platform=windows mtropolis:mtropolis`. No game detector change. The first automated Log111 capture targeted startup scene 0 too early and timed out. Waiting for scene bec5 fixed capture. The 2.0 scene is 22ab. The diagnostic used SDL dummy video and audio, isolated profiles and the existing frame and script trace.

**Rendering on 889 failed.** The 1.1 screenshots show the disc without the readout. Two111 logged a missing text asset 3. The 2.0 captures contain only the pointer against black. CelOnce stayed black even with both boot depths forced to 8. None of the four ScummVM screenshots establishes correct text rendering.

### Original element records

`engines/mtropolis/data.cpp`, `MToonElement::load`. Stream 4 contains element a8f9, revision 2 at 0x815 and 0x834, then 3881, revision 3 at 0x2bf6 and 0x2bf7 respectively in table order. All have rate 1500000 at record +56. Animation flags at +26 are 0x2a000000 for all three looping controls and 0x22000000 for CelOnce. Asset IDs at +52 are 2, 4, 2, 2.

## Separate the questions

- **Play versus the clock.** Keep Play dispatch, First Cel (804), Last Cel (805), pause and scene entry as separate observations. Test Solo11, Pair11 at its full range and Pair11 at an equal-endpoint range, each with loop off and on. Keep one listener per event on the element itself. A direct send to either listener only tests the listener. Manually advancing the controller only tests the artwork. Use the running title to count automatic events. On Windows 1.x, [the clock path skips equal endpoints](idle-and-owners.md#the-idle-loop). A First Cel during Play could still be genuine.
- **Range conversion.** Add names `1` and `1.0` on different cels if accepted. Record any authoring rejection. Set the range using integer 1, float 1.0 and an absent name in separate runs. Check the exported operand type before interpreting the picture. Repeat a valid selection and pause/resume. [Native controls](idle-and-owners.md) explain why a repeated range and a changed cel need separate traces.
- **Game mode.** The 1.1 Reference §15.284 and 2.0 Reference §§15.21 and C.4 describe a write-only System Boolean with Macintosh effects. The shipped 1.1 example spells the target `wm.gameMode`. Place a text element called `myText` in the first scene, initial value READY. Set its Scene Started script to the three lines below. A visible AFTER confirms execution crossed the setter. It cannot establish readback.

```text
set myText.text to "BEFORE"
set wm.gameMode to false
set myText.text to "AFTER"
```

In a separate copy branch on `if wm.gameMode then` and display TRUE or FALSE. Record the exact editor diagnostic if refused. Compare `system` separately. Keep a Mouse Up branch on `wm.clickCount = 2` as a readable-property control. A failed read, a constant false result and a stored Boolean are three different outcomes. The [Windows player probes](idle-and-owners.md#authoring-controls) found a false getter even after a true write. ScummVM retains a value. A probe alone is insufficient evidence to change script behavior.

For Windows, set the startup segment path to its own empty destination and select Windows in **File → Build Title**. Match a 1.1 `.MPL` to MTPLAY95.EXE with Resource, or a 2.0 `.mfw` to MTPLAY32.EXE with mPlugIns. Keep one startup title in each player directory. See 1.1 Reference §§2.38–44 and 2.0 Reference §§1.20–26. Compare the serialized events, an ordinary playback in that Windows release and the same input in ScummVM before changing the engine. Editor preview alone cannot answer a Windows scheduling question.

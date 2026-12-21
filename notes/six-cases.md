# Six cases in the Windows player

20 December · [API register](implementation-api.md#game-policies) · [Regression results](#regression-results)

One engine change removes one policy. Three remaining repairs address identifiable inconsistencies in the shipped projects. The [subsequent original-player checks](retail-binding.md) resolved the other two. Reclassification changes no behavior.

## Reproducing the analysis

English Windows, Ghidra 12.2, PE32 x86, base 400000, entry RVA 67d40. Fresh static analyses of Ile_myst.exe and TDTWB.EXE. The gameplay observations are from ScummVM. No new retail guest execution. All addresses are hexadecimal RVAs or absolute segment offsets. GUIDs are hexadecimal. Stream numbers and event numbers are decimal.

| Executable | SHA-256 |
| --- | --- |
| Ile_myst.exe and VOYAGE.EXE | 2fd16dd167c64138fa6b59d9707391b2e99729bd4b3a4d725f36234a7fffe254 |
| ALBUM.EXE | 713826a1b03ea42df2181ac2ab137d5f2f8512b72123e6c5eeeb4b349d4b1ce8 |
| TDTWB.EXE | c5d694b8f1f187db256235623d522fecdf37ba669de519c3585f96f4afea7f91 |

Album and Island share the complete raw .text section (file offset 400, length 86800, SHA-256 c6d2b0f97b199d221a24ee0a314abe81155189096e085731d060d0eda664c374). World Broke differs overall. Its disassembly and decompiler exports match Island at 50b0, 56d0, 5810, 5950, 7860, 13750, 137a0 and 13840.

For these MPLs read the little-endian stream count at 30. Starting at 38 read 34 decimal bytes per descriptor as <24sHII (type, one-based segment, start, length), per data.cpp ProjectCatalog::load revision 2. Number from 1. MPL is segment 1 and MPX segment 2. Compare the absolute offset with the interval in that segment. See [World Broke segment hashes](inline-aliases.md), [Island MPL](phase-4-gameplay.md#the-weight-of-a-cabin-photograph), [Island MPX](visibility-lifecycle.md#moving-a-print) and [Album MPL](phase-4-gameplay.md#which-card-did-the-ball-hide).

## Two weights

**Island page.** In ile_myst1.MPL boot stream 3 (10e8), script 16762e at 5c099 reads the weight at 5c714 and assigns it at 5c71e. The destination in compound 5cf96 is point 1658b3 at 5d160, type 326. The receiving clone has integer 85d73d at 1e158 in ile_myst2.MPX scene stream 6 (start zero), type 322, initial value 2. The six bytes after each GUID are zero. This corrects the segment attribution in the [earlier trace](variable-object.md).

Check the other branch of 11e70 before proposing a shared-variable fix. Nonzero +3c and an owning project can route to 54ce0. A zero slot can be looked up through 54840. At 54d0f the player fetches a project entry, tests +22 mask 80, saves +3c, clears via +c4, writes via 11e70 at 54d3d and restores the key and slot. The assembly uses the fetched receiver even where decompilation suggests an unrelated register. There is no serialized key here for this route and no evidence for synthesizing one. The earlier BASIC handlers exclude a general integer and point conversion.

**Island margin.** In the same MPX stream, compound 1a4875 at a13a has type 2c7, nine children and zero link bytes after the GUID at a14a. Its last field is indice_page. The sender supplies indice but omits poids. Script 1a005a at 1626f needs it at 16682. A name walk (59900) follows +46, compares via 1b940 and returns null on exhaustion. It has no instruction to look up a different record by index.

Keep integerPointVariable for the single zero point and readMissingField for the missing field on the margin record. These are separate project defects. Treating type mismatches as successful no-ops lost both values in the [ignored-write trial](variable-object.md#two-different-island-weight-problems). The indexed repair follows the page script. For retail confirmation, compare indices 6 and 7 before and after saving, then store one on the margin and swap them. Record what the receiver reads before the save. We have no evidence that retail necessarily persists 2 and 2.

## One pending destination

The earlier Album filter discarded adjacent identical plain requests. Native Windows code stores the latest accepted main scene.

1. In 13f60 follow the two branches to 56d0 and 5810. Both map masks 10000000 and 08000000 to bits 1 and 0 respectively and call 5950.
2. After target checks, 597c writes the scene at +134. At 598f and 5999 it writes the two supplied list bits separately at +138 and +139. A subsequent accepted request overwrites all three. There is no comparison against the previous target.
3. The pump at 7860 samples pending work and calls 50b0. The latter checks the flags, takes the destination at 51cd, clears all three fields and enters 7d60. At 7e2b that path sets up Scene Started (101). The separate +126 and +12a paths are outside this change.

In engines/mtropolis/runtime.cpp Runtime::addSceneStateTransition replaces the last queued main-scene change in Windows 1.x with the new one, including both list flags. The queue stays intact across shared-scene, load and unload operations. This barrier is conservative because ScummVM has an ordered queue. Re-entering a page after dispatch is still allowed. Removed GameQuirks::mergePageRequests from hacks.h and hacks.cpp. The next native test should interleave shared-scene changes with two main-scene requests and count starts and return-list entries.

## Which card

Album album411.MPL boot stream 3 (136c) has local 128b4c at 17770 in b0707. The same-name sound-effect modifier adc13 is at 18ce4. The ball’s actual card 1309f4 is in scene stream 111 (6281f7) at 62d015. [Earlier binding probe](phase-4-gameplay.md#which-card-did-the-ball-hide).

Follow 13840 through 13750 and 137a0. For a visual owner, table 8cd70 slot +118 leads to d770 (parent +6e). Slot +130 leads to d7f0, which calls aa80 for the list at +58 and skips flagged entries via +46. Check EAX at return because Ghidra inferred void. The name walk follows +46. The separate child chain starts via +120 at d790 (+72). There is no demonstrated general priority for a structural child over a matching behavior. The [retail check](retail-binding.md#the-ball) later retired repairLocal. In a retail project with a stale ID and identically named behavior and child, inspect the cached pointer at +2 after 13e10. Repeat with a valid ID and with two cloned owners.

## The missing sound

TDTWB2.MPX scene stream 930 (201a9594), script 10cbc9 at 201a95ba, pushes the literal ambient at 201a963e and sends 900/488 at 201a969a. In stream 28 (61b041), sound d84434 at 628d4c is followed by 375feb, playPod assigning incoming to asset. Stream 35 (e7edf1) contains the full Pod Room Amb Final.aiff literal at e8094d.

Walk TDTWB1.MPL boot stream 3 (9d4a), revision 4 asset catalogue 9d88. Skip 22 decimal bytes, then advance 24 decimal bytes plus each name length. Of 17,234 entries none matches ambient ignoring case. One-based entry 3f93 at 6f5b5 names the Pod Room sound. The initial sound ID 3f8b at 628d72 instead maps to ForestAmbientFinal at 6f441. Keeping the initial asset would not select Pod Room.

The Windows asset path at 6282d calls 531c0 at 628b2. The latter walks 24-byte entries, caches missing names and compares through 1b940 (case folded, whole string). It returns null on exhaustion. This rules out a catalogue alias. It does not establish every sound-specific failure path. Keep fixMessage for this one payload and sender. Verify the audible transition at VPVC01 on retail before claiming mix parity.

## The control bar

Use the [boot script and immediate send order](implementation-api.md#control-bar-message-order). In TDTWB1.MPL boot stream 3, dbd7d6 has its GUID at f6ad7. During restore 44997 already sends 340. Entering 1995e9 fires 19b8cc, which sends disable 341. On the return the common script dbf01a sends 113. None of its nine sends is 340. Scene Started alone in ScummVM leaves the bar disabled.

From border2 saves run reference/border-back.ini once with the normal patches and once suppressing only the World Broke 340 reply. Both runs accepted the same 14 inputs. In the second experiment, before the last two clicks repeat (270,200) at 63 seconds in dbd7d6, then (98,255), (257,304), (268,350) at 68, 70 and 73.5 seconds in 1995e9. Move the last two clicks to 79 and 83.5 seconds. Run for 96 seconds.

Both variants returned to dbd7d6 twice. Each return with the reply reached 3cde50 once. Neither control return did. After (282,403) and (524,363) the normal build entered menu 378ed0. Both negative runs entered room 19d692. Keep extraMessage following [retail confirmation](retail-binding.md#the-bar). Watch 3cf8b5 across room reactivation to distinguish an implicit state reset from a missing send. The extra enable on initial restore overlaps 44997. Avoid narrowing to a particular prior room until a second entrance is checked.

## Regression results

Ordinary Windows build db004048aeb8, scummvm.exe SHA-256 e5a86dfdc8502c02e225631b56e16adf4acece23e4fd353d4249aed921d1c9be. All four clean launches passed and all three Albert playtests activated. Normal-speed assisted diagnostic checks on the same engine changes follow.

* [Queue test](../tools/check-pending-scene.py) passed with the real method compiled against stand-ins. Run `python tools/check-pending-scene.py PATH_TO_PATCHED_TREE --cxx g++`. Covers equal and different destinations, flag replacement, barriers, other platforms, version 2 and no project. This isolates queue insertion from rendering.
* [Visibility checker](visibility-lifecycle.md#regression-results) passed both door routes and three thumbnail transitions including the dragon delivery. Voyage Istanbul scored three times. The existing plan2 and chemin diagnostics remain.
* The public Pond frog checkpoint opened the pond, a different scene. Using the private two-item checkpoint on 1a3508, 1309f4 showed, hid and showed again. After save and cold launch the ball and ladybug were both visible in the margin.
* The controlled Cabin notebook retained 6=0 and 7=1 after load and save. The [photo checker](../tools/check-photo-variables.py) used earlier capture logs for its separate placement tests. The weight output was fresh.
* World Broke passed five original-media hashes. The Hall records-retry replay logged 25 inputs through the three final clicks on 137ab. The bar comparisons above used separate profiles. These are targeted regressions. Full routes on earlier digests remain historical.

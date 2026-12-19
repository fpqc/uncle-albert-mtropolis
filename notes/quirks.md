# Reviewing the mTropolis changes independently

ScummVM base `2bbefad4a420d18cb50a67e18749df05638f1c9e`. Paths below are relative to `engines/mtropolis/`. Apply the [build guide](../README.md) stack once. See the [current exception register and Rotator correction](phase-2-audit.md). Historical patch links below point to the Phase 1 snapshot. Keep detection and test inputs out of an upstream engine change.

## Element order

**Contract to test.** Begin with children A, B, C and two external elements X, Y. Clone B once. Expect A, B, copy, C. Assign X.parent and then Y.parent to this container, allowing each operation to complete. Expect Y, X, A, B, copy, C. A second clone of B belongs between B and the first copy. Check both Previous/Next Element and a cascading message with a listener on every child. File loading still preserves authored order. Test modifier children separately.

**Manual evidence.** mTropolis v1.1 Reference Guide 10.96, 13.236-237, 13.243, 15.280 and 15.288-289 describe scene layers, sibling cloning, deferred execution and Parent Changed. The parent entry leaves the insertion position unspecified. An explicit layer assignment has swap semantics (15.285).

**Static evidence.** Ghidra 12.2, Windows PE32 x86. Addresses in this note are hex RVAs. Add 400000 for the two players and 10000000 for Rotator. SHA-256 values below identify the files. No original player or editor was executed in this investigation.

| File | PE entry | SHA-256 |
| --- | --- | --- |
| ALBUM.EXE | 67d40 | `713826a1b03ea42df2181ac2ab137d5f2f8512b72123e6c5eeeb4b349d4b1ce8` |
| VOYAGE.EXE | 67d40 | `2fd16dd167c64138fa6b59d9707391b2e99729bd4b3a4d725f36234a7fffe254` |
| ROTATORK.R95 | a110 | `7bf5c27d0c5c393d165352aaf21a3154e003df5cd3ddc857d1277831e751d0ef` |

The players share the same .text SHA-256 `c6d2b0f97b199d221a24ee0a314abe81155189096e085731d060d0eda664c374`. Start with VOYAGE.EXE. Use the listing to count arguments across indirect calls. The decompiler missed the insertion flag.

1. Follow parent and clone strings at 9e7a0 and 9e7b4 to the setter at 2b640. Parent requests go through 5210, clones through 4e80. The active path at 7860 calls 47f0. Within that pass parent changes and e3 precede clones, 7d1 and e2, then kills. This does not resolve zero-interval timers or callbacks that enqueue more work.
2. Element vtable 8a948, slot +bc leads to aac0. At ab39 the call to 1bea0 passes the child, destination and four zero arguments. b640 unlinks the old child. Slot +238 at 1bfcf reaches ac70 with a false append flag. At acb7 the parent head (+7a) takes the new child and the old head becomes its next sibling (+76). The back link is +72, parent +6e. A nonzero flag would walk to the tail.
3. At 49ce the clone path supplies the source twice to 1c0a0. Slot +23c at 1c1cd calls ae00 with zero, which splices the copy after the source without the tail walk. The element path differs from the modifier path through 3fd00 and 1c490.
4. For eligible visual clones, 49ae calls 1b6f0 on the source subtree. The first available layer is its maximum plus one. 1b3b0 collects and sorts, comparator 1b2f0 reads layers via slot +200. 1b7c0 uses 1b610 to assign consecutive layers and 1b410 shifts every existing layer at or above the insertion point by the count. A gap does not stop the shift. The player has eligibility flags at +22 and +7e and type checks at +26 and +6c. Their exact correspondence to ScummVM classes remains open.

**Implementation.** [Element patch](https://github.com/fpqc/uncle-albert-mtropolis/blob/b5cbcf6ba5202f145cd70303b4c7b700c470d992/patches/zzzzz-clone-layers.patch), runtime.cpp, Runtime::executeChangeObjectParent and executeCloneObject. Reuse Structural::addChild and the existing clone reference remapping. Reparenting now prepends structural children without testing the scale GUID. The layer helper uses visual elements in the detached copy and shifts layers in its scene before insertion. It declines to renumber on unsigned 16-bit overflow. Equal layers, nonvisual roots, disabled library items, signed limits and cross-scene moves need original-player comparisons. Avoid extending this rule to modifier lists without a matching trace.

**Checks.** In a private C++ harness using the actual helpers and mock objects, source layers 5 and 2 yielded copy layers 7 and 6. Unrelated layer 4 stayed put and 19 moved to 21. With 65534 as the highest layer, inserting two left all values unchanged and warned. These are implementation tests. To validate the model, export the same sparse example from the editor and read back layers after each operation in the Windows player. Test an inactive child and a second pending move in the same frame.

[Album opening](album-depart.md) exercises Previous Element and Next Element. [Scale trace](album-laboratory.md) supplies the contrasting case. On the English Windows Scale 120 checkpoint select ac and wait. In 1a0720 the old append trial gave 020. In the normal-speed rerun, 20912 and 39c73 sent 900/271 with objects 248de, 3c2f4 and 3e372 before 19e435 sent 467 and 1a5768 sent 468. Factory 19e2d4 opened. Its two 19efe3 empty-attribute warnings persist.

## Rotator

[Kit identification](windows-kit-probe.md) and [Voyage records and clicks](voyage.md). The Rotator export is 1000. Width and height strings 10094 and 10080 lead to reads at 20af and 2124 of signed words +a2 and +a4 in the size value at +a0. The separate axis pair is +2e and +30. Pair validation at 28fc and 2904 and scalar paths 29e8/2a06 and 2aa4/2ac2 reject dimensions below two. Changed dimensions reach 2f60.

[Dimension patch](https://github.com/fpqc/uncle-albert-mtropolis/blob/b5cbcf6ba5202f145cd70303b4c7b700c470d992/patches/zzzzz-rotator-dimensions.patch), plugin/thereware.cpp, RotatorModifier::readAttribute and writeRefAttribute. Use a single size and dirty the scene on change. Synthetic checks covered a rejected (20,1), width 1, unchanged height, width 2, size.y 42 and a valid pair. The scalar upper guard is defensive. Conversion of non-integral inputs still needs comparison.

On a normal-speed Istanbul restore, click x 477, 450, 420, 477, 450, 420, 450 at y 240, allowing motion to finish. Three 628fe scores followed. Drag (36,169) to (320,245). 7e254 scored, the frog moved and the parchment appeared. This exercises rotation and axis handling. It does not establish use of the new scalar setters. Startup ba33b, second release 9adbe and the photo warning remain.

The original 2f60 also has a conditional resize path involving +fa and +90 (sizetofit read at 21d1). Test a 5 by 8 sprite at offsets (0,0) and (-2,1), alternately enabling size-to-fit, changing angle and writing size. Record owner bounds, pivot position and clipping at 0 and 45 degrees. Repeat with keyed and opaque corners. [Island follow-up](sequel-launch.md#rotator-inventory-frames) implements the resize on scripted size changes. Verify the other triggers, original alignment and general ink rules.

## Review the workarounds separately

[Suite patch](https://github.com/fpqc/uncle-albert-mtropolis/blob/b5cbcf6ba5202f145cd70303b4c7b700c470d992/patches/zzzz-game-quirks.patch). Start at mtropolis.cpp registration and hacks.cpp HackSuites, then follow the hooks through hacks.h. Defaults are inactive. GameQuirks is a research integration point. For upstream, separate each confirmed engine behavior and reuse existing hooks wherever practical.

| Scope | Current policy | Evidence still needed |
| --- | --- | --- |
| Album and Voyage | Windows project guards, startup files, saved position lists, photo paths, font fallback, deferred parent changes and default ink | Compare a fresh save and restore with a minimal list and object path. Log Parent Changed, Cloned and a zero-delay counter in an original player. Queue order alone cannot justify the frame delay. |
| Album | Laboratory text and merged page requests | Compare two same-frame requests and repeat the lab page without merging. |
| Voyage | Short index name, keyed ink, duplicate-ID choice and copied locals including the frog | Export two same-ID references with distinct names. Check binding after cloning before generalizing name preference. |
| Island | Notebook handling, keyed ink, startup visibility, three legacy point repairs and catch-up for timer 19ed8b | [Reproduce the restore race](sequel-launch.md#restore-race-reproduced). Check original timer cadence before generalizing. |
| World Broke | Terminal aliases, stale garden reference, timer destination, cursor, keys, red door, BLUE resizing, masks, movie endpoints, ambient sound, board controls, MN15 and transition preferences | Split presentation choices from script defects. Run both the named case and an unrelated control before promoting a workaround. |

For negative tests use the same GUIDs under an unrelated game ID, a different project name and a Macintosh project. Check for no remapping. Exercise project reload after a name mismatch because the current runtime clears a mismatched suite. Check an existing Obsidian or MTI route before proposing the shared element change upstream.

## World Broke on original data

English Windows TDTWB2.MPX SHA-256 `7ecf629540a95a97000d44fa6aca991ab605ea2e317d046e4dcc7c1a797842ef`. Stream 1035, MN15 542ca, script 10c09d at decimal 605861848. PC 55 selects EkitDisabled 12e8b7, PC 56 pushes true (605863371, value at 605863379), PC 57 assigns. The same script also writes automatic shared scene at PC 61. See the [restoration source](https://github.com/fpqc/The-Day-the-World-Broke-Restoration) for the replay harness.

| Normal-speed test | Result |
| --- | --- |
| Original MPX before hook | Reached MN08 and MN15. The raised bar received Mouse Up at 3cbed7 but no kit opened. |
| Prior experimental one-byte copy before hook | Kit opened. This isolated the assignment and served only as a comparison. |
| Original MPX with hook | 10c09d consumed 805/0. 3cd56a posted 900/89 to eebdf. Both artifact checks, close and menu passed. |

The World Broke suite intercepts a true Boolean write from that modifier to that variable on At Last Cel only. BooleanVariableModifier::varSetValue applies it in memory. Reproduce with shop and natural-busy from private slots as in WINDOWS.md. In Manny's busy room click (273,162) twice, waiting for each conversation to return. Raise the bar at (282,403), toggle the kit at (455,363), then use (524,363). Both check_release.py and check_text_pixels.py passed on untouched data. A fresh Windows install retained the original MPX hash. The installer also accepts the earlier known hash. Packaging expects original media.

## Verification boundary

Fresh application of 58 engine patches plus the Voyage developer detector matched all 24 affected files after line-ending normalization. The sibling release tree matched apart from detector and replay integration. Debug and optional test patches applied. Normal-speed Album and Voyage gameplay checks above used isolated saves and scripted mouse input before the final World Broke-only Boolean hook. Both final Windows previews passed clean startup afterward. No full replay, original Windows execution, Mac comparison, new release archive or upstream submission in this pass. The compiler warned about an inlined seek in MovieElement::activate. The extracted build tree also lacked Git metadata for version probing. Check the pin and patch hashes in BUILD.txt.

## Synchronized 3x replay on original media

December 18, 2026. [Engine snapshot df41d63](https://github.com/fpqc/uncle-albert-mtropolis/commit/df41d63) and [restoration 1c08c8c](https://github.com/fpqc/The-Day-the-World-Broke-Restoration/commit/1c08c8c) on the same pin. All five English Windows files in both test folders matched the original hashes in the restoration's tools/windows/bundle.py. The MPX matched sha256[0] in patches/mn15.json. New profile and empty saves for the full route. Keep private test binaries, logs and screenshots outside the repository.

* First diagnostic multiplied runtime time and the input clock. JB01S01 took 27 seconds against the live audio clock. The scene wait expired at action 18. Resuming worked, but we retired that run.
* For the fresh test, the private SDL clock advanced at 3x with one third of the usual event loop sleep and three mixer passes per dummy audio buffer. The engine's time calculations stayed unchanged. This cannot validate sound fidelity. The live test sampled the scene and elapsed time approximately every 100 game milliseconds. None of this acceleration ships.
* Use reference/elevator.ini for the prologue, seed 1997, then reference/full.json in file order. Match the active scene before sending. Allow six extra game seconds at the first elevator, seven more at reference 57 and fourteen at 841. Wait until a dialogue response has been shown for at least 650 game milliseconds. Preserve the reference serial separately from the contiguous delivered index. Two gaps in the recording mean the last reference serial is 1026.
* Log opened 16:05:27 and closed 16:34:45, **29 minutes 18 seconds**. Every delivered scene, operation and coordinate matched all 1,024 rows in order. No rejected or repeated input. The unmodified restoration tools/check_full.py passed all 15 ordered checkpoints and normal shutdown, exit 0. The three MiniScript warnings came from 509fd1 assigning postponeredraws in the briefing.
* The full route does not trigger 542ca / MN15. A separate normal-speed run on the same data hashes passed both release checks above, including 10c09d receiving 805/0 at 16:16:55 and 3cd56a opening the kit at 16:17:10. Keep this branch test even when the full replay passes.

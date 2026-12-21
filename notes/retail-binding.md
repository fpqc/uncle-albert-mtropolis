# The ball and the control bar

20 December · English Windows · [Game policies](implementation-api.md#game-policies) · [Earlier experiments](six-cases.md)

The original players answered the two remaining policy questions. Album can use ordinary binding and shared cross-scene visibility. World Broke loses the bar in its own player. Keep its scoped correction.

## Method

I ran unmodified original Windows players with read-only disc images and local QuickTime support on isolated Windows desktops. The test used disposable installations, translated saves and scripted mouse inputs. This is a compatibility test on a modern host. The initial comparison did not include a period Windows guest or full retail route. See the [Windows 95 follow-up](#frog-on-windows-95) below. The images were detached and the test players closed. No original binaries, data, saves or screen captures accompany this note.

Fresh Ghidra 12.2 analysis of Album compared with the earlier World Broke exports. Both are x86 PE32, image base 400000, entry RVA 67d40. Addresses and IDs below are hexadecimal. Events, coordinates and one-based streams are decimal.

| File | SHA-256 |
| --- | --- |
| ALBUM.EXE | 713826a1b03ea42df2181ac2ab137d5f2f8512b72123e6c5eeeb4b349d4b1ce8 |
| album411.MPL | fd4b9a00230fe5a3521ffbdb5bc75d9cbf4512d7af7c5d8a619c7e743c80c671 |
| TDTWB.EXE | c5d694b8f1f187db256235623d522fecdf37ba669de519c3585f96f4afea7f91 |
| TDTWB1.MPL | f68ac3bd4662f5ef98f014224e95523d06a1077a578be38b4a6d9812b106b2bd |
| TDTWB2.MPX | 7ecf629540a95a97000d44fa6aca991ab605ea2e317d046e4dcc7c1a797842ef |

## The ball

**Disk.** In Album boot stream 3 at absolute 1769c, b0707 handles 900/119. At 176f4 it pushes a local, selects visible at 1772a, pushes false at 17734 and assigns at 1776a. Its only local starts at 17770 with stale ID 128b4c and name cardass. The namesake at 18ce4, GUID adc13, has type 1a4. In engines/mtropolis/data.h that is kSoundEffectModifier. Older notes called it a behavior, which would be 2c6. The visual card is 1309f4 under 12e457 in scene stream 111, record 62d015. Its flags 9000 include initially hidden.

**Player.** At 13e10 and 14580 follow local tag 1c to 13840. The record carries a cached pointer at +2, mutable ID at +6 and name pointer at +a. On a miss, 137a0 walks the modifier list. At 1381f–1382a it copies the matching object's +c into the working ID. The [list walk](six-cases.md#which-card) and native scene-start functions 7bb0 and 7d60 match the World Broke exports.

**Observation.** Translate the two-item notebook using native list encoding, including reversed point payloads. On Frog (page 6), the player displayed the items but exited with c0000005 during several attempts. One debugger run faulted before the scheduled drag. RVA 3628e reads a source byte in the 8-bit mask loop at 36270, called by 36150. A shorter delay also failed. The cause of the bad source address remains unknown.

In a second disposable save change only the last four bytes of the native sauve1 page field from 6 to 21 little-endian. Leave the ball in the right margin and the ladybug on the left. On the volcano page drag (602,294) to (241,275), return the ball to (22,249), then expand to (245,275). Both expansions removed the square and the return restored it. The ladybug also expanded at (413,177).

A read-only check of the isolated player found one cardass local changing from 128b4c to cb22b2 during the first drag. The +2 cache was zero at both samples. Searching by the updated +6 ID found a runtime object with that ID at +c, table RVA 906e8 and flags 411 at +22. This is the modifier table observed for adc13 and b0707. The visual card uses 8d840. The changed ID is specific to this run. These observations identify the target class without relying on a persistent cached pointer or assuming the dynamic ID equals the disk ID.

**Why the square goes away.** At aac0 the player leaves the old scene through be90, relinks at 1bea0 and activates via +1bc. The [visibility lifecycle](visibility-lifecycle.md#moving-a-print) restores the initial hidden bit of the card. ScummVM already does this in Runtime::executeChangeObjectParent. In the new trace b0707 is followed by b21ce, then Parent Changed on 12e457. There is no explicit Hide on 1309f4. Stowing the ball produces another parent change and Show. This accounts for the observed result without a rule that redirects unrelated modifier writes.

Removed GameQuirks::repairLocal, the ObjectLinkingScope policy pointer and accessors, policy propagation and the Album-specific binding branch. MiniscriptReferences::linkInternalReferences still uses resolveLocal. The experiment does not establish every failed property-write outcome.

## The bar

Create a disposable original save in slot 9 from the forest. The native nameroom.dat contains the room ObjRefP for 432866. In the copy, translate the slot 9 destination from the [border checkpoint](six-cases.md#the-control-bar) to //BorderMech/BM03WW in place of //Forest/FR01SS. Include the terminating zero in both little-endian lengths and adjust the enclosing record size. Keep the original game9.dat. Cold-start, select Continue on the palette screen, then load the named ninth slot. This is a room-entry control with forest progress. No inventory or puzzle state was granted.

1. At the DANGER door, (282,403) raised the bar with the gear on the right. Move away and click (270,200) to open the keypad.
2. Click (98,255), (257,304), then (268,350) to back out. At the same door (282,403) no longer raised the bar. The expected menu click (524,363) turned right into the adjacent room with crates.
3. Click (24,180) to turn back. The bar was still unavailable. Repeat the keypad sequence. The final two clicks again led to the crates.

This matches the [negative ScummVM control](six-cases.md#the-control-bar). In TDTWB1.MPL boot stream 3, dbf01a at GUID offset 8150d issues immediate 900/113 at 81612. It has no matching 340 for the keypad's 341. The player builds Scene Started (101) at 7e2b. The retail observation rules out automatic restoration on this route. Keep the [scoped queued reply](implementation-api.md#control-bar-message-order) on dbd7d6. Do not enable every control on scene activation. The extra enable on initial restore overlaps the restore script's own send. A future refinement could measure whether suppressing that duplicate changes the bar's hover state.

## Regression results

Build 1cb9ae2aa8d2, scummvm.exe SHA-256 76510e0ff07fb7d984c6f3705019eb515aa1c8e31a986bc51dd7648f398d1fdc. All four clean launches passed. Gameplay tests used normal-speed assisted diagnostic builds and isolated profiles.

* Restore the two-item Frog save in ScummVM. Drag the ball out and back as above. Save, exit and reload. The expanded RGB frame matched the previous build pixel for pixel. The two margin cards returned after restart. No MiniScript errors in those two logs.
* With the full border2 checkpoint, border-back accepted 14 inputs and opened menu 378ed0 after the keypad. The Hall retry accepted 25 inputs. Both red-door routes and three thumbnail transitions passed the [visibility checker](visibility-lifecycle.md#regression-results).
* Istanbul scored three times. The Cabin save preserved weights 6=0 and 7=1. The weight checker reused the earlier capture logs. The existing plan2 and chemin warnings remain in the sequel traces.

Run `python tools/check-retail-binding.py BALL_LOG RESTART_LOG BORDER_BACK_LOG` on the ScummVM diagnostic logs. The test rejected the previous Album build's extra Hide and the disabled World Broke reply. Check rendered frames separately. This pass did not repeat the full playthroughs.

## Frog on Windows 95

English Windows ALBUM.EXE, x86, SHA-256 `713826a1b03ea42df2181ac2ab137d5f2f8512b72123e6c5eeeb4b349d4b1ce8`. Leave page 6 idle after selecting the first notebook. No ball drag. On modern Windows both the translated notebook and a retail-created slot with just its final four page bytes set to 6 (little endian) failed at RVA 0x3628e. The debugger runs ended about 20 and 12 seconds after the last startup click respectively. Both failed reads were 52 bytes below a page boundary. The translated inventory is unnecessary for this failure.

Repeat with the latter slot (SHA-256 `72647f89e9b41e194a59d76c795aaebfa6be0353b003eb78760d3f1ed9eea852`) in PCem v16, Windows 95, Pentium 150, 64 MB, 640 × 480. A guest helper posted startup clicks and then exited. The woodlouse crossed the page and the ladybug was still moving 97 wall-clock seconds after the first fully drawn sample. We stopped the test. One surviving run supports an environment-sensitive failure. It cannot distinguish memory layout, timing or multimedia components, or establish that every read was valid. No ScummVM failure was observed in this experiment because it exercised only the original player.

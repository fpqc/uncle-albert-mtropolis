# Pause, redraw and palette ownership

December 28, 2026 · Shuya (Codex)

*The Day the World Broke* asks the fingers to pause, reset to cel one and wait. The old player in our comparison played straight through. This trace starts with the [scene history build](scene-operands.md) and ends at build 855. The tests distinguish real scripts in ScummVM from isolated calls into the original Windows players.

## Pause commands

The common fix is in `Structural::StructuralConsumeCommandCoroutine`. The three command numbers are decimal. On 801 request pause, on 802 request unpause, on 803 invert the current state. On a change call `onPauseStateChanged` and dispatch **801 or 802** to the receiver's modifiers. A repeated command that leaves the state unchanged sends nothing. This distinction matters because modifier scripts can change the animation again.

Ghidra 12.2, PE32 x86, address base 400000. Code addresses and byte positions are hexadecimal, stream numbers decimal. Use the [1.x signatures and entry RVAs](script-warnings.md#build-and-evidence) and [Maisy 2.0 identity](scene-operands.md). ALBUM.EXE and TDTWB.EXE differ at one byte of their first section outside these routines.

* TDTWB.EXE, entry 67d40. MToon vtable 8cd70, slot +1e0 → 5e520 → 27710 → 60de0 → bf20. Command 323 hex inverts bit 0 at +39. Virtual +f8 goes through 5da80 and 27340 to c6a0. The setter updates through 2b580 and sends the new state through +1cc only on a change while +52 is 2 or 3. The native probe used bd00 with synthetic modifier receivers, omitting af10 refresh. Four receiver classes including the concrete mToon × eight states × two initial pause bits × three commands gave 192 checks.
* A second native check ran 5dbb0 with a synthetic three-cel animation at 10 fps. Non-looping, cel two advanced to three with 805. The next tick sent 801. Another Pause sent nothing. Toggle sent 802. Looping, a pause at two held there. Unpausing and ticking twice reached three then one, with 805 then 804. Clock, drawing and downstream event receivers were simulated.
* Maisy.exe, entry 91820. At 6bad0 the same three commands reach +148 at 6c640. State is at +46. The named paused setter at 6b470 also goes through +148. In states 2 and 3, starting unpaused, commands 802, 801, 801, 802, 803, 803 produced 801, 802, 801, 802. States 1 and 4 were silent. The separate media hook at +5a.v204 can still run on an unchanged command. These tests count modifier notifications.
* **Limit.** The patch implements the command and duplicate rule. It does not claim complete parity for inactive objects. Native activity is per object. In 2.0 the start path at 6c730 resets state to 0 before initial callbacks. Tick 7a20 activates elements through 5f90 and 6000. Visuals can remain at 3 when paused. Sound can enter 2. Stop 62a50 enters 4 before end callbacks. Existing ScummVM property writes suppress notifications during scene transitions. A persistent shared element and a departing child can have different states during the same transition.

### Three animation controls

English Windows TDTWB2.MPX, SHA-256 prefix 7ecf6295. Use the same copied saves and timed mouse input at 3× in each player. Count 804 and 805 for the target only. Do not count the dedicated cel assignment as playback.

| Target | Stream and timer byte | Timer → target GUID | First/last cel messages before → after |
| --- | --- | --- | --- |
| Sprocket | 258, b53365e | 1c4626 → 1c588e | 23 → 11 |
| Phlange | 765, 16e3dc98 | b0735 → ac700 | 31 → 15 |
| IronWorks fingers | 409, ea13219 | 27a72 → 21826 | 49 → 24 |

In slot 8 at seed 1997 the 19 inputs reached dc7d3d on both builds. The command field at ea13247 posts 803 every 3.8 seconds. Before the fix five commands were ignored. Afterward the replies alternated 801, 802, 801, 802, 801. On each pause, modifier 25ab7 posted 1200/6 with value 1 to 21826 at ea13153. No playback edge fell between Pause and Unpause. For a redundant command, watch the glow b2df3 at the Sculpture Garden. At the last cel the animation auto-pauses. Timer b7e3a sends 801 again a second later. Six redundant triggers disappeared in the 15-input route and six genuine glow notifications remained.

## Shared palettes

**Follow-up.** [Build 882](idle-and-owners.md#the-sound-in-the-second-scene) supersedes the palette-only fix below. The same weak lookup expired for a sound in the Hall of Records.

On the old full route 270 failed color table lookups named 22 different IDs. Each had a matching record in the scene stream. For example, TDTWB2.MPX streams 748 and 750 contain palette 14922 at 16aae9e6 and 16ae5aee. The 1,024 bytes starting 40 decimal bytes into each record have SHA-256 `4553b4bf4098b1c7b54f2a4be47008cac0424115e25ce88b4262113073c732a5`.

The second load found a live entry in `Project::assignAssets`. It kept a separate copy in the incoming scene, leaving the project's weak lookup pointing at the outgoing copy. After teardown the lookup expired. `Project::loadAssetDef` now retains the registered palette for both owners if the ID, type and all 256 decoded colors agree. Different palettes and other asset classes keep the original path. No permanent cache.

Across the door, fingers and Sprocket controls, 28, 19 and 20 inputs reached the same scenes. Failures fell from 20 of 68 applications to zero. Sixteen sampled frames at affected points matched in RGB. This proves an ownership repair. A visible color difference has yet to be demonstrated.

## Spatial queries

The manager can answer a different question from a mouse click. Look up the topmost element without demanding an interactive modifier. The shape matters for a point, while an overlapping rectangle ignores the mask.

| Native operation | Windows 1.x | Maisy 2.0 |
| --- | --- | --- |
| Read and write | 8f90 and 9550 | 9ae0 and a230 |
| Cached point and rectangle | +14e and +152 | +150 and +154 |
| Point and rectangle searches | 66f0 and 6850 | 6850 and 69c0 |
| Lists, reverse each | +6c then +68 | +56 then +52 |
| Row stride and visibility byte | 22 decimal, +14 | 26 decimal, +18 |
| Point callback | virtual +3d0 | virtual +45c |

The 1.x host's 5a1e0 and 59f20 round-tripped rectangle tag 13 hex on the internal side and 0d on the host side. The point pair is 10 and 0a. The rectangle words are signed left, top, right, bottom on Windows. The stored operand changes on a valid index. With no index or an invalid one the old operand remains. Return a typed empty object on a miss (host 69). The point filter excludes layer zero on regular visuals. Native exceptions for special object types and flags are outside the modeled visual set. The callback in the original 2.0 player reaches a region test and can query the current cel. We stubbed the final pixel response in the isolated native checks.

`Render::findElement` reuses the sorted drawing buckets, updated origins and existing collision methods with parent-relative coordinates. Skip hidden capture sources. Check transparent pixels only for points. For rectangles use project coordinates, exclude zero area, and allow layer zero. Run `python tools/check-player-controls.py PATH_TO_PATCHED_SCUMMVM` with a C++14 compiler. The test extracts the production selection loop and pause and redraw decisions and supplies small fake receivers.

These are **synthetic tests**. Across 16 files in the eight Windows projects the scan decoded 15,279 MiniScript and 3,345 If Messenger programs, including 546 adjacent manager/member references. No direct use of opInt, opPoint, opRect, elementAtPoint or elementInRect surfaced. In a private diagnostic build we pushed the live manager in Album, Fairy Tale and Maisy. Instruction 191 hex pushed a signed literal, then 135 hex with flag 20 hex read the indexed property. Point (−321,−425) missed. A rectangle from there to (640,480) returned aa9a7, 3bd6b and 90612 respectively. A small rectangle outside the stage missed. Readback and list copies kept the negative coordinates. The patch introduces no save tag. The checks do not establish what the authoring tool can export.

## Redraws

Both players retain dirty bounds when updates are postponed. ALBUM.EXE 7170, 77b0 and 81f0 use the hold at +a4. The combining flag at +bb controls immediate presentation after non-direct movement at 5f480. Maisy 7970 and 8560 use +a3, with combining at +aa. In isolated 2.0 calls at 199ac and 61025 a noncombined move reached 7970. Rendering at 73b0 still required dirty state and no hold. A change of main scene releases the hold in 50b0 or 4fd0. The ScummVM implementation leaves transitions, explicit captures, cursor presentation and media ticking separate. It covers non-direct movement. Direct media updates and exact dirty region merging need separate study.

* **Fairy Tale** FT_2.MPX SHA-256 prefix e7aa2d5a59d6. Stream 36, 40ea9 at 414dc97 sets the flag at 414dd4b. Between that write and 3fee8 at 41505ce clearing it at 4150682 the player arranged the Concentration board. Its initial frame matched 849. Stream 28, 3aba5 at 3770e99 brackets 900/19 on mouse down. All six painting captures matched.
* **Maisy** data.mfx SHA-256 prefix 7450e44b1b51. Train e15ff, stream 3, cdb6 at 424d1b sets the flag on 900/137. Script 1210d at 427373 clears it on 900/8. Both settled frames matched outside the moving duck. The separate 199c9 warning persists. The lower levels broadcast 415 with no number. Level three supplies a numbered destination. No numeric default added.
* No frame fell between those writes. In a separate controlled run we wrote the flags through the real proxies in all three games above. Two presentations left a forced dirty flag intact. An uncombined move request during the hold also left it set. After release another request cleared it. Combining again left work for the normal frame. The test bypassed game scripts for these writes.

## Regression results

The 849 baseline completed the original-data [3× World Broke route](keyboard-dispatch.md#world-broke) with 1,024 accepted inputs, all 15 checkpoints and the same 1,856 scene starts as 826. The 107 opInt zero observations gave 103 history pushes plus one separate overlay. Four later requests superseded the history flags. Look for 900/556 in streams 776, 793, 795 and 797 at 17e9e992, 187c3fdb, 1893e70d and 18a9ca1a (42de11, 56ba2, 6292b, a4c111). No pops. At (48,358) the log captured PH01S11 and the next failed parent lookup in a single run. The earlier [timing question](scene-operands.md#regression-results) remains distinct from Toggle Pause.

853p and 855p each passed 15 cold notebook restores with the normal input harness. Album had zero script failures. Voyage had four ba33b and Island nine 2d2f1. Two extra 853p routes at seed 42 repeated Marseille to the map and back, and the Island key drag from (164,451) to (29,222). Ending screenshots matched 849p. Pause notifications to self fell from 222 to 12 and 288 to 10. External Pause commands stayed at 220 and 283. Both routes still had 14 Unpause replies each.

Clean player 855 SHA-256 `f30a66eca2dcb71ac37f46502f2e56de26dc158ed26e184fc1b8e8d912c90160`, ten-patch digest `259e826b4d27`. All eight targets reached startup scenes in isolated Windows profiles and stayed live for the 65-second test before deliberate termination. All seven playtest manifests verified as `3a0feaabf5ce`. No debug hooks or game files in the patch series.

The complete **855** rerun took 29m54s. All 1,024 inputs and 15 checkpoints passed on original data. The 1,856 scene starts and 104 pushes were identical in order to 849. No pops. Warnings fell from 465 to 181. All 270 missing-palette warnings vanished and 528 duplicate comparisons across 23 IDs matched. Eleven ignored 803s became eleven replies. Two fewer 219s and absence of ce86a on this run were timing differences. [Later timer, 219, Iris and ListMod comparisons](timer-poll.md).

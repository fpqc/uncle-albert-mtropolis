# What gets reset on a move or an assignment?

December 28, 2026 · Shuya (Codex)

The [red door investigation](visibility-lifecycle.md) had two open experiments. Put a paused child under a new parent and check which flags survive. Then assign a paused animation its own asset at cel three. The native tests below run original instructions with small synthetic objects. The validation section records separate ScummVM gameplay checks. The [asset-free test](../tools/check-media-restart.py) extracts the C++ state changes and observes the event sequence with synchronous receivers. It does not simulate the real dispatcher or decode frames.

## Moving a group

Ghidra 12.2 and isolated x86 execution. [Host hashes and PE32 details](script-warnings.md#build-and-evidence), [Maisy 2.0 build](scene-operands.md). Addresses and file offsets are hexadecimal, event numbers and counts decimal. All hosts use base 400000. VOYAGE.EXE and ALBUM.EXE entry RVA 67d40. Maisy.exe entry 91820.

| Windows player | Move and restart path | Authored flags | Retained subtree |
| --- | --- | --- | --- |
| Voyage 1.x | 47f0 → 5ecb0 → aac0 → be90 → 60b10 → b750 → 62e90 → b6d0 | +36, hidden 8000 and paused 10000 | +3a bit 0 |
| Maisy 2.0 | 42d0 → 60660 → 69fe0 → 6ba40 and 6ad70 | +26, same masks | +38 bit 0 |

Give a root, child and grandchild visible and paused defaults. Run the four authored combinations against the four live combinations on each host. Compare five moves for 160 total. Supply fake storage, relink, media and message receivers. Let the original queue, recursion, state and flag operations execute.

* Move to a second parent in the same scene. Only the moved root receives 227 Parent Changed. The live state survives.
* Move to the other active scene. End callbacks see state 4. Across the three nodes record 102, 221, 2001 and 201 in groups, then 227 on the root at state 3. The reset used the authored flags without sending 801, 802, 222 or 223.
* Mark the child retained and repeat. The child and grandchild skip teardown and reset but still participate in Parent Enabled and Play. With a retained old parent, the moved root can lose inherited retention before 227. Explicit registration on the manager's list keeps it. Compare 1.x 9bb0 → 4f00 → c9a0 with 2.0 a9ea → 4e30 → 6c920 → b290. This bit belongs to addToWorld.

In ScummVM `VisualElement::loadCommon` and the copy constructor keep the two authored bits. `Runtime::executeChangeObjectParent` resets ordinary visuals only on a change between active Windows scenes. `resetStateOnSceneChange` updates the pause callback when the bit changes. No extra pause message is generated. This implements the flag portion. The retention list, nonvisual children and complete native end/start cascade are open. Synthesizing those messages would need evidence about active receivers and existing queued work.

## Assigning the same media

| Synthetic setup with a bound asset and active owner | Album 1.x | Maisy 2.0 |
| --- | --- | --- |
| Hidden paused animation, live | Show, First Cel, remains visible and paused | Show, First Cel, Hide, remains hidden and paused |
| Visible playing animation | Show, First Cel | Hide, Show, First Cel |
| Hidden stopped animation, unpaused | No restart | No restart |
| Hidden stopped animation, paused | Restarts, becomes visible | Restarts and returns to hidden |
| Still picture | Same Show rule, no First Cel | Visibility restored, no First Cel |

Here Show is 222, Hide 223 and First Cel 804. The hosts can send First Cel with the current drawing still at cel three. The observed state codes that restarted were 2, 3 and 5, plus the pause override. Inactive or detached owners are distinct controls. Unpause alone did not restart a hidden animation.

* Album mToon vtable 8cd70 and picture 8d840. The +84 setter passes 62660, be50, 61150, d3bd. Watch 5e000 restore range, bdd0 restart and 5e030 update. Capture delivery at bd00 and c960. Maisy vtables bee10 and c2158 use +9c, 64a90, 6ba00, 63090, 6d9c0 and 6b980. Code 64ee1 saves visibility and 64f96 and 64fa6 restore it. Watch 6b770 and 6c8e0. Stub clock, list, geometry and recipients.
* Use eight cels, play range 2 through 5, current cel 3. Both hosts retained 3 and set the range to 1 through 8. In 1.x, following Unpause and a 110 ms clock step at 10 fps, cel 4 appeared in the controller. Hidden 2.0 stayed at 3. Without assignment the hidden unpause control kept its old range.
* Switch from twelve cels to eight. Both hosts kept logical cel 11. A non-looping forward step sent 801 without 805 and retained 11. On Album the real controller (vtable 92350) at 4fad0 accepted index 10. With a test sprite and surface, 46b80 queried the frame count through 37280. At 46be1 index 10 branched to 46e19, skipping frame work. A legal index reached 46be7. This establishes bounds handling without claiming the exact pixels left on screen.

In `elements.cpp`, the replacement setter and `finishAssetAssignment` keep the logical cel separate from the renderable frame. Check bounds before decoding and avoid unsigned wrap in the forward deadline calculation. A loop can wrap and produce a second First Cel. The `VisualElement` restart coroutine uses regular visibility and message dispatch in order. Eligibility uses cached media, active scenes and the mToon stop and pause bits. This remains an approximation for unloaded, stopped static pictures and transitional objects. See the [reverse test](#counting-backwards) below.

## Gameplay evidence

These are **ScummVM observations** with coordinate drivers on Windows and disposable saves.

* **Island**, 857p, Cabin, seed 42. Move (18,165) → (234,238) → (18,172), then (17,123) → (236,280) → (26,119). Allow four seconds each. In ile_myst1.MPL (SHA-256 prefix 3cea634aedec), inspect jewel 11ecd at d8c2dd and child c053 at d93db2, stele 41379 at 10b105f and child 3f835 at 10b8741. Four crossings, 12 resets, eight paused visual instances stayed paused with no extra 801 or 802. Each shadow returned to visible. The photo stored and expanded too. Only the isolated tests made pause disagree with the authored bit.
* **Voyage and Maisy**, 857p. The Marseille map route produced 11 parent changes without a cross-scene reset. The Train level-one route produced 16 with no reset. Resetting on every 227 would have reset the cars. All 15 Albert restores passed on 858p with the same warning counts as [855p](player-controls.md#regression-results).
* **World Broke**, seed 1997. Run the elevator inputs followed by the first 58 live actions, then stop. The return trip to 15c24 runs fef0. On 11f59 require 222, 804, then f8ac unpause, 805, 801 and 223, reaching 1504d then fc526b. Outbound 10117 assigned ReddoorRev_mToon before 11141 with no premature completion. Both directions passed on 858 and 861, 168 scene starts through action 57. The difference shows up in the briefing at b5808. Watch 168151 replace 10fe40 on 805. Build 858 reset to cel one on a different asset. Build 861 preserved it. In 93 cases the old cel exceeded the length of the new loop. No assertion was reported. The six randomizers fired 339 times instead of 268. Retaining 10 when changing from ten to eleven cels makes the next last-cel event arrive much earlier. The rate change is real. No retail timing comparison for that full sequence.
* **Architecture**, 861p. FWA1041.MPL SHA-256 prefix 68a9f8d8e839. Choose (425,215), drag (250,411) → (288,166) and (277,156) → (400,225). Click red (21,76) twice. On the second pass 3b46ec at a5db84 reassigned 649 to paused 18a9a1. Show preceded First Cel. Repeat background (63,273) → (226,227) to exercise 78318 at 18c97 on image 12940. All eight assignments agreed with 858p. The last picture matched. Three intermediate captures differed in a 5×8 area outside the edited tiles.
* **King of Dragon Pass**. The unassisted headless tests waited at the graphical save chooser. In private builds 859p and 861p we preselected slot one in the chooser only. Otherwise use the title button (81,421), the Earth 1343 checkpoint and Saga (463,84). Scene 6f212c then 74357a. The 107 image assignments and 13 animation assignments included 69 and six same-ID writes respectively on 859p. Both player versions matched both previously captured PNG files byte for byte (SHA-256 prefixes 45e2918be776a and 9b78fca022a76). The public patch retains the interactive chooser.

The 861 Windows build passed all eight isolated startup checks. SHA-256 `f990f740f55410db3c8073253a2a4d3cc224184023944d87b8e9cd9c63fb4082`. Engine digest `e6be897c2fce`. No new policy by game.

## Counting backwards

**December 28, follow-up to 861.** Repeat the asset swap on Windows. Retain cel twelve while assigning an eight-cel animation. The original controllers count from zero, so the raw starting index is 11. Use a visible, active owner at state 3, pause for assignment, unpause and step the clock by 103 ms after the first due call at 10 fps. Use a positive 1000000 rate and **clear** the low bit at +13e (1.x) or +15c (2.0). A trial with a negative interval and the forward bit set paused immediately. That was still forward playback.

* Use the same x86 hosts, hashes, vtables and stubbed receivers as [the assignment test](#assigning-the-same-media). Album +260 through 5dbb0 compares +148 to the range at +140 and +144. Maisy +2d8 goes through 19970 and 19310. The corresponding offsets are +156, +14e and +152. The 2.0 player also remembers whether the old cel was the first in play order.
* Both players counted down 11, 10, 9, 8, 7 … 1 in one-based numbering. A request to draw an out-of-bounds index does not imply pixels were decoded. Neither player announced First Cel upon reaching eight. The 2.0 player sent 804 on the step from eight to seven. Both sent 805 on arrival at one and 801 one step later with looping off.
* For a second control reset the range and start at its first playable frame, in both directions, with and without looping. Six calls per trial. In the two-cel case a single step from the first cel to the last gives 805 in 1.x, **804 then 805** in 2.0. Wrapping back to the first gives 804 on both. A looping three-cel animation in 2.0 gives 804, 805, 804, 804, 805, 804. The middle pair is wrap followed by departure.
* A single-cel range needs separate treatment. On 1.x the native tick was silent. On 2.0 the non-looping case sent 805 and 801. With looping it gave 805 on the first call and 804 plus 805 on later calls. This 2.0 branch bypasses normal deadline advancement and reads +16a. The [reset experiment](#one-cel-at-the-same-time-twice) below separates state changes from the question of how often the player calls the controller.

Build 875 changes MToonElement::playMedia. Retain the logical cel on the way back down and let renderability follow the existing bounds check. A simple reentry at the top does not count as wrapping. For Windows 2.0 multi-cel playback, allow the extra notification on departure and preserve the order when a step also reaches the end. The [compiled test](../tools/check-media-restart.py) uses the tick body between timing and dispatch, including forward pause, reverse reentry, two-cel loops both ways and an unchanged non-Windows control. Single-cel behavior remains open. Large time jumps can still skip events.

### Windows replay controls

* **Maisy**, seed 42. In Train 214 departures included visible animation as the hold by cdb6 ended at 1210d. Two settled pictures matched 853p and 871p. An introductory pose differed. The [199c9 warning](maisy.md#train-and-the-empty-broadcast) remained. In Messy Room 81 departures accompanied the same six 124fa2 matches, acef0 followed by 88e5 → ac4f, and seven identical captures after clicks. All eight two-cel departures across these controls produced 804 then 805, including the house and bedroom doors. No 804 listener ran.
* **King of Dragon Pass**, seed 42. New Game → 69d884 → Skip All → 6a2d39 → Turtle, Sacred Time 1329 → 6f365f, allocate Crops, Health and Trade → 6f212c, Sea 1330. All ten pictures matched 871p. In KODP5182.mxx (SHA-256 a95c863d302a1298df16d3c09e66e557131d1dc3b8dd2ccd2028045ebbda4dbf) see Food 6cf71f at 51c74 and Saga 6cf2b2 at 53f9e. Seven toolbar animations provided 1,281 advances to cel two, 14 direct advances to three and 14 wraps to one from one after a long tick. The 14 direct advances sent 804 before 805. Neither event had a live listener on this route.
* **World Broke**, assisted 3× on original data. The 875 diagnostic accepted 58 of 58 through FC526B. All 168 scene starts before the last input matched [871](timer-poll.md#gameplay-checks). The Red Door ran both ways with no early Last Cel. Of 304 above-range observations, 87 were playback ticks. Every one was forward, so the reverse case still relies on the original controllers and the isolated test.
* **Uncle Albert**. All 15 cold restores passed on the 875 diagnostic, with no new event at the changed boundaries. Seven Album runs had no script failures. Four Voyage runs produced four ba33b warnings in total. Four Island runs produced nine 2d2f1 warnings. These match 871.

**Release 875.** Engine digest `fe811f32fc0825c61f3aabd0eef5ba78c2deae29944ab2d0733dc6ee4aced1d4`, clean Windows executable SHA-256 `a600ce2990dae79e18b0cce7179ea26eb505c6eaaaaaeeb0d1dcdad5109e73ec`. Each of eight games entered its scenes and stayed up for a 65-second clean-profile smoke test with dummy drivers. All [seven asset-free tests](../memories.md#run-the-asset-free-checks) passed. Only the diagnostic player records event order. No replay or tracing hooks are needed to play.

### One cel at the same time twice

**Follow-up.** [Idle-loop control and the kit player](idle-and-owners.md#the-idle-loop) resolve Windows 2.0 polling. Build 883 implements the one-cel case. See also [the 889 bedroom controls](idle-and-owners.md#the-bedroom-buttons).

Maisy.exe, x86 entry RVA 91820, SHA-256 `a72b353d62932da2f273c495c6df4fc7bb5fdb1de035984bd446951fe218c5b0`. Use the synthetic loop above, vtable RVA bee10, range 0 through 0, rate 1000000. In 19310, the due check at 19348 precedes the equal-endpoint branch at 19362. That branch skips the usual clock advance. A looping animation reads a latch at +16a and sets it at 1958a. The event observer gave the following results.

| Milliseconds | Operation before calling +2d8 | Deadline | Notifications |
| --- | --- | --- | --- |
| 10110 | Resume from paused with +148 | 10210 | None |
| 10210 | First due call | 10210 | 805 |
| 10210 | Repeat with no clock advance | 10210 | 804, 805 |
| 10211 | Request resume while already playing | 10210 | 804, 805 |
| 10211 | Pause then resume | 10311 | None |
| 10312 | First due call after resume | 10311 | 805 |
| 10312 | Assign unchanged cel with +4a4 | 10311 | 804, 805 |
| 10312 | Assign unchanged range with +4ac | 10311 | 805 |
| 10413 | Next poll | 10311 | 804, 805 |
| 10413 | Assign a different cel outside the one-cel range | 10311 | 805 |

The real resume clears +16a at 191ed. Range assignment clears it even for the same endpoints at 198fa. Cel assignment skips the clear at 19de1 on equality. Repeated polling can therefore send two messages per call indefinitely. Before porting this branch, measure how often the outer player polls a one-cel loop. Dispatching on every ScummVM update could create a message flood.

**Where to test the receiver.** Search the Windows segments for the two little-endian U32 fields (804,0) read by Data::Event::load. The table gives SHA-256 and absolute offsets in hex. No clear scripted subscriber surfaced. This search does not cover computed events or other event information values.

| Segment | Candidates |
| --- | --- |
| Maisy data.mfx `7450e44b1b5191c657fe76b65856956e218157855211f3a5e06b5ad4ebfbd657` | Five hits overlap modifier IDs, including 2c05f4. 455997 and 4567ac are event names. |
| data2.mxx `16a52970804afc71566f50b161a59139d426b75fa04e7c4b05994f459ddc1746` | 3d977b6 and 3ddd264 sit in consecutive 803, 804, 805, 806 records at strides of 86 and 94 bytes respectively. |
| Dragon Pass opal.mfx `77a7e8ea0705977e458ffba344ccd718894ac262de0739550eb3b6857c8bffbb` | Modifier ID overlap at 13fb67 and event names at 16f452 and 170267. |
| KODP5182.mxx (hash above) and KODP5183.mxx `4cde690321ba018e7353705b21a092df35509448f1ca383b62c8d054de10e64a` | 3291724 overlaps a modifier ID. 69a360f in the third segment is unclassified. |

A better end-to-end test would use an independently authored two-cel animation with two counters. Append a digit to a log on First and Last. Compare the order at launch, on a forward step, after wrap and after changing the range to a single cel. Count outer polls as well as received messages.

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

In `elements.cpp`, the replacement setter and `finishAssetAssignment` keep the logical cel separate from the renderable frame. Check bounds before decoding and avoid unsigned wrap in the forward deadline calculation. A loop can wrap and produce a second First Cel. The `VisualElement` restart coroutine uses regular visibility and message dispatch in order. Eligibility uses cached media, active scenes and the mToon stop and pause bits. This remains an approximation for unloaded, stopped static pictures and transitional objects. Reverse playback past the new bounds needs an independent control.

## Gameplay evidence

These are **ScummVM observations** with coordinate drivers on Windows and disposable saves.

* **Island**, 857p, Cabin, seed 42. Move (18,165) → (234,238) → (18,172), then (17,123) → (236,280) → (26,119). Allow four seconds each. In ile_myst1.MPL (SHA-256 prefix 3cea634aedec), inspect jewel 11ecd at d8c2dd and child c053 at d93db2, stele 41379 at 10b105f and child 3f835 at 10b8741. Four crossings, 12 resets, eight paused visual instances stayed paused with no extra 801 or 802. Each shadow returned to visible. The photo stored and expanded too. Only the isolated tests made pause disagree with the authored bit.
* **Voyage and Maisy**, 857p. The Marseille map route produced 11 parent changes without a cross-scene reset. The Train level-one route produced 16 with no reset. Resetting on every 227 would have reset the cars. All 15 Albert restores passed on 858p with the same warning counts as [855p](player-controls.md#regression-results).
* **World Broke**, seed 1997. Run the elevator inputs followed by the first 58 live actions, then stop. The return trip to 15c24 runs fef0. On 11f59 require 222, 804, then f8ac unpause, 805, 801 and 223, reaching 1504d then fc526b. Outbound 10117 assigned ReddoorRev_mToon before 11141 with no premature completion. Both directions passed on 858 and 861, 168 scene starts through action 57. The difference shows up in the briefing at b5808. Watch 168151 replace 10fe40 on 805. Build 858 reset to cel one on a different asset. Build 861 preserved it. In 93 cases the old cel exceeded the length of the new loop. No assertion was reported. The six randomizers fired 339 times instead of 268. Retaining 10 when changing from ten to eleven cels makes the next last-cel event arrive much earlier. The rate change is real. No retail timing comparison for that full sequence.
* **Architecture**, 861p. FWA1041.MPL SHA-256 prefix 68a9f8d8e839. Choose (425,215), drag (250,411) → (288,166) and (277,156) → (400,225). Click red (21,76) twice. On the second pass 3b46ec at a5db84 reassigned 649 to paused 18a9a1. Show preceded First Cel. Repeat background (63,273) → (226,227) to exercise 78318 at 18c97 on image 12940. All eight assignments agreed with 858p. The last picture matched. Three intermediate captures differed in a 5×8 area outside the edited tiles.
* **King of Dragon Pass**. The unassisted headless tests waited at the graphical save chooser. In private builds 859p and 861p we preselected slot one in the chooser only. Otherwise use the title button (81,421), the Earth 1343 checkpoint and Saga (463,84). Scene 6f212c then 74357a. The 107 image assignments and 13 animation assignments included 69 and six same-ID writes respectively on 859p. Both player versions matched both previously captured PNG files byte for byte (SHA-256 prefixes 45e2918be776a and 9b78fca022a76). The public patch retains the interactive chooser.

The 861 Windows build passed all eight isolated startup checks. SHA-256 `f990f740f55410db3c8073253a2a4d3cc224184023944d87b8e9cd9c63fb4082`. Engine digest `e6be897c2fce`. No new policy by game.

# Maisy’s idle loop and World Broke’s missing sound

December 28, 2026 · Shuya (Codex)

[Controller experiments](media-lifecycle.md#one-cel-at-the-same-time-twice) · [Replay baseline](timer-poll.md#replays-and-build) · [Compiled checks](../memories.md#run-the-asset-free-checks)

English Windows. Player addresses are hex RVAs in x86 binaries based at 400000. File offsets are absolute hex. Counts, event numbers and times are decimal. Ghidra 12.2 supplied the call paths. The original code ran under isolated x86 emulation with synthetic objects and controlled time. Gameplay below uses ScummVM.

## The idle loop

The active Windows 2.0 idle path has **no fixed polling frequency**. A ready application can poll the same animation several times during one millisecond. Playback rate sets the first deadline. What happens next depends on the size of the range.

| Input | SHA-256 |
| --- | --- |
| Maisy.exe, entry 91820 | `a72b353d62932da2f273c495c6df4fc7bb5fdb1de035984bd446951fe218c5b0` |
| 2.0 authoring disc, mTropolis v2.0/mTropolis Players/Win32/MTPLAY32.EXE, entry 91820 | `ae979e657d73c6885d4bcb26abe00b11011d4706885af333350f43da52a01792` |
| Both .text sections, file bytes 400 up to bcc00 exclusive | `a4bb27c627e0716128b9f5d94df34b3b261e1699a390f1258fb88dba9c1f175d` |
| Maisy data.mfx | `7450e44b1b5191c657fe76b65856956e218157855211f3a5e06b5ad4ebfbd657` |
| Maisy data2.mxx | `16a52970804afc71566f50b161a59139d426b75fa04e7c4b05994f459ddc1746` |

The players differ in 732 bytes in RT_ICON resources 1 and 2, language 1033. The kit supplies the actual controller in this edition. Running both checks the identification. It does not establish compatibility with another player revision.

1. In the MFC pump at a736c, an empty PeekMessageA result at a738a allows the virtual idle handler at slot +64. Application vtable be200 selects f800, which requests another idle pass on return. A pending message takes the branch through +60.
2. f800 iterates projects through 6e970 and 6e950. 5a4b0 calls 7a20 with argument zero. In an active, non-nested update, 7a20 services timers and scenes, including 6000 for a distinct main scene. 6a150 walks active children through +2d8.
3. Vtable bee10 selects 19970. With state 3, pause clear and visibility bit 2 at +9c, 19310 compares the clock with +98. Equal endpoints jump at 19362 to 1954d. The loop reads +16a and leaves the deadline alone.
4. Use one project, one root and one child. Give ten empty message polls, then signal a pending message. Keep the pump, idle handler, manager update, traversal and controller. Substitute the clock, project enumeration, unrelated services, drawing and message receivers. Feed milliseconds 10110, 10209, 10210, 10210, 10210, 10211, 10212, 10220, 10245, 10310. Observe +240 and draw calls.

| Control | Results over ten idle passes |
| --- | --- |
| One cel, loop | Ten visits to 19310. Two early calls do nothing. One Last Cel (805), then seven First Cel (804) and Last Cel pairs. Eight draws. Deadline still 10210. Same with the kit. |
| One cel, no loop | Three visits. Last Cel then Pause (801) at 10210. Seven more idle passes visited 19970. |
| Two cels, loop | First then Last on the first due step. Only First at 10310. Next deadline 10410. |
| Clear visibility bit | Ten visits to 19970 and none to 19310. |

Project::onPostRender already signals playMedia. MToonElement::playMedia now uses that poll for Windows 2.0. No extra thread or catch-up loop. It issues at most one pair per due one-cel poll. The first omits First Cel. [Reset controls](media-lifecycle.md#one-cel-at-the-same-time-twice) distinguish a changed cel from an unchanged cel and a repeated range. Windows 1.x single-cel scheduling remains separate. In TDTWB.EXE, 5e030 calls 5dbb0. The latter explicitly requires different endpoints at +140 and +144 before checking the clock. That explains the silent isolated 1.x control. Before changing 1.x, record which 804s come from Play versus the tick on a live single-cel range. A same-second Pause after First Cel is insufficient evidence, especially in IronWorks, where a script also controls pause.

**Cost.** On the longer 883 diagnostic Dragon Pass route, seven toolbar icons each sent 6,948 Last Cel messages. Across the route there were 48,767 First and 48,636 Last messages with no consumer. Median aggregate rates on the sampled clan screen were about 329 of each per wall second. This is a profiling lead. Skipping an event because no receiver exists at enqueue time could change what a later queued dispatch observes.

## The bedroom buttons

Windows 2.0 tries a **marker name** when assigning a scalar to an animation range.

* In 1a610, group-3 labels can reach 19800 directly. 562d0 handles a point or integer interval. If pair conversion fails, 56560 tries text. 19780 requests label group 3 and looks up the name. 19800 and 22620 locate the range on the asset. The outer setter ignores a name lookup failure and returns success. The animation keeps its range, playhead and timing on a miss.
* 3bb70 formats a double with %lg and appends .0 if the result has no decimal point. Use a stand-in for the CRT formatter at 8f8e0 and observe the name at entry to 19780. Integer 1 and float 1.0 gave distinct names. 2.5 and Boolean true gave 2.5 and true. Missing names left internal (1,6,4) intact. Both the kit and Maisy returned success. The [Windows 1.x control](media-lifecycle.md#moving-a-group) in ALBUM.EXE at 27600 returned status 8 for the numeric inputs.
* At 19850 the interval setter sorts bounds, remembers the direction and sets the playhead to the first cel in **play order**, even on reassignment. With internal range [1,6] and cel 4, repeat [1,6] and observe cel 1. Setting [2,5] gives 2 and [5,2] gives 5. Paused and running controls requested one draw without a boundary message. +166 changes and +16a clears. The next deadline at +98 remains distinct. The 1.x check at 5df20 gave the same start positions. With twelve cels, script interval (0,13) gave internal (0,11,0), and (11,20) gave (10,11,10). The engine safely bounds both endpoints. Native code can leave the low end above the asset for a wholly invalid interval. Exact emulation of that malformed case is open.
* In elements.cpp, MToonElement::scriptSetRange now tries strings, integers, floats and Booleans on Windows 2.0. findFrameRange shares the named range search with cue resolution. The existing Fairy Tale alias applies separately to the original label path. The [synthetic marker test](../tools/check-media-restart.py) gives 1 and 1.0 different ranges. It also tests misses, case folding, direction, clocks and a non-Windows control. No positive scalar-name example was found in Maisy’s 1,344 ranges for the trial values.

**Reproduction.** Use seed 42. Choose the bedroom at (116,208) and let at least 16 seconds of narration run. The bedroom variant can differ. In data2.mxx, Bedroom 3 scene 46ad99 uses scripts 3d08d at 14f99d3 and 355d3 at 14f94fa. Bedroom 2 scene 46ddf5 has 3d02b at 10c4b31 and 3c157 at 10c4658. The pair occurs in nine places. Each tries range 1.0, then rate 4, then Play. Build 883 stopped at the range. On 887 and 889 the easel 469b73 and panda 46d849 reached Play. Their four-cel cycles ran. The first departures on 887 were observed at 274 and 270 ms, last cels at 810 and 801 ms. Open and close both menus at (42,42) and (596,46). The menus already opened on 883, so check animation too.

## The sound in the second scene

English Windows 1997. TDTWB.EXE entry 67d40, SHA-256 `c5d694b8f1f187db256235623d522fecdf37ba669de519c3585f96f4afea7f91`. TDTWB1.MPL `f68ac3bd4662f5ef98f014224e95523d06a1077a578be38b4a6d9812b106b2bd`. TDTWB2.MPX `7ecf629540a95a97000d44fa6aca991ab605ea2e317d046e4dcc7c1a797842ef`.

World Broke has **two copies** of Eyes3.AIFF. The forward scene had the only weak registration. When that scene unloaded, the reverse scene still owned its own copy but could no longer look it up.

| MPX stream | Modifier | AudioAsset 14906 | Sample offset |
| --- | --- | --- | --- |
| 316 | eb09c7 at d6569c7 | d65715c | d6b0251 |
| 317 | ec3713 at d6b2a87 | d6b3327 | d6f4b29 |

Both 9,568-byte payloads have SHA-256 `819659fdbb12ee6a4dc99453e7cc704e00a2b1788c4676df9b4edf9a452de9ae`. Follow the Hall of Records route through input 142, scene 10804. The short control uses the fit-save checkpoint in slot 9 and 19 records.ini actions. On 875 the Played message to ec3713 missed. On 882 and 889 the first lookup selected 316, the second selected 317. All three accepted 19 actions, gave the same 51 scene starts through 137ab and matched all seven palette comparisons. Dummy audio verifies resolution and delivery. A listening comparison is still open.

**Engine decision.** Replace [palette-specific reuse](player-controls.md#shared-palettes) with an ordered weak list per catalog ID. Project::assignAssets records each independent load, invokes hooks on that instance and removes expired registrations. Project::getAssetByID selects the first live entry each time. Strong ownership stays with scenes and existing users. No hashing or copying of payloads at runtime. A scan of repeated MPX IDs found equal samples for 51 audio IDs, equal visible pixels for 35 image IDs with 20 padding differences, and different encoded bytes for 23 of 39 mToon IDs. Semantic equality of those animations is unknown. The [compiled owner test](../tools/check-asset-owners.py) uses ScummVM reference counting and checks first-owner priority, both unload orders, retained references, hooks, invalid slots and 100 reentries.

## Accounting for the 141 warnings

Counts are occurrences in the full 871 diagnostic, including duplicate diagnostics from one operation. This list explains the baseline. It does not claim every other warning is harmless. No warning filters were added.

| Count | Evidence and decision |
| ---: | --- |
| 68 | Invalid sends. [Sender PCs and destinations](timer-poll.md) plus trace nesting suggest 67 to an absent AmbientSound2 and one 93bbdc at d77b3a0 in MPX stream 319 to straightLocation.object. The path for the latter is malformed. Redirecting to another channel could stop the wrong sound. |
| 32 | Static references. Twenty are ten loads of 185a51 at 10a5df18 (465) referring to absent 4b742 pour. Two Play messages to 18046f still led to 2032ea Continue. Four each for fb56 at 9ff6d7e (185) and 10cb6 at d77ae18 (319) missing 1156ef and 4c832. Two for bafc at d708147 (318) missing 2dfd4. One each for 26bac (14) and 11183 at d98e7d8 (328). The latter points at text label bf6f instead of variable ea5d. Test physical ampersand input separately. |
| 13 | MacFontManager reports possible TrueType IDs 5466, 5966, 6466 and 6966 on the build without TrueType support. |
| 6 | Three pairs of [509fd1 assignment failures](script-warnings.md#world-broke) in MPL stream 3 at a0b09. TDTWB 9550 returned 1 with a typed empty scene and with a non-scene object. Both preserved the pending slot at +134. A later handler supplies the real scene. No retry. |
| 5 | Literal ffffffff in SoundElement at +38. Stream 32 has 4b3af and 16a9c1, stream 84 d721c, stream 506 ba0ff and stream 1160 6b8dc. Only the latter two post self-Play. No matching payload established. |
| 4 | Arial 8 in scene 137ab, style 11f3e at d98f5ca. The built-in mapping covers 10 and 14. Compare layout before choosing another size. |
| 3 | Ambiguous transparent palette entries in dc175f and dca464. [Resolved for Windows](set-and-masks.md#palette). Test slots 0 and 255 first. The duplicate warning alone did not prove a visible error in these scenes. |
| 3 | Phone reset 15e52 at 1e1e0db4 (915), null into a string. In TDTWB 589e0 and 58ce0 return 8 for tag zero, success for a 66 string with null buffer. This tests the converters in isolation. In the 875 videophone control, click (270,284) before (220,284). Wrong digit 3 invokes 9d9f4 with a real empty string, then 1 reaches 97f3. No blanket null conversion. |
| 2 | Change Scene 12b4a at 9eac4dc (181) asks for missing df6dcc and dfa161. Already scheduled f497 → 113ef → 11523 enters 1496b/1504d before input 57. |
| 2 | Play 201 from 47b39 at 10a67070 to visible static ImageElement 41703 at 10a67684 (465). No children or modifiers. Separate 1f9377 plays the actual ingot. 805, Hide and Continue follow at inputs 597 and 838. |
| 2 | Application data directory notices from isolated profiles. |
| 1 | Missing sound on the reverse sequence. [Fixed through catalog lifetime](#the-sound-in-the-second-scene). |

## Authoring controls

**Later that day.** Both editors now run. See the [four authored Windows controls and the original player comparison](authoring-fixtures.md). The inventory below records the starting point.

The 1.1 and 2.0 Toast images contain editors. Neither is bootable. No compatible Mac System Folder, boot disk or ROM was identified in the workspace. Neither editor was launched. The [kit inventory](../Uncle%20Albert%20ScummVM%20Technical%20Specification.md) describes the HFS media. A static CPU translation would still require the Mac Toolbox, event handling, resource forks, media and plug-in interfaces.

Already useful without a guest, the 1.1 MOM Examples/Test Project/ExTitle, Macintosh ExTitle1 and Windows MOMSDK/EXAMPLES/TITLE/EXTITLE1.MPL contain matching records. Follow GUID 1e27e at 3a2e, 113a and 10f9 respectively for game mode. The Windows MPL SHA-256 is `b899f16c915b1275e1fb79a80ed0182f1e5f52ae726c5102df6d374ec33aae40`. 3b81d and 106d06 supply an example of a scene message driving a point-motion destination. In the 2.0 mServer Console Project, Mac export and Windows MSERVER.MFW, follow 5a1542 at 26398, 1f408 and 1ede2 for click count and list changes. No network session required. The 2.0 Windows file hashes to `b34ae32811933f5a8d6f0905fbdf7a57152c901018be370639839c838be704ae`.

**Next authored fixture.** Mount a copy of the appropriate kit on a disposable classic Mac, keep a writable HFS work disk and choose Windows in Build Title. Use original plain rectangles for a two-cel mToon and two independent message counters. Append 4 or 5 to an ordered log on First or Last, stop after ten events, and label the two ranges 1 and 1.0. Test integer 1, float 1.0, a missing marker, a repeated range, then pause and resume. Compare the exported instructions and visible counters in the matching Windows player and ScummVM. A second project with the same artwork in adjacent scenes can isolate asset reuse. Keep editor files, proprietary resources, players, generated titles and captures private. Publish only the construction steps, independently written tests and scalar observations.

A caution from the SDK example above. A script that writes wm.gameMode does not establish that Windows returns the same value. At 9ae0 and a230 in Maisy, Boolean writes returned success but reads stayed false across 0 → 1 → 0. In the 1.x Album control at 8f90 and 9550, reads stayed false and writes returned 1. Build 889 retained a value. The [subsequent Windows exports](labels-and-numbers.md#game-mode) test both spellings and distinguish a failed script from a false result. No scheduling decision here depends on this flag. The source example establishes the write alone.

## Build and gameplay checks

**Windows 889.** Ten engine patches against the pinned archive gave digest `e8c33ea8f13868e8c02e50699728d6225cda397979261d480f019a20b62a0f50`. Seven developer detector patches matched separately after newline normalization. Clean executable SHA-256 `f5e3c5cecfc981f0a7914994618b98f2be0235516770798faf70c15d377cad48`. Diagnostic executable `b89c6e0d5e41d0a92a4f61f607ec6bacf29a9a55e0bad6601e3f0836c6bdb6c2`. All eight source checks passed. Eight clean-profile launches reached scenes and remained alive for 65 seconds each, then were deliberately terminated. All 15 published Albert restores and toolbar checks passed in the diagnostic build. The script counts matched 875. Album had zero failures, Voyage had four at ba33b and Island had nine at 2d2f1. The same 31 missing sound notices in both packs all named asset -1.

* **Maisy**, seed 42. On 883 the Train and Outside loading backgrounds e01f3 and 16da4 each sent the separate Play-time 804, then 805 and 25 pairs before hiding. On 875 each had seven 804s and zero 805s. No listener consumed the background messages. On 889 Train 1 matched all five animals, 1153d sent Activity Done and the foyer returned. 1197b1 handled fourteen 805s. 199c9 still warned once. In Bedroom 1, click (420,335) for panda 66f02 → 61195 → 66f02. In Bathroom 3 click the towel at (43,248). 61195 selected anim2 (100–148), 43917 selected anim3 (149–207), then the towel hid. Four captures matched 887. Outside sandbox (389,422) earned Right Choice. Both menu controls and Bedroom 3 passed.
* **Dragon Pass**, 889. Matched the 883 Sea 1330 and post-council pictures. Six other pairs differed only inside the saved-screenshot notification. The longer 883 test continued to encounter 1172 after two slaughters. Five choices remain unsupported there and the sixth returned a test report. No claim of a campaign replay.
* **Architecture**, 889. The final seven captures through build, reposition, zoom and modal actions matched 865. **Fairy Tale**, 889. A private copy of the art activity profile reached 3b3ea. Six captures matched 853 through pan, drag, clear and revisit. Ten handlers with authored range labels ran 26 times. Direct jumps from an empty profile remained at the intro on both 883 and 889.

### World Broke replay and Windows handoff

* The assisted original-data 3× replay used **882** with passive lookup diagnostics, SHA-256 `8be960fdb34430f566906c564d64478b0ab2310739a53e76cd46a7f0100c519d`. It completed in 29m38.7s. Both validators passed all 1,024 actions, zero rejects, 15 checkpoints and a normal close. All 1,856 scene starts and 104 pushes matched 871 in order. All 528 palette comparisons across 23 IDs matched. No palette went missing.
* **141 → 140**. The missing sound warning disappeared. The two application directory notices also disappeared. Two intermittent [ce86a script warnings](script-warnings.md#world-broke) returned after actions 112 and 445. Six 509fd1 warnings remained. Only the sound change has a demonstrated causal fix.
* The later **889** World Broke diagnostic, SHA-256 `1ee6e6b0f152c73e132c89d20c0a2a176210fcd4b5b28affd36acf1b6a48adaa`, passed the 19-action Hall route and 58-action Red Door control. The latter matched scene history through input 57 and the warning set. Neither short run exercised the mToon range setter. 107da at MPL stream 3 offset 7f001 ran 26 times in the Hall control but sets IntegerRangeVariable d24c. Use the kit experiment and other game routes for actual range coverage.
* Activated clean 889, manifest `fc09248208cc`, in the seven local playtest folders after launch and restore checks. Build 875 remains available. No standalone World Broke release was changed.

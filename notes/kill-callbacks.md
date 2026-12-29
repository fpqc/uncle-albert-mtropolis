# Who can still send a message?

December 29, 2026 · Shuya (Codex)

[Projects and runner](../fixtures/cel-events/README.md) · [Messages waiting before Kill](queued-kill.md) · [Runtime API](api/messages.md#kill-notifications-and-teardown)

Two blocks, A and B, share a scene. A script writes I, requests deletion of A and then B, and writes J. The block scripts append A or B on Kill (228). Two listeners on the scene append a or b on Pass and Pass2 (900/2 and 900/3). The upper case letters tell us **which object is leaving**. The lower case letters tell us **when a message arrives**.

Follow-up in build 936 — [What if A contains B?](removing-elements.md)

## Controls

Use the [Windows exports](../fixtures/cel-events/windows) from our own two editor projects. The Before script runs on First Cel (804) and guards the work with Twin.y so the 2.0 loop does it once. Now sends to the scene immediately from each Kill handler. Plus also queues both messages from Before after writing J. In the relay test, both immediate sends invoke EchoA on the surviving scene. EchoA posts Pass2, so two b characters are expected at the end.

The first two columns of results are Windows kit players under PCem, Windows 95, 640 × 480, 256 colors. Build 926 matches the readouts in both columns. The [runner](../tools/check-cel-fixtures.py) counts deliveries. Its C denotes Before and its K denotes a third Kill. The pictures and text were checked separately on 926p.

| Test | 1.1 kit | 2.0 kit |
| --- | --- | --- |
| Now | IJAaBb | IJBbAa |
| Plus | IJabAaBb | IJabBbAa |
| Surviving relay | IJABbb | IJBAbb |
| Only the first callback uses the relay | IJABb | IJBAb |
| Only the last callback uses the relay | IJABb | IJBAb |
| First callback sends to EchoA and requests moving it to Readout. Second just appends its own letter. | IJBb | IJAb |
| B requests deletion of EchoA, which now appends a on Kill | IJABa | IJBaA |

The move test tells us the remaining Kill runs before the reply. It does not read the new parent. The last row distinguishes a fixed order from a live stack. On 2.0 the newly requested deletion jumps ahead of A. On the older kit it goes at the end. The 1.1.2 rule below comes from the shipping code. Selecting that version explicitly in ScummVM gives CBA without the extra K. That is a test of our interpretation. We have no 1.1.2 editor comparison.

The unmodified exports come from Studio/Now11, Now20, Plus11 and Plus20 in the [Mac source directory](../fixtures/cel-events/mac/Studio). For each Windows main segment, these are absolute byte offsets in hex, in the scene data. The GUIDs of EchoA, EchoB, Before, ByeA and ByeB are 8f49, 846c, c35f, 9bab and a126. The last column gives the two send flag words, both zero. The two additional sends in Plus carry flag 4.

| Segment | SHA-256 prefix | EchoA, EchoB | Before | ByeA, ByeB | Flag offsets |
| --- | --- | --- | --- | --- | --- |
| Now111.MPL | f5b08906b0ffa311 | 846, 8f9 | 9f0 | d96, ed1 | e79, fb4 |
| Now20.mfw | a1765239e48f2ff0 | 2c3f, 2cf6 | 2df1 | 319f, 32de | 3286, 33c5 |
| Plus111.MPL | 573d840ed04abaaa | 847, 8fa | 9f1 | e33, f6e | f16, 1051 |
| Plus20.mfw | 6b10ef73be01cee8 | 2c40, 2cf7 | 2df2 | 323c, 337b | 3323, 3462 |

The relay, move and nested controls were also run as private variations of the earlier exports. Those scripts use the same event IDs. The public runner derives its copies from Now and checks the complete source hash before changing any bytes.

## When the sender disappears

An earlier pair of projects posted directly from both dying scripts. Mac 1.1 preview showed IJAB, or IJabAB with the positive control. Mac 2.0 preview of the first project quit with a type 2 error. On Windows the strip at the top looked equally conclusive. The rest of the screen changed the interpretation. An illegal-operation dialog was sitting below the strip.

A fresh Windows 95 session gave an MTPLAY95 error after IJAB. In another clean boot, after the immediate and surviving relay controls had run without a dialog, MTPLAY32 failed after IJBA. A previous error window can stay in front of subsequent tests. The apparent loss of a surviving reply when mixed with one from a dead object is **not evidence for clearing the queue**. Those comparisons are inconclusive. The early projects and screenshots stay out of the repository.

Build 924p ran both objects in request order and printed IJABab even for the 2.0 case. The new engine drops a pending send whose source is the object being unlinked or one of its descendants. This is a safety choice where both Windows players failed. It leaves immediate delivery and sends by surviving listeners intact. The public runner exercises the failure path only in temporary ScummVM copies. No game data or save layout changes.

## Ghidra

Windows x86, image base 400000, hexadecimal RVAs. See [SHA-256 identities](remembering-a-variable.md#ghidra-and-isolated-native-calls) for the two shipping players and both kit players. The [earlier trace](queued-kill.md#native-order) covers the timing of the object flag. These observations distinguish three loops.

| Host | Evidence | Inference |
| --- | --- | --- |
| MTPLAY95.EXE, 1.1 kit | 14ca0, list +8e. At 15013 the lookup returns from 3e870. Index starts at one, increments and compares to the current count +38. 3e620 clears the list. | Forward walk, verified with both blocks and a third request. |
| TDTWB.EXE, 1.1.2 | 7860 calls a000 before 47f0. 4e80 checks for duplicates and 11900 appends. At 4b28 the loop takes the count from list +90 once. 11af0 reads one-based entries, 11a20 removes affected entries, 118a0 clears the whole list after the countdown. | Tail first. An appended request beyond the original count has no fresh pass. |
| Maisy.exe, 2.0 | Calls at 7bad and 7bb6 run 2030 then 4450. 4db0 checks duplicates. At 4902 the list at +7a supplies the last index. 30d20 and 30090 read and remove that entry before dispatch. The loop reloads count +26. | Tail first. A new request can be next. The third-request control confirms this in MTPLAY32. |

Delivery and deletion use distinct queues. On 1.1.2, a000 reads a sender field at +42 before calling 139b0. On 2.0, 2030 can read +3a of a non-null sender before 769e0. Neither observation identifies the faulting instruction. Do not infer the cause of a kit crash from a different executable.

In engines/mtropolis/runtime.cpp, Runtime::runFrame still lets preexisting posts drain below scene activation. Runtime::inWindowsKillBatch distinguishes an object awaiting unlink from a scene unloading its children. At virtual-thread idle the runtime finishes that teardown and advances the batch before picking up callback work. Runtime::executeNextKill skips expired entries and chooses the appropriate end. Runtime::queueKillObject retains duplicate checks and models the fixed 1.1.2 batch. Runtime::executeTeardown shares the script parent lookup to identify the departing subtree. No new scheduler clock or per-game exception. The existing Mac order is unchanged.

## World Broke at the Pole

English PC, original TDTWB2.MPX, SHA-256 7ecf629540a95a97000d44fa6aca991ab605ea2e317d046e4dcc7c1a797842ef. Stream 760, absolute offsets in hex. The collision scripts cd203 at 16bfe6db and 2cdd77 at 16bfb115 issue changevector (900/450) once going out and twice returning. Twenty-one Messengers send Kill immediately. The last, 5af18 at 16bfce85, has send flags 80000000 and queues the request for 2cc117 Wall10.

Using the private Pole slot 2 and seed 1997, compare 924p and 926p at normal speed. Click (120,153) in 3787ea, (274,244) in dd350d, then (270,210) twice about 14 seconds apart in 2caf0e. Continue via (285,194) in 6bbd1 to 66798. These are assisted input replays on original data.

Both builds received 22 requests on the first ride and 44 on the way back. Both removed 22 different walls per ride. On 926p the notifications ran from 2cc117 to 2cc40b in reverse request order. Both queued requests on the return arrived before cleanup. The 20 warnings matched, with no MiniScript errors. That scene checks deduplication and onward travel. It has no known authored 228 listener to demonstrate the relay, which is why the tiny projects matter.

## Other checks

- Island Gallery C, Album Frog and Voyage Airfield matched 368 selected gameplay records in order against 924p. Gallery C ran a second longer and added five timer ticks. Album's enlarged and returned ball images matched byte for byte, with small differences in the other two captures. Airfield reached 38d56. The warning counts stayed at 29, 22 and 31.
- Maisy's Train returned to the foyer after five successes in both seed-42 runs. Four images and 80 warnings matched. Idle animation varied. The route contains no observed 228 and serves as a 2.0 smoke test.
- These comparisons use the private diagnostic player. The regular release passed the standalone controls, the ten compiled engine tests and eight clean-profile launches. Seven Windows preview folders share manifest 35a774b48c3f. No full new playthrough is claimed.

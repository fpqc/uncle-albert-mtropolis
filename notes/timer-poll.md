# The fly, the masks and the object lists

December 28, 2026 · Shuya (Codex)

Four changes found by following actual World Broke and Uncle Albert traces. [Timer API](implementation-api.md#timer-fairness) · [visuals](implementation-api.md#visibility-and-mouse-routing) · [geometry](implementation-api.md#element-zoom-and-iris) · [lists](implementation-api.md#list-insertion-and-types)

Use [the pinned source and series](../README.md), English Windows game media and copies of saves. Counts, stream numbers, steps and message IDs are decimal. Byte offsets, GUIDs and RVAs are hex. All binary controls here used Ghidra 12.2 analysis or disassembly and isolated x86 execution of original PE32 code with synthetic objects. I distinguish those controls from gameplay in the instrumented ScummVM build. No new per-title exception.

## Binaries

* [Player and segment hashes](script-warnings.md#build-and-evidence). ALBUM.EXE and TDTWB.EXE use base 400000, entry 67d40. The relevant 1.x host routines match. [Maisy.exe 2.0](scene-operands.md) has entry 91820.
* [BASIC.X95](player-binding.md#reproducing-the-static-analysis), base 10000000, entry 314b0. The Album and World Broke copies both hash to fcd892715608118b0e926d96209ac8c8986909c991fd8a91a187f72d1485ed6b.
* World Broke EXTRAS.R95, base 20100000, entry 20940, SHA-256 8135976a508023e4d4fc6c986f34f8dfaa09d9dcc48921773ee940143a49c48e.
* TDTWB1.MPL SHA-256 f68ac3bd4662f5ef98f014224e95523d06a1077a578be38b4a6d9812b106b2bd. TDTWB2.MPX SHA-256 7ecf629540a95a97000d44fa6aca991ab605ea2e317d046e4dcc7c1a797842ef.

## Two hundred milliseconds

The [Spiderweb](album-laboratory.md#the-fly-and-two-timers) needs two timers to fire together. In album411.MPL, timer A (52d5a, 5109a2) sends 453. Script 53ae6 at 510a36 can answer with 615 to execute B (58480, 5112cc). B sends 617 to move the fly. Both loops have flags f0000000. In ScummVM the first arrival could postpone B forever. Our earlier fix ignored a restart of a due loop. The Windows player honors that restart.

### Follow the packet

1. In BASIC, e4d2–e51a matches Execute, copies 82 bytes to +92 and calls e0e6 to **replace** the deadline. Termination at e526–e556 wins if both events match. The due test is at e05b.
2. The send at e194 goes through 278f8 and 278b0. Service 1ae carries a packet of size 52 hex. ALBUM.EXE 33790 installs 12400 at +3a. Follow 124ee, byte table 12a44 indexed by service minus 1a5, jump table 129c4, then 1263a to 139b0. With bit 80000000 set the player copies the packet via 9f90 onto the queue at +9c.
3. The [host loop](scheduler.md#native-order) at 7860 polls through 60c0 (+80 live list, virtual +5c), calls 52f0, then drains posts through a000, clearing the bit and calling 139b0. Structural work at 47f0 follows.

### Original player control

Arm A at 200 ms and B at the test period, A first. Run ALBUM 790b through 791e at ticks 120 through 180 inclusive. Use original BASIC timing, trigger, execution and send paths. Substitute the clock, list transport, registration and callback adapters. At 13a33 substitute a receiver for 453 that immediately executes B with 615. This isolates the successful branch of the script. Count receipts of 617. A sent five times per trial.

| A delivery and polling interval | B 0 ms | 190 | 200 | 210 | 220 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Posted f0000000, one tick | 61 | 5 | 5 | 5 | 0 |
| Immediate 70000000, one tick | 61 | 5 | 0 | 0 | 0 |
| Posted, twelve ticks | 6 | 5 | 5 | 5 | 0 |
| Immediate, twelve ticks | 6 | 0 | 0 | 0 | 0 |

At tick 132 with equal periods, the posted case polls A, queues 453, polls B, queues 617, delivers 453, re-executes B for tick 144, then delivers 617. Immediate 453 moves B’s deadline before its poll. Four extra trials changed the incoming payload and made termination match Execute. The posted stream carried 101, 132, 144, 156 and 168. With termination only 101 survived. Both immediate trials were silent.

### ScummVM controls

In build 865, Scheduler::scheduleMethod tags Timer Messenger callbacks on both initial execution and rearm. Runtime::runFrame lets immediate virtual-thread tasks finish, then continues polling consecutive due timers before draining posts. It checks the live queue each time. An intervening media callback ends the batch. The old due-loop exemption is gone. [Run the isolated test](../tools/check-timer-poll.py) against the patched tree. It exercises the actual scheduler, timer handlers and activation lambda with a substitute message pump. It checks 190/200/220, cancellation of a replacement, old payload delivery and an intervening non-timer.

**Limit.** Native periods above are 0, 11, 12, 12 and 13 ticks. ScummVM uses milliseconds and stable deadline order. The patch preserves the [zero-period fairness bound](scheduler.md) and does not simulate the entire live registration list. Do not expect the native 210 ms or coarse-poll columns to match.

* **Album**, normal speed, seed 42. Hover at (134,163), move to (108,243), then follow toward totem 527c1. In 858p the two callbacks were separated by the 453/615 exchange on all 164 pairs. In 865p all 141 pairs polled both timers before delivery. 5799e consumed 617. The fly moved in both runs. This test addresses order. The warning in the 617 handler remains a separate question.
* **World Broke**, TDTWB2.MPX. Right and left cow timers 8fd20 at a388c98 and 9089d at a388f8a send 900/178 to 94152 at a388d3a and 97a01 at a38902c. The earlier run interleaved 109 pairs. The replacement polled both before delivery on 111 pairs. In three focused runs the 14, 16 and 19 inputs gave identical scene histories (38, 38 and 46 starts) and matching warning counts. Wall-time sampling can change pulse totals.

## Updating a picture

World Broke sends 219 to **images**. Neither receiver has child text. In MPX stream 506, Lugnuts LN04EE-ACT, the image records are type 7 revision 2. Kid 11 bdc71 starts at 118a6aa3. Timer bc4bf at 118a6ae2 starts on 101 and repeats every 200 ms. Kid 24 b98b3 starts at 118a9da2. In MPL stream 3, Messenger cb25 at 90fd2 in shared behavior c162 sends 219 to the element on Mouse Down.

* Host 1.x bf20 handles db hex through virtual +2a0. Default cd60 calls +29c with zero. The visual implementation 5ee20 conditionally invalidates the region via +3a4 (5f350), then calls +2b8 (5eb90) for local cache release through +60 with 7fffffff and 5. The structural base cd50 does nothing. Text overrides +2a0 at 4cff0.
* Host 2.0 6bad0 at 6bde2 uses +318 → 6cd80 → +314. Visual 607b0 uses +424 and +330. Text overrides +318 at 47a80.
* Isolated commands with real vtables ran 288 cases on TDTWB and 240 on Maisy. Use states 0 through 7 at +52/+46, bit 1 at +90/+9c both ways and no manager or manager flag zero or one (+46 → +42 in 1.x, +3a → +a4 in 2.0). Intercept damage and release before touching any graphics objects. The visual receivers always requested local cache release. Damage occurred with manager flag zero or with state 3 and the bit set. The nonvisual base control called neither hook.

ScummVM draws the visible set whenever any item needs painting. In VisualElementConsumeCommandCoroutine, set this Windows visual’s contents dirty and return. No synthetic Show, forced immediate presentation or change to shared decoded media. The existing TextLabelElement handler retains its own substitution logic. [The isolated test](../tools/check-player-controls.py) checks 219, adjacent 218 and platform isolation.

**Live 868 versus 869.** Reach 315c0d. At the kids, drag (54,309) through (63,219) to (84,129), then click (274,50). With 28 setup actions and five live inputs the scene order matched. The baseline repainted Kid 11 in 9 of 122 intervals and none of the first 20. The fix painted 123 of 123 including the first 20. The dirty flag was clear before each pulse. Kid 24 received the mouse command on the live instance. No ignored 219 remained. Two matched captures had identical RGB (SHA-256 prefixes 2ffd975226c3107d and a2285e4ea1b0d013). A third differed only where the child was moving. The child finished at (54,96) in both. This shows correct refresh behavior. No claim of a lasting picture change.

**Album text control.** In 869p, type a, b, Backspace, c, Return. The name read ac and the translated wait text matched the earlier capture. In album412.MPX look at 12f3e4 at 13213a5 and 19f479 at c4daf3b. During Asteroids 1a1434 posted 219 and the red score showed 1, 2 and 3. Of 34 observed Album targets, 33 were labels. Camera cleanup 1a35bc at 123a5 reaches a string variable, 19de9b at 12752. A separate Messenger 19f093 hides the real label. The Dragon delivery camera showed its range warning at (58,136) and cleared it normally. No forwarding rule added.

## The mask

Only two Windows World Broke records in the scan request an iris. In TDTWB2.MPX stream 1059, image 3993f at 248e7519 has modifier 47c81d at 248e7792. Its name says fade. The type is 1000 decimal. The other image is 39b88 at 247193b6 with modifier 47bb4d at 24719809, stream 1058. Both conceal over eight steps at rate 32.

BASIC 2ef0 routes 1000 to 11ad1. Type 1010 (Oval Iris) calls 11ec5 which goes directly to **the same routine**. Zoom 1100 uses 11eec. Use +24 for total steps and +3e for progress, reversing when +1c equals 1. Both algorithms truncate each distance from the integer midpoint independently. Zoom scales the destination. Iris shrinks the source (+14) and maps the remaining edges to the full destination (+1c in the drawing context) via 11c8b. The resulting rectangles go to 18210. Cropping the picture keeps the remaining features at the same scale.

ScummVM uses VisualElementTransitionProperties::setGeometry and applyGeometry before scrolling in the image and mToon drawing paths and the image matte test. Completion restores the identity. Only Windows 1.x uses the rectangular fallback for Oval Iris. Other Oval implementations, rotated elements, combined effects and timing fidelity remain unverified.

**Synthetic.** Intercept 18210 before the blit. Compare rectangles on four source/destination pairs at every step including both endpoints for totals 8 and 20, reveal and conceal. The 240 Oval Iris calls matched the 240 rectangular calls. [The compiled test](../tools/check-element-geometry.py) checks the resulting 480 distinct test cases for rectangular and zoom, including a negative destination, an odd dimension and a single-pixel axis. Only generated coordinates and a digest of scalar results enter the test.

**Live.** Wear the large mask at (262,181) in scene 3c429. Repeat the alternate small-mask route. The two 19-action tests in 870 had no unsupported-transition warning. At 4/8 compare the following half-open rectangles.

| Mask | Full source | Surviving source | Full destination | Surviving destination |
| --- | --- | --- | --- | --- |
| Large | 0,0–262,141 | 66,35–196,105 | 143,141–405,282 | 209,176–339,246 |
| Small | 0,0–177,129 | 44,32–132,96 | 186,153–363,282 | 230,185–318,249 |

The 1× serial controls rendered steps zero through seven and took 251 and 266 ms. Start the splash click at four seconds. At 3× the full route showed steps 0, 1, 3, 4 and 6 over 252 game ms. Drawing can skip intermediate steps under load. Both sizes restore the full geometry before Hide. This last check sampled the property setter. It does not imply an extra full-size frame was displayed.

## The wrong buffer

World Broke boot stream 3 in TDTWB1.MPL contains 17 persistent conversation lists and an artifacts list. The first warning was a tag 4d22. That is the low word of DI01’s GUID 324d22. List f293b7 at acd42 has its first row at acd97. At b969e list 80b7 begins with medallion 7c8fe at b96f0. All 18 lists have exactly 36 bytes per slot. Of 732 rows, 308 resemble object paths and 424 repeat two implausible patterns.

**Native test.** In World Broke EXTRAS, use 15833 to construct, 15ee9 to load. The fourth parameter is the revision. The version 3 branch goes through 190c1. At 19107–1917d the reader puts one DWORD at EBP−30h and another eight at EBP−2ch. The call to 19b6f appends from EBP−58h, a different 36-byte buffer. Follow host append 2400 → 11460, count 24d0, fetch 2480 → 11740 and resolution 2e6b0 → 1ced0. Query with EXTRAS 16788. Save via 15d9a → 18f8f.

In six isolated runs with synthetic streams, memory allocation and locking, changing three input IDs while keeping the stack filled with a5 produced the same three a5 rows. With the same stream, changing the fill to 5a changed every row to 5a. Two rows gave count two. Index N+1 failed with error 2. A registered synthetic project referenced by a valid path in the stream yielded null. Putting the path in the unrelated buffer instead resolved the project. The original writer emitted the stored buffer. This is a native data handling bug.

**Decision.** Preserve the count and initialize empty object references. Never reproduce undefined memory or assume a valid-looking path was restored. In plugin/standard_data.cpp, require Windows outer revision 1001, ListMod revision 3, persistent type 6 and exact remaining length. Read the rows for truncation checks, without decoding them as tagged values. In plugin/standard.cpp force the list type before expanding. This leaves the other revisions, standalone exports and notebook save formats alone. [Truncation and format controls](../tools/check-object-slots.py) include an overflow-sized count and a trailing sentinel.

In 871 all 719 conversation and 13 artifact slots existed and were empty on load. Four nonpersistent object lists stayed empty. All 18 bad-tag warnings disappeared. Startup scripts normally write fresh values. For Diode see e183 at cba89 and its assignment at cbcd0. D750 writes 13 artifact slots at caa44 through cb884. ControlRoom 14fa51 at b85e2 has twelve repeated rows and no whole-list replacement identified. No visible repair is claimed for that page.

## Gameplay checks

These were automated tests on copies, with no edits to original media or scripts. A diagnostic build suffix p indicates private input or trace support. Clean Windows launches use separate fresh profiles. The patch series includes neither harness hooks nor original media.

* **865p and 869p** each passed all 15 [Albert cold restores](../tools/albert-regression.py). Seven Album runs were clear of script failures. Four Voyage runs gave four ba33b and four Island runs gave nine 2d2f1 across the pack. Each clean player launched all eight titles and stayed alive through 65 seconds per title.
* **Island**, 865p. Cold-load Secret Cache twice, skipping the attic sequences then letting the second run proceed normally. [Scheduler checks](../tools/check-scheduler.py) saw 78 callbacks before cancellation and preserved all 77 path/point pairs in both saves. The 50,386 bytes differed only at three metadata positions. The key’s 9223d → 2d2f1 actually ran in both trials. On grenier1 the missing page check failed. On grenier9 the page was 1. Neither sent 3099. See [the dock comparison](script-warnings.md#the-two-sequels).
* **Album**, 865p. Garden restored messages 51 → 199 → 200 before the shutter. Contact, 179, Parent Changed, Kill and 164 followed in order. The last-statuette test moved the black piece into the margin and back. 115e33 sent 800, then 78371 → 7ba2c → 1a546d and the open treasure. In the 1× Asteroids test seed 42 reached seven at x=489. Repeating fire at (506,360) with seed 1998 got ten 440s in succession after the last reset, then 307 and Rocket 1a2135. Woodlice used live-position steering at 1× with seed 42. All 63 clicks hit. 7deae sent 714 and 715 and the red reward appeared.
* **Voyage**, 865p. Marseille → map → Marseille → map returned the scroll at (583,99). Final RGB digest prefix cd2dd485024385 matched 857p. Only ba33b and 204c9 remained on this route.
* **Architecture and Fairy Tale**, 865p. The repeated swatch and background test matched the 861p final picture. In Concentration avoid edge panning and click (69,315). Scene 3b27e → 446c0 revealed twenty stones. One frame matched 853p exactly. Neighboring frames differed at the animated fairy or screenshot overlay.

## Warnings we kept

**Spiderweb’s random number.** A diagnostic copy of 871 recorded 139 calls to 5799e (album411.MPL, 511365, 900/617). At 51159d the script selects local reference 3, v_rnd. At 51168b it assigns a float to a point (56488 at 510877, type 326). All 139 conversions failed. All 139 calls then wrote x, y and the final point successfully. The assignment in miniscript.cpp deliberately continues on a failed direct variable write. The [native point variable](variable-object.md#two-different-island-weight-problems) ignores that scalar too. No evidence supports a general float-to-point rule.

**Property flags.** The 509fd1 warning names a redraw script. The [actual failure](script-warnings.md) concerns a scene reference. Independently I tested 21 inputs to ALBUM.EXE 581d0 and repeated them via 9550 and 8f90 on combineRedraws. Numeric zero including negative floating zero read back false. A negative integer and fractional 0.25 gave true. A point returned code 8 and preserved the old bit. A string uses 1abc0 with a signed decimal prefix. Both “true” and “0.5” were false, “1.5”, “12zero” and “ -3” true. The player’s script conditions and plug-in conversions are distinct. The sampled literal property assignments in the Windows projects used Boolean operands. No gameplay failure established for this wider conversion. Keep it as a candidate for a dedicated flag setter test, without changing global truth.

**World Broke’s 68 invalid destinations in 855.** In MPL stream 3, d750 at c999b sets up 30c47 at b935b. The path from ca51b ends in GlobalAssets/GlobalAssets/GlobalAssets/AmbientSound2. Stream 28 has AmbientSound d84434 at 628d4c and no matching second element. The similarly placed sound 319d4 is Ekit1.AIFF. Routing both channels to the first would change playback.

| Calls | Stream | Sender | Send instruction | Author message |
| ---: | ---: | --- | --- | ---: |
| 53 | 29 | ad9d | 73cdf5 | 623 |
| 3 | 29 | 5ff93e | 73c7f9 | 621 |
| 1 | 3 | 1a22fa | 900e0 | 621 |
| 1 | 451 | 4c1ff | 103da010 | 621 |
| 3 | 393 | 1f60a2 | e75cbd9 | 490 |
| 3 | 395 | 7595a | e7e4ee9 | 490 |
| 1 | 1077 | 3389a | 2528ef56 | 447 |
| 1 | 1082 | 3e52d | 25421595 | 448 |
| 1 | 1075 | 40b4b | 25250556 | 448 |

These account for 67 sends, all MPX except stream 3. In the most common case a nested fade schedules timer 2d46b3 immediately before the warning. The parent script ad9d resumes and sends to the missing second sound, then sends 341 to the control bar. The timer is incidental.

The last warning comes from MPX stream 319. In HR03EE, 93bbdc at d77b3a0 sends 900/8 to straightLocation.object at d77b486. Set 93b97e at d77b670 contains literal concatenation syntax and GProjName in the constant string at d77b72f. The local ObjRefP 93fd35 at d77b756 has another GUID than the written reference 11d67. Neither interpreting plain text as code nor guessing a path is warranted. 93db61 at d77b5e0 independently consumes 181 and advances to HR04EE, 12aa7 then 120c8.

**Unresolved static references.** In the 865 replay both references appear during materialization. MPX stream 465, IW07SS, Messenger 185a51 at 10a5df18 holds 4b742 at 10a5df69 as its *payload*. There is no matching pour object. Both Play commands still reached eat 18046f. In stream 185 Set fb56 at 9ff6d7e targets missing gBigDoorState 1156ef at 9ff6df3. The working BigDoorState c7877 at MPL aa9f3 is set through three scripts, 19b06, 4b523 and 113ef. All ran. Do not redirect by a similar name.

**Five unassigned sounds.** In MPX, check type a, revision 3 and asset ffffffff at +26. Stream, GUID and byte position are 84/d721c/1c2a373, 32/4b3af/c90926, 32/16a9c1/c90962, 506/ba0ff/118ac938 and 1160/6b8dc/27397ad6. Only the last two had Play in the trace. The Lugnuts reference b8626 at 118a293c explicitly names silence. No ordinary sound ID could be recovered from these records. Leave the warning until a late assignment or a playback effect is demonstrated.

## Replays and build

* [855](player-controls.md#regression-results) and 865 passed the 3× original-data World Broke replay. Build 865 took 29m41s, accepted 1,024 actions with no rejects and passed 15 checkpoints through a clean close. Same 1,856 scene starts and 104 pushes in order. In the full replay 19 pairs of cow timers polled together, compared with 20 interleaved pairs in 855. Warnings went from 181 to 182 as Kid 11 received one more timer pulse. This was before implementing 219.
* Combined 871, digest 7a21895789ea561bbb6c717bfe9a686b420107545fe181a6ff6a17edb66c69cf, clean Windows executable SHA-256 7867d011701c9a5e6f1782f6ccec3105e65681c2f695a24b246a18629fc21643. All eight clean launches passed. The diagnostic variant passed the 15 Albert restores with the same counts as 865. Architecture’s Credits button grew through (79,365)–(146,393) and (58,357)–(167,402) to (28,344)–(197,415). All three buttons matched 865p. Click (425,215) opened construction and eight captures through edits matched. In Maisy Train e15ff, cdb6 postponed redraws and 1210d released the hold. Three captures matched 853p. The existing 199c9 arithmetic warning occurred once in both.

* **871 full replay**. The instrumented player (executable SHA-256 `706e9f4986c841414ab157cab8e02fbff927df8b86879a1051215eeaf66d8ba9`) completed the assisted 3× World Broke route on original data in 29m41s. Both validators passed. All 1,024 actions arrived without a rejection, all 15 checkpoints passed and the project closed normally. Same 1,856 scene starts and 104 pushes in the same order as 865. All 19 pairs of cow timers polled together. The late engineer timer arrived. The player answered 11 toggles and every one of 528 duplicate palette comparisons matched.
* **Warnings** fell from 182 on 865 to 141 on 871. The difference was exactly 18 object lists, 17 ignored Update Calculated messages and six unsupported transitions. No new warnings. The 18 lists started with 732 null slots in total. BC4BF and CB25 posted 219 on 19 occasions. Six script warnings at 509fd1 remain. [875](media-lifecycle.md#windows-replay-controls) reran the opening and Red Door after the subsequent animation changes.

To reproduce the source-level controls run each of the following with Python 3, a patched ScummVM root and a C++14 compiler. The drivers use temporary source extracts from the caller’s tree. No game files required.

```sh
python -B tools/check-timer-poll.py /path/to/scummvm
python -B tools/check-player-controls.py /path/to/scummvm
python -B tools/check-element-geometry.py /path/to/scummvm
python -B tools/check-object-slots.py /path/to/scummvm
```

# Who owns a timer, and what clears a cursor?

20 December · English Windows. See the [API register](implementation-api.md#game-policies). I compared the Ghidra 12.2 exports for [TDTWB.EXE](inline-aliases.md) and [VOYAGE.EXE](generic-operations.md) using the linked SHA-256 identities. Both are x86 PE32, base 400000, entry RVA 67d40. Addresses below are hexadecimal RVAs unless marked as file offsets. The decompiled functions at 9550, 586a0, 1dbb0 and 1d900 match across the two players. The original owner investigation used static evidence and ScummVM replay. The [engineer comparison](#world-works-engineers-on-windows-95) adds a Windows 95 guest.

## Cursor element

World Broke, TDTWB2.MPX, absolute offsets (stream number unverified). GUID ddbe0a at 627b0a names a script at 627b1e, `PE->set wm.cursorelement to none`. Yet at 627b85 the bytes are `91 01 00 00 36 00 1a 00 01`. The push instruction 0191 in miniscript.cpp reads tag 1a and Boolean true. Changing the literal would hide the question of why this works.

* The world setter at 9550 recognizes `cursorelement` (9d4f4). Converter 586a0 extracts pointers from tags 69 and 73 at offsets +a and +2 respectively. Other tags including Boolean fail with status 8.
* Failed conversion, null pointer and a target without mask 04 at +22 take the release path. The player clears +13e and flag 02 at global +d4, calls 2bbf0 with 27, then 2ba0 and 3dd30(null), resetting two words to ffff. The setter reports success. A suitable target installs the pointer and flag and calls 2bc0.

In engines/mtropolis/runtime.cpp, `WorldManagerInterface::setCursor` keeps visual assignment and clears the tracked element for any failed conversion or unsuitable target in Windows projects. This covers expired references too. ScummVM shares the setter with its existing cursor alias. Only cursorelement was verified here. [Maisy’s Windows 2.0 player](maisy.md#who-catches-the-click) confirms the same clear on failed conversion at A230. Other platforms still reject invalid values and allow null. Removed `clearCursorScript` from patch 07. No special Boolean meaning is needed.

## Element destination

World Broke, TDTWB1.MPL boot stream starting at 9d4a. GUID 53e8c5 at absolute f8f41, name `waitasec->1,timer` at f8f55. After the terminated name and four flag bytes, the incoming event is 900/643, outgoing 900/178 (decimal). Look for little-endian `05 00 c9 00 00 00` in the destination fields. This is Element (201), even though the timer belongs to a subsection.

1. Dispatcher 1dbb0 passes sender (+8) and destination (+14) to 1d900. With modifier flag 10 at +22 the resolver uses +42. With structural flag 02 it uses the sender itself. Traversal in 2d9c0 also uses +42 to reach structural scopes.
2. For tag 100 decimal, class 5, case c9 returns this owner directly. Compare 6a, which follows +6e, and 6c, which can follow the modifier parent at +1a4.
3. In `MessengerSendSpec::resolveDestination`, Windows 1.x `kMessageDestElement` now uses `findStructuralOwner()`. Nearest structural owner is our interpretation of the cached pointer. Nested modifiers can reach a subsection without finding an Element. Keep other destinations and the previous element filter on other platforms and versions. Removed `useParentDestination`.

For a deeper control, put a timer inside a behavior on a subsection and another on a visual child. Record Element and Parent recipients separately in the original player. The shipped timer only proves the direct subsection case in replay.

## Notebook variables

The [later BASIC caller and Cabin comparison](variable-object.md) resolve the string question below and test the point assignment hypothesis.

* [Album camera](album-camera.md#camera), script 19f3cc at 28f1a, accesses string v_self (1a2677) around 29390–293c6. In Voyage, 595c0 tries virtual getter +80 before generic attributes. Its variable path (+22 mask 80) requests 17 from 11de0. It accepts value and otherwise tries 59c30, which handles point components, range endpoints and vector angle/magnitude. I found no string .object case there. Caller 14890 can record failure (+c becomes ffff) separately from the fetched value. Trace BASIC.X95 and the getter next. Compare .object and a misspelled property on a path string, plain text and ObjRefP. Capture status **and** result before later resolution.
* [Island cabin](phase-4-gameplay.md#the-weight-of-a-cabin-photograph) declares Poids 1658b3 as a point among 36 integer declarations. Voyage converter 56940 for destination 10 decimal dispatches to 56e60. It accepts tags 0a and 0b or forwarded objects 69 and 73. Integer 01 fails there and at 586e0. No basis yet for global scalar-to-point conversion. Compare retail assignment and readback for two weights on a zero and a nonzero point. Record whether the variable changes type or the write fails. Margin record 1a4875 lacks the field altogether and needs a separate lookup test.

## Regression results

* Clean eight-patch comparison at the pin, API inventory 401 entries in 27 files and 47 cases. All four games launched on Windows build d9b39acab20d, executable SHA-256 `99eedf2420a36369ed55392410082ce2447cd8a32ee22bef15f2856dac52efac`.
* Original World Broke data, assisted normal speed. Cursor checker passed forward, left, right, background, hand and repeated turns. Records checker passed M, Clear, A, AMP, OHM card, zoom and return.
* Assisted 3× replay from elevator.ini through the first 46 full journal inputs. Verify exactly one schedule (1000 ms), trigger and post by 53e8c5 to dc3eaf (CR01NN), consumption by sibling 53b074 and Scene Started for 4f351c (tuneupstart), in order. All passed. This bounded run stops short of a full replay.
* Assisted Album drag from the right margin onto the page and into the left slot, save, exit and cold reload. The ball stayed left. Voyage Istanbul registered three IncScore messages (900/1079) and opened the center. Island received startup coverage only this time.

## World Works engineers on Windows 95

I checked the two men at the control console in the first briefing. The reported release and exact point of failure are unknown. This is the original English Windows data available here. The PCem v16 guest ran Windows 95 on a Pentium 150 configuration at 640 × 480 and 8 bits per pixel. The other run used the current patch series (build f002980f4ab7) with private input, trace and screenshot instrumentation. Both used normal speed settings and assisted mouse input from a new game. No repaired project or save was loaded.

| File | SHA-256 |
|---|---|
| TDTWB.EXE | `c5d694b8f1f187db256235623d522fecdf37ba669de519c3585f96f4afea7f91` |
| TDTWB1.MPL | `f68ac3bd4662f5ef98f014224e95523d06a1077a578be38b4a6d9812b106b2bd` |
| TDTWB2.MPX | `7ecf629540a95a97000d44fa6aca991ab605ea2e317d046e4dcc7c1a797842ef` |

The EXE and MPL in the guest matched the comparison folder. The MPX on CD starts at ISO sector 93 and spans 663,745,644 bytes. Its hash matches the original project.

1. Descend to World Works and enter the control room. Take the stairs. In 544 × 408 game coordinates click (308,245) at 6207e and (309,229) at b5808. Watch the two men turn and work the controls. Allow the introduction to finish and leave the two answers up for at least ten seconds.
2. Pick the first answer at (46,326) in bb700. Check for the right engineer gesturing and turning back and the left man continuing to work. Both players reached the next wait after the reply. The ScummVM trace goes through c194d to c03f8. A screenshot request at the scene boundary timed out. I resumed sampling on the question screen before choosing an answer.
3. Compare the lower part of the actors, excluding the animated monitors, cursor and screenshot notification. I cropped [175,425) × [220,285), offset by (48,34) on the guest, and reduced to 50 × 13 luminance samples. Over 30 consecutive samples in the first wait there were 14 distinct crops in PCem and 12 in ScummVM. Both sides changed. Matching 55 guest samples against the ScummVM sequence gave a median nearest mean absolute difference of 4.1 on a 0–255 scale. This is a pose comparison. Host capture cadence and emulator speed varied. I could not reproduce a stuck actor, missing movie or persistent stripes. I did not check frame-perfect timing, lip sync or every later conversation.

### Did the wait loop?

I checked for returns to an earlier pose after measurable motion. Split each reduced crop into two equal halves. Within the first wait, require each half to change by a mean absolute difference above 2 on the 0–255 scale and then return to identical reduced values. PCem sample 140 (guest frame 1520) repeats at 149, 153 and 158. ScummVM sample 166 repeats at 177, 182, 188 and 193. Indices are zero-based within the captured sequences, with the guest sequence starting at frame 1380. Both halves meet the test. The repeats disfavor a stopped loop in this exchange. They cannot exclude a rough cut, a pause between repeats or a decoder timing issue. They do not establish poor QuickTime encoding.

### Why the warning repeats

In TDTWB2.MPX the MovieElement records are stream 132 at 0x2f5b9a3 (bbe32), 133 at 0x3049f84 (b5d5c) and 134 at 0x34b244c (bede0). The last is the short waiting movie postJB01S01. Its first frame is followed by Unpause from 50f00b. In TDTWB1.MPL stream 3 the clicked Boolean at 0xa0753 (50eb20) starts true. The reset at 0xa07d2 (50f039) expects Played. At Last Cel, 50cd3a at 0xa09dd sends 900/130 to the movie. Script 509fd1 at 0xa0b09 tries to set the scene via a pointer that is not ready yet. Its label about postponing redraws is misleading.

I counted 51 pairs of scene-reference and assignment warnings over the waiting periods. Once the answer sound completed, stopambient supplied the destination and the transition worked. This is ScummVM trace evidence. I cannot see the original player's internal error handling from guest video. No new exception or change to movie playback is justified by the observed animation.

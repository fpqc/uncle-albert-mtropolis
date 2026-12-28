# Windows keyboard dispatch, dissolves and notebook guards

Three decisions came out of the December regression pass. Move paired key delivery into the player, replace a stopwatch estimate with the Windows pattern clock, and keep the forty-photo policy tied to the affected scripts. See the [game policy register](implementation-api.md#game-policies) for the resulting counts.

## One key, two trips through the scene

In the English Windows Fairy Tale journal, type `abc`, Backspace, `d`, Return, `ef`. The result should read `abd` on one line and `ef` on the next. The old patch sent a second message directly from one specific modifier. That helped the [journal script](alienwriter.md) but could never reach a second listener or notice that the first message had changed the scene.

In **FT_2.MPX**, scene 43284, the two Get Chars records are adjacent. Offsets are absolute bytes, IDs hexadecimal. Both are type 302 revision 1003, Any key, no modifier requirement.

| Offset | GUID | Flags | On |
| --- | --- | --- | --- |
| 3F29FFD | 4697F | 90000000 | Down |
| 3F2A081 | 42F9C | 88000000 | Repeat |

The first sends Jrn_AddChar (900/147). MiniScript 4065C, AlienWriter 452D7 and MiniScript 46031 edit the buffer and caret. On the PC path one control character sets bDel or bRet. A second clears it and completes the edit.

### Retail evidence

In a disposable Windows 95 guest at 256 colors, open a blank journal entry on pages 71–72. A guest pilot posted messages to the player window, allowing a character message to be separated from a key press. These are observations of the display, not counts obtained by tracing the guest messenger.

| Input | Visible result | Private run 56428, frame |
| --- | --- | --- |
| Type abc | abc and caret | 1117 |
| Send just WM_CHAR 8 once, then once more | abc, then ab | 1157, 1194 |
| Ordinary C, Backspace, D, Return, E, F via the guest message loop | abd and ef on separate lines | 1242 |
| Repeat Backspace with the previous-state bit set, no release | ef becomes e | 1274 |
| Send just WM_CHAR 13 once, then once more | Caret stays after e, then moves down | 1363, 1395 |

### Player evidence

Ghidra, x86 PE, image base 400000. SHA-256 of FAIRIES.EXE is `a3909edb9aa42840faaa4402fbc0f2bc1baef9f45f07fbc95da9ab01de6731af`. Maisy.exe is `a72b353d62932da2f273c495c6df4fc7bb5fdb1de035984bd446951fe218c5b0`. Use file offsets for the MFC tables below and RVAs for functions.

| Player | MFC table | WM_KEYDOWN | WM_CHAR | Common routine |
| --- | --- | --- | --- | --- |
| 1.1.2 | 8AC38 | 25570 | 260A0 | 257A0, scene virtual slot +218 |
| 2.0 | C94E8 | 88D50 | 89940 | 88FA0, scene virtual slot +294 |

In 1.1.2 the ordinary down handler explicitly covers Backspace and Return. The translated character takes a second path. Extended Return maps to 3, ordinary Return to 13 and Backspace to 8. The event carries timing and state including the previous and transition bits. Release (25B80) takes a single path. In 2.0 the ordinary down handler drops these special cases. System keys have separate handlers. The evidence does not justify duplicating Ctrl or Alt combinations, all printable keys or releases.

The 1.1.2 code range [25570,26220) hashes to `ddac95d07e007730b8ca18cff3a638c4c7171a19a2378611026fc4008a988716` in FAIRIES.EXE, TDTWB.EXE, MTPLAY95.EXE and the three Albert players. The 2.0 range [88D50,89B80) hashes to `f4ad77b986fb30d430cbbadff561cea918477ef771905982b0b765a9ceaca8c3` in Maisy.exe and KoDP.exe. Map each range through the PE section before hashing.

### ScummVM

* MainWindow::onKeyboardEvent queues the normal event and, for those Windows 1.1.2 keys on down or repeat without Ctrl or Alt, a character pass. Runtime::runFrame collects listeners afresh for each. Only the physical event reaches raw subscribers such as editable labels.
* KeyboardMessengerModifier::checkKeyEventTrigger supplies keypad Enter byte 3 on Windows. The GUID test and second send in dispatchMessage are gone. This models observable delivery. Native layout translation, IMEs, system keys and a physical keypad remain separate tests.
* In instrumented builds, 4697F sent twice for each control key and once per typed letter. The test string survived page turns and reopening in a new process. In Maisy’s exterior scene 6425, Return reached 48F2 and 3069 once each. Backspace and Escape each reached 48F2 once. These checks use scripted key input. The World Broke replay uses only the pointer.

### The place where two passes break a new game

The first generic implementation (826) let an editor see one physical key but still gave the project two passes. In Voyage and Island, scene 73BA7, click (312,256), type `ab`, Backspace, `c`, Return. The text was correct. The new profile was not.

| English Windows | Disable Edit 30B889 | Validate 306A6E | Name 73064 | Style alias 81B6D |
| --- | --- | --- | --- | --- |
| VOYAGE2.MPX | 808F26 | 808FA0 | 80821C | 808260 |
| ile_myst2.MPX | 5CF7D4 | 5CF84E | 5CEC58 | 5CEC9C |

Both keyboard records select code 13 on down, flags 10000000. BASIC.X95 RVA BD34 tests the key, modifiers and state. A blanket distinction between Any and named keys would miss the cause. On the first validation 7165A requested find_new_name. The second found the name it had just made. Voyage tried to load missing files, skipped the 21-variable factory SAUVE, dedication and film, and opened a spread without navigation or a toolbar. Clicking OK on the same build, or pressing Return on 792, worked.

I used the English Voyage CD and unmodified player in PCem under Windows 95 at 256 colors. In a disposable guest, posting letters directly to the player view after clicking the field left it blank. In a second guest I used mouse and keyboard events through the guest OS and queried the focused window from its input thread. Before editing it was AfxFrameOrView40s. After typing it was **Edit**, with black letters on white. Return restored focus to the player view and the Jules Verne dedication appeared. Private frames 185, 438, 473 and 507 in run 37560. This establishes focus and outcome. The exact native count of internal keyboard callbacks is inferred.

In 831 the keyboard signaller identifies subscribed text editors explicitly. Check focus at key arrival, before a Disable Edit message can remove the listener. With an editor active, omit the additional character pass. Other keyboard clients do not acquire focus by subscribing. This preserves the journal script, which draws its own caret.

The same test caught a display problem. The name alias points to style 1118BF at VOYAGE1.MPL D3CED or ile_myst1.MPL 88CDA. It requests black on white. Palette 6A6 has black at zero and (255,255,247) at one. The ordinary indexed blit had copied glyph mask value one directly onto white. TextLabelElement::render now clips and maps nontransparent generated glyphs through the global palette on indexed targets lacking a local palette. Graphics::crossKeyBlitMap checks transparency before translation so ink may use index zero. This does not change pre-rendered bitmap text or implement all text style colors.

## The retirement photo

The old World Broke rule shortened one pattern preset to 450 ms based on a video. The original English Windows **TDTWB2.MPX**, stream 1020, record at 22F1DCB4, GUID 420CBD, type 26C rev 1001, length 73, encodes pattern 1030 decimal, direction 901, steps 8, rate 200000. A scan of both project segments found 213 matching pattern/step/rate triples among 272 scene transitions. That preset affects far more than one photo.

The clock lives in **RESOURCE/BASIC.X95**, x86, image base 10000000, SHA-256 `fcd892715608118b0e926d96209ac8c8986909c991fd8a91a187f72d1485ed6b`. The same binary ships with the three Alberts, Architecture and Fairy Tale. Ghidra gave the following path.

1. RVA 2F420 initializes type 26C. The dispatch at 2F7F4 branches on type at +1C. For pattern 406 hex it calls 6EB4, passing the callback E9F0 through E600. Random dissolve takes 6E88 and a different callback. Fade takes 2DFD0.
2. E600 takes the steps at +22 and divides the 32-bit value at +24 by 100000 using integer division. E9F0 substitutes 64 steps for zero or over 64. Group size is floor(64 / steps). Each table entry selects a position repeated across an 8×8 tile. Each complete group triggers a screen update and a hold, **including the last complete group**. A partial tail is drawn without an extra wait.
3. At EA50 and EC04 the clock is floor(timeGetTime() × 6 / 100). Each deadline is relative to the current tick after the previous wait. The stored value is a delay per group, in hundred-thousandths of a 60 Hz tick. Time spent drawing, host load and starting tick phase affect elapsed time.
4. Table RVA 39040 matches all 64 positions produced by transposing ScummVM’s existing 8×8 ordered dither. Generate that order with OrderedDitherGenerator. No table from the game is needed.

| Example | Steps | Stored value | Group size | Waits × ticks | Nominal ms rounded up |
| --- | ---: | ---: | ---: | ---: | ---: |
| Retirement photo | 8 | 200000 | 8 | 8 × 2 | 267 |
| Another World Broke preset | 8 | 187500 | 8 | 8 × 1 | 134 |
| Common Albert pattern | 16 | 600000 | 4 | 16 × 6 | 1600 |
| Albert pattern with a remainder | 20 | 666666 | 3 | 21 × 6 | 2100 |

SceneTransitionModifier::consumeMessage computes the nominal duration for Windows 1.1.2 patterns. Render::renderSceneTransition shows one group immediately, then advances on the existing frame clock. Runtime copies the finished frame, including any tail. This avoids busy waiting. It can skip intermediate groups on a slow host. The optional World Broke linear blend retains its own interpolation over that duration. Other paths retain the old effective division by 100. The old switch inspected the default effect before assigning its type, so its other divisors were unreachable. Investigate random and fade independently before changing either.

Run `python tools/check-pattern.py` for 536 scalar cases and the order digest. Append local BASIC.X95 paths to compare the generated order to each binary. This is a model test. The gameplay checks below exercise the compiled player. The old 450 ms video estimate includes costs that the delay calculation alone cannot establish. For an exact wall-clock comparison, capture the same shop click in a guest and count updates separately from the interval between clicks.

## Thirty-six comparisons

The [notebook policy](implementation-api.md#forty-photo-slots) addresses a project script and persistence mismatch. No general rule about comparison operators follows from it. A script may also compare other values that happen to equal 40. The old hook used the union of shutter IDs across all three projects.

Run `python tools/check-notebook-sites.py "Album Playtest/game" "Voyage Playtest/game" "Island Playtest/game"` on the [verified media](../tools/windows_player.py). The checker has the absolute offsets, revision and GUIDs. It parses instruction lengths and the reference table. Only count comparisons immediately preceded by a local reference to nbre_max_photo. Ordered opcodes D4, D5 and D7 mean ≤, < and > respectively.

| Project | First segment | Second segment | Shutter instruction ordinals, zero-based |
| --- | ---: | ---: | --- |
| album41 | 3 | 7 | 132061 at 20 only, CD28E at 22 and 58, 18B7D5 and 2C5DE at 26 and 62 |
| voyage | 2 | 13 | 1BB184, 106AE, 2C5DE, 5264D, 18417 and A0A62 at 22 and 58 |
| ile_myst | 4 | 7 | 15F16, 888536, 106AE and 2C5DE at 22 and 58 |

These counts include the same three checks in each second segment. Search 105A87 index 7 is exclusive. Full 10B190 and available 109AB1 each use index 2. OrderedCompareInstruction passes the executing instruction to adjustComparison. The hook checks its identity in the compiled program at that index, the script and the bound 40 or 51. Shutters also require the project-specific combination. The warning, hole scan and save layout stay intact.

As a negative control in memory, changing Album 2C5DE opcode D4 at 2AAC4 to D7 changed the reported pair. Renaming its local reference hid both sites from the checker. No files were modified. The runtime does not reparse the names or verify the opcode. A different program with the same IDs and ordinals still needs a media audit.

## An unfinished condition

The new timing changed **when** Island restores the inventory. That exposed a second issue. Using the same 39-photo Cabin notebook and seed 42, the old pattern division delayed timer processing long enough for the 4,000 ms B89B7 page timer to expire on each attic transition. The key was cloned after grenier9. With a 2,100 ms transition the inventory callbacks can first run on grenier1. This is a reproducible difference in ScummVM. The guest timing of this particular restore remains unmeasured.

The English Windows key 433E4 receives Parent Changed. Messenger 571F8 sends tr_cardass. Next 9223D sends 900/133. In **ile_myst1.MPL** at E6F197 the 292-byte If Messenger (2BC, revision 1002, GUID 2D2F1) tests `wm.currentScene.num_page = 22`. The final comparison is D2, with number 22 in the preceding operand. Grenier1 lacks num_page. The attempted read logged a warning. Then ScummVM actually posted put_key_out (900/3099) to 19F692. The expression had never reached the comparison.

* **Native.** BASIC.X95 RVA 64A7 calls 2208B, tests the status, then calls 256ED and checks again before interpreting a Boolean, integer or double. It calls 278F8 only on a valid true result. An error goes to 266E5 and cleanup. This is static evidence for the branch, separate from the guest focus check.
* **Before.** In ScummVM, MiniscriptThread::runNextInstruction marked a failure and stopped execution. IfMessengerModifier::RunEvaluateAndSendCoroutine still asked evaluateTruthOfResult to interpret the leftover stack. A single receiver object passed the size check and tested true. The two Cabin saves had identical payloads apart from date fields. That comparison alone would have missed the send.
* **After.** A failed thread now supplies a false condition and lets the surrounding dispatch continue. Preserve the warning. Do not change successful truth conversion or abort unrelated recipients. In the 835 repeat on grenier1, 2D2F1 consumed 900/133 and reported the failed read. It no longer posted 3099. A successful If Messenger in the same run, 109AB1, posted 900/655 to 1A0138 and placed the photograph. Compare the same key on a page where num_page exists before treating every arrival of that message as erroneous.

The four published Island saves gave a second control. Cabin, Gallery C, Third stele fragment and Triceratops logged 1, 4, 2 and 2 failed reads respectively on both 831 and 835. Build 831 logged nine sends by 2D2F1. Build 835 logged zero.

The 835 Cabin test used 40 search steps, wrote slot 40 exactly once and preserved the bitmap and modification time on refusal. Metadata aside, all three save records agreed with the older clock. The captured image differed only at the moving parrot. In Gallery D, four failed conditions produced no 3099 sends. A new process recovered the prior first-plate save, another save retained the same payload and A333A sent 2189 to reveal 41379.

## Regression evidence

[Pin and patch order](../patches/series). Windows x64, English data, isolated saves. The instrumented players add input, scene and log probes. The 3× player also changes the clock and mixer. None of those diagnostic changes ship in the clean executable. Full World Broke runs use [the synchronized route](scheduler.md#synchronizing-the-3-replay), seed 1997, 12 opening clicks and the 1,024 recorded inputs. The two validators check the input stream and 15 story checkpoints.

| Build | Engine digest prefix | What ran |
| --- | --- | --- |
| 795 | f1290d96eaa5 | Original-data World Broke replay, Dec 27 23:11:18–23:41:00. All 1,024 matched without rejects or retries. Last input at game time 5,214,564 ms. Both validators passed, exit 0. |
| 826 | 85874f41412e | Replaced the fixed dissolve and paired journal hack, narrowed photo sites. Tested the two normal-speed mask routes, keyboard and photo boundaries and three assisted endings. The first keyboard version broke Return in a new Voyage profile. |
| 831 | 81767a2079bd | Added editor focus and indexed glyph mapping. Retested all three new names. Reopened Fairy Tale’s journal in a separate process. |
| 835 | 92c8e3c2016b | Added only the failed If Messenger guard to 831. Clean Windows build, SHA-256 `a7a7f528c3ea4acea719ad7f737e9f599f284a409275aa13531aae26fc8f285b`. |

### World Broke

The 826 original-data repeat ran from Dec 27 23:40:57 to Dec 28 00:10:38 (29m41s). Both validators passed, all 1,024 recorded inputs matched and the game closed with exit 0. Last delivery at 5,219,382 game ms. There were no rejected inputs or retries. All 607 pattern starts paired in order with completions. Each interval met its target, median 291 game ms and range 75–474. Requested durations were 267 ms (587), 75 ms (18) and 200 ms (2). Four warnings at 509FD1, none at CE86A. Different idle counts do not establish a fix. The full replay predates the 831 editor and ink changes and the 835 failed-condition guard. The later normal-speed tests below cover the changed ink.

The two normal-speed slot-five controls on 826 measured **282 and 270 ms** from the retirement hotspot (112,292), one completion per photo. Both requested MN10S01. The EAnB0 mask at y326 led to fitting, CAntB18 at y358 to refusal. Both returned to the shop. The 268 and 309 ms samples earlier in those logs belong to the opening. For the private mask validator change the marker to `Pattern dissolve` and use 267–337 ms for this preset, preserving the original 70 ms allowance. A single elapsed sample is not a universal upper bound.

The normal-speed 831 shop and natural-busy controls passed the original release checker. **The historical pixel checker failed its fixed color expectations.** It expected both idle responses in the highlight color, plus a nearly white slot label. The counts matter, but a matching shape is insufficient. The records and the event that selected the ink explain the discrepancy.

| Source, offset and GUID | Event and result |
| --- | --- |
| TDTWB2.MPX stream 28, responses 61D824 / 3CE312 and 61D9B9 / 3CB2CA. Aliases 61D984 / 3CAF0D and 61DB1C / 3CB4BD select TDTWB1.MPL stream 3, 7AD08 / 1228A5 | Shown → 91489D → lotext (900/137) activates 7AE4C / 912354. Foreground at 7AE91 requests RGB 16,156,255. The indexed display gave 16,158,255. The hover path 914587 requests 900/135, 7ADD7 / 910FEA, cyan 156,255,255 at 7AE1C. |
| TDTWB2.MPX stream 19, slot entry 57505F / 44C2CD and alias 5750CD / 44DC0A select TDTWB1.MPL stream 3, 85AE2 / 195414 | On Parent Enabled, 85DDE / A25CC requests 245,244,237 at 85E20 on black. The displayed pixels were 247,247,231. |

A private copy of the check with just the two expected colors corrected counted 451 and 278 pixels, then 252 and 354. The slot retained 34 light pixels over 2,561 black. The original checker passed the older 826 control. Across the five rectangles, the two color replacements accounted for every changed pixel. An additional hover test in E0678 started with both rows blue. Moving to (54,326) produced 451 cyan and 278 blue pixels. Moving to (54,358) produced 451 blue and 278 cyan. Moving away to (150,175) restored both idle colors. The historical checker in the companion repository is unchanged. This is a script and palette comparison, not a retail pixel capture.

The baseline logged six MiniScript warnings at 509FD1 and two at CE86A. Both are ordinary scripts. In TDTWB1.MPL stream 3, A0B09, the former assigns ptr.object to wm.currentScene even when the idle path may not yet have a destination. In TDTWB2.MPX stream 29, 742D3B, the latter copies seqptr.path and climbs two parent links (PC 99 and 104). The message does not identify which failed. Do not infer a missing parent, force a destination or suppress either diagnostic without inspecting the actual live reference. The 3× recording does not exercise the MN15 branch.

### Albert and Fairy Tale

* **Album.** From blank, type a, b, Backspace, c, Return. One deletion restored the exact pixels for a. On 831 C8F6D, C87F4 and CE156 fired once and the dedication began. On 826 a separate fresh run collected the whistle and camera, moved the planet, photographed the stamp and reopened the Frog margin. The ball round trip matched pixel for pixel. A Cave checkpoint went from page 19 to 13 and back with the telescope, paper, dragon and first statuette visible. A Grotto checkpoint completed seven deliveries, message 800, reel five and cold gold restore. The familiar 19EFE3 restore warning remains. In a synthetic copy with flags 17 and 40 free, two real exposures changed those two bitmaps in order. The next attempt and cold retry changed none.
* **Voyage and Island.** In 831, each name entry validated once and restored 21 factory variables. At the same crop the three states ab, a, ac retained 91, 45 and 81 ink pixels. Ink changed from (255,255,247) to black. Voyage reached the dedication, film and bell with both autosaves and the toolbar. The earlier 826 click control produced the same payloads excluding metadata. The two 826 assisted capacity tests each reached slot 40 with one write, refused another and refused again after restart. Voyage deleted and reused a slot. Both margin resize checks passed.
* **Voyage.** Istanbul delivered three IncScore messages and StopDisc. A Flask checkpoint reached message 1761 and Hollywood reel five. Page one has separate save conditions. In VOYAGE2.MPX at 429FF, 1A1613 tests page greater than one. At 42B9A, C87B tests equality with one. Distinguish an initial autosave from a later exit-dialog click.
* **Island.** Cabin preserved weights zero and one. Gallery C to D retained the mid-puzzle save after the first plate, including re-entry from a new process. The Triceratops ending showed both movies and credits, closed the project and exited zero.
* **Fairy Tale.** In 831 the two lines were black like the Windows 95 control, replacing the accidental red mask. Save on Project Ended (36140) ran and a separate launch restored both lines on page 72.

Fresh Voyage in 831 also used the bell (226,226), levers and scroll to reach Marseilles. The 835 fresh repeat skipped the intro with Escape, reached Marseilles, clicked the camera at (248,186), toggled the viewfinder and saved. The name record contained ac. The new sauve1 and photos1.dat measured 50,052 and 38,880 bytes. A cold start from that save reopened 1A3508, released the controls and exited zero. The log still reports BA33B (chemin) and a missing num_page at 204C9 (fin_tracking). The initial 831 save pair agreed with 792 Return and 826 mouse validation apart from the ScummVM metadata. In both sequels the same 91, 45 and 81 glyph pixels changed color without changing shape.

**All 15 published notebooks passed twice**, on 831 and 835. Seven Album, four Voyage and four Island checkpoints each started a fresh process and reached the expected scene with toolbar release. For the final repeat the 835 diagnostic player was built from the same engine files as the clean build.

These are focused input and checkpoint regressions. Only World Broke used a complete recorded route. For reproduction, use the [published checkpoint pack](human-playtest.md) with the [Albert test driver](phase-5-regressions.md#albert-test-player). A restore pass includes toolbar release. The save and screenshot comparisons above are separate tests.

### Clean launch checks

All eight titles ran in fresh Windows profiles for 65 seconds on 835. The shakedown stopped each process deliberately. Album, Voyage and Island reached liste_nom, Architecture MainMenu, Fairy Tale the Beck, Dragon Pass Title Scene, Maisy House Exterior and World Broke scene d. Voyage still logged BA33B on the empty profile. Verified the executable and all 26 manifest entries in each of seven private previews. The separate World Broke installation and repository were untouched. The diagnostic hooks, triple clock, guest software and recordings remain outside the public tree.

### Media signatures

First 5,000 bytes, MD5 as used by the detector. See also the [local verifier](../tools/windows_player.py) for the Albert and World Broke file sets. These identify the media used for the offset observations.

| File | Bytes | Prefix digest |
| --- | ---: | --- |
| FT_2.MPX | 149851712 | 08208838a8c5c4c95beae41e5208328b |
| TDTWB1.MPL | 5883239 | 18d48974dbaff13829addbd47a5c374b |
| TDTWB2.MPX | 663745644 | 05c607388c8abcd70b1209088729311f |
| VOYAGE2.MPX | 254333940 | 639428214b71e057c825f41402d3694e |
| ile_myst1.MPL | 22167812 | 90a71952e2336bddd30d0bacd59aa510 |
| ile_myst2.MPX | 277412342 | aa49de0c8337ec97045c6af57ead02a3 |

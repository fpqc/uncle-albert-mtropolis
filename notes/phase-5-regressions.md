# Phase 5 regression log

See the [eight-title regression pass](keyboard-dispatch.md#regression-evidence) and the earlier [scheduler rerun](scheduler.md#regression-results). The detailed baseline below predates the shared visibility, binding and polling changes.

English Windows. Pin `2bbefad4a420d18cb50a67e18749df05638f1c9e`. The engine under test is the [eight-patch series](../patches/series) with [the notebook fixes](phase-4-gameplay.md#forty-usable-photo-slots-and-a-gallery-d-save). The compared 27-file engine digest is `bffb59d90f0046f6257880919f4404ac2fbcae88cf9a34b292ce8716a561c48b`. Use original files and private copies of saves. The current [Windows previews](phase-4-gameplay.md#windows-verification-after-the-save-fixes) remain uninstrumented.

## World Broke

Start from the [original English Windows files](../memories.md#the-day-the-world-broke). Check the five hashes in [windows_player.py](../tools/windows_player.py), including TDTWB2.MPX starting 7ecf629540a9. Keep the restoration project's test tools and fixtures separate. Do not apply its game-data correction.

### Normal speed

The [twelve branch tests](phase-4-gameplay.md) passed again on the current engine. Same checkpoints, tools and dummy SDL setup, with no clock scaling. These are separate launches from saved games.

| Fixtures | Validator and result |
| --- | --- |
| shop and natural-busy | check_release and check_text_pixels passed MN08 then MN15, kit and menu recovery. Contrast pairs 451/278 and 252/354. |
| wear and wear-small | check_masks passed both responses and return to the shop. Photo dissolves 461 and 465 ms. |
| brain and brain-alt | check_board passed with 17 and 19 clicks, SP18 transfer and board visible. Use --alternate for the second run. |
| diode and diode-wait | check_diode found the first reply and audio request in both. |
| videophone and videophone-alt | check_valves passed call-2 and call-1 respectively. |
| border-back and ending | check_valves passed back and ending, including rejection of the incomplete combination and a single successful submit. |

### Full replay

Use the [scene and response synchronization recipe](quirks.md#synchronized-3x-replay-on-original-media) in a private live-input build. Its seed is 1997. The reference journal skips numbers 399 and 642. Compare **delivery order** with the rows, preserving the last reference number 1026. The independent checker requires exactly 1,024 deliveries, the expected scene, input kind and coordinates, increasing serials, a nondecreasing game clock, no rejections and a log close. The restoration's validator separately checks game events. Neither dummy mixer runs nor log messages verify audible output.

```powershell
python -B tools/check-replay.py --self-test
python -B tools/test-gallery.py
python -B tools/check-replay.py "$restoration/reference/full.json" "$run/startup.log"
python -B "$restoration/tools/check_full.py" "$run/startup.log"
```

Use --partial on both log checks to inspect a running game. Do not count a partial result as a pass. The journal, media, original captures and speed changes stay outside this repository.

**Passed on December 20, 2026.** Log opened 04:36:58 and closed 05:06:17, 29 minutes 19 seconds. The final reference 1026 reached e6942 at 5,154,048 game ms. The first final check ran while credits were still playing and correctly failed the shutdown gate. No further input. The game sent Close Project on its own and exited 0. Both checkers then passed 1,024/1,024 with no rejections. All 15 ordered milestones passed, from new game through briefing, kit, descent, fitting, records, postcard, board, sludge request, photo, carbine, phlange, ambient, waterfall and ending. Three MiniScript warnings remain in the briefing. All three come from 509fd1 assigning postponeredraws, the same signature as the earlier replay.

## Albert test player

Use the [Windows build prerequisites](../memories.md#build-the-windows-x64-player) and the same archive. In UCRT64, from the repository root, choose a new output directory.

```bash
bash tools/build-windows-preview.sh .private/source.tar .private/albert-test albert-test
```

This explicit test target adds the [probe](../patches/dev/albert-regression.patch) after the detectors and engine patches. It omits the activation manifest. The normal all-game build has no probe. Use Windows Python from the repository root. Keep Python temporary paths on the workspace drive.

```powershell
$player = ".private/albert-test/scummvm.exe"
python -B tools/albert-regression.py $player album "Album Playtest/game" "Album Playtest/Human tests" --pack
python -B tools/albert-regression.py $player voyage "Voyage Playtest/game" "Voyage Playtest/Human tests" --pack
python -B tools/albert-regression.py $player island "Island Playtest/game" "Island Playtest/Human tests" --pack
```

Extract the [checkpoint pack](human-playtest.md) first. For an individual save, give its directory instead of Human tests and use --restore followed by the expected main scene GUID in hex. Use a single notebook in slot 1 with its matching photo files. The [driver](../tools/albert-regression.py) verifies the media, creates a new private directory per case, copies the save family, selects the first notebook and follows scene acknowledgments in order. It terminates the diagnostic process after the last check. This tests startup and restoration separately from interactive exit.

**15/15 cold restores passed.** Each row used the corresponding files from the published ZIP. No page overrides. Each case reached the listed scene in a fresh process. This does not check every item on the page. The preliminary test player included all four detector overrides. The fresh albert-test build (executable SHA-256 `e8827786ace2119bb4a7365a5de2b293927ab772532acb78d6fd746b4db63576`) omitted the World Broke detector override. Its 27 patched engine sources including the test overlay compared equal. The remaining tests below use that fresh build.

| Game | Checkpoint and expected first main scene |
| --- | --- |
| Album | Asteroids 1a2cb5, Dragon delivery 1a2af6, Dragon photo 1a3508, Scale 120 1a0720, Seven statuettes and Woodlice 19fc47, Spiderweb 19e177 |
| Voyage | Borneo and Crocodile Island 1a0de2, Cairo 1a4759, Five parchments a297b |
| Island | Cabin 1a3e32, Gallery C a5baf, Third stele fragment 19e2d4, Triceratops 7bce0 |

### Ending routes

For your own matching checkpoints, omit --restore and --pack. The three ending tests require different progress from the public pack. These are assisted continuations. A successful final sequence cannot prove the earlier route on the same engine.

```powershell
python -B tools/albert-regression.py $player album "Album Playtest/game" "Album Playtest/Tester checkpoints/Last statuette"
python -B tools/albert-regression.py $player voyage "Voyage Playtest/game" "Voyage Playtest/Tester checkpoints/Final boiler"
python -B tools/albert-regression.py $player island "Island Playtest/game" "Island Playtest/Tester checkpoints/Triceratops"
```

All three ending checks passed on December 20. Each had a fresh process. The times are local diagnostic log times.

| From | Inputs and evidence |
| --- | --- |
| [Album, Last statuette](album-cellar.md) | Retrieve black in the Factory. The Grotto drop produced 115e33 → 800 at 05:08:35. Both 78371 and 7ba2c started and 1a546d returned at 05:10:18. |
| [Voyage, Final boiler](voyage.md) | Vial to (490,196). The boiler, clockwork and cave each received 991 at 05:09:58, 05:10:41 and 05:11:34. After Hollywood's 2022, drag the reel to (367,323). Play to b849d at 05:12:39, movie end 805 at 05:13:50. The checkpoint inherits the river bypass. |
| [Island, Triceratops](sequel-launch.md) | Enter the lab, place the dinosaur, select X-ray then pipette. Scene 18ece6 played through 1891e4 reaching 805 at 05:11:38 and 10a153 started at 05:11:44. |

### Gallery routes

```powershell
python -B tools/albert-regression.py $player island "Island Playtest/game" "Island Playtest/Tester checkpoints/Gallery A" --gallery A --seed 41
python -B tools/albert-regression.py $player island "Island Playtest/game" "Island Playtest/Tester checkpoints/Gallery B" --gallery B --seed 41
python -B tools/albert-regression.py $player island "Island Playtest/game" "Island Playtest/Human tests/Gallery C" --gallery C --seed 42 --mid-save
```

The A route goes through C and D. B starts separately with three stones (slot 1 save SHA-256 prefix 30f3a4dbf13a) and ends on reaching C. Repeat with seeds 41–45. The probe seeds on gallery entry and reports visible centers. [Steering](../tools/gallery_regression.py) reads the 154 cell values from the matching MPX program in memory on the host. It predicts pushing direction from the latest ant samples, computes a shortest path on the grid and drags ants with ordinary pointer events. It never sets stone positions or sends a win event. A fixed seed does not fix input timing. Use --alternate-a with --gallery A to swap the second and third targets. The independent synthetic tests exercise grid edges, heading and reassignment after an unexpected deflection. Keep failures and retries in the report.

**Mid-puzzle save.** Starting in C at seed 42, push d00db into position and let the ants leave through the door. In D, wait for 149bc to post 2200. Save using (618,449) then (293,274). Check 1a15d4 received 900/8 and the final page integer is 20. Decline the exit and finish D. Reopen the test run’s saves in a fresh process with --gallery D --seed 42. Both runs reached 2189 and a visible 41379. On restart the first stone a2aeb was back on cell 114, with the second on 84. The plate had to be triggered again. This saves the **page**, not the moving puzzle. A [solved D save](phase-4-gameplay.md#gallery-d-test) retains the fragment. Retail does not write a D save, so there is no native mid-puzzle snapshot to match.

**20/20 combinations cleared with retries.** The tests used five independent A to C to D routes and five B to C routes. A clear required a door and page turn, or for D, the reveal and visible fragment. The numbers below are successful seeds, not a first-attempt success rate.

| Gallery | Seeds cleared | Evidence |
| --- | --- | --- |
| A | 41, 42, 43, 44, 45 | Three locks, door, ant exit and arrival in C |
| B | 41, 42, 43, 44, 45 | Three locks, door, three arrivals at the exit and arrival in C |
| C | 41, 42, 43, 44, 45 | Door and exit to D in the A runs |
| D | 41, 42, 43, 44, 45 | Plate, reveal and visible 41379 in the same process |

**Five-seed evidence.** B was run separately on the same branch as the [previous gallery tests](sequel-launch.md#five-seeded-runs). A direct approach from cell 74 left the driver trying to place an ant in wall 73. All five first attempts timed out on the third stone. For the final stone, the revised planner takes the upper path to cell 76 before pushing left. Each of the five successful B logs recorded three 2169, one 2170, three 2178 and one 1478 before C.

For A, the initial plan targets cells 28, 56 and 43. Seeds 41–44 each continued from A to C to D. Each log contains three 2168 hides, two 2170 door openings, two 1478 exits, one 2200 plate transition, one 2189 reveal and a visible stele. On seed 45 the initial driver timed out near 58. With --alternate-a, the driver tries 43 before 56. The first alternate run missed an incidental deflection. The first stone stopped near (147,180) in cell 43 while the driver was aiming for 28. The revised driver reads the last visible position before each 2168 and reassigns a remaining stone to the unfilled hole. Replaying that trace through the new decision code changed the second target to 28. All of these changes are outside the engine.

Seed 45 cleared on a new --alternate-a trial after the targeting correction. The first two attempts timed out. The successful log recorded A opening at 05:29:03, C at 05:29:48 and D revealing the piece at 05:31:09. The same seed can produce different landings because mouse timing varies. The published alternate route also avoids pushing directly up from cell 57 when wall 71 blocks the ant. A further seed 45 run with that version passed A, C and D again.

### Remaining coverage

None of the three ending runs began at a new notebook. Carry these checks into continuous runs, verify audio with real output, repeat save cycles across title-specific transitions and retain the [human timing review](human-playtest.md). No production engine changes or new game assets in this checkpoint.

## Six-game player

Player 9ca02c508481, English Windows, after the Painter and keyboard changes. Ran tools/albert-regression.py with the diagnostic build and isolated copies of the checkpoints listed above. All seven Album, four Voyage and four Island restore cases passed the page release check. These are 15 notebook states, some sharing a destination.

All three [assisted endings](#ending-routes) passed on the same build. Album returned after treasure, Voyage reached the last frame of reel five and Island finished film5.mov and reached 10a153. The Island run used the Triceratops checkpoint from the pack. Album and Voyage used private late saves. These runs began at checkpoints.

Separately ran the regular player on clean profiles with SDL video set to dummy and sound routed to the disk driver. Counted 64 KiB blocks containing more than 16 distinct byte values, then discarded the temporary raw files. Check after the process exits because the Windows driver can lock the output. The first read attempted during playback failed. The closed files were readable.

| Title | Blocks with signal |
| --- | ---: |
| World Broke | 177 |
| Album | 31 |
| Voyage | 53 |
| Island | 28 |
| Fairy Tale | 29 |
| Architecture | 18 |

The first 13 seconds gave zeros for World Broke and Voyage. Both produced signal on 95-second repeats. Architecture stayed at the unsupported-game warning even after 95 seconds. With enable_unsupported_game_warning=false in the disposable configuration it reached MainMenu and produced signal in a 48-second test. Durations differ. Only the presence of changing samples matters here. No listening, synchronization or particular sound cue claim.

### The clue before the lock

Loaded the fresh Voyage route's [five-piece notebook](fresh-notebooks.md#mexico-and-the-last-two-pieces) in a separate process. Normal speed, automated pointer and live position feedback. Followed the [Archives and Caracas steps](phase-4-gameplay.md#caracas). Let the drawer open fully and pick up the scarab at its actual position. The first partial pull exposed only part of the beetle. On return the green disc had to be centered a second time. Put the scarab on the belt and clicked the bird at (431,106). Timer 2e5c8 sent 1903 at 03:56:13. Reached 1a3a56.

An early rock drag during narration had no effect. Retried at (161,266) after the portrait cleared. Guided the leaf by the [earlier waypoints](phase-4-gameplay.md#the-toucan-and-the-boundary-flag). At 03:57:43, 03:58:20, 03:58:44 and 03:59:07 the caterpillar's 3dd72 sent 2113 to 1de48. The spider also uses 2113, so the event number alone would overcount. Read 0762 down the leaf before entering any digits. At 03:59:30 the lock script 12a41 sent Play with the open label to 1a2e5. Moved the bottle and parchment into the margin, went to a297b and dragged from (599,333) to (323,232). At 04:00:17 the placement check consumed 1566. The map flipped to the Easter Island clue. No forced victory or game-data changes.

# Four-game completion checklist

This tracks the English Windows editions of The Day the World Broke, Magical Album, Fabulous Voyage and Mysterious Island. Update it with evidence at each checkpoint. A checked launch does not establish complete playability. The [diary](notes/dev-diary.md) records the investigation.

## 1. One repository and one executable

- [x] Pin ScummVM and keep the common implementation and title quirks together in this repository. The standalone World Broke project remains independent.
- [x] Build from the upstream archive with the [Windows script](tools/build-windows-preview.sh), four separate detector overrides and one shared engine stack. Require no other restoration checkout or proprietary inputs at build time.
- [x] Provide a [launcher and smoke check](tools/windows_player.py) for external game directories. Keep profiles and saves separate.
- [x] [Verify the same unmodified executable](notes/dev-diary.md#one-executable-for-four-projects) auto-detects all four from cold profiles. Record its hash, launch markers and test limits.
- [x] Publish the reviewed source and documentation on the single public main branch. Exclude game data, profiles, SDKs, installers, VM images and private research history.

## 2. Engine and quirk review

[Audit and exception register](notes/phase-2-audit.md) and [Phase 2 tests](notes/dev-diary.md#two-different-sizes). Checked items record source review. Retail comparisons and full regressions remain in phases 4 and 5.

- [x] Replace the historical filename ordering with a documented reproducible series. Remove obsolete changes and verify the final tree against the baseline.
- [x] Audit generic changes, plug-ins, project defects and edition-specific workarounds. Trace suspicious shortcuts in the original kits where possible.
- [x] Recheck clone ownership, reparenting, layering, script binding, message ordering, timer scheduling and position restore.
- [x] Recheck visibility, rendering, collision rearming, text entry, Bitmap persistence and Rotator transforms.
- [x] Document every exception with title, trigger, GUID, evidence, failure, scope, test and removal criteria. Start with [the quirk review](notes/quirks.md).
- [x] Replace five startup visibility IDs, four copied-reference substitutions and the duplicate-ID option with [shared player behavior](notes/player-binding.md). Check ten independent lookup controls.
- [x] Trace [multiple zero-period timers and the parent queue](notes/scheduler.md#native-order) in retail Album. Replace both timing exceptions. Check the Garden handoff and 77 saved positions through two saves.
- [ ] Before upstreaming, compare live timer registration and mixed move/Kill cases in small projects. Check unrelated titles with pending media events and transitions.
- [x] Trace [Windows keyboard focus and pattern dissolves](notes/keyboard-dispatch.md). Retire the Fairy Tale messenger ID and World Broke duration preset. Check the [36 photo comparison sites](notes/keyboard-dispatch.md#thirty-six-comparisons) against the three English editions.
- [x] [Verify opInt and opPoint in two Windows players](notes/scene-operands.md). Consume the return destination on Windows 1.x. Confirm Album’s reward, two consecutive assisted returns in World Broke and page revisits in both sequels.
- [x] [Trace six script warnings](notes/script-warnings.md). Add the h/v point aliases and repair the missing Factory field in Album. Verify the belt rejects and passes parcels in the correct directions after loading.
- [x] Verify [failed If Messenger evaluation](notes/keyboard-dispatch.md#an-unfinished-condition) does not dispatch a message using an unfinished expression.
- [ ] Before upstreaming, compare pattern holds against guest frame times and check a native keypad, Ctrl/Alt and loss of focus during key repeat.

## 3. Implementation inventory

[Generated reference](notes/implementation-api.md) and [coverage results](notes/dev-diary.md#following-a-photograph). The current index maps 1,372 entries across 153 cases. See the [plug-in guides](notes/implementation-api.md#plug-ins) and [event lookup](notes/api/lookup.md). Executing the regression cases remains separate.

- [x] Generate an inventory of new and changed symbols from the pinned source diff. Include signatures, source paths, attributes and event IDs.
- [x] Map each symbol to a subsystem, game requirement and regression case. Check documentation coverage against the generated list.
- [x] Review the [four-game quirk register](notes/implementation-api.md#quirks) against the callers and distinguish asset repairs from proposed engine work.

## 4. Outstanding gameplay work

[Normal-speed evidence, inputs and limitations](notes/phase-4-gameplay.md). Automated pointer checks and human play are tracked separately.

- [x] **World Broke** — twelve original-data branch fixtures including Manny, timing, both boards, calls and credits at 1x.
- [x] **Album** — asteroids, Factory, woodlice and both scorpions at 1x with automated input.
- [x] **Album** — [restored dragon photo, thumbnail transfer and yellow reward](notes/phase-4-gameplay.md#album-cross-check) with the Bitmap change.
- [x] **Album** — [edit a name, save it and select it on two cold starts](notes/phase-4-gameplay.md#editing-an-album-name).
- [x] **Album** — [recover the blue ball and the old flute notebook](notes/phase-4-gameplay.md#keeping-the-inventory-reply). The ball's left card matches retail on the opening spread.
- [x] **Album** — [restore two inventory items and use both on Frog](notes/phase-4-gameplay.md#two-replies-on-frog).
- [x] **Album** — [hide the square twice and show it on return](notes/phase-4-gameplay.md#which-card-did-the-ball-hide).
- [x] **Album** — [two successive restores with both items](notes/phase-4-gameplay.md#two-successive-frog-restores), including a fresh resave.
- [x] **Fonts** — [check all 16 strikes and packaged copies](notes/phase-4-gameplay.md#font-coverage-in-the-previews). Island has a bold italic request served by bold.
- [ ] **Album** — collect [human timing and visual feedback](notes/human-playtest.md) on the four timed puzzles, stray prints, margin alignment and fonts. The checkpoint pack is ready.
- [x] **Voyage** — Nile from pre-bypass Cairo, active collisions, beach save and cold reload. Submarine descent, repairs and ascent. Green record, toucan and Amazon entry.
- [x] **Voyage** — [four caterpillars, visible combination and open chest](notes/phase-4-gameplay.md#four-trips-through-the-amazon).
- [x] **Voyage** — [scale referenced thumbnails](notes/phase-4-gameplay.md#a-photograph-in-the-margin), recover the Sphinx from the old margin save and verify a new margin → page → cold reload cycle.
- [x] **Voyage** — [correct first boundary detection](notes/phase-4-gameplay.md#the-toucan-and-the-boundary-flag) against the Windows library. One toucan click reached the Amazon twice at 1x.
- [x] **Voyage** — [match the two darkest saved shots to the developing prints](notes/phase-4-gameplay.md#the-dark-voyage-prints).
- [x] **Voyage** — [verify the inward snap in retail](notes/phase-4-gameplay.md#voyage-card-placement) and retrieve the Borneo card after restart.
- [x] **All three notebooks** — suppress spurious startup warnings on ordinary restores.
- [x] **All three notebooks** — [trigger and dismiss page and margin warnings](notes/phase-4-gameplay.md#filling-the-notebooks).
- [x] **Notebooks** — [compare fresh retail Voyage and fresh ScummVM Album](notes/phase-4-gameplay.md#the-original-windows-notebook), check the restored Album list and prove Island photo40 replacement by hash.
- [x] **Voyage** — [verify retail shots 40–42](notes/phase-4-gameplay.md#the-fortieth-photograph-in-retail-voyage). Original player rewrites photo40 twice.
- [x] **Voyage** — [cold-load the original notebook and save again](notes/phase-4-gameplay.md#cold-start-with-42-exposures). All three references to 40 disappeared. The next exposure reused photo40.
- [x] **Voyage** — [match 42 → 39 → 40 indices](notes/phase-4-gameplay.md#voyage-photo-counts-in-scummvm). Only five of eight page prints were reconstructed before resaving.
- [x] **Album** — [reproduce index 51 overwrite and loss on cold reload](notes/phase-4-gameplay.md#album-slot-51) in a controlled notebook.
- [x] **Notebooks** — [delete one of two references in a disposable Island notebook](notes/phase-4-gameplay.md#deleting-one-of-two-references) and verify slot reuse after restart.
- [x] **Notebooks** — [confirm retail Album overwrites slot 51](notes/phase-4-gameplay.md#retail-album-and-slot-51) under controlled occupancy and [watch one of two natural Voyage references disappear](notes/phase-4-gameplay.md#a-woodlouse-and-two-forties). The remaining reference did not prevent reuse.
- [x] **Album** — [compare the pre-pickup whistle with retail](notes/phase-4-gameplay.md#the-whistle-after-a-retail-restore). Both leave it disabled. Use the second tab to advance in ScummVM.
- [x] **Island** — [restore both cabin prints](notes/phase-4-gameplay.md#the-weight-of-a-cabin-photograph) after a page turn and cold reload with a scoped weight correction.
- [x] **Island** — save and cold-load Gallery C, third fragment and Triceratops. Replay lab to credits after restore.
- [x] **Island** — [save one accepted and one refused drop](notes/phase-4-gameplay.md#one-accepted-drop-and-one-refusal), then retrieve both prints after a second cold start.
- [x] **Island** — [restore the missing margin weight by photo index](notes/phase-4-gameplay.md#recovering-the-shared-photo-weight), compare different weights in a controlled save, and isolate the early plan2 click.
- [x] **Island** — [place a restored weight-1 photograph at Bernie's frame](notes/phase-4-gameplay.md#bernie-after-a-cold-start).
- [x] **Notebooks** — [hide the large frame and caption on storage](notes/phase-4-gameplay.md#retiring-the-full-print), restore them on retrieval and repeat both photo deliveries.
- [x] **Island** — [keep a rejected print intact](notes/phase-4-gameplay.md#rejected-drop-control) and retrieve both prints. Original alignment remains unverified.
- [x] **Island** — [recover both prints at the extreme pixels](notes/phase-4-gameplay.md#the-last-pixel-of-the-page) and verify the Triceratops grab. Exact native alignment remains unverified.
- [x] **Island** — [test Gallery D before and after 2189](notes/phase-4-gameplay.md#saving-across-the-last-gallery). Both saves failed, but the fragment remained collectible. This describes the earlier build. Keep the [slow restore test](notes/sequel-launch.md#restore-race-reproduced).
- [x] **Island** — [confirm retail D skips saving before and after the win](notes/phase-4-gameplay.md#retail-gallery-c-to-d). The fresh stele save retained the fragment through a cold restart. [Both edge grabs and the dinosaur](notes/phase-4-gameplay.md#island-edge-grabs-in-retail) also matched.

- [x] **All three notebooks** — [protect slot 40, show the full warning and resave after restart](notes/phase-4-gameplay.md#photo-test). Voyage also reused a freed slot.
- [x] **Island** — [save in D before and after solving it](notes/phase-4-gameplay.md#gallery-d-test), cold-load both and take the fragment to the stele.
- [x] **Album** — [check the Woodlice crash](notes/phase-4-gameplay.md#windows-verification-after-the-save-fixes) in ScummVM. No crash during automated clicks. Human review remains open above.

## 5. Regression suite

- [x] [882 full World Broke replay and 889 handoff](notes/idle-and-owners.md#world-broke-replay-and-windows-handoff). All 1,024 actions and 15 checkpoints passed. Scene history matched, the missing sound resolved and all 528 palette comparisons passed. 889 passed the Hall and Red Door controls. Seven Windows previews activated with 875 retained.

- [x] [871 on original World Broke data](notes/timer-poll.md#gameplay-checks) passed the full assisted 3× replay in 29m41s. Both validators confirmed all 1,024 actions, 15 checkpoints and a clean close. Warnings fell from 182 to 141 compared with 865.
- [x] Activate clean 875 in all seven local Windows playtests after verifying manifest `c9234360caaa`. Keep 855 available.
- [x] [Check reverse countdown and paired First and Last Cel](notes/media-lifecycle.md#counting-backwards) in original controllers. On 875 pass eight clean launches, 15 Albert cold restores, 58 World Broke actions, Maisy Train and Messy Room controls and Dragon Pass through Sea 1330.
- [x] [Count Windows 2.0 idle calls](notes/idle-and-owners.md#the-idle-loop) in Maisy and the original kit. Observe both events with synthetic receivers and two shipped loading animations.
- [x] [Fix 18 scalar marker assignments](notes/idle-and-owners.md#the-bedroom-buttons) and verify the bedroom menus and towel. Check repeated range assignment in both Windows versions.
- [x] [Account for all 141 World Broke warnings](notes/idle-and-owners.md#accounting-for-the-141-warnings). Replace the palette workaround with weak registrations for overlapping scene assets. Verify the reverse Hall of Records lookup.
- [x] Verify [889](notes/idle-and-owners.md#build-and-gameplay-checks) on eight launches, 15 Albert restores, five Maisy controls, Dragon Pass, Architecture, Fairy Tale and the Hall of Records.
- [ ] Listen to the reverse Hall of Records sequence. Compare the ambiguous color keys at dc175f and dca464 to retail. Check physical ampersand text entry.
- [x] [Boot Mac OS 9.2.1 and both PowerPC editors](notes/authoring-fixtures.md). Generate original cels and export four Windows titles with First and Last listeners.
- [x] [Compare the four titles](notes/authoring-fixtures.md#player-comparison) with the original Windows players and the 889 diagnostic. Two111 reproduced a player failure on two boots.
- [x] [Fix the Windows 1.x clock, 2.0 append, palette and field rendering](notes/authoring-fixtures.md#results-on-906). Rebuild the two-picture control with a fresh link. The compressed artwork matches exactly and the rebuilt title runs on Windows 95.
- [x] [Publish four independent projects](fixtures/cel-events/README.md) and exercise two deleted asset references. Guard absent frames and the missing asset name. Run [eight launches, 15 restores, World Broke and Maisy controls](notes/authoring-fixtures.md#regression-evidence). Activate 906 in seven previews.
- [x] [Build six new controls and compare to Windows 95](notes/labels-and-numbers.md). Bound the log with a shared counter and check a single selected cel inside a two-cel animation. Compare wm and system gameMode reads and writes in both players.
- [x] [Check numeric and styled append](notes/labels-and-numbers.md#integer-and-floating-results). Preserve Windows 2.0 integer results and share scalar conversion. Test Food and Slaughter in Dragon Pass.
- [x] [Accept a missing marker on a known animation label](notes/labels-and-numbers.md#a-real-label-with-no-marker). Verify why the Fairy Tale corrections still matter. Run nine compiled checks, 18 playback checks, eight clean starts and [targeted regressions](notes/labels-and-numbers.md#regression-checks). Refresh seven Windows previews.
- [ ] Measure unconsumed event cost with tracing off. Use separate First and Last counters to time long-running loops.
- [x] [Compare the built-in bold fallback](notes/set-and-masks.md#bold-text) with Empty20. It is still narrower than Windows.
- [x] [Check floating div and mod](notes/reading-set.md#floating-operands-in-div-and-mod) in Div20 and the original Windows math callback. Test a rounded zero divisor and signed halves.
- [ ] Compare mixed text style spans independently.
- [x] [Isolate an unbound Set](notes/set-and-masks.md#set) between First Cel listeners, then verify actual Hide delivery and page release on all 15 Albert restores. Check live wrong IDs, stale names and a zero ID.
- [x] [Test three identical whites](notes/set-and-masks.md#palette) in both editors, both Windows players and ScummVM. Check all 12,288 inverse palette cells. Compare every changed Painting pixel with the source indices. Run 27 playback cases, nine compiled checks and eight clean starts on 913.
- [x] [Read a changing variable and relay two values through a message](notes/reading-set.md). Verify stale names and IDs in both Windows players and the actual Airfield route.
- [x] [Verify 915](notes/reading-set.md#regression-results) on 38 playback cases, nine compiled checks and eight clean starts. Recheck Airfield, Gallery C, Food and Slaughter, Train, Door, Hall and both IronWorks routes. Refresh seven previews.
- [x] [Compare immediate and queued script sends](notes/sending-messages.md) in both editors, both kit players and ScummVM. Check the caller’s native packet, swap send flags, and verify Get Position with conflicting IDs.
- [x] Fix [World Broke inventory inspection](notes/sending-messages.md#a-click-that-became-a-drag). Check the medallion click and drag, circuit board use, Cairo print, Gallery C and Train. Run 57 playback cases, nine compiled checks and eight launches. Refresh seven previews on 917.
- [x] [Distinguish 1c and 19 through a relay](notes/message-relays.md). Check Get Position, Set, script assignment, an intervening rename, both kits and 24 native host probes. Test Voyage photo cloning, Painting, Train and World Broke inventory. Run 83 playback cases, nine compiled checks and eight launches on 919.
- [x] [Compare first and repeated sends after renames and moves](notes/remembering-a-variable.md). Separate MiniScript local lookup from Messenger binding. Reproduce both editor versions and ten Windows kit results. Check the fresh and prebound paths in both native hosts.
- [x] [Split the API reference](notes/implementation-api.md) into engine and plug-in guides. Keep all assignments, signature links, regression cases and the separate hack and quirk sections.
- [x] Verify 922 on 93 fixture cases, nine compiled checks, eight isolated launches and all seven preview manifests. [Focused gameplay checks](notes/remembering-a-variable.md#game-checks).
- [x] [Check deferred deletion and the native high-bit filter](notes/queued-kill.md). Compare the pending post, the last native callbacks, a fresh lookup and a cached recipient. Verify the readout on both Windows kit players. Build 924 passed 95 playback cases, ten compiled controls, eight launches and seven manifest checks.
- [x] [Check posts from Kill with multiple removals](notes/kill-callbacks.md). Separate order, surviving relays, a parent request and a nested deletion. Record the original crashes and the recovery rule. Build 926 passed 110 playback cases across two runs, ten compiled controls, eight launches and seven manifest checks.
- [x] [Compare both orders of removal for nested elements](notes/removing-elements.md). Check sender names, repeated Scene Ended, Hide order, duplicate requests at the Pole and both original kits. Record the 1.1 error and the inferred 1.1.2 case. Build 936 passed 129 playback cases, ten compiled checks, eight launches and seven manifest checks.
- [x] [Measure a sound under a departing graphic](notes/sound-removal.md). Check 102 and 2002 separately, verify actual output in Windows 95 and compare the direct request. Keep 936 active.
- [x] [Import Chirp in the Mac editor and compare both Windows builds](notes/sound-callbacks.md). Confirm the first generated record had a zero field, restore its callbacks and deliver Scene Ended to sounds in both passes. Build 951 passed 133 playback cases across two runs, ten compiled checks, eight launches and seven preview checks.
- [x] [Leave a scene with a sound playing](notes/scene-sound.md). Both Windows versions deliver one callback. Stop inside it stays silent until Play. Build 955 matches all eight click controls.
- [x] [Restart a sound from its first Scene Ended callback](notes/restart-sound.md). Confirm both Windows players accept Play and suppress redundant Stop. Build 954 stops playback silently on each pass. Six additional release controls cover both versions.
- [ ] Check the Mac editor’s split between visible and clickable white stripes in a standalone Mac player.

- [x] [Check posted versus immediate timer delivery](notes/timer-poll.md), remove the due-loop exception and test the Spiderweb, Garden, Secret Cache, Marseille and both cow timers.
- [x] Compare 219 on text and images, crop both masks against the Windows BASIC drawing calls and read all 732 World Broke object slots. Check 871 on eight launches and 15 Albert restores. [Checks and limits](notes/timer-poll.md#gameplay-checks).

[Build 855](notes/player-controls.md#regression-results) passed all 15 Albert restores, eight clean starts and seven local manifest checks. Toggle Pause now drives the fingers in IronWorks. See [the new asset-free controls](tools/check-player-controls.py). Baseline 849 completed the original-data World Broke replay at 3× including all 15 checkpoints. Both 855 and 865 repeated the complete route with the same scene history.

[Build 849](notes/scene-operands.md#regression-results) passed all 15 cold restores, 80 focused World Broke inputs at 3×, eight clean starts and seven preview manifest checks. The later 849 replay is recorded above. The [isolated tests](tools/check-scene-returns.py) cover 14 mode inputs and both Windows versions.

[December 28 build 845](notes/script-warnings.md#build-and-evidence) passed all 15 cold restores, four normal-speed World Broke checks, the Factory delivery, Voyage map, Island key and Cabin controls and eight clean starts. Seven local playtest manifests verified. The prior full replay remains the long-run baseline.

[December 27–28 regression details](notes/keyboard-dispatch.md#regression-evidence) distinguish the original player, the replay build and the final fixes.

- [x] Pass the original-data 3× route on the eight-title baseline and the revised pattern clock. Both runs matched 1,024 inputs and all 15 checkpoints. Verify both normal-speed retirement photo routes with the revised clock.
- [x] Pass all 15 published cold restores with toolbar release on 831 and 835. Verify that the four Island restores still report nine failed conditions and send zero unintended key messages on 835.
- [x] Launch all eight in isolated profiles on clean 835. Verify all seven local preview manifests. Check [World Broke text colors](notes/keyboard-dispatch.md#world-broke) against the two authored ink states.
- [x] Exercise fresh names with Backspace and Return in all three Alberts, cross the photo boundary, and check all three assisted endings from saved games. Reopen the Fairy Tale test entry in another process.

[Scheduler rerun](notes/scheduler.md#regression-results). All 15 restores released the controls, all three checkpoint endings and all 20 seeded gallery cases passed with retries. The 12 normal-speed branches passed across the two revisions. The guarded build passed the complete 3× replay with 1,024 deliveries and no rejects. The results below are earlier baselines.

[After the visibility and binding changes](notes/player-binding.md#validation-on-the-combined-patch), all 12 normal-speed branches, 15 notebook restores, three full-warning checks and three assisted endings passed. The 3x replay and gallery grid below are historical results on the previous digest.

[Phase 5 inputs, results and limits](notes/phase-5-regressions.md). These checks use diagnostic builds on the same 27-file engine. The Windows playtests retain the uninstrumented player.

- [x] Separate [Albert input and gallery probes](notes/phase-5-regressions.md#albert-test-player) from preview builds. Publish replay checks, synthetic cases and drivers for external media.
- [x] Repeat the [1,024-input World Broke run](notes/phase-5-regressions.md#full-replay) and 15 ordered checks. Repeat all 12 normal-speed branches including Manny.
- [x] Reopen the [15 published notebooks](notes/phase-5-regressions.md#albert-test-player) in separate processes.
- [x] Replay [three assisted ending routes](notes/phase-5-regressions.md#ending-routes) from late checkpoints.
- [x] Play [C through D and cold-load the first-plate save](notes/phase-5-regressions.md#gallery-routes). D reset its stones and the driver solved it again.
- [x] Clear [all 20 gallery and seed combinations](notes/phase-5-regressions.md#gallery-routes) with adaptive ant steering. Includes retries.
- [x] [Album from a blank profile through launch](notes/fresh-notebooks.md). Includes the Stadium pendant and a ten-hit automated win.
- [x] [Restore the Cave notebook and revisit Space Base via Workshop](notes/fresh-notebooks.md#why-the-paper-vanished). Verify the background and the delivered photograph across the cold start.
- [x] [Album through treasure and cold restart](notes/fresh-notebooks.md#seven-deliveries-from-the-same-notebook) with no imported progress. Switched builds at Cave to fix re-entry. Timing and puzzle help are documented.
- [x] [Fresh Voyage through Harbor, Paris and Archives](notes/fresh-notebooks.md#fabulous-voyage--20-december). Ten stamped deliveries on the second attempt.
- [x] [Post-fix World Broke controls](notes/fresh-notebooks.md#world-broke-control) on original data. 1,024 deliveries, both validators and 12 branches with the mask rerun.
- [x] [Fresh Voyage through three confirmed placements](notes/fresh-notebooks.md#across-the-nile). Nile hazards enabled. Ten consecutive pollen returns.
- [x] [Fresh Island through the Cinema](notes/fresh-notebooks.md#mysterious-island--20-december). First fragment, green jewel and reel three.
- [x] [Two fuel stops, four ants and Morse](notes/fresh-notebooks.md#two-fuel-stops-and-four-ants) through Sydney on the same Voyage notebook.
- [x] [Gus and Bernie](notes/fresh-notebooks.md#both-photographs) through Devil's Passage after revisiting Forest.
- [x] [Surface with a labeled gulper and place piece 05](notes/fresh-notebooks.md#fourth-placement). Four earned pieces on a fresh Voyage run.
- [x] [Complete the bridge and save at Secret Cache](notes/fresh-notebooks.md#passage-to-the-pit).
- [x] [Mexico, Caracas and the complete map](notes/fresh-notebooks.md#mexico-and-the-last-two-pieces). Timed lights assisted. Entered the known combination.
- [x] [Make the blue elixir](notes/fresh-notebooks.md#the-lab-remembers-fewer-ingredients-than-it-draws) after a failed mix in the same process.
- [x] [Voyage from a fresh notebook through Hollywood](notes/fresh-notebooks.md#one-drop-of-oil). No river bypass or boiler oil. Robot oiled.
- [x] [Repeat the optional Caracas clue route](notes/phase-5-regressions.md#the-clue-before-the-lock) from the five-piece notebook. Four feeds, displayed digits, chest and sixth placement on the six-game player.
- [x] [Repeat all 15 cold restores, all three assisted endings and check for non-silent output in all six games](notes/phase-5-regressions.md#six-game-player). Listening and synchronization checks remain open.
- [x] [All eleven out, blue jewel and nine canoe photographs](notes/fresh-notebooks.md#eleven-out-in-one-round) from the fresh Island notebook.
- [x] [River crossing, recorded phrase and telescope](notes/fresh-notebooks.md#river-to-the-recorder) to Cliffs.
- [x] [Second fragment and laboratory](notes/fresh-notebooks.md#two-fragments-and-an-open-grate), all three forest prints and two fitted pieces.
- [x] [All three jewels, two keys and the termite mound](notes/fresh-notebooks.md#hover-rewards-and-the-mound) into Gallery A.
- [x] [A, C and D to the completed stele](notes/fresh-notebooks.md#a-c-and-d-without-a-gallery-reset) without a new seed on gallery entry.
- [x] [Coast, mask and egg](notes/fresh-notebooks.md#coast-and-cave), then straight to the pit and [the laboratory transformation](notes/fresh-notebooks.md#the-last-specimen).
- [x] [Shared native list restore](notes/native-lists.md) in three laboratories, truncated Voyage control and four clean starts.
- [x] [Trace the four candidate mechanisms](notes/generic-operations.md) in the Windows player and kits. Remove the clone assignment exception, BLUE resizing flag and two rotation flags. Preserve explicit null and distinguish absent object lists from populated imports.
- [x] [Repeat affected checkpoints](notes/generic-operations.md#regression-results) on the shared engine. Check both mask sizes and records, Album drag and cold reload, Istanbul score and the Island laboratory ending. Refresh all three Windows previews.
- [x] [Replace the terminal ID map](notes/inline-aliases.md), trace media restart and native point writing, and separate [hacks](notes/implementation-api.md#hacks) from [quirks](notes/implementation-api.md#quirks). Recheck both searches, both fittings, two Album reloads, rings and Island exit.
- [x] [Remove the cursor and timer exceptions](notes/owner-and-cursor.md). Verify normal-speed hovers and records, the assisted 3× engineers transition, Album cold restore, Istanbul scoring and all four launches.
- [x] [Trace .object through Windows BASIC](notes/variable-object.md). Remove the shared path exception. Check four fresh prints, two unequal Cabin weights, all launches and the World Broke terminal and cursors.
- [x] Replace the door resume and thumbnail sibling hooks with [shared Windows visibility rules](notes/visibility-lifecycle.md). Check both rides, all three notebook transitions, the Frog ball cold reload, Istanbul and all four launches.
- [x] [Investigate six cases](notes/six-cases.md). Replace the page filter with shared pending destination handling. Check unequal weights, all three thumbnails, Frog cold load, Istanbul, both rides and two bar returns against a disabled control. Three shipped data corrections remain scoped. The two remaining questions are covered below.
- [x] [Observe Album binding and World Broke bar reactivation in the original players](notes/retail-binding.md). Remove the card override and keep the bar correction. Check the two-item save, keypad, Hall, doors, thumbnails, Istanbul and Cabin. All 13 policies classified.
- [ ] Retest page 6 on a period Windows guest to distinguish the original mask fault from a modern-host or translated-save issue. Compare interleaved shared and main requests before relaxing queue barriers.
- [x] Compare [paused and stopped media and child pause on a move](notes/media-lifecycle.md) with both Windows hosts. Check both red door directions, repeated textures, the Island inventory and a short replacement at a late cel.
- [x] [Reverse playback after a shorter replacement](notes/media-lifecycle.md#counting-backwards). Check both Windows hosts and extra First Cel delivery in 2.0. Repeat Train, Messy Room and the clan questionnaire.
- [ ] Compare the briefing randomizer cadence to retail. Check single-cel tick scheduling, large time jumps and retained-subtree behavior before implementing addToWorld.
- [x] [Trace the point reader and image restart](notes/windows-streams.md). Replace the three list IDs, two Mask pairs and one movie ID. Check both cold reloads, both mask fittings, delayed background Show, the logo and the terminal. Run the [trace checker](tools/check-windows-streams.py) on private inputs.
- [ ] Check mode zero and an intentionally stopped image in another Windows 1.x project. Confirm the red door's unpause receiver independently of image restart.
- [ ] Compare [lingering empty cards](notes/fresh-notebooks.md#loose-frames), monkey key pursuit and telescope control. Separate transient artwork from progression.
- [x] [All three Albert stories from fresh notebooks](notes/fresh-notebooks.md), with input assistance and puzzle knowledge recorded. Island reached [both movies, credits and automatic exit](notes/fresh-notebooks.md#movies-and-credits) after the direct return from the egg.
- [ ] Repeat Album on one final build from a fresh notebook. The completed route changed builds at Cave.
- [ ] Exercise clean starts, save round trips, audio, input and critical puzzle states across all four. Track unresolved visual and timing differences separately.

## 6. Developer and installation guides

- [ ] Write the engine reference for loading, resources, object model, MiniScript, messages, scheduling, scenes, clones, geometry, rendering, input, text, Bitmap, Rotator, Tracker and persistence.
- [ ] Give semantics, type and return contracts, side effects, event order, failures, binary evidence, game examples, tests and confidence for the inventory.
- [ ] Complete four standalone guides from disc or installer to first play, including supported editions, layout, validation, save locations, troubleshooting and safe extraction.
- [ ] Index the diary and research, distinguish superseded instructions, and check links, licensing and attribution.

## 7. Reproducibility and packaging

- [ ] Retest from a fresh public clone with no private helpers. Install each game using only published instructions. Check the portable Windows package and dependency licenses.
- [x] Add [one command for eight asset-free checks](memories.md#run-the-asset-free-checks). Compare the pinned engine and verify the seven developer detector patches separately.
- [ ] Validate Linux and document macOS requirements where feasible. Record toolchain versions and release hashes.

## 8. Release

- [ ] Freeze the release candidate, rerun the matrix, resolve blockers and publish limitations. Keep retail status experimental until acceptance.
- [ ] Audit source and history for proprietary material. Publish source, binaries, checksums, changelog and tag. Prepare an upstream review guide.

## Additional Windows targets

- [x] [Fairy Tale](notes/fairy-tale.md) launch, butterfly motion, panning, stones mismatch, Jigsaw win, two-color painting and frame change, stage customization and Trivia question advance. Earlier four launch checks passed on the same binary.
- [x] [Painting reset, hard Jigsaw, movie clips and Trivia](notes/fairy-tale.md#painting-keyboard-and-activity-checks). All 24 drops, six clips started and 190 correct answers through rollover. Windows 95 portrait reset confirmed.
- [x] [Final journal spread](notes/alienwriter.md#last-spread-and-extended-input), backspace across Return, Western accents and cold load.
- [x] [Both Attic book rewards](notes/fairy-tale.md#both-attic-books) collected and reopened after quitting. Navigate Folio, Dictionary and Facts.
- [ ] Compare effects, brush cadence and audible playback with retail.
- [x] [Fun with Architecture](notes/architecture.md) project palette, 66 book pages, nine Help screens, all 45 shape IDs through save, clear and restore, Alt duplication, BMP export and assisted editable save and restore across processes. All six titles reached startup on the same Windows build.
- [x] [Zoom and printing](notes/zoom-print.md). Trace three button reveals. Match the PDF image to the BMP for construction, Painting and Set Builder. Recheck all six startups.
- [x] [Architecture dialogs and intro](notes/architecture.md#real-save-and-print-dialogs). Exercise real slot selection, transform then restore, Cancel and Save in the PDF prompt. PCem reveal sequence checked.
- [ ] Compare Architecture frame timing and sound, including the construction sound reference. Physical keyboard, mouse and printer review remains optional.
- [x] [AlienWriter journal](notes/alienwriter.md). Test typing, corrections, word wrap, deactivation, page turns, PDF and BMP output, authored quit and two cold launches. Check an entry beyond the 250-character split.
- [x] [Find the Word](notes/find-the-word.md). Solve two boards twice, check wrong and repeated guesses, reverse drags and exit. Exercise all four List Builder programs by diagnostic scene entry. Verify six Windows startups.
- [x] [Beck rewards and all ten boards](notes/find-the-word.md#unlock-all-ten-boards). Verify the unlock cap, 160 accepted words, rollover and a cold resume on board two. Add a local save and trace checker.
- [x] [Concentration and Houdini](notes/find-the-word.md#attic-concentration). Clear 20, 30 and 42 stones. Verify the matte hit fix, win both acts on all three difficulties and launch all six titles.
- [x] Launch all six titles on 9ca02c508481 and compare the regenerated series with the build source.
- [ ] Compare the word-game limit scene and matte behavior with retail. Compare the Windows control key pair and overflow with retail.
- [x] [Darkroom and journal](notes/find-the-word.md#capturing-a-photograph). Develop a print, file it and reopen it with only the named picture and notebook. Compare displayed pixels.
- [x] [Empty pockets](notes/find-the-word.md#empty-journal-pockets), 24-bit colors, independent selections, replacement, cold restore and missing-file recovery. Delete left the file intact.
- [x] [Retail folder comparison](notes/find-the-word.md#retail-photo-comparison). Test pocket drags, Delete, replacement, restart, decorative tops and the supplied picture. Verify archive fallback, blank override and replacement precedence.
- [x] Compare [World Works engineers](notes/owner-and-cursor.md#world-works-engineers-on-windows-95) through the first answer at normal speed. Both moved in both players.
- [x] Check [256-color retail photography](notes/find-the-word.md#photographs-on-windows-95). Complete BMPs, identical unpanned pixels, replacement and independent page selections. No rearrangement or deletion with tested gestures.
- [x] Fix [cold restore with a missing print](notes/find-the-word.md#an-empty-display-covers-the-pockets). Click one directly, turn forward and back, check the intact control and all six startups.

## Additional title — King of Dragon Pass

- [x] [GOG original](notes/king-of-dragon-pass.md) detector, record loading, indexed art, title and clan setup. Edited name appears on stockade. Clean startup checks on all seven titles.
- [x] [Default start through Fire 1330](notes/king-of-dragon-pass.md#first-season). Render homes, display population and resources, allocate magic, adjust planting, process two livestock transactions and return from the spiral menu.
- [x] Verify the production patch series and API register. Seven isolated Windows starts passed. The seasonal replay used diagnostic input.
- [x] [Generate regular candidates and fill seven seats](notes/king-of-dragon-pass.md#council-and-advice). Verify different faces on fresh starts, topic changes, deity allocation bonuses and two livestock actions through Fire.
- [x] [Inspect the encounter directory](notes/king-of-dragon-pass.md#encounter-programs) and trace the five options of 646 offline. Test the founding mood and a negative input.
- [ ] Finish candidate growth, chief exceptions, Reorganize, personality and topic choices, remaining answers and Tutorial. Compare with retail. Resolve lineHeight and music warnings.
- [x] [Opt-in encounter 646](notes/king-of-dragon-pass.md#encounter-playtest). Display story, advice and choices. Verify a question, both adoptions and decline. Return to Fire with different population totals.
- [x] Correct the [player snapshot](notes/king-of-dragon-pass.md#the-player-record). Scroll past the first five clans, refer to Greenwing and verify its name in Saga.
- [x] [Two seeded random encounters](notes/king-of-dragon-pass.md#random-encounters) via ordinary transactions. Check the boar compensation cost and both history entries. Recheck seven production startups.
- [x] [Hunt the boar](notes/king-of-dragon-pass.md#hunting-and-injuries) with wins and a loss. Verify the two wounded on Population. Check two responses to 476 by explicit preview and fix stale resources. Seven clean starts passed.
- [x] [Exercise all seven opening answers to 476](notes/king-of-dragon-pass.md#travelers-and-news), inspect treasure detail, send escorts with and without a noble, decline 477 and check 478 with a private clock advance. Recheck hunt, referral, patch series and seven clean starts.
- [x] [All four divinations in 477](notes/king-of-dragon-pass.md#divination) via 476. Compare officiants, magic costs, jewelry and outcome text on the same seed.
- [x] Verify [478 through ordinary seasonal progression](notes/king-of-dragon-pass.md#a-year-on-the-clock) with intervening 646 and Sacred Time. Check the year-end comparison and the new baseline at the next Sacred Time. Confirm Population and Saga in Sea 1332. Seven clean Windows starts and engine comparison passed.
- [ ] Compare divination against retail including myth gains, rare officiant fallbacks and pronouns. Check special delays, priority, richer expressions, treasure effects and remaining eligibility checks.
- [x] [Reconcile two Sacred Time reports](notes/king-of-dragon-pass.md#feeding-the-clan) with food production, meals, spoilage, births, initiations, crafts and market income. Check the three starting partners, delayed news and Sea 1332 households.
- [x] [Test short rations](notes/king-of-dragon-pass.md#when-the-grain-runs-out) with four controlled meals. Verify news 71, preservation of a slaughter while news is pending and recovery. Repeat the two-year volunteer route with the temple masks corrected.
- [x] [Pan and toggle trade routes](notes/king-of-dragon-pass.md#putting-trade-on-the-map). Open Mission for Jenestni and check the leader, guards and favor.
- [x] [Send ordinary caravans](notes/king-of-dragon-pass.md#a-caravan-comes-home). Check leader absence, overlapping orders, settlement, partial and full refunds, Dark Season recall and the returning speaker. Recheck the two-year volunteer route and seven Windows launches.
- [x] [Defend a caravan, buy, exchange, sell and bargain for treasures, establish a fourth trade route](notes/king-of-dragon-pass.md#trade-replay). Verify inventories, delayed receipt and the Seasonal market after another action.
- [x] [Test two roads and a wounded trader](notes/king-of-dragon-pass.md#replaying-the-two-roads). Check named attackers, initial credit, cargo return, temporary replacement and recovery.
- [x] [Resolve defended and captured treasure with overlapping orders](notes/king-of-dragon-pass.md#testing-two-orders). Check sale, refusal, escape and both independent receipts.
- [x] [Draw and select clan names](notes/king-of-dragon-pass.md#clicking-a-name-on-the-trade-map). Test a miss, a partner, home, recentering and Routes.
- [x] [Test a Duck refusal and a disputed treasure](notes/king-of-dragon-pass.md#exceptional-treasure-reports) with private setup. [Reverse the order of a receipt and scheduled news](notes/king-of-dragon-pass.md#a-receipt-and-a-scheduled-report) at the same due time.
- [ ] Reach Duck contact and contested item acquisition through play. Verify all four claimants, retail ownership after defense, enemy casualties, partner personalities, exceptional pricing and year-end event collisions. Check map frame margins, tribal labels and shading. Compare prolonged famine, recruitment, annual allocations and upkeep against the original. Complete Sacred Time reporting and yearly accounting. Trace year-end music input and the SeaSeason03 lookup.
- [x] [Repeat the two-year travelers route](notes/king-of-dragon-pass.md#regression-after-queue-changes), overlapping traders and seven Windows starts after changing report order.
- [x] [Recover three of the seven skipped encounters](notes/king-of-dragon-pass.md#three-visits-from-the-hunters). Exercise all five Odayla quest choices separately and replay the Humakti visit and hired hunters through seasonal selection.
- [x] [Exercise 1032, 1402, 1035 and 432](notes/king-of-dragon-pass.md#four-more-encounters-and-two-timers). Follow 1202 through spoken 1203 and silent 1204.
- [x] [Select two traders](notes/king-of-dragon-pass.md#the-two-traders), generate a foreign chief in 1031 and replay through Sea 1332.
- [x] [Save and cold restore](notes/king-of-dragon-pass.md#campaign-checkpoints) through the title screen. Repeat a delayed report and compare a caravan ambush, negotiation and receipt.
- [x] [Send gifts and negotiate an alliance](notes/king-of-dragon-pass.md#the-first-alliance). Verify a refusal and refund, expedition portraits, all four filters, the new alliance and a cold restart in Fire 1332.
- [x] Reject a damaged payload before campaign replacement and replay an earlier caravan slot. Verify the Anzarni saga entry.
- [x] [Complete The Making of the Storm Tribe](notes/king-of-dragon-pass.md#the-making-of-the-storm-tribe) with Korlmhy, see the meeting, answer the dead warriors and restore the blessing. Replay to Sea 1332 with the new curse encounter.
- [x] [Defeat Aroka and release Heler](notes/king-of-dragon-pass.md#two-kinds-of-proceed) on the kinstrife branch and return to management. Repeat Storm Tribe independently on the same build.
- [x] [Found a tribe](notes/king-of-dragon-pass.md#einarth-arrives) through the reputation reward, invite three clans, settle the moot and check the membership and name after restarting in Fire 1333.
- [x] [Elect a neighboring king](notes/king-of-dragon-pass.md#the-first-king), see the successful rites, check a deferred save and restore the royal clan.
- [x] [Elect Orlev](notes/king-of-dragon-pass.md#orlev-stands-for-election), check two losing bids, pass the rites, save and restore the ruler. Replay [two annual duties](notes/king-of-dragon-pass.md#the-price-of-a-promise) under Hengall through Sacred Time.
- [x] [Receive the ten-year ring](notes/king-of-dragon-pass.md#the-ten-year-ring) and save the future judgment. Test [both short endings](notes/king-of-dragon-pass.md#testing-the-judgment) separately with controlled inputs, including final saga saves.
- [x] [Arbitrate the priest dispute](notes/king-of-dragon-pass.md#who-testified), verify the witness and restore the verdict. Select a quester from the filtered list and [restore a Combat penalty](notes/king-of-dragon-pass.md#a-wound-and-a-lost-skill).
- [x] [Separate the two heroquest penalties](notes/king-of-dragon-pass.md#two-different-penalties), mirror Sacred Time magic and verify both clocks in the campaign.
- [x] [Resolve both Dark Woman choices on the tested rolls and restore the lost quester state](notes/king-of-dragon-pass.md#the-last-roll). Keep the royal and multiple-target cases open.
- [x] [Read fractional skill changes](notes/king-of-dragon-pass.md#a-fraction-of-combat) and verify the Daga and Storm Bull injuries.
- [x] [Win Orlanth and Aroka after the ten-year ring](notes/king-of-dragon-pass.md#aroka-after-the-ring) in the assisted campaign. Reload and verify all five rewards and the eighth quest flag.
- [x] [Complete Storm Tribe after the election](notes/king-of-dragon-pass.md#storm-tribe-after-the-election) and cold restore the two post-ring quest flags. Check a delayed hatch and two 31-cattle trades.
- [x] [Run the annual assessment on its due date](notes/king-of-dragon-pass.md#two-bills-in-one-winter). Verify one payment, the next assessment, the delayed lizards and 300 cattle.
- [x] [Resolve the kitten offer, marriage proposal and wedding](notes/king-of-dragon-pass.md#the-kittens-and-the-plow) in targeted replays. Restore the six-year news report.
- [x] [Reach the short victory and cold load the final saga](notes/king-of-dragon-pass.md#judgment-in-earth-1343) in the assisted campaign. Repeat the last three turns from a cold save.
- [ ] Play from a fresh unassisted founding. Check empty dispatches, skipped encounters, other verdicts, 876 and post-game restrictions. Check other speakers, the failed rites, succession, active sacrifices and the long campaign. Cover refusal, collapse, alternate clan promises, the long choice list and the other prophecy.
- [ ] Test dismissing the error and loading a valid slot afterward. Cover emissary ambushes, favors, tribute, feud resolution and concurrent orders. Test later years. Check conditional advice, treasure loss, chief exceptions, 1031 and 1402 raids, 434 and later encounters. Finish remaining kit behavior, diplomacy, heroquests and later tribal politics.

## Target eight — Maisy's Playhouse

- [x] Match the Windows detector pair against the linked v1.0.0 project headers and inventory the boot modifiers. See [the initial scan](notes/maisy.md).

- [x] [Test the boot records and six scene samples](notes/maisy.md#loader-replay). Register Bitmap, load MediaCue 2 and SysInfo 1, and check empty, truncated and older records.
- [x] [Follow the Windows player and plug-in dispatch](notes/maisy.md#the-front-door). Test the detector pair, boot, intro, door, easel, level change, credits, project exit and a cold restore using selected scene records and graphics.
- [x] Check the 27 cue warnings against the actual marker counts. Verify Do and Go delivery. Run clean launches of all seven earlier games.
- [x] [Start the full Windows disc](notes/maisy.md#full-disc) with the second segment copied from the disc root. Launch all seven earlier games with the same clean binary.
- [x] Follow compound assignment, incoming writes and indexed list targets through registration. Recheck 4BF9 and 90EE.
- [x] [Complete Gingerbread boards on levels 1–3](notes/maisy.md#who-catches-the-click), place decorations and check capture before print, dimensions and a second export.
- [x] Open all seven easel activities. [Complete a Hide & Seek round at every level](notes/maisy.md#the-silent-reveal) and two in a row on level 2.
- [x] Verify [Outside colors](notes/maisy.md#outside-colors) on three levels and [restore Painting idle prompts](notes/maisy.md#painting-choice-idle-prompts). Check input resets and launch all eight on build 770.
- [x] Check [Train’s broadcast](notes/maisy.md#train-and-the-empty-broadcast), complete level 1 Train, Window and [Messy Room](notes/maisy.md#four-tidy-rooms), move and remove a Gingerbread decoration.
- [x] Fix [62FF on shared-scene replacement](notes/maisy.md#the-outgoing-registry) and launch all eight games on build 775.
- [x] [Finish Camping, Train, Window and Messy Room](notes/maisy.md#the-higher-levels) at the outstanding difficulty levels.
- [x] [Repair Painting 3 and finish Painting 1–3](notes/maisy.md#the-placeholder-that-stopped-painting). Record [21 activity and difficulty combinations](notes/maisy.md#completion-matrix) across builds.
- [x] [Cold restore on complete media, keyboard dispatch and cursor resource inventory](notes/maisy.md#save-and-input-checks). Verify build 795 launches all eight games.
- [x] Compare [the Gingerbread print frame](notes/maisy.md#the-edge-of-the-page) and [cursor shapes and hotspots](notes/maisy.md#hands-and-hotspots) with Windows 95. Verify repeated exports and explain the white and peach hands.
- [x] Compare [house and foyer speech](notes/maisy.md#spoken-cues-and-keys) and verify Windows keyboard dispatch on the clean player. Sampling limits apply to the end of the retail foyer clip.
- [x] Repeat [three seeded boards](notes/maisy.md#clean-board-repeats) on clean 795. Check startup in the other seven games, active Windows packages, patch series and API inventory.

# Handoff

The patch target is ScummVM `2bbefad4a420d18cb50a67e18749df05638f1c9e` with the World Broke restoration at `722e066` as a regression reference. English Windows Magical Album has an assisted story completion. Fabulous Voyage also reached its ending with assistance. The current focus is four-game validation on English Windows. Keep the developer detectors separate from the engine patches.

## Current four-game build

[Phase 4 is underway](CHECKLIST.md#4-outstanding-gameplay-work). Read the [latest trace](notes/phase-4-gameplay.md#the-toucan-and-the-boundary-flag) and [diary](notes/dev-diary.md#one-bird-one-timeout). Build `fb5ee1fb74f5` from .private/four105 is active in all Albert previews. Clean tree .private/album-win64-build/album-win64.AiNY1r9v. Keep the independent World Broke repository separate. The 12 normal-speed branch checks passed before the Bitmap change. Long replay remains Phase 5.

The Amazon route is solved. In .private/depart/am102 use b1, b2, b4 and b6 traces with startup.log. b6 is the clean five-waypoint run. This probe used diag95. Private diag105 fly105 and fly106 both reached the Amazon after one click with the boundary bit corrected. The timer is unchanged. Private diag102 adds size logging to the fixed Bitmap implementation. Compare ca102 (old save) to cr102 (read by new code), and tc102 to tr102 to repeat102 for new saves. th102 covers genuine page overflow. capA105, capV105 and capI105 exercised both page and margin warnings on diag102. Next read [the total-photo trace](notes/phase-4-gameplay.md#why-the-total-warning-is-still-open). Use disposable copies only. Compare fresh Album occupancy length with the restored 40 entries inferred from failures. Trace nom.count and last-file reuse before and after reload. vs105.py decodes Voyage script GUIDs. Check Island rejected drops and 16762e when returning to a page. See [checklist](CHECKLIST.md) for remaining Album and retail work.

Album ad102 verified the [dragon delivery](notes/phase-4-gameplay.md#album-cross-check) with the shared change. Click the thumbnail at its center. The old oversized area is no longer clickable.

Private evidence under .private/depart includes wb94-* and wb94.py, Album aa95/aw95/as95/ax95, Voyage vn94 through vn97, vg95 and vn101, Island it95 through it100. Diagnostic input only. pilot100.py uses the private coordinate and pointer interface in the river scene. Voyage Playtest/Tester checkpoints/Nile cleared/Start.cmd starts a copy of the post-river notebook. Choose ac. Keep saves, inputs derived from the titles, logs and captures private.

After editing patches, run the [inventory check](notes/implementation-api.md#regeneration). The local parser wheels are already in .private/depart/api3deps. Set PYTHONPATH to that directory and use python -B tools/api-inventory.py .private/depart/worldkit/work/source.tar --check. Edit tools/api-cases.txt and regenerate without --check when the diff changes. Compare the built .private/album-win64-build/album-win64.AiNY1r9v using tools/check-series.py and the local .private/depart/worldkit/work/source.tar archive. Private diag90 traces in .private/depart/ra91 and it90 cover Album startup through 00-depart and Island Triceratops through the lab. No retail clipping conclusion. Preserve the Phase 4 and 5 follow-ups. The individual build numbers and route instructions below are historical.

## Island checkpoint

All three English Windows stories reached assisted endings. [A, C and D](notes/sequel-launch.md#five-seeds-across-a-c-and-d) and [B](notes/sequel-launch.md#five-seeded-runs) passed seeds 41 through 45 with ordinary turns and adaptive mouse steering. it51 through it55 used seed50 from Gallery A. Gallery D still did not save after narration in it52. Keep Third stele fragment. [Static prop repair](notes/sequel-launch.md#three-reversed-points) verified on it56 from Triceratops. Click the covered thermometer once. [Recorder and telescope](notes/sequel-launch.md#loose-telescope-retest) visible and usable in it57 from Cabin.

[Restore timer race](notes/sequel-launch.md#restore-race-reproduced) reproduced in it63 at 100 ms per final attic frame. it64 with the fix and it65 cold from it64/saves preserved all 77 pairs. The diagnostic inputs are q63.cpp and diag60.cpp in the private lab. Current .private/i65stage-island passed startup and source replay matched 69 engine patches plus the separate detector.

[French package](notes/sequel-launch.md#french-automatic-package) inspected privately under .private/w98/fr. Native launcher, no guest disk. No Windows installation. The original player was not run. Prefer a retail recording or a late-game native checkpoint for D and card edges. No 254 in either D block. Keep old hooks. [Targeted regressions](notes/sequel-launch.md#earlier-game-checks-after-the-timer-fix) used private rg70build.sh and ra70, rv70, rg70-natural-busy and rg71-shop under .private/depart. Allow 142 s for shop. No change to engine or previews. The full World Broke route remains to be repeated on the current stack.

Windows preview 95236ba27a00 passed clean startup. Launch Island Playtest/Play.cmd or Start.cmd under Tester checkpoints. Choose ac with down, up, OK. Escape in the attic speeds the return. Each launcher copies the save to a new trial. Gallery B starts in the alternate grid. Three jewels starts before the mound. Triceratops has both keys for the computer. For the ending choose (531,441), wait ten seconds, drag (610,170) to (323,337), wait for the X-ray and click (124,147). See [build steps](README.md#build-and-stage-mysterious-island). Preserve Album and Voyage.

Private .private/depart it36 from Three jewels saved Gallery B after sealing hole2. it37 from Triceratops solved the computer on i10island. it38 started from a later autosave in it34/saves. Use the Triceratops tester copy instead. it39 diag38 traced the missing dinosaur. it40 i11island replayed the ending after resizing. it41 to it45 used seed41 from it36/saves with fixed seeds and mouse steering, [five clears to C](notes/sequel-launch.md#five-seeded-runs). it46 i11island verified Observatory to Cliffs. Previous normal stage .private/i11stage-island. Clean source replay matched 67 engine patches plus separate Island detector.

Private .private/depart it30 lost a ball. it31 used antplay with biased random turns to clear [A](notes/sequel-launch.md#through-gallery-a), C and D. No steering code in the patch or preview. it32 cold-checked C. it33 on i9island reloaded the third piece and stopped loading the coast. it34 on i10island from it33/saves verified the tagged vector patch through sailing and the ending. it35 cold-checked it34/saves from the passage. Normal stage .private/i10stage-island. Clean replay matched 66 engine patches plus the separate Island detector.

Private .private/depart runs it19 from it16/saves, i7island. Use parrot19.py with the recorder on the page as described in [the trace](notes/sequel-launch.md#recording-the-parrot). it20 loaded it19/saves in i8island and isolated the hidden view after fixing Tracker. it21 loaded the same save on i9island with clipping. it22 replayed the river from it17/saves. Clean replay from the pin checked 65 engine patches and the separate Island detector. Verify the radio and telescope inventory graphics, compare clipped images in earlier games and revisit the termite puzzle. No media or detector edits.

it23 verified that save. For the robot replay use a copy of the Cliffs tester checkpoint before pickup. The private cliff21.py steering body uses the coordinate dump after narration and assumes the robot has not started. The final patched player is i9island and the normal stage is .private/i9stage-island.

Private .private/depart traces it1 and it2 reproduce the cover, it4 clears it but has white rectangles, it5 fixes the display and reaches Promontory, it6 restores the misplaced cover, it7 loads the same it4 save correctly and saves on Promontory. it8 reloads that save and wins with assisted mouse input. it9 reopens the it8 after-flight save at 1a0874. i6island is the corresponding diagnostic build, irun.py the runner, input via probefact2.py helpers. i6build.sh uses the private Q6EVliAA tree and restores the Voyage detector afterwards. Stage only the normal executable. Clean source replay checked 62 engine patches plus Island detector. No original assets in version control.

## Shared engine checkpoint

Read [the behavioral review](notes/quirks.md) before splitting the patch series. The final element patch supersedes the scale-only rule. Keep clone timing provisional. World Broke regression tests must use the original MPX (7ecf6295 prefix). The previously edited copy was an experiment. The current source handles MN15 in memory. Current Windows previews 02252b0523c2 (Album) and 0c232cf31f0d (Voyage) passed clean startup. See the review for the exact gameplay test boundary.

The [latest full World Broke replay](notes/quirks.md#synchronized-3x-replay-on-original-media) supersedes the accelerated runs below. Private r4full, r4driver.log, r4run.py, r3launch.py and r3verify.py under .private/depart. The synchronized SDL test used r4build.sh. Keep the speed changes private. All 1,024 inputs matched without retries. The separate original-data r4-natural-busy and r4-shop tests passed at normal speed.

## Where to resume

Start with the [Voyage ending](notes/voyage.md#ending-and-reel-5). English Windows reached all six pieces, the boiler, clockwork, cave and reel 5 through its final frame. Assisted across builds. Keep the earlier private Nile bypass out of every distribution. The timed challenges used log-assisted mouse input and Caracas used the guide combination.

Next validate the river with collisions on, then the phonograph, toucan and Amazon route starting at Five parchments. Recheck the whole route with both new shared fixes, including the ascent. Compare margin frame offsets and the persistent photo warning against the original. Run the synchronized World Broke regression on the latest series. Its last full pass predates objectID, forward loop wrap and local alias destination support. Both sibling stacks applied. Current stack is 61 engine patches plus one developer detector.

New private traces under .private/depart are vt28 (boat and first assertion), vt29 (stack), vt30 (path fix through Mexico), vt31 (alias comparison at Sydney), vt32 and vt33 (four-piece restores), vt34 (airfield), vt35 (new player from Mexico through film5), vt36 and vt37 (five-piece and completed map restores), vt38 (lab restore). The r9all.sh build used the ignored Q6EVliAA tree. Keep diagnostic code out. Under Voyage Playtest/Tester checkpoints use Crocodile Island, Gulper, Four parchments, Airfield, Mexico, Five parchments, Six parchments, Easter Island or Final boiler. Each Start.cmd copies its save before launch. Mexico starts with the ant in the upper right. Final boiler starts with the potion in the laboratory.

Use Voyage Playtest/Play.cmd for normal play. Under Tester checkpoints choose Start.cmd then AC with the arrows and confirm. Istanbul starts before the rings. Cairo starts before the river with a loose Sphinx print. Sphinx reproduces the missing margin print. Two parchments reopens Cairo after the bypass. Assembly is before the world map. Borneo starts on the map with the labeled print. Three parchments reopens the assembly after the dragonfly win. Preserve user saves.

Private .private/depart logs include vv7 (Harbor), vv12 and vt1 (rings), vt2 (discarded hit test), vt4 (rotation), vt5 (plate), vt6 (frog restart), vt7 (margin issue), vt8 (Cairo cold load), vt9 (pointer pilot), vt10 (explosion alone suppressed, still lost), vt11 (both collision senders suppressed, second parchment), vt12 (fresh vr6 with both pieces, temple, assembly and dragonfly) and vt13 (Borneo cold load, re-grab the print if it misses).

vt25 used normal speed and r4pollen.py (five, six, then reset) and r5pollen.py (ten deliveries without a reset). vt26 verified the isolated r4three save. The island of Borneo is complete. Keep these private saves out of commits.

The Manila tester checkpoint and .private/depart/r4manila are before the red button. vt25 is the failing boat case. vt27 on the element ID patch passed two block/release cycles.

vt25 used normal speed and r4pollen.py (five, six, then reset) and r5pollen.py (ten deliveries without a reset). vt26 verified the isolated r4three save. The island of Borneo is complete. The next route from [GameBoomers](https://www.gameboomers.com/wtcheats/pcUu/unclealbertfabulousvoyage.htm) is to refuel and reach Crocodile Island, then use the submarine for the gulper photo. Check against actual gameplay. Keep these private saves out of commits.

The Manila tester checkpoint and .private/depart/r4manila are before the red button. vt25 is the failing boat case. vt27 on the element ID patch passed two block/release cycles. Use p17 from the Three parchments checkpoint after taking the Bangkok key on p15. In 1a546d track the 80663 map center relative to the stationary 7b719 boat. Record actual fuel changes before designing a mouse driver. The new stack has 59 engine patches plus one developer detector. The full World Broke validation predates the last objectID patch. The sibling release and diagnostic stacks applied with it.

For Island, see the [original sequel comparison](notes/sequel-launch.md#merged-engine-and-factory-data). Inspect duplicate scene starts at the landing and objects receiving clicks above the book. Recheck name persistence via a restart.

The [shared engine](notes/dev-diary.md#one-engine-two-restoration-projects) is in both public histories. World Broke's public checkout is work/github-restoration under the sibling project. Use its own build script and detector. The Windows 0.2.0 release passed the packaged normal-speed tests with the existing corrected Manny data. Keep the sibling private checkout at the pin for comparison. Never publish private history or fixtures. Use only the detector intended for each build.


**English Windows story completed.** Start from Album Playtest / Tester checkpoints / Last statuette / Start.cmd and select ac. The [Grotto table](notes/album-cellar.md#seven-deliveries-and-the-treasure) gives the final Factory pickup and drop. Check 766, then 800, both ending scenes and the return to animated gold. Treasure found / Start.cmd resumes on gold. Both passed fresh processes. For the longer replay use Seven statuettes and follow [the pit and photos](notes/album-cellar.md#two-falls-and-two-photos) and [the telescope](notes/album-cellar.md#looking-through-the-telescope). The assisted route used normal-speed mouse automation with private live position logging. No edited trial, save merge or forced win contributed. The public patches contain no automation.

Next test the ending by hand in the clean preview. Check the brief stray print after Pyramid delivery and the offset margin miniatures against the original. Record a clean manual timed route before treating difficulty as verified. Keep the retail detector unsupported. A story win leaves optional activities, alternate paths, other editions and broader engine compatibility open.

Earlier checkpoints are available for regression tests. [The fly and two timers](notes/album-laboratory.md#the-fly-and-two-timers) and [sixth statuette](notes/album-laboratory.md#sixth-statuette) cover green. Under Album Playtest / Tester checkpoints, launch Start.cmd and choose ac. Five statuettes follows Factory. Garden door has 007. Spiderweb is ready for the fly. Six statuettes has green at (179,346) after a fresh reload. For red take p27 (389,441) and repeat the flute demonstration five times. See [Woodlice](notes/album-timed-games.md#woodlice-and-red-statuette). Keep the earlier edited red trial isolated. Check for the missing ladybug print on Garden restore, compare looping timer ties with the original runtime and check reward movie side panels.

See [Factory through Spiderweb](notes/album-laboratory.md) for the middle of the route, [Cellar, Desert and Cave](notes/album-cellar.md) for the two statuettes and [camera and dragon](notes/album-camera.md) for the preceding route. Windows build 14d0647d3f81 includes 48 top-level patches, the separate Album detector and [UA Mono](fonts/README.md). Both [English Windows sequels](notes/sequel-launch.md#merged-engine-and-factory-data) reached opening spreads. Their startup reader ships here. Their detectors remain private.

Earlier route details follow. Restored full-size objects are visible again and coordinates survive the tested reloads. All eight slime covers, the Workshop drill, the Cellar hole, the Desert papyrus and Sarcophagus torch worked via normal-speed input. Use the private Tester checkpoints under Album Playtest, run Start.cmd and pick ac. Cave fuse predates the torch. Cave torch includes it. Open Two statuettes for the post-mouse Cellar save. The normal-speed fuse replay followed the shuffled light via mouse moves. Switch on the underground light before selecting the camera, turn it off, then click the mouse with minimal hover. Two statuettes passed a fresh reload. The third reward and photo were visible after restarting. Use the private Laboratory and Three statuettes checkpoints. Pond frog is the pre-crossing trial. Four statuettes resumes after blue on the drained Pond. Use Scale 120 (first notebook ac) for the timed Factory test. The gauge fix and [correct switch route](notes/album-laboratory.md#the-three-factory-exits) passed. Five statuettes is a fresh reload verified Factory win. Keep the blank attribute experiment private. Use _set_error_mode(_OUT_TO_STDERR) in private Windows probes to avoid assertion dialogs. Check the blue ball restore stall separately. The ship on the map only closed it. Keep the separate assisted red trial out of this notebook.

1. See [timed games and rocket](notes/album-timed-games.md) for the seeded normal-speed asteroid win, five private checkpoints and assisted woodlice reward. Earlier routes are in [gameplay progress and puzzle routes](notes/album-progress.md) and the [first-page route](notes/album-depart.md). Use normal speed for acceptance. A private 3x `_playTime` probe shortened debugging, but video and sound use separate clocks. Never include probe input, speed changes or tracing in the playtest.
2. For earlier failures consult [boot](notes/album-windows-boot.md), [notebook input](notes/album-windows-entry.md) and [factory restore](notes/album-windows-factory-state.md). For media staging use the release fingerprints in the [specification](Uncle%20Albert%20ScummVM%20Technical%20Specification.md). The full MPX is 308,697,831 bytes. Ignore the duplicate 286-byte ISO artifact.
3. Use the [Windows kit probe](notes/windows-kit-probe.md) to check ThereWare Rotator masking and Hoologic photo capture. The Frog ladybug's animation renders with default ink, indexed 90×90 source and white corner index 255. Ordinary inventory sprites already use background matte. Check which modifier supplies masking in the original before changing any default ink. Confirm cel selection, angle, scale, shadow and hit tests against the original.
4. Rerun the [World Broke smoke test](notes/album-depart.md#world-broke-smoke-test) for shared changes. Avoid applying the common list, behavior, movie Stop, hotload, slide and vector fixes twice. Test authored progress separately from the shipped notebook template.

## Local state

- Supplied discs and the completed authoring archive remain in `uncle albert/`. The clean engine, restoration code and original logs remain in the sibling restoration repository.
- Private Voyage PE extracts are in `.private/reversing/ua2-win/`. Recreate them from `Uncle Voyage.iso` → `voyage/Data/RESOURCE/` if they are absent. They and the original downloads are ignored by Git.
- Private Album media and startup logs are under `.private/album-boot/`. Its `build-path` file points to the disposable Arch WSL build. WSL works with escalated service access. The original title player and authoring tool were not run. Ghidra and guest runtime work remain pending.
- Keep the retail unsupported row while completing normal-input and Bitmap acceptance checks.

## Windows playtest

`Album Playtest/Play.cmd` launches the last verified Windows x64 build. Each player version lives in `builds/`. The active marker points to the checked version. The playtest keeps its own game directory, saves, `player.ini`, screenshots and logs.

When engine patches change, use an MSYS2 UCRT64 shell with Git for Windows on PATH. Build to a new ignored staging directory. Keep the build and temp directories on the workspace drive. Use the [build instructions](README.md#build-the-windows-x64-player) to create the source archive.

```sh
bash tools/build-windows-preview.sh .private/source.tar .private/album-win64-staging-NEXT
```

From the workspace root in PowerShell, run the refresh with Windows Python:

```powershell
python -B tools/refresh-windows-preview.py .private/album-win64-staging-NEXT
python -B tools/refresh-windows-preview.py .private/album-win64-staging-NEXT --voyage
python -B tools/refresh-windows-preview.py .private/album-win64-staging-NEXT --island
```

Add `--media .private/album-boot/game` only when the playtest lacks a game directory. The refresh verifies the package and media, tests native startup through name selection with a disposable profile, and switches the marker only after the test passes. It keeps the existing saves, settings, screenshots and previous player versions. Local build/probe output and the playtest are ignored.

## Validation and sequels

The [3x World Broke test](notes/dev-diary.md#the-3x-replay) on the separate restoration passed check_full.py with two retries. The private first driver exited on divergence, the player stayed running and closed normally after the resumed inputs. For a repeat inspect .private/depart/full3, drivew.py, resume.py and assisted.py. Make the resume index a lookup by reference serial before reuse. The Album-only compatibility probe stopped in GlobalAssets. No speed or sibling test changes ship.

For the sequels review [launch evidence](notes/sequel-launch.md) and compare the factory data and starting inventory on the current stack, with separate private detectors.

## Final merge checks

See [the merged replay](notes/dev-diary.md#the-merged-replay-reaches-the-ending). Private mixed2/startup.log passed the public check_full.py and validatemix.py. combined.py and resumeW.py drove it with one repeated click at action 57. Guard each elevator by waiting for the correct red door before the next unattended run. Keep the accelerated test separate from the 0.2.0 normal-speed package checks (test2shop and test2natural-busy). The 3x clock, other private probes and disabled unsupported flags for the sequels are absent from the active Album preview. Its 22 engine files differ from the pin by 2,161 insertions and 148 deletions, excluding detection. Script checkcombined.py verified the published patch stack against the build. The final two local checkpoints are Last statuette and Treasure found. All 26 private checkpoint launchers now include the build's font directory.

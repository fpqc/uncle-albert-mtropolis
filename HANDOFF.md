# Handoff

The patch target is ScummVM `2bbefad4a420d18cb50a67e18749df05638f1c9e` with the World Broke restoration at `722e066` as a regression reference. English Windows Magical Album has an assisted story completion. Fabulous Voyage also reached its ending with assistance. The current work is **Mysterious Island**, English Windows. Keep the developer detectors separate from the engine patches.

## Island checkpoint

Start with [Canoe and river](notes/sequel-launch.md#canoe-and-river). English Windows Island, 08-C-cabane 1a3e32. The assisted route has the first fragment and green and blue jewels. The pit, tower vane, nine pictures and four river screens are solved. The termite mound is playable but unsolved. No game data or detector changes.

Windows preview 975fdc8dee69 passed isolated startup. Launch Island Playtest/Play.cmd or run Start.cmd under Tester checkpoints. Choose ac with down, up, OK. Escape in the attic speeds the return. Each launcher copies the save to a new trial. Secret cache starts before the timed snakes. Blue jewel, Termite mound, River, Ladybug and Cabin are new. See [build steps](README.md#build-and-stage-mysterious-island). Preserve Album and Voyage.

Private .private/depart runs it14 and it15 confirmed the jewel from it10/saves. The first ant contact locked it14. it16 started from it14/saves on i7island with the collision guard. Pinned clean replay checked 63 engine patches and the separate Island detector. it17 restored the mid-river save and independently reached the cabin. it18 cold-loaded Cabin with both jewels and the parrot. Start it19 from a copy of it16/saves with i7island, probefact2.py, scene='1a3e32'. Keep it16/saves intact. Check the recorder and telescope next. Also revisit the termite puzzle, monkey key and pelican. See the [contact test](notes/sequel-launch.md#termite-collision-loop) before generalizing the guard.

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
python tools/refresh-windows-preview.py .private/album-win64-staging-NEXT
```

Add `--media .private/album-boot/game` only when the playtest lacks a game directory. The refresh verifies the package and media, tests native startup through name selection with a disposable profile, and switches the marker only after the test passes. It keeps the existing saves, settings, screenshots and previous player versions. Local build/probe output and the playtest are ignored.

## Validation and sequels

The [3x World Broke test](notes/dev-diary.md#the-3x-replay) on the separate restoration passed check_full.py with two retries. The private first driver exited on divergence, the player stayed running and closed normally after the resumed inputs. For a repeat inspect .private/depart/full3, drivew.py, resume.py and assisted.py. Make the resume index a lookup by reference serial before reuse. The Album-only compatibility probe stopped in GlobalAssets. No speed or sibling test changes ship.

For the sequels review [launch evidence](notes/sequel-launch.md) and compare the factory data and starting inventory on the current stack, with separate private detectors.

## Final merge checks

See [the merged replay](notes/dev-diary.md#the-merged-replay-reaches-the-ending). Private mixed2/startup.log passed the public check_full.py and validatemix.py. combined.py and resumeW.py drove it with one repeated click at action 57. Guard each elevator by waiting for the correct red door before the next unattended run. Keep the accelerated test separate from the 0.2.0 normal-speed package checks (test2shop and test2natural-busy). The 3x clock, other private probes and disabled unsupported flags for the sequels are absent from the active Album preview. Its 22 engine files differ from the pin by 2,161 insertions and 148 deletions, excluding detection. Script checkcombined.py verified the published patch stack against the build. The final two local checkpoints are Last statuette and Treasure found. All 26 private checkpoint launchers now include the build's font directory.

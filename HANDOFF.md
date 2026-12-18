# Handoff

The patch target is ScummVM `2bbefad4a420d18cb50a67e18749df05638f1c9e` with the World Broke restoration at `722e066` as a regression reference. English Windows *Magical Album* now renders the first spread, supports the whistle pickup and draggable object tutorial and opens the frog spread. Keep the [developer detector](patches/dev/album-win-en-detector.patch) separate. The retail row stays unsupported.

## Where to resume

**All seven on one notebook.** Use Seven statuettes / Start.cmd and select ac. The [red reward and save](notes/album-timed-games.md#seventh-statuette) passed a fresh restart. Keep all original data unchanged. Mouse automation read live stone positions in a private build. No game edits, score override or save merge contributed to this notebook. The public build contains no automation.

Resume at [the pit](notes/album-cellar.md#pit-trial-on-the-seven-reward-notebook). Go directly to p16 (355,39), activate the slab at (361,316) and steer both scorpions with fire. Trace 412, 413, 405 and 402. The Pyramid wants mummy and scorpion prints. The separate Desert test captured the scorpion, but this notebook still needs both. Treasure Island, final placement and ending remain unverified.

Earlier checkpoints are available for regression tests. [The fly and two timers](notes/album-laboratory.md#the-fly-and-two-timers) and [sixth statuette](notes/album-laboratory.md#sixth-statuette) cover green. Under Album Playtest / Tester checkpoints, launch Start.cmd and choose ac. Five statuettes follows Factory. Garden door has 007. Spiderweb is ready for the fly. Six statuettes has green at (179,346) after a fresh reload. For red take p27 (389,441) and repeat the flute demonstration five times. See [Woodlice](notes/album-timed-games.md#woodlice-and-red-statuette). Keep the earlier edited red trial isolated. Check for the missing ladybug print on Garden restore, compare looping timer ties with the original runtime and check reward movie side panels.

See [Factory through Spiderweb](notes/album-laboratory.md) for the latest gameplay, [Cellar, Desert and Cave](notes/album-cellar.md) for the two statuettes and [camera and dragon](notes/album-camera.md) for the preceding route. Windows build 58b8722bdf53 includes 45 engine patches plus the separate Album detector. The two [English Windows sequels](notes/sequel-launch.md) reached the attic sequence with private detector overrides. No sequel changes ship here.

Five of seven statuettes on one notebook with normal-speed mouse automation. Restored full-size objects are visible again and coordinates survive the tested reloads. All eight slime covers, the Workshop drill, the Cellar hole, the Desert papyrus and Sarcophagus torch worked via normal-speed input. Use the private Tester checkpoints under Album Playtest, run Start.cmd and pick ac. Cave fuse predates the torch. Cave torch includes it. Open Two statuettes for the post-mouse Cellar save. The normal-speed fuse replay followed the shuffled light via mouse moves. Switch on the underground light before selecting the camera, turn it off, then click the mouse with minimal hover. Two statuettes passed a fresh reload. The third reward and photo were visible after restarting. Use the private Laboratory and Three statuettes checkpoints. Pond frog is the pre-crossing trial. Four statuettes resumes after blue on the drained Pond. Use Scale 120 (first notebook ac) for the timed Factory test. The gauge fix and [correct switch route](notes/album-laboratory.md#the-three-factory-exits) passed. Five statuettes is a fresh reload verified Factory win. Keep the blank attribute experiment private. Use _set_error_mode(_OUT_TO_STDERR) in private Windows probes to avoid assertion dialogs. Check the blue ball restore stall separately. The ship on the map only closed it. Keep the separate assisted red trial out of this notebook.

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

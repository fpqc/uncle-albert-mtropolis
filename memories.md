# Build guide and project memories

[Project home](README.md) · [Build](#build-the-windows-x64-player) · [Launch and smoke test](#one-player-four-directories) · [Validation](#validation-status) · [Playthrough index](#how-far-does-it-play) · [Engine reference](#engine-reference)

Build one experimental Windows x64 player for four English Windows releases. The source is [ScummVM 2bbefad4](https://github.com/scummvm/scummvm/tree/2bbefad4a420d18cb50a67e18749df05638f1c9e) plus the patches in this repository. Supply your own games. The build requires no game files or second restoration checkout.

| Game | Launcher argument | Setup |
| --- | --- | --- |
| The Day the World Broke | `worldbroke` | [Five original files](#the-day-the-world-broke) |
| Uncle Albert’s Magical Album | `album` | [Album media](#stage-magical-album) |
| Uncle Albert’s Fabulous Voyage | `voyage` | [Voyage media](#build-and-stage-fabulous-voyage) |
| Uncle Albert’s Mysterious Island | `island` | [Island media](#build-and-stage-mysterious-island) |

[Completion checklist](CHECKLIST.md) · [Development diary](notes/dev-diary.md)

## Help test the games

[Human playtest instructions](notes/human-playtest.md) · [Download the 15 checkpoints](https://github.com/fpqc/uncle-albert-mtropolis/raw/refs/heads/main/playtesting/albert-checkpoints.zip)

Start with Magical Album's Asteroids, Woodlice, Factory and scorpion puzzles at normal speed. The optional ZIP includes game-generated notebooks, previews and captured pictures. It requires your installed games and patched player. Keep the pack separate from engine patches, automated fixtures and binary distributions.

## Engine reference

The [implementation inventory](notes/implementation-api.md) maps the changes in 27 engine files to 46 game and regression cases. Find [numeric events](notes/api/lookup.md#events-and-numeric-attributes), [script attributes](notes/api/lookup.md#script-attributes), or [follow a photograph through the engine](notes/implementation-api.md#plug-in-dispatch). Each signature links to its patch. The [exception register](notes/phase-2-audit.md#exception-register) explains which behaviors remain title-specific.

## Validation status

**[Four launches passed](notes/phase-4-gameplay.md#windows-verification-after-the-print-fix)** on Windows build `8c8b8a4d93b2` after the [engine and quirk audit](notes/phase-2-audit.md). The same executable auto-detected all four directories, reached notebook selection in all three Albert games and started World Broke’s intro.

[Two items on Frog](notes/phase-4-gameplay.md#two-replies-on-frog) survived a cold start. [The ball's wooden card](notes/phase-4-gameplay.md#which-card-did-the-ball-hide) now disappears on expansion. On Island, [Bernie’s restored print](notes/phase-4-gameplay.md#bernie-after-a-cold-start) passed the frame’s weight check. [Storing a photograph](notes/phase-4-gameplay.md#retiring-the-full-print) now hides its full-size border and caption.

**Island saves** — [Gallery D now saves](notes/phase-4-gameplay.md#gallery-d-test). A solved gallery restores the collectible fragment. For the original game or older builds, save in C and again on the stele page.

**Photo capacity** — The [40-photo limit](notes/phase-4-gameplay.md#photo-test) uses the original warning. Free a slot before taking another photograph. Back up older notebooks before loading them. The fix prevents new overwrites and cannot repair old ones.

**Album tip** — collect the whistle before saving the first spread. If you already saved without it, [move the ball to the margin and use the second tab](notes/phase-4-gameplay.md#the-whistle-after-a-retail-restore). The [inventory fix](notes/phase-4-gameplay.md#the-blue-ball-on-the-next-restart) addresses a later stall at “Please wait.”

**Back up your Voyage notebook before shot 40.** All three games showed [page and margin warnings](notes/phase-4-gameplay.md#filling-the-notebooks), but extra shots can reuse the last filename without a total-photo warning. [Retail Voyage](notes/phase-4-gameplay.md#the-fortieth-photograph-in-retail-voyage) saved shots 40, 41 and 42 under the same filename. Only the last image survived on disk. [Reloading and saving again](notes/phase-4-gameplay.md#cold-start-with-42-exposures) dropped all three notebook references.

**The Day the World Broke** reached the credits on an earlier [recorded route](notes/quirks.md#synchronized-3x-replay-on-original-media). The [latest targeted checks](notes/phase-4-gameplay.md#world-broke-first) cover Manny, inventory, text and rendering. Full-route validation on the combined player is pending.

> **Validation in progress.** All three Uncle Albert games have reached their endings on assisted routes. We are checking manual play, timing, save restoration and cross-game regressions. Retail detection remains unsupported. See the [ending tests](notes/album-cellar.md#seven-deliveries-and-the-treasure) and [World Broke replay](notes/dev-diary.md#the-3x-replay).

**Voyage has reached the ending with all six parchments.** Validation is ongoing. The English Windows route used an earlier private Nile collision bypass, automated mouse input at normal speed for several puzzles, and the walkthrough combination in Caracas. The public build keeps the river challenge intact. A [separate normal-speed run](notes/phase-4-gameplay.md#nile-with-active-collisions) cleared the river with automated steering and active collisions. A later [Amazon run](notes/phase-4-gameplay.md#four-trips-through-the-amazon) guided four caterpillars and opened the chest using the displayed clue. The [boundary fix](notes/phase-4-gameplay.md#the-toucan-and-the-boundary-flag) got the bird to leave on one click in two normal-speed tests. The [thumbnail fix](notes/phase-4-gameplay.md#a-photograph-in-the-margin) restored the Sphinx from a margin save. Wait for narration before trying controls. [Voyage setup](#build-and-stage-fabulous-voyage) · [Gameplay trace and known problems](notes/voyage.md)

**Mysterious Island reached both ending movies.** The first route used automated input and a private test player with biased random turns in the ant galleries. The Windows preview uses ordinary random turns. The last stretch from the third stele fragment ran without that adjustment. [Island setup](#build-and-stage-mysterious-island) / [Diary](notes/dev-diary.md#three-books-three-endings) / [Ending replay](notes/sequel-launch.md#tom-and-the-ending)

**All four galleries passed seeds 41 through 45** with adaptive mouse input and ordinary turns. See [A, C and D](notes/sequel-launch.md#five-seeds-across-a-c-and-d), [B](notes/sequel-launch.md#five-seeded-runs) and the [restore diary](notes/dev-diary.md#the-hatch-was-in-the-notebook). The [computer](notes/sequel-launch.md#the-computer) accepted both keys and the code. The [Rotator fix](notes/sequel-launch.md#rotator-inventory-frames) made the saved dinosaur visible. The [cabin fix](notes/phase-4-gameplay.md#the-weight-of-a-cabin-photograph) restores photographs after turning pages. [Margin restore](notes/phase-4-gameplay.md#recovering-the-shared-photo-weight) now preserves a photograph’s saved weight. Card alignment needs comparison with the original.

[French package comparison](notes/sequel-launch.md#french-automatic-package) and [earlier game regression checks](notes/phase-4-gameplay.md#world-broke-first) on the 69-patch engine. [Read the diary](notes/dev-diary.md#the-dutch-launcher-and-the-french-spider).

## How far does it play?

**Treasure found.** We earned and placed all seven statuettes on one notebook, watched both ending sequences and reopened the book on the gold after restarting. The dragon photograph earned yellow. The mouse photograph earned white. A photograph of Speedy earned the third at the Stadium. The frog drained the Pond for the blue statuette. Twelve correct Factory deliveries earned the fifth. The fly escaped through the web for green, the sixth. Protecting the woodlice exposed red, the seventh. Normal-speed automated mouse input assisted the timed games on this route, including the Cave fuse sequence, Pond crossing, Factory sorting, Spiderweb and stone defense. The last test used live stone positions to aim clicks. The earlier trial with edited puzzle values is excluded. This is an assisted completion of the English Windows story. Manual timing, optional activities, visual fidelity and other editions still need testing.

| What works or remains open | Investigation |
| --- | --- |
| Phase 4 verified twelve World Broke branches, timed Album puzzles, the Nile, the Amazon clue and Island restores. | [Gameplay evidence and open cases](notes/phase-4-gameplay.md) |
| Phase 3 mapped the pinned engine diff to signatures, behavior and regression cases. | [API inventory](notes/implementation-api.md) / [Coverage check](notes/dev-diary.md#following-a-photograph) |
| Phase 2 reviewed the engine, narrowed quirk registration and corrected Rotator sizing. | [Exception register and series checks](notes/phase-2-audit.md) / [Retest](notes/dev-diary.md#two-different-sizes) |
| All four titles auto-detected on one build. | [Launch evidence](notes/dev-diary.md#one-executable-for-four-projects) / [Checklist](CHECKLIST.md) |
| Shared engine review. Album scale and Voyage rings and frog passed. World Broke passed the [full 3x replay](notes/quirks.md#synchronized-3x-replay-on-original-media) and separate normal-speed kit test with original data. | [Ghidra findings, per-game quirks and test cases](notes/quirks.md) |
| Intro, notebook naming, factory page index and save restoration | [Boot](notes/album-windows-boot.md) · [Text input](notes/album-windows-entry.md) · [Factory state](notes/album-windows-factory-state.md) |
| Opening spread, whistle, inventory, Help and Tape | [First interaction](notes/album-depart.md) · [Page routes](notes/album-progress.md) |
| Asteroids, rocket, planet, flute and woodlice tests | [Timed games](notes/album-timed-games.md) |
| Hoologic Bitmap capture, photo delivery and collision cleanup | [Dragon route](notes/album-camera.md) · [Plug-in research](notes/windows-kit-probe.md) |
| Restored positions, rotated sprites, snail trail, drill, Desert papyrus, torch, fuses and mouse delivery | [Cellar through underground](notes/album-cellar.md) |
| Four Stones, the laboratory, Speedy, the Pond and Factory conveyors | [Laboratory through Factory](notes/album-laboratory.md) · [Gauge crash](notes/album-laboratory.md#parcel-21-and-the-gauge) · [Winning switch route](notes/album-laboratory.md#the-three-factory-exits) · [Latest handoff](HANDOFF.md) |
| Flute, stone defense and the seventh reward | [Woodlice](notes/album-timed-games.md#return-to-the-flute-with-six-statuettes) · [Saved colors](notes/album-timed-games.md#seventh-statuette) · [Pyramid clues](notes/album-cellar.md#pyramid-lead-after-spiderweb) |
| Garden, combination lock, Flowers and Spiderweb | [Woodlouse behavior](notes/album-laboratory.md#garden-door-and-the-woodlouse) · [Door hit testing](notes/album-laboratory.md#door-trial) · [Brimstone butterfly](notes/album-laboratory.md#flowers-to-spiderweb) · [Fly timer](notes/album-laboratory.md#the-fly-and-two-timers) · [Winning path](notes/album-laboratory.md#sixth-statuette) |
| Scorpion pit, mummy and scorpion prints, Treasure Island, Grotto and ending saves | [Two photos](notes/album-cellar.md#two-falls-and-two-photos) / [Telescope](notes/album-cellar.md#looking-through-the-telescope) / [Seven placements and ending](notes/album-cellar.md#seven-deliveries-and-the-treasure) |
| Voyage finished [reel 5](notes/voyage.md#ending-and-reel-5) via [Crocodile Island](notes/voyage.md#crocodile-island), the [gulper](notes/voyage.md#fourth-parchment) and [Mexico](notes/voyage.md#mexico-city). All six pieces assembled on an assisted route. | [Voyage tests](notes/voyage.md) |
| Island restore timer fixed. All 77 positions survived a slow attic. Avoid saving in Gallery D. | [Diary](notes/dev-diary.md#the-porthole-that-changed-places) / [Restore test](notes/sequel-launch.md#restore-race-reproduced) / [Gallery and cards](notes/sequel-launch.md#checking-the-shipped-gallery-and-cards) |
| Island reached the galleries with all three jewels. | [Grate](notes/sequel-launch.md#grate-and-clearing) / [Photos](notes/sequel-launch.md#three-forest-photographs) / [Monkey](notes/sequel-launch.md#three-jewels) / [Termite solution](notes/sequel-launch.md#sealing-the-mound) / [Gallery A](notes/sequel-launch.md#gallery-a) |
| Island cleared A, C and D, completed the stele, sailed to the cave and rescued Tom. A, C and D used biased random turns. | [Ants](notes/sequel-launch.md#through-gallery-a) / [Third piece](notes/sequel-launch.md#gallery-d) / [Vector fix](notes/sequel-launch.md#skull-point-on-the-dock-map) / [Mask](notes/sequel-launch.md#the-mask-and-egg) / [Ending](notes/sequel-launch.md#tom-and-the-ending) |

See the [technical specification](Uncle%20Albert%20ScummVM%20Technical%20Specification.md) for the media inventory, World Broke baseline and validation strategy. The [engine inventory](notes/scummvm-missing-surface.md) describes the unpatched pin. Earlier traces are historical. Local checkpoints, replay scripts and drive paths mentioned in notes belong to the research environment.

## Shared engine and fonts

This repository maintains the shared engine stack. The [World Broke restoration](https://github.com/fpqc/The-Day-the-World-Broke-Restoration) remains a separate project. See the [integration diary](notes/dev-diary.md#one-engine-two-restoration-projects) for the differences between builds. The Windows player includes [UA Mono](fonts/README.md), derived from Cousine under the [SIL Open Font License](fonts/OFL.txt). No installed Windows font is required for the tested notebook labels. A manual launch can use `--extrapath` pointing at the fonts directory. The preview configures this automatically.

## Build the Windows x64 player

Use Windows, Git for Windows, Python 3.10 or newer and an MSYS2 **UCRT64** shell. Keep a separate copy of your saves. From UCRT64, with Git on PATH, install the build dependencies and enter this checkout.

```sh
pacman -S --needed make tar mingw-w64-ucrt-x86_64-{gcc,pkgconf,sdl2-compat,sdl3,libiconv,libpng,zlib}
git clone https://github.com/fpqc/uncle-albert-mtropolis.git
cd uncle-albert-mtropolis
mkdir -p .private/tmp
export TMPDIR="$PWD/.private/tmp"
export TEMP="$(cygpath -w "$TMPDIR")" TMP="$(cygpath -w "$TMPDIR")"
git init .private/upstream
git -C .private/upstream fetch --depth=1 https://github.com/scummvm/scummvm.git 2bbefad4a420d18cb50a67e18749df05638f1c9e
git -C .private/upstream archive --format=tar FETCH_HEAD > .private/source.tar
bash tools/build-windows-preview.sh .private/source.tar .private/stage-01
```

The script checks the archive’s commit ID and builds in a fresh directory. The default `all` mode applies seven [developer detector overrides](patches/dev/) and the [ten engine patches](patches/engine/) in [manifest order](patches/series). Only the matching English Windows rows are enabled for testing. This does not change upstream support status. To enable just one experimental detector, append its name from the build script. Architecture already has a detector at the pin. Use a fresh stage name for each invocation. Set `JOBS=2` to reduce parallelism. BUILD.txt records the pin, detector selection and ordered patch hashes. SHA256SUMS covers the executable, runtime DLLs and fonts.

The packaging step expects the SDL2 compatibility DLL backed by SDL3, PNG, iconv, both zlib DLL names and their license directories in /ucrt64. If packaging fails, check the filenames in [the build script](tools/build-windows-preview.sh) against your MSYS2 packages. Use a checkout with LF patch files.

### Run the asset-free checks

From the repository root, use the source directory printed as “Build directory” by the build script. Substitute that directory for the example below. The [test runner](tools/check-engine.py) compiles small harnesses with your local C++14 compiler. Run it in the same UCRT64 shell. No disc or save is needed.

```sh
tree=.private/album-win64-build/album-win64.EXAMPLE
python -B tools/check-series.py .private/source.tar --compare "$tree"
python -B tools/check-engine.py "$tree" --cxx g++
```

The first command checks the engine files against the pinned archive, excluding detector overrides. The second runs ten tests covering scene changes, history, properties, animation, arithmetic, overlapping asset owners, timers, transition drawing, object-list records and [Messenger lifetime](notes/queued-kill.md#after-cleanup). The [authoring controls](notes/idle-and-owners.md#authoring-controls) describe original kit comparisons and a separate editor experiment. Launch tests and actual playthroughs are separate.

## One player, four directories

Keep each title in a separate directory. Use the directory that directly contains its EXE, MPL and MPX. The paths below are examples in Windows PowerShell from the repository root. Replace each media path with your own. Only one game is needed for `play`.

```powershell
$stage = '.private/stage-01'
python -B tools/windows_player.py $stage play worldbroke 'Y:\Games\TDTWB'
python -B tools/windows_player.py $stage play album 'Y:\Games\Album'
python -B tools/windows_player.py $stage play voyage 'Y:\Games\Voyage'
python -B tools/windows_player.py $stage play island 'Y:\Games\Island'
```

[The launcher](tools/windows_player.py) checks the stage and the selected media, runs the same staged scummvm.exe in place and keeps settings, logs, screenshots and saves in `.private/play/<title>/`. It never imports the media. Existing Albert Playtest folders have their own saves. Use the optional preview commands below to continue those notebooks.

To verify all four titles in one run, provide all four media directories. The check launches four isolated instances with dummy video and audio. Each uses `--auto-detect` with no game ID. It waits for title-specific startup events, closes its own test processes and checks the build again. Logs stay in separate folders under `.private/`. This tests startup only.

```powershell
python -B tools/windows_player.py .private/stage-01 check --worldbroke 'Y:\Games\TDTWB' --album 'Y:\Games\Album' --voyage 'Y:\Games\Voyage' --island 'Y:\Games\Island'
```

## The Day the World Broke

Use the installed English Windows files and the full second segment from your disc. Point the launcher directly at that external folder. For a PCem installation, use an already extracted game directory, not the virtual disk itself. No installer, launcher or files from the separate restoration repository are required.

```text
TDTWB/
  TDTWB.EXE         757760 bytes
  TDTWB1.MPL       5883239
  TDTWB2.MPX     663745644
  RESOURCE/
    CURSORS.C95
    TDTWB.C95
```

The launcher verifies the five SHA-256 hashes in `WORLD_FILES`. Use the original MPX (SHA-256 starts with `7ecf6295`). The [Manny correction](notes/quirks.md) runs in memory. Keep any previously modified MPX separate. The direct target is `mtropolis:worldbroke`.

## Build and stage Fabulous Voyage

Reuse the combined stage above. The following optional preview commands create a separate working copy of the Albert media under the ignored playtest directory.

Make a private folder named `.private/voyage-media`. Copy the matching English Windows files from your own disc, preserving the resource and video subdirectories. All files in that folder will be copied into the local playtest. Keep unrelated material outside it.

```text
.private/voyage-media/
  VOYAGE.EXE
  VOYAGE1.MPL
  VOYAGE2.MPX
  SAUVE
  LISTE_PA.GES
  TEXTESLA.DAT
  RESOURCE/
  Video/             (1.MOV through 8.MOV)
```

In Windows PowerShell from the repository root, run

```powershell
python -B tools/refresh-windows-preview.py .private/stage-01 --voyage --media .private/voyage-media
```

After the startup check passes, open `Voyage Playtest/Play.cmd`. Future refreshes can omit `--media`. The launcher uses its own saves, profile and log. For manual launches use `mtropolis:albert2` with the game directory as the path and the staged build as the extra path. Keep backups before testing save and exit. See [opening controls](notes/voyage.md#reproduce-the-opening).

## Build and stage Mysterious Island

Reuse the combined stage above. Stage the installed English Windows files from your own copy together with the **full** second segment from the disc. See [disc and installer details](notes/sequel-launch.md). Keep only these files in the private staging folder.

```text
.private/island-media/
  Ile_myst.exe
  ile_myst1.MPL
  ile_myst2.MPX       (277412342 bytes)
  liste_pages
  sauve
  textes_labo.dat
  RESOURCE/           (BASIC.X95, BITMAP.R95, CURSORS.C95, EXTRAS.R95, ROTATORK.R95)
  Video/              (1.MOV through 13.MOV)
```

Run from Windows PowerShell at the repository root.

```powershell
python -B tools/refresh-windows-preview.py .private/stage-01 --island --media .private/island-media
```

Open `Island Playtest/Play.cmd` after the startup test passes. This uses `mtropolis:albert3` with a separate profile and save folder. On subsequent builds use a fresh stage name and omit `--media`. See [opening tests](notes/sequel-launch.md#the-dock).

## Stage Magical Album

Use the Windows filesystem of the English VTech hybrid disc. Copy the **contents** of `ALBUM/DATA` recursively to `.private/media`. Put the full `album412.MPX` from the disc root alongside the MPL. Preserve resource subdirectories and supporting files. When a hybrid extractor shows duplicates, choose the full Windows data, including the 23,892-byte lab text file. The 286-byte MPX entry will not work.

```text
.private/media/
  ALBUM.EXE             757760 bytes
  album411.MPL        17658069
  album412.MPX       308697831
  liste_pages           121811
  SAUVE                  18497
  TEXTES_LABO.DAT        23892
  ALBUM.ICO
  RESOURCE/
    BASIC.X95
    BITMAP.R95
    CURSORS.C95
    EXTRAS.R95
    ROTATORK.R95
  PHOTO1/ ... PHOTO10/
```

Keep ALBUM.EXE for detection. Launch ScummVM. The [installer and startup test](tools/refresh-windows-preview.py) checks sizes and first-5,000-byte MD5s of the EXE, MPL and MPX plus the full SHA-256 of liste_pages. These checks do not validate every auxiliary resource.

## Launch the optional Album preview

From Windows PowerShell in the checkout run

```powershell
python -B tools/refresh-windows-preview.py .private/stage-01 --media .private/media
& ".\Album Playtest\Play.cmd"
```

The first run copies the media to `Album Playtest/game`, verifies a clean-profile startup through name selection and activates the build. If the test fails, inspect the reported probe's startup.log. For subsequent builds use the new stage path and omit --media. Existing staged media, saves and settings are retained. Choose an empty notebook, type a name, start it and try the whistle on the first spread. Save with the game's quit dialog. Reload by selecting the same notebook.

For bug reports include the build ID from `Album Playtest/active-build.txt`, page, steps, expected result, observed result and whether you loaded a notebook. Review log excerpts for private information. Keep game files, photos, traces, saves and third-party development kits out of issues and commits.

# Uncle Albert on ScummVM

Experimental mTropolis engine patches and reverse-engineering notes for **Uncle Albert’s Magical Album**, **Uncle Albert’s Fabulous Voyage** and **Uncle Albert’s Mysterious Island**, English Windows editions. This is an independent development build against [ScummVM 2bbefad4](https://github.com/scummvm/scummvm/tree/2bbefad4a420d18cb50a67e18749df05638f1c9e). You need your own game disc. The repository contains no game data, executables, original plug-ins, authoring software or saves.

**[Read the development diary](notes/dev-diary.md)** for the story behind the fixes, from a missing page index to a plane built from leaves. Contains puzzle spoilers.

> **Validation in progress.** All three English Windows games have reached their endings on assisted routes. We are checking manual play, timing, save restoration and cross-game regressions. Retail detection remains unsupported. See the [ending tests](notes/album-cellar.md#seven-deliveries-and-the-treasure) and [World Broke replay](notes/dev-diary.md#the-3x-replay).

**Voyage has reached the ending with all six parchments.** Validation is ongoing. The English Windows route used an earlier private Nile collision bypass, automated mouse input at normal speed for several puzzles, and the walkthrough combination in Caracas. The public build keeps the river challenge intact. Test the river and Amazon route separately. Save with loose prints on the page because a margin save lost one picture. Wait for narration before trying controls. [Voyage setup](#build-and-stage-fabulous-voyage) · [Gameplay trace and known problems](notes/voyage.md)

**Mysterious Island reached both ending movies.** The first route used automated input and a private test player with biased random turns in the ant galleries. The Windows preview uses ordinary random turns. The last stretch from the third stele fragment ran without that adjustment. [Island setup](#build-and-stage-mysterious-island) / [Diary](notes/dev-diary.md#three-books-three-endings) / [Ending replay](notes/sequel-launch.md#tom-and-the-ending)

**All four galleries passed seeds 41 through 45** with adaptive mouse input and ordinary turns. See [A, C and D](notes/sequel-launch.md#five-seeds-across-a-c-and-d), [B](notes/sequel-launch.md#five-seeded-runs) and the [restore diary](notes/dev-diary.md#the-hatch-was-in-the-notebook). The [computer](notes/sequel-launch.md#the-computer) accepted both keys and the code. The [Rotator fix](notes/sequel-launch.md#rotator-inventory-frames) made the saved dinosaur visible. Card alignment needs comparison with the original.

[French package comparison](notes/sequel-launch.md#french-automatic-package) and [earlier game regression checks](notes/sequel-launch.md#earlier-game-checks-after-the-timer-fix) on the 69-patch engine. [Read the diary](notes/dev-diary.md#the-dutch-launcher-and-the-french-spider).

## How far does it play?

**Treasure found.** We earned and placed all seven statuettes on one notebook, watched both ending sequences and reopened the book on the gold after restarting. The dragon photograph earned yellow. The mouse photograph earned white. A photograph of Speedy earned the third at the Stadium. The frog drained the Pond for the blue statuette. Twelve correct Factory deliveries earned the fifth. The fly escaped through the web for green, the sixth. Protecting the woodlice exposed red, the seventh. Normal-speed automated mouse input assisted the timed games on this route, including the Cave fuse sequence, Pond crossing, Factory sorting, Spiderweb and stone defense. The last test used live stone positions to aim clicks. The earlier trial with edited puzzle values is excluded. This is an assisted completion of the English Windows story. Manual timing, optional activities, visual fidelity and other editions still need testing.

| What works or remains open | Investigation |
| --- | --- |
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

The [World Broke restoration](https://github.com/fpqc/The-Day-the-World-Broke-Restoration) and this project share the merged engine work. See the [integration diary](notes/dev-diary.md#one-engine-two-restoration-projects) for the differences between builds. The Windows player includes [UA Mono](fonts/README.md), derived from Cousine under the [SIL Open Font License](fonts/OFL.txt). No installed Windows font is required for the tested notebook labels. A manual launch can use `--extrapath` pointing at the fonts directory. The preview configures this automatically.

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

The script checks the Git archive commit ID, extracts the source, applies the [English Windows developer detector](patches/dev/album-win-en-detector.patch) separately and then applies the top-level [engine patches](patches/) in filename order. The detector enables this one unsupported row for testing. A separate World Broke patch stack is unnecessary. For engine-only review, omit the detector. Use a fresh staging name for each build. Set `JOBS=2` before the build command to cut parallelism.

The packaging step expects the SDL2 compatibility DLL backed by SDL3, PNG, iconv, both zlib DLL names and their license directories in /ucrt64. If packaging fails, check the filenames in [the build script](tools/build-windows-preview.sh) against your MSYS2 packages. Use a checkout with LF patch files.

## Build and stage Fabulous Voyage

Follow the setup above through creation of the source archive. Substitute the following build command for the Album command. It selects only the [Voyage developer override](patches/dev/voyage-win-en-detector.patch). The retail entry remains unsupported upstream.

```sh
bash tools/build-windows-preview.sh .private/source.tar .private/voyage-stage-01 voyage
```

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
python -B tools/refresh-windows-preview.py .private/voyage-stage-01 --voyage --media .private/voyage-media
```

After the startup check passes, open `Voyage Playtest/Play.cmd`. Future refreshes can omit `--media`. The launcher uses its own saves, profile and log. For manual launches use `mtropolis:albert2` with the game directory as the path and the staged build as the extra path. Keep backups before testing save and exit. See [opening controls](notes/voyage.md#reproduce-the-opening).

## Build and stage Mysterious Island

Use the same source archive and MSYS2 setup. Choose the [Island developer detector](patches/dev/island-win-en-detector.patch) on its own.

```sh
bash tools/build-windows-preview.sh .private/source.tar .private/island-stage-01 island
```

Stage the installed English Windows files from your own copy together with the **full** second segment from the disc. See [disc and installer details](notes/sequel-launch.md). Keep only these files in the private staging folder.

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
python -B tools/refresh-windows-preview.py .private/island-stage-01 --island --media .private/island-media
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

## Launch

From Windows PowerShell in the checkout run

```powershell
python -B tools/refresh-windows-preview.py .private/stage-01 --media .private/media
& ".\Album Playtest\Play.cmd"
```

The first run copies the media to `Album Playtest/game`, verifies a clean-profile startup through name selection and activates the build. If the test fails, inspect the reported probe's startup.log. For subsequent builds use the new stage path and omit --media. Existing staged media, saves and settings are retained. Choose an empty notebook, type a name, start it and try the whistle on the first spread. Save with the game's quit dialog. Reload by selecting the same notebook.

For bug reports include the build ID from `Album Playtest/active-build.txt`, page, steps, expected result, observed result and whether you loaded a notebook. Review log excerpts for private information. Keep game files, photos, traces, saves and third-party development kits out of issues and commits.

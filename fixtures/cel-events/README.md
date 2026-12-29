# First and Last Cel controls

These four tiny projects use original pictures and two short scripts. They run with the patched ScummVM engine from this repository. **No game, editor or original player is needed for playback.** For each Windows test, keep its `mtropolis_boot_win.txt` beside its single exported segment.

From the repository root in PowerShell, set `$player` to your [patched build](../../memories.md). For example

```powershell
$player = ".private/stage-01/scummvm.exe"
python -B tools/check-cel-fixtures.py $player
& $player --path=fixtures/cel-events/windows/CelOnce --platform=windows --no-fullscreen mtropolis:mtropolis
```

The automated check uses level 3 logging and dummy SDL drivers. It checks the order of consumed events, rejects script errors and exercises two missing references in temporary copies of PairLog1. The script stops each test after a short sample. For a visual check change the folder in the last command. Exit promptly on looping controls as the field keeps growing. Exact speeds and letter counts vary.

| Folder | Editor source | Expected picture and text |
|---|---|---|
| [Log111](windows/Log111) | 1.1 [Log11](mac/Studio/Log11) | Red disc. `LogF` stays put even with Loop checked. |
| [PairLog1](windows/PairLog1) | 1.1 [PairLog](mac/Studio/PairLog) | Red disc alternates with a blue diamond. `LogFLFL…` grows. |
| [CelLog](windows/CelLog) | 2.0 [CelLog](mac/Studio/CelLog) | Red disc stays put. `LogFLFL…` grows. |
| [CelOnce](windows/CelOnce) | 2.0 [CelOnce](mac/Studio/CelOnce) | Red disc. `LogFL` stays put after the first pair. |

## Editing the sources

The files under [mac](mac) are unmodified **data forks**. All six resource forks were empty. Restore the tree to a classic Mac volume, originally named `untitled`. Preserve the names and set Finder type and creator as follows.

| Files | Type | Creator |
|---|---|---|
| Studio/Log11, Studio/PairLog, Studio/CelLog, Studio/CelOnce | MFff | MfMf |
| Studio/Solo11, Pair11 | Toon | MfMf |

Use **File → Open** in the matching editor. Both versions share a creator code. Relink with Command-L if the volume or catalog identifiers changed. Solo11 lives in Studio. Pair11 lives at the volume root. The mToons already contain the pixel data. To recreate the source PICTs use [make-mtoon-cels.py](../../tools/make-mtoon-cels.py), transfer the results as Cel01 and Cel02 to Studio/Cels and set type PICT, creator ttxt.

First and Last are attached to the animation. The field is named Readout and begins with `Log`. First adds F and Last adds L. Version 1.1 reads and replaces `scene.Readout.text`. Version 2.0 writes `scene.Readout.append`. See the [complete scripts, capture conditions and findings](../../notes/authoring-fixtures.md). Use a fresh destination for each Windows build. Check that the asset table resolves the Readout and animation before testing the export with the original player.

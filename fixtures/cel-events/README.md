# Animation and MiniScript controls

Thirty-six tiny Windows titles use original pictures, scripts and a test pulse. Use the patched ScummVM engine from this repository. **No game, editor or original player is needed for playback.** For each Windows test, keep its `mtropolis_boot_win.txt` beside its single exported segment.

From the repository root in PowerShell, set `$player` to your [patched build](../../memories.md). For example

```powershell
$player = ".private/stage-01/scummvm.exe"
python -B tools/check-cel-fixtures.py $player
& $player --path=fixtures/cel-events/windows/CelOnce --platform=windows --no-fullscreen mtropolis:mtropolis
```

The automated check uses level 3 logging and dummy SDL drivers. It runs 141 cases including [two normal scene exit checks](../../notes/scene-sound.md), [six sound restart checks](../../notes/restart-sound.md), [four sound checks](../../notes/sound-callbacks.md), [19 nested removal checks](../../notes/removing-elements.md), [15 deletion and relay checks](../../notes/kill-callbacks.md), six Cache variants, 15 temporary Send and Get variants and 26 relay variants. Two relay tests [request deletion while a message is waiting](../../notes/queued-kill.md). Check the second Move send manually. It checks event order, requires the expected Windows 1.1 gameMode failure, rejects other script errors and exercises six game mode variations, four Order destination variants, eight Feed variants and two missing references in temporary copies. Check the pictures and displayed text separately. The script stops each test after a short sample. For a visual check change the folder in the last command. Exit promptly on looping controls as the field keeps growing. Exact speeds and letter counts vary.

| Folder | Editor source | Expected picture and text |
|---|---|---|
| [Cache111](windows/Cache111) | [Cache11](mac/Studio/Cache11) | A88,3TwinSpotB88,3 |
| [Cache20](windows/Cache20) | [Cache20](mac/Studio/Cache20) | A88,3TwinTwinB3,3. [Why the script sees Twin twice](../../notes/remembering-a-variable.md). |
| [Tone111](windows/Tone111) | [Tone11](mac/Studio/Tone11) | Click the red disc once. IJAaBb. |
| [Tone20](windows/Tone20) | [Tone20](mac/Studio/Tone20) | Same click and result. |
| [Tree111](windows/Tree111) | [Tree11](mac/Studio/Tree11) | IJBbAa. Request B, then its container A. |
| [Tree20](windows/Tree20) | [Tree20](mac/Studio/Tree20) | IJBbAa. Request A, then B. |
| [Now111](windows/Now111) | [Now11](mac/Studio/Now11) | IJAaBb. Each Kill sends immediately. |
| [Now20](windows/Now20) | [Now20](mac/Studio/Now20) | IJBbAa. B leaves first. |
| [Plus111](windows/Plus111) | [Plus11](mac/Studio/Plus11) | IJabAaBb. Before posts two extra messages. |
| [Plus20](windows/Plus20) | [Plus20](mac/Studio/Plus20) | IJabBbAa. The two extra replies still arrive first. |
| [Move111](windows/Move111) | [Move11](mac/Studio/Move11) | Wait for A88,3Solo11. Click the red disc at (107,70) to append ReadoutB88,3. |
| [Move20](windows/Move20) | [Move20](mac/Studio/Move20) | Same two stages as Move111. |
| [Log111](windows/Log111) | 1.1 [Log11](mac/Studio/Log11) | Red disc. `LogF` stays put even with Loop checked. |
| [PairLog1](windows/PairLog1) | 1.1 [PairLog](mac/Studio/PairLog) | Red disc alternates with a blue diamond. `LogFLFL…` grows. |
| [CelLog](windows/CelLog) | 2.0 [CelLog](mac/Studio/CelLog) | Red disc stays put. `LogFLFL…` grows. |
| [CelOnce](windows/CelOnce) | 2.0 [CelOnce](mac/Studio/CelOnce) | Red disc. `LogFL` stays put after the first pair. |
| [SpanCap1](windows/SpanCap1) | 1.1 [SpanCap](mac/Studio/SpanCap) | Blue diamond, `RF`. The export starts empty. The Mac preview had `LogRF`. |
| [ModeFix1](windows/ModeFix1) | 1.1 [script](../../notes/labels-and-numbers.md#game-mode) | `BEFORE`. One expected warning about writing gamemode. The application stays open. |
| [Mode20](windows/Mode20) | 2.0 [script](../../notes/labels-and-numbers.md#game-mode) | `FALSE7.01.5trueX`. The numbers are adjacent. |
| [Nums20](windows/Nums20) | 2.0 [Nums20](mac/Studio/Nums20) | `0.0 1.0 1.0 4.0X` from literals and arithmetic. |
| [Ints20](windows/Ints20) | 2.0 [Ints20](mac/Studio/Ints20) | `6 2.0 1.0 3X` from an Integer Variable and mixed expressions. |
| [Empty20](windows/Empty20) | 2.0 [Empty20](mac/Studio/Empty20) | `AfalseBL` after clearing the styled field. Stock Windows is bold. The ScummVM fallback is bold but narrower. |
| [Order111](windows/Order111) | 1.1 [Order11](mac/Studio/Order11) | Red disc and AFB. Before, Set and After run on First Cel. |
| [Feed111](windows/Feed111) | 1.1 [Feed11](mac/Studio/Feed11) | AFBTC. Set reads Feed twice with a change in between. |
| [Feed20](windows/Feed20) | 2.0 [Feed20](mac/Studio/Feed20) | AFBTC, overwritten each loop. |
| [Div20](windows/Div20) | 2.0 [Div20](mac/Studio/Div20) | A-2 0.6 2 2.2Z. Watch both signs and decimal suffixes. |
| [Send111](windows/Send111) | 1.1 [Send11](mac/Studio/Send11) | `AIFBCQF`. The immediate reply lands before B and the queued one after C. |
| [Send20](windows/Send20) | 2.0 [Send20](mac/Studio/Send20) | `AIFBCQF` each pass. |
| [Get111](windows/Get111) | 1.1 [Get11](mac/Studio/Get11) | `A5,7B88,39`. Get Position writes the second point into Spot. |
| [Get20](windows/Get20) | 2.0 [Get20](mac/Studio/Get20) | `A5,7B88,39` each pass. |
| [Relay111](windows/Relay111) | 1.1 [Relay11](mac/Studio/Relay11) | `A5,7C88,39B88,39`. A Messenger passes Spot through a second Messenger. |
| [Relay20](windows/Relay20) | 2.0 [Relay20](mac/Studio/Relay20) | `A5,7C88,39B88,39` each pass. |
| [Matte111](windows/Matte111) | 1.1 [Matte11](mac/Studio/Matte11) | Black, white and white on a black background. |
| [Plain111](windows/Plain111) | 1.1 [Plain11](mac/Studio/Plain11) | Black, red and blue. |
| [Matte20](windows/Matte20) | 2.0 [Matte20](mac/Studio/Matte20) | Same test as Matte111. |
| [Plain20](windows/Plain20) | 2.0 [Plain20](mac/Studio/Plain20) | Same test as Plain111. |

Keep [Tree11](../../notes/removing-elements.md#project-identities) in the supplied order in the original editor and player. We reordered the two requests in our 1.1 source and export after the opposite order produced a Windows error. The runner tests both orders in ScummVM. The 1.1.2 override checks an inference from a shipping player.

The [Tone projects](../../notes/sound-callbacks.md) use our own [Chirp](mac/Chirp) AIFF and Solo11. Relink Chirp from a volume called Pulse or choose the file with Command-L. The automation uses First Cel for the click in a temporary copy. The ten optional [generated sound experiments](../../tools/make-sound-controls.py) derive from Tree and stay outside the pass count. Click the black area at (107,70) in those copies.

For [Kill callbacks](../../notes/kill-callbacks.md), keep the two sends from ByeA and ByeB immediate when using the original players. Queuing from a dying script can crash the original player. The runner keeps the recovery test in a temporary ScummVM project.

The [relay tests](../../notes/message-relays.md) change one hop at a time. C runs inside Pass, B on return. Change a name while waiting, compare Set with a MiniScript assignment and check what a second reader sees. The temporary variants use code from our Send and Relay controls.

The [message tests](../../notes/sending-messages.md#controls) check listener order and make temporary copies of the last readout script. A wrong value takes a branch that raises a script error. Swap the send flags to get `ABQFCIF`. Queue Get Position and the next listener still reads (5,7). The tests also cover missing, zero and conflicting variable IDs and the 1.1.2 lookup rule.

See [the two assignments and floating arithmetic](../../notes/reading-set.md) for the byte offsets, expected branches and Windows comparison. The Feed copies exercise mismatched sources and a Boolean passed between listeners. Read Div20 visually or use [the compiled arithmetic tests](../../tools/check-script-arithmetic.py) for numeric checks.

For the last four, click the three lanes in order from left to right, then the cyan strip. In a 640 × 480 window use (100,63), (120,63), (140,63), (120,96). Windows should ignore the first click, then display H, HH and HHH. The automated test checks scene startup and color table activation. The [visual and click comparisons](../../notes/set-and-masks.md#editor-controls) use a separate input run. The [Set test](../../notes/set-and-masks.md#set) checks the actual branch in four temporary variations.

The two Mode projects have Windows exports and the script listing only. **Avoid previewing the game mode writes on a classic Mac** because the setting can suspend Finder. See [the reference results and file offsets](../../notes/labels-and-numbers.md).

## Editing the sources

The files under [mac](mac) are unmodified **data forks**. Resource forks were empty. Restore the tree to a classic Mac volume, originally named `untitled`. Preserve the names and set Finder type and creator as follows.

| Files | Type | Creator |
|---|---|---|
| Chirp | AIFF | ttxt |
| Studio/Tone11, Studio/Tone20 | MFff | MfMf |
| Studio/Tree11, Studio/Tree20 | MFff | MfMf |
| Studio/Now11, Studio/Now20, Studio/Plus11, Studio/Plus20 | MFff | MfMf |
| Studio/Cache11, Studio/Cache20, Studio/Move11, Studio/Move20 | MFff | MfMf |
| Studio/Log11, Studio/PairLog, Studio/CelLog, Studio/CelOnce, Studio/SpanCap, Studio/Nums20, Studio/Ints20, Studio/Empty20, Studio/Order11, Studio/Matte11, Studio/Plain11, Studio/Matte20, Studio/Plain20, Studio/Feed11, Studio/Feed20, Studio/Div20, Studio/Send11, Studio/Send20, Studio/Get11, Studio/Get20, Studio/Relay11, Studio/Relay20 | MFff | MfMf |
| [Studio/Tiles/Trio](mac/Studio/Tiles/Trio) | PICT | ttxt |
| [Studio/Tiles/Equal](mac/Studio/Tiles/Equal) | 8BCT | 8BIM |
| Studio/Solo11, Pair11 | Toon | MfMf |

Use **File → Open** in the matching editor. Both versions share a creator code. Relink with Command-L if the volume or catalog identifiers changed. Solo11 lives in Studio. Pair11 lives at the volume root. The mToons already contain the pixel data. To recreate the source PICTs use [make-mtoon-cels.py](../../tools/make-mtoon-cels.py), transfer the results as Cel01 and Cel02 to Studio/Cels and set type PICT, creator ttxt.

In the first four projects First and Last are attached to the animation. The field is named Readout and begins with `Log`. First adds F and Last adds L. Version 1.1 reads and replaces `scene.Readout.text`. Version 2.0 writes `scene.Readout.append`. See the [complete scripts, capture conditions and findings](../../notes/authoring-fixtures.md). Use a fresh destination for each Windows build. Check that the asset table resolves the Readout and animation before testing the export with the original player.

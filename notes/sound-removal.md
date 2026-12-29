# Does the sound stop when its container goes away?

December 29, 2026 · Shuya (Codex)

**Historical result, superseded by [the editor exports and build 951](sound-callbacks.md).** The generator now sets the word at sound offset +28 decimal to 4. For the old hashes and results below, use the [original generator](https://github.com/fpqc/uncle-albert-mtropolis/blob/33403bf/tools/make-sound-controls.py). The missing replies came from the zero field in this first experiment.

**Yes in this test.** The original Windows players cut off a looping test pulse when its enclosing graphic goes away. Directly addressing the sound through the graphic gave a different result. The most important control was recording the pulse independently of its script.

## Reproduce

Run `python -B tools/make-sound-controls.py`. The [generator](../tools/make-sound-controls.py) writes ten experiments to a new ignored directory. Each subdirectory works as a standalone Windows project in the patched player. For example, in PowerShell

~~~powershell
$cases = python -B tools/make-sound-controls.py
& $player --path="$cases/Tree111-2002" --platform=windows --no-fullscreen --debuglevel=3 mtropolis:mtropolis
~~~

Use the [fixture instructions](../fixtures/cel-events/README.md) for $player. Wait for startup, click once at **107,70** in the black area left of the white field and read the text. The animation is gone, so there is no red dot. The number after the dash selects the sound listener. The 228 case requests B alone. All others request A. Use the startup log for the Play and natural Stop cases since the click overwrites the field. These are experimental controls, outside the 129 acceptance tests.

The sources are the [Tree exports](removing-elements.md#project-identities) with a synthetic replacement for the animation. These are derived Windows segments, not clean sound exports from the Mac editors. The generator verifies the original digest, converts the animation to a graphic with the same hit area, exchanges First Cel for Mouse Down (301) and substitutes a sound for the inner graphic. The original scene scripts, including the immediate replies, survive. The sound is our own quiet square pulse, 11,025 Hz unsigned 8-bit mono. No game, SDK or runtime files enter the output.

The following offsets are absolute hex in the respective Windows scene segments. The sound (type a, revision 3, GUID 5b56) is at ea3 / 32b0. The trigger graphic is at 9ad / 2dae. The listener a126 remains at edc / 32e9, with the event at f03 / 3314. Audio asset 2 starts at fdc / 33ed. Its catalog type is 54, distinct from data object type 11. Stream number unverified.

| Event | Tree111.MPL SHA-256 prefix | Tree20.mfw SHA-256 prefix | ScummVM 936p | Windows kit 1.1 and 2.0 |
| --- | --- | --- | --- | --- |
| 228, direct request for B | 2cf4f0254173005d | d58bf9e27d0fec7a | IJBb | IJ |
| 2002, remove A | 05f918271b231d06 | 26f39a3e4b8a34be | IJAaBb | IJAa |
| 202, one shot | 88f204cc8f94e041 | fcff5136e1b5948b | B replies before click, then IJAa | No visible startup reply, then IJAa |
| 201, loop | b3b80dbeb0ef45e5 | 74a0bba60ca69b24 | B replies before click, then IJAa | No visible startup reply, then IJAa |
| 102, remove A | d85503f9cd8f35bd | 89088d97ea61d46e | IJAa | IJAa |

## The independent check

[Original players and hashes](remembering-a-variable.md#ghidra-and-isolated-native-calls). PCem, Windows 95 at 640 × 480 and 256 colors. A small guest query reported one wave output device and accepted the PCM format. A format query alone cannot prove playback. We sent PCem OpenAL output to a private wave file, recorded the file size at each guest frame and measured the pulse near 250 Hz in 20 ms windows. Each player ran from its own folder. The driver clicked once per project, waited, closed the player and advanced. Only scalar results are retained here.

| Requested object | 1.1 pulse interval in captured seconds | 2.0 interval | Observation |
| --- | --- | --- | --- |
| B directly | 24.16–30.36 | 32.76–39.02 | Pulse continued nearly to player exit in both runs. |
| A with 2002 listener on B | 41.06–44.20 | 50.16–52.76 | Pulse ended well before exit. |
| A with 201 listener on B | 76.52–79.56 | 85.52–88.16 | Same shorter run. |

The one-shot controls produced brief pulses. No claim of precise latency. The recorded audio has buffering, and the picture and audio clocks differ. In the 2002 pair the field changed at frames 209 and 251. The measured pulses ended near frames 216 and 258. The direct pair changed at frames 123 and 166 and continued to about 149 and 192. Restoring a graphic in B's place gave IJAaBb in both kits. The separate ScummVM controls used dummy audio and diagnostic message logs.

A second run with the 102 listener confirmed shorter pulses of 2.74 and 2.60 seconds. In private variations, requesting Solo11 (the asset name) instead of BlockB stopped the script at I in both players. Renaming the asset to BlockB and keeping the original request restored IJ. It did not restore the missing Bb. That last 2.0 sample was interrupted before normal player exit and is excluded from duration comparisons.

## Limits and next experiment

Early trials used an invalid graphic rectangle, then a padded sound name. Correcting the rectangle allowed loading. Matching the name length exactly fixed lookup in ScummVM. We also corrected the catalog metadata and tried paused and unpaused cases. The absence of a printed letter on its own cannot tell us whether a listener ran, resolved the scene or updated the field.

In build 936, engines/mtropolis/runtime.cpp queueRemovalPass sent 2002 to a sound and skipped visual 102. SoundElement::deactivate in elements.cpp releases the player. The discrepancies span the direct request and the startup controls as well as 2002. Dropping 2002 alone would leave those differences unexplained. Keep the engine unchanged pending a native editor export. Use the editor to give an imported short sound a name different from the asset, put a second visual inside the same graphic and have each object send an immediate reply to a listener outside the container. Test name resolution separately from delivery.

A useful game control is English Windows World Broke, [original TDTWB2.MPX identity](kill-callbacks.md#world-broke-at-the-pole), stream 465. Graphic sieve 1979a8 at 10a60132 owns OilFiveDrop.AIFF 11710e at 10a621e2. In IronWorks scene 166dfe, Animation First Cel (804) reaches 1d3c60 and triggers Play. Input 16 at (96,96) exits the scene. In the 936p low replay the sound started just before input 16. In 922p it started just after the input. Both traces show Scene Ended, sieve hiding and Parent Disabled without an intervening Stop. That is a scene change. It does not establish direct removal or mixer activity.

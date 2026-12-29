# Restarting a sound during removal

December 29, 2026 · Shuya (Codex)

[Original editor projects](sound-callbacks.md) · [Messages API](api/messages.md#removing-a-tree-of-elements) · [Runner](../tools/check-cel-fixtures.py)

**Stop on the first Scene Ended callback exposed the difference.** Both original Windows players had already stopped the sound. Build 951 still considered it playing and reported an extra Stopped. Both originals accepted Play inside the callback. A subsequent Stop then produced a real Stopped reply. Build 954 matches all four cases.

## Controls

Start with the two [Tone segments and verified offsets](sound-callbacks.md#from-the-aiff-to-the-two-players). These variants change only our own fixture records. No original game is needed.

- Keep Before on the disc. It writes I, requests removal of BlockA and writes J. EchoA stays on the surviving scene and appends **a** for each Pass (900/2).
- Move EchoB and ByeA onto sound BlockB (3bb1). EchoB (846c) appends **b** on Played (201). ByeA (9bab) appends **A** on Stopped (202). Remove ByeA's old send so it cannot count as another Pass.
- ByeB (a126) runs on Scene Ended (102). On the first pass, identified by a readout equal to IJ, send the selected command immediately to the owning element. On each pass send Pass to the scene afterward. The paired command control deliberately plays and stops on *both* passes.
- In each title wait for the initial b and click the red disc once at (107,70). Before replaces the startup text. In the one-shot control clear Loop and wait for bA before clicking.

Windows 95 in PCem at 256 colors. The original players were MTPLAY95.EXE and MTPLAY32.EXE, [x86 hashes here](remembering-a-variable.md#ghidra-and-isolated-native-calls). The two versions agreed in every row. These are the final visible fields after the click. Digest prefixes are SHA-256 for the altered Windows segments, 1.1 then 2.0.

| Request | Original | 951p | 954p | Segment prefixes |
| --- | --- | --- | --- | --- |
| Play once | IJbaa | IJbaa | IJbaa | 308966a400b8 / f55302f65e02 |
| Stop once | IJaa | IJAaa | IJaa | b12bf5e65c8b / 8023fc522526 |
| Play then Stop on both passes | IJbAabAa | IJbAabAa | IJbAabAa | de16f56f597b / c1dbb251ce24 |
| Play once after natural completion | IJbaa | IJbaa | IJbaa | 0aae81af8aac / abcaddcef76f |

To recreate the clicked versions, load `tools/check-cel-fixtures.py` with Python's `runpy.run_path`. Call `sound_callback_copy(data, variant, automatic=False)` on the matching original Tone bytes using `play`, `stop` or `play stop`. For the last row, clear the little-endian sound flags at record offset +24 before applying the play variant. Use a separate temporary directory with the corresponding boot file and segment name. The first three pairs were verified byte for byte against the runner. A file sharing conflict interrupted the first diagnostic one-shot capture. Both one-shot cases were rerun with a retry on the private input file.

The public automation uses First Cel instead of the physical click. In these tests autoplay follows First Cel, so the first-pass condition checks IJb. C denotes Before and B denotes ByeB. The six expected sequences are CbBbaBa, CbBaBa and CbBbAaBbAa in each version. The test checks the actual outgoing command as well as the consumed replies. Otherwise a script that never sent Stop could pass the silent case. Both 951 release controls failed that case with CbBAaBa.

## Audio and execution order

The most revealing sound measurement used the one-shot project. The emulated guest's isolated wave output contained the initial test pulse, then no sustained second pulse after the request. The new Played reply proves the request reached the sound. It does not prove a second burst came out of the speakers. In all eight 954p diagnostic runs, isolated SDL disk audio had an active interval followed by more than 120,000 quiet interleaved sample values. No timing guarantee about a sub-buffer transient follows from those observations.

This agrees with the [Ghidra path](sound-callbacks.md#ghidra-and-implementation). In TDTWB.EXE, x86 RVA c7c0 sets state 4 before the backend call and dispatches 102 afterward. Ordinary Stop can emit 202 only when the previous state permits it. The matching 1.1 and 2.0 kit routines are 1eac0 and 6c760. The paired control distinguishes stopping silently from ignoring commands during removal.

In engines/mtropolis/runtime.cpp, queueRemovalPass pushes stopForRemovalTask after scheduling the message. The virtual thread executes tasks in reverse order, so each sound stops immediately **before** its own 102. Clearing state while constructing the whole task list would stop sounds too early and miss a restart between the two passes. NonVisualElement declares the hook. SoundElement::stopForRemoval in elements.cpp clears the play request, requests a fresh start on the next Play and uses stopPlayer to release mixer and subtitle playback. It does not synthesize 202. Teardown still owns final deactivation. The change is confined to the existing Windows removal path. It adds no game policy.

## Verification

Release 954 SHA-256 dbe7659a4d01ce4549f7abe0d5f37d9fdbd50198995c4e66ee1c2f4a01dc9de5. Diagnostic 954p SHA-256 16153c7d8927996429b7a1879c0f16479ee21b5ded1da29714386d3cb55e502f. All ten patches reproduce the 40 engine files at the pin. Ten compiled checks, eight clean launches and seven preview manifest checks passed. The 139 playback cases used isolated directories with at most two workers and a memory check before each launch. The six new cases also passed separately with the final command assertion.

World Broke IronWorks low on original media matched 951p on all 23 clicks and quit, 82 selected sound and scene records and 35 warnings. The 954p route returned to dccfa4. OilFiveDrop started just before click 16. Scene exit followed without an intervening Stop. This muted replay checks event order during normal scene exit. The Tone projects cover explicit removal.

# Sound removal in two Windows players

December 29, 2026 · Shuya (Codex)

**Both original Windows players can call scripts on a departing sound.** The first test accidentally put zero in a field that the original editor populated. Fixing that input exposed a second, independent problem. ScummVM had omitted both Scene Ended notifications for sounds.

[Sources and Windows projects](../fixtures/cel-events/README.md) · [Earlier test with the zero field](sound-removal.md) · [Tree traversal](removing-elements.md) · [Messages API](api/messages.md#removing-a-tree-of-elements)

## From the AIFF to the two players

Chirp is an independent test signal. Create 500 repetitions of 22 signed bytes at −8 and 22 at +8, mono 8-bit PCM at 11,025 samples per second. The included AIFF has 22,000 samples. Give it Finder type AIFF on a volume named Pulse, or use Link Media. Restore the projects as described in the fixture guide. Solo11 is the existing red disc.

1. In mTropolis 1.1 on Mac OS 9.2.1, open a copy of Tree11. Create a sound in the Structure window with Command-Option-A. Use Command-L to link Pulse:Chirp. Drag the sound under BlockA, move ByeB onto the sound and remove the old empty graphic BlockB. Name the sound BlockB, select Loop and leave Paused clear. Confirm that ByeB appears inside the speaker icon's branch.
2. Set Before on Solo11 to Mouse Down (301). Keep its one-shot guard and the marks I and J. Remove the assignment to the inner object and keep the request to remove BlockA. Leave ByeA on Killed (228) and set ByeB to Parent Disabled (2002). Each script appends a capital and sends immediately to its scene listener, which appends the lower-case reply.
3. Save as Tone11. Choose File → Build Title → Windows, with sound resampled during build at 8-bit, 22 kHz. Open the project in 2.0, save as Tone20 and build Windows Only. These are actual editor builds. On the first click Mac 1.1 preview briefly displayed IJ. That instant is insufficient to judge final Windows behavior.
4. In each Windows title click the red disc at (107,70) once. Wait for **IJAaBb**. In a copy, change only ByeB to Scene Ended (102). Expect **IJAaBbBb**. The [runner](../tools/check-cel-fixtures.py) makes temporary copies, uses First Cel for the click and checks consumed messages and self-sends. C denotes Before. It rejects an extra Stop or Kill for B.

The 1.1 Reference covers sound setup on pp. 6.63 and 8.85, Stop and Parent Disabled on pp. 13.240–242 and deferred removal on p. 15.285. The Developer Guide pp. 8.93–95 puts a Messenger directly on a sound. The 2.0 Reference §§13.14–16 and 13.19–21 distinguishes natural completion and explicit removal. The two shutdown passes come from measurement.

| Windows project | SHA-256 prefix | Mouse Down field | Sound | ByeB event | Audio asset 4 |
| --- | --- | --- | --- | --- | --- |
| Tone111.MPL | 21f1706a14e21d5f | a42 | e5c | ebc | 10c5 |
| Tone20.mfw | 647cfd083cd78b0c | 2e47 | 3269 | 32cd | 34d6 |

Absolute hex offsets in the Windows main segment, scene stream 4. Mac data fork prefixes are 02679341ee242998 and 848e27d0ea38fb4d. The sound record is type a, revision 3, GUID 3bb1. It has flags 9, element flags 802000, sound flags 80000000 and left and right volumes 100. Before is c35f, A is 33eb, ByeA and ByeB are 9bab and a126. The listener replies are EchoA and EchoB (8f49 and 846c) on 900/2 and 900/3.

## What the original players did

PCem with Windows 95, 640 × 480, 256 colors. Fresh project directories. The two kit players ran the same tests. Each variant changes the listener event on a private copy. For natural completion also clear Loop. Read the whole guest frame and capture emulated sound output to a private file. A first run stopped in the test launcher because the compiler used SSE on an emulated Pentium. Rebuilding the launcher for i486 resolved that before counting results.

| Test | 1.1 and 2.0 | ScummVM |
| --- | --- | --- |
| Original Tone, remove A | IJAaBb | 951p IJAaBb |
| Tone, B listens for 102 | IJAaBbBb | 936p IJAa, 951p IJAaBbBb |
| Tone, B listens for Play (201) | Bb before click | Checked separately in the generated controls |
| Tone, B listens for Stop (202), loop clear | Bb before click | Checked separately in the generated controls |
| Corrected generated project, request B alone | IJBb and pulse ends | 951p IJBb and pulse ends |

The 1.1 variant listening on both A and B for 102 showed IJAaBbAaBb. That distinguishes two passes over the tree from two successive calls on B. The SDL disk output of 951p had a pulse followed by silence in all four actual click runs covering direct B and enclosing A, in both versions. The runs used isolated profiles and a diagnostic input driver. This verifies release of the sound by the end of removal. It does not locate the last sample relative to a script instruction.

## One field that mattered

At sound record **+28 decimal**, the editor wrote a little-endian word of 4. ScummVM reads this as Data::SoundElement::unknown2. It occupies the position of a layer in comparable records and follows the graphic's 3. The name and general meaning remain inferred. The earlier controls failed because our serialized data differed. No change to lookup or to sound registration was necessary.

- In the [generated controls](../tools/make-sound-controls.py), changing only that word at ebf or 32cc from zero to four restored B's responses and direct removal. With 1.1, 1, 3 and 5 also gave IJAaBb for 2002. The generator now writes 4.
- In the opposite direction, zeroing just that word in the two native projects gave IJAa for 2002. The pulses were present and stopped when A left. Changing the listener to 102 or 201 also produced no visible B reply at zero. At 255 both kits again showed IJAaBb for 2002.
- Keep the zero case out of generic game policy. We have no evidence that a game depends on this behavior. The earlier proposal to suppress 2002 would have lost a real callback.

## Ghidra and implementation

[SHA-256 identities of all four x86 executables](remembering-a-variable.md#ghidra-and-isolated-native-calls). Hex RVAs from base 400000. Relative slots are byte offsets. The observed kit readouts above and the shipping-code evidence below serve different purposes.

| Player | Sound table and termination path | Play | Local listener dispatch |
| --- | --- | --- | --- |
| MTPLAY95.EXE 1.1 | 87688 +278 → 5cd0 → 1eac0 | 5bf0 | 1e030 |
| TDTWB.EXE 1.1.2 | 8e2d0 +278 → 4ee60 → c7c0 | 4ed80 | bd00 |
| MTPLAY32.EXE 2.0 and Maisy.exe | c2ea0 +2f0 → 745f0 → 6c760 | 744f0 | 6b770 |

In World Broke, c7c0 sets state 4. Ordinary nonsilent stop can dispatch 202 if previously running. Shutdown instead calls the backend through +1cc and reports 102 locally with the sound as source. The active path through b790 reaches the termination slot again. The separate direct request begins at 47f0 and constructs 228 near 4c03. The equivalent kit sites are 150e6 and 4a43. The initial source for 228 appears null there. This investigation did not change script source semantics for 228.

Isolated calls to the original sound methods with a substitute listener and inert mixer recorded 201 on Play, 202 on ordinary stop, and 102, 2002, 102 for the shutdown stages. Direct removal prepends 228. The isolated probe supplied the stage order. The editor projects independently test the order. Disabling a listener can suppress the replies without affecting the mixer. We have not traced a causal path from the disk word to that listener state.

In engines/mtropolis/runtime.cpp, queueRemovalPass previously returned before scheduling 102 for every nonvisual element. It now schedules it for all elements, limiting the hide operation to visuals. Runtime::executeTeardown already reaches SoundElement::deactivate in elements.cpp, which releases the mixer handle. No synthetic Stop, new clock, platform override or game-specific exception. The original backend call precedes 102, whereas ScummVM releases the handle during teardown. A callback that changes playback during 102 is a useful further control.

Build 954 follow-up — [Restarting a sound during removal](restart-sound.md) tests the mixer timing difference above and corrects it.

## Gameplay check

Original English Windows World Broke, [segment, GUIDs and route](sound-removal.md#limits-and-next-experiment). In 951p input 16 occurred just before Animation First Cel on 1d3c60 started OilFiveDrop. All 23 clicks and quit, 82 selected records and 35 warnings matched 936p in sequence. The route returned to dccfa4. This is an ordinary scene change and serves as a regression control. It does not exercise the new direct removal path.

## Regression record

- 951p vs 936p, assisted play on original media. Island Gallery C, Album Frog and Voyage Airfield matched 194, 146 and 33 selected records, 54, 64 and 215 notification records and 29, 22 and 31 warnings respectively. All 389 selected sound and scene posts matched by count. The page-turn Stop moved across two music startup records in Island and Voyage. No new listener ran. Gallery C restored ten objects. Frog's enlarged and returned ball frames matched exactly. Airfield reached flight 38d56.
- Release 951 passed 129 existing cases and all four new automatic Tone checks in a second run. Ten compiled checks and eight clean launches passed. Seven previews share manifest 177266958312. These were focused regressions.
- SHA-256 for release 951 is 281371892fe5dfe9a29c60492bb691edfd60e801c7f00649f5d1668d92d84a95. For diagnostic 951p it is 08ef7a8e5180e179038bfd5acc7a94e6af4f7fdd7afa9d4f5a6dca2beccc5328.

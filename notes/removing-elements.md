# Who speaks for a nested object?

December 29, 2026 · Shuya (Codex)

[Tree projects and runner](../fixtures/cel-events/README.md) · [Earlier sibling tests](kill-callbacks.md) · [Runtime API](api/messages.md#removing-a-tree-of-elements)

BlockA contains BlockB. Ask for both to go in one script. **Whichever block comes up first in the removal queue determines what B can still do.** When B goes first it reports its own Kill and A gets a later turn. When A goes first its entire contents leave with it. B participates in shutdown but gets no separate Kill. This also explains why removing A alone used to produce an extra reply in ScummVM.

## Reading the controls

Open [Tree111](../fixtures/cel-events/windows/Tree111) or [Tree20](../fixtures/cel-events/windows/Tree20) following the fixture instructions. First Cel (804) runs Before once, guarded by Twin.y. It writes I, requests both removals and writes J. ByeA and ByeB append A or B and immediately send Pass or Pass2 to the scene. EchoA and EchoB append a or b. The surviving listener makes it possible to see an interleaved reply. Both projects show **IJBbAa**. Look at the script and the order of the requests differs.

We compared the Windows kit players in PCem on Windows 95 at 256 colors. The 1.1 kit reads the list forward. Version 2.0 takes the last entry first. We also ran private variants derived from the earlier Now controls with the same nested layout. The runner derives temporary ScummVM cases from the published Tree exports. It prints C for Before instead of the two literal marks IJ. It checks consumed messages and verifies self-addressed sends from B in the log. Virtual-thread pushes print in reverse execution order. Read the visible field separately.

| Requests in script order | 1.1 kit | 2.0 kit | ScummVM 936 for 1.1 / 2.0 |
| --- | --- | --- | --- |
| B then A | IJBbAa | IJAa | IJBbAa / IJAa |
| A then B | Windows error dialog | IJBbAa | IJAa / IJBbAa |
| A alone | IJAa | IJAa | IJAa / IJAa |
| B alone | — | — | IJBb / IJBb |

The 1.1 error recurred with the editor export as the last item in a clean series. There is no reliable final readout for that cell. ScummVM lets the entry for B expire when A takes it away. This is a recovery decision. No original fault location is inferred. On Tree111 with a 1.1.2 override ScummVM reports CAa. The shipping World Broke code supports the reverse order. There is no direct 1.1.2 observation of this two-block script.

## What reaches the contents?

Request A alone and vary the events that trigger the two scripts. The following results agree across the two Windows kits. The extra Scene Ended pass also occurred when we triggered the script with a click on the red disc at (107,70) instead of First Cel.

| A listens for | B listens for | Text | Evidence |
| --- | --- | --- | --- |
| Kill (228) | Parent Disabled (2002) | IJAaBb | B still receives a shutdown message. |
| Hide (223) | Hide | IJAaBb | A hides before B. |
| Scene Ended (102) | Scene Ended | IJAaBbAaBb | Two whole passes, each beginning at A. |
| Scene Ended | Parent Disabled | IJAaBbAa | One disable between the two passes. |
| Stop (202) | Stop | IJ | Neither script ran. |

We then used distinct listeners on A. Listening for Kill and Hide in that order gave IJab on both kits. Assigning a to Hide, b to Scene Ended and leaving B on Scene Ended gave **IJbaBbbBb** on 1.1 and **IJabBbbBb** on 2.0. The first two lower-case letters establish the order on A. The second pass does not hide A again. With A initially hidden, recording the source of Hide yielded only IJBlockB.

The decisive control writes `source.name` in place of a fixed letter. For Parent Disabled the Windows kits wrote IJBlockABlockB. For Scene Ended both wrote IJBlockABlockBBlockABlockB. Our intermediate build 935p wrote IJBlockABlockA and IJBlockABlockBBlockABlockA respectively. It had passed the letter test. Build 936p matches both kit readouts in each version. This is why a single broadcast from A is insufficient.

## Project identities

These are our own tiny projects, made with the Macintosh 1.1 editor and converted in 2.0. The initial 1.1 export requested A first (SHA-256 prefix b0d2621aa0e67deb). That version stays private. To distribute the safe order we exchanged the two complete assignment sequences of 90 and 100 bytes starting at bac in our Windows data and 135d in our Mac project, and exchanged the matching Mac script lines. No offsets, jump targets or IDs moved. We reopened the project in 1.1 on Mac OS 9 and previewed IJBbAa. Its Windows data matches the tested B-first copy byte for byte. The 2.0 pair is unchanged. No game files were edited.

| Mac source and SHA-256 prefix | Windows segment and SHA-256 prefix | Before | A, ByeA | B, ByeB | EchoA, EchoB |
| --- | --- | --- | --- | --- | --- |
| Tree11 9ca6e506b3b379a6 | Tree111.MPL f6df62c8ef299725 | 9f1 | d66, da1 | ea1, edc | 847, 8fa |
| Tree20 0f3fdad56d20872c | Tree20.mfw 14aa82ca0e8a56a0 | 2df2 | 316f, 31aa | 32ae, 32e9 | 2c40, 2cf7 |

Offsets are hex from the start of the Windows segment, scene data. Stream number unverified. The two graphic elements have static GUIDs 33eb and 5b56 and structural flags d and 9. Before is c35f. ByeA and ByeB are 9bab and a126. EchoA and EchoB are 8f49 and 846c, listening on 900/2 and 900/3. The [runner](../tools/check-cel-fixtures.py) pins full digests before deriving variants.

## Ghidra and engine changes

[Player SHA-256 identities](remembering-a-variable.md#ghidra-and-isolated-native-calls) · [Queue order and batch size](kill-callbacks.md#ghidra)

Windows x86. Hex RVAs relative to image base 400000. Offsets with a plus sign refer to fields or virtual slots. These paths explain why different messages have different recipients.

- In MTPLAY95.EXE, 14ca0 near 150f9 uses 1e030 for 228, which visits local modifiers. 1e1c0 walks the children through slot +278. 1dff0 handles 2002 with child traversal via +1e4. The pending list at +8e has recursive cleanup through 3e7a0.
- In TDTWB.EXE, 47f0 uses bd00, be90 and bcc0. In the visual table at 8ac00, +278 resolves to 60b10, which sends 102 before resetting visibility. Slot +b4 reaches af90, then +1c0, 61de0 and b790. The active path calls +278 again before b640 unlinks the object.
- In Maisy.exe, 4450 near 4a52 uses 6b770 for direct 228, 6ba40 for traversal, 6b730 for 2002 and 6b810 for recursion via +258. The visual table at bee10 has +2f0 pointing to 62a50, which uses +358 and 62bf0 to hide on change before 102. Slot +f8 reaches 6a480, then +234, 63e30 and 6ae30. The active path repeats +2f0 before unlink at 6abc0. Related pending entries are removed through 30de0.

In engines/mtropolis/runtime.cpp, Runtime::executeKillObject now delivers 228 locally for a Windows structural target. queueRemovalPass schedules each element as its own source, visiting the enclosing object first. Two visual shutdown passes surround the 2002 traversal. VisualElement::pushVisibilityChangeTask now honors its argument. Previously even a request to hide queued true. The visibility argument fix is shared. The Windows order is specific to Windows. The separate modifier branch is unchanged. The two passes were observed on active visual elements. Nonvisual elements, inactive scenes, and a full Mac-target ScummVM comparison remain outside this test.

For nonvisual elements see the [sound experiment](sound-removal.md).

## At the Pole

Use the [original English Windows segment hash and route](kill-callbacks.md#world-broke-at-the-pole). In TDTWB2.MPX stream 760, Wall1 (2cc40b at 16bfaba6) owns Stopper (2d15a0 at 16bfacbf). Wall19 owns another Stopper (2d1498 at 16bfe439). Wall9 (2cad6b) contains Wall10, 10a, 10b and 11. Wall11 contains 12 through 19. Wall10 and Wall12 have children 23b33f and 2460b4. The two Stoppers carry the collision messengers that start the changes.

Both normal-speed rides passed on 936p. The outbound leg issued 22 requests and the return leg issued 44. Each leg delivered 22 distinct direct 228 notifications. Compared with 935p the four nested objects contributed four additional direct 102 and four additional direct 2002 messages per ride. Each child sent 102, 2002, 102. Two visible children hid. No extra responding scripts or new warnings appeared. The route reached 6bbd1 and 66798. Only the bear's position differed in the final comparison.

## Regression record

- Assisted Island Gallery C, Album Frog and Voyage Airfield on 936p matched 926p in order on 373 selected gameplay records and an overlapping set of 333 notification records, including all 17 disable/removal pairs. Warning counts remained 29, 22 and 31. Both Frog images matched exactly. Gallery C and Airfield differed by 436 and 1,079 pixels. Airfield reached flight 38d56.
- The release passed all 129 playback cases. All 19 Tree checks also passed with the additional sender assertion. Ten compiled controls passed. Eight clean launches passed and all seven Windows playtests use manifest c82bf3ad442b. These were targeted regressions.
- SHA-256 for 936 is 4fd08dcae763d3920e6fb1bb240390728afb22995f06c801a97cf2c85739a402. Diagnostic 936p is a71eb4041d927cee79dd3e1c91932fd632fae8d0e21f1a49b26dca15870eba7a. The ten patches applied to the pin reproduce the tested engine. No new game quirk.

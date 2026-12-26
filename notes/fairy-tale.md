# Fairy Tale · Windows activity center

The English v1.0c disc is a development target. ScummVM already identifies it and registers Standard, FTTS and Hoologic at runtime 1.1.2 in `bootFTTSWin`. The pin marks it unsupported. The [optional detector](../patches/dev/fairytale-win-en-detector.patch) changes only that table entry. The [engine series](../patches/series) works independently of the detector. See the [API inventory](implementation-api.md) for signatures.

## Build and play

Use the [Windows build prerequisites and pinned archive](../memories.md#build-the-windows-x64-player). In UCRT64, from the repository root, run the following with your pinned archive path.

```sh
bash tools/build-windows-preview.sh /path/to/source.tar .private/ft-build fairytale
```

Use `all` instead of `fairytale` to include the other four experimental detectors. The four-game regression wrapper still accepts only the original four titles. Use ScummVM directly for this game.

1. Copy the **contents** of the disc’s `SUPPORT/W32` into a new game directory. Keep `FAIRIES.EXE`, `FT_1.MPL`, `DATA` and `RESOURCE` together with the other files. Copy the disc’s `FT_2.MPX` alongside the executable and preserve `VIDEO/1.MOV` under that directory. Do not run the old installer. A second copy of the player under another EXE name creates an ambiguous boot.
2. Create an empty saves folder outside that directory. Launch the built player with `scummvm.exe --path="D:\Games\FairyTale" --savepath="D:\Saves\FairyTale" --no-fullscreen mtropolis:ftts` using your own paths.
3. Click through the intro. Space dismisses the guide’s speech and its input shield. **Press and hold** the left or right screen edge to pan. Moving the pointer alone is insufficient. Allow about 16 seconds of game time for a full forest pan.

## Evidence

Windows x86. Addresses below are hexadecimal RVAs from Ghidra. PE entry and the plug-in routines are distinct. These are static observations compared with ScummVM traces. No retail timing or pixel equivalence is claimed.

| File | PE entry | SHA-256 |
| --- | --- | --- |
| FAIRIES.EXE | 67d40 | a3909edb9aa42840faaa4402fbc0f2bc1baef9f45f07fbc95da9ab01de6731af |
| MOTION.R95 | 3d82 | 2ac43940a7cf903822d5d6b4df21fbf803682a5564acd3bc6ec3d23a9e65e1be |
| SPARKLE.R95 | 5db0 | 9fb7f693248c59ff6b0953fba926e1c93371627265bb0a60f2d11f570b670688 |
| PAINTER.R95 | 3f50 | 48aecaf54c71598d20928e988c45db6ea5857f65df85e7c9a2c50eecca79c538 |
| FT_1.MPL | — | 5c04f6b896d6274eea209720e7d0b23d98a307af18e7e0cd4cc778eb130b5e98 |
| FT_2.MPX | — | e7aa2d5a59d6a0404136f1056a23a859b46c6479cb5fe4eadffd406c96a7aa87 |

Offsets are absolute in the indicated segment. GUIDs are hexadecimal. Scene names identify the stream context. Coordinates below refer to 640×480. The test driver sent pointer, button and Space input and captured frames. It did not set puzzle variables. Audio checks used the dummy backend.

### Motion

On the previous player, scripts 3724c, 37f56 and 3b50d failed writing `dest`. MOTION dispatch 1000, getter 225d, setter 23eb, start/stop 25f2 and callback 273f connect a point to a scheduled trajectory. See `plugin/ftts_data.cpp` and `FTTS::MotionModifier`. FT_1 at 1468a has 28e96. In Beck, FT_2 at 480f32 has 37959. Message 900/5 starts distance mode at 100 pixels per second and 20 ticks per second. Arrival posts 900/9 GEN_Done to 39d00 Beck_Flight_b through MessengerSendSpec. The next GEN_Move keeps the butterfly moving. No dest failures on either final route. Step mode divides the remaining displacement over the remaining steps. Compare writing a new destination mid-flight and externally moving the owner in retail before claiming exact restart, rounding or active-write rules.

### Panning and Jigsaw

Player 60de0 dispatches 1001/1002/1005/1006. Up and down add and subtract Y, right and left subtract and add X. Conversion 566c0 defaults to 20 for nonnumeric input. Setter 5ffe0 invalidates and 62250 exposes the point. `VisualElement` keeps scrolloffset independent of position. FT_2 Beck background 36109 at 4795de and 3d308 at 47a045 use a four-pixel step against faster foreground layers. Clipping a shifted source to its viewport makes the forest move and exposes the House and Theater.

In House, go to the Attic (344,77). The stones (69,315) revealed two faces and hid a mismatch. Jigsaw (474,289) used to fail six scrolloffset accesses, then showed only one tile. FT_1 script 432f0 at 4720d and the six FT_2 instances starting at 7d5f75c (4332b, stride 72 hex) need a 120-pixel viewport onto a 360-pixel cel. Keeping media and viewport dimensions separate produced six pieces. In one shuffled layout the top row came from (446,60), (573,180), (573,300) and the bottom from (66,300), (320,60), (66,420). Drop at X 200,320,440 and Y 180,300. Six Good responses led to JIG_WonPuzzle 900/196 and the next picture. Re-match by sight on another shuffle.

### Sparkle and the stage

Pan left in Beck, enter the Theater (203,76), dismiss speech and pan left to Set Builder (176,308). SPARKLE 2285 exposes rate, radius and life bounds, 2639 activates, 3aa9 registers the effect, 3c7e samples five slots and 3e03 grows and shrinks over (2r+1)×life. Compare 28c0 rectangular sampling with 310e selecting index FF. FT_1 at 3e1e2, 44d4c spk, uses mode 1, rate 16, radii 1–3 and life 1. Messages 900/177 and 900/175 start and stop it. Forest glints also include ordinary mToons.

In Trivia the white character had appeared on a black rectangle. `IPostEffect::useImageMask` lets the effect consume the stencil before drawing. Two masks yielded 10,452 and 11,340 eligible points. Glints now appear over the selected stage. Their procedural shape, sampling and cadence need retail comparison. `SoundElement::scriptSetAsset` calls `Project::forceLoadAsset` for catalogued sounds. The player now dispatches Play and Stop for trivia003.aiff. Verify audible output separately.

On the final build the driver changed both center layers, curtain and backdrop, entered Trivia (604,430) and saw the changed stage under the glints. Answer A (165,430) advanced a question in an earlier run. The red exit (320,388) returned to the Theater. Both [Great Escape acts](find-the-word.md#houdinis-locks) passed all three difficulties with scripted input.

### Painting

Pan right in Beck to House (458,108), enter Joseph’s Room (332,164), dismiss speech and pan left to Painting (110,155). FT_2 at 1655fbc has hlPainter revision 1, GUID 38cfe. Eight tagged fields include down/up 301/302, pane 1 and skip 4. After the last Boolean there are **six** bytes before the 32-bit count at +122 decimal. Treating that as four bytes broke scene loading. At +126 there are 35 records of 70 bytes with ID, Y/X hotspot, sixteen 16-bit mask rows and a 32-byte name. PAINTER 26ae selects a brush, 2b5b tests the high bit first and 2d03 copies from adjacent panes. The cel 3aad5 at 1655af7 is 2600×400 behind a 260×400 viewport.

Click red (214,264), drag (400,140) to (500,280), select blue (107,125) and cross the first stroke from (490,132) to (370,290). Both strokes retained shading. Click the frame (46,157), advance (516,431) and accept (431,431). The border changed and both strokes remained. The implementation interpolates stamps into a private canvas. Compare rapid strokes and edge clipping with retail to settle skip and first-stamp behavior. Printing, picture switching, erasure and persistence need separate checks.

### Host spelling

Exact range lookup runs first. `HackSuites::addFairyTaleQuirks` handles five observed misses on the English Windows boot ID. Script 36f2c asks Set Builder host 43e6f for chesttap where metadata says cheattap. Painting host 37d22 has handfick for handflick. Script 39a95 requests Enabled on FairyButton 36fd9, FrameButton 37903 and PrintButton 38f74. Each offers only enable, over and down. No general fuzzy matching. The two final routes passed those initializers without script errors.

### Printable pictures

[Painting and Set Builder](zoom-print.md) and the [journal](alienwriter.md) can export BMP and printable PDF files. For the journal, point ScummVM's extra path at the [fonts folder](../fonts) to use the optional monospace fallback. Click outside the text, leave the journal and choose Quit and Yes in the game. Wait for the presentation to finish so the game can save. On restart, skip the intro to return to the saved room.

### Separate disc · Fun with Architecture

The supplied Voyager image has MTPLAY95 and MTPLAY31 directories. Only the Windows 95 variant was exercised. FWA1041.MPL is 50,695,771 bytes, SHA-256 68a9f8d8e839324541cbec438a1e0db3ea84cfe01b52c03adf5991e0b236c190. The existing unstable mtropolis:architecture target detected the MTPLAY95 directory. Input reached MainMenu 4ffad and clicking (220,160) reached TOC 122c6e, but the captured frames were black. The log also reports unsupported transitions. The [follow-up investigation](architecture.md) traced this to the initial project palette and verified the book and construction tools.

See [Find the Word](find-the-word.md) for the route from Beck, how to drag across the tiles and how to unlock all ten boards and verify a full cycle. The [Attic matching game](find-the-word.md#attic-concentration) also passed all three sizes.

## Painting, keyboard and activity checks

English Windows v1.0c. The tests used real game input through a separate automated driver. The driver reads the active scene and trace. It does not set the player's puzzle state. [Keyboard and journal details](alienwriter.md#last-spread-and-extended-input) cover the other engine change.

### Picture switching

1. Paint a diagonal in red. Click the fairy at (37,94), then the third thumbnail at (508,106). Before the fix the new portrait appeared, yet every subsequent swatch and canvas click landed on MouseShield 36268.
2. In FT_1.MPL, React to MUI 3ca62 writes pPainting.object.painter.paintEntirePane at 0x2a1b1. The next constant is 1. Failure aborts the script before GEN_MouseShieldOff (900/34) at 0x2a237. The image had changed because the cel assignment already ran.
3. In the x86 PAINTER.R95 identified above, Ghidra setter RVA 26ae compares the property at RVA 80c0. A positive in-range integer queues the zero-based index at +52 hex, writes mode 3 at +3a and requests an update. Draw callback 2d03 handles mode 3 by offsetting a source row by the pane index times its width, copying one viewport width per row and advancing by source pitch. This operation is independent of the selected brush.
4. PainterModifier::paintEntirePane queues the one-based pane via VisualElement::queuePaintPane. MToonElement::render consumes it after selecting the current cel. Validate against the decoded strip before copying to the private canvas. The current implementation covers the horizontal Windows layout. Recheck vertical layouts, malformed writes and rapid strokes separately.

Click the fairy again, then the original at (432,94). The RGB crop [320,545) × [50,387) changed from SHA-256 prefix 114dfed2a to 732619948 with the stroke, then e917fd271 for the other portrait and back to 114dfed2a. PCem on Windows 95, 640 × 480 × 8, also returned to a clean original after switching. In ScummVM choose the blank thumbnail (346,88), draw from (400,140) to (500,280) with (214,264), then retrace with (128,444). The blank crop went from 6a4ae8534 to cf1db5904 and back. The close control worked. On the final build, reselecting the same portrait after the red stroke also returned to 114dfed2a. That test isolates a full-pane repaint without a cel change.

### Other activities

- **Hard Jigsaw.** In 4651e click (280,439) then the picture hint (208,387). A private matcher compared 52 × 52 interiors of the shuffled tiles to the hint using normalized correlation and a one-to-one assignment. Drag the pieces to X 170 + 60 column, Y 150 + 60 row, starting at zero. All 24 drops produced Good and 4711e relayed JIG_WonPuzzle. This is an assisted solution of one shuffle.
- **Theater.** Click the center poster at (312,300). In 42f38 click the left thumbnail (213,345) twice to start and stop. Start the right clip (395,340), turn at (491,454) while playing and select both thumbnails on each of the other two spreads. All six showed movie frames. The red X returned to the theater. Full durations and sound synchronization remain unchecked.
- **Books.** With the unlocked Beck notebook, click the open book on the desk in Joseph's Room. In 45a2a the July entry led to 41, Contents returned to 1 and (610,460) advanced through all 34 spreads to 67–68. The shelf hotspots 3a1a0 and 369bb move with the panorama. Dictionary 44ac2 reached 55–56 by tab and 73–74 by turning. Fairy Facts 41504 reached all 45 odd page indices through 89. These checks establish navigation, not editorial correctness. Attic objects 365a4 and 3d442 remained hidden after two short Beck collection runs. The [longer route](#both-attic-books) unlocked both.

### Trivia through rollover

On the English Windows project enter the theater, pan left to Set Builder and select the question mark (604,430). The first question appeared in 45482. A correct click at (165,430) advanced. A wrong click at the same position on the second question produced Triv_AnsMade false and left the index at 1. A later correct answer advanced again.

For a private replay, decode FT_2.MPX Proc PE 43464 at 0x596da0e. It initializes iCurrQuest 41ef8 from GS.triv.iQuestCount and constructs liAnsByID 419e9. The serialized list name starts at 0x596d544. Check the count at +26 and read the 190 tagged integers at +30 (little-endian uint16 type 1, uint32 value). FT_1.MPL 42ab8 at 0x3e7a1 compares the entry at iCurrQuest + 1 to the clicked button's iID and sends 900/174. Use the current entry to choose X 165, 320 or 473 at Y 430 after the mouse shield clears. Allow time for Sparkle and speech. Space skips sound.

This was an answer-assisted run from a new profile on the 293 diagnostic build. It did not write game state. The integer trace advanced from 0 through 190 without gaps. Both 190 and the reset to 0 occur in the same dispatch before 40f23 asks for another question. The driver continued eight questions into a second cycle before being stopped. The test covers rollover, not a saved score or an independent knowledge test. No answer table is distributed.

### Both Attic books

Use the Windows save from the final journal test or visit the Attic through the upstairs window, then return to the Beck using the flowers at (291,438). Find a responsive plant. The flowers at (107,328) worked on this run. Click the raised item at (107,251), wait for its response and dismiss speech. Smoke after an earlier success does not mean the plant is exhausted.

FT_1.MPL 0xea7e, modifier 40cd4, rolls one of five categories and checks lbVisited. Category 2 rolls one of three Attic rewards. When missing, the first choice selects cel 3 for World of Fairies. The second can give a jigsaw picture. The third selects cel 15 for Queen Mab. The FT_2.MPX click handler at 0x47ce97 (3bc55) writes girlsroom.bWorldBook at 0x47db94 or girlsroom.bAtlas at 0x47f090. The name Atlas is misleading. Look for worldbookicon.aiff and mabbookicon.aiff Play messages, then check the flags. Both changed from zero to one in the authored notebook. No random seed, award or scene was forced.

Return to the Attic and quit normally. On separate cold loads pan left to atticworldbook.pct (365a4, Y 324) and right to atticmabbook.pct (3d442, Y 360). Both were visible. They open World Book 4263b and Story Book 4383f. Turn at (608,461). The X position of a book depends on the pan. The page traces 46485 and 45330 covered all 42 and eight spreads respectively. The last screenshots showed pages 83–84 and 15–16.

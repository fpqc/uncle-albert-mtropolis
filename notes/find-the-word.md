# Find the Word and List Builder

## Play the Windows v1.0c project

Use the [Fairy Tale layout](fairy-tale.md#build-and-play) and a fresh profile. In Beck hold the right edge until the house comes into view, enter the house and click upstairs. In Joseph’s Room pan left until the word game is near the lower right. In the recorded 640×480 run these clicks were (458,108), (332,164) and (573,365). Space skips introductions. Wait for the host to finish speaking between guesses. Drag from the first tile to the last, or backwards. The outline should follow the pointer. A hit changes the letters and crosses the word off the list.

This is a scripted mouse and keyboard test on ScummVM. Ghidra provides static evidence from the disc, with no retail side-by-side comparison. No board answers or game identifiers are compiled into the interpreter.

## From two points to three changed tiles

Offsets and GUIDs below are hexadecimal in [FT_2.MPX](alienwriter.md#windows-evidence). Message numbers are decimal. In the first grid drag (33,173) to (89,173). Watch the following in the mTropolis message trace.

1. Find the Word (45bf3) runs Proc FTW_CheckWin (439b6, 6ff617e) on 900/189. The program looks up the click points in lpWinList. The first coordinate indexes the row. The second indexes the column. There are 32 endpoints per board. The matched pair for MAB is 13 and 14.
2. The test comparing i/2 with (i+1)/2 needs truncating integer division. It distinguishes adjacent endpoints in a pair from the boundary between pairs. The script checks the partner, clears both points and decrements iWordCount. These are project operations. The engine provides the data types and the calls.
3. FTW_Hilite (900/190) carries 7 to Grid Parent (4570d) and Word Parent (41742). Proc FTW_Hilite (47a7f, 6ff88f7) addresses the grid by (row − 1) × 16 + column. Cells 81–83 changed to cels 39, 27 and 28. The script adds 26 only to a letter that still needs highlighting. The sound parent 46cb1 receives FTW_MUSound (900/193) with true.
4. In a separate fresh run, (33,33) to (89,33) returned false. Dragging backwards on a diagonal from (313,313) to (61,61) returned true once and false on repeat. This checks that the game cannot count the same word twice.

The input run solved both 16-word boards. After each last word 47a7f sent FTW_WonPuzzle (900/186). The shared handler 477f0 sent Host_PlayState (900/46) first with 3, then with 7. The first win replaced the grid. The second loaded FTW Win Scene (45209). The red X at (525,432) returned to JosephsRoom (39798). An unresolved Change Scene warning on exit deserves a separate trace if navigation fails.

## Why the parchment looks empty

The repeat run used the first two lpWinList arrays to drive ordinary mouse presses and releases, alternating direction across the 32 selections. A private frame probe showed 20643 (FTW Boards03.mToon) drawing cel 11 at (0,0), 480×480, with playback stopped flag false. The decoded cel has 19 distinct indices versus 63 for each of cels 1–10. A separate diagnostic jump from a fresh game drew cel 1 with the grid visible. Proc PE (41d96, name at 706c801) pauses the owner, compares FTW.iNumWins with JosephsRoom.iFTW and selects 11 or iNumWins + 1. The X and fairy remain visible on the parchment without pressing Space.

After exiting and re-entering, 45e3e in FTW Start Scene (45114) sent Host_PlayState 7 again. Handler 3cf76 played 412c1 (wordfind_prevent.aiff). The disc README.TXT section “Find the Word Game” puts further puzzles in the Beck. This looks like the authored unlock limit. Do not force the next cel.

Next trace the midground picture behavior in FT_1.MPL (SHA-256 5c04f6b896d6274eea209720e7d0b23d98a307af18e7e0cd4cc778eb130b5e98). Beck_ChooseItem2 and 3 handlers at name offsets 8e17 / a154 (39fd4 / 37a99) and d763 / eaa0 (40766 / 40cd4) reference iFTW at a110 / c95e and ea5c / 112aa. Log the target under the cursor, the chosen item, lbVisited and iFTW before and after a discovery. Return to the game and check for board three, then quit normally and verify the unlock persists. Clicking the waterfall and trees after returning to the Beck did not establish an unlock. Retail comparison and the remaining eight grids are open.

## What the libraries supply

All six RESOURCE/*.R95 files are Windows x86 PE. Addresses are RVAs. See [ALIEN identity and ACod layout](alienwriter.md#windows-evidence). The patch is in plugin/ftts.cpp and plugin/ftts_data.cpp under engines/mtropolis, with matching headers.

| Module | Entry | SHA-256 |
|---|---|---|
| ALIEN | be20 | dd03685af012cac212bb1e33031a378bd44172e1d29654d625a486a157a06a5e |
| MATHLIB | 3560 | 8caa760ba92d677e9d3ad7dc1c2f52a7cc9c975493da1de982a42951d52430e5 |
| MISCLIB | 2960 | d3275d5e6e4e734b8343a51c2c2c11466f544e1938483ac686f78179d1b18493 |
| STRNGLIB | 3f60 | e3d1acf6e6394098e1efef58d32aba8cbcb7f64ededdc2feb8de9759b09cdcf0 |
| SLIB | 20f2 | 638fa6a321399222a5a5784b1fe85423125811470cb84a60f3517f85b36cda69 |
| RB | 28f2 | 25c022d0952b94b2098e04e65687c06ca1c43c70c05868435ed3489a14c3d3e4 |

- ALIEN dispatch 8827 routes 11 and 26 through a720 to 9fef modes 0 and 7. Implement integer assignment and bitwise AND on local references. Branches 96fe and 99a3 use signed opcode-relative offsets. The interpreter bounds the target, operands and locals and stops after 131072 instructions per invocation.
- Standard dispatch 358e, slot 20 at 65ea divides integers with a fallback divisor of one for zero. Slots 27 and 28 at 6f29 and 708d read and write point fields of type 10, indices 1 and 2. MATHLIB slot 7 at 1c57 adds 0.5 before truncating a real. Do not infer symmetric negative rounding.
- MISCLIB slot 2 at 142b takes a message name, object, value and three flags packed as bits 1, 2 and 4. The six-argument SendMessage is distinct from the journal’s four-argument _SendMessage. The engine treats the bits as immediate, relay and cascade. The observed queued sends reach both recipients. Test one flag at a time on a synthetic nested target before assuming all combinations are equivalent to retail.
- RB dispatch 1000, initialization 11a7, setter 1391 and renderer 14e1 explain RubberBandMod (7000084, 476d7). Revision zero has no private payload. Parent enable and disable attach and remove an indexed post-effect. Type 0 outlines a rectangle, 1 and 2 outline opposite diagonals. The kit uses 28-pixel tiles, four-pixel edges and palette index 6. The game controls the owner geometry and visibility. Hold a horizontal drag and a diagonal drag before releasing to inspect this independently of scoring.

## Four more programs off the player route

A private scene jump opened List Builder (41d32, stream 51, scene name at 71e8011). No ordinary route to this scene was established. Click the controls in this order with the supplied text. Event 302 is mouse up and 301 is mouse down.

| Offset | GUID | Event | Click | Observation |
|---|---|---|---|---|
| 71e8fbe | 450e5 | 302 | 78,149 | Length check ran |
| 71e97a2 | 40ea3 | 302 | 250,146 | Comma-delimited letters, 511 characters |
| 71ea76e | 4029f | 301 | 470,149 | 256 numeric tile values |
| 71ebc57 | 448a4 | 302 | 587,434 | Second text parser |

Compare the text writes. Both letter sequences matched and every numeric item equalled the lowercase character code minus 96. STRNGLIB dispatch 1558 slots 3, 6 and 7 reach Num2String (1bf1, integer and floating formats at f080 and f084), ItemCount (1e8d) and GetItem (1fad). SLIB slot 0 at 110c writes Char2Ascii only for a single byte. The controls were tested before tightening the one-byte check and adding floating formatting. The data used single letters and integers. Monaco fell back to another font here.

Together with the journal, this exercises all ten shipped program records. It does not cover every branch, arbitrary ACod programs or every board. Ten grid and endpoint list pairs are present. To extend the test, inspect liGridN and lpWinListN from 6ff0000. Each list holds six-byte tagged values. Check 256 integer tiles and 32 pairs of signed 16-bit coordinates. For each endpoint use x = 5 + 28 × column and y = 5 + 28 × row. Wait for praise to finish before pressing again.

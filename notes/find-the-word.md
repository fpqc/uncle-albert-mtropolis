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

The input run solved both 16-word boards. After each last word 47a7f sent FTW_WonPuzzle (900/186). The shared handler 477f0 sent Host_PlayState (900/46) first with 3, then with 7. The first win replaced the grid. The second loaded FTW Win Scene (45209). The red X at (525,432) returned to JosephsRoom (39798). The exit warning is reproducible. FT_2 at 6c8ed91 (42189) requests 3ffe9 / 43299 / 427d7. That last GUID occurs only in the request across the two segments. The next handler at 6c8eddc (4113f) sends NAV_ChangeScene to 366fe, and 35db3 takes the player back to the room. Leave the diagnostic intact.

## Unlock all ten boards

Visit Joseph’s Room first. Use the flower button at (291,438) to return to the Beck. Move over plants at the bottom of the forest view. Look for the hand cursor and sparkles. The game enables a different selection on each visit. Try another plant or re-enter the Beck if one is inactive.

In both successful runs the flowers left of the waterfall responded at (107,328), beckfgss06lev02.pct (38338, FT_2 record at 47c55b). Wait for the raised item, then click **the item itself**. The little letter A appeared at (107,251). Clicking its transparent top margin or pressing the plant again while the icon is up can hit MouseShield. Smoke means try again. Collect other rewards too and let speech finish or use Space. The same plant can give multiple rewards. Visiting other rooms can make other categories eligible.

### Why it works

- FT_1.MPL SHA-256 5c04f6b896d6274eea209720e7d0b23d98a307af18e7e0cd4cc778eb130b5e98. The midground behaviors have Beck_ChooseItem2 and 3 handlers at name offsets 8e17 / a154 (39fd4 / 37a99) and d763 / eaa0 (40766 / 40cd4). In the latter pair, Mouse Up Inside on the plant leads through 402b7, 3dc92, 40766 and 40cd4. Watch 900/23, 25 and 26.
- The second handler’s comparison against three is part of an aggregate check. The third handler selects a category and reads lbVisited. For category four the Joseph’s Room branch can select a book or, for draws 5 through 7 while iFTW is below ten, cel 12. GEN_Move raises beckicons5.mToon (38313).
- The icon’s Proc MUI (3bc55 at FT_2 47ce97) checks cel 12 and the ten-board cap, sends a notification with payload 13 and increments JosephsRoom.iFTW. With input assistance we observed 38196 changing from 2 through 10. No RNG override, scene jump, save edit or injected reward. A fresh run on the matte fix repeated the first unlock.

### What survives a restart

Exit using Quit (17,462) and Yes (120,234), then let the presentation close. A new process with only the resulting ftts.user.dat opened the Beck. Click the house button (384,442), then the upstairs window (332,164) and pan left in Joseph’s Room. This time board two advanced to three. We used a private mouse driver reading the project’s endpoint lists. Ten boards gave 160 accepted selections and ten 900/186 posts from 47a7f. A second full run on the matte fix gave the same counts.

The number of wins is a **cursor within the current cycle**. Proc FTW_WonPuzzle (477f0, FT_2 record at 6c8e471) resets FTW.iNumWins to zero at kiMaxPuzzles before comparing against iFTW. On win ten the first board reappeared. Solving it once more, quitting and restarting gave board two, which also accepted all sixteen drags.

Run the [read-only checker](../tools/check-find-the-word.py) on local copies. The trace is a ScummVM debug level 3 log covering whole boards. Omit the trace arguments to check just the save.

```text
python tools/check-find-the-word.py unlocked/ftts.user.dat --expect 10 0
python tools/check-find-the-word.py after/ftts.user.dat --expect 10 0 --before unlocked/ftts.user.dat --trace run.log --wins 10
```

The mTSV v2 fields have a big-endian GUID, two-byte name length, name and four-byte integer. Match 38196 / iFTW and 3c307 / iNumWins. A second iNumWins belongs to a different activity. Offsets vary with other saved values. The checker counts only the originating win, excluding the shared handler’s forwarded copy. A 10/0 save alone cannot distinguish first entry from a finished cycle.

## Why the parchment looks empty

The repeat run used the first two lpWinList arrays to drive ordinary mouse presses and releases, alternating direction across the 32 selections. A private frame probe showed 20643 (FTW Boards03.mToon) drawing cel 11 at (0,0), 480×480, with playback stopped flag false. The decoded cel has 19 distinct indices versus 63 for each of cels 1–10. A separate diagnostic jump from a fresh game drew cel 1 with the grid visible. Proc PE (41d96, name at 706c801) pauses the owner, compares FTW.iNumWins with JosephsRoom.iFTW and selects 11 or iNumWins + 1. The X and fairy remain visible on the parchment without pressing Space.

After exiting and re-entering, 45e3e in FTW Start Scene (45114) sent Host_PlayState 7 again. Handler 3cf76 played 412c1 (wordfind_prevent.aiff). The disc README.TXT section “Find the Word Game” puts further puzzles in the Beck. This looks like the authored unlock limit. Do not force the next cel.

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

Together with the journal, this exercises all ten shipped program records. It does not cover every branch, arbitrary ACod programs or every flag combination. Ten grid and endpoint list pairs are present. To extend the test, inspect liGridN and lpWinListN from 6ff0000. Each list holds six-byte tagged values. Check 256 integer tiles and 32 pairs of signed 16-bit coordinates. For each endpoint use x = 5 + 28 × column and y = 5 + 28 × row. Wait for praise to finish before pressing again.

## Attic Concentration

Click the Attic window (344,77) at the House and the stones (69,315). The controls on the right choose 20, 30 or 42 stones. A fresh puzzle changes the pairs. In the initial 20-stone layout the top-left two backs looked identical but produced Conc_PlayBadFlip (900/160). The backs do not identify matches.

In private probes read the iFace assignments (420af) in Proc Conc_StartPuzzle, then click the visible Stone centers in row-major order paired by face. Wait for the shield between flips. All three sizes took iFacesLeft (4435b) down to zero and 41fca posted Conc_WonPuzzle (900/156) to 446c0. The 42-stone run visited Mush and returned to Concentration. This verifies the game’s matching and win logic with knowledge of the hidden faces.

## Houdini's locks

From the Beck pan left, enter the Theater (203,76), pan right and click the poster at (519,300). Wait for the introduction or use Space. Act I uses the water tank. The lower-right painting switches to Act II, the chains. The three difficulty buttons are around (286,416), (320,416) and (354,419). Wait until the button darkens before starting the next sequence. An early press can go to MouseShield and leave the previous difficulty active.

A wrong lock resets the sequence. In Act I, FT_1 Proc MUI (c30c, GUID at 4a378) compares iID with liRandOrder indexed by iCurrLock. A wrong guess resets 4322c to one. In Act II, FT_1 4eef9 (46cd3) uses iLocksOpened (4515c), which resets to zero. The private driver learned the order by trial clicks, retaining the successful prefix and retrying after a reset. No order was patched. On the corrected player both acts passed with 4, 6 and 10 locks. Look for 6933 sending GrEs_WonPuzzle (900/212) to 46ede and 46cd3 sending GE2_WonPuzzle (900/227) to 400c0. Win presentation can include a trip to Mush. Allow it to return.

### A transparent corner that intercepted clicks

On the old player, clicking (491,110) on the upper-right padlock selected the upper-left act2lock01.pct (47883). Only clicking outside its bounds at (507,110) reached act2lock03.pct (4100d). FT_2 image records at 8b40e21 and 8b40eeb overlap. The GE2_lock_b behavior at FT_1 name offset 4e9ec contains a graphic modifier at 4ea6a with ink 0224. The underlying shapes are rectangles. The bitmap supplies the holes.

Ghidra on FAIRIES.EXE (Windows x86, entry RVA 67d40, SHA-256 a3909edb9aa42840faaa4402fbc0f2bc1baef9f45f07fbc95da9ab01de6731af) shows RVAs 3dfc0 and 46a50 checking the region through 1ae70, translating the point and conditionally passing an extra pointer at virtual offset 1fc when ink is not ffff and bit 0200 is set. The latter path also passes a frame number. The color-key interpretation agrees with the engine’s existing matte flag and mToon frame test. This is static evidence, with no side-by-side retail run.

In engines/mtropolis/elements.cpp, ImageElement::isMouseCollisionAtPoint now converts parent coordinates to local coordinates before checking the image clip. For background matte it maps the point to the source using the render viewport, scroll and zoom. The new imageColorKey shares the monochrome, indexed and packed-key rules with drawing. At this point duplicate palette entries matching the background all passed clicks through. [Later Windows controls](set-and-masks.md#palette) showed that only the selected index should pass clicks through. Ordinary background-transparent ink (0024) retains its rectangular hit area. The observed case is an indexed, unrotated image. Other depths, rotations and transition-time clicks need separate coverage.

On the fixed player (491,110) reached 4100d. The other three centers (451,110), (444,192) and (495,193) continued reaching their own locks. No scene names, coordinates or game IDs enter the engine change.

## Darkroom trays

Use a profile with dust. In House click (257,265), then take the camera at (282,375). Exit at (619,456), return to the Beck and click the camera at (586,436). Drag the beaker from (58,425) to (318,195), release, then immediately click the lever at (476,443). Our runs used the waterfall view and consumed one unit of dust. When the lamp turns red, click (65,86).

In DarkRoom (397ce), drag 36b91 from (147,221) to (146,373), then to (309,373), then (494,371). Pause between trays. Before the fix, iMode stuck at one. A private collision trace showed Developer hitting Stop Bath and Stop Bath hitting Fixer even before the first drag. Each tray ran the same Dark_Tray_b code, including 36520 at FT_1 24c45 and 3cc14 at 24d41. Repeated Dkrm_Contact messages (900/88) overwrote iContact. The release handler 3a677 at FT_2 1035067 advances only if contact is true and iMode equals iContact.

| FT_2 element | GUID | Layer | Bounds | Four-point graphic modifier |
|---|---|---|---|---|
| Developer | 3878c | 12 | (20,352)–(246,403) | 1036ba7 |
| Stop Bath | 3996a | 13 | (225,348)–(409,404) | 1036c95 |
| Fixer | 3a357 | 14 | (380,344)–(619,404) | 1036d7f |

The bounds overlap by 21 and 29 pixels horizontally. The trapezoids leave real gaps. Runtime::checkCollisions now rejects polygon pairs separated on any edge normal after the rectangle test. The rule covers convex pairs. Concave outlines can still yield false positives, and a rectangle against a polygon still uses bounds. This follows from the level geometry and observed event sequence. Exact retail edge inclusion is unverified.

On the corrected player the three releases set 37097 to 1, 2 and 3. After the print reaches the line, click (37,58) to open Save Picture (3952f). The drag to file the picture goes from the large right-hand page (477,212) to the first pocket (78,91).

## Capturing a photograph

In Windows FT_2.MPX the BM_CaptureBitmap event (900/60) runs script 19f99 (0xa90626), queues Capture 3b106 (GUID at 0xa9075b, slot 36d93) and runs Save 1753b (0xa907a9). Two failures produced the same black page.

1. The sPath variable at 0xa9057d and Save both have GUID 1753b. The path resolved to Save itself. Keeping the first variable globally recovered `<player>/data/pic` in a diagnostic trial, but the slot still had zero width. We dropped that global change. SaveBitmapModifier::linkInternalReferences checks for a unique sibling variable of the same ID only on self-resolution.
2. The frame capture at (194,20) measured 252 × 364 and arrived after Save. Remember the validated filename on the pending slot for that owner. Render::renderNormalElement drains the writes after capture. Replacement or cancellation discards them. Ordinary saves remain immediate.

Import 32bc7 at 0x124a254 and Display at 0x124a4ef now show the waterfall. Filing it sends GEN_Selected to 3aa83 and BM_SaveBitmap to 383d5. In FT_1.MPL Save 5963b at 0x27109 references 3ad75 at 0x2716a with no matching definition found. The later Save 59ec3 works. The two 92,806-byte BMPs pic and pic001 matched byte for byte.

Click the green book tab at (311,312), then click pocket one without dragging. In Journal 43284, 5b2da sends Jrn_ShowFull to 44e8b. Script 430b4 sends Jrn_ShowPict to Big Pict 45abf and iPictID becomes 1. The waterfall fills the left page. Quit through the game and reopen the journal from GirlsRoom.

Both cold launches reproduced the same 252 × 364 RGB crop at (36,30), SHA-256 `65ef3564cf7ff7893eaa9378a43a4ad548dff55995fd14068c2e9267c96eb21c`. The second had only ftts.user.dat and ftts.bitmap-data-pic001.bmp. The transient pic file was unnecessary.

## Empty journal pockets

Windows v1.0c, same FT_1.MPL as the Beck. FT_2.MPX SHA-256 `e7aa2d5a59d6a0404136f1056a23a859b46c6479cb5fe4eadffd406c96a7aa87`. In DATA the 36 numbered PIC files consist of one 92,806-byte picture and 35 zero-length placeholders. ScummVM uses a separate target save namespace.

All three handlers listen to Jrn_ShowPict (900/93) with flags 0,1. These are absolute plug-in record starts, 14 bytes before the name.

| View | File and offset | Import GUID | Path | Bitmap |
|---|---|---|---|---|
| Save Picture | FT_1.MPL 0x2625e | 5af06 | 5b3c7 | 556e2 |
| Journal selector | FT_1.MPL 0x2f3c0 | 58290 | 55444 | 552ff |
| Journal page | FT_2.MPX 0x3f319e5 | 4752c | 465df | 42af7 |

A diagnostic run on the old code showed nine **distinct** destination slots and paths pic001 through pic009. Even a failed import led 5acf0 to show the folder. A click on empty pocket two reached 44e62 and displayed the previous photograph. The problem was already present before the full-page bitmap was reused.

The Ghidra export of Windows x86 RESOURCE/BITMAP.R95 (SHA-256 `16295d3c8ac51c93cf9555b434f6f9f96cb370e3bf82904fcd9a5953a2278132`) gives the missing result. From hlImportBitmap RVA 7563 inspect 80b4, file reader 85bb and successful path conversion 2965. With path handling enabled, the failure branch supplies an empty string to the path's value setter. Only a successful read reaches the bitmap setter. This is static evidence. No retail execution is implied.

In plugin/hoologic.cpp importBitmap now reports success. ImportBitmapModifier::consumeMessage clears the path string after a failed named read and keeps existing pixels. With the change, 5acf0 takes its empty branch, writes 552ff and leaves the pocket unavailable. The same click no longer sends Jrn_ShowFull. The green strip on an occupied folder does not show the individual photo's colors. The 5963b warning above concerns its **bitmap** reference, 3ad75. Its path is valid and resolves to thmb001. No thumbnail was written. Avoid inventing one.

### Reproduction with local pictures

Use [the picture generator](../tools/journal-test-pictures.py) with a new directory and a copy of a test notebook that has selected pocket one on the first spread. Run `python -B tools/journal-test-pictures.py TEST`, then copy only ftts.user.dat into TEST and point the player save path there. The helper refuses an existing directory. Slots 1 and 3 are solid red and blue 24-bit BMPs, 2 is empty, 4 has a truncated header, the rest are absent. Use `--omit-first` to test the packaged sample and `--blank-first` to mask it with an empty file.

1. In the Attic open the journal. Click the green selector, try (161,88), then (241,87). Only pockets one and three should accept selection. The selector crop before and after the empty click matched. Red, blue, red returned the expected exact RGB values at (143,125). Both occupied pockets use the same decorative green top.
2. In a separate copy use a Beck notebook, develop the waterfall and drag the print to occupied pocket one. Verify pic001 matches pic byte for byte, pic003 is unchanged and both open correctly. Quit with pocket one selected, wait for Project Ended and reopen in a fresh process. The waterfall matched the earlier crop digest and pocket three stayed blue.
3. Test deletion separately. In Journal with three selected, pressing Delete (127) left its file and crop intact. Dragging one onto two produced Mouse Up Outside with no save. In Save Picture, the pocket-to-pocket drag produced no mouse-down target. The disc README describes rearrangement in the Darkroom but gives no single-picture delete command. Neither Windows project segment has an hlDeleteFile record. This does not exclude a different gesture. No custom delete command was added.
4. On the previous build with the first file omitted, or on the current build with an explicitly blank first file and its selection retained in the notebook, the full-size area opens black. Use the selector to recover. The omitted pocket is inactive and three can still be opened. Four clicks on the right arrow at (230,366) took iPictID through 36 and back to 1–9. The three empty spreads matched, then the first selector crop returned exactly. See the retail comparison below for the difference between an absent file and an empty one.

### Why the solid colors mattered

The disc sample and the new capture have different file hashes but looked identical on the page. The two independently authored BMPs revealed stripes on the old packed RGB to indexed blit. A trial using Surface::convertTo with kDitherNaive shifted red to green and blue to red. In the pin's graphics/surface.cpp, Surface::ditherFloyd reads four bytes and shifts by eight for a three-byte source. On little-endian Windows that includes a byte from the next pixel. Import now uses Surface::getPixel, colorToRGB and Graphics::PaletteLookup with the project palette. The indexed waterfall uses the existing blit. No graphics core changes.

These are assisted ScummVM tests. The local fixtures are synthetic. Only the scripted inputs, scalar observations and fixture generator are described here.

## Retail photo comparison

Windows v1.0c x86 FAIRIES.EXE SHA-256 `a3909edb9aa42840faaa4402fbc0f2bc1baef9f45f07fbc95da9ab01de6731af`. Same project segments and BITMAP.R95 as above. I ran a disposable copy of SUPPORT/W32 with the original CD image mounted read-only, local QuickTime components and assisted window messages on an isolated modern Windows desktop. The player code and project were unmodified. Timing and color depth on Windows 95 remain untested.

The clean game already had a working waterfall in pocket one. DATA/PIC001 is a 92,806-byte indexed BMP (SHA-256 `3a9985fc968f5486c2c2bae3afb019652ab624d11fd6161ed7195fa9e436a64c`). Both selectors use the same decorative green lip on occupied pockets. Look at the full page to identify a picture.

### Testing the manual's rearrangement advice

The Darkroom section of README.TXT describes dragging photos to rearrange them. The table reports observed gestures at 640 × 480. For each trial inspect the numbered files as well as the display.

| Input | Retail observation | ScummVM |
|---|---|---|
| Save Picture, drag the top of three (241,55) to two (159,89), then one (78,88) to three (240,88) | No move or swap. One and three occupied, two empty | Same selector and unchanged files |
| Drag a valid new print (477,212) to occupied one | PIC001 overwritten. The new file was unreadable on this host and one became blank | Local pic001 overwritten with a readable BMP. The packaged file stays intact |
| Journal, drag three to two, then click three and press Delete | No move. Three opened and its file survived Delete and restart | Same. Before and after Delete the displayed crop matched |
| Select a blank one after the failed retail reload | Selector stays open | Same for an explicitly empty override |

I also tried dragging from the first pocket's number and top in Journal and dragging a full photo to the text page. No rearrangement followed. This does not rule out another gesture. No delete or swap command was added.

### Separating capture from filing

On this host retail wrote DATA/PIC with a 54-byte pixel offset and no palette (91,782 bytes for 252 × 364). Save Picture had a blank right page. A synthetic 24-bit BMP also failed to appear. To exercise the controls I substituted independently generated 8-bit files in the **disposable** DATA directory after taking the shot and before opening the developed print. Give both images a 40-byte header, 256 palette entries, offset 1078 and the same dimensions. Set palette entries one and two to red and blue, all others black. Fill PIC with index one and PIC003 with index two. Leave the supplied sample in PIC001. The new print appeared red. Three appeared green in Journal on both players, consistent with the project palette.

The replacement PIC001 had offset 54 and SHA-256 `e03104d375a635b013c1321ae366c97420fa2f6f16d040ddfadd4675e5e22fe6`. The sample disappearing was a failed reload after a write. No file was deleted. This fits reader RVA 85bb expecting a palette before pixel data. Keep ScummVM's complete palette. The game saved a 6,383-byte USER.DAT through Quit and Yes. A new process restored the Attic. Enter the journal on the stool to see three again. Its file still had SHA-256 `07c6329c409b0312bf1611c49a8494de806d078ccaed8ab4e3188241a1f9c31c`.

### Archive lookup and regression

The old player searched only ScummVM saves, so it lost the sample on a fresh installation. Import now tries the target save first. Only an absent save falls through to Project::openProjectFile in runtime.cpp using the validated relative path under the project root. No file is copied on read. Writes still use the target save manager.

Test with the three local fixture modes above. In separate runs, no override showed the waterfall, an explicit zero-byte override hid it, and a red override displayed red. On the normal Darkroom route with only the indexed third picture seeded, the replacement matched the capture byte for byte. After game quit and relaunch the page matched the earlier waterfall crop and pocket three was still selectable. Both original sample hashes stayed unchanged. All six clean startup checks passed on the same executable.

## Photographs on Windows 95

PCem v16, Pentium 150, Windows 95. The guest helper reported 640 × 480, one plane at 8 bits per pixel before and after the run. Use the same Fairy Tale v1.0c files as [above](#retail-photo-comparison) on a disposable installation with a writable DATA folder. The comparison uses build f002980f4ab7 with separate input and trace instrumentation. Both runs used assisted mouse input. No synthetic photos were needed.

1. From the Beck pan right to the house, enter the Darkroom and take the camera. Return to the Beck. Open the camera at (586,436), hold (570,213) for about three seconds to change the framing, apply dust from (58,425) to (318,195), press (476,443) and use the red bulb (65,86). Develop in the three baths and click the hanging print (37,58).
2. Look for yellow flowers at lower right on the new print and the supplied picture in pocket one. Drag (477,212) onto two (161,88). Retail PIC002 matched PIC byte for byte (SHA-256 prefix 8679218a9910ca). PIC001 kept the original waterfall (3a9985fc968f54). Each BMP had 92,806 bytes with pixels starting at 1,078. The failure on modern Windows depends on the environment. This comparison changes more than display depth.
3. Drag the exposed top (161,56) to three (241,88), then two onto one (78,88). Press Delete. Open the selector (311,312), drag two to three, select two and press Delete. I saw no move, swap or deletion. Turn forward (592,435), choose one and turn back (44,435). Two was still selected on the first spread. ScummVM also remembered the two choices independently. The panned shots had the same palette but the pan distance differed.
4. Return to the camera and repeat without panning. Replace two. Retail PIC, PIC001 and PIC002 now all had SHA-256 3a9985fc968f5486c2c2bae3afb019652ab624d11fd6161ed7195fa9e436a64c. ScummVM's local capture and replacement both hashed to 46a21879a3d1d84c394fad52a3cdca4e89b83a7dae7eda303055f379bcfc74fc. Only file byte 0x33 differed, in biClrImportant. The palettes and all 252 × 364 pixel indices matched.

### Reopening without the selected print

Exit the journal and use Quit and Yes. Keep the notebook alone in a fresh copy of each installation. The supplied PIC001 is intact and PIC002 has length zero. Retail USER.DAT (6,348 bytes, SHA-256 e7e257ad9a5540706eef65dfb6e5dbe84c59e62ef3d94e6f4dda8a342050a331) was identical on the second guest disk. Find GUID 38a70 at decimal offset 2092 in little endian. Its 36 entries begin with 2, 1, 0. The ScummVM named save (41,107 bytes) has the same initial values in liPictByPage, GUID at 871 in big endian. These are separate saves.

Open the brown book by the beds in GirlsRoom. Windows 95 opened the selector with only one occupied. ScummVM opened a black page. Click the green tab to recover the selector. Clicking one showed the waterfall on both. In the ScummVM log 448ad sends Jrn_ShowPict to 45abf and 4752c consumes it. The green tab hides Big Pict. The saved selection alone does not explain the difference.

In the paired control, restore only the last retail PIC002 alongside the same USER.DAT. Windows 95 now opens the full waterfall. ScummVM also opens the full waterfall with its own valid picture. The ScummVM left-page RGB crop [36,288) × [30,394) had SHA-256 prefix 65ef356 on both successful opens and f546143 on the failed one. An earlier automated attempt started before the first frame and collected no evidence. Both cases passed through the same input route on retry.

### An empty display covers the pockets

The Windows 95 result looked like a fallback to the selector. In the ScummVM trace the pocket was already visible. FT_2.MPX 0x3f30e56 (448ad) starts Big Pict with k.btNull and asks for Jrn_ShowPict if bShowBig is true. At 0x3f312e9, 45b6f reads liPictByPage, builds a path for IDs 1–36 and sets bShowBig before the read. Import 4752c fails on zero-length PIC002. Display 41a66 at 0x3f31a56 still targets 42af7. At 0x3f31abe, 41e69 tests bShowBig, not the import path. The first folder 42bf9 already received Element Show.

In the Ghidra export for the x86 BITMAP.R95 identified above, hlDisplayBitmap (RVA 29a8) registers draw callback 351f. That callback reads the value and skips the scanline copy on a null handle. It returns 1 even on that path. The callback alone cannot establish hit testing. The retail click on one after the failed read supplies that evidence.

In Render::renderNormalElement an active empty display previously fell through to drawing the owner's ordinary graphic. Suppress that draw and discard a previous override while the display waits for pixels. Keep capture and finalization running. This exposed one pocket, but clicking (78,88) still delivered Mouse Down and Mouse Up Inside to 45abf. VisualElement::isMouseInsideDrawableArea now also excludes an active empty display. No change to the stored selection, visibility flag, bounds, files or save format.

**Regression.** Cold open with two missing, click one directly without the tab, turn forward and back. Expect the pocket (crop 6461a12), Mouse Down to 42bf9, Jrn_ShowFull from 5b2da, then three waterfall crops (65ef356). Build ae0090ed557f passed. The intact control initially missed the book during the timed pan and stayed in GirlsRoom. Repeating it separately reached 43284 and showed the waterfall directly. Check the scene before judging the image. On a separate fresh Darkroom run the unpanned capture and filed pocket two both matched the ScummVM digest above. Press Space to finish the journal speech before selecting two. An early click went to MouseShield 4469c. With the speech dismissed the stored print opened (65ef356).

### Turning back without choosing

Repeat the missing-file cold start. Dismiss speech with Space. Leave pocket two selected, turn from pages 1–2 to 3–4 (592,435) and back (44,435). In PCem at 640 × 480 × 8 the first view showed just one occupied folder. Both subsequent views showed the waterfall, including the return to 1–2. ScummVM showed the same sequence with iPictID 2, 1, 2. An earlier attempt hit MouseShield before advancing and was discarded. The original import code updates the slot on success. A failed read can therefore leave a previously loaded picture in it. Do not clear the slot on every failure or force the selector open.

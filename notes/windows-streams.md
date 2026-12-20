# Windows point lists, image restart and indexed movies

English Windows, 20 December. [API policies](implementation-api.md#game-policies) · [Previous build](inline-aliases.md). Engine paths are relative to engines/mtropolis. Hexadecimal RVAs refer to the x86 images in the [player](inline-aliases.md) and [Extras](generic-operations.md) identity tables. Both players load at 400000 and enter at 67d40. EXTRAS.R95 loads at 20100000 and enters at 20940. This pass used the private Ghidra 12.2 decompilations, checked indirect calls against x86 instructions and tested instrumented ScummVM with copied notebooks. No fresh guest execution.

## Point order

The earlier trace found a writer that exchanges two words. The question was whether the reader exchanges them back. For a typed point in the default stream it leaves them alone.

1. In EXTRAS, 1897d maps content type 2 to decimal tag 10. In the typed branches of 18f8f and 190c1 the plug-in calls stream methods 5 and 6. Check 11bd for the eight-byte method stride. The special untyped branch follows other callbacks.
2. In VOYAGE.EXE, examine the stores around RVA 1f89c and 1f8ac, immediately before 1f8c0. Slots +28 and +30 point at 1fb80 and 1fbd0. The calls at 1fbbb and 1fc0b reach 1f2c0 and 1f3e0. These wrappers are easy to miss in a function-only export.
3. Constructor 23da0 initializes both modes to 2. Writer 1f2c0 selects 1ea50 for modes 1 and 2. Case 10 writes the tag, component two, component one. The helper 241f0 controls the byte order inside a word independently. Mode zero has a different writer, 1f070.
4. Reader 1f3e0 reads the tag, asks 1f360 for the length and subtracts two. The point size from 1e520 or 1e780 is six. Tag 10 takes the default four-byte read at destination +2 through 1fee0. In the table at 8b858, +f4 leads to 24270 and the file read at 2d120. There is no second component exchange.

For an independent example take (22,249). With a little-endian stream in mode 2 the predicted six bytes are `0a 00 f9 00 16 00`. Readback yields (249,22). This is a calculation from the native functions. ScummVM continues to store its own big-endian point pairs.

A separate check on the staged French Island Windows files found 47 points at ListMod marker 0x1031 and 77 at 0x2369. Read the little-endian count at +54, then six-byte records at +58. Between sauve (SHA-256 67cb0e691f3c134d5198e972385529ff4f9558f725f1a4c7a72ee5af919fb6cf) and sauve1 (f6df50d9282d52cf68b5e489cde3db30d502b17ecef0ac5c2033bbbf19394947), the first list was unchanged. The second had 49 identical and 28 exchanged pairs, starting at item 48 with (58,201) becoming (201,58). This is consistent with partial script correction. These files do not establish when the scripts ran.

**Implementation.** CompoundVarLoader::readSave in modifiers.cpp now reproduces the round trip for direct ListMod children of Windows pre-2.0 compound variables after a successful commit. ListVariableModifier::transposePoints checks the actual point type. Removed the three GUIDs, isPositionList and transposeSavedPositions. No changes to standalone native imports, raw save bytes or scalar point variables. This keeps the game's [own reset scripts](album-cellar.md) working. The rule covers prompted and named compound restores. A project selecting mode zero could need a narrower rule. Confirm the mode bytes on a different Windows 1.x title before extending the behavior to other formats. The Island legacy correction still handles already misplaced objects.

## Image restart

The [previous table walk](inline-aliases.md#visibility) stopped at the hidden flag. The important step comes just before the start. In TDTWB.EXE, table 8bc28 slot +1d8 reaches bdd0. On the successful path, after writing state 5, it calls +f0 with zero. At 2b560 this **clears** mask 40000000 at +36. Slot +260 then runs 610a0. State 5 takes +274 and +268. At 60d70 the cleared bit requests visibility through +2e0, reaching 60cb0 and potentially event 222.

The first build showed both fitted masks. It also restarted Conversation cde12 at asset assignment before Scene Started. A cached image alone was too broad a test. In elements.cpp, ImageElement::scriptSetAsset now checks for existing cached media, a successful replacement and an ancestor that is the active main or shared scene in Windows 1.x. For a hidden child it uses scriptSetVisibility, including its normal Show dispatch and yield. No scene IDs, Mask name or showOnAssetChange callback remain. This models the visible effect. It does not implement every native transport state, synthesize a Play event or change mToon unpause. An attached but stopped image under an active scene is a useful further control.

## Movie colors

In the Windows player, 16950 reads 256 entries and treats flags at 0 and 255 separately. 2a0f0 animates the middle 254. The conversion at 50b50 copies all 256 RGB entries into a DIB color table. This supports distinguishing a color from its index. It does not establish a universal endpoint exchange or the original QuickTime remapping algorithm.

The shared renderer uses a testable invariant. For every pixel index i, the destination color at map[i] must equal the decoded color at i. In elements.cpp, buildMoviePaletteMap first reserves equal indices, then pairs remaining colors one to one. A missing table, identical tables or an unmatched color uses the previous blitter. A complete permutation remaps a copy so a later delta frame can use the decoder's original pixels. Removed swapMovieEndpoints and the check for d165. No approximate matching or true-color conversion was added.

An isolated C++ test of the extracted helper covered null and identical tables, swapped endpoints, an incompatible middle entry, a three-index cycle and duplicate RGB values. A mock list tested two asymmetric points including a negative coordinate, two transposes and a non-point control. These controls test the operations in isolation. The replays below test their integration.

## Regression results

Build 3780765b280f, Windows x64, executable SHA-256 5d21b86fa368ebee0ceacd7ff0dd2a22260519c82c0372babe7b83c79d3a823c. All four clean-profile launches passed. Eight patches reapply at the pin and match the compiled tree. The API generator checked 403 entries across 47 cases. GCC again warned about an inlined stream seek in MovieElement::activate. The logo reached its final cell. These are assisted checkpoints on diagnostic players, not full new playthroughs.

Use the [previous inputs](generic-operations.md#regression-results) and retain the unedited starting save. In Album the mouse drop at (22,249) places the card origin at (2,233). Save, restart, save without moving it and restart again. Feed the two newly written notebooks and the starting file to the checker. Keep all logs and saves private.

```sh
python tools/check-windows-streams.py LOGO_LOG LARGE_MASK_LOG SMALL_MASK_LOG BEFORE_SAUVE1 MOVED_SAUVE1 RESAVED_SAUVE1
```

The [checker](../tools/check-windows-streams.py) verifies the logo remap before the last cell, Show before click and Hide for each mask, the conversation background waiting for scene entry, and the first point in the 45-entry L_pos list. The checker rejected the first build at the missing Mask Show. The old sibling logo validator expects a retired title-specific debug string. Use the new checker for this build and inspect the logo frames separately.

* World Broke passed the original media hashes, the M, Clear, A and OHM terminal routes, AMP selection, zoom and return. The normal-speed fittings took 470 and 468 ms for the dissolves, each completing once. The controls responded at y=326 and y=358. The final player sent 222 on both mask replacements, then accepted the clicks. Conversation received Scene Started before its Show. Logo frames 3, 5 and 7 had white fills, dark contours and red artwork.
* Album stored (582,278) before moving, (2,233) after moving and (2,233) after saving again. Two fresh processes showed the ball in its left slot. This checks disk and screen independently. It does not require the whole save to be identical because other objects move.
* Voyage scored three times and opened the Istanbul rings. Island read the Triceratops notebook, showed the lizard and ran Fin_Ernest.mov and film5.mov. The credits ended with the game's own Close Project at 18:08:21.

The [API register](implementation-api.md#hacks) now has no known title-specific stand-ins for these three operations. A game defect, a compatibility policy and an unexplained difference are still separate questions.

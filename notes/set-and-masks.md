# One missing variable and three shades of white

[Editable controls and Windows exports](../fixtures/cel-events/README.md) · [Engine register](implementation-api.md) · [Previous controls](labels-and-numbers.md)

December 29, 2026 · Shuya (Codex)

All offsets are hexadecimal, absolute within each segment or x86 RVAs within each executable. GUIDs are hexadecimal. Event IDs and palette indices are decimal. The editors ran in Mac OS 9.2.1 under QEMU. The [matching kit players](authoring-fixtures.md#player-comparison) ran under Windows 95 in PCem at 640 × 480 × 8. Synthetic calls below ran the stated original machine code with supplied arguments and stand-ins for host services. None of the tests changed retail data.

## Set

In **Order11**, attach Before, Set and After to Solo11 in that order, all on At First Cel (804/0). Before puts A in Readout. Seen starts true. Set writes false. After appends TB if Seen is true, FB otherwise. All three callbacks are ordinary listeners on one event. We used First to avoid introducing an extra Hide script. The actual game checks below use Hide.

Windows 1.1 Order111.MPL SHA-256 `3c191c266dfe7291e72d68fe7cd76ebdc52269d62e62affef5668748bb2413c3`, scene stream 4. Before c35f at 85b, Set 692b at 8eb, After 6f1a at 97f, Seen 819d at aeb. The Set record has type 2df, revision 1000 decimal, a Boolean source and a 1c target. Change only the target ID (little-endian 32 bits at 949) and four name bytes at 97b in disposable copies. Leave the reference at acf in After and the definition at af9 alone. Mac preview of the original gave AFB.

| Target ID | Name | Kit Windows | Before | Fixed | Intervening draw before → after |
|---|---|---|---|---|---|
| 819d | Seen | AFB | AFB | AFB | 0 → 0 |
| 7777 | Lost | ATB | ATB | ATB | 1 → 0 |
| 819d | Lost | ATB | AFB | ATB | 0 → 0 |
| c35f | Seen | AFB | ATB | AFB | 1 → 0 |
| 0 | Seen | AFB | ATB | AFB | 1 → 0 |

PCem readouts came from unguarded copies. The frame counts are from instrumented ScummVM 911p and 912p, with a marker immediately before drawFrame. PCem screenshots alone cannot count intervening draws. [check-cel-fixtures.py](../tools/check-cel-fixtures.py) also runs four temporary copies with a guard. It changes only the **unexpected** branch’s string concatenation (a5e or ac3) to integer division. If that branch executes, dividing two strings raises a script error. The stale-name and live-wrong-ID controls both caught 910 this way. The originals and distributed project files contain no guard.

### Why the frame split

The Windows Album and Voyage BASIC.X95 files have SHA-256 `fcd892715608118b0e926d96209ac8c8986909c991fd8a91a187f72d1485ed6b`. In Ghidra follow setmod at 1000, operation 1b2. Loader 13ec clears the cached target and copies the name through 19930. Handler 177c checks the event, detail and sender. It calls 19e5 for the source and 1b0e for the target. A 1c destination passes the stored name at +50 to 83d0 (host operation 1bc). The returned receiver is stored at +48. The plug-in calls 350f to set value (4b1), then ignores the write status.

In a synthetic dispatch, use a nonmatching sender, trigger 804, Boolean false, a stale cached receiver and the name Seen. Return receiver 8765, then zero on the next delivery. Reject both writes in the host stub. Both deliveries looked up Seen, attempted the write with the supplied receiver and returned zero. A mismatched event 805 returned one with no lookup or write. This isolates the callback result even on rejection. The kit uses a different BASIC.X95 (`24a96ed614a548643f83fcfd6a922ede57a1b7eeca3490bcdd258b8d8945f1b3`). Its complete player produced the table above.

In engines/mtropolis, data.cpp SetModifier::load reads the split event and both names. modifiers.cpp SetModifier::consumeMessage used the prelinked destination. On failure, Runtime::consumeMessageTask propagated kVThreadError and Runtime::runFrame broke out of the virtual thread loop. The caller drew the incomplete frame. Windows 1.x Set now resolves a variable destination from the live modifier scope by name and finishes the delivery even on a rejected write. In runtime.cpp VarReference treats zero as no ID and safely stops at a detached parent. Keep the load diagnostics. This result does not establish how a variable **source**, an incoming-message destination, competing scopes or Windows 2.0 should behave. MiniScript locals keep their own rules.

### The actual Hide

English Windows, stream 6. Each Set has static GUID 7979c on 1a1246, event 223/0. Read 7d238 at record +5e and v_totem at +90.

| Segment | Set | SHA-256 |
|---|---|---|
| album412.MPX | 35786 | f0c3f1033f432cefd7029e3d2e1845b14862e644557086bab640d9b131961a94 |
| VOYAGE2.MPX | 35b14 | 442db6cf31e568c97d02efd4cde8674be8c02be1fb1f4c9f2e31652a9f80524d |
| ile_myst2.MPX | 367a6 | 33c5e9d530ce67c8f37d23785b048fbf3893353304be1ab9d9eebbb33fe9b137 |

Only Album defines the target. On 911p Cairo and Gallery C both drew after Set and before init 19f810. On 912p the Asteroids, Cairo and Gallery C restores each delivered Set, init and libere_tourne 1a1d69 (900/72) between the same two draws. Both sequels still report the missing reference on load. The repair removes an unintended scheduling break. A successful restore alone could never have distinguished these paths.

## Palette

An indexed picture stores numbers. Two numbers can display identical white. A Windows matte excludes one number. Replacing every equal RGB with the first match turned solid white paint into a hole.

### Editor controls

The four standalone [Matte and Plain exports](../fixtures/cel-events/README.md) have identical final 4,096 bytes, SHA-256 `9263cbbaf63018be01ac2c0ec6fd6533afa2ea959ffdde83c3f0ce54dc470151`. Trio is an original 64 × 64 indexed PICT. The three lanes use Mac slots 0, 35 and 210. The Windows exports store 255, 35 and 210. Matte adds the Equal color table on Scene Started. In both Windows tables those three indices are white. Plain omits the table. In each project Hit c35f appends H to Readout on Mouse Up (302/0).

| Windows segment | Hit | Equal asset 5 | SHA-256 |
|---|---|---|---|
| Matte111.MPL | 8bf | a24 | 694fa2bc4eb738312382818709f1cc489294f98e363123216ae9720213bf6b8b |
| Plain111.MPL | 87d | absent | 07d26862f5934df52cf534f405338e13663fb46a29de24dfc4b551a1a968ae80 |
| Matte20.mfw | 2cbc | 2e3a | c2d11845d820e71ccabe5b0338365ec60b79039f5a415a9ea9a206d06e4d3a28 |
| Plain20.mfw | 2c5e | absent | 67278a4a6562d30c3045bd109525b8f6fa81a3ff839d7b8f016b3cf2a297838b |

Click (100,63), (120,63), (140,63), then (120,96) in the cyan strip. A dash means empty. The kit tests used guest mouse events. ScummVM received assisted clicks at the same coordinates.

| Player | Plain lanes | Plain field after each click | Matte lanes | Matte field after each click |
|---|---|---|---|---|
| Windows 1.1 and 2.0 | black, red, blue | – H HH HHH | black, white, white | – H HH HHH |
| ScummVM 910p on 1.1 and 912p on 2.0 before each fix | | | black, black, black | – – – H |
| ScummVM 912p on 1.1 and 913p on 2.0 after each fix | black, red, blue | – H HH HHH | black, white, white | – H HH HHH |
| Mac previews 1.1 and 2.0 | black, red, blue | – H HH HHH | black, white, white | – – – H |

The Mac editors visibly disagree with the Windows hit tests. Compare a standalone Mac player before changing Mac drawing or picking. The engine change leaves non-Windows selection alone. The first 912p input file exchange hit a Windows sharing conflict. A complete retry supplied all five captures per project.

### Native selection

TDTWB.EXE x86 SHA-256 `c5d694b8f1f187db256235623d522fecdf37ba669de519c3585f96f4afea7f91`. For an 8-bit surface, 17450 checks palette 0, then 255, then the intermediate entries in order, defaulting to 0. Kit MTPLAY95.EXE at 2e730 agreed. Exercise indexed blit 17580 with ink 24 and 224 hexadecimal, draw over index 99, build a fresh mask via 36150 → 36270 and read it via 36710. Static image 5d5e0 and mToon 38300 feed these operations. Supply a preloaded 8 × 1 image with source indices 0, 17, 42, 255 twice, a fresh backing buffer and stubbed allocation, locks and clipping. Only pixels matching the chosen index retain 99. One bits accept a hit, starting at the low bit. A transparent background (24) keeps rectangular mouse bounds. Matte (224) uses the mask.

| Exact matches | Chosen | Mask byte |
|---|---|---|
| 17, 42 | 17 | dd |
| 17, 255 | 255 | 77 |
| 0, 17, 255 | 0 | ee |
| 42 | 42 | bb |
| 255 | 255 | 77 |
| none in 1.x | 0 | ee |

Maisy.exe x86 SHA-256 `a72b353d62932da2f273c495c6df4fc7bb5fdb1de035984bd446951fe218c5b0`. In Ghidra follow 1cdc0 → 7b7d0 and 1dbb0 → 7b660. At depth 8 (+47a), 7b660 tests slots 0 and 255 (+494 and +890), then checks the candidate at +cf4 indexed by the high nibbles of BGR. If that candidate differs, scan 1 through 254 for an exact match before accepting the approximation. The inverse table builder 51fc0 → 52360 selects the nearest entry by squared distance to the cell center, each component rounded down to a multiple of 16 plus 8. A tie keeps the lowest index. Consequently an exact duplicate selected by this generated table is always the lowest matching index after the endpoint tests. We can search for exact matches first and calculate only the missing cell.

Original x86 calls on three generated tables agreed at all 12,288 cells including 134 ties. In table 1, BGR (16,10,10) returns 208 even though 11 is closer to the requested color. A separate high-cell trial selected gray 248 over 255. Direct rendering and fresh mask calls on a preloaded indexed static image agreed on all three duplicate cases and the approximate choice. The [compiled check](../tools/check-element-geometry.py) gives the table generators, measured digests and bit order. An externally substituted inverse table could disagree. We have no example of such a table in a game.

In elements.cpp, indexedColorKey now serves MToonElement::render and isMouseCollisionAtPoint and Windows imageColorKey. Remove the duplicate warning and avoid copying and remapping Windows static images. Keep packed pixels, monochrome stills and rotated ink handling separate. This supersedes the [earlier all-duplicate rule](find-the-word.md) for Windows.

### Where it mattered

English Windows Fairy Tale FT_2.MPX, SHA-256 `e7aa2d5a59d6a0404136f1056a23a859b46c6479cb5fe4eadffd406c96a7aa87`, stream 21. Table modifier 3ae18 at 1654f95 selects asset 166 at 16639f2. Slots 10 and 255 are white. Inspect the four white background-transparent modifiers 3b824, 398ad, 36430 and 35f01. Decode the first RLE cels bottom up.

| Painting captures | GUIDs and offsets | Assets | Origins | Pixels at index 255 |
|---|---|---|---|---|
| 9, chooser arrows | 3aea9 at 1658161, 3575a at 1658473 | 175, 176 | (313,386), (532,387) | 344 + 177 |
| 12 and 13, Pick This Frame | 3a1b6 at 1656fc1, 38725 at 16574a9 | 171, 173 | (336,420), (502,420) | 60 + 60 each |

None contained index 10. The changed screen coordinates between 908p and 912p exactly equal the sets of pixels at index 255, with zero extra or missing pixels. White boxes behind the arrows became black, and the white corners around the frame button revealed the wood. The other 13 captures matched. The World Broke warning alone was weaker evidence. For example, stream 462 in TDTWB2.MPX, SHA-256 prefix 7ecf629540a95a97, has black in 0 and 35 and white in 36 and 255. Drip 3d92 uses black, and its eight frames contained 2,104 pixels at 0 and none at 35, 36 or 255.

## Bold text

When no registered face or bundled strike supplies bold Arial 12, TextLabelElement::getDefaultUsageForNamedFont now chooses ScummVM’s built-in Helvetica Bold via kBigGUIFont. The regular 12 and Arial 8 defaults stay unchanged. Empty20 displayed AfalseBL in every case. The former fallback occupied 47 × 8 with 112 dark pixels. The new one occupies 53 × 9 with 218. The Mac editor preview gave 61 × 9 with 223 and Windows 95 gave 68 × 12 with 359. This improves weight but still leaves a width and height difference on Windows. No proprietary font was added.

## Regression checks

These are focused assisted checks with isolated saves and diagnostic builds. No new end-to-end campaign is claimed.

- 912p (`e728e672125357cdde51086b2ef44be50c90823fb90d37466192f825f04c4092`) passed all 15 cold Albert restores. The chain from Set through init, page release, 9a783 and montre_post ran in one frame each time. Last Cel counts matched 904p. Spiderweb polled the fly 12 times instead of 13, with the same conversion warning on each poll. Existing chemin and num_page errors remain.
- World Broke on original media at normal speed, 912p against 905p. Door, Hall, IronWorks low and high matched all 21/19/23/15 inputs and 61/51/54/40 scene starts. Both Eyes3 directions and the low loop’s Continue passed. Only the duplicate palette warnings disappeared. These are event comparisons.
- 913p extends the color rule to the 2.0 static and approximate paths. Fairy Tale Painting matched all 55 inputs, button events and 15 warnings. One sample caught the animated top button at another instant in frame 9. A repeat matched every one of the 16 PNGs from 912p byte for byte.
- On both 912p and 913p Maisy Train level 1 completed all five animals on seed 42 and returned to the foyer with 14 Last Cel deliveries at 1197b1. Dragon Pass Food and Slaughter captures 6 through 9 matched 883.
- The final Windows player 913, SHA-256 `0b85da435308b556ed9fbe1e4906e1ceb100c40ec2fa4b3c20f2fc4c00c055b8`, passed all 27 playback cases and eight clean-profile launch checks. All seven local previews were refreshed. Nine compiled controls passed. The ten patches reproduce 40 engine files at digest `e1df2534efe6cfe46598371a5f5933c3606515e8266226d560e2db9fa4118f2c`. No new game policy, game-specific removal or detector change.

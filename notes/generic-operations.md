# Four exceptions traced into the Windows player

English Windows, 20 December. [API](implementation-api.md) · [Prior list work](native-lists.md) · [Clone order](quirks.md). Code locations are under engines/mtropolis. RVAs and GUIDs are hexadecimal. File offsets are absolute. This pass used Ghidra 12.2 x86 decompilation, x86 call-site checks, read-only media scans and instrumented ScummVM. No fresh retail execution. Diagnostic controls used mouse input, copied notebooks and dummy audio. The player binaries and decompiler output stay private.

| PE32 file | Base | Entry RVA | SHA-256 |
| --- | --- | --- | --- |
| VOYAGE.EXE | 400000 | 67d40 | 2fd16dd167c64138fa6b59d9707391b2e99729bd4b3a4d725f36234a7fffe254 |
| RESOURCE/EXTRAS.R95 | 20100000 | 20940 | 6c88a5b36ea2d041be7a1f388dc75ea0c46a29e2fca2b74c578593f60db13b60 |
| RESOURCE/ROTATORK.R95 | 10000000 | a110 | 7bf5c27d0c5c393d165352aaf21a3154e003df5cd3ddc857d1277831e751d0ef |

The two kits matched across all three games. MPL SHA-256 prefixes in Album, Voyage and Island order are fd4b9a00230fe5a3, e918fd51d28e2950 and 3cea634aedec67d2. See the [MPX identities](native-lists.md#disk-evidence). Stream numbers were not independently recovered for this scan.

## Empty object references

The useful distinction is between a null value and an object whose pointer is zero. In EXTRAS, follow the strings at 2a358 and 2a36c into the value/object getter b51d. Its empty result still has type 69. The value setter ba30 handles type zero by calling d524, which clears the reference. For type 69 it calls d071. That routine initializes success and skips the mutation block when the pointer at byte 10 is zero. The nonzero branch can still clear an invalid target. This does not justify ignoring every null.

Album's Init_cloner 12bc7c starts at album411.MPL 0x62ac35. At relative +7f the code pushes local 0. At +b5 it selects attribute 1. At +bf it pushes global 4 (incoming data), then selects attributes 1 and 2 before the assignment at +dd. Check the names following 0x62b016. This copies incoming source_clonage.object. The earlier suggestion to change the sender of Cloned was misplaced. This is an assignment during 900/47, before the clone request.

In plugin/standard.cpp the object getter now retains the object type and scriptSetObject accepts an empty reference without clearing the previous value. Literal null still clears. Removed keepCloneSource and the checks for script 12bc7c, variable 1a125b and manager 1a4a04.

**Failed control.** Changing assignment alone allowed the page to open but left the ball immovable. The click reached objets_divers at (602,294). If Messenger 16775 consumed 301 without forwarding 900/123. At album411.MPL 0xe296 (GUID), its condition selects curseur.object, compares to null with d2 and combines the result with a layer test. On the same intermediate build Istanbul scored zero and the Island lab tab did not turn. In miniscript.cpp resolveComparisonOperand now normalizes an empty object to null for equality and inequality only. This last rule is inferred from the script and controls. The original comparator has not been independently isolated.

## Image replacement

In VOYAGE.EXE follow asset at 9d5c0 to the setter 62660. After validation and attachment through slot 228 at 62902, the player reads the media bounds through 1b4 and the existing element rectangle through 31c. The arithmetic at 62926–62950 computes the far edges from the old origin plus the new extent. Slot 320 writes the result at 62955. Check the table at 8bc28, with 608d0 and 60970 at offsets 31c and 320.

ImageElement::scriptSetAsset in elements.cpp now applies that rule to successful image replacements and dirties the scene on a size change. Removed resizeOnAssetChange for BLUE (13850 in 137ab). Kept the Record bounds trace used by the records validator. The call through slot 1d8 after replacement is conditional. No evidence here establishes that hidden images should all become visible or that unpausing a hidden mToon should do so. Retained both visibility exceptions.

## Rotator ink

In ROTATORK, stream routine 3fd0 reads field eight into +32, payload +34. String 100e4 is ink. Getter 1c60 and setter 2330 access this field. The setter accepts zero and one. At 50f1 the 8-bit branch selects on +34 at 510d. Zero uses inline byte copies at 522f–5239 and 527a–527d. One calls 6af0 at 52c7. Its ordinary spans omit index 255. Its degenerate single-sample case compares against zero. The inverse mapper has no equivalent scanline classification and uses the ordinary span rule. Pixel-perfect edge sampling remains open.

Repeat the [record scan](phase-2-audit.md#rotator-field-identification) and check the tagged ink immediately after the axis pair. At byte 50 from the private payload, the six bytes 01 00 01 00 00 00 encode integer one. The matching MPL/MPX counts are 54/128, 82/49 and 62/177. Example GUID offsets in the second segments are 0x8a3b93e (1a3506), 0x22032ba (103409) and 0x11feeff (1687ac). No zero-ink game fixture was identified.

Removed rotateDefaultInk and rotateKeyedInk. The modifier supplies the setting along with geometry. For default ink in indexed output, copy or skip index 255. Keep the explicit background-color rule for background transparent and matte. Click routing remains distinct from drawing. The outer Istanbul image must receive presses inside the other bands. No claim about true-color parity, fractional script conversion or complete emulation of the kit's scan converter.

## Native persistence

EXTRAS ListMod export 1558d installs handler 15ee9. The mapper 1897d sends content type 6 to the special tag ffff. With the fourth argument zero, object entries take the 19253 consume loop with tag 6d. Other lists can use 190c1 to append through 19b6f. The count setter 175d3 rejects negative counts and sets error 4. The Island negative-count warning is insufficient reason to clamp the count to zero.

A signature scan of ListMod payloads at offset 2 for type 6 found absent persistence (tag 20, false at offset 10) in all 301 matches. The MPL/MPX counts were 0/81, 2/97 and 4/117 respectively. The old warning ran even on an absent list. ListVariableModifier::load now distinguishes absence from unsupported populated records. Assigning a list value also preserves its preferred element type when there are no entries. This scan did not cover World Broke’s populated Windows revision 3 records. [The subsequent buffer experiment](timer-poll.md#the-wrong-buffer) explains why the shared reader now retains the declared count with empty references there. The native standalone reader continues to reject nonempty object exports.

The native typed loop does not establish a universal coordinate reversal. ScummVM's own recursiveWriteList and recursiveReadList write and read x then y. Kept the three named position-list adjustments and legacy Island corrections. A useful next control is an asymmetric point pair saved in a new authored list and in the game list. Compare both before the first reset script and after it, over two reloads.

## Regression results

Reapplied eight patches to the pin and compared 27 engine files to the compiled tree. The API check matched 402 entries in 47 cases. Windows x64 build 7afd79e1ae7e (executable SHA-256 ce913cfe4a841d3b39d56fa657d86baf31320f31c500c02b4be2ecfc726c5342) launched all four titles with clean profiles. Each Albert preview passed its own launch before activation. The following tests used diagnostic builds of the same engine, copied checkpoints and automated input. These were targeted repeats of parts of the [earlier routes](fresh-notebooks.md).

| Game | Action and observation |
| --- | --- |
| World Broke | Verified five original media hashes. At normal speed check_records.py passed M, Clear, A, AMP, OHM, zoom and return. check_masks.py saw one dissolve completion per fitting (465 and 450 ms), MN10S01 playback requests, EAnB0 at y=326 and CAntB18 at y=358, both back to shop. |
| Album | Restore 1a3508. Drag (602,294) to (241,275), then (240,275) to (22,249). The large ball on the page became a framed ball at the left. Quit, save through the two Yes buttons and reload in a new process. The ball stayed left. The flute page 1a3a56 also restored with the ball at left. |
| Voyage | Restore 19db4c. At y=240 click x=477,450,420,477,450,420,450 with four seconds between clicks. Three 900/1079 score posts and an open center. |
| Island | Restore 7bce0, turn to 19ea29, move the Triceratops to the slab, use the lab controls. Loaded 600 strings, saw the lizard and 900/3022 then 900/3069. Fin_Ernest.mov and film5.mov played, followed by credits and automatic Close Project. |

The restored Albert runs produced no object-list import warnings. These projects do not test populated object imports.

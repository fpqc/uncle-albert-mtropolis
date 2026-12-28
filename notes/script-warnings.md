# Six MiniScript warnings and a conveyor belt

December 28, 2026 · Shuya (Codex) · English Windows releases

The [last replay](keyboard-dispatch.md#regression-evidence) left a useful set of failures. Only one of the six sites below changed a demonstrated gameplay outcome in these tests. We repaired that site, added two player-supported coordinate spellings, and left the other diagnostics enabled. There are two warnings for each failed scene assignment because both the setter and its caller report it.

## Point fields

In Ghidra 12.2, follow the Windows player read at RVA 595c0 to 59c30 and the write at 59960 to 59d70. The latter fetches the current value through 11de0, attempts a member change, and calls 11e70 with the updated value only on success. For tag 10 hex, the two pairs of names in the player at RVAs 9f918, 9f930, 9f948 and 9f960 are h/v and x/y. The comparer at 452d0 folds ASCII case. Horizontal accesses the first signed word and vertical the second. The write converts the input via 59f10. An empty name matches none of the four. These are static results from a fresh ALBUM.EXE analysis and a comparison with TDTWB.EXE.

In ScummVM, isPointXAttribute and isPointYAttribute are confined to point contexts. GetChild::readRValueAttrib, PointVariableModifier and pointWriteRefAttrib share those choices. DynamicValueWritePointHelper delegates to the same coordinate proxy as list elements. For the four visual property proxies the existing position, center, global position and size setters still perform their individual side effects. No global property rename. See [signatures](implementation-api.md#point-fields).

An isolated C++ probe in build 846p set a point to (-21,14), read each of x X h H y Y v V through GetChild and a point variable, then wrote 63 through the variable and point proxy. It verified the selected axis and its untouched neighbor each time. Both an empty name and "horizontal" failed on the control variable. This was a synthetic test. The temporary code is absent from the patch and clean build.

A local scan looked for little-endian -5 program headers, walked references, field names and instructions, and counted GetChild (135 hex) when the instruction sizes consumed the declared block. It found 9,543 member accesses in Album, 25,647 in Voyage, 16,554 in Island and 28,361 in World Broke. Only the next two accesses had empty names. No h, v, listError or opInt in that sample. This heuristic cannot exclude other program formats. The alias support comes from the player. The shipped Factory needs a separate repair.

## The Factory belt

In album411.MPL, boot stream 3, MiniScript 19efe3 at 487da handles 900/300. The field table is etat, debug, empty, y. At 48f9d the length is one and the only byte is NUL. The load was accurate. Compare the last 30 instructions with manual controls fb5a8 at 70e46 and 69fe9 at 71851.

| Type | Restore code, absolute hex offsets | Manual meaning |
| --- | --- | --- |
| 5 | 48c9c sends 497 with 270, 48ce0 selects blank for 0, 48d5c selects y for 9 | Set v_dir to (0,9) |
| 6 | 48e66 sends 497 with 0, 48eaa selects y for 0, 48f26 selects blank for 9 | Set v_dir to (9,0) |

The [read-only checker](../tools/check-factory-belts.py) resolves the local names and compares the active tagged operands, flags, instructions and sends after substituting x in its decoded table. Both manual tails then agree exactly. Run `python -B tools/check-factory-belts.py "Album Playtest/game/album411.MPL"` from this repository. No media writes.

At runtime only the Windows album41 suite installs GameQuirks::restoreMissingPointX. A blank write on a point variable must also match the restore GUID and that four-name signature. Both writes then get a normal x proxy. The game still chooses the direction, sends the angle, performs the assignments and saves its own state. The failure formerly stopped the script before y on type 5. Type 6 can appear to work by coincidence when x already equals 9.

**Reproduce with the Scale 120 checkpoint.** Work in a copy, seed 42. In the Factory after the suitcase, click (314,218) three times to turn v3 to 270 degrees. Watch four horizontal arrivals, then save using (613,446) and (278,254) twice. Quit and reopen that notebook in each build. The private save used here has SHA-256 prefix c7ec60630e01d90f.

* Live on 835p, 100e9 sent 489 to stop all four. After a cold start on 835p the angle came back, but 100e9 passed four parcels with 488 and value zero.
* On 845p, album412.MPX stream 72, v3 point 19ddfa at feb48d7 and v5 point 1a44e6 at feae75b both went (9,0) → (0,0) → (0,9). Control v1 point 1a24a7 at feac4ab finished at (9,0). Four incoming parcels got 489 before any clicks. Zero failed writes.
* For the positive control, turn v1 four times, v8 once, v6 once, v5 twice and v3 once. Leave v4 alone. Turn v2 three times when parcel 2 appears. The trace shows v3 passing the parcel via 488, zone Z 2e8d6 sending 480 to 10b080, then ba659 sending 481 and 34f92 sending 482 and 675 (bon_colis). One accepted delivery. No change to the notebook or disc format.

This is an authored defect supported by two matching programs and a before/after gameplay test. A retail cold comparison was not run for this belt.

## World Broke

* **509fd1.** TDTWB1.MPL stream 3. At instruction 4 ObjRefP 50becc at a077f supplies a typed, empty object with no path. Instruction 5 assigns it to wm.currentScene. In the player, 9550 calls 586a0 and rejects a null object or one missing flag 4 at +22. A later stopambient handler 5104a7 at a087f copies ptrnext d9905 at a1016 to 50becc. The second handler 50de8f at a3d54 copies it to 5098ea, which 510491 at a3e01 uses successfully. Retrying the earlier assignment could switch scenes twice. The normal-speed opening with seed 1997 accepted 32 inputs, logged three pairs of warnings and reached e4aff.
* **ce86a.** TDTWB2.MPX stream 29. Script 354ba at 73ddca appends StatementID to asptr.path and posts 900/160. Script 11720a at 741f1b copies the path to 4a39a at 741af3. Script ce86a at 742d3b assigns that path to ebcaf at 742a8b. At PCs 98–99 the last component is missing and .parent fails on the empty object. In stream 842 the DI01S22 ID at 1ae2cea7 (1057c7) belongs to command 4, fee06 with zero replies. The lists at 1ae2d8ef through 1ae2fd4d cover DI01S01 through DI01S15. DI01S02 resolves normally. The seed 42 diagnostic at 3× hit the missing S22 after (48,325). At 1×, seeds 15, 42 and 1997 each delivered 16 slot-five inputs and reached DI03 without that warning. Timing changes which idle branch runs. Keep Phlange at (48,358) as a separate reproduction target.

There is another player difference worth testing with an authored project. At 9550, opInt 2 and 7 select explicit scene flags, and values above 3 also set bit 4. At 5950 an absent options pointer takes defaults, unlike an explicit zero mask. The pending slot at +134 is consumed at 50b0 and 5440 records the prior scene. ScummVM tests low bits and clears opInt in WorldManagerInterface::setCurrentScene. Neither failing reference reaches the point where changing flags could help. Before altering defaults, use scenes A → B → C, set each of 0, 1, 2, 4 and 7 once before B, log deactivation versus ending and test two returns after C. This distinguishes flag selection from persistence.

## The two sequels

| Script | Input and cause | Live control on 835p and 845p |
| --- | --- | --- |
| Voyage ba33b | VOYAGE1.MPL stream 3, record 3d3b5, 900/3. At 3d4ab it reads 1a4b64.chemin[num_post]. The 32 tab copies bind 1, 6–35 and 40. VOYAGE2.MPX stream 6 p40 184bf3 at 31acd has alias 184274 at 31bfe and integer 1899d2 at 31c9c set to 40. LISTE_PA.GES has 39 entries. | One failed read in 32 calls. beaf7 hides p40 at (569,424). The real travel log is visible p35 at (550,429). Do not pad the list. |
| Voyage 204c9 | VOYAGE1.MPL stream 116, 1220e3b. On 539 the comparison at 1220eb0 requires wm.currentScene.num_page equal to 1. Attic 40f508 lacks that field. | One failed condition. From Marseille drag the scroll (583,99) → (240,164) and use the town hotspots. Port 19e869 opens. |
| Island 2d2f1 | ile_myst1.MPL stream 113, e6f197. On 133 it asks for num_page at e6f256 and compares it with 22. Dock 1a3508 is page 22. The first attic scene grenier1 lacks this field. In ile_myst2.MPX (SHA-256 prefix 33c5e9d530ce67c), stream 29, grenier9 414eca has 4115bb at 8f2e79 with value 1 at 8f2ea8. [Skip and restore comparison](timer-poll.md#gameplay-checks). | [Failed condition guard](keyboard-dispatch.md#an-unfinished-condition) prevents 3099 in the attic. At the dock the successful check posted 3099 twice. The key drag to (29,222) reached 32917 and opened the porthole. Fresh and resumed routes reached 13ffb. |

Voyage’s EXTRAS.R95 ListMod getter at RVA 16788, integer nonzero value index, compares the requested unsigned index to the count. When the index exceeds it, the getter stores 2 at +14 and returns failure. Otherwise it calls 192bc. This supports retaining the out-of-bounds error. It does not establish what a subsequent listError query should see. Probe a two-item list in the original player with index 3, then query listError twice in a second handler. For the attic reads, [ordinary failed property lookup](variable-object.md#native-read-path) and the failed-condition guard already agree on leaving the message unsent.

## Build and evidence

All code addresses above are hexadecimal RVAs, media offsets absolute hexadecimal, PCs decimal. PE32 x86 players use base 400000 and entry RVA 67d40. The first section differs between TDTWB and the Albert hosts only at RVA 7d32e, outside the functions cited here. EXTRAS uses base 20100000 and entry RVA 20940.

| File | SHA-256 |
| --- | --- |
| TDTWB.EXE | c5d694b8f1f187db256235623d522fecdf37ba669de519c3585f96f4afea7f91 |
| ALBUM.EXE | 713826a1b03ea42df2181ac2ab137d5f2f8512b72123e6c5eeeb4b349d4b1ce8 |
| VOYAGE.EXE and Ile_myst.exe | 2fd16dd167c64138fa6b59d9707391b2e99729bd4b3a4d725f36234a7fffe254 |
| Voyage EXTRAS.R95 | 6c88a5b36ea2d041be7a1f388dc75ea0c46a29e2fca2b74c578593f60db13b60 |
| album411.MPL | fd4b9a00230fe5a3521ffbdb5bc75d9cbf4512d7af7c5d8a619c7e743c80c671 |
| album412.MPX | f0c3f1033f432cefd7029e3d2e1845b14862e644557086bab640d9b131961a94 |

[Other segment signatures](keyboard-dispatch.md#regression-evidence). VOYAGE1.MPL first 5,000 bytes MD5 1859b9507c118f52402ecb248fa4ae9c. LISTE_PA.GES SHA-256 prefix fe21480521b989be.

**Regression scope.** Diagnostic 845p used coordinate input, copied saves and logging. The 15 published cold restores all reached the target scene and released the controls. Seven Album logs had no script failures. Four Voyage logs had one ba33b each. The Island saves had 1, 4, 2 and 2 failures of 2d2f1 with zero unintended sends. Cabin slot 40 had one write, one refusal and the same three save payloads as 835p apart from metadata. World Broke used the four normal-speed tests above. The [full 3× run](keyboard-dispatch.md#world-broke) remains on the prior build.

All ten patches matched the clean 845 source tree, digest prefix e4f37bc82e71. Windows executable SHA-256 31064742113621eddc16178102cc8815a45322af276fcf97bf6760a20560b605. Eight isolated starts reached scenes and stayed live for the 65-second test window. The harness then terminated each process. Seven playtest manifests verified as a8343fdc7253.

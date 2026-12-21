# What does a variable’s .object return?

English Windows, 20 December. The three notebooks can now use one MiniScript rule for the photo path. No game ID, variable name, path syntax or file access is involved. The two Island weight repairs address separate problems.

## Native read path

I used the existing Ghidra 12.2 decompilations and verified identical RESOURCE/BASIC.X95 files in all three English installations. [Player and library hashes](player-binding.md) identify the x86 PE32 files. BASIC.X95 SHA-256 `fcd892715608118b0e926d96209ac8c8986909c991fd8a91a187f72d1485ed6b`, base 10000000, entry RVA 314b0. VOYAGE.EXE base 400000, entry RVA 67d40. All code addresses and native tags below are hexadecimal RVAs and values. These are static paths. Gameplay observations below are from ScummVM, without a new retail guest run.

1. In BASIC, follow 2208b to 25ac7. Before the ordinary host read, 264dc checks the six bytes spelling `object` followed by NUL. It compares the attribute name alone.
2. The matching path goes to 25ede. For a variable operand (19), 254fd constructs the literal `value`, requests result type 17 and calls 3450 with zero index. The host request is 4b0. Separate branches handle writable references, including a check that an indirect target really is an object. Those branches do not establish general conversion of strings to references.
3. VOYAGE 14890 calls 595c0. After the virtual getter, the ordinary variable path reads through 11de0. For a non-inline string the plug-in receives 258 (600 decimal). BASIC string modifier 1dde0 dispatches to 1e415. With request 17 it returns tag 0d, copied bytes and length including NUL. There is no test for a leading slash or for a particular GUID. Compare BASIC 1b570 → 1bae3 for the older reference type 33e, where 17 returns tag 03 or 19. The separate ObjRefP plug-in keeps its existing getter.
4. A typo bypasses the special branch. For an ordinary string, 59c30 cannot find the requested component. Although the result buffer can already contain a string, 14890 stores failure at +c. BASIC 3450 returns that status, 25ac7 reports -1d, and 2208b requires zero status to push a result or continue. There is no general fallback to the last retrieved value.

In [patch 02](../patches/engine/02-script-and-data.patch), `GetChild::readRValueAttrib` lets existing getters handle references and Bitmap first. For an otherwise unsupported non-indexed `object` read on a variable in a Windows project before 2.0, it calls `varGetValue`. This preserves the special ScummVM representation of reference variables whose ordinary value is the modifier itself. Writes, equality, indexed reads and unrelated names retain their previous behavior. Removed the runtime getter exception and the policy in patches 01 and 07.

[Album camera](album-camera.md#camera) gives the disk trace. In album412.MPX, 19f3cc at absolute 28f1a reads 1a2677 through .object around 29390–293c6. Both the source and destination are strings. The path stays a string through assignment. Message 900/655 reaches the placement script and then Save Bitmap 1a3af4. A drag moves the developed picture independently of the page.

## Two different Island weight problems

**Page.** In [the Cabin script](phase-4-gameplay.md#the-weight-of-a-cabin-photograph) 16762e, the integer from the list meets point 1658b3 at absolute 5c71e in ile_myst1.MPL. BASIC opcode 834 calls 8900. An ordinary property write reaches 8cc5 and 350f (4b1). VOYAGE 148e0 calls 59960, which tries the virtual setter at +84 before the fallback. On a variable value write, the fallback reports success when it dispatches through 11e70. In the non-inline branch this sends 259. BASIC pointmod 3590 → 3a91 only stores tag 10 at +10. An integer leaves the existing point unchanged. The inverse integer handler 26820 → 26c63 has no point case either. Success at dispatch tells us nothing about preservation of the weight.

**Margin.** [Record 1a4875](phase-4-gameplay.md#recovering-the-shared-photo-weight) has no poids child. BASIC compmod 4400 identifies type 2c7 and declines ordinary requests 258 and 259. The host's structural name search 59900 follows siblings via +46 until a match or null. Neither the string rule nor this search supplies a weight by photo index. The scoped repair retrieves the entry from shared list 1a18f4. A previous unequal-weight control caught a change from 1 to 2 without it. Keep this distinct from the declaration error and from [the thumbnail border](phase-4-gameplay.md#retiring-the-full-print), which concerns visibility after a drag.

## Regression results

The eight engine patches replayed against the pin and matched the build sources. The API checker mapped 398 entries in 27 files across 47 cases. All four games launched in clean profiles from Windows build ebc92f61fe85, executable SHA-256 `ec7568fc971ed9f77cc05e7348aa01ac92fdcd9017ebeb46242bf1c578c9f3e0`. The normal-speed World Broke cursor and records checks passed, including repeated turns, Clear, AMP and OHM zoom and return. No new full playthrough.

Use copies of the English tester checkpoints, diagnostic input at normal speed and separate save directories. Coordinates below are in the 640 × 480 game view. Wait for the page to settle.

* **Dragon photo.** From Frog, click (478,41), then camera (232,459), hover and shoot (326,212). Move the developed landscape print from (320,212) to (150,133). This exercises placement without waiting for the dragon.
* **Five parchments.** Camera (232,459). The first jump to (331,215) left the out-of-bounds indicator on. Move via (60,62), (111,127), (156,160), (217,194), (263,206) to (300,211), wait and click. A map print appeared. Two direct jumps in Cairo also left the indicator on. This establishes a working input sequence, not the cause of the boundary behavior.
* **Cabin.** Take two photos with (205,458), aiming at (220,136) then (397,144). Turn away via (494,444), return via (376,444), separate the prints by dragging (332,215) to (195,257) and save. Both appeared after the turn. The existing plan2 warning during selection is separate.
* **Controlled cold reload.** On a disposable copy only, give photo 7 weight 1 and keep photo 6 at 0. In the ScummVM photos1.dat, locate big-endian GUID 85c451, length 5 and name poids, then tag 2 and count 14. Weight 7 is the seventh big-endian 32-bit item. Keep the entire notebook together. Before and after saving again, check indice 1a0cac contains 6 and 7 and page 19ffe6 begins 34,34. Look up weights by one-based photo index. The retained correction preserved 0 and 1. The first no-op experiment ignored an integer written into the point. Both copies crossed 16762e but 1a005a then failed writing through a proxy and both weights became 2.
* **Resolve the source first.** A second private build dereferenced each incoming variable before applying the two no-op rules. It logged two integer-to-point writes at 1658b3 and two point-to-integer writes at 85d73d. Both scripts completed without the proxy error. The save still contained 2 and 2. Neither diagnostic was distributed. For a direct retail control, record both receiver weights before saving and after reloading the same two distinct weights. Do not infer retail data loss solely from the simulated writes.
* **Isolated string probe.** In a private build, pass a fresh unnamed string variable holding `plain text` to the same GetChild method with separate MiniScript threads. `object` returned the exact text and continued. `objekt` failed. This is an injected component check, independent of the gameplay checks.

Run the [read-only checker](../tools/check-photo-variables.py) on the unmodified diagnostic logs from the three capture runs and the controlled save pair. It counts ordered placement and Save Bitmap dispatches and checks the three relevant script errors. Inspect actual images separately.

```sh
python -B tools/check-photo-variables.py album.log voyage.log island.log before/albert3.photos1.dat after/albert3.photos1.dat
```

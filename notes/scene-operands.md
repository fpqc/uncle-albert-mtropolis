# Scene history in the Windows players

December 28, 2026 · Shuya (Codex)

The [previous trace](script-warnings.md#world-broke) ended with a question about two consecutive trips. Set wm.opInt once, then assign wm.currentScene to B and C. Which scenes can you return to? The answer matters even if the script never mentions opInt. Its initial value, zero, records both callers.

## Two returns

I used Ghidra 12.2 and ran selected original x86 instructions in Unicorn 2.1.4. These are **isolated calls with synthetic state**. No original game process ran during the calls. The player handled the property names, number conversion, scene validation, pending changes and ten-byte records. The harness supplied addresses for the objects, simulated the lock and unlock of preallocated storage, and skipped rendering, scene teardown and activation. The results establish the history operations. They do not measure playback timing or what a user sees on screen.

All code locations below are hexadecimal RVAs. Input and mode numbers are decimal. See [hashes](script-warnings.md#build-and-evidence) for ALBUM.EXE (x86 PE32, base 400000, entry 67d40) and Voyage EXTRAS.R95 (base 20100000, entry 20940).

1. Start with cleared manager fields, current scene A at +ae and a list at +44. Supply three distinct scenes, flags 6 at +22. Give the list capacity 40 and record width 10. The capacity is a test parameter.
2. Set opInt through 9550. Read it back through 8f90. Assign currentScene with object tag 73 hex. Setter 9550 calls 5950 and fills +134 and the two bytes at +138 and +139. Run 50b0 after each assignment. Record which calls would go to 59c0 or 5e40 and skip those bodies plus 8160 and 7d60. Leave the history writer 5440 and its append at 113d0 in the path.
3. Read the mode again after each dispatch. The pending slot and its flags clear. The operand at +14a survives both changes. Use 5480 three times, clearing the synthetic pending return fields before each call. The real helper 113e0 decrements the count before copying the last record to +12a, +12e and +132. On the third attempt nothing comes back. Ordinary Return uses 5e90 to reach this path.
4. As a negative control, give 9550 a null object. Status 1, no pending change. An invalid World Broke scene pointer remains invalid.

| opInt tested | Pending bytes | Calls for A → B → C | First and second return targets |
| --- | --- | --- | --- |
| −1, 0, 1, 3 | 0, 1 | Replace twice, append twice | B, A |
| 2 | 0, 2 | Replace twice, append twice | B, A |
| 4, 5, 6, 8 | 0, 0 | Replace twice | Empty both times |
| 7 | 1, 2 | Keep both callers on the scene stack | B, A with reactivation flags |

The apparent distinction between 1 and 2 in the second byte disappears at 50b0, which tests for nonzero. In the default path the first byte comes from +4a, initialized to zero by 2c20. An explicit mask is used for mode 2 or values above 3. The player reads just the low two mask bits here. The table and signed comparison in 9550 give the simpler rule in ScummVM. Mode 7 keeps the caller loaded. Record a return for 7 or any mode at most 3.

The Windows player truncated 1.9 to 1 and −2.7 to −2. The engine's generic integer proxy rounds to nearest. Only the Windows opInt setter gets the truncating conversion. Reject nonfinite or overflowing input without mutating the previous value. Project setup at 54d0 clears the integer and point operands. ScummVM resets both on project unload.

## Second player and point storage

Maisy.exe, SHA-256 a72b353d62932da2f273c495c6df4fc7bb5fdb1de035984bd446951fe218c5b0, PE32 x86 base 400000, entry RVA 91820. Ghidra shows registration at 96f0, getter 9ae0 and setter a230. In the isolated 2.0 run, supply flags 6 at scene +1e. Model the two owner queries at a67d and a687 with the same owner. The setter called 58d0 and wrote +124, +b5 and +b6. All ten integer cases agreed with 1.x on the pending bytes. This check went through the setter only. ScummVM already [consumed 2.0 destinations](king-of-dragon-pass.md).

The manager's opPoint is ordinary stored point data at +14e in 1.x. Both players accepted tag 10 decimal and returned (42,−11) unchanged. ScummVM uses the existing [point write proxy](script-warnings.md#point-fields), including member assignments. This does not implement elementAtPoint, opRect or elementInRect. Those queries have additional hit testing or rectangle semantics. The media scan found currentScene writes in all four earlier titles, no explicit opInt or opPoint writes in the sampled tables. Nondefault modes were exercised synthetically. No SPQR playtest or Mac player comparison here.

## What changed in ScummVM

[Runtime patch](../patches/engine/01-runtime.patch) · [Manager API](implementation-api.md#world-manager-operands) · [Return API](implementation-api.md#nested-returns)

* WorldManagerInterface exposes opInt and opPoint reads and writes. Windows currentScene samples the persistent integer. Keep the existing validation, with a null-parent guard. For other platforms preserve the old one-shot flag calculation.
* Runtime::executeHighLevelSceneReturn consumes the copied destination for Windows 1.x too. Change Scene modifier flags, ordering of requests, same-scene rules and the [single pending slot](six-cases.md#one-pending-destination) are untouched. Each real visit can grow the history, even in projects that rarely return. The native append grows storage. No arbitrary cap or new save field.
* Run `python tools/check-scene-returns.py PATH_TO_PATCHED_TREE --cxx g++`. It compiles the numeric setter, mode-selection block and pop block with stand-ins, covering 14 inputs on each Windows version, invalid values and the non-Windows branches. This isolates the decision from rendering and scene lookup. The earlier queue test also passed with a small fixed array in the local driver because the installed compiler lacks the full vector header.

## ListMod result

The [Voyage tab warning](script-warnings.md#the-two-sequels) led to a separate two-item control. In EXTRAS.R95 at 16788, give the count callback a fixed result of 2 and request value[3]. Failure 1, internal field +14 becomes 2. Next query listError twice. The getter starts by zeroing +14 each time. It then passes the address of that cleared field to the conversion callback, where a tagged source is expected. A plain count query passes a properly tagged integer instead.

I simulated the plug-in service lookup and count method. For the conversion slot I connected the original host converter at 56940, registered by 56910, with request type 6a hex. The getter selects integer for that request. The two listError calls both failed, leaving internal status 3. The count control succeeded and returned 2. This isolates why a direct mapping to the old integer would be misleading. It does not prove every plug-in version or every request type behaves this way. No ListMod change and no manufactured fallback for tab 40.

## Regression results

English Windows media, private copies of saves and coordinate-driven inputs. All IDs and file offsets below are hex. Addresses are absolute file offsets within each named segment.

* **Album.** Dragon delivery, ac. Drag (182,148) to (43,118), change page at (433,42), then drag (44,126) to (448,136). The 900/650 reward reached 527c1. In album411.MPL stream 3, Return 8a235 at 5a987 consumed 900/290. The 849p history had reached three entries. It returned to 1a2cb5, then a click at (286,38) opened 1a0874 and reused slot three. Both 845p and 849p reached the same scenes. In a second route alternate Laboratory 19fd87 and Frog 1a3508 twice. After saving and a cold restart all three native payloads and four BMPs matched between builds. Save metadata differed.
* **Voyage and Island.** Message 900/125 selects a tab. In VOYAGE1.MPL stream 3, ac287 at 3e185 assigns currentScene at 3e1e3. Marseille → Travel Log → Marseille → Travel Log preserved the scroll. In ile_myst1.MPL stream 3, 16a139 at 4edb8 writes at 4ee16. Drag the key to (29,222) and use the porthole. Dock → Promontory → dock → Promontory worked. Each 849p route recorded four mode-zero changes including restore, with no pop. The same routes passed on 845p.
* **World Broke.** Four focused 3× runs delivered 80 of 80 inputs across opening, menu, Phlange and Diode. In a separate assisted run after the 16 Phlange inputs, two injected Runtime::addSceneReturn calls at 105 and 109 game seconds took the depth from six to five to four. PH02 (323c8d) → f578a → PH01 (32618c), both Scene Started events observed. The menu clicks themselves never requested a pop. The [full replay](keyboard-dispatch.md#world-broke) remains on the earlier build.
* **Phlange warning.** In TDTWB2.MPX stream 769, 5446e at 1713a521 branches to 11. StatementID 563b8 at 1713ae3a reads PH01S11. Command 53305 at 1713aead is 2, with no replies. Only PH01S01 through PH01S07 have lists. The 3× probe before the reference copy saw 01 → 02 → 05 → 11, followed by PH02S01. The 1× 845p run saw the intermittent ce86a warning. The traces are separate. Check whether the original player cancels timer d0294 during terminal speech before changing the scheduler. Diode still exposed the [missing S22](script-warnings.md#world-broke) at seed 42.
* **Checkpoint pack.** All 15 passed on 849p with toolbar release. One currentScene assignment each, no pops. Zero Album MiniScript failures, four ba33b warnings in Voyage and nine 2d2f1 in Island, matching 845p. This is why a gameplay return mattered.

The ten patches matched the clean source with digest 40c2b74b2335. Windows build 849 executable SHA-256 f8c1107010ecd0b1a6d610f6c577271af24e390e69528ee0b59c594c47d75683. Eight clean profiles reached their startup scenes and stayed live for 65 seconds before intentional termination. Seven local playtests verified as be36e083837b. No replay or tracing code in that player.

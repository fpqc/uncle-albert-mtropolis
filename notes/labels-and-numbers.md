# Testing labels and numbers in the Windows players

[Project files and run instructions](../fixtures/cel-events/README.md) · [Earlier controls](authoring-fixtures.md) · [API inventory](implementation-api.md)

These are short, assisted comparisons. The editor generated the source projects and Windows exports on Mac OS 9.2.1. The Windows reference runs used the matching kit player in PCem on Windows 95 at 640 × 480 × 8. All offsets below are hexadecimal, absolute within the named segment for data and RVAs for x86 code. The [kit player hashes](authoring-fixtures.md#player-comparison) still apply.

## One picture out of two

In editor 1.1 start with PairLog. A Scene Started script on the animation appends R to Readout and selects `2 thru 2` as its range. Both cel listeners use the same integer Tick and stop writing after eight entries. This bounds the readout even in a runaway loop.

SpanCap1.MPL SHA-256 `6c701119cd9b0011bbb11f8a60359a828b246a023959e92995bdbdff38231bbe`, stream 4. Two numeric literals followed by range creation at 0xd73 select only the blue diamond. Span a6ff at 0xc52 runs on 101 before First c35f at 0x873 on 804. Both Windows 95 and 908p displayed the diamond and RF. Neither added L. The Mac preview began with Log, but the Windows segment has an empty text asset 3 at 0xf0d (revision 3, length 100, text size at +84 decimal is zero). This is a valid empty string. It differs from the [deleted asset control](authoring-fixtures.md#the-broken-second-picture).

## A real label with no marker

In English Windows Fairy Tale, FT_1.MPL SHA-256 prefix `5c04f6b896d6274e`, boot stream 3 at 0x8af, the project recognizes Enabled at 0x51e01, ID 102 decimal at 0x51df5. The label is valid in group 3. In FT_2.MPX prefix `e7aa2d5a59d6a040`, stream 21 at 0x1654f3d, buttons 36fd9, 37903 and 38f74 occur at 0x1659071, 0x165932f and 0x16595ed. Each has seven cels. The markers starting at 0x16671cc, 0x1667423 and 0x166767a are **enable** 0–0, over 1–3 and down 4–6, zero based.

Ghidra 12.2, x86 ALBUM.EXE SHA-256 `713826a1b03ea42df2181ac2ab137d5f2f8512b72123e6c5eeeb4b349d4b1ce8`. The compared code span in FAIRIES.EXE SHA-256 `a3909edb9aa42840faaa4402fbc0f2bc1baef9f45f07fbc95da9ab01de6731af` differs at just RVA 0x7d32e, outside these routines. Span starts at raw 0x400, length 0x86800. Verify against the actual Fairy Tale binary before using any other offsets.

* The assignment helper 0x59960 tries +0x84 (0x27600). Interval conversion at 0x58810 handles ordinary points and integer ranges. If that fails, the built-in attribute table at 0x9de70 maps range to 5. Dispatch continues via +0x70 to 0x5e710.
* A type 0x1d label in group 3 goes to 0x38940. This searches exact IDs in twelve-byte rows. On a hit, +0x420 receives the two zero-based endpoints. On a miss the handler returns true without setting a range. The numeric setter alone gives the wrong answer to this question.
* Isolated x86 control in FAIRIES.EXE, with synthetic objects. Rebuilt the 21-entry dispatch table with 0x598b0 and 0x5a640, supplied a resident three-row array, stubbed asset access at 0xd3d0 and recorded calls to 0x5df20. Using stand-in IDs 101, 103 and 104 around the absent 102 produced (0,0), no call, (1,3), (4,6). All four returned true. The synthetic controls test a single function path. The Painting observations below come from ScummVM.
* Windows 2.0 setter 0x1a610 also discards the failed group-3 result from 0x19800. The [scalar path](idle-and-owners.md) is separate. In `MToonElement::scriptSetRangeTyped`, after checking the real marker and any exact scoped correction, a known group-3 label missing on that asset now succeeds on Windows. No draw, rewind or clock change. Unknown project labels, other groups and missing metadata still fail. The [compiled control](../tools/check-media-restart.py) checks the distinction on both versions and a non-Windows platform.

### Why the button correction stays

Inspect the literals in FT_1.MPL at 0x29527 (39a95, Parent Enabled), 0x2933e (3abe5, Mouse Outside) and 0x28f19 (36ead, Mouse Up Inside). On hover 3cbe3 sets 2 thru 4, loops and plays. Mouse Outside attempts Enabled, then pauses. Leaving the old range in place can freeze the hover picture. A click hides this problem because 38214 explicitly resets range and cel on Mouse Up.

In the ScummVM 906p Painting restore, seed 42, move to (32,90), (46,158) and (44,245), leaving each button before the next. The Fairy, Frame and Print rectangles changed by 2,503, 2,253 and 1,969 pixels on hover and returned exactly to baseline after leaving. The static path and event order identify the intermediate range. The pictures establish the outcome. Keep these three corrections and the two host spelling fixes. No evidence supports fuzzy matching in other titles.

## Integer and floating results

Two projects from CelOnce use the same field. The final X comes from the second listener. It distinguishes completed updates from a blank or aborted First handler. In each file stream 4 contains 77d9 at 0x2c3a and 8924 at the offsets below. All numeric literals here have tag 0x15.

| Windows file, SHA-256 prefix | First sets text then appends the space-separated expressions | Last record | Mac preview, Windows 95 and patched ScummVM |
|---|---|---|---|
| Nums20.mfw `ba4dac549cd1aa39` | 0, 1.0, 2 − 1, 8 / 2 | 0x2f12 | `0.0 1.0 1.0 4.0X` |
| Ints20.mfw `6e54ce22932c4efa` | Assign 3 to Integer Variable A. Use A + A, A − 1, A / A, A | 0x2fc8 | `6 2.0 1.0 3X` |

The stored type matters even for a whole number. A literal 1 is a double here. A is an integer by the time the expression reads it. The mTropolis 2.0 Reference describes automatic conversion in §14.7 and integer addition in §14.15. The following measurements extend the latter to other operations.

Ghidra 12.2, x86 `BASIC.X32` SHA-256 `d52dda21c41daaf84828d7dc32c95da7ec6a783e2be2c53fdcc2916f9108e5f9`. The kit, Maisy and Dragon Pass have identical files. Follow the opcode dispatch at 0x19ea0, table 0x1abfc starting with 0xca. For isolated execution call the routine with context, result, left and right pointers. Use a 16-bit tag followed immediately by a signed 32-bit integer (1) or double (0x15). Reset the input records before every call because coercion mutates operands. Check the low 16 bits of the status.

| Opcode | RVA | Windows 2.0 observation |
|---|---|---|
| c9, ca, cb | 1ae80, 1b010, 1b1a0 | 105 and 55 as integers give integer 160, 50 and 5775. With either input floating the same results carry the double tag. |
| cc | 1b210 | The quotient is a double even with integer inputs. |
| d9, da | 1b340, 1b270 | Integer −105 and 55 give −1 and −50. Division truncates toward zero. The integer remainder keeps the dividend’s sign. Zero divisors report errors. |

`BinaryArithInstruction::execute` and `tryIntegerOp` in miniscript.cpp and miniscript.h now keep these integer cases on Windows 2.0. Addition, subtraction and multiplication use unsigned intermediates to reproduce 32-bit wrap without signed overflow. For instance 2147483647 × 3 gave 2147483645. Signed division and remainder widen before operating to avoid a host trap. The [test harness](../tools/check-script-arithmetic.py) compiles the real instruction bodies. Mixed div and modulo, point math, explicit num2str and older players retain their prior paths. Exact floating div/mod behavior remains a separate question.

In [the 2.0 player](authoring-fixtures.md#what-changed), append 0x49bb0 and replacement 0x49b00 both call 0x12150. The first uses the current length as both endpoints, the second replaces from zero. The converter at 0x57fe0 delegates scalar formatting to 0x56560, also used for marker names. Integer formatting uses 0x3bac0. Double formatting at 0x3bb70 uses %lg and appends .0 if no decimal point occurs. Boolean probes yielded lowercase true and false. `formatWindowsScalar` in elements.cpp now serves both text writes and marker lookup. This does not establish a rule for all implicit script conversions.

**Dragon Pass check.** English Windows KODP5182.mxx SHA-256 `a95c863d302a1298df16d3c09e66e557131d1dc3b8dd2ccd2028045ebbda4dbf`. Food has four narrow Max labels. Parent Enabled runs 72da43 @1403ea7, 729b76 @1405f84, 72ff26 @1408988 and 72a5ee @140af50. Food (190,87) then Slaughter (51,324), seed 42, Sea 1330. All four still read 160, 169, 85 and 65 on 907p (integer operations) and 908p (also scalar formatting). Slaughter showed 0 then 120. Confirming gave 687 cattle and 527 food. Frames 6–9 matched 883 pixel for pixel. No Dragon Pass-specific formatting rule.

## Game mode

The First script on Solo11 in both versions is

```text
set scene.Readout.text to "BEFORE"
set wm.gameMode to true
set scene.Readout.text to "AFTER"
if wm.gameMode then
  set scene.Readout.text to "TRUE"
else
  set scene.Readout.text to "FALSE"
end if
```

Use only the Windows exports. Do not preview this script under classic Mac OS. The 1.1 Reference §15.284 warns about Finder and file access. The corresponding editor documents stay private. These results apply to Windows.

* **1.1** ModeFix1.MPL `f390bc7e6a4b3809`, stream 4, c35f @85b. The original kit displayed BEFORE. Changing the Boolean at 0x904 to zero in a temporary copy also gave BEFORE. Replacing only the setter instructions at [0x8de,0x938) with a second text assignment of the same total length gave FALSE. This isolates a failed write from a false read. Discard the older Mode111 export with its stale text reference.
* **2.0** Mode20.mfw `d91bc4d4f2c3019c`, same stream, 77d9 @2c3b. Last 8924 appends 7, 1.5, true and X. The four pushes begin at 0x2e84, 0x2ede, 0x2f38 and 0x2f92. Windows 95 displayed `FALSE7.01.5trueX`. ScummVM 906p reported TRUE, lost the .0 and stopped at the Boolean append. 908p and 909p matched the Windows text.
* [Earlier native probes](idle-and-owners.md#authoring-controls) at 0x8f90 and 0x9550 in Album identified the false getter and status 1 on either Boolean write. The same 2.0 comparison in Maisy at 0x9ae0 and 0xa230 accepted both writes. `WorldManagerInterface::readAttribute` now returns false on Windows. `writeRefAttribute` fails the 1.x script and retains the Boolean write path on 2.0. On 909p both 1.1 write tests printed BEFORE, issued one warning and kept running. The read-only control printed FALSE.
* The three English Alberts contain this write in Project Started script 19ea13, stream 6. Segment 2 files album412.MPX `f0c3f1033f432cef` @21cc, VOYAGE2.MPX `442db6cf31e568c9` @2197 and ile_myst2.MPX `33c5e9d530ce67c8` @22b3. None of the startup samples consumed the script. Project Started was sent to the project before the shared scene loaded. No gameplay fix is claimed from finding this operand on disk.

### The system spelling

In isolated copies of our two exports, replace the attribute table entry wm (length 3 including NUL) with system (length 7). Shorten BEFORE to BE, reduce the string instruction and bytecode lengths by four and retain the same instruction count and record size. The bytecode starts at 0x8ab and 0x2c8e respectively, with the length 16 bytes before it. For read-only comparisons substitute a 45-character text assignment padded with spaces for the five setter instructions. These are binary controls derived from our own exports. No game files were modified.

| Probe | Windows 95 | 909p | 910p |
|---|---|---|---|
| 1.1 write then read | BE | AFTER | BE |
| 1.1 read only | FALSE | AFTER | FALSE |
| 2.0 write then read | FALSE7.01.5trueX | AFTER7.01.5trueX | FALSE7.01.5trueX |
| 2.0 read only | FALSE7.01.5trueX | AFTER7.01.5trueX | FALSE7.01.5trueX |

In 909p system accepted both writes but failed the reads. In 910 the Windows `SystemInterface` delegates this one attribute to the world manager. The evidence covers the exported operand. It does not imply general equivalence of the two interfaces.

## Empty and styled text

Empty20.mfw, SHA-256 prefix `7c7c0eb7342b82b5`, stream 4. First 77d9 at 0x2c3b clears the field and appends A, Boolean false and B. Last 8924 at 0x2d8c appends L. The Text Style modifier 4d12 at 0x2e62 applies on Parent Enabled (2001), flags 1. Mac preview used Geneva 12 bold. Windows export selected Arial 12 bold. All three players showed `AfalseBL`. The original Windows output was visibly bold. ScummVM reported a missing Arial face and used its smaller GUI fallback. In `TextLabelElement::layoutText`, the named-font fallback does not synthesize bold. This remains a rendering difference. The test measures whole-field style and says nothing about extending mixed formatting spans.

## Regression checks

These are targeted checks with isolated profiles, muted audio and assisted input. No full campaign replay in this pass.

- The 908p diagnostic includes the arithmetic, formatting, label and getter changes. All 15 Albert cold restores reached their target and passed the page release checks. Warning groups stayed unchanged. Fourteen matched the prior Last Cel listener counts exactly. In Island Cabin a five-second sample caught one end_anim 7e2e5 instead of two. A ten-second sample on 910p caught six. The loop was active. Do not treat a timed count as a fixed cadence.
- Also on 908p, all 16 Fairy Tale Painting captures matched 906p. World Broke at normal speed passed Red Door (21 inputs) and Hall (19 inputs). All 26 selected door events and both Eyes3 handlers matched 905p. Maisy Train level 1 on seed 42 completed all five animals and returned to the foyer, with 14 Last notifications at 1197b1. See also the Dragon Pass Food comparison above.
- 909p adds the rejected 1.x world manager write. Asteroids, Cairo and Gallery C passed again. 910p adds the corresponding Windows system path. The final player passed the system variants and the extended Cabin check. All nine C++ controls and all 18 [standalone playback checks](../fixtures/cel-events/README.md) passed. The playback runner checks consumed messages and script diagnostics. The captured readouts were checked separately.
- The clean Windows 910 executable, SHA-256 `b5eaa1d0500b2923775f132a6dfa204591d64a74fdca4fe7733d6f3728057ec7`, passed eight clean profile launches. Seven local previews refreshed. The ten patches reproduce 40 engine files at digest `1b436bf895bb79596441bddf6944915c1b24ee23d2b80d1721b3ff306860a202`. No detector changes and no added or retired game policies.

# What Set reads and how div rounds

[Projects and run instructions](../fixtures/cel-events/README.md) · [Destination tests](set-and-masks.md) · [Engine API](implementation-api.md)

December 29, 2026 · Shuya (Codex)

The Mac projects were authored under Mac OS 9.2.1 in QEMU. Windows observations used assisted launches of the corresponding kit player in PCem, Windows 95, 640 × 480 at 256 colors. [Kit players and hashes](authoring-fixtures.md#player-comparison). Code offsets are x86 RVAs. All data offsets are hexadecimal from the start of the named Windows segment. Event numbers are decimal.

## Two assignments

Open Feed11 in 1.1 or Feed20 in 2.0. On First Cel (804/0), the five listeners on Solo11 act in this order.

1. Before c35f resets Feed to false, Seen to true and the field to A.
2. Set 692b copies Feed into Seen.
3. After 6f1a appends TB or FB according to Seen, then makes Feed true.
4. Set 8b5e copies Feed into Seen again.
5. Final 9cdd appends TC or FC according to Seen.

Both Mac previews and both original Windows players displayed **AFBTC**. The 2.0 project can repeat. Each round rewrites the field, so the text stays bounded. The controls use the same two names and distinct Set instances. Changing Feed tests a fresh read. The test does not establish the lifetime of an object reference.

| Scene stream 4 | First and second Set | Source names | Source tags | SHA-256 |
|---|---|---|---|---|
| Feed111.MPL | 9e4, cb7 | a74, d47 | a0e, ce1 | d78522a410117b44b9985936163b9f80a94466d486a483160d511fee0d76416c |
| Feed20.mfw | 2de1, 30d1 | 2e82, 3172 | 2e1c, 310c | 9eea3e2ba59a35685fb53bd792f97047069107e6321cab97f0eec5ff1d838cd6 |

The target tag is 46 **decimal** bytes after the source tag. For either 1c variable record, read the little-endian ID six bytes after the tag. Feed is 7a59 and Seen is 819d. The scripts reference the same variables independently. Vary only these two Sets in disposable copies. The Windows player readouts below came from unguarded copies.

| Test | Change | Windows 1.1 and 2.0 | 915p |
|---|---|---|---|
| Original | None | AFBTC | AFBTC |
| Wrong IDs | First source c35f, second zero. Retain Feed twice. | AFBTC | AFBTC |
| Missing name | First source Lost. Retain 7a59. | ATBTC | ATBTC |
| Relay false | First target and second source become 1b, incoming data. | ATBFC | ATBFC |
| Relay true | Same relay, first source becomes Boolean 1a with value 1. | ATBTC | ATBTC |

The old player 913p already passed the originals. It followed the wrong IDs and ignored Lost. With both changed IDs, 1.1 displayed ATBTC. The repeating 2.0 control showed A in the sampled frame. The old player drew after each failed Set during a single pass. With Lost it displayed AFBTC. ScummVM's DynamicValue::convertToType already reads the contents of an object when converting a variable into a scalar. Merely adding a dereference would have missed the binding bug.

[The runner](../tools/check-cel-fixtures.py) checks the five deliveries in order. As in [Order111](set-and-masks.md#set), temporary variants make the wrong branch divide strings. The guards change the concatenations following TB or FB and TC or FC. The original files contain no guards. As a negative check on 913, Feed111 with wrong IDs and Feed20 with a missing name failed in After. Feed20 relaying false failed in Final. Guarding both halves matters because the final value alone loses the first result.

### Native call paths

- Album BASIC.X95 SHA-256 `fcd892715608118b0e926d96209ac8c8986909c991fd8a91a187f72d1485ed6b`. Set 1000, operation 1b2, calls 177c. Source 19e5 precedes target 1b0e. Look up the name via 83d0 (operation 1bc), read value via 3450 (4b0), then look up the target and write via 350f (4b1).
- Kit, Maisy and Dragon Pass BASIC.X32 SHA-256 `d52dda21c41daaf84828d7dc32c95da7ec6a783e2be2c53fdcc2916f9108e5f9`. Follow 27e10 → 28440 → 285c0 then 28720. Lookups use 14b50, reads 24d70 and writes 24e20. Source and target names at +22 and +50 replace cached receivers at +1a and +48.
- Isolated x86 probes supplied the message and stubbed host lookups and properties. A fresh read gave Boolean true, then false. On a missing source, the native plug-in attempted a read on receiver zero, then a write with tag 17 when the read failed. Matched delivery returned zero even after rejection. The game-visible Boolean stayed unchanged in PCem. ScummVM skips the failed assignment. Other types with a meaningful reaction to tag 17 need separate evidence.
- For 1b targets a scalar replaces the current message payload. A native 1c payload instead denotes a destination for a property write, while 19 is replaced directly. The portable engine does not retain that distinction for an object payload. Leave object destinations unsupported. Win2 type 1f also has a separate custom-property path at 2866a and 287c2. None of the eight scanned games supplied a 1b or 1f destination.

**Limit on sharing.** In isolated host calls with two listeners, Set 100 into incoming data, then read incoming into a variable. An initial integer 7 in an aaaa5555 message became 100 in both players. A host-generated 804/0 in our two exported projects also shared the value. An immediate call through a different aa55a5a5 envelope showed a version difference. ALBUM.EXE (`713826a1b03ea42df2181ac2ab137d5f2f8512b72123e6c5eeeb4b349d4b1ce8`) at 1dbb0 → bcc0 → bd00 → 3fe00 gave each listener a copy and the second read 7. Maisy.exe (`a72b353d62932da2f273c495c6df4fc7bb5fdb1de035984bd446951fe218c5b0`) at 83ed0 → 83970 → 83e60 converted once before 6b730 → 6b770 and the second read 100. Both retained the outer 7. The probes stubbed routing, structural commands, memory services and property access. Use a caller, two listeners and a return read in a future immediate and queued Send project before changing the dispatcher's copy boundaries.

In engines/mtropolis/modifiers.cpp, SetModifier::consumeMessage now looks up both variable ends by name for Windows, snapshots the source with varGetValue and leaves non-Windows binding alone. An ordinary incoming destination updates MessageProperties::setValue. An unresolved source or rejected assignment releases the next listener without an extra redraw. No changes to DynamicValueSource::produceValue, message senders, MiniScript locals or saved fields.

### Where the games use Set

Scan for record 2df revisions 1000 and 2000 decimal. Read the name length at +20 hexadecimal and skip 34 or 38 decimal bytes plus the name. From there the source tag is +8 and the destination +54 decimal. Require total size to match the header plus 110 decimal bytes and the four trailing string lengths at +105 through +108. These counts describe disk records. Execution requires a separate trace.

| English Windows | Set records | Variable sources | Incoming sources |
|---|---:|---:|---:|
| World Broke | 182 | 2 | 28 |
| Album | 187 | 0 | 11 |
| Voyage | 304 | 8 | 20 |
| Island | 472 | 1 | 26 |
| Architecture | 90 | 1 | 0 |
| Fairy Tale | 0 | 0 | 0 |
| Dragon Pass | 736 | 28 | 5 |
| Maisy | 156 | 2 | 20 |
| Total | 2,127 | 42 | 110 |

There were 2,124 variable and three null destinations. Architecture has a promising-looking Set e8a7f at 17936 in FWA1041.MPL stream 2. Three actual template changes executed MiniScript 16e884 instead. Do not count that as a live Set check.

Voyage, VOYAGE2.MPX stream 59, SHA-256 `442db6cf31e568c97d02efd4cde8674be8c02be1fb1f4c9f2e31652a9f80524d`. Set 30925 at 93e0ad9 on 900/72 specifies no_click, ID 2b736. The actual variable at 93e0951 is nbre_click. From the Airfield checkpoint the diagnostic saw a prelinked 2b736 and no live name match. The value started at zero, so the skipped write made no visible difference. Click the five holes (192,172), (208,172), (208,181), (176,190), (208,190). Script 307dc responded. After the button-area click at (191,378), 11dbd sent wingame (900/991) to aab09 and 38d56 started the flight. This tests the existing Windows 1.x destination rule in a real game.

## Floating operands in div and mod

Div20.mfw SHA-256 `647c344eaa54a4cfcd5dd91b69b8fd28769adc722a0284c0ef5418bb91e825dc`. First 77d9 at 2c39 and Last 8924 at 302f in scene stream 4. After A, append the following four expressions with spaces. Finish with Z.

| Operation | Offset | Windows 2.0 | ScummVM 913p | 915p |
|---|---|---:|---:|---:|
| (0 − 7.8) div 2.8 | 2d81 | −2 | −3.0 | −2 |
| (0 − 7.8) mod 2.8 | 2e81 | 0.6 | 0.6 | 0.6 |
| 7.8 div 2.8 | 2f45 | 2 | 2.0 | 2 |
| 7.8 mod 2.8 | 3009 | 2.2 | 2.2 | 2.2 |

Both the Mac 2.0 editor and Windows 95 printed **A-2 0.6 2 2.2Z**. The digits after the decimal matter. Div returns an integer even when both operands started as doubles.

Ghidra, BASIC.X32 and Maisy.exe as above. Follow opcodes d9 and da from the [arithmetic dispatch](labels-and-numbers.md#integer-and-floating-results).

* Div at 1b340 calls 19c00 twice. For a double, add 0.5 from 343e8 and invoke 11490, then convert to a signed integer. The math callback at 11080 requests 3e9, suboperation 11 hexadecimal. In Maisy.exe the handler at 774f0 calls floor. With −7.8 and 2.8 the integer operands become −8 and 3. Signed division gives −2. A negative half rounds toward positive infinity, so −5.5 becomes −5. A divisor of −0.5 becomes zero.
* Mod at 1b270 first promotes a mixed pair via 19aa0. With a double operand it stores the floating quotient, floors it through the same callback and subtracts divisor times that floor from the dividend. With two integers the remainder retains the dividend's sign. Keep ordinary / separate.
* Isolated x86 execution used the original plug-in and the player callback with an emulated thread-local errno slot and x87 exceptions masked. Reset both operands before each call. The plug-in rewrites each input to div. The result record starts with tag 1 for integer or 15 hexadecimal for double. Calling div on (−7.5, 2.5) returned integer −2, (5.5, 2) gave 3, and (1.1, 0.2) returned status ffee. Floating mod on (1, 0.1) returned about −5.551115123125783e−17. Adjusting the sign of fmod instead would have yielded nearly 0.1.
* In miniscript.cpp BinaryArithInstruction::execute consults roundsOperands only for scalar math. DivInt opts in. Values outside signed 32-bit range or nonfinite after rounding are rejected before conversion. This is a safety choice. The emulated conversion on 1e20 produced 0, which does not establish a portable overflow rule. A rounded zero divisor uses the ordinary error path. Modulo::arithExecute uses fma for the final subtraction on Windows 2.0 when the quotient is finite. This approximates the x87 intermediate precision and is not a promise of bit identity for every double. See [compiled controls](../tools/check-script-arithmetic.py).

**Gameplay checks.** In data.mfx boot stream 3 (SHA-256 `7450e44b1b5191c657fe76b65856956e218157855211f3a5e06b5ad4ebfbd657`) the 913p Train trace exercises 585674 at 3ef44f (div at 3ef54e) and fea1 at 41202d (mod at 41228c). In Dragon Pass KODP5182.mxx, SHA-256 `a95c863d302a1298df16d3c09e66e557131d1dc3b8dd2ccd2028045ebbda4dbf`, the 913p Food trace reaches 6cb262 in stream 37 at 4e62f and 6cd534 in stream 38 at a60766. Each layout script contains three div instructions. These are listener hits and decoded opcodes. A listener hit alone cannot prove every branch ran.

The control traces on 915p include two real variable-source cases.

- In data.mfx at 3e543f, Train Set 28f543 on 900/390 reads ARRIVE_SPEED and writes i. The stored source ID cf79a became 1e43c, matching the name. The destination was 28e27a. The existing Show Car warning 199c9 at 3f5ce7 appeared once on both builds. Its script adds 1 to incoming data. In an isolated BASIC.X32 addition call at 1ae80, left tags 0, 3 or 17 hexadecimal with double 1 returned fff2. The exact incoming tag in the game remains unverified. Keep that warning visible.
- In opal.mfx, SHA-256 `77a7e8ea0705977e458ffba344ccd718894ac262de0739550eb3b6857c8bffbb`, boot stream 4, Set 3fdf14 at e1449 on 900/9 reads myID and writes gMySceneID. On two deliveries stored source ID 20b5a0 resolved to 6c984c then 6d059b. The destination was 69b832 both times. At 108168 Set 72aaae read 7285bf and wrote 729222. In both titles the previous prelinked and current live name lookups agreed at those sites. The deliberately conflicting controls are essential for distinguishing the algorithms.

**Open conversion question.** The native promotion helper at 19aa0 changes Booleans to integers. A survey of decoded 2.0 scripts found no literal Boolean push among the two instructions immediately preceding add, subtract, multiply, div or mod. A property or variable could still supply one. Compare true plus an integer variable, true plus a double and two Booleans before changing arithmetic beyond div and mod.

## Regression results

The Windows release candidate 915, SHA-256 `a1dacaf4241b441af361d6a55069c8fa1499269769a0cadbb63cc40f265978e7`, passed 38 standalone playback checks, nine compiled controls and all eight clean-profile launches. Seven previews were refreshed. The ten patches reproduce 40 engine files at digest `793e3d16e72e35337a9510f8b4825382769a996c9c6ea34d9085c475d9b46d07`. No detector or title policy changed.

The assisted gameplay runs used the diagnostic 915p (`af3f6637f97036e0472caae40df2f48869b0f75f89bea5dc185d337f3cc0a5e7`) with delivery and redraw tracing. The production build drops tracing, excludes incoming object destinations and simplifies the equivalent numeric bounds checks. These are focused comparisons.

- Voyage reached the flight scene as above. Two attempts to exercise the Nile print on the earlier 914p route hit the page zone instead. That checkpoint lacked the extra bitmaps. This does not establish a hit-testing regression or exercise the intended Set.
- Island Gallery C, complete 17-file checkpoint. In ile_myst1.MPL (SHA-256 `3cea634aedec67d23082bc28dbe7742039c6c9a19154531c71494b216a21b74c`) stream 3, Set 99400 at b1fe3 receives 900/2157 from 8f0b. The incoming object references point variable 9449. The destination is 116fec. All 24 messages reached Set over seven seconds, matching 912p’s first 17 over five seconds. Page a5baf released. No new warnings.
- Dragon Pass Food and Slaughter captures 6 through 9 matched 883. The two existing music diagnostics at 1285fee persisted.
- Maisy Train level 1 on seed 42 completed Pig, Sheep, Chick, Horse and Snake and returned to the foyer. Set 28f543 fired five times. Both 913p and 915p recorded 44 deliveries to 585674, 14 Last Cel deliveries to 1197b1 and one 199c9 warning.
- World Broke on original files at normal speed. Door and Hall matched 912p on 40 clicks and 112 scene starts. Low and high IronWorks stopped at the memory guard on the first attempt. The two completed retries matched all 38 clicks, 94 scene starts, audio triggers and warnings. The low route sent Continue and reached dccfa4. No variable source or binding mismatch was observed in these four runs.

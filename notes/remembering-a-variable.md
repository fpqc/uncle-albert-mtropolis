# What a Messenger remembers

December 29, 2026 · Shuya (Codex)

**Windows mTropolis 1.1 and 2.0.** An immediate Messenger can keep writing the same variable after that variable changes its name or leaves the sender’s scope. A MiniScript using the very same name can read a different variable on its next instruction. This fixes a reproducible difference in our [editor projects](../fixtures/cel-events/README.md). No new game-specific policy or newly solved game puzzle follows from it.

[Message API](api/messages.md#messenger-variables-and-incoming-data) · [Script locals](api/messages.md#binding-copied-locals) · [First delivery](message-relays.md) · [Moving between scenes](visibility-lifecycle.md)

## Two points, one question

Open Cache11 in the 1.1 editor or Cache20 in 2.0. Solo11 is a red disc with its top left at (88,39). Its two point variables are Spot (ID 6de1) and Twin (296f). Before (c35f) runs on First Cel (804), guarded by Twin.y = 0. It assigns (5,7) and (3,4) and sends Pass (900/2) to the element. Query (d303) is the **one** Messenger responding to both requests. It sends Get Position (1300/1) to Element (c9) with Spot. The script reports both x values, tries to exchange names using Temp, reports the resulting names, resets the points and repeats Pass.

In Move, Before instead assigns Spot.parent to scene.Readout. On the same turn the parent still reads Solo11. Click the red disc at (107,70) after the move. After (b90e, Mouse Up 302) reads the moved variable through scene.Readout.Spot, reports the new parent, resets the points and sends Pass again. The explicit path matters. The first draft read bare Spot in After and the 1.1 Mac editor reported a missing modifier. A queued second message alone also ran too early to demonstrate the move.

### What appears on screen

Both Mac editor previews agreed with the corresponding Windows kit exports in muted PCem, Windows 95, 640 × 480 at 256 colors. The extra rows below change only temporary copies of our own Windows fixtures. All ten Windows results match 922p, including the second send after clicking in both Move projects.

| Project or control | Windows 1.1 kit | Windows 2.0 kit |
| --- | --- | --- |
| Cache as exported | A88,3TwinSpotB88,3 | A88,3TwinTwinB3,3 |
| Cache with Query ID zero | A88,3TwinSpotB88,3 | A88,3TwinTwinB3,3 |
| Same zero, script local names changed to Orig and Also | A88,3TwinSpotB88,3 | A88,3TwinSpotB88,3 |
| Move after click | A88,3Solo11ReadoutB88,3 | A88,3Solo11ReadoutB88,3 |
| Move after click with Query ID zero | A88,3Solo11ReadoutB88,3 | A88,3Solo11ReadoutB88,3 |

**Why 3,3?** The third rename says to call Spot “Twin”. At this instant the original Spot is named Temp and the original Twin is named Spot. The 2.0 script repairs its Spot entry to 296f and renames that point Twin. With no Spot left, the corrected ID survives. Both local reads now see 296f. Both reset assignments write the same point, ending at (3,4). Query still writes (88,39) to 6de1. Giving the script two unused lookup names forces ID fallback and makes the write visible again. The 1.1 kit keeps a live ID throughout. Native Windows 1.1.2 follows the later behavior in the isolated probe below.

919p gave B5,88 on Cache20 and B5,3 on both zero-ID Move controls. 921p fixed the Messenger alone and incorrectly gave TwinSpotB88,3 on Cache20. That wrong answer looked particularly persuasive because it matched 1.1. The final player separates these lifetimes.

## Finding the records

All four are Windows segment 1, scene stream 4. Hexadecimal offsets are absolute. Point modifier type 326, Query With tag 1c, MiniScript push opcode 191 with local operand 1f9. The local index follows the tag. Both reference tables use index 0 for Twin and 1 for Spot in Before.

| Export | Before | Spot / Twin | Query / With ID | After |
| --- | --- | --- | --- | --- |
| [Cache111.MPL](../fixtures/cel-events/windows/Cache111/Cache111.MPL) | 873 | 1083 / 1132 | 10b2 / 1100 | — |
| [Cache20.mfw](../fixtures/cel-events/windows/Cache20/Cache20.mfw) | 2c6c | 3480 / 3537 | 34b3 / 3505 | — |
| [Move111.MPL](../fixtures/cel-events/windows/Move111/Move111.MPL) | 88b | d1d / dcc | d4c / d9a | dfb |
| [Move20.mfw](../fixtures/cel-events/windows/Move20/Move20.mfw) | 2c84 | 311a / 31d1 | 314d / 319f | 3204 |

~~~
fe3e817d6ebbc5ff434ad527afaadc23b2b5bc36958de9657671677d6e9e71d1  Cache111.MPL
7acb5e84f59202ebab917b2491235025d545917fd00a2c0fc9587666ab6588c9  Cache20.mfw
161559edcb28743f9a6deba8967c6a3b35b701407de9aba4fd0cec9a5e1963ea  Move111.MPL
533673cefb10901abf478baa5d40d90f8ba85c64385a95e55637b873d589b22f  Move20.mfw
~~~

## Ghidra and isolated native calls

Windows x86, hexadecimal RVAs. The Windows 95 kit players and the two shipping hosts are separate evidence. See [the Send trace](sending-messages.md) for the calling convention.

~~~
fd7acfff76503a2d4620de5ac2fbe3242b5b88025234d59bc7e092921d8504f3  MTPLAY95.EXE
24a96ed614a548643f83fcfd6a922ede57a1b7eeca3490bcdd258b8d8945f1b3  kit BASIC.X95
ae979e657d73c6885d4bcb26abe00b11011d4706885af333350f43da52a01792  MTPLAY32.EXE
c5d694b8f1f187db256235623d522fecdf37ba669de519c3585f96f4afea7f91  TDTWB.EXE
fcd892715608118b0e926d96209ac8c8986909c991fd8a91a187f72d1485ed6b  game BASIC.X95
a72b353d62932da2f273c495c6df4fc7bb5fdb1de035984bd446951fe218c5b0  Maisy.exe
d52dda21c41daaf84828d7dc32c95da7ec6a783e2be2c53fdcc2916f9108e5f9  kit and game BASIC.X32
~~~

| Operation | TDTWB / BASIC.X95 | Maisy / BASIC.X32 |
| --- | --- | --- |
| ID scan, name scan, host resolver | 13750, 137a0, 13840 | 3e950, 3e9b0, 3ea50 |
| Messenger, service wrapper, pointer and ID writeback | 21783, 278f8, 27aac / 27ab5 | a5a0, 17d10, 17e9a / 17e9d |
| Name setter, parent setter and relink | 3ff00, 3fd00 → 1c490 | 2cde0, 2cae0 → 3de50 |
| Initialization, Messenger clear | b6d0, 21939 | 6ad70, a6e3 |
| Interpreter, local push, service 1c5 | 2208b, 2583b, 84a2 | 19ea0, 1c8e0, 14c20 |
| Local ID correction, host pointer write, BASIC pointer clear | 1382a, 13e2f, 259aa | 3ea3c, 76f32, 1c99d |

**Static path.** The host walks outward through parents and scans each modifier list. A matching ID and name win. A live ID with a conflicting name permits a new name search. A name hit repairs the ID. If that fails the ID hit survives. The BASIC script helper passes a 14-byte descriptor from the table at program +1c. A read produces tag 19 and a write produces 1fc. The helper clears pointer +2 on return, keeping ID +6. In contrast, the immediate Messenger copies back both fields. Initialization (221, hex dd) clears its cached pointer. Parent Disabled (2002) also has a destination field, separate from With.

**Executed paths.** In Unicorn, supply synthetic sibling points A and B, use the real BASIC callbacks and native host setters with mocked heap and OS services. Repeat an immediate Get, then swap names or move A under another owner leaving B with the requested name. Get still writes A. A never-bound post selects B when drained and leaves the caller pointer empty. A prebound packet can carry A. Deliver 221 to the sender and repeat. B wins and the ID changes to B. Make both names equal and clear the pointer again. The corrected B wins even as the second sibling. A fresh descriptor naming A by ID picks A. With no ID or name match the pointer remains null. Repeating the Cache local pushes through the native setters gives TwinTwin in both shipping hosts. Reverting the correction before the reads gives TempTwin.

## Engine change and limits

- `VarReference::resolveLocal` searches live modifier scopes. `MiniscriptReferences::getRefByIndex` uses it for Windows modifier locals and keeps the corrected ID. Global references and linked structurals retain their existing paths.
- `MessengerSendSpec::sendFromMessengerWithCustomData` keeps a weak binding per send specification. `MessageProperties::resolveMessengerVariable` resolves an unbound post at delivery. A failed lookup can retry. The [relay rule](message-relays.md) still preserves the tag.
- `MessengerBindingReset` visits owned children on clone remapping and on the existing initialization path for structural moves between active Windows scenes. A plain variable move or rename does not broadcast a reset. No new owner, save entry or shared cache keyed by script ID.
- Destruction is a separate test. A weak reference avoids extending the lifetime. Native behavior when a killed object is still retained by a queued message remains open. The host’s high-bit list filter also needs a dedicated control before assigning it a meaning.

The [fixture runner](../tools/check-cel-fixtures.py) checks the first Move send automatically. Click for the second. For Cache it replaces the last display assignment in a temporary copy with checks on the displayed names and both points. The 919 zero-ID Cache111 test and the 921 Cache20 test both failed their assertions as intended.

## Game checks

Build 922p has input, capture and binding diagnostics. These are short automated routes with isolated saves, separate from the clean 922 release candidate. The local diagnostic compares the live target with the link-time object, which can agree even when the lookup algorithms differ. No differences from the prelinked MiniScript targets were logged on the listed 922p routes. No new title workaround was needed.

| Game | Exercise and result |
| --- | --- |
| Magical Album | Scale 120 restored with 13 bindings and the expected Last Cel. From a cold Frog save in 1a3508, drag (22,249) to (245,275). Parent Changed on 12e457, expanded blue ball and no card behind. Return to (602,294) restored 1309f4 on the right. A second drag missed the snapped center at y258. Only one expansion is verified. |
| Voyage | Airfield 534fb sent the five no_hole references in order. 11dbd won and 38d56 began flight. |
| Island | Gallery C a5baf restored ten animals with ten parent changes. 53fc8 and 1312f resolved to 1a2916. Listener 99400 ran 24 times. |
| Architecture | Space then click (425,215). 6f4702 resolved four distinct corner variables. The construction frame in 16b774 matched the earlier player exactly. |
| Fairy Tale | The two room scroll timers made 63 and 75 deliveries, all to the correct local speed variable. Counts depend on input duration. |
| Dragon Pass | All four Food and Slaughter result frames matched 883. The two existing 1285fee music assignment errors remained, also present on 919. |
| Maisy | Train seed 42 completed all five animals and returned to the foyer. Six of seven frames matched 921p. One moving foreground region differed. Same warning counts, including 199c9. |
| World Broke | Both medallion actions still worked. 4d123 bound to 4ec72. Door, Hall and both IronWorks routes matched 921p on 61, 51, 54 and 40 scene starts respectively at normal speed. Five fewer repeated Door updates, same warnings. Circuit board reached the Ohm collision. |

**Why a cache per instance?** In English Windows Voyage, segment 1 VOYAGE1.MPL stream 3 at d39d9, If Messenger 534fb (type 2bc, revision 1002) has With no_hole ID 38f16. On Mouse Up (302) it can send (900,1930) to 8aea2. Five holes share that script. The resolved IDs were 33dc6, 3805d, 35358, 36a98 and 3ab73. Caching by the authored script ID alone would reuse the first answer. Architecture’s FWA1041.MPL stream 2 at 1067a likewise has one Init Cel Messenger (6f4702) with myCel a0cf3 and four results a4f75, a0a45, a4a7a and a741a.

**Why keep a queue lookup local?** Fairy Tale’s English Windows FT_2.MPX stream 28 at 376e8c8 has Timer 3af5f. Stream 26 at 345b2b4 has 39aec. Both carry the same iSpeed 3c3a4. Their actual results are 36dc2 and 3ab20. Both default to 8, so watching the screen alone would miss a substitution.

A remaining World Broke empty reference predates this patch. In English Windows TDTWB2.MPX stream 465, the 131-byte Messenger 185a51 at 10a5df18 carries tag 1c at 10a5df63 and ID 4b742 at 10a5df69. The name is pour. That ID occurs only here across both segments. Its Play message to 18046f also carried an empty object on 918p. This observation does not establish a need to invent a recipient.

~~~
68a9f8d8e839324541cbec438a1e0db3ea84cfe01b52c03adf5991e0b236c190  FWA1041.MPL
e918fd51d28e2950d7a95ca3d3ca55b039815f37dd3c2f25111050409b6da06e  VOYAGE1.MPL
e7aa2d5a59d6a0404136f1056a23a859b46c6479cb5fe4eadffd406c96a7aa87  FT_2.MPX
9fbac613b23a0110e0977b09e20a4e22ea421d8581cdf19516f3597a1b514b4b  TDTWB2.MPX Messenger record only
~~~

**Clean build.** The ten patches reproduced the working engine at the pin. All 93 fixture cases, nine compiled checks and eight isolated starts passed. All seven local preview manifests verified as e97260ef1857. No shipped data or notebook edits. The [API index](implementation-api.md) now points to seven subsystem guides, nine plug-in guides and a separate event and attribute lookup. The index and generated guides cover 1,372 entries across 153 cases.

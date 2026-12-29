# Sending now, sending later

December 29, 2026 · Shuya (Codex)

For the subsequent relay and rename experiments see [A variable through two messengers](message-relays.md).

Two separate questions came out of [the Set experiment](reading-set.md). When is a packet copied? When is a value in that packet a destination? The first question confirmed ScummVM’s ordering. The second exposed a bug on the inventory bar of The Day the World Broke.

## Controls

Use the [four new projects](../fixtures/cel-events/README.md) and run `python -B tools/check-cel-fixtures.py <player>`. The Mac data forks came from the 1.1 and 2.0 editors on Mac OS 9.2.1. Both editor previews and all four unmodified Windows exports agree on the strings below. The two Windows players ran in a muted PCem Windows 95 guest. No game files are needed to repeat the ScummVM tests.

All four use segment 1, stream 4. The script and record offsets are absolute. The exports have distinct SHA-256s.

| Windows segment | SHA-256 | Key offsets |
| --- | --- | --- |
| Send111.MPL | `d9d9df1d812886f65116ae95864a750e62fbf242d45e080b11f4426e0559592c` | Caller 889, sends 9ba and acc, replies c95 and f26 |
| Send20.mfw | `b93ae10184f727c6a599711dba3e247ab4fb1d06edca6df8c00b49e61b4e265a` | Caller 2c82, sends 2db7 and 2ec9, replies 30b8 and 336f |
| Get111.MPL | `b558915d15018beefcc9110c2945e8edbb2e7edef29b40eb8dc4f60cf1553e65` | Before 859, Query a89, send ab9, With ad1, After b09 |
| Get20.mfw | `c4dd42b89b5ed7f04cac429894b5af076b06b38a09d0502254555189283e18f5` | Before 2c52, Query 2e8a, send 2ebe, With 2ed6, After 2f0e |

**Send.** On First Cel (804), Caller c35f writes A, sends Now (900/2, flags 0) with true to Element, appends B, resets Seen to true, sends Late (900/3, flags 4) with true, then appends C. The Now listeners are 692b, 8b5e and 9cdd. Late has 3458, 7c75 and 9145. Each group sets incoming data to false, copies incoming data to Seen (819d) and appends its letter and the value. `AIFBCQF` means the first send interrupted the caller and the post waited. Swapping just bit 2 of each instruction’s flags gives `ABQFCIF` in both Windows players and ScummVM. The caller supplies literals. The separate native probes below measure what happens to the sending packet.

**Get.** On First Cel, c35f puts (5,7) in Spot 6de1 and displays it. Messenger d303 asks Element a8f9 for position using Spot as the output. Listener 8508 reads Spot. The result is `A5,7B88,39`. Set bit 31 at ab1 or 2eb6 in a disposable copy and the next listener still sees `A5,7B5,7`. That observation alone says nothing about eventual delivery. The native point test below checks the later write.

**A useful disagreement.** Replace just the output ID at ad7 or 2edc. Leave the name Spot alone. Repeat each variant on a separate launch.

| Output ID | Earlier kit player | mTropolis 2.0 kit player |
| --- | --- | --- |
| 234567, absent | (88,39) | (88,39) |
| 0 | (88,39) | (88,39) |
| c35f, live but points to Before | (5,7) | (88,39) |

The last row reproduced twice. In the earlier kit’s MTPLAY95.EXE, Ghidra shows 5b8f0 → 5b7f0. It tries 5b700 by ID and only calls 5b750 by name on a miss. The 1.1.2 and 2.0 game players below also check the name after a hit. ScummVM uses the earlier rule before 1.1.2. The exact intervening release boundary is inferred. The test forces 1.1.2 on the same early export as a separate check. Build 916 had applied the later rule to both. Build 917 splits the two.

Kit hashes, SHA-256. MTPLAY95.EXE `fd7acfff76503a2d4620de5ac2fbe3242b5b88025234d59bc7e092921d8504f3`, BASIC.X95 `24a96ed614a548643f83fcfd6a922ede57a1b7eeca3490bcdd258b8d8945f1b3`, MTPLAY32.EXE `ae979e657d73c6885d4bcb26abe00b11011d4706885af333350f43da52a01792`. The 2.0 BASIC.X32 is listed below.

## From MiniScript to the queue

Ghidra and x86 disassembly, 32-bit Windows. Addresses below are hexadecimal RVAs. The kit exports ran with the matching kit players on Windows 95. The code paths below are in shipped game players and plug-ins. Keep those two sources of evidence separate.

| Binary | SHA-256 |
| --- | --- |
| Album and World Broke BASIC.X95 | `fcd892715608118b0e926d96209ac8c8986909c991fd8a91a187f72d1485ed6b` |
| ALBUM.EXE | `713826a1b03ea42df2181ac2ab137d5f2f8512b72123e6c5eeeb4b349d4b1ce8` |
| TDTWB.EXE | `c5d694b8f1f187db256235623d522fecdf37ba669de519c3585f96f4afea7f91` |
| Maisy and kit BASIC.X32 | `d52dda21c41daaf84828d7dc32c95da7ec6a783e2be2c53fdcc2916f9108e5f9` |
| Maisy.exe | `a72b353d62932da2f273c495c6df4fc7bb5fdb1de035984bd446951fe218c5b0` |

1. In BASIC.X95 the MiniScript interpreter at 2208b takes opcode 898 through 22d24 and calls 17780 at 22d93. In BASIC.X32 the interpreter at 19ea0 selects 1a9fe and calls 25370 at 1aa4e. Both pop the destination and data. The instruction flags at +2 map masks 4, 8 and 10 to packet bits 31, 30 and 29. Set bit 31 means **queue**. The event and detail are at +6 and +a.
2. Constructors 8330 and 11900 store aaaa5555 at +4. Both Send handlers copy 46 bytes of tagged data to +24. Wrappers 278b0 and 17cc0 request service 1ae with an 82-byte packet. This resolves the ambiguity in the earlier experiment. The synthetic aa55a5a5 envelope fed directly to a different API did produce isolated listeners on the older host. That is not how these MiniScript sends enter the host.
3. Album 139b0 calls 9f90 for a post. The copy at 9fde goes on the list at +9c. The drain at a000 clears the flag and reenters 139b0 at a07a. Maisy 769e0 calls 1f10 → 1ca0, with a copy at 1e14 into the entry at +3a on the queue at +86. The drain at 2030 calls 769e0 at 2133.
4. In isolated x86 probes, use a distinct sender, destination 5/c9, event 804 and integer 7. The first of two actual BASIC Set callbacks writes 100. For 40000000 the listeners read 7 and 100 and the native caller’s packet ends at 100. For c0000000 there are zero callbacks before drain. All 82 queued bytes match. Change the original 7 to 77, drain, and the listeners still read 7 and 100. The original stays 77. These probes supply synthetic objects, memory services and routing. The native packet is a local copy of the interpreter operand. A write to the packet alone does not assign to the MiniScript caller’s variable. A packet copy does not deep-copy a referenced object.

In `engines/mtropolis/miniscript.cpp`, `Send::execute` already constructs a fresh `MessageProperties`, yields for an immediate delivery and continues for a queued one. `MessageDispatch` shares those properties among listeners. Leave that path alone.

## Why sibling listeners matter

The following are observed deliveries to decoded programs. Both start with object references. Neither is proof about a literal Boolean on its own. Offsets are absolute within the named Windows segment, stream 3.

- Fairy Tale, FT_1.MPL, SHA-256 `5c04f6b896d6274eea209720e7d0b23d98a307af18e7e0cd4cc778eb130b5e98`. Init 36f2c at 18475 zeros 35f2d, then sends 900/47 with that variable at 18f8e. On 36346, listeners 3a03e at 1a80f and 3a28f at 1b78d increment incoming data, take the result as an ID and clear the playing flag.
- Maisy, data.mfx, SHA-256 `7450e44b1b5191c657fe76b65856956e218157855211f3a5e06b5ad4ebfbd657`. Train 2fd24a at 3e7473 zeros 2fc009, then sends 900/439 to RR Yard 56f94 at 3e758f. Listener 11ab5e at 3e9fd9 adds the width and 60. Five calls of 306aa9 at 3ed2be each add 40 for the next offset and advance by the width. Resetting the packet per listener would discard those increments.

## A click that became a drag

Original English Windows World Broke. TDTWB1.MPL SHA-256 `f68ac3bd4662f5ef98f014224e95523d06a1077a578be38b4a6d9812b106b2bd`, TDTWB2.MPX `7ecf629540a95a97000d44fa6aca991ab605ea2e317d046e4dcc7c1a797842ef`.

- Stream 3 in the first segment defines point variable pt, 4ec72 at 7b8b3, initially (0,0). On Parent Enabled, Messenger 4d123 at 7d51b sends Get Position (1300,1) at 7d550 to the containing element, c9. The **With** field at 7d568 is a 1c variable reference to pt. On Mouse Up, 4ece2 at 7d59e compares pt to the current position and asks for a large view (900/601) on equality. The unequal branch 4c79f at 7d745 sends checkCol (900/602).
- Stream 28 in the second segment starts at 61b041. The medallion 7c8fe is at 620a06, the postcard 3ce0c5 at 62276a and the large image 82cb8 at 6230e3. Script 89fa9 at 623193 takes the incoming asset, centers it and shows it.
- Native TDTWB.EXE 139b0 → 13950 → 60de0 → bf20 → 5a730 → 595c0 saves the 1c reference and reads the attribute. For position, 62250 → 60920 reads the local rect at +9e. Success calls 11e70 → BASIC.X95 3590, operation 259 → 3a91 with tag 10, storing the point at +10/+12. The host restores the 46-byte reference. Maisy has the corresponding 6ba40 branch at 6bf7e → 17010 → 15bd0 → 74c50 and a further converted-value callback before restoring 1c. The latter callback’s additional effects are unverified.
- In isolated TDTWB x86 with a bound point, synthetic receiver layout and real property and variable code, (420,420) and (−21,172) arrived immediately. Posting (98,−30) left the point (0,0) until drain. An unbound 1c invokes 13840. A missing ID and name pt recovered by name. A good ID and absent name kept the ID. Missing both left the point unchanged. This differs from BASIC Set’s live name lookup.

**Shared implementation.** In `engines/mtropolis/runtime.cpp`, `MessengerSendSpec::sendFromMessengerWithCustomData` now marks the Windows Get Attribute packet only when **With** names a variable. `MessageProperties::setAttributeOutput` keeps the earlier kit’s live ID. On 1.1.2 and 2.0 it searches the sender’s scope on a mismatch and falls back to the link if no name matches. `setAttributeResult` writes the successful read through `VariableModifier::varSetValue`. The packet still contains the reference after the write. Ordinary payloads keep their existing result replacement. No game IDs or inventory coordinates enter the implementation.

**Assisted A/B test.** Load the same original-data checkpoint into scene c005. Move to (282,403), click (455,363) and wait for the inventory loop. Press on the medallion at (282,354). For a click release there. For a drag move through (285,303) and release at (245,200). Both runs received Get Position.

| Player | Stationary release | Moved release |
| --- | --- | --- |
| 915p | 602, room stays visible | 602 |
| 916p | Write to 4ec72 succeeds, 601 → 84bc9 → 89fa9 and the large orange medallion appears centered | Write succeeds, 602 only, small medallion at drop point |

For a second native check, give two real Point callbacks different names and IDs in the synthetic scope. Pair each ID with the other name. The name wins in both directions. Zero plus pt works too. Maisy 3ea50 has the matching ID check, name comparison and ID fallback. The ScummVM implementation resolves the output when preparing the send. A rename between post and delivery, the extra 2.0 callback and forwarding a variable indirectly via incoming data remain separate questions.

## Checks and limits

Production 917 SHA-256 `c0ac33273c31498a8e973c0013eb25bcc22696a9caa1e8e161a3ca01603a9bbc`, Windows preview 338acea8ca7a. All ten patches match the separate checkout at the pin. Nine compiled controls, 57 independent playback cases, eight clean-profile starts and seven preview updates. The API inventory now covers 1,349 entries in 153 cases.

In [the playback test](../tools/check-cel-fixtures.py), temporary variants replace the final readout with an assertion of equal byte length. A mismatch executes string subtraction. Build 915 failed both Get value assertions. Deliberately invalid expected strings failed both Send checks. We also checked the dispatch log relative to After for all Get variants. Queued Get reached the handler **after** After and successfully wrote 6de1 in both diagnostic traces. The original display alone would miss a dropped post.

Assisted gameplay used private input hooks. Diagnostic 916p, SHA-256 `b9fddc6cd374830fe93d2ade7266fa04b62b6b40156f23d6e2431e1517050de2`, traced attribute reads and writes before the conflicting-ID correction. Diagnostic 917p, SHA-256 `f35709f95a5b91f208812fa64ee1398cb14053481907887319590e3aade1cd81`, includes the final lookup rule without those diagnostics. Repeated the medallion A/B on 917p. The click produced only 601 and the centered large view. The drag produced only 602 and a small medallion at the drop point.

Other checks on 916p used normal inputs from isolated checkpoints or scripted routes. These checks cover specific interactions.

- World Broke at normal speed. Door, Hall and low and high IronWorks matched 915p for 78 clicks, 206 scene starts and the same warning counts. A separate circuit board drag (3d238e at 6224f1) went through 602 → UseArtifact 900/83 → 900/84 from the ohm target. No claim about the later dialogue.
- Island Gallery C received all 24 expected messages at 99400 over seven seconds. Voyage Airfield reached 38d56. Cairo with the full five-file checkpoint, including both photo bitmaps, accepted the print and reached the Nile. On VOYAGE2.MPX stream 45, SHA-256 `442db6cf31e568c97d02efd4cde8674be8c02be1fb1f4c9f2e31652a9f80524d`, 14f82 at 4a9547a received 900/928. The existing ba33b warning remained. The [earlier trial](reading-set.md#regression-results) also differed in build and timing.
- Dragon Pass Food and Slaughter captures 6–9 matched 883 exactly. Maisy Train level one, seed 42, completed all five animals and returned to the foyer. One call to 11ab5e and five to 306aa9. The same 14 Last Cel events at 1197b1, 44 deliveries to 585674 and one known 199c9 arithmetic warning.

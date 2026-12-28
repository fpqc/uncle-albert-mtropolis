# Why the terminal keys share a result

English Windows, 20 December. [API register](implementation-api.md#game-policies) · [Previous tests](generic-operations.md#regression-results). Addresses below are hexadecimal RVAs in x86 PE32 images at base 400000. This pass used a fresh Ghidra 12.2 analysis of TDTWB.EXE and compared the decompiled functions with [VOYAGE.EXE and Extras](generic-operations.md). Both players enter at 67d40. No new execution of the retail players.

| Original file | SHA-256 |
| --- | --- |
| TDTWB.EXE | c5d694b8f1f187db256235623d522fecdf37ba669de519c3585f96f4afea7f91 |
| TDTWB1.MPL | f68ac3bd4662f5ef98f014224e95523d06a1077a578be38b4a6d9812b106b2bd |
| TDTWB2.MPX | 7ecf629540a95a97000d44fa6aca991ab605ea2e317d046e4dcc7c1a797842ef |

## Inline aliases

In TDTWB1.MPL bootStream (start 0x9d4a), find first key routine f155 at absolute GUID offset 0x7ee01. Read the six bytes immediately after each child GUID as little-endian u32 and u16. Search the whole MPL for each six-byte sequence. Each occurs exactly twice, once at the child and once at the matching project variable.

| Variable | Child GUID at offset | Project GUID at offset | Key | Slot (decimal) |
| --- | --- | --- | --- | ---: |
| firstkey | f658 at 0x7eead | ae32 at 0x7ed92 | b6259 | 191 |
| resultptrs | a950 at 0x7eef2 | b6da at 0x7e31d | 4f17d | 189 |
| result | fe6b at 0x7ef2f | da75 at 0x7edc7 | 3c11e | 192 |

These are full variable records. The string header calls the bytes unknown3 and the ListMod prefix calls them unknown2. The low-risk inference is to use the repeated four bytes as an opaque equality key and the next two as a one-based Project::resolveAlias slot. This reproduces the three prior assignments with no terminal, parent or child ID check. The exact meaning of the key and the native clone routine remain unidentified. The slot evidence comes from disk and the working terminal, independently of the disassembly.

In engines/mtropolis/runtime.cpp, ModifierChildCloner calls VariableModifier::linkSharedStorage on a nested copy. Require Windows, nonzero fields, a variable at that slot, both fields matching, same kind and name. Only the string and list loaders populate the fields. Keep the clone's own GUID, parent and name. Share the storage only. Ordinary object cloning and explicit alias handling stay separate. Before extending this to other types, try two private same-name counters with zero keys and an edited project with a stale slot in an independently authored test.

## Visibility

The decompilations agree in both games. Read the visual table at 8bc28. The visible getter 62250 reads bit 1 at +90. This differs from paused at +39 bit 0 (b7d0). Follow paused in ba30 through slot f8 to c6a0. A transition in state 2 or 3 sends 801 or 802 through 1cc. This path does not itself call Show. Keep the red door 11f59 unresolved until the receiving mToon and its last-cel and Hide events are traced.

The asset setter 62660 can instead stop and restart active media. Check the x86 calls at table slots 1dc and 1d8 (be50 and bdd0). The former tests states 0, 1, 4 and 7 and the pause bit. A positive result or a set pause bit permits the restart after replacement. Follow state 5 through 610a0, 60af0 and 60d70. Slot 2e0 calls 60cb0 with a value derived from mask 40000000 at +36. That setter updates the visible bit and can post 222. This explains why showing the replacement can help. The existing workaround omits the lifecycle and is classified as a hack.

In TDTWB2.MPX the Mask GUIDs 3993f and 39b88 occur at 0x248e7527 and 0x247193c4. The corresponding on-disk element flags are 809000 and 9000 respectively (little-endian u32 at +6). Stream indexes were not recovered. These flags cannot simply be substituted for the live bit at +36. Compare an active, stopped and paused image after a script Hide, recording state +52, bit +90 and the order of 222 and 201 before replacing the hack. A blanket Show on assignment or unpause would discard those conditions.

## Saved points

Extras 1897d maps list type 2 to value tag 10 decimal. In 190c1 a typed item goes through the host reader and 19b6f. In both players the stream constructor 23da0 initializes +159 and +15a to 2. The writer 1f2c0 checks the latter through 1e4d0. Modes 1 and 2 use 1ea50, whose case 10 places the first component at buffer +4 and the second at +2. Mode 0 uses 1f070, whose default passes the original six bytes. A point value copy at 56e60 preserves order.

This is evidence for a format difference. It does not establish the mode at every ListMod save or whether the reader reverses it again. Keep ScummVM saves unchanged. The [three-list workaround](album-cellar.md) remains a hack. For a decisive comparison watch both mode bytes during native save and reload of (22,249) and an unrelated list. Compare the six-byte value, the first script read and the result after reset_pos_objet. Keep the legacy Island repair separate.

## Regression results

Windows x64 build 14189ae8c1f0, SHA-256 ab32afa96fa5e6c135d0b0047b637e6c9f96faebc6bc08cab244b6aa118747ce. All four clean launches passed. Diagnostic players repeated [these checkpoint inputs](generic-operations.md#regression-results) using isolated saves and automated mouse input.

* World Broke passed five original media hashes, M, Clear, A, AMP, OHM, zoom and return. Both mask sizes returned to the shop at normal speed. The two dissolves completed once each in 459 and 453 ms. A check during capture lacked the second fitting click. Running it again on the completed recording passed.
* Album expanded the ball and moved it to (22,249). Quit and save, reload in another process, then repeat without moving it. Both reloads showed the framed ball in the left margin.
* Voyage sent three 900/1079 messages and opened the center of the Istanbul rings.
* Island restored the Triceratops, transformed it into a lizard and played the ending through credits and Close Project.

These are targeted regressions. The earlier full playthroughs used earlier builds.

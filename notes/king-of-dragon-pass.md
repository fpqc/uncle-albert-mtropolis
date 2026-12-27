# King of Dragon Pass on mTropolis 2

The English Windows GOG **original** has a partial campaign simulation. The [two-year run](#four-more-encounters-and-two-timers) covers part of the calendar and the economy. [Experimental saves](#campaign-checkpoints) work from management. Many encounters, campaign systems and victory conditions remain unverified or absent. The traces below are chronological.

## Build and play

Use the [Windows build instructions](../memories.md#build-the-windows-x64-player) at the repository pin. Select `all` or `kodp` as the third argument to tools/build-windows-preview.sh. Apply [the detector](../patches/dev/kodp-win-en-detector.patch) separately if building manually. The existing Mtplay95.exe CD entry remains unsupported.

Use your own kodp_original_installer.zip and install or extract setup_kodp_2.0.0.12.exe into a private directory. Point ScummVM at the directory with KoDP.exe, opal.mfx, KODP5182.mxx and KODP5183.mxx together. Keep MPLUGINS intact alongside default.Opal, default.Opal.txt, map.opm, OErasmus.fon and scenes.dat. The original executables identify the package. ScummVM does not run Opal.r32. Use a fresh empty save directory.

```bat
scummvm.exe --path="Y:\games\KoDP" --savepath="Y:\games\empty-saves" --language=en --platform=windows --no-fullscreen --gfx-mode=surfacesdl mtropolis:kingofdragonpass
```

The detector lists all four 5,000-byte MD5 prefixes and lengths. KoDP.exe is 1,086,976 bytes, prefix 7fdb249c9773a4d94e52439b2864aed6. The project segments match the CD row by these tests only.

## From bytes to screen

Absolute offsets below are hexadecimal in opal.mfx unless specified. Reproduce with [script and data](../patches/engine/02-script-and-data.patch), [elements](../patches/engine/06-elements-and-rendering.patch) and [assets and Opal](../patches/engine/10-opal.patch).

* File signature 08 00 a5 a5 55 aa 00 00 00 02. In the Windows stream, CursorMod at 0xe0839 has type 0xffffffff, revision 2001, size 128, GUID 6c96d5. The 52-byte prefix gains four bytes before 40 name bytes and a repeated little-endian kit revision before 30 payload bytes. Check both revisions before dispatch. Also encountered ObjRefP 3, ListMod 5, Drag at 0xfb7a8, compound gMythList at 0x1727a1 with four additional bytes after the child count, and a counted string without a terminal NUL at 0x172876 (gClanName, 698011).
* Title asset 7 at 0x510b25 points to 0x5a6fa4. The 155 by 39 Windows mToon has big-endian RLE format word 0x81000002 and 16-bit little-endian pixels. Keep the existing depth checks after masking the flag. At 0x1ea592f the indexed stream at 0x1fd6067 uses 0x81000001 with a 1024-byte BGRx palette in codec data. Image 0x1ea9e8a has 244 by 68 pixels at 0x200de09 and a trailing palette. Apply local colors when activating or changing an asset.
* projectInit 69a1fc at 0x1975b6 reads clan.name[1..12]. Opal supplies alternating upper/lower alphabet codes starting at 1, with 53 for a blank. The first preview used gClanName as a shortcut. The player now reads the actual founding name in default.Opal.
* The 2.0 Quick Reference pp. 15-16 lists the string functions. The project calls them through MiniScript opcode 1002 with two 32-bit operands for attribute table index and argument count. Opcode 312 separates arguments without popping. In 6a0a4a at 0x1e9aba1, instruction 599 calls StringLength(text) with name index 2. In checkKeyEntry 6a3b43 at 0x1e9f7b3, instructions 90 and 92 separate arguments before instruction 93 calls FindStringRange(needle, text, true). It returns one-based inclusive bounds or 0 to 0. The optional case flag defaults to insensitive. Negative occurrence counts search from the end by counting nonoverlapping matches.
* Play 6a616a at 0x1ea4caa uses DeleteString(indexOrRange, text) to remove the cursor. Treat its result as a string despite the Float label in the reference. The script updates clan.name and gClanName. A generic Modifier name write renamed the modifier itself. Giving ClanServer its own string property carried six typed letters through to the stockade banner. Negative indices, invalid ranges, optional search arguments and non-Western input need editor comparison. Length here counts bytes.

## Native boundary

Ghidra, Windows x86 LE32 MPLUGINS/Opal.r32, 1,937,408 bytes, SHA-256 93bec3f66ab572d8f8525ee2548397f5ce6ae36aea28694cf80cba3d120e57ec. Image base 0x10000000, entry RVA 0x9e730. All addresses below are hex RVAs. These are static associations checked against ScummVM project traffic. Retail execution parity is untested.

| Record and offset | Dispatch | Scope |
| --- | --- | --- |
| GameServer 86b7b5 at 170a5c | 554b0, read 55a7f, write 5697f | Session preferences start at 0 and 3. The kit retains ten answers and applies a subset at initialization. |
| ClanServer 86eb56 at 170ab2 | 49420, read 4999a, write 4c821 | Name read, write and indexed access. Compare alphabet conversion at ec20. |
| EnviroServer 170b08 | 50cc0 | windows and macintosh flags |
| SceneServer 170b4f and PersonServer 170bfe | 90a20 and 7a210 | Partial scene, advice, choice and person properties. See the encounter playtest. |
| KODP5182.mxx MapFunks 152c991 and TransMod 5b303 | 582d0 and 93290 | [Map centers and routes](#putting-trade-on-the-map), scrolling text |

bootProject registers this kit only for the Windows boot ID. Check tagged event pairs where present. Mercury DoubleClick, Repeater and Counter accept observed sizes only. Event effects remain absent. HotText revision 4 now loads for the spiral controls. See below.

## Initial boot investigation before campaign support

1. Instrumented input replay at 640 by 480 used New Game (74,379), Skip All (530,462), Backspace eight times, six letters and Play (566,464). Observed 86c10e, 69d884, 6a2d39 and 6d0c0d. Separate trials exercised the questionnaire and options. Tutorial (60,458) also opens tula. Proceed reaches a Sacred Time screen without usable game state.
2. Both 6a616a and 6cc0a7 report a failed write to initialize. Follow GameServer.initialize = 0 into 5fd97 and compare with 558b4 references to map.opm and scenes.dat. Trace one default clan from retail initialization to first year, population and resources. Compare one changed answer. Identify when Opal consumes default.Opal and runs scene logic before implementing persistence. A successful assignment alone cannot supply that state.
3. A clean, uninstrumented Windows build ran seven isolated 60-second dummy video/audio startup tests. Observed King title 86c10e, Album 1a3d71, Voyage 41044f, Island 73ba7, World Broke ef43, Fairy Tale 3565d and Architecture 4ffad. These check startup only. The deeper input checks used the diagnostic build.

## First season

Use the original GOG files above. Keep default.Opal and MPLUGINS/Opal.r32 intact. The preview checks the full files before using offsets. The kit reads the plug-in as data and uses no Windows executable code from it. The recap uses the last year in default.Opal.txt. See [campaign checkpoints](#campaign-checkpoints) for current save support.

### Repeat the input test

1. New Game, Skip All, Play. The stockade shows homes and the 1329 Sacred Time banner. Choose Proceed. Check the forecast, reputation indicator and seven reserve points.
2. Select Crops and Herds once each. Proceed. Check **Sea 1330** and five points left. Check 773 people including the generated candidates. Inspect the seven advisers before opening Reorganize.
3. Choose the far left Food icon. Check 800 cattle, 1,462 sheep, 50 horses, 1,494 pigs, 550 food and 140 goods. In a separate run adjust wheat and cropland, then open and close the spiral. Check the revised projections persist.
4. With the original mix choose Slaughter, drag the cattle slider from (344,154) to (354,154), then click the panel's Slaughter. Check 681 cattle and 669 food. Repeat once. Resolve any encounter, then check **Fire 1330**, 579 cattle and 771 food. These are script transactions. Ordinary consumption and annual simulation remain open.

### What the original does

Static evidence uses the Opal.r32 Ghidra image identified above. RVAs are hexadecimal. Snapshot byte offsets below are **decimal** for the 76,344-byte default.Opal, SHA-256 dc558d3e4b99c75f4f8301cd858789e1a98f96973cf7e30b713631199cb1c612. These observations come from the files and ScummVM traces. No retail playthrough was used to verify parity here.

- Loader 62034 checks the Opal signature and version. At 18, big-endian tick 14629 gives 1329 remainder 10. Year is tick divided by 11 (272e0), season is one plus half the remainder rounded down (272c0), first turn uses the low bit of remainder plus one (37500). The five regular seasons have two ticks each, Sacred Time has one. Harvest quality follows at 20.
- 66d04 reads 1,411 OSL entries starting just after the count at 22. 539b6 reads a 32-bit whole part, 16-bit fraction, sign byte and counted string. The numeric path 535e6 adjusts negative fractional values. The stream cursor reaches 12863. OSL index 129 gates expedition mode in script 52c05. Only numeric reads are implemented.
- See [the player record correction](#the-player-record) below. Earlier tests used 34257, which belongs to Tanahart. Discard that baseline for fresh runs.
- The current implementation in [plugin/opal.cpp](../patches/engine/10-opal.patch) shares one Campaign per kit. It uses this checksum-specific snapshot instead of trying to parse arbitrary saves. GameServer.initialize accepts the normal mode. Answers 3, 4 and 7 update numeric variables and answer 5 sets clan disposition (886ca). The other answers are retained without their full effects. The founding stockade is partial. 486ee resolves row times 100 plus column via 493f0. 45980 and the split blocks around 46510 distribute households using 37 plots from data RVA db3d8. Field borders, changing density and later construction remain open.
- In KODP5182.mxx, 6f8a56 at 0xe171dc writes powerpoints and stmagic. 6f6612 at 0xe18101 commits the date. 38410 also uses council bonuses, now partly implemented. 72d871 at 0x1495e04 performs all four herd subtractions and the food addition itself. It sends advancing (5f6e6), which prepares events without incrementing time. The preview resolves a limited random request here. With the queue empty, nextscene is zero and scenetype is **-1**. Returning zero for both sent 6cc0a7 at 0x477b1 to the wrong branch. The separate advanceturn setter (5f413) increments the clock.
- Projections 35462, 356aa and 35804 use x87 arithmetic. Cross-check the floating constants in the instructions because the decompiler omits operands around conversions. The starting model weights barley and wheat at 7.2, rye at 5.6, accounts for labor, existing blessings and allocated magic, and assumes unit land quality. It truncates herd production and rounds harvest and hunting. Ordinary crop sliders write back to the kit. Treasure, advisor and later omen modifiers are outstanding.
- Script 6ca3df at 0x5e284 writes a number straight into a text label. 7305c9 at 0x149a415 does the same with a floating zero. The [shared text setter](../patches/engine/06-elements-and-rendering.patch) formats both for version 2 projects. Script ac84f8 writes wm.clearReturnList before requesting advice. The [World Manager](../patches/engine/01-runtime.patch) clears return history on true. Precise false-write semantics are inferred. Platform buffer hints are ignored by ScummVM.
- Spiral controls previously stopped at gameCredits with an unknown HotText modifier. All 59 revision-four records scanned in KODP5182.mxx fit two tagged events, tagged text, a boolean, counted font IDs and strings, eight colors, 32-byte spans with optional tag-109 paths, and a 96-byte trailer. First example at 0x2a0d141, GUID 7458ce. The loader validates this shape. Credits text, links and other kit behavior remain missing.

### Council and advice

Use New Game, Skip All, Play and Proceed. Each new clan should have seven faces with names and deity badges. Click the leftmost adviser at Sacred Time, then on Population. Look for a change from magic reserve advice to morale. Cycle through the seats. Many advisers still give a generic reply. Check that the people stay in their seats after changing screens.

The following comes from the same GOG x86 Ghidra export as above. Addresses are Opal.r32 RVAs unless marked otherwise.

- GameServer.initialize mode 0 reaches 5fd97, 888a5 and 83470. The initial ring is vacant. Generate 24 minus twice variable 170 regular people (22 for the default), then choose seven one-based IDs. 8299a limits tricksters. 7ba70 uses 67 eight-byte sex, portrait pointer and role records at f11c8. 7d4a5 uses ten profile groups from f0ca8 with 16-byte records for sex, deity masks and three skill IDs. 7df81 and 7d2b7 lead to name banks f13e8 and f1630. Read these from the locally matched plug-in, never execute it.
- Council::generate models seven skills in hundredths, primary and secondary gods, age and selection. It prefers a leadership specialist then varied strengths and gods. Annual gains (7c615), chief exceptions, exact distributions, traits, rare deity combinations and the extra character at 7b8bd are incomplete. The ranks and random sequence are not retail verified. Reorganize still needs sortorder.
- PersonServer 7a5c9 exposes people by ID. 7cef5 selects portrait age and size codes. 7d04f and 5fc62 select deity images. In opal.mfx at 0xe180c, script 8fddc0 compares element.asset.name to picturem before assignment. Seven generated names over seven copies of one face were the clue. MToon already exposes asset as a string. GetChild::readRValueAttrib now resolves name for registered asset strings in v2. This also accepts a plain string matching a catalog name. Asset object identity remains unmodeled.
- ClanServer.initialize selects advice through fca0 and fcd3. Food 1 (142c5), Population 5 (112b7) and Sacred Time 7 (1df9b) have initial responses for cattle shortage, morale, health or reserve. Other cases use the five no-expertise responses from 0f970. The chief stands in for the chosen speaker on morale and reserve. This is partial selection, not the full personality and priority system. Advice height (4999a to 018c7) uses a 175-pixel wrap and the current GUI fallback font. Check balloons 65c660 at 0xe64e6 and 62c796 at 0xe7db4 against original Erasmus metrics later.
- Magic caps at 38410 call 4394c and 27500. Test each deity bit against the union across the ring. Two worshippers of one god give one bonus. Diplomacy can draw on two distinct bits. Later tribal modifiers and temporary restrictions are unverified.

In two input-assisted Windows runs the faces changed between clans. In the second, Crops allowed two allocations. Two Crops and one Herds left four reserve points. All seven seats received clicks and the chief's Population reply described morale. Food showed a harvest estimate of 842 with the second Crops point. The two livestock actions still reached Fire with 543 cattle and 2,207 food. The subsequent encounter build resolves lineHeight. Year-end music asset assignment still reports an error. No retail comparison of this run.

### Encounter programs

The [read-only inspector](../tools/opal-scenes.py) follows setup and response paths outside ScummVM. It emits scalar observations only. Run from the repository with your own original files.

```bat
python -B tools/opal-scenes.py Y:\games\KoDP\scenes.dat 646 --founding-clan Y:\games\KoDP\default.Opal
python -B tools/opal-scenes.py Y:\games\KoDP\scenes.dat 646 --scalar 0xb500 -1
```

- The odd-tick path in 5f6e6 can enqueue type 0x52 via 30530 and 8f0cb. **This is a random request, not scene 82.** See queue dump 8bbfb and predicate 8f750. ID 82 at 0x51e5a instead has an emissary setup. Queue priority, cooldown and eligibility still apply.
- GOG scenes.dat SHA-256 f46e956b3ac0c107bf7c1bddf188ba87434982ea44ad69dc510c3ddbaf16a5ae, 4,470,020 bytes. At 8dd11 the BE header has signature c0bb8391, 1,579 programs and table offset 0x18b4. For ID n read BE32 at 4 + 4n. The table length 3,506 words spans its length word through the byte before 0x3418. Bound the payload to 3,505 words even though the native bulk read goes one word farther. 8ba7c accepts 58 tags of 0xffff directly, dispatches 188 word offsets below 0xfff0 as predicates and rejects the other tags for this test.
- 8db0f and 8e4c4 load a counted program and start at word zero. 67a3c, 6675c and 6311b run BE words. 667ff reads counted string references. 62f1d registers 0x22n choices with a target PC and label. 66054 implements jumps. 62ded reads 0x250 advice records. The inspector stops at unknown operations, with no search for opcodes inside text.
- Example 646 at 0x16a508 has 1,763 words. It registers responses 1 to 5 at word PCs 15, 66, 77, 115 and 140. 66d6f to 6e8c0 uses the current clan for low byte zero. Selectors 35 to 37 call 0ec00, 277b0 and 277d0 for offsets 104, 106 and 108. 06bba reads these just before the name. At decimal 18021 the template gives signed 2, 1, 1. Comparisons 834 and 833 (68099, 5349a, 5338c) test mood against zero. The template takes the advice at 212, a negative test takes 231. Both reach 16 advice records and return at 331. Response five sets field 212 hex with 20 bytes and returns at 142. Responses one through four stop at 205, a02, 440 and 205 hex. This is a decoder test, not an encounter seen in play.

### Encounter playtest

This is an **opt-in** Windows experiment. Add `--boot-param=646` before the game target in the launch command. This is a decimal program ID. For normal events omit the boot parameter. Use a new game, Skip All, Play, Proceed and allocate one each to Crops and Herds. Proceed and make the first livestock transaction as described above. The event appears with 681 cattle and 669 food. Test each ending from a separate new game. The text panel should be on the right, leaving the woman and child visible on the left.

The player reads a single program from your scenes.dat. It does not contain the encounter text, illustrations or a special rule for this scene. The option requests it at the founding turn commit. It becomes visible on the next checkOtherScenes. Full queue ordering is still missing. In particular 8bbfb chooses the earliest item, 8e266 resolves a random request on a consuming read, and 8d6ee proposes scene IDs, tests eligibility, prior use and repeats, and injects special proposals on some attempts. Picking uniformly among the decodable scripts would change the distribution.

- KODP5182.mxx script 2f7e2f at 0x471cd reads priorityscene, nextscene and scenetype. Type 1 sends 6cc0a7 at 0x477b1 through SceneServer.initialize and music. The preview prepares the scene at queue time. The script setter itself currently has no work to do.
- Program 646 uses 202 for the picture, 203 for placement, 201 for music, 211 for displayed text, 212 for history and 213 for both. See 6311b, 62fe3, 8b629 and 8b584. History is session-only. The initial panel had five answers and no question. Script 75056a at 0x329be88 needs lineHeight before fetching text. Script 2ce4556 at 0x3295700 needs backgroundHght to place the panel. Matching asset 74f9e3 confirmed the picture was already correct. Layout approximates 9030c with the fallback font. Long scrolling panels still need work.
- 8c11e and 8b76a assign advice. The first implementation uses deity masks (R) and skill thresholds (S), omitting trait, individual and tie-breaking rules. 8eea5 turns decimal recommendation digits into a bit set over the active answers. The same advice may recommend several answers.
- Script 74f40b at 0x3287e60 writes doResponse. 8a03d indexes the remaining choices from one. 8d189 marks the selected record inactive, runs its PC and calls 8bb39. 8fca8 binds named messages and 8e908 dispatches the result. The player queues SceneDone, SceneFinal or SceneContinues from the server to the active main scene. A02 sets result 3 via 75b63. A nonempty display result normally means 1. History alone means 0.
- Compare 68099, 53540, 5338c, 5349a. Operators 832, 833 and 834 mean greater than, less than and greater than or equal. 803 adds and 802 subtracts through 52113, 52940 and 70413. Selector 9000 counts children via 424e1 and 43b63. 9800 counts active farmers via 0e8b0 and 0ee70. Only positive demographic changes are implemented. Totals change, age cohorts and subsequent morale text do not yet track these changes.
- Both adoption paths schedule 0x2b6. 205 via 661ff takes a season delay. Here 860 rolls from one through six and 840 adds 65. The preview stores one due tick, without a complete queue, the years of simulation or a verified follow-up. Do not interpret a successful adoption as a playable multi-year campaign.

#### Input-assisted results

**Historical preview results** with the old non-player record, before the clan and referral corrections below.

- Adopting both initially failed on 832. With greater-than decoded, the result showed and the population rose from 769 to 771. Closing the result and repeating the livestock action reached Fire with 771.
- Asking about outlawry produced a reply. Proceed returned to four choices, with the used question gone. Declining returned directly to Food. The second livestock action reached Fire with 769. Both routes showed 543 cattle and 2,207 food.
- Adopting the girl alone raised population to 770 in the preceding diagnostic build. Referring the visitors to another clan needs the clan picker. This unsupported instruction now displays a ScummVM notice and permits another selection. Tested the referral before the question and decline. No population change on rejection.
- Gameplay checks used diagnostic mouse input. Production passed seven isolated 65-second startup checks. There was no retail comparison or full replay. The optional boot parameter is required to reproduce these encounter paths.

### Next investigation

## The player record

Following the referral turned up an earlier mistake. The GOG Windows snapshot has 44 clans at decimal 15321. The record at 34257 has ID **14** at +48. It is Tanahart. The empty ring and lack of contacts made sense for that record. Opal 07138 constructs the player separately via 7ecd0, virtual +38, 85eeb and 06bba. ID **1**, Turtle, starts at 15323. Its variable-length people section (7e927) shifts later fields. Use the snapshot hash above. In decimal bytes:

- Cattle 15329, fifteen child cohorts 15339, food 15397. Four-count groups at 15375, 15389, 15413, 15421, 18035 and 20116. Mood and two group attitudes at 18021, counted name at 18027, magic at 18065, seats at 19763 (3, 2, 4, 5, 6, 11, 1). Wheat at 20613.
- 83470 starts with eight nobles. 0ed80 adds active people via 433eb and 0ecb0 counts that sum. The preview counts all 22 generated candidates as active. The initial 751 becomes 773. Missing special characters and original randomization can still change totals.
- 0a304 and 0a08a read the relation map. Count 43 at 18084, first key at 18086, 39 bytes per entry. Signed opinion +2 and contact +37. 6b4ce filters on key, contact and type other than 2 (0eaa0). In the matched snapshot the ordinary records begin at 20738 and run through 47788. Check type +46, ID +48 and name length +206. IDs 2 through 26 except 7 and 20 give 23 candidates. 613d8 changes initial relations. The preview retains snapshot names and contacts and reads only these ordinary records. The detail pane shows the name only.

## Random encounters

Use the [first season route](#repeat-the-input-test) with **no boot parameter**. For reproducible tests put one of these flags before the game target. These are ScummVM seeds for the separate scene generator. Neither seed selects a special path in the engine.

| Flag | After the second slaughter | Check after closing the result |
| --- | --- | --- |
| --random-seed=93 | 646 on first draw. Choose the referral, click the down arrow six times, select the second visible row and Proceed. | Greenwing in the details and in Saga for 1330. Return to Food in Fire. |
| --random-seed=839 | 429 on first draw. Compensate the pig farmers. | Goods 140 to 138, Fire 1330. The Saga records payment. For the alternative hunt outcome see below. |

These are diagnostic input runs. The starting state is approximate. No retail RNG sequence is claimed. Try the book at (463,84) for Saga. Select Lore to check the supplied opening text. This early test held history in memory.

In the original x86 Opal image, 5f6e6 requests an event before turn commit on odd ticks outside year end. 8bbfb and 8e266 consume the queue. 8d6ee proposes across all 1,579 programs, filtering on repeat history, cooldowns (30510) and conditions (8ba7c). 8db0f starts a used program at 0x7fff, opcode 207 via 69030 changes this to nine years, 5f413 and 8b49c decrement it. The preview resolves one request directly, with a 10,000 attempt limit, a last-ID exclusion and a four-visit check during the first 20 attempts. It skips undecodable predicates. An eligible proposal whose setup or all exits fail is skipped without drawing a replacement. The priority queue, special proposals and full follow-up timing remain open.

Before implementing the hunt, a private diagnostic tried every program on a copy of the same starting state, bypassing eligibility. Twelve reached a choice list. Only **429, 546, 646 and 1374** had a response that ran directly to completion. 546 and 1374 have directory marker fffe and were not ordinary random candidates. This measures a narrow path through the interpreter. It does not certify all branches of those four programs. For 429 the second response uses 9e00 (goods, getter 0e8d0 and setter 08bf0), subtracts two and changes farmer opinion. The next pass traced those branches below.

### From a word in the file to a name on screen

1. In 646 at word 77, hex words 440 4021 800 664 480 609 35f 68e 481 request a clan for variable 33. See 7354a, 66179, 6b4ce and 7348b. The answer pauses with result 4. 8e908 sends NewChoice. 9030c and 923c0 expose a CR-separated list and one-based row lookup.
2. KODP5182.mxx 74fb9e at 0x32d20e5 sets the unwrapped list text. Graphic 754edc carries TransMod 753b37. 93f6a sets text, wrap and color. 94162 draws clipped text, black for zero and Windows COLORREF 0x23d otherwise. The preview uses a substitute font and the script's 15-pixel rows. A modifier drawing hook on GraphicElement leaves normal artwork alone.
3. The arrow changed the selected clan before the displayed names moved. The scroll goes directly to the modifier. The Mercury Repeater at opal.mfx 0xeb70e and KODP5182.mxx 0x68b1c uses events (900,139), (900,140), (900,141), element destination 201 and times 500 and 70 on a 1000 base. Timing is inferred from the 80-byte record and tested clicks. Mercury Kit.r32 SHA-256 27b56312d67734063ecbfd457a9d3f7c6d00f017193f602d13aa5ed582c8710d. Other variants remain unverified.
4. 751aff at 0x32d57bd uses midinfo. 74fd7b at 0x32d737a writes the ID to SceneServer.value. Compare 91a2d, 8ea3a, 758d1 and 8e5da. Resume at word 86. The preview retains the selected ID locally for substitution 01 40 21 and field 8521. 6e8c0 and 70413 case 5 read and write opinion, clamped to -75 through 75. General typed variable assignment remains open.
5. 8b584 sends text to 8a4fe, which inserts a space unless the previous fragment ended in a space or carriage return. 55a7f builds the index and 8a972 looks up a year. Project scripts 1ed354 at 0x2c2391f and 747a96 at 0x2c268d5 read sagaindex, sagafirst, sagalast, saga and sagaheight. Height uses an approximate 378-pixel wrap. Persisting history, missing-year filler and exact typography still need work.

## Hunting and injuries

The same Windows files and hashes apply. These are Ghidra findings tested in the patched player, with automated mouse input. For the natural 429 route, repeat the two Food actions with no boot parameter and choose the third answer at (92,232). Close at (214,253), then use the top center of the arch at (321,20).

| ScummVM seed | Roll outcome | Fire 1330 |
| --- | --- | --- |
| 839 | Hunt 4 vs 3, won by 1 | 773 food, eight active weaponthanes, two wounded, 773 people |
| 1373 | Hunt 4 vs 3, won by 3 | Response trace gave eight active and 773 food |
| 5719 | Hunt 5 vs 3, lost by 1 | 771 food, ten active weaponthanes, 773 people |

- scenes.dat at 0xbde0e, program 429 word 68. In hex, 440 645 801 656 1003 404 4e 63 branches on a contest. Dispatch 6311b calls 789a0 and 7976f. With no person operand, 79429 and 40e75 take the strongest eligible ring member. 7d9b4 averages doubles at +30, +40 and +60 or uses the maximum for deity bit 14. The preview uses generated skills 0, 2 and 6 in hundredths. Include the quarter point via 27500 and 27660, hunting magic via 27760, hunter thresholds above 12 and 25 and the hunting blessing.
- 68099 case 801 adds modifiers. 62546 adds OSL 135 hex and rolls against difficulty three via 5fca4. Reroll equal results, except two one-sided dice use a coin. Store the positive difference at OSL 11 hex. The preview models the regular contest with ScummVM randomness. It omits forced results, treasures, temporary effects and person selection side effects. The only active treasure in this snapshot is 13. Random state is copied with the response and committed only after validation.
- On success 707 480 4022 1002 481 calls 72f9f. Variable 22 hex contains tagged clan 7ff30001. 44c3b transfers up to two active warriors to wounded, with 43e01 limiting patrols. This changes availability without changing population. 9b00 via 27640 and 30dd0 adds variable 60 hex (two) to the food supply. Failure jumps to word 99 without either change.

### Visitors from Ralios

476 at 0xda0d2 has directory predicate 685 at word 0x6ce. 78809 and 0ef20 require a positive signed short at clan +4ce (snapshot byte 20607, zero) or year 1361 and later. Use --boot-param=476 for an explicit early test. Do not count this as a random encounter in 1330.

The first answer asks for myths. c700 via 27850 and 30ec0 changes magic by minus five. Driving the visitors away instead subtracts an active warrior and six cattle via a400 and 8a00. Unlike wounding, losing a warrior reduces total population. Hospitality subtracts three cattle. Gifts still need treasure 61f via 74d09 and 028b1. Later choices need typed assignments and other functions. The bottom of long choice lists can clip.

This preview exposed a stale state bug. Preparation happened before the first livestock action. On the initial trial, asking for myths rolled 681 cattle and 669 food back to 800 and 550. Re-read the live clan fields when answering, preserving the program, remaining choices and any suspended picker.

In the corrected preview, asking for myths kept 681 cattle and 669 food with zero magic. Driving them off in a separate run left 675 cattle, 669 food, nine active warriors, five magic and 772 people.

## Travelers and news

All seven opening answers of 476 have now been exercised across the previews. The four ritual answers to 477 are covered below in [Divination](#divination). These are ScummVM input tests and static Ghidra findings for the Windows original identified above. Addresses below are Opal.r32 x86 RVAs, project positions are file bytes and scene program positions are zero-based words. No retail comparison here.

To reproduce, add `--boot-param=476` to a fresh start. Skip setup, use the default clan, finish the opening allocations and commit one cattle slaughter on Food. This bypasses date eligibility. The preview is useful precisely because the normal selector should reject these visitors in 1330. Long panels now estimate wrapped line heights separately for the introduction and answers, leaving room for the last row. Compare the sizing routine at 9030c. All seven fit in the tested English panel.

### Two gifts

In scenes.dat 476 (0xda0d2), words 79 and 178 contain `61f 480 1052 481`. The literal is ID 82. Word 194 instead uses 1044 for ID 68. Follow 74d09 through 028b1 to 94cdf. Both increment ownership without a further item-specific action in that path. Stage grants until the answer commits. Other grants can have effects and remain unsupported.

The snapshot has a count at decimal 20125 followed at 20127 by 120 pairs (94a01, 94a30). Read signed quantities and skip auxiliary values. 94ca1 tests positive ownership and 94c50 counts distinct items. KODP5182.mxx 739e37 at 0x1abfe33 reads treasuretext and treasurecount. 09a78 lists names in ID order with carriage returns. 098d9 maps a one-based owned row to 9468c for detail, including repeated quantities. Name and description pointers use 100d64 and 100f44 plus four times the ID.

* Give gifts. Goods fell from 140 to 130. Open Trade and click the second row. Ralian Jewelry followed Blacktail the Bull and opened a description.
* Tell them about Kero Fin. Take the ice and press Proceed. Six choices remain. Hospitality then reduced cattle from 681 to 678.
* Treasure powers, special acquisitions, long-name layout and the rest of Trade still need verification.

### Two clocks

Answer five starts at 103. `440 4132 800 601` assigns true (6311b and 67ca4). Then `205 1dd 1ff6` schedules 477 with signed twelve-bit delay −10. 661ff and 8e438 preserve the sign. 68ff0 receives result 2. See 8eff3 field +8, 8bbfb for smallest delay and 8e266 for due at or below zero. The player queues absolute deadlines, processing the earliest due entry first via SceneDone and checkOtherScenes. Positive season counts use eleven ticks per five seasons, two per remainder season and one extra when the remainder crosses position 11 (37500). Special delay sentinels and wider queue priorities remain open.

477 at 0xdb302 (fffe) opened immediately with five choices. Declining returned to Sea with 669 cattle from 681. The investigation continued on the other four paths from 6f2 (721ca), b100 (42f61), 70e (78215), 647 (7de8c) or 65b (7976f), 836 and 735 (750ab, virtual +34). The initial question was whether b100 creates a person. The answer depends on the clan.

### Seven warriors and a volunteer

Answer six reaches 670 at 119. 73dd8 requests picker 28 via 7348b. See 2f678 for the variable maximum. KODP5182.mxx 74f7a5 at 0x328d8c9 launches the sliders and 74f8cd at 0x32ce9d5 reads mounted and foot counts (decimal 89 and 87). 8ea3a sums them. 6ec via 71ac5 withdraws both, saves counts to 79 and 7d hex and clears 57 and 59. Horse changes use a300 (276c0, 08d7a). Choose three mounted and four on foot, then Proceed. 678 calls 74252 for picker 21.

* No companion. Saga recorded seven warriors and the reward was ID 82.
* Yes. Word 143 reaches 66a (73a10). Follow 71f (775a0), 4326a and 7e561 to picker 7. Script 53a738 at 0x37f832a sets sort order 3. In opal.mfx 138cad at 0x14bd94 reads sortedleaders (4441a and 4472f). Select the first portrait. Script 542708 at 0x37f9bf2 reads alltext. Skill tiers follow 7a5c9, 7d56f and 7e68a. Advanced traits are incomplete. The tested leader was ID 8. 75930 tags a person with 7ff20000 and E810 via 67ca4, 70d3d and 7e455 marks them away.

Word 171, `205 1de 1007`, scheduled 478 at tick 14645 from 14630. **Assisted test** advanced 14 ticks privately and committed the next livestock action. No time skip ships. 478 at 0xdc086 has marker fff0. 8e792 maps it to −2, handled by 6cc0a7 at 0x477b1. 721 via 7779c selects a magic speaker. See 524cf, 671a5 and 670f2 for division and bounds. Seven warriors yielded four magic, raising five to nine. 719 through 771e6, 7d169 and 426fb removes the absent companion. Population reached 765 with seven active weaponthanes. Closing news and returning to Trade still showed Ralian Jewelry. This verifies delivery and effects under acceleration. Fractional arithmetic and succession remain open. See the subsequent [ordinary turn test](#a-year-on-the-clock).

Two v2 engine failures were visible along the way. Returning from the leader picker left the encounter on the return stack. Closing the result reopened it. Runtime::executeHighLevelSceneReturn now consumes the copied destination in v2, letting the next return reach Food. Separately 745553 at 0x2cebf39 needed mediasize for newsScrSm (744fd1). ImageElement::readAttribute now supplies cached image dimensions in v2. The news panel moved from the left edge to the center. Earlier players keep their previous behavior.

Regression checks in the diagnostic player included a natural seed 839 hunt (eight active, two wounded, 773 total), Greenwing in Saga via explicit 646 and the bottom answer on 476. The production build passed seven isolated Windows startup checks.

## Divination

Use the same GOG original and hashes as above. Set `--boot-param=476 --random-seed=93`, skip setup, allocate one point each to Crops and Herds and commit the first cattle slaughter (drag 344,154 to 354,154 in 640×480). Choose answer five. It leads directly into 477, scenes.dat 0xdb302. This is a forced early visit with ordinary mouse input in the diagnostic player. The following observations are from four independent starts. Close the result before checking magic and open Trade to check ownership.

| 477 answer | Entry word | Officiant and result | Magic from 5 | Ralian Jewelry |
|---|---:|---|---:|---|
| 2, Lhankor Mhy | 29 | Randella, failure | 3 | No |
| 3, request gift first | 82 | Randella, success | 4 | Yes |
| 4, Orlanth | 103 | Harmast, success | 4 | No |
| 5, request gift first | 163 | Harmast, success | 4 | Yes |

All four returned to management with 681 cattle. Answer one, previously checked, declines for twelve cattle. The gift paths stage item 82 and set a variable to two, then 405 discards a return address and 402 jumps into the corresponding ungifted path. Only the flat form is handled. General subroutine stacks are still open.

### Reading the roll

Static x86 Ghidra findings, Opal.r32 RVAs. The following distinctions matter for implementing another encounter.

* 6f2 at 721ca spends two magic at five or more, one at one through four, otherwise none. At zero the modifier is zero. Negative reserves give −1 down to −4, then −2. Success adds one magic back through the scene program.
* b100 goes through 6e8c0 case 31 hex to 42f61. For the player, 439f5 chooses a random available ring specialist with deity bit 0800. Fallback 40852 and 457b0 compare Custom specialists on the ring and in the clan, preferring the ring on ties. The apparent person constructor belongs to another clan branch. For 70e at 78215, search the ring for an active worshipper matching 8000 with skill six, then relax the mask. The original compares to the truncated previous best. The exceptional empty-ring fallback to 78025 remains unsupported.
* 647 via 789a0 and 7de8c gives the officiant's Magic skill. 65b via 7976f adds divination effects. 68099 recursively groups higher operator nibbles first. At word 44 the form is `6 836 bonus 840 gift`, so gift increases the acting score. At 125 it is `4 840 gift 836 bonus`, so gift increases the opposing die. 836 sets the modifier and preserves its left operand. 801 calls 62546. This is the starting inventory subset. Bound treasure 22 and later campaign modifiers are unverified.
* 735 at 750ab calls virtual slot +34. The base table at b8200 leads to a zero return. The player constructor 7ecd0 installs b8928, dispatching to 85bd7. Mask 8000 and count one raise myth 9 or 5 to level two, choosing randomly if both are eligible. 85eeb reads fifteen signed shorts at default.Opal byte 20708 after the counted list at 20615 (92648) and the player fields. Both myths already have level two here. The outcome is consistent with no new myth. The lower-level branches have only static evidence.
* Story substitutions use 01 40 03 or 01 40 0f to name the selected person. The tested English text uses 04 for the possessive and 06 for the subject. At reference 296 hex the first possessive is literal English, followed by dynamic 06. That explains the mixed pronouns on the successful Randella path. Preserve the data. Retail wording and exact random parity remain unverified.

## A year on the clock

Start the same preview, choose answer six, send three mounted and four on foot, choose Yes and select the first candidate. After the story, commit another slaughter, turn away the visitors in 646 and continue one livestock transaction per action. From the third action onward drag the cattle slider from 344,154 to 349,154. At Sacred Time press Proceed on both screens without spending more magic, then return to Food.

Fifteen livestock actions total plus the Sacred Time transition reached Earth 1331. The initial preview bypassed 476 eligibility. **No clock or queue edits** were used. News 478 arrived with 765 people, seven active weaponthanes and nine magic. Trade still listed Ralian Jewelry. This reproduces the earlier accelerated result through a real year boundary. It tests the scheduling path in a partial simulation. The long adoption delay, competing deadlines and the full annual economy still need tests.

### The annual report

The first run showed the founding account again after ten actions. ClanServer.recap in 4999a calls 86b5c. The original distinguishes founding from the annual report via +5ed. In 7f11c it stores prior cattle at +d32, horses at +d38, population at +d3c and sheep at +d3e. 7a03c formats negative differences as fewer and zero or positive differences as more. Use the matched text fragments at f0a18, f0a24 and f3900 through f395c, with singular person and horse for an absolute difference of one. The first implementation took its snapshot on entry to Sea. See the corrected timing below. It updates the report on entry to Sacred Time.

In the repeat the panel showed seven fewer people, 488 fewer cattle, three fewer horses and zero more sheep. The noble was still away. The later news reduced population by one more. That build omitted unmodeled births, initiations and food totals. Two nonblocking music failures remain in KODP5182.mxx. At 0x74d24, 1285fee assigns incoming data to the sound asset and receives a non-string. At 0x704b1, 59fb76 cannot resolve SeaSeason03 on the following Sea turn. Check the senders and the catalog before changing sound assignment.

After closing 478, commit five more transactions with the same short drag. Sacred Time 1331 now reports one fewer person, 157 fewer cattle and no change in horses or sheep. That is 312 to 155 cattle in the second year alone. Continue without spending magic. Sea 1332 Population showed 411 farmers, seven weaponthanes, 29 nobles and 765 total. Saga still showed the escort and Leika in 1330. The first 50 words of 478 contain 211 for the news and no 212 or 213 to append a history entry. Annual filler remains unimplemented. This is a calendar and state check in one session, not a save round trip.

## Feeding the clan

This supersedes the calendar-only results above. Windows GOG original, MD5 of Opal.r32 cea51ef139fa9dc7e435bcc4cc122177, default.Opal 9d607d0591dd734c510676bb5e554515 and KODP5182.mxx 4aeabfae18f90f8caf669c6dd0b07164. Hex addresses below are x86 Ghidra RVAs in the plug-in. Decimal file positions are in default.Opal. These are static findings checked against ScummVM play, with no retail runtime comparison in this pass.

### Which year gets the food?

5f413 calls the player before incrementing time. Follow the +8 slot of b8928 to 7f11c. Leaving tick zero modulo eleven saves holdings and clears crafted goods (+5ea), eaten (+5ee), produced (+5f0), spoiled (+5f2) and births (+d26). +d24 holds the current initiation count at Sacred Time. +5ed distinguishes founding, initially ff at 20639. The actual work in 31e25 uses the *arriving* slot via 0bd10, 374e0 and 37520. The starting big-endian words at 18 and 20 are 14629 and 7. Entering the first Sea turn already feeds people and breeds animals. Resetting on arrival would charge that turn to the wrong report. 86b5c builds the paragraphs from separate counters and strings around f3888–f3a38.

* 344a2 distributes labor between fields and herds. Count farmers and three quarters of thralls, with a blessing adjustment. Budget 2.5 workers per acre plus stock workers at one per 28 cattle, 25 horses, 56 pigs and 140 sheep. 36bb9 and 36bde supply teams from 0.33 times cattle. Accumulate two Sea turns of workers and teams plus one worker in first Fire. In both Earth turns 34f51 and 31160 use the worse of staffing and draft capacity, then current labor. Quality 1 halves yield, 7 adds half, otherwise multiply by 0.8 plus quality/20. Each turn takes half of rounded yield. Dark rolls the next forecast (827a4).
* 31869 and 31ab7 spread herd and hunting estimates over eleven turns. 830af and 35964 credit production. Slaughter in KODP5182.mxx at 0x1495e04, GUID 72d871, writes stock directly via 4c821 and 01770. Adding that meat to production too would overstate the harvest. 33cd0 covers herd growth in Sea and Storm.
* 3357b takes rounded population/11 and then extra rations for nobles and weaponthanes, each rounded group size/5, capped by stores. 825a6 and 35404 count what was eaten. 33b6a and 88874 spoil a truncated fraction of the remainder, base 0.16/11 with reductions for treasure 68 and blessings.
* 612a7 and 0ecb0 test each adult on a fed turn. Base probability 0.07/11 plus 0.0015 per Children point, modified by blessings and gated by variable 0xd0. Compare draws against the truncated rate times 32768. 862e6 and 36a2c credit newborns. Fifteen big-endian counts at 15339 initially hold twenty each. 861f5 and 36315 shift them at Sacred Time. Roll for each oldest child against thresholds 4, 20 and 30 for noble, hunter and crafter households, otherwise farmer. Test hunter and craft capacity once before distributing the group. Only births increase the total.

### The other two lines

3474f uses signed industry bytes at 18067. 82ae1 counts gross craft output. Wool and upkeep also change goods in 33459–33567 and 33bd9. Market revenue follows 34f87 and 8978a. The starting annual market runs in Fire. 372d9, 35423 and 36a4b distinguish annual, seasonal and weekly markets at one, four and eight partners.

0a304 and 0a08a serialize keyed relations. At 18086 + 39 times index, bytes +12 and +13 indicate trading and the name marker. Starting partners are 17 Orladnast, 19 Jenestni and 25 Undaroli. 09296 and 54658 sort names, 0919b and 084be resolve one-based selections. In KODP5182.mxx see 739782 at 0x1ac2763 and 7377bd at 0x1ac6625. Selecting Jenestni shows the underline and reads shortinfo without the former script error. Mode zero in 03c69 reports tribute and feud or alliance, empty for all three. Map recentering still fails at 739264, 0x1ac8081, on indexed clancenter. Also trace cropsize, trade and tribenames before judging route graphics.

### Replay

Repeat [the volunteer route](#a-year-on-the-clock) with diagnostic seed 93 and the explicit 476 preview. Use twenty transactions and two Sacred Time transitions. No time or stock edits. These are reproducibility targets for this player, not expected retail random numbers.

| Sacred Time | Babies | Initiated | Net people | Produced | Eaten | Spoiled | Crafted | Market |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1330 | 24 | 20 | +24 | 1323 | 781 | 167 | 38 | 2 |
| 1331 | 27 | 20 | +26 | 839 | 802 | 171 | 40 | 2 |

Sea 1330 started at 779 people including 306 children. The seven escorts left before the snapshot. At Sacred Time there were 796 people and 1351 food. Sea 1331 showed 310 children (306 + 24 − 20). News 478 arrived in Earth 1331 with 803 people and nine magic. The loss of the volunteer explains the second year's difference of one. Sea 1332 showed 442 farmers, 322 children, seven weaponthanes, 29 nobles, 13 crafters and 14 hunters, totaling 827. Trade showed all three partners, an annual market and Ralian Jewelry.

The seasonal random stream is independent. Forecasts, blessing sources, herd and hunt yields, recruitment bonuses, market modifiers and upkeep are partial. Relations are initialized from the kit. Test food shortage next at 335ba and 41c02, including encounter 0x47. The current player limits meals to stock and suppresses ordinary births on a short main ration. Sickness and deaths still need their own handling. Check allocation rollover, temple costs, omens, history, audio and persistence separately.

## When the grain runs out

Windows GOG original, same Opal.r32, kit and project hashes as [Feeding the clan](#feeding-the-clan). The earlier shortage limitation and annual figures describe the previous build. These are static Ghidra findings and controlled ScummVM runs. No changes to the game files.

### One missing meal

At x86 RVA 335ba the comparison is strictly against the main ration. The extra portions for nobles and warriors do not count toward the shortfall. For a positive deficit D, deaths are max(0, floor(D/2) − 1). 424e1 sums the fifteen age bands. 43b63 removes up to half the deaths from them, one from each occupied band, youngest first, repeating if necessary. The rest come from sick adults, wounded adults and finally healthy adults. A further D minus deaths fall ill. The normal birth roll is skipped.

41c02 draws against initial weights in farmer, weaponthane, noble household, crafter, hunter and thrall order. A depleted group falls back to farmers. Our bounded fallback uses a remaining group if the farmers are depleted too. Named leaders are kept separate. 44018 and 44e6c distinguish ordinary households from named people. 43e01 trims patrols after losses. Earlier in 31e25 the reverse transfers heal a base three sick and four wounded, modified by magic, blessings and temple coverage. 0e980 checks the three masks at +64, +274 and +2e0 (decimal file positions 15403, 20004 and 20112). 3be4f also tests +14a at 18074 for production. The starting 0x40 at 20004 was missing from the earlier herd estimate.

337c2–337f5 store deaths and new sickness in variables ef and f0 and request scene 71 with delay −1. The script is at 0x4b0b6 in scenes.dat (MD5 eb95fd2411d3a935c4491b70a23bd97c). Its 204, 721, 480, 71d, 1007, 481 sequence selects a speaker. See 6311b, 4326a and 7779c for ring candidates, fallback and highest skill. Compare script 478's 713, which starts with the full list. Read numeric text substitutions from campaign values as well as staged writes. 66090, 51422 and 5365e explain the 608 constant with a signed whole part and 16 fractional bits. 70413 case 2d stores an integer via 53621 and 376c0. The script variable keeps the fractional remainder. 68099 case 851 divides morale. This is a subset of the script language.

### Controlled replay

In a private diagnostic build only, seed 93, set available food immediately before the first main meal to the values below. Keep the initial population at 773 and children at 300. Use the same opening allocations as the volunteer route. There is no shortage switch in the distributed patch.

| Stock at meal | Deaths | Sick | Total | Children |
|---:|---:|---:|---:|---:|
| 70 | 0 | 0 | 779 | 306 |
| 69 | 0 | 1 | 773 | 300 |
| 66 | 1 | 3 | 772 | 300 |
| 0 | 34 | 36 | 739 | 283 |

Open Food and slaughter with the longer drag. The last three cases showed the corresponding singular or plural news from the shipped script. The first attempt at zero stock restored the old food and cattle on opening the report. After closing it the next meal saw only 13 food and killed another 26 people. News now evaluates against live holdings at presentation. The corrected panel showed 121 food and 692 cattle. Closing it left 133 before the next main ration of 67, with 33 still sick. All three sick recovered in the one-death case. Recheck long famines with depleted occupations, multiple queued reports, named casualties and background illness before claiming full health simulation.

## Putting trade on the map

Windows GOG original, same hashes as above. The map and its ownership have different byte orders. 558b4 hands map.opm (MD5 8ab63302266d5f38829313c4abe8f6f2) to 5dc70. Read a little-endian count of 122. For each region read six little-endian words for width, height, left, top and a local point. Skip a byte-counted name, four bytes, a word-counted adjacency list and a monochrome mask with two bytes per sixteen pixels rounded up per row. The last region ends at byte 95369. 5dbe0 reads the matching big-endian count at 76094 in default.Opal followed by 122 owner IDs. Add the local point to the origin, then average by owner with integer division (5d4a0).

In KODP5182.mxx the GUID words at 0x1ac7c65 and 0x1ac8947 identify bigMap 73414d and unMap 738223. The first MapFunks name here is at 0x1ac7cc8. Both images are 780 by 826. Scripts 72bc2a and 730fd1 write cropSize and synchronize scrollOffset. Keep the original image size for scrolling. Crop the visible area to 258 by 212 at (372,130). The API returns points for clanCenter and clanCenter[index] (58ecb). The home clan is 1. Nonpositive indices use home.

In Trade, leave Routes checked, then select the first and third rows. The expected offsets are half the viewport minus the selected center.

| Selection | Center | Offset |
|---|---|---|
| Home | 528,517 | −399,−411 |
| Jenestni | 507,452 | −378,−346 |
| Undaroli | 583,679 | −454,−573 |

The first test panned correctly but drew no routes. The existing modifier draw hook ran only on empty graphics. Call it after image blitting too, clipped and translated with the image. 5a655 stores the trade flag at +22. 593ef checks the trading relation and joins the two centers via MoveToEx and LineTo. Routes now disappear and reappear with the checkbox. Green strips remain along the left and bottom near miniMapFrame 73927c. Tribe names have flag storage only. Neither tribe rendering nor the full regional shading and exploration rules have been reproduced.

### The Mission button

Select Jenestni, then press Mission. Previously 738afb (GUID word at 0x1ac7811) repeatedly failed on clanCount. In 4999a follow 040bf and 06a98. ClanServer uses one alphabetical list for the count, names and one-based knownClan IDs. Keep SceneServer's encounter picker order separate. The marker is a separate flag. Mode two in 03c69 adds favors from signed relation +4 when there is no feud or alliance. Clan biographies and tribe details remain incomplete.

* 732bbd (0x1cb50b5) requests leader[22]. 40f91 calls 448e7 with −5. Compare skill two (7ce17), including the relevant blessing, a ten-point deity bonus for 0x200 and a twenty-point penalty for the reference in variable 0x450. The current model covers available founding candidates, without the later king restriction.
* 735662 (0x1cc72fc) and 738c9b (0x1cc8397) contain double 60. Housecarls and muster use the negative tens digit as the assignment type. 26e49 and 26d75 cap caravan guards at two active weaponthanes and nine foot guards from half the farmers. The 50 and 80 cases are implemented but untested. At 735407 (0x1cbd57c), 4a650 calls 0e920 to read a feud. TradeOK negates 30c80, the relation trade byte.
* 73645c (0x1cb8171) writes SceneServer.oslVariable. At 91a2d, 758d1 encodes clan IDs in slots 33, 99 and 100 with tag 7ff3. Invalid clan references clear to zero. Other assignments use integer conversion (67e8a). Keep the staged escort inputs for picker 28. 80e6f produces the empty caravan message when no type −6 missions are active.

On seed 93, open Trade from the first Population screen, select Jenestni, then Mission. The form shows Karendra, two mounted guards, nine foot guards, the favor owed to us and no caravans. Choose Sell cattle and Buy food, then Send. The last diagnostic logged writes to 33, 12, 7, 20, 3, 89 and 87 in order. The proxy failure comes after those writes. The last assignment in 73645c is doResponse with a constant six and negation. Component::respond rejects nonpositive slots. The separate 738bec still advances the turn and 733361 returns to Trade. **Do not count this as a dispatched caravan.**

The next implementation boundary is 91a2d → 8d00c, which treats negative responses as missions. For −6 follow 3ffa8, read leader, destination, goal, guard counts, horse availability and size, then 3f6f4 and only on success 40360 → 305a0. Beware the misleading SendMission symbol at 406f4 in this binary. Check the raw caller. Establish departure costs and leader absence, ensure a rejected order cannot debit twice, check the enroute text, then trace retrieval of the negative queue item, losses, payment and return before enabling a complete transaction. The menu accepts orders today but can spend a turn without sending anything.

### Regression checkpoint

The repeat of the assisted travelers route after the temple and news corrections gave 1336 produced, 781 eaten and 169 spoiled in 1330, then 852, 802 and 198 in 1331. The two birth and initiation pairs remained 24/20 and 27/20. News 478 arrived in Earth 1331 with 803 people. Sea 1332 had 827 people, 151 cattle, 261 goods and 1212 food. These figures supersede the prior build, including the stale holdings during news. This run preceded the mission form changes. Seven isolated Windows starts passed on the final player. Full earlier-game playthroughs and retail comparisons were not run.

## A caravan comes home

This supersedes the Send failure above. **Use Sell / Buy with ordinary cargo.** In Sea 1330 open Trade, select the Jenestni, open Mission and leave the proposed leader, escort and medium size alone. Check Sell cattle and Buy food. Send. Reopen Mission to check the destination and available personnel. Close it, go to Food and confirm a small slaughter. Dismiss the report and check the next season. The management action has its own cost, so compare the figures at each stage.

### What the original plug-in does

Ghidra, Windows x86 Opal.r32 MD5 `cea51ef139fa9dc7e435bcc4cc122177`, RVAs in hex. These are static observations. The runs below used ScummVM.

* KODP5182.mxx 73645c at 0x1cb8171 wrote decimal slots 33, 12, 7, 20, 3, 89 and 87. Our order was 0x7ff30013, 10, 12, 0, 2, 2, 9. At 91a2d → 8d00c the signed response −6 selects a mission. At 3f6f4 the 36-byte record holds the leader and target at +0/+2, goal +4, delay +8, mounted guards, mounts and foot guards +10/+12/+14, four cargo counts +16 through +22, size +24 and treasure +30. Status 16 takes the leader out of circulation. The clan lends the escort and horses and pays for the cargo immediately.
* Buy flags in cattle, food, goods and horse order are 2, 8, 32 and 128. Sale flags are twice those values. Table b8100 caps a small load at 25, 25, 20 and 4 respectively. Double for medium and double again for large. Keep the order separate from mutable script variables. 40360 → 8f073 puts the mission in a 48-byte queue entry. 5f413 → 62c60 ages entries. 8bbfb and 8e266 → 8f710 → 3e9f3 select due work and restore the party. 80e6f formats the status.
* 3c2fc prices cows and goods at one, food at half and horses at four in ordinary trade. The contest at 3ca08 uses the leader's second skill, office and blessings against difficulty four (five for clan 23). 62546 supplies the margin, worth 7.5 percent per point. Allocate in rounds of goods, cattle, food and horses. A partial deal refunds unused value in goods, food, cattle and horse order. A failed deal returns everything.
* Windows default.Opal MD5 `9d607d0591dd734c510676bb5e554515`. Jenestni starts at decimal 39902. Relative BE16 fields include cattle +6, children +16 through +44, cropland +60, food +74, goods +78, horses +88, weaponthanes +90 and the name length +206. Noble count follows the name. The plural length follows 21 bytes after the start of that count. Use 370ed, 3715e, 371f3 and 3722e for opening surpluses. The player tracks exchanges against that opening balance. Neighboring clans do not yet run independent economies.
* Windows scenes.dat MD5 `eb95fd2411d3a935c4491b70a23bd97c`. Scene 136 at 0x7cee2 chooses the person in 4049 with opcode 204. PC 0x11 introduces the clan with c521. PC 0xa5 reads the receipt from 409f followed by the history line. The player handles this branch directly. On the first run the correct receipt appeared under Orlev because the speaker was unset. The repeat showed Karendra. Dismissing news records history without applying the trade a second time.
* 272c0 derives season four from ticks six and seven. 3f6f4 compares a three-sided roll with a threshold normally two, one when variable 0x86 is six, adjusted for exceptional weather. A blocked order gets goal −1 and delay zero. 3e9f3 returns its load. Scene 140 at 0x80d30 uses a person reference and a random assignment to select one of three messages. It runs through the news interpreter.

### Player checks

* Seed 93, ordinary controls. Departure tick 14630 left 762 cattle, 48 horses and 767 people. The Mission form offered Rastoron and named the Jenestni. At 14631 the slaughter and trade together left 705 cattle, 558 food, 50 horses and 779 people. The receipt accounted for 50 cattle sold and 92 bushels bought. Karendra and the empty caravan status returned in Fire.
* Two successive Sends in Fire kept different leaders and orders. Karendra exchanged 20 goods for five cows and four horses with the Anzarni while Rastoron was away. He subsequently exchanged 50 food for 23 goods with the Greenwings.
* In a separate continuation send a large load of goods to the Anzarni for cattle twice. Of 80 goods, 25 paid for the available 31 cattle and 55 came back. The next order recovered all 80. This exercises both refund paths and market persistence.
* Assisted travelers start, seed 93, six ordinary actions to Dark. The avalanche report restored 380 → 430 cattle, 45 → 47 horses and 775 → 787 people on tick 14636 itself. A separate two-year volunteer regression reached Sea 1332 with 827 people, 1212 food, 151 cattle and 261 goods.

### Limits

The player services a due caravan before requesting random news when the report slot is free. This models ordinary trips and the immediate weather return. Check simultaneous news and annual boundaries against retail. The ambush fork near the start of 3c2fc (138/143 and 3f602), lost leaders, route negotiation, treasure orders, unusual prices and partner blessings, gossip and subsequent diplomatic effects remain open. No risk of ambush is simulated yet. The UI can spend a turn on an unsupported order. No campaign saves or retail comparison in this pass.

## The road to market

This supersedes the ambush, route and treasure limits in [A caravan comes home](#a-caravan-comes-home). The implementation covers the following Windows paths in the GOG original. The executable evidence below is static Ghidra analysis, with offsets relative to the x86 Opal.r32 image (MD5 `cea51ef139fa9dc7e435bcc4cc122177`). The scene positions are absolute offsets in scenes.dat (MD5 `eb95fd2411d3a935c4491b70a23bd97c`), followed by word indices within a scene. All play observations are from ScummVM. No comparison with a running retail player this round.

### The interrupted order

* At 3c2fc compare the sum of foot and mounted guards minus variable 80 with a d10. A strictly smaller value can intercept a caravan. The second test uses 04a89 (feuding relations) and a d9. The usual independent attackers lead to 138 at 0x7e35e. A clan attack leads to 143 at 0x821be with the attacker in slot 99. The original transfers the captured assets to the attacking clan. See [the follow-up](#who-is-on-the-road) for selection, initial credit and outstanding accounting questions.
* 3f602 copies nine words of 32 bits and exports the guards to decimal slots 87/89, cargo to 85/130/88/131 and the treasure to 162. 62f dispatches to 3e8ff. It requeues the **remaining** cargo with delay −50, which suppresses a second roll on this leg. The player represents that as an immediately due, already defended order. There is no second purchase of cargo.
* 138 offers passage at 0x71 only for material cargo. Its other choices start at 0xd7, 0x196 and 0x1e6. Keep their identities when the passage option is missing or a failed negotiation removes it. 71ac5 and 72dfe draw deaths and wounds without replacement from the remaining escort. 789a0 resolves the leader tests. Effects on the leader's personal health and special equipment are incomplete.
* The original posts type −12. Returning 1 produced a missing art banner because the game tried to load a picture into the full-screen story scene. The correct destination is f16682, interactiveNews. SceneServer.newsresponseh at 9030c measures a 244-pixel column. At 91a2d Continue calls 8e5da. A final Proceed must finish the script. Treating it as another response sent a successful defender back to bargain with the same outlaws.

### Treasure orders

* Buy writes 512 to goal 7. Sell writes 1024 with a **one-based list row** in variable 20. 3f6f4 enumerates owned IDs, reserves one at departure and 3c2fc returns it before the meeting. The ordinary clan negotiation is scene 100 at 0x67f6e. The offer is a separate transaction from the travel.
* 949d3 reads the global pool. At decimal 13727 in default.Opal (MD5 `9d607d0591dd734c510676bb5e554515`) the BE16 count is 19, followed by 120 quantities matching 94803. 75d4e, 94a75 and 94aff fill an understocked partner and select an item. Preserve remaining stock between meetings. 7253b assigns price modifiers. 768eb determines the article. Read names and explanations through the installed plug-in's tables.
* At word 0x1c0, 675 → 74181 → 7348b opens picker 16 and returns result 4. The player writes cattle and goods to 85 and 88, then clears SceneServer.value before Continue. A diagnostic logged destination 19 before the picker and value 0 after it. Reusing this value for the destination stopped the first purchase. Restore the destination from the order. Decline, swap and sell are at 0x2a7, 0x2b8 and 0x386. A sale opens Accept, Decline and, if funds permit, Dicker. Rebind the tagged person on later responses to avoid displaying a raw integer instead of the trader's name.
* This is a bounded translation of the three mission scripts using the existing response, news, text and resource interfaces. It does not implement all their opcodes for unrelated scenes. Rival chiefs are not generated, so the optional name is omitted. Partner personalities, advice, duck traders, unique treasure redirections (910), some bargaining modifiers and later use of the acquired items still need work.

### Permanent routes

Goal 1 takes scene 136 at 0x7cee2 through word 0x1c. 044e9 and 0493d split the signed favor balance. 0eed0 reads the relation word at +28. d200 adds the last five signed industry bytes, including negative values at founding. 6c83f filters existing partners. The script reduces difficulty for fewer than four partners, then 62546 also adds variable 0x135 to the acting die. 5fca4 returns zero for a nonpositive die. Raising the opposing die to one made some starting negotiations impossible. The true branch writes a221 at word 0x7a. Update both the relation and the sorted partner list used for the route overlay, market tier and craft capacity. An unsuccessful proposal can still earn a small profit. A positive goods delta alone cannot prove success.

### Trade replay

Use the original Windows files with the debug input driver or the Windows playtest. Start a new clan, Skip All and Play. Open Trade, then Mission without preselecting a partner. Select a destination in the Mission list and send the order. Advance with the Food action from [the previous trace](#a-caravan-comes-home). For automated verification we used fixed seeds, ordinary clicks and fresh profiles, with no mission injection, forced outcomes or edits to the original files.

| Seed | Order | What to check |
| --- | --- | --- |
| 16 | Greenwing, Establish Route | Eonislara obtained agreement. In Fire the alphabetized Trade list had four partners, Greenwing could be selected, and the market read Seasonal. Close Mission, take another action and return to Trade. All four and Seasonal persisted. |
| 93 | Jenestni, medium cattle for food, three riders and three foot, Protect | The panel named the outlaws and offered four actions. Proceed returned to Food. One order took 50 cattle out. The defense changed food from 467 to 551 with no second cattle charge. The next action displayed Karendra's receipt for 84 bushels. The food screen includes normal rations. |
| 93 | Jenestni, Buy Treasure | On the earlier diagnostic the slider wrote 146 cattle and zero goods. The final replay reduced cattle from 751 to 605. Both Blacktail and Voriof's Flute appeared in Trade. |
| 93 | Jenestni, Sell Treasure | Select the selling checkbox once. Blacktail highlights automatically. An early run accepted 35 goods. Dicker on the final run raised the price to 55 and returned to Trade with 221 goods and no bull. A separate diagnostic exchanged the bull for the flute and left only the flute. |

Three more fresh seed 93 trips used the same 3/3 escort. Bargaining cost 15 cattle and the receipt showed 35 traded for 58 food. Attacking produced a wound report and returned all 50 cattle (755 after the action). Saving the party abandoned the load (705 after the action). Both returned to management. The injury text alone does not establish that the leader's wound persists.

The original year-end music warning still appears during founding. The four final traces showed no other MiniScript errors. The intermediate two-year assisted travelers check still reached Sea 1332 with 827 people, 151 cattle, 1212 food and 261 goods. The production build passed seven isolated Windows startups. These tests do not establish retail odds, coverage of every consequence, persistence across process restarts or full playability.

## Who is on the road?

Original Windows x86 Opal.r32, MD5 cea51ef139fa9dc7e435bcc4cc122177. Addresses below are RVAs. These are Ghidra observations and ScummVM replays. The seeds reproduce our player, not retail odds.

### Picking an attacker

- 3c2fc compares riders plus foot minus danger (variable 80) with a ten-sided roll. For an interception, 04a89 counts feuds. A nine-sided roll below that count opens the clan branch. Variable 420 can force an interception, with 66 for bandits or 67 for clans. A road with no candidate falls back to bandits.
- At 3c443 follow the call to 5d220, despite the misleading assignment operator label. 5e5a0 uses the mean map anchors of the two clans. 5dc70 builds each anchor from the region origin plus its local point (+1e/+20), runtime owner at +4a, taken from the corresponding kit entry. map.opm MD5 8ab63302266d5f38829313c4abe8f6f2. Check the floating point comparisons from 5e830. Center the rectangle on the midpoint, expand each short dimension to 100 and accept anchors inside it less than 100 units from the line. We use a cross product to avoid division on vertical roads. Exact vertical and boundary cases need original-player comparisons.
- Exclude endpoints and require a contacted, active neighbor. Follow 5d3d7 through 0c8e0 and 0dd90. In default.Opal (MD5 9d607d0591dd734c510676bb5e554515) the player relation key for clan N starts at 18086 + 39 × (N − 2). 0a304 → 0a08a reads memory offset +14 last as a signed word at key +37. Consequently memory +28 (decimal, cf21) comes from key +25, correcting our earlier +30. Clans 23 and 26 have values 3 and 5.
- 09e1b minimizes attitude plus 1000 for nonnegative attitudes, minus 5000 for a feud, plus 6000 for an alliance, minus 50 times cf21. Equal scores currently keep the first neighbor. Feuds can bring about a raid even on a road without a feuding clan.
- 3c2fc credits cargo to the intercepting clan before the response in scene 143 (scenes.dat MD5 eb95fd2411d3a935c4491b70a23bd97c, offset 0x821be). This models that initial transfer. Later counter-transfers, especially recovery of a unique item after a successful defense, need verification.

### A wounded trader at home

The failed attack branches in 138 and 143 (word indices 0x111 and 0xc6) invoke 722. Follow 6311b → 77b2d → 77ee0 / 7e53e. The person comes from slot 73. Integer conversion (53621) on the positive die plus half gives one or two, doubled into the timer at +0x72. 31e25 → 7c458 → 7d3c1 decrements it on each elapsed step, with an extra decrement for variable 0xbe. See 0be00, 27440, 0bde0, 27340 and trader selection at 448e7. Location and health are independent. A returned leader can be at home and still unavailable. Illness and long-term complications remain incomplete.

### Replaying the two roads

Use the founding and trade procedure above, medium cattle for food. Let the next Food action bring up the encounter. These runs used ordinary clicks on a diagnostic build with fixed seeds.

| Seed | Road and escort | Observation |
| --- | --- | --- |
| 35 | Jenestni, 2/9 | Candidates 8, 9 and 16. Korstardos faced the Orlmarthi (16). Protect failed. One guard died, another was wounded and the caravan was abandoned. Cattle stayed at 700. |
| 35 | Greenwing, 3/3 | Candidates 8, 9, 13, 14, 16, 22 and 26. Oak Trees (26) attacked. Fighting wounded Korstardos but returned all 50 cattle, bringing the herd to 750. Both raids logged 81 cattle surplus for their respective attackers at interception. |
| 93 | Jenestni, 3/3 | Outlaws. Fight, proceed and reopen Mission. The herd recovered to 755. Leader 10 had two steps of injury, one left after Proceed. Rastoron appeared instead of Karendra. Close Mission, take another Food action and reopen it. Zero steps, Karendra back. |
| 16 | Greenwing, default, Establish Route | Four listed partners and a Seasonal market in Fire. |

The two roads use different guard counts. Both passed the interception test. Candidate lists come from a separate reading of the map, while the actual attacker IDs and surplus come from the player log. Neither run measures the probability of an ambush.

## One bull and two caravans

This updates the initial credit described under [Picking an attacker](#picking-an-attacker). Same matched Windows original and hashes as above. Evidence for native behavior is static, from Ghidra. The replays below used the ScummVM player with a fixed seed and ordinary input.

### Following Blacktail

* In default.Opal the big-endian player list at 20125 has 120 entries. ID 13 has quantity one (20127 + 12 × 4). Its pool count at 13729 + 12 × 2 is zero. The 25 corresponding clan lists from 21363 through 48419 all start with zero quantities. These disk observations precede runtime allocation. 94a75 draws without replacement. 75d4e excludes 13 from the ordinary offers. Failing to see the bull offered back would therefore prove very little.
* 3c2fc credits the raider, then 3f602 credits the player. Both use 028b1 → 94cdf, a quantity increment, even for an item already present. In scene 143 (0x821be), Protect success at word 0x15f calls 62f. Failure at 0x188 invokes 627 with 40a2, the carried treasure. Follow 6311b → 754d4 → 072b8 → 94d1d for removal from the player. 62f → 3e8ff restores the escort to the road and requeues the order. The normal treasure arrival in 3c2fc adds to the player's inventory again. I found no matching debit of the raider on the defended path. This is a risk inferred from those paths, not a retail duplication reproduction.
* The Opal implementation deliberately conserves the cargo. Keep the raider on the interrupted order, and settle its share once the decision is final. An abandoned treasure goes to the raider. A returned one stays home. A defended treasure travels on and reaches the negotiating table once. A successful toll transfers the difference between the original and remaining goods. An unsuccessful bargain leaves the decision open. Independent bandits have no clan inventory.

### Which report comes first?

55a7f reads gameMod.priorityScene via 8e266(0), a peek for a strictly negative delay. The nextScene read uses 8e266(1) → 8f710 → 3e9f3 to actually return a mission. 8bbfb scans 48-byte records for the smallest signed delay at +8, using strict less-than so equal delays retain insertion order. 40360 → 8f073 copies the delay from the mission. The resumed mission gets −50. It must outrank a newer ordinary order. See also KODP5182.mxx script 2f7e2f at 0x471cd.

The old player waited for another turn notification. After Proceed the project reads priorityScene, nextScene and sceneType again **before** it commits the turn. We now honor that second request, protect a pending report from replacement and keep each order's own destination, leader and cargo. This models caravan ordering. It does not establish full priority across unrelated delayed events.

### Testing two orders

1. Seed 231, sell Blacktail to the Jenestni with 3/3. Immediately send a second leader to the Greenwings with the default escort, trading 50 cattle for food. The first party met the Orlmarthi. Choose Protect, then Proceed. The original order resumed on tick 14631 with one bull, the raider had received none, and the second order remained outstanding. The Jenestni offered 30 goods.
2. Accept. The sale used the single bull. Trade showed no bull and 195 goods in Fire. Repeat from founding and decline the same price. Trade showed one bull and 165 goods. In **both** runs a Food action produced the same Greenwing receipt from the other leader, 50 cattle for 114 bushels, with 513 food in stock. The only difference in those final holdings was the intended exchange.
3. Seed 35, default escort, sell Blacktail to the Jenestni. Choose escape at the ambush. The raider received ID 13 and Trade showed an empty treasure list.
4. Seed 93, send two ordinary cattle-for-food orders in succession, first Jenestni and then Greenwing. Independent receipts showed 114 and 130 bushels. In a separate 3/3 Jenestni run, defending against outlaws now opened the 84-bushel receipt directly after Proceed, still in Sea, with 705 cattle and 551 food.

The map is a separate issue. A redundant click at 600,255 after Accept hit the Trade map and raised a clanCenter write error in 5aae9b3 at 0x1ab390b. The sale had already committed. The founding music warning persists. Neither the static trace nor these runs establish the retail outcome for every item, hidden special effect or collision between mission and non-mission reports.

## Clicking a name on the Trade map

These notes use the same original Windows x86 Opal.r32 (MD5 cea51ef139fa9dc7e435bcc4cc122177) and data hashes as [Who is on the road?](#who-is-on-the-road). Addresses are RVAs. Ghidra gives the native call paths. Screens and click traces are from ScummVM.

The error in KODP5182.mxx at 0x1ab390b (5aae9b3) came from assuming that reading and writing clanCenter referred to the same point. MapFunks 5a655 stores the point for the next hit test at +0x26/+0x28. The getter 58ecb still computes the center of the requested clan. Its separate clan property tests the stored point against **names**, with contacted clans in relation order and home last. A miss returns −1. This is why clicking anywhere inside a territory would have given the wrong result.

The initializer near 586c0 turns on clan names by default. 593ef draws the map, 5a8c1 draws eight light offsets behind a label and 5b37f measures the name. We use the ScummVM GUI font for drawing and measuring, with the original inclusive five pixels above and below each center. Typeface, individual ink colors and the old viewport edge strips remain approximate. The clanNames toggle is distinct from tribeNames.

From a new game, open Trade without selecting a partner. At (600,255) the stored point was (627,536), a miss with no error. At (480,171) the point was (507,452), clan 19. The project posted setClickedClan to tradeList 733f9c and underlined Jenestni. At (501,236) the point was (528,517), clan 1. The test used the original project and ordinary clicks.

## Exceptional treasure reports

Follow 3c2fc after the ambush test. In scenes.dat (MD5 eb95fd2411d3a935c4491b70a23bd97c) both alternatives use the bad news music and the returning speaker, without opening the bid picker.

* 0ea60 checks IDs 31 and 32. Their default.Opal records start at 53399 and 54526, with type 2, names Rune Duck and Marsh Duck. Their contact words are initially zero. Scene 101 at 0x69688 refuses the exchange. No sale, no pool draw, no loss of the offered item.
* Items 105, 118, 30 and 34 correspond in order to tagged clan slots 948–951. Only a matching destination takes precedence over ordinary trade. Scene 900 at 0x25299c has the setup writes, for example 0x252ac4, and 909 at 0x2544d2 can clear them. The slots are initially empty. 3c2fc sets selector 952 to 1–4 and queues 910 at 0x255ef6. Word 0x64 builds the article, 0x7e and 0xf7 are the text offsets. Opcode 63b via 6311b → 7651b adds to the claimant (028b1) and removes from the player (072b8). We transfer directly from the order, clear that claim and reset 945. The complete acquisition stories and later item effects are still open.

**Assisted tests.** In a private build only, admit the two Duck records as contacted. For a Greenwing sale, substitute target 31 on the outbound order. For a Jenestni sale, substitute item 105 on the outbound order and mark clan 19 in variable 948. These substitutions occur after removing the original item at dispatch. They exercise arrival, not acquisition or the cost of dispatch. Use seed 93, default guards and a Food action. Scene 101 named the Rune Ducks and returned one Blacktail. Scene 910 named the Torc of Honor and Jenestni, showed the trader's second paragraph and left the destination with one item. Trade showed an empty player inventory. The longer news panel closes at (431,440). No contact overrides, seeded claims or item substitutions ship.

## A receipt and a scheduled report

The two collections now share an insertion counter. At the current tick, compare the earliest scheduled program and earliest mission by due time, then by sequence. This implements the strict comparison of 8bbfb across both types. A priority query checks for overdue work without consuming it. A next-scene read can claim a due entry when the previous panel is finished. The one-turn lookahead must not take a scheduled event past a higher-ranked mission.

**Assisted tie test.** In private memory, insert scene 71 with exactly the order's due time. Use seed 93, Jenestni, cattle for food. Insert the report before the small caravan and after the large one. The small order showed 71 then 136 (25 cattle for 56 food). The large order showed 136 (100 cattle for 228 food) then 71. Closing the second panel in each run returned to Fire. Each report appeared once. Scene 71 was deliberately queued with full food stocks for its simple dismissal path. The experiment says nothing about whether a famine should have occurred. Random proposals, other mission types and every possible year boundary are outside this check.

### Regression after queue changes

Without the forced contacts, orders or queue entries, the overlapping refusal route still returned 114 food with Blacktail at home. On the seed 93 travelers preview (476 requested early), 355 recorded inputs reached Sea 1332 with 827 people, 151 cattle, 1212 food, 261 goods and nine magic. The delayed escort report appeared in Earth 1331. Both treasures remained. The same seven unsupported random proposals were skipped (1234, 1187, 1032, 1035, 1402, 432 and 1202) and the same music warnings appeared as on the prior trace. This checks the supported path, not a complete campaign. The production player started all seven games in separate Windows profiles.

### Three visits from the hunters

GOG original for Windows, x86. The reference here is static analysis of `Opal.r32` (MD5 `cea51ef139fa9dc7e435bcc4cc122177`, addresses below are RVAs). The observations of play are from ScummVM. I haven't compared the odds against a running retail game.

| Scene (decimal) | Absolute offset in scenes.dat | What stopped it |
| --- | --- | --- |
| 1234, Odayla quest | 0x34417a | At word 5 an assignment picks a name from text. Later lines must reuse it. Setup also checks for a treasure to lend. |
| 1187, Humakti | 0x32389e | At word 0x9e even a rich clan failed the resource test because the last of three alternatives, field D000, was unknown. |
| 1202, hunters for hire | 0x32e79a | Setup copies a tagged clan, rolls dice and tests conditions on advice. |

`scenes.dat` MD5 `eb95fd2411d3a935c4491b70a23bd97c`. Start at dispatcher 6311b. In 1234 the words `440 4008 800 609 419` assign a string via 66179 and 667ff. Pick one of three alternatives at reference 419 once. Caption 428 and the later report used the same name. At word A the clan in 401E is copied to 4021. Keep the tag so that later property accesses refer to the correct neighbor even after a panel uses the selection field. The assignment labels live for this encounter only. Setup uses copies of the scene and wording generators, committing them when an encounter has a way out. An unknown condition can be omitted only in recognized advice patterns where a single 250 record is the entire optional arm. Some council recommendations are still missing.

Property decode at 66d6f and 6e8c0 uses the high byte minus 80 hex for the field and the low byte for a variable holding the clan, with zero for home. Field 05 uses 0e850 and the ±75 clamp in 70413. Field 3C reaches the signed favor balance at relation offset +4 via 30c50 and 30da0. The more distant factions include clan 35 outside the trading list. Check their IDs at 18086 + 39 × (id − 2) in `Default.Opal` (MD5 `9d607d0591dd734c510676bb5e554515`). Field 50 reaches 0ef00. I infer the third offering stock from 06bba reading four words and one Boolean before the treasure list at 20125. Only zero was exercised for this stock. Spending thralls remains unverified.

| Expression | Original path | Resume behavior in the player |
| --- | --- | --- |
| 730, 671 | 74f2e → 4d930 → 94c50 and 73e5e → 099c9 → 94ca1 | Count distinct owned IDs. Panel 9 offers one row per ID and validates the returned ID. A loan alone does not consume the item. A separate 627 can remove one copy. |
| 675 | 74181 → 7348b, 8ea3a | Panel 16 returns cattle plus goods from variables 85 and 88. The script charges the gift. |
| 66e with argument 4 | 73c88, 8ea3a | Panel 13 charges the sacrifice on return. Other sacrifice modes need separate evidence. |
| 66c | 73ba1, 6e8c0 case 0 → 0ecb0 | Panel 18 takes two bounds. Here they are one and the home population. |
| 647 without a person | 789a0 → 79429 → 4153d, 79735 | Test the best available ring Magic with campaign modifiers. This is a subset of the original contest logic. |

The player retains the encounter from before the first panel. If a continuation fails, it returns to the choices without committing the partial response. This does not rewind the whole game or its random generators.

#### Repeating the visits

For focused checks use seed 93 and request the indicated scene early in place of 476 on the travelers route. These are independent starts. In 1234 the treasure list offered Blacktail the Bull. Selecting him produced a truce and a report of his return. Offering four magic instead left one of five. Sacrificing cattle produced a victory. In 1187 permission alone found nothing. A sacrifice led to a successful search. A separate gift of 27 cattle left 724 of 751. In 1202 the hunters refused to work for free. Giving 26 goods instead left 125 after the five goods of income on top of the original 146. Check the stocks after closing the report.

All five 1234 options reached reports in separate trials. The first attempt at sending worshippers failed on 8000. After resolving the upper bound the slider showed 1–779. Selecting 361 gave the same count in the report, at the Greenwing ritual grounds. The first attempt to promise a favor in 1202 failed at word 75 on substitution C521. Case 45 hex in 6e8c0 calls 0ec60, the name at +130 hex. Using the plural already decoded for trade produced the Greenwings in the reply and reached both scheduling instructions. Verify actual delivery of 1203 and 1204 separately.

On the seed 93 two-year replay the only early scene request was 476. The three new visits came from seasonal rolls before original inputs 100, 130 and 332. Refuse the quest, allow the search without gifts and ask the hunters to work for free. The search report needs its lower close button. With the extra clicks and screenshots, 367 inputs reached Sea 1332. The delayed escort report 478 still arrived. The final tally matched the prior run at 827 people, 151 cattle, 1212 food, 261 goods and nine magic. This replay preceded the last plural-name fix, verified separately with the favor choice.

Four proposals still fail in setup. Inspect 1032 (0x2a62cc) and 1035 (0x2a9bc2) for 611/613 name generation, 1402 (0x3e3ea8) for 691 clan selection and 432 (0xbfb30) for 70f deity selection. Those interpretations are leads. Also outstanding are forced treasure loss, follow-up reports, alternative rolls and the prior music warnings. At that point we could not save.

### Four more encounters and two timers

GOG Windows original, same x86 plug-in, project and data hashes as [the hunters](#three-visits-from-the-hunters). These are static paths and ScummVM observations. They establish usable paths, not complete branching or matching retail odds.

| Scene | Byte offset in scenes.dat | First working path |
| --- | --- | --- |
| 1032 | 0x2a62cc | Outlaw the accused woman. One farmer leaves. The well incident makes six people sick on the two-year route, eight in an early visit. |
| 1035 | 0x2a9bc2 | Promise the returning warrior a favor. His name, the runaway's name and the host clan appear in the scene. |
| 1402 | 0x3e3ea8 | Decline the invitation to raid the Telmori. The answer depends on the proposal. Accepting it still falls back to the choices. |
| 432 | 0xbfb30 | In independent starts, investigate the haunting or recommend moving. The first answer schedules 434. The second led to a report that the farmer moved. |

At 6311b, 610/611 select a female name via 7d2b7 and 613/614 select a male name via 7df81. The zero-terminated pointer arrays at F1630 and F13E8 contain 47 and 145 entries. The second form locks the name until release. The first form delays reuse by three years. 615 reaches 7e6e7 and unlocks by name. Keep the name separately from the scalar variable across events. The first implementation reloaded the pre-event pool on response. That made 1032 fail at word 9C even though the name was on screen. Retaining the pending pool fixed the choice. CE00 writes go through 70413 case 4E to 41c02. Reuse the seasonal household transfers, preserving total population when people fall ill.

691 via 6c0af samples the candidate set. 68A via 6ab4a selects contacted clans of kind 1. 6BB and 68F via 6cd7f and 6b5c0 filter marked neighbors by clan type. For 1035 the preferred AC30 check found clan 26, so the fallback when no war clan qualifies remains open. AE76 addresses the contact field for clan 40 (08d9d). 70F via 78425, 77fb9, 439f5 and 75930 picks a random available worshipper from seven seats or returns zero. The founding ring offered the Issaries option in 432. The 640 comparison uses Custom, including the law specialist preference at 40852.

The seed 93 travelers replay reached Sea 1332 in 385 inputs including screenshots. The new rolls selected 1398 (0x3de19a) instead of repeating the old list. It still fails on the D400 test and later needs set operations. The first click in 1402 landed on Accept because the paragraph wrapped differently. I dismissed the unsupported response, clicked Decline and resumed the replay. 478 still arrived. Final Population showed 826 people, none sick, 151 cattle, 269 goods, 1221 food and nine magic. Trade showed both treasures. The ghost was tested separately. Do not count this as a campaign completion.

#### Two hunters' timers

Start with 1202 requested early, promise a favor and advance with ordinary land adjustments. The script schedules 1203 after two seasons and 1204 after five. At 0x32f8bc, 1203 picks the highest available candidate for composite skill 15 (7779c → 7e561 → 7d9b4). Brandig delivered the news. The current score uses the three-skill average ranking. The specialist exception in 274d0 remains open. At 0x32f990, 1204 is nine words with no caption. Directory value FFF5 maps to zero at 8e792. The queue at 8bbfb runs it without displaying a panel. At tick 14640 the temporary adjustment in variable 1138 went from five to zero and 104 rose from 40 to 45, retaining the separate change from the intervening quest.

#### The two traders

In 1398 (0x3de19a) one trader warns against another. Set D400 from clan +4CE (0ef20, zero in the initial clan at 20607). Decode nested clan lists before choosing a name. The expression at word 5D selects from feuding contacts, then the next assignment excludes that trader's clan. 69205 filters for allies. 6a1d8 and 6bae5 take opposite sides of the feud test. 69564 and 6ced6 score opinions with alliance, feud and penalty adjustments. 6c4f3 compares strength via 27780 and 43740. The current estimate uses the starting households and weaponthanes. War leaders and foreign blessings are missing, so strength selection and the corresponding advice are provisional. The preview only handles the pre-tribe variants. A focused seed 93 start identified distinct Oak Tree and Mule Deer traders. Avoiding entanglement ran to END.

### Campaign checkpoints

From management click the spiral at bottom right, then Save. Choose a ScummVM slot. Use Restore Game on the title screen to resume. The player returns to management. These are experimental ScummVM checkpoints for this matched Windows original. Keep older slots until you have verified the one you want. The original game's saves use a different format. Saving a running encounter or a half-finished panel is outside this implementation.

In the Windows project, `KODP5182.mxx` has Save at 0xdd753f (747bf2), Restore at 0xdd60a8 (745d66), and the title restore handler 69a925. Before the change both management clicks failed on missing read attributes. Opal's GameServer reader 55a7f asks for a file via 5fa31 or 5f888 and calls 627c1 or 62034. Return 0 for cancellation, 1 for success and −1 for failure. The original also reports version 1.7 at DE318.

The shared save UI provides the outer header, slot selection and metadata. Inside it, OPA1 identifies a bounded, checksummed Opal record. Reload immutable tables from the installed files and regenerate the council with its founding seed, then apply changes to the members and seats. Restore the calendar, households, economics, saga, relations, named characters, four current random states, encounter history counters, outstanding triggers, stock and caravans. Read into a temporary campaign and only replace the shared state after validation. Changes to generation or record layout need a version decision. There is no promise that future experimental players can open these slots.

* In a private build with the slot choice automated, promise a favor in 1202, then save at tick 14631. Launch independently with seed 15 instead of 93 and load via the title. Population 779, council portraits and food stocks returned. In both processes advance via the same land changes. The next quest, its refusal and the later news from Brandig matched pixel for pixel.
* With founding seed 231, send Blacktail to the Jenestni with a 3/3 escort and save before the next order. Cold restore at population 767. Send the Greenwing order, protect the load, decline the offer, then advance from Food. The negotiating panel, trade screen and receipt matched the uninterrupted process. The second leader delivered 114 food for 50 cattle, bringing food to 513. A saved-screenshot notification and a council tooltip differed in earlier frames.
* A separate build exercised the real ScummVM list chooser with simulated keys, slot 1, then loaded it in a fresh process via Restore Game. Reached Population at tick 14631 with founding seed 93. All automation is private.

A second pass used the actual chooser for the outstanding Blacktail mission. The cold process reported seed 231, tick 14631 and population 767. All six captures from the ambush through the receipt matched byte for byte, including the 114 food delivery. This verifies continuation, not interchange with retail. Shared MTropolisEngine::save now checks the output file and serializer result, finalizes the file and reports write errors. It cannot guarantee atomic replacement.

### A chief for the Vostang

A private early visit to 1031 (scenes.dat 0x2a4cb6) gave us Olende of the Vostang. Word 5 tests 4021 against 4020 with Vostang tag 12, and word 9 assigns 8B21 to 400B. Field 0B goes through 6e8c0 → 41f11 → 7b8bd → 7d2b7 or 7df81. A clan with no chief gets one, then subsequent requests reuse the occupant at +182. The new name stays reserved. The encounter formatter can now use the chief's name and pronouns (03–08, BB0B). That also let us remove a special case in caravan scene 100 that cut a missing chief out of the sentence. CF21 increments the partner penalty via 30ee0.

The sex rules include a three-in-twenty draw and clan exceptions. Variable 756 is provisional. Duck chiefs, full traits and age are open. Decline works. Do not infer support for the raid or its nested response from this test (619, A00, 220).

A seed 93 run before the chief change took 379 inputs through Sea 1332. Supporting D400 admitted 1031 and changed subsequent draws. We also saw 1234, 1187, 1032, 1398, 1402, 1035 and the scheduled 478. Population showed 826 people, 151 cattle, 263 goods, 1213 food and nine magic. Repeating it after the chief change took 383 inputs including captures and reached the same totals with both treasures. We saved at Trade. This route requests 476 early and then uses ordinary inputs and seasonal proposals.

### Seasonal music

The setSeason script in KODP5182.mxx at 0x4cca2 uses the existing gRandom to name an asset before drawing the next index using the outgoing season's count. The opal.mfx catalogue near 0x16060 has two SeaSeason and three EarthSeason tracks. Requests for SeaSeason03 and EarthSeason04 do not justify changing the shared random function. At 0x74d24 yearEndMusic (1285fee) receives null via fb4aad and assigns the incoming value directly. Check the original fallback before changing either path.

### The first alliance

Windows GOG original. The evidence here combines static analysis of x86 Opal.r32 (MD5 cea51ef139fa9dc7e435bcc4cc122177), default.Opal (9d607d0591dd734c510676bb5e554515), scenes.dat (eb95fd2411d3a935c4491b70a23bd97c) and ScummVM replays. No original-runtime odds comparison yet.

In management click Relations (220,49 at 640×480). Select a known clan and press Emissary. Choose Give Gifts and drag the goods slider. For an alliance choose Propose Alliance. Save before experimenting. Requests for favors, tribute, treasure gifts, ending a feud and bandits on an emissary's route are unfinished. An unsupported order can still use a turn. A successful alliance does not establish a tribe.

#### From a row to an order

* Relations 72f957, script 73244a. Selector 4999a dispatches list and index pairs. Alliances use 03069/032bd, feuds 04b2e/0498f, favors owed 047b8/046be and favors due 04539/043ef. The signed balance at relation +4 is positive when the other clan owes us. The same sorted filtered list serves names and one-based IDs. Use live relationships. A stale starting list would hide an alliance won a moment ago.
* Emissary 733565, script 7302cf at KODP5182.mxx 0x177ded6. Leader 20 goes through 40f91 → 405b4 → 7ce17. Pick the best available Bargaining score, including the blessing. Leader 22 uses 448e7 and trader adjustments instead. Script 73012f at 0x1786387 needs allianceOK and favorOK. 07fb6 lets an ally call in favors until the balance hits −3. The same-tribe threshold of −2 remains open.
* Script 72ddcd at 0x177ff19 writes target 33, leader 12, goal 7, livestock and provisions 85/131/88/130, guards 89/87 and treasure 20, then sends response −5. 8d00c → 3f6f4 → 40360 shares the caravan queue and charges the party once. A marked destination subtracts one turn. 82601 lists just the emissaries. The preview uses zero in the otherwise unused size tier for an envoy in the checkpoint.
* 3e9f3 returns the escort. Gift value in variable 185 is cattle + goods + floor(food / 2) + 4 × horses. The x87 multiply reads 0.5 at RVA b8628 in .rdata (file offset b7028). Retail adds 50 for a treasure. The initial contest uses 7d23c and allocation 3. The result changes attitude before the scene runs. Current odds omit some leader and tribe effects. Market surplus and foreign herd comparisons approximate the original foreign economy.
* For goal 6, 94 (0x62094) writes the saga, grades the gift and can award a favor. 95 (0x62720) can return all four cargo types via 635–638 and a negated amount. For goal 7, 96 (0x62ca2) picks an illustration, generates a chief, counts allies, offers arguments and rolls a contest. Word 1FA uses 642 on the tagged leader in 4049. Follow 789a0 → 7d23c for the skill average. A win writes 601 to 9F21, i.e. 70413 → 30df0 sets the alliance flag. The four personality values at default.Opal clan record +8/+10/+12/+14 correspond to 71230/71250/71270/71290 via 06bba. The strength comparison can omit an argument without changing the remaining branch targets. Scene 99 is a feud negotiation.

#### Why only one portrait stayed

Word 59F of 96 sets variable 129. KODP5182.mxx 52c05 at 0x5a6d2 reads it to switch to expedition mode. In opal.mfx 905157 at 0xe1c7b the left portrait reads variable 73, leaving six empty seats. 9030c returns the tagged value through 66a84. PersonServer 7a5c9 → 0182e reads a signed word for the person index. Truncate at that interface. The first trial showed the wrong person and left six seats blank after returning to management. Setting SceneServer.completed goes through 91a2d → 8beba to clear 129. After both changes Karendra appeared alone for negotiations and all seven councilors returned.

#### Reproduction in Fire 1332

The assisted seed 93 route requested 476 early and reached Sea 1332. From there the private driver used normal clicks, drags and the ScummVM slot chooser.

1. Give 71 of 263 goods to the Anzarni. Karendra takes three mounted and five foot guards. Departure leaves 817 at home and 192 goods. Scene 94 returns the escort and grants a favor. After advancement, save, launch again and restore. Population 832, goods 198 and food 1126. Favors Due shows the Anzarni. The 1332 saga records the gift. In a separate visit give the feuding Oak Tree 43 goods. Rejection runs 635–638, restores 263 goods and leaves the feud intact.
2. Propose an alliance to the Anzarni without further gifts. Council advice identifies Jarang's preference for glory. Select the second argument. Scene 96 reaches END at 32A. Return to Relations and select Alliances. Anzarni, Greenwing and Greydog appear. Save and cold restore in Fire. Population 839, goods 217, food 1039. Clicking Anzarni shows the alliance. In another trial the Bachadi accepted the profit argument at 59E.
3. A one-byte change at offset 156 of a disposable slot copy triggered checksum rejection before campaign replacement. The hidden test did not dismiss the shared error dialog. The earlier intact Blacktail save still led through the ambush to 513 food. The last five captures matched the earlier run exactly. Replaying the 383 inputs through Sea 1332 again reached Trade with both treasures and the same 826 people, 151 cattle, 263 goods, 1213 food and nine magic. No logged encounter skips. Year-end music warnings remain. All seven Windows startup checks passed.

Next investigate 139/144 interception (0x7f6b6/0x83300), goals 1–5 and 8, chiefs in feuding clans, temple and quest setup. Test the other arguments, refusals and mixed emissary/caravan orders. The preview cannot complete a campaign yet.

## The Making of the Storm Tribe

Same Windows GOG original and x86 Opal.r32 as [the first alliance](#the-first-alliance), MD5 cea51ef139fa9dc7e435bcc4cc122177. The following are static Ghidra paths and observations in ScummVM. No original-player comparison here.

### From a god to a quest

- ClanServer.templename uses 855b0 and 8565c. The numbered list is a projection over bits 1–20 of the mask at +5e0 (default.Opal 20629, 000efbfa). 4c821 converts curtemple from row to ID. Steletemple is already an ID. Names and descriptions come from f555c and f5894. 3be4f checks levels in order 3, 2, 1, 4. The special runtime exclusion of deity 12 is unresolved.
- 4999a exposes the temple cap via 4da30, the sacrifice flag via 3815c and spell activation via 4da00. 37770 first checks for an empty effect name at d8198. Otherwise b8568 maps the effect to a signed knowledge byte. The five cells per deity can have gaps. The player reads the name and description tables from the matched plug-in, including empty cells in zero-filled storage.
- 55a7f reads the quest's myth index from ddfb6 and its opening scene from ddfcc. Lore below two returns zero. The nine myth indices are 11, 13, 15, 6, 7, 8, 5, 9 and 14. 4d8f0 substitutes description 10 for quest 7 before tribe formation. KODP5182.mxx 737c08 at 0x2586a83 requests a leader. 40f91 / 44fd0 look for worshippers first, using f5804. 7e561 scores individual or paired skills. Fallback eligibility is partial. 7363a2 at 0x2588a2c needs the candidate count before enabling Perform.
- At 0x2587d74 the management script writes the helper setting and quester, then initializes the alternate scene with the quest lookup. 5697f → 75930 / 67ca4 stores a tagged person in OSL 75. The same person supplies name, pronouns and skills. 789a0 distinguishes named tests from a ring-wide roll. 624 uses the best of seven skills via 7d909. Some bonuses for individual treasures and circumstances remain unverified.

### Inside the quest

In scenes.dat the opening is 1541 at 0x436c54. The successful entrance branch schedules 1542 at 0x4376b4 with delay −10. The normal encounter route showed the next picture but consumed a turn. Returning scene type −3 alone posted doQuest to management and stopped there. The problem was the response, before management gets a turn.

661ff sets result 2 for a negative delay. 8bb39 checks the queue via 8bbfb and 8f770. 8e792 maps FFF1 to −3. The shipped TriggerScene handler at 0x3ba21b9 reads resulttext. With no text it initializes gAltScene from nextscene immediately. Otherwise it displays the result and 0x3bbb65d performs the same handoff on Proceed. Preparing the successor too soon had erased the Doubting Wheel result.

8db0f calls 6708d to zero slots 1–26 and 129. Slot 1 held the number attending the ritual. Without that reset it survived through Yinkin (1543 at 0x438862) and suppressed the poem at the cube (1548 at 0x439f3a). Clearing the ordinary scene locals restored six choices instead of four. Mission reports supply their own arguments. A00 via 755ff / 8e21f clears a response list, 62f1d permits repeated unnumbered 220 entries. A01 uses picker 22 in the original. The preview tries the replacement list in the existing response UI.

### A successful return

The route started from the Anzarni alliance in Fire 1332. Select Magic, Quest, The Making of the Storm Tribe, Korlmhy, Allies, Perform and the tribe-making blessing. Take the net, go find Lhankor Mhy, hit the cube, find other clans instead of bargaining with Vadrus, offer to fight every clan leader and direct the others against the Night Tribe. This is one reproducible roll sequence. The quest can fail. A private search explored copied interpreter states to identify choices. A second build with no search code played the same route by mouse from the same saved random state. No change to the scene scripts or contest results.

- 77b2d / 7e53e adds twice the amount to the personal wound timer at +72. On a losing cube attempt the hand broke and the cube survived. On the winning path both broke. A separate run opened the poem question, selected a poem the cube had never heard and returned to a smaller list.
- 1549 at 0x43ae3e leads to 1550 at 0x43c434. Adjacent 213 records at words 65 and 67 refer to the same person. The latter contains pronouns without a new name. The player keeps the subject within the scene.
- KODP5182.mxx 0x40a337f defines T23, ID 2430, 640×480 Windows BGRX at 0x40a48c3. The meeting initially showed the Magic screen behind its text. Setting the unused source byte did nothing. The cached image was converted to a 16-bit target with one alpha bit. Render::convert32To16 wrote RGB with that bit clear. Pixel (0,0) changed from 7f91 to ff91 and the meeting became visible. This is a shared conversion fix.
- 1551 at 0x43cce6 leads to 1554 at 0x43e54e. Word 61 uses 742(7). 75cd7 → 886f0 sets the performed byte at +d45 plus the one-based quest number. The original also records a date at +d44, still outstanding. Word 186 uses 260 → 67c83 → 68fd0. 92380 exposes that flag as done. Script 0x3bb7224 closes the page without a response. MiniScript can bind the initialize target before evaluating nextscene. Commit the reward when the assignment runs.
- All eight stages ran at tick 14654. The first visible reward has internal number 2. It sets slot 251 to 15. 613 later consumes that value to schedule 614. This is a boon toward tribe-making, not a tribe. The clan returned to Earth 1332 at tick 14656 with 848 people, 151 cattle, 230 goods, 1047 food and 18 magic. A new process restored the quest flag and 15. OPA1 now appends ten boolean flags inside the checksum. Old saves without this extension load with the founding flags. Older players cannot read the extension.

### Death Week and the next quest

The newly playable encounter 639 appeared on the way home. 6e8 with clan 34 and mask 2 calls 718d2 → 0e980. It tests the union of the first three temple levels. A literal mask, an ordinary integer and a negated condition must agree. 8200 goes through 6e8c0 case 2 to 27660(1,2,1), the Ancestors' Protection effect. The dead warriors offered five choices. Promise to do better, read their response and close it. Only that answer was tested. After closing 639 (0x160a6a), a cold restart at tick 14656 recovered quest 7, the 15, 18 magic and the Anzarni, Greenwing and Greydog alliances.

Orlanth and Aroka starts with 1426. Its five chained treasure checks exposed a difference between standalone and compound tests. The same 730 predicate is used in the random encounter directory. That changes the seed 93 route. An adverse roll also needs a percentage comparison against a range, not just a roll for equality. The follow-up after Daga (1430) calls routines at word b7 or 112, then 1d5. 6311b dispatches 401 to 6600e → 67a3c. 402 jumps via 66054. 400 returns. 405 marks a discarded frame. The preview bounds nested calls to ten frames including entry and preserves return addresses across replacement choices. Full restart semantics are unverified.


The new seed 93 encounter is 581 at 0x1369fc. The absence of treasure 40 now qualifies in condition 795. The first answer lifts Garstal's curse. The early campaign reached Sea 1332 Trade again after this detour, with both treasures, 151 cattle and 259 goods. Tests of other branches are outstanding.

- 6ab checks positive attitude via 69d2e. 6a7 uses 698b1 and the recent records at 0edc0 +14e, filtering on the 22-tick cutoff and excluding type 2 at +34. 06bba loads the vectors. In default.Opal (MD5 9d607d0591dd734c510676bb5e554515) both counts at 18078 and 18080 start at zero. This only establishes the empty case. Raid simulation and conditional advice (738) remain open.
- 6e8c0 reads AB00 and C200 through 276e0 and 277f0. Word 1b5 compares the combined patrols against warrior strength. ClanServer.canImprove follows 37b26, 3bf57, 3c062 and 3780f for the current temple budget. Revisit the calculation once the clan has a tribe.

### Two kinds of Proceed

In a separate run from the same alliance, select Orlanth and Aroka and the fourth visible reward (protection after kinstrife). For the 640×480 test the clicks inside the quest were (493,242), (505,66), (83,266), (73,320), (75,302), (62,393), (57,350), (70,317), (495,268), (467,244), (501,392), (501,356). Allow each scene to settle. These are observations for this roll sequence. The available responses can change.

Scenes.dat PCs are relative to 1426 at 0x3fea60, 1427 at 0x3ff202, 1428 at 0x3ff868, 1430 at 0x40041e, 1431 at 0x401ea0, 1432 at 0x402546, 1433 at 0x402df6 and 1434 at 0x40347c. All eight committed at tick 14654.

1433 reaches a 400 with no choices. It has scheduled 1434 with a negative delay but hasn't executed 260. This matters. Treating it as an ordinary question left the previous picture up. Accepting it and committing on initialize showed the dragon but broke 756480 at KODP5182.mxx 0x3b9ff62. That script sets gAltScene.continue to 1. The player had tried to select the first response from an empty list.

Opal.r32 91a2d calls 8e5da for Continue. A pending result 2 can go straight to 8bb39. The preview defers the staged effects of a choice-free, nonterminal quest to Continue and routes it through the normal result messages. This exposed the rain god and the kinstrife omen in 1434. Proceed again and the quest commits once, including 742(8). Answer the warriors as before. Earth 1332 showed 848 people, 230 goods, 1047 food and five magic, compared with 18 on the Storm Tribe run. No quest or clan edits. The warrior improvement loop in 1434 (713 and 403), other rewards, loss of the quester and general continuations are still open. Don't use this as evidence that every choice works.

## Einarth arrives

Same Windows original, scenes.dat and Opal.r32 as [the two quests](#the-making-of-the-storm-tribe). Ghidra RVAs below are static evidence in the x86 DLL. The replay evidence is from ScummVM.

### Why a blessing was not enough

The first Storm Tribe run left kingship at six. A private probe was prepared to raise it on restore of a completed quest. It wasn't needed. Replaying from Fire 1332, before either quest, bypassed the probe. Choose **Improve the reputation of the clan** (third visible answer, internal 10) and otherwise repeat the successful quest. The result at scene 1554 word 148 adds ten on top of the usual three. The score went from three to sixteen. The boon in slot 251 remained zero. A subsequent build without the probe read that same sixteen from a cold save.

- 5f6e6 calls virtual +3c for each clan on Advancing, before the odd-tick random proposal. The player table at b8928 points to 86317. After year 1330 it calls 81490. This tests kingship (+aa via 27720) strictly above variable 170 plus twelve. Variable 170 at default.Opal 0x62c is one. The gate opens at fourteen. Also check tribe (+4ce), queue membership (8e078), visit counters (3c240), flag 373 and quest 7 via 27990. With this quest done the target is 583. Without it the target is 586, a different prophecy. The second route is unverified.
- The 2–3 delay goes straight to 8e438, already in ticks. This is distinct from positive season counts in 661ff. On the reputation route 583 was scheduled at tick 14655. After the warriors, save at 14656. In Food, slaughter eleven cattle and then ten. The silent 583 at 0x137c10 tested the clan and flag 373, then scheduled 584 (0x137c32) at −2. Einarth appeared. Choose to start assembling a tribe immediately, close the report and spend two more actions in Food on sheep.
- 611 at 0x14c77a queues 612 at 0x14c79e. It offered a chief-derived name, divination or a custom name. 8b00 supplied Orlev. The suffix in the text made Orlevi. The wide response height in 9030c at the wideresponseh branch uses 270 pixels, nominal Erasmus 12. The preview uses its normal substitute. The missing property had left large gaps between choices.
- The first answer writes a string into 4185 and sends us to 613 at 0x14d3d0. The test at word d3 hit a clan with zero contact. Omitting it from our contact list shouldn't abort the remaining clauses. AC uses the marker byte at relation +b through 0ea30. Field 94 reads a separate word via 6e8c0 case 14 → 712b0 and writes it through 70413 → 71310. Clan +44 is at serialized record +62 in 06bba. All sampled initial values were zero. Eleven options were declared. The long page still needs clipping and scrolling checks. Greenwing was sixth. Its response starts at 191 and queues 679 with a 608 literal of one half. 661ff turns that into one tick.

### Hunting with Greenwing

At 0x19bd82, scene 679 initially stopped at word 217. 251 calls 68f60 on the advice block. It marks a flag and takes no parameters. The preview continues to collect eligible lines. The flag's downstream impact on prioritization is unverified.

Ask Greenwing to make sacrifices to Odayla (choice 3 at f3). In the 1–25 picker select 20. The thumb stops tracking when the pointer moves beyond it, so use small movements. At 103 the script adds one third to 42ec and subtracts one quarter from 42eb. The preview currently uses integer division on this route. With 20 the threshold of five is exceeded. Branch 203 sets 9421 to two and inserts the clan into 4186. The game's response promises support at the moot.

54113 → 53f85 keeps a single clan as a tagged 7ff3 scalar, switching to a bit set for multiple members. 54449 returns its size. 665e5 implements 403, a loop over a copy with the item written to the loop variable before each subroutine call. Silent 705 at 0x1b8860 uses it on the 68f list to count still-available and committed clans. The first run exhausted the interpreter's instruction budget, exactly 59 instructions for a 59-word program, before checking those counts.


The interpreter now allows a bounded number of passes over the program, including up to 32 visits for a clan loop. 705 led to 706 (0x1b88d8). In a second run, 21 produced seven points and cost five. This left our clan and Greenwing in 4186.

### We have enough clans

Choose Namolding in 706. Cross Sacred Time, then in 670 (0x186806) specify annual sacrifices. The run gave seven points, cost three and admitted clan 22. Save just before negotiating with Anzarni at tick 14663. On both sides of a restart, 882 (0x241204) stopped on the same comparison. 6e8c0 case 33 through 6f019 gets the patron mask. The constant for this test needs a long 608 literal with a zero fraction. The initial deity mapping in this preview is still approximate. Choose sacrifices to Elmal and use small steps on the slider. Six points, cost five. Now 706 offers **We have enough clans**. The unchosen Orlmarth route through 669 previously stopped on a zero divisor in slot 412c.

### The Orlevi moot

Scene 712 at 0x1bf92a. The game says two clans are offended by our concessions. At word 46d, 236 hides the sixth response. 6311b dispatches the 230 family to 630db and 240 to 679e4. They change a flag at +2 on the answer identified by its original number. The visible list shrinks as responses are used. A new response can appear without a new declaration.

* Encourage satisfied clans to make concessions, then try persuading the dissatisfied ones. The first attempt made progress and the second left us looking at a possible collapse. Choose **Give the tribe a try**. That was response six, now fourth on the page. The scripted test on 42ed at word 448 passed. The saved score was three, up from minus eight before Anzarni and minus thirteen after them. The opposed rolls and truncated arithmetic are approximations. 68eb0 drops a fraction, 6c125 samples without replacement, 693f7 averages attitudes, 6c5ba and 6c647 total favors of opposite signs and 6c74d totals trade penalties. Do not assume the same odds as retail.
* Word 470 records the founding year in 432d (686 via 272e0). 6db calls 6b761 → 950b2 to create a tribe from the string in 4185. D403 and D400 through 70413 → 08f14 → 9523c attach the invited clans and player. B203 via 37640/4d980 updates an obligation. The first run reached the history write at word 4e7 and discarded the whole transaction because D400 in inline text had no name. Resolving it from the created tribe committed the vote. Close the report. Food now says Fire 1333.
* Campaign saves append a conditional DIP2 section inside the existing checksum. It stores the member mask, bounded name, obligations, affiliation flags and keyed clan sets. The private DIP1 prototype only carried affiliations and sets. Both store clan N in bit N−1. This is a preview representation, limited to the first 32 clans. The first Fire 1333 round trip preserved Orlevi and 0x00200301 (Turtle 1, Anzarni 9, Greenwing 10, Namolding 22). That prototype had allocated tribe 1 despite an existing reference in 403e. The follow-up allocates above existing tagged references. Retail instead registers a new object and uses its position in the tribe collection. Rival tribe creation and late starts need separate tests.

The next silent program, 328 at 0xb01ec, initially failed immediately. 68d via 697b6 builds a copy of the tribe without our clan. 6c7 through 6aa81 checks one clan against the player's tribe. 680 via 78689 / 272c0 computes seasons until Earth. The replay executed 328, queued 329 and immediately called the election (663 at 0x17ce18). The election reached word 588, comparing aggregate favors and trade penalties in a conditional advice block. It was skipped. Return to a save **before** the moot to continue that investigation.

The corrected Fire 1333 save and a cold resave at tick 14665 both had tribe 2 in slot 3c, identical 140-byte DIP2 sections and population 885. The early seed 93 replay reached Trade again with 581, 1031, 1234, 1187, 1032 and 1398. Encounter 850 was skipped. The old year-end Pause - MMusic warning remains. A separate run starting before the quest repeated the reputation reward without any score probe, scheduled 583 at 14655 and saved at 14656.

### How much of Opal can we measure?

For player 605, count the 282 distinct explicit cases between 608 and 74b in the Windows Opal.r32 function switch at RVA 6311b. Compare with the code in Encounter through run, excluding omitAdvice and counting the full transfer range 635–638. I get 74 with at least some handling, about 26%. That includes expressions accepted only in narrow contexts, such as the person picker. Counting all numeric matches in the file also picks up text references. A useful cross-check by hand is that 66f is an ambush line offset, whereas 66e is a picker. Exclude the separate skill and test ranges, property reads and writes, statements, and simulation outside this switch from both counts. This is an estimate of breadth, not retail fidelity or the percentage of playable encounters.

### The first king

Same GOG original and binaries. From before the Anzarni negotiation, repeat the moot and spend one action on sheep in Fire 1333. The five choices of scene 663 are now visible. Word 588 compares two expressions, not a slot and an integer. Let the condition reader evaluate numeric clan aggregates on either side. The scene also uses 69d (6c4f3, highest positive strength) and 699 (6b0d4, greatest favors). Compare 6cc at 6c6d4 and 6ce at 6c7c6. These sum distinct counters through 37640 and 37740, relation +12 and +26 hex. 0a08a stores them 15 and 35 bytes after the relation key, respectively.

* Support the strongest fighting clan. Our allies the Anzarni get our vote, then the question becomes who will argue their case. The caller checks 8b21 for the chief. The preview used to ignore any caller that needed a new chief when probing for an available exit. Probe with a copy of the wording stream so this check cannot advance the live stream.
* A01 at 3c7 calls 755b5 → 7348b (picker 22, result 4 and saved instruction pointer). We present the subquestion through the ordinary response panel. When the answer returns, **resume at 3c8**. The earlier heroquest had a return at the next instruction anyway, hiding the omission. Replaying Storm Tribe from Fire 1332 still reached the dead warriors and Earth.
* Ask the lawspeaker. B100 via 42f61 checks for a particular cult and falls back on Custom. Here it picked person 9. The script compared the speaker with 70f(80), the Trickster worshipper. They matched. At 3d4 it chooses from the remaining clans, loads another chief through 8b63 and writes EE00. Hengall of the Namolding supplanted our preferred candidate. Reproduced twice. This shows the script's response to the same person holding both roles in the preview. Check the original clan generation and 78425 before assuming that the retail game makes the same selection.
* 70413 → 961d3 sets the tribe's royal clan at +14. The preview checks that it is a member and records the ID. The original also toggles virtual +54, sets a date and adjusts succession counters. Those consequences are incomplete. 6e8c0 case 6d → 954a8 delegates the ruler name to the clan. The first foreign ruler uses the same chief we just generated. Don't extrapolate that to a player ruler, a replacement chief or an abdication.
* Close the election report. Scene 716 at 0x1c249e uses ED00, the ruler's gender and D400 for the rite announcement. Choose to enjoy the occasion. At 251 the roll takes the success branch to 2bd. Hengall completes the rites. 42f0 clears and 4331 becomes one. **This puts another clan on the throne. It does not establish victory.**

The original Save script interprets −1 as failure. In Fire 1333, 640 ran and 639 was already waiting when management returned. Pressing Save produced a spurious disk-space alert. We still refuse to serialize an outstanding encounter or picker. Show the reason and return 0 to 747bf2 in this case. On the repeat the on-screen notice appeared, the game stayed in Controls and no save was written. Return to Food, advance one action, promise the dead warriors to do better and save. Earth 1333, tick 14667, 888 people, 141 cattle, 297 goods, 424 food and 18 magic. Cold restore and resave preserved the 123 bytes of the DIP3 extension, which adds royal clan 22 and validates that it belongs to the tribe.

Four more actions reached Storm. 329 at 0xb073a (annual obligations) rejected 9e03 at word 179. Check remote goods and the following 736 before treating the clan's resources as accurate. 1037 at 0x2aaee6 also skipped. The rival election route, our own nominee, the other speakers, the royal failure branch, later reigns and victory remain open.

Using the same [function count](#how-much-of-opal-can-we-measure), player 585 had about 63/282 (22.3%), 605 had 74/282 (26.2%) and 615 has 76/282 (27.0%). The two new entries are the aggregate counters. The reproduced Trickster result bypassed the alternate speech contest that consumes them, so they still need a gameplay check.

### Orlev stands for election

Windows GOG original, same hashes. New route from before the Anzarni meeting. Follow the successful moot to 663 and choose the first answer. At 59 the game builds its own shortlist.

* 721 via 7779c selects the highest score in a list, keeping the first tie. 713 uses 4326a with −2. 7e561 maps 1–7 to the seven skills and 15 to 7d9b4. The preview uses available nobles and estimates the latter from three base skills. Add the chief, war leader and lawspeaker. 44a42 → 41ac8 prefers the ring for the war leader and falls back to the clan. The implementation uses the principal Combat and Leadership terms in 7e7d2. Cult and blessing bonuses still need work.
* Store these as people, suppress duplicates and run 403 on a snapshot. The filter at CB removes worshippers matching either 80 or 10. The existing 66a picker can take the resulting set in 4010 instead of its former inline threshold expression. This is an encounter-local list limited to 64 IDs. Seven portraits appeared. Choose Orlev in the second row and confirm. His ID came back tagged 7ff2000f.
* The next question (675) distributes gifts. 138 goods across three other clans is 46 each. Their cattle and goods are separate from ours. 06bba reads +c and +62 from record offsets 6 and 78. Later 329 and 332 also use food at 74. Keep those book balances in the campaign. The foreign economy and the market's long-term supply response remain incomplete.
* At 115, 677 via 74120 asks for picker 19. 8ea3a sums foot and mounted like picker 28. KODP5182.mxx 75693b at 0x32c0b19 asks for a non-indexed muster. 4999a calls 43740(5), which excludes the craftsmen's half before applying the clan coefficient. Reuse the existing strength estimate. Initially the slider retained the previous gift amount. Now it starts at zero and offers up to 201 foot and seven weaponthanes here.
* With 138 goods, bring 114 foot, appoint the candidate himself and watch him lose to the Greenwing. A second run with 250 goods and the war leader speaking also lost. 727bd scores the gifts. At 72863 the x86 arithmetic adds half the horses (double at b87b0) to cattle and goods, truncates and divides by the adjusted divisor. The score rises at 1, 4, 8, 15 and 22 units. The condition at 1d5 checks whether five times mounted plus foot exceeds 75.

For the winning run offer **164 goods**, bring 114 foot and let Orlev speak. At 4015 the base skill was 300 with a modifier of six against difficulty four. After the vote, ED22 names the local ruler and the royal clan is 1. 716 offers a different list than Hengall saw. Enjoying the occasion reached the unsupported death path at word 267. Dismiss the warning and lend magic instead. Orlev completed the rites, the script queued three events and the dead warriors returned. Promise to do better. In Earth 1333 save at 888 people, 133 goods, 424 food and 16 magic. Cold load and save again. The 311 bytes starting at DIP4 matched, including person 15, clan 1, the Orlevi name and the remote stocks. Older versions load with the starting remote stocks. These are experimental ScummVM checkpoints.

### The price of a promise

After the foreign king route, advance through Earth. 329 (0xb073a) charges 36 goods per contributing clan on the Namolding branch. This led to a call to 736, not another invoice. 71ef0 → 38b1d checks the chosen spell via 3b882, invoking 39268 only if that check succeeds. The shipped state in this run already had the crop benefit. The next effect tried was unknown. We support this early return, leaving the sacrifice itself unimplemented. 682 via 7870b supplies a special fraction 7fff. 661ff schedules by ticks until year end via 37500. It's unrelated to a normal season count.

In 1037 (0x2aaee6), 70f uses an extended mask and 6c8 calls 6aafa → 30cb0, relation byte +c. Korlaman of the Kardarvi accuses one of us of belonging to a Chaos cult. Choose our own divination and then have the ring question the clan. The second choice now occupies the first row. The trace ends this encounter in Dark 1333 with 899 people. Later invite the visitor to the market in 545 and choose Hospitality in 546.


In Storm advance once more. 332 at 0xb0d36 reached 736 at D5 and initially stopped. The spell name table at d8198 has a blank at 65. The effect table d84b8 used by 3b882 has Sureshot at that index. Use the knowledge byte for the effect. The replay from Dark then committed 332 through word 228 at tick 14672. The unrelated Pause - MMusic warning remains at Sacred Time. Active sacrifice effects, other promises and later years need testing.

### How much of Opal?

Count distinct explicit function cases in the Windows x86 dispatch at 6311b from 608 through 74b. Compare with handlers in the encounter interpreter, counting ranges once per number. Exclude data fields, control statements, skill ranges dispatched separately and mTropolis itself. Count an opcode once if some original call form has an implementation. That includes limited behavior such as the unknown-effect return of 736.

| Windows preview | Functions reached out of 282 | Share |
| --- | ---: | ---: |
| 585 | 63 | 22.3% |
| 605 | 74 | 26.2% |
| 615 | 76 | 27.0% |
| 629 | 81 | 28.7% |
| 641 | 89 | 31.6% |
| 653, 661, 669, 676, 686, 693 | 89 | 31.6% |
| 700 | 90 | 31.9% |

The five additions through 629 are 677, 682, 6c8, 6ff and 736. This is an estimate of function breadth. A count of complete implementations would be lower. It cannot tell us the fraction of playable content or coverage of all mTropolis plug-ins.

### The ending signal

9030c reads winlose via 924d0, a signed word at scene +722. Follow the write at 76cc0 back through 74bb8 to function 72b. Export labels around these addresses disagree with the executable instructions. Check the call sites. In scenes.dat 1329 requests +1, 1271 and 1272 request +2 and +3, and 1330 requests −1. Winning the vote and passing the rites have yet to produce any of these results.

### The ten-year ring

On the short campaign in the same GOG original, the election has an effect outside the script. The x86 player-clan setter at 88728 tests a transition from zero at +190, the length from 374c0 (62a19 also writes variable 4c), a pending 1325 and a previous visit to 1326. In the preview, apply that test when committing the change of EA. This works for the first election. Succession, loss of the crown and older saves that already passed the election need separate checks. Replaying from before the vote is important.

From the Anzarni save repeat the 164-goods campaign, lend magic, answer the dead warriors and spend another action. At tick 14665 the draw was two raw ticks. The exact scenes.dat offsets are 391342 (1325), 39135e (1326) and 3915e4 (1327).

1. The check in 1325 uses CA00. 6e8c0 case 4a reads the tribe's ruler and our person at +a8. Restrict the person lookup to the player ruler. 1326 then needs a random clan drawn from 68a minus 68e. At 6b4ce the second set consists of neighbors with the flag at relation key +e, excluding kind two.
2. The armband page reached its final word 39, then disappeared. The condition marker FFFE maps to ordinary scene type 1 in 8e792. It has a caption and **zero** choices. Accept such pages and handle Continue like narrative heroquests. Click Proceed. 742(0) at word 32 clears all ten performed flags (75cd7 → 886f0). At 14667 the script scheduled 1327 with priority −10.
3. Five answers appeared. Thank Einarth and close. The script set 174 to one, 390 to −1 and scheduled 1328 at 14777, exactly 110 ticks away. Save in Earth 1333 with 893 people and 131 cattle. The new save retained that pair of 32-bit integers. This was an ordinary input route from the earlier seeded campaign. The other four choices have not all been exercised.
4. A separate restore reached the Orlanth and Aroka quest. Hindala failed entry with 69 helpers. Back on the main run 1337 at 39add8 (a dispute between two members) skipped. In Storm send a large caravan with Karendra and trade goods for cattle at Greenwing. A return of 31 cattle for 25 goods brought the herd to 164. Winter consumed the remaining food. Natalina reported starvation on entering Sea 1334.

### Testing the judgment

In 1328 at 392882, the script tests 174, flags either cattle or population below 300, then counts **distinct** completed quests via 73a(0). 756bd reads ten flags via 27990. On this path, two completions including the patron's quest count as three points. The patron mapping remains approximate. The final test also requires variable 71 above five and no shortage flag. These conditions come from the supplied script, with no threshold added to the player.

For an isolated test, use private instrumentation on a disposable copy of the post-rites state. Queue 1328 immediately with the ring active. Run once with 420 cattle and quest flags 7 and 8 set and again with 200 cattle. This deliberately omits ten years of play. No fixture, game binary, modified game data or diagnostic switches are in the patch.

* Both branches first stopped when 6bd inspected clan 1. Use the home muster there. For foreign clans use the strength estimate and the stored weaponthane count. 6a494 tests average strength at least 251 or guards at least 21. 6a580 tests below 150 or below three. 719f6 and 71d1f test fewer than 32 and over 100 goods. 26a4f and 26b7c check cattle against population and plowing needs (36bb9 and 36bde).
* The two screens at 392990 and 3936d6 produced +1 and −1 respectively. The victory initially printed the integer handles of the player clan and tribe. Resolve them to Turtle and Orlevi. Proceed opens Save and Quit without sending the usual response. Commit the ending on initialization, once. Save now succeeds on both screens and the new saga text is present. Loading a finished campaign and the longer game endings are separate checks.
* The eight new function cases are 61d, 62a, 6bd, 6be, 6e9, 6ee, 72b and 73a. This brings the estimate to 89 of 282. **The live campaign has not won.**

### Who testified?

The skipped hearing at scenes.dat 39add8 (1337) is now playable on this branch. Restore the Earth 1333 ring save and use two small sheep slaughters. Greenwing priests accuse Anzarni tricksters of redirecting a plague. Ask the two sides for evidence. Randella says the tricksters are lying. Choose the priests, read the verdict and close. Save in Dark 1333. An independent run used divination and the same ruling.

* The first failure in the hearing was word 25, a history paragraph. EC0B and EB0B are different forms of the same ruler title. See 6fa59 cases 6b and 6c for the gender and capital letter. ED22 reads the ruler via the player clan handle. Relation properties like 9963 must use the specified clan variable. The two parties do not share the most recently selected clan.
* The first successful interview gave credit to a witness named 0. Windows x86 79429 takes the winner of the attribute check, calls 75930 and publishes person variable 4e via 67ca4. 40852 ranks Custom with a worshipper bonus, then returns the unmodified skill. 789a0 handles a specified person. Keep the person tag in the script's pending writes. Which person wins a tie and the fallback when none qualify still need wider validation.
* 37640 and 37740 read relation words +12 and +26. 4d980 and 4d9d0 write those words independently. The verdict can increase both the obligations of one party and contributions from the other. Preserve both in the save extension. Test other verdicts and the paired penalties separately.

### A shorter list of heroes

Fire 1334, select Magic, Quest, Orlanth and Aroka, Leader. In opal.mfx at 11098f the script 27f983 checks the event type and reads the player clan's listcount and list[myID] before asking for the picture. Twelve portraits appeared in a run with repeated missing-list warnings. 4999a at the list key dc608 passes the group created by 40f91 to 4441a and 4472f with the current sort order. The index is one-based and out-of-range reads return −1. Share the existing sorter with that eligible subset. Six portraits now appear in Magic order, with Harmast first. Choosing him by portrait, checking Helpers and performing the ritual named him in the quest. The previous warnings disappeared.

### A wound and a lost skill

From the same Fire 1334 checkpoint trade goods for cattle with Greenwing. Start the quest with Korlmhy and helpers. Choose protection from kinstrife, the first answer about the brothers, the earlier Daga path and then fight the enemies for trophies. At 40041e (1430) word 1c1, Gagarth's blow subtracts one from E54B, then 722 applies the wound separately. The first implementation rejected the entire choice.

6fa59 and 7ce86 read Combat. 70d3d indexes the person from the low byte of the property, uses 71190 to clamp at one and writes a double at +40. E3–E7 and E9–EA correspond to the seven skill slots. E8 is separate. Support whole-number increments and decrements using the existing hundredths, stage them inside the trial and rebuild the visible description from the current values. Fractional changes and all bonus combinations remain unverified.

The live roll took Combat from 356 to 256 for person 12. A speculative run had even reached 156. Korlmhy got past Gagarth but lost to the troll. Protect the goods in the ambush and save in Earth 1334. A cold load and resave both held 256 at DIP6 + 4 + 2 × (11 × 7 + 2). Earlier public saves reconstruct unchanged skills from the founding data. This adds property support without adding a new encounter function to the percentage above. Encounter 876 still skipped on this branch.

After the hearing, the improved route slaughtered pigs in Dark, traded with Greenwing and had 169 food, 910 people and 168 cattle in Sea 1334. No starvation on this repeat. The earlier court save and its cold resave matched for the first 515 bytes from DIP6. Slot 4e was 7ff20009 in both.

### Two different penalties

In the original Windows Opal plug-in identified above, 7f11c asks 272c0 for the departing season. In season six, 7f34a passes 157 and zero to 67e8a. The latter goes through 52eb2, which resets the fractional part as well. The preview used to carry the full penalty for repeated heroquests into subsequent years.

There is also a missing link between the Sacred Time budget and the heroquest. 88669 uses 3b92f to store a signed byte and 27760 to read it back. The writer mirrors category 8 into E3 and category 11 into 28E. The game can spend the script balance independently. Copying it again on load would let a player spend the same magic twice. No additional save field is needed.

In scenes.dat at 3fea60 (1426), inspect word F0 for the calculation of 406C. At 20C the ring test includes 40E3 minus 4157 again. Success adds three to 410D and schedules 1511. From 25B the script spends the magic and adds three to 4157 on either outcome. Only 157 resets with the year. The five-word program 1511 subtracts three from 10D separately.

| Checkpoint in the replay | Repeat penalty 157 | Quest magic E3 | Delayed penalty 10D |
| --- | ---: | ---: | ---: |
| Sea 1334 before the fix | 3 | 0 | 3 |
| Same winter and allocation on 661 code | 0 | 1 | 3 |
| After trade and a small sheep slaughter, Fire 1334 | 0 | 1 | 0 |

Restore the Dark 1333 arbitration save, slaughter pigs, send a large Greenwing caravan for cattle, take a small sheep action, close the trade report and assign one point to Quests. Save on reaching Sea. With Helpers and the kinstrife reward, Korlmhy got past entry and reached Gagarth and the troll. The previous run failed at entry. A second run left the point unspent, waited for 1511 at tick 14675 and saved in Fire. Evidence from private diagnostic replays of the seeded campaign, with the earlier assisted opening. The Windows release passed seven separate startup checks. These are property and calendar fixes outside the 282-case count.

### The last roll

* From Sea 1334 dispatch a large caravan to Greenwing, sell goods for cattle, take a small sheep action, close the report and save in Fire. Slaughter 508 sheep and 260 pigs. Trade again and save in Earth. The second stop has 912 people, 168 cattle and 149 food. Continue without reloading. The trader visit 876 is still skipped.
* Send Korlmhy with helpers for protection from kinstrife. Pick the first answer about the brothers and the earlier Daga route. Beat the enemies for their trophies, read both fights and proceed. At 40041e (1430), word 1F0 starts the alternative to fighting the Dark Woman. The pair score 641 comes from 789a0 and 7d026. The named test was missing 65E. Share the modifiers from 7976f with the ring, including the EB and treasure checks. Both answers now led to Storm Bull in separate runs. In a later replay the second choice failed. The follow-up question opened and Yes resumed the fight.
* Do as Storm Bull says. At 402df6 (1433), Combat with the scripted modifier against difficulty 11 determines which result to show. On failure the preview stayed on Storm Bull. The next scene was rejected at word 30 because 719 had only been recognized for a missing companion in news. The quest uses the same command on an active person with a different boolean.
* 771e6 walks the targets and calls 7d169 and 426fb. Both flag values remove the person from active service. Support a single ordinary participant, including an injured one. Mark status 17 once, clear the wound and seat, and use the existing population debit. Retain stable IDs in our saves. Royal succession, sets of people, special flags, native record removal and the distinction at +68 still need work.
* In the replay, person 12 went from status zero to 17 on entering the final page. Close it and the caravan report. Save in Dark, restart and save again. Both the previous casualty and Korlmhy were still marked dead. Five eligible portraits remained in the leader picker. The repeat penalty was three and quest magic was zero.

A reproducibility trap. Loading the Earth save and saving immediately from Population advanced the shared runtime random state by 15 draws and changed the advice text. The separate scene, wording and season seeds matched. Advice selection uses the runtime source, but the exact breakdown of those 15 draws is unverified. The Earth reload lost to Gagarth. Playing forward from Sea reproduced the Earth save payload and both fights. These are assisted replay observations in ScummVM. No original-runtime random parity claim.

### A fraction of Combat

The original 70d3d setter takes its argument via 5365e, including the fractional part. The denominator at B8720 is 65536. At 402546 (1432), word 6A, a failed attempt to help Storm Bull reduces Combat by the larger of one and a fifth of the margin. 670f2 compares its operands via 53540. The result goes to E54B. A separate wound follows at word 74. In our diagnostic replay the command used to reject the choice because 60E was not a scalar. The loss now took person 12 from 2.56 to 1.56. Saving in Dark 1334 preserved 156.

A stronger check comes from 3ff868 (1428). Reload Earth 1334 and send Korlmhy with helpers. Ask to strengthen the warriors. Take the first answer about the brothers, then accept all the blows from Daga. At word 18B the script rolls between two and five and divides by ten. Combat changed from 3.56 to 3.26. The new reader keeps hundredths for skills. This is an approximation of the native double and does not give the general expression evaluator fractional arithmetic.

The same scene has a three-quarter-point award at A4. The final reward at 40347c (1434) uses five fixed-point additions starting at word 177. These are distinct from the script's displayed skill ranks.

### Aroka after the ring

The successful replay starts from the Earth 1334 save above, with the Greenwing return still due. Reload to Population, take a small sheep action, close the unsuccessful cattle report and start Orlanth and Aroka. Use Korlmhy with helpers and ask to make the quester stronger. Take the first answer about the brothers. Let Daga win and fight defensively. Beat the enemies for their trophies, fight the Dark Woman, invite Storm Bull along and do as he says. Read the victory and the reward. Invite Mathrania into the hall and answer Hospitality at the market. Save in Dark 1334 and reload.

Daga took a tenth off Combat at word 15B. The dragon fell and 1434 recorded quest eight. In the ten bytes immediately before DIP6, only byte eight (one-based) changed from zero to one. The other quest still has to be earned. At DIP6 + 4 + 14 × 11 the seven little-endian hundredths were 218, 243, 496, 203, 358, 168, 188. The victory reward added 1.50 Combat, 0.25 Bargaining, 0.05 Custom, 0.60 Leadership and 0.60 Magic. All five and the quest flag survived the restart and a second save. This is the ongoing seeded campaign with an assisted opening. There was no result injection for this quest.

### Storm Tribe after the election

The Making of the Storm Tribe worked before we had a tribe. After the election, the very first screen still showed the last famine report. Scene 1541 (436c54) stopped at word 1E0 on CB00. Further down, the rewards for settled or rebellious clans require counting groups 4216 and 4217. Previously the preview supplied zero for these checks only before the tribe existed.

Windows x86 evidence from the same Opal.r32. The property reader 6e8c0 case 4B calls 712d0 for a signed word at clan +192. Initialization at 05743 and the calls at 618DB and 96298 set zero. 70413 uses 62c90 to store it, limiting the result to three via 0bd90 when the player holds treasure 64. The option text suggests royal disfavor. Keep this interpretation provisional. Support the player-clan property and the stored clan set count, including empty and singleton forms. DIP7 inserts the signed field after the marker and before the skill rows. Older saves start at zero. The successful run verified the zero case. A nonzero value, the cap and leadership changes still need interactive coverage.

Reproduce from Sea 1335 with Korlmhy and helpers. Seven rewards appeared. Improve the clan's reputation. Net the wheel. Fight Rustling Veins. Hit the cube and, when that failed, recite a poem nobody has heard. Seek other clans rather than confront Vadrus. Offer to fight everyone and personally lead the defense against the Night Tribe. One earlier attempt with a different route got Korlmhy killed. The successful route reached 1554, increased kingship and recorded quest seven alongside eight.

The first save attempt after the quest left the old slot in place while a famine report was pending. Check the actual file after the harvest. Trade horses for cattle with the Anzarni, take a small sheep action, close the reports and save in Earth. On a cold restore and resave, both flags were set in the ten bytes before DIP7. The five Aroka rewards were intact. Scene 1328 remained due at 14777, and 71 hex was 24. Earth 1335 had 836 people, 69 sick and 203 cattle. The earlier food crisis cost the clan lives. A second horse trade brought 31 more cattle. Try to trade the eggs, then hatch them and raise the lizards when the children return. Another mission brought 108 food. The resulting Storm 1335 checkpoint had 849 people, 236 cattle and 112 food. This is still a seeded campaign with an assisted opening. Two completed quests satisfy only part of the victory test.

### Two bills in one winter

On the seeded Turtle route with the assisted opening, replay Sea 1335 from before the Storm Tribe quest. Windows GOG scenes.dat 329 at 0xb073a, word 2D1, uses 205 to schedule 149 hex (itself) with 680 and 14C (332 at 0xb0d36) with 682. In player 686, the assessment due at 14689 ran at 14688. That was Fire, so it asked for another assessment in one season. The second ran at 14690. Both scheduled a payment at 14695.

Static evidence from the same x86 Opal.r32. 5f6e6 peeks via 8e266, which rejects a positive delay from 8bbfb. 5f413 walks the queue using 62c60, calls the clan updates, then increments the tick. 78689 uses season from 272c0 to count forward to Earth. From Earth it returns five. 7870b supplies fractional 7FFF. 661ff uses the current one-based turn from 37500 to count to Sacred Time. 8e438 has a duplicate check for 296 hex. There is no such check for 332.

In 693, keep future programs in the queue through advancing. Update the economy and clock before trying the newly eligible program. Random proposals still use the preview's simplified policy. Replayed Storm Tribe, then traded horses with Anzarni, Bachadi and Jenestni. One assessment ran at 14689. Its successors were 329 at 14700 and 332 at 14695. After the hatch in 548 the Storm save held one payment, both quest marks and the original judgment date. The last horse caravan left during Storm. Two urgent food reports took precedence, then 332 committed once at 14696. A separate replay from a pre-fix Storm save still delivered both existing orders. No save rewrite. Exact retail arbitration with multiple urgent reports remains open.

The herd reached 300 in Sea 1336. The pets grew up in 549 at 0x1193f0. Slaughtering them reached the result and the next season. We still had a food shortage. After bargaining with the bandits in 138, the next assessment at 14700 left exactly one 332 at 14706 and one 329 at 14711 in the Earth save. Judgment remained scheduled at 14777.

### The kittens and the plow

Windows original. Same GOG game, Opal.r32 and scenes.dat hashes as above. Static x86 and shipped bytecode evidence below. Observations come from the seeded ScummVM route with the assisted opening. The newly counted function is 6A2. A comparison, a new use of a known property and additional operand forms do not increase the count.

* 1218 at 0x3384b6. Choose the kittens. At word A5, 860 rolls 1 through 5. 833 compares against three minus local 4014, which was one with standing 24. RVA 68099 uses 5fce9 in the ordinary random path, 5338c for less than and 52774 for subtraction. Other random modes including an item exception remain unmodeled. Use the arithmetic reader on both sides and share the six comparison operators with predicate evaluation. The dry run rolled five and took B7. The player's choice rolled one and took B2, then A02 offered the remaining choices. The reroll in this description is the difference between validation and a click, not two rewards. Give one magic via the slider. The ritual added five to AB and queued 1219 at 0x33a5b2. It subtracted five at 14712, eleven ticks later. Saved AB was five before and zero after.
* 952 at 0x26eb62. At word D, 6A2 chooses from 6B3 applied to 68A minus 4025. 6ce38 iterates in order and keeps a strictly lower 27780 score, initialized to 32767. It uses the same militia and weaponthane estimate as the strongest selection. The test found clan 22 with 210 against 233 for the other candidates. This supplied the Namolding in the marriage request. Rangoron was asked to steal a plow from the Orlmarthi. Ask the ring to reconsider. The result accepted a normal bride price and queued 895 two ticks later. Other branches, including the actual theft, remain incomplete.
* 895 at 0x24dffc. All the wedding poems hit the same missing operand form. 649 (Custom and Leadership) can appear without a named person before 801 and the contest type 655. Permit the same skill range as person tests, excluding 645, using the existing best available ring member and approximate contest rules. In a separate replay from Dark 1336, the wedding opened at 14705 with the right names, three poem choices and gifts. Compose for the Namolding. The successful result at 57 increased the clan relation by seven times the contest margin and reached 63. This does not establish retail odds.
* 1036 at 0x2aada6. This was scheduled for 14715 in the saved campaign. News opcode 204 can select DC00 directly. Reuse the existing war leader estimate from the assignment path. On the separate replay through 1337, this restored a six-year follow-up about a young warrior. At A, 615 releases the name, then the script clears 43FC. Verified the change from one to zero across saves.

One limitation during the trade loop is visible at KODP5182.mxx 0x1cb8163. A sell-goods caravan with no goods could fail the dispatch at the final doResponse assignment and the project still advanced a turn. We count only successful dispatches as trades. Check the retail UI and mission validation before changing how empty loads are handled.

### Judgment in Earth 1343

**Reached the short victory in the running campaign.** Seed 93 used an assisted opening and automated pointer input. Development spanned multiple versions of the player. This is a campaign result under a partial simulation. Earlier versions skipped unsupported encounters including 952 and 1036. Their successful replays above were separate. Some empty dispatches advanced time. There was no grant of quest flags, stock, throne, ring or victory in this run. The earlier isolated ending tests used separate state.

After the quests, sell horses for cattle via large caravans. Then trade goods for cattle with Anzarni and for food with Bachadi, closing the reports. Bargain with the bandits. Continue through Sacred Time with Crops, Health, Herds, Hunting and Trade. From the Sea 1339 checkpoint at 14730, repeat the missions and save at 14741, 14752, 14763 and 14774. The last save has 767 people, quest marks 7 and 8, standing 23 and both 329 and 1328 scheduled at 14777.

Cold load that last save. Trade for cattle, food, then cattle. Close starvation and caravan reports. At tick 14777 scene 1328 takes the patron increment at 63, passes 67 and dispatches 1329 from 78 with delay −2. Einarth names Orlev, the Turtle clan and the Orlevi. Confirmed twice including the latest pre-release code. No claim of a complete branch or long-game test.

Click Proceed (117,442), then Save (406,113). The slot changed at tick 14777. Quit and reload. The preview opens Population in Earth 1343 with 331 cattle, 761 people and 310 food. The book at (463,84) opens Saga 74357a. The last year ends with Einarth's assessment after the caravan and starvation entries. This checks the saved history, not a terminal lock on continuing play.

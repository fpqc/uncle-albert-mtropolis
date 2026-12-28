# Maisy's Playhouse, Windows

[Reference at 02a6afc](https://github.com/NostalgiaRealm/Maisys-Playhouse/tree/02a6afc2d4031441aa60cb9185363813660cfe9b), v1.0.0. Its browser build is a separate implementation. Use its analysis as a cross-check. Keep original data, decompiled code and test captures out of commits.

## Detection and catalog

The 1999 English Windows entry is already in engines/mtropolis/detection_tables.h. GID_MAISY, MTBOOT_MAISY_WIN_EN, ADGF_UNSUPPORTED. Compared the repository's file sizes and MD5 of the first 5,000 bytes in original-game-decompiled/original/disc/z_data with the pinned detector.

| File | Bytes | First 5,000 |
| --- | ---: | --- |
| Maisy.exe | 1085952 | ed776bfe63d17a7d57d9625c3efe5a0a |
| data.mfx | 4588716 | 04f20a0a5e721ff0c4f84ee900c99530 |

The actual Windows detector later matched both files. See [the partial-data run](#the-front-door). The [full disc](#full-disc) later matched this pair. data2.mxx is commented out in the detector. The three part lengths sum to 294743286. The catalog starts at 34 decimal. ProjectCatalog::load revision 3 reads 68 entries at 56, stride 42, then two segment records. Use winPos and winSize. The first pair describes the Mac stream. Windows boot starts at 2291742. AssetCatalog at boot +3018 has 2321 entries beginning at +3040. First boot asset at 4571220. The following counts use only project metadata before that asset.

## First loading risks

Stream indices below are zero-based. Look for little-endian FFFFFFFF, revision 2001, 16-byte class field at +14, GUID +30, revision +40, name length +50 and name +56. Confirm coded size at +10 and next object boundary. Five classes occur in the Windows boot metadata. Here are the first records.

| Class | Revision | Count | Absolute offset | GUID |
| --- | ---: | ---: | --- | --- |
| ListMod | 5 | 120 | 249986 | 49FA |
| CursorMod | 2 | 161 | 24A2FD | 27D9 |
| ObjRefP | 3 | 161 | 24AB42 | 3929 |
| MediaCue | 2 | 130 | 2720D5 | 7077 |
| SysInfo | 1 | 6 | 27AE64 | 3907 |

Offsets and GUIDs in the table are hex. In build 700 plugin/standard_data.cpp accepts only MediaCue 1. Each of the 130 examples has a repeated revision then three tagged events, integer flags, destination label 108 in group 5, integer payload, cue label and integer timing. Check the existing MediaCueMessengerModifier loader. In contrast, all six SysInfo records end after the name. data.cpp PlugInModifier::load currently requires two more bytes in every revision 2001 record. SysInfoModifier::load also accepts only revision zero. Test both boundaries. These were static predictions, checked below. Earlier errors are still possible in a full launch.

The class list at 0x22F86D also declares hlPrintBitmap, hlBitmapVariable and hlCaptureBitmap. None occurs in the boot scan. At the pin, boot.cpp assigns bootGeneric, which registers Standard only. Use loadHoologicPlugIn for Bitmap after checking scene records. Preserve 2.0 auto-detection. bootAlbertWin forces 1.1.2 and is unsuitable. The [EXTRAS reference](https://github.com/NostalgiaRealm/Maisys-Playhouse/tree/02a6afc2d4031441aa60cb9185363813660cfe9b/original-game-decompiled/decompiled/plugin__EXTRAS.R32) reports SHA-256 2a4be198cd1c02fca0c921442c0f9c622838a7e14b5423b96ebf6c285b32f5f9. Its x86 MediaCue export at RVA 1BE30 reports version 2.

First gameplay checks are room navigation, Messy Room, a print to file and a profile round trip. The reference's browser tests do not count as ScummVM results.

## Loader replay

Player 708. In the Windows boot metadata before the first asset, 578 revision 2001 plug-in records use five classes. In data2.mxx, test the Windows structures preceding the first cataloged asset in each of the six streams below. That adds 113 records and covers the other three classes. These counts are for those specific ranges. An activity can still use unimplemented operations.

| Zero-based stream | First bitmap variable | GUID | Capture | Print |
| ---: | --- | --- | --- | --- |
| 41 | 7613C01 | 2A592 | 7613DD0 | 7613E35 |
| 42 | 7C50C57 | 2EEEE | 7C50E26 | 7C50E8B |
| 43 | 82CAAF2 | 31440 | 82CACC1 | 82CAD26 |
| 62 | F6E7D8E | 34E4C | F6E7F5D | F6E7FC2 |
| 63 | F983C81 | AE2C4 | F983E50 | F983EB5 |
| 64 | FCF116F | 160347 | FCF133E | FCF13A3 |

Hex offsets are absolute within the main segment. The reference splits it at 99614720 and 199229440 decimal. Stream 41 is Gingerbread. Both capture (2A753) and print (2E030) listen for event 900,39 decimal and point at the same variable via tag 73 hex, GUID 2A592 and a six-byte name field. Bodies after the modifier name measure 0, 28 and 52 bytes respectively. For nonempty bodies the first two bytes repeat plug-in revision 1. Print includes two false booleans, two zero integers and two nulls. Check the order and resulting image on a real click before claiming printing works.

Reproduce with a private debug host and a bounded SeekableSubReadStream per record, exactly codedSize bytes. Construct Data::DataReader at the absolute offset, Windows, kRuntimeVersion200. Call Data::loadDataObject with the project's plug-in registry. Require a non-null object, no read error and final position equal to codedSize. The diagnostic player used Dragon Pass to initialize ScummVM, with the Maisy registration under test. No Maisy scene ran. The host hooks and raw records are absent from the patch.

| Configuration | Exact reads | Remaining failures |
| --- | ---: | --- |
| Original loaders, boot only | 442/578 | 130 MediaCue, 6 SysInfo |
| Corrected Standard and header, expanded sample | 673/691 | 18 missing Hoo Logic registrations |
| Maisy registration and Bitmap revisions | 691/691 | None in sample |

The empty-body rule belongs in Data::PlugInModifier::load. With no body, the class loader decides whether it can proceed. Nonempty revision 2001 bodies must repeat the revision. The new Standard and Hoo Logic revision combinations are restricted to that header. bootMaisyWin uses Standard and Hoo Logic without forcing an older player version. Keep the detector unsupported.

Eleven independent small controls passed. Accept empty revision 1 SysInfo and Bitmap Variable in a 2001 header and a tagged revision 2 MediaCue. Reject a conflicting repeated revision, a one-byte body, unknown SysInfo revision 3 and the new Bitmap and cue forms under a 1001 header. Continue accepting old 1001 SysInfo 0, Bitmap Variable 0 and MediaCue 1.

## The front door

**Result.** A partial-data test reached the house and foyer, opened both menus, selected level 2, saved on the way to the credits and closed the project. A fresh process restored the selection. This exercises the game scripts in ScummVM. It does not verify a complete disc, original-player behavior, sound playback or any activity win.

### Build and play

Follow the [pinned Windows build](../memories.md#build-the-windows-x64-player). The preview script accepts `maisy` as the third argument or includes it in `all`. The portable series leaves the unsupported status intact. Only [the optional developer detector](../patches/dev/maisy-win-en-detector.patch) changes that status.

Copy the English Windows disc’s `z_data` directory to a writable location. **Also copy `data2.mxx` from the root of the disc into that local directory.** Check that the 294743286-byte file sits beside `Maisy.exe`, `data.mfx` and the original `mPlugins` directory. ScummVM reads the project and player resources. Do not run the old executable or copy plug-ins into ScummVM. Example from the built player folder with a writable working directory in PowerShell, replacing the disc path as needed.

```powershell
$game = (Resolve-Path '.\z_data').Path
New-Item -ItemType Directory -Force .\maisy-saves | Out-Null
.\scummvm.exe --config=maisy.ini --path="$game" --savepath=maisy-saves --language=en --platform=windows --no-fullscreen --debuglevel=3 mtropolis:maisy
```

### Inputs and limits

Windows x86 v1.0.0 reference linked above. SHA-256 of Maisy.exe is `a72b353d62932da2f273c495c6df4fc7bb5fdb1de035984bd446951fe218c5b0`. The matching first segment data.mfx is `7450e44b1b5191c657fe76b65856956e218157855211f3a5e06b5ad4ebfbd657`. The linked Ghidra exports identify BASIC.X32 as `d52dda21c41daaf84828d7dc32c95da7ec6a783e2be2c53fdcc2916f9108e5f9` and EXTRAS.R32 as `2a4be198cd1c02fca0c921442c0f9c622838a7e14b5423b96ebf6c285b32f5f9`. The binary paths below are static evidence. Addresses are hexadecimal RVAs from image bases 00400000, 11000000 and 12000000 respectively. No original executable ran in this test.

There was no local disc. The private test paired the original first segment with a sparse diagnostic input for segment two. It preserves offsets for the Windows records and graphics in streams 6–14 and 27–28. Unavailable ranges, including sound samples, read as zero. The test ends at the end of stream 28. No media or sample files ship here. Reproduce against the intact disc instead. A missing stream header or mToon encoding error in an incomplete test input can simply mean a missing range. Two foyer animations at offsets 4761922 and 4768046 decimal appeared in the actual stream but were absent from the initial catalog scan.

### From records to the screen

1. Player 710 opened the 68-stream catalog, then stopped at data.mfx 24A1C5, type 384, GUID 596C. All 24 revision 2000 Image Effects in the Windows boot scan have 28 bytes after the extended header and name. Data::ImageEffectModifier::load now accepts that header and keeps the existing effect logic.
2. BASIC's newsaverestoremod at ABE0 identifies 4E2. AEB0 accounts for two tagged sources and the trailing strings. B260 and B480 handle dispatch. At 24A878 and 44E322 the revision 2000 records hold two events after four flag bytes, then two 46-byte values, four opaque bytes, five lengths, one skipped byte and concatenated strings. The two targets are s and gameLevel. The second tag 1C identifies path in each scope. Both records carry save.dat, while the variables hold different qualified filenames. Bind the second source at link time, evaluate on dispatch and accept a single leaf below the startup folder. Use the target-specific save provider. The original binary also branches on flags. Only the observed variable-path form with flags 4 has an end-to-end test. No claim of on-disc save interchange with retail.
3. Boot 27CC77, MiniScript 8B093, Tick; Hide. BASIC 19EA0 handles opcode 908 by calling 1DB80 with operation 12. Player 75250 routes callback 1AC to 764D0 and 7A20. ScummVM presents a frame synchronously. This is an interpretation of the redraw path. Compare frame boundaries on retail before relying on exact pacing. Instruction 10 jumps by -10 back to instruction 0. On a 64-bit host the old unsigned offset jumped beyond the program. The boot and six activity samples contain 166 backward and 1120 forward branches, all in bounds. The new per-invocation loop guard is defensive. It does not model a retail iteration limit.
4. Player 465A0 routes textheight to 47C00. The latter calls DrawTextA with width constraints and discounts the last carriage return. TextLabelElement::layoutText shares wrapping and font selection between measurement and drawing. Font-size script 967D can now read the height. ScummVM font metrics can still differ from GDI. System playertype follows 6F190. Stop Play checks classid against the strings from 1A3D0 and 88390.
5. The first title card advanced. The second hung. At data.mfx 44E74F, script 60B1 addresses master.nextScene by a reference to 96886. In data2.mxx stream 8 at +7F, alias slot 1F3 has that instance ID. Stream 9 has 9772E instead. Both omit the name in revision 4. Runtime::instantiateIfAlias now retains the template name so the existing fallback finds master. Explicit names in the older layout still win. The same timer now sends 900,25 to 5FB1 on successive cards.
6. EXTRAS 1000 implements ListMod.forAllDo. The count is sampled before iteration. The plug-in fetches items one at a time and delivers event 505 with the item. ScummVM schedules one continuation per delivery. Sample 271D79 in data.mfx assigns the parent as receiver. On the house route B9CD sends Do to A111, then 826C sends 900,61 to the incoming object. That is the game's broadcast path. The executable's separate list implementation at 34C60 is outside this check.
7. Player B670 uses one-based child access with a default of 1 for childElem. The quit handler 81A02 needs childElem[1]. The debug registry also uses childObject on compound 9EA5, regs, in stream 6. Child access now gets past lookup, but debug registration is incomplete. Scripts 4BF9 and 7688 attempt a compound assignment and an incoming ID write. Then 90EE fails an indexed value lookup and 62FF can request a negative list size during cleanup. The list guard rejects it. Check the authored compound 4896 at 24AAB8 and how the player copies or aliases a compound before expanding assignment semantics.

### Route and controls

Use a clean profile. Allow the intro to advance without clicks. Wait for the overlay to clear on House Exterior Scene (6425). Click the door at 318,352. Wait for PLA Foyer (290A62). Open and close the easel at 42,42, then open the panda at 597,46. Level 1 starts dimmed. Click 378,245 for level 2. During narration the first click may interrupt the voice. Check that 12402B receives the button action. Reopen the panda and confirm level 2 is dimmed. Select Quit at 264,298 and Yes at 226,338. Credits Scene (6EB8) triggers 9EF812 to send 900,14 to the shared scene. Save modifier 9F2B72 writes maisy.maisy1.sav. Wait through Exit Scene for Project Ended. Start with only that save in a fresh profile. Intro Scene 0 sends 900,15 and the panda should show level 2 selected. The easel and level evidence comes from pointer input through a private diagnostic player. A separate forced save test changed 2 to 1 and restored 2 before the UI route worked.

The 27 unresolved cue warnings in this route are accounted for. Four ten-listener groups have 5, 1, 2 and 5 markers respectively in the actual audio headers. Only the trailing listeners fail. For example the house warns on 3–10. Cue 1 posts 900,6 with argument 1. Do not fabricate extra markers. See [the full-disc voice samples](#spoken-cues-and-keys).

Clean player 725 (SHA-256 01223ab44f736b39bfe42cdb1e753711a6a07c8558a18d183fb07d434f56a330) reached the exterior without the input hook. The same executable passed 65-second cold launches of the seven earlier targets. Voyage retained the known BA33B chemin diagnostic. No full replays in this pass. The engine series matched all 38 files against the pin, and the seven separate developer overrides reproduced the detector after line-ending normalization.

Keep the two path variables distinct. Only Maisy1.sav was exercised by the normal exit route.

## Full disc

The 315371520-byte English Windows ISO has SHA-256 `3fc3ddf01412a4044b0f224814382d60a4024e87c77deaac321f935e24bfaf9c`. I copied the files described [above](#build-and-play) without installing the game. The player, first segment and two plug-ins matched the earlier reference. SHA-256 of the second segment is `16a52970804afc71566f50b161a59139d426b75fa04e7c4b05994f459ddc1746`. The clean player reached the house. The following gameplay checks used a private build with pointer input, screenshots, diagnostic coordinates and isolated profiles. No script, score, save, difficulty or game-data edits. Audio went to a dummy device.

Offsets and GUIDs below are hex. Stream numbers are zero-based decimal. Player RVAs are relative to the x86 image base 400000 in Maisy.exe (SHA-256 `a72b353d62932da2f273c495c6df4fc7bb5fdb1de035984bd446951fe218c5b0`). The disassembly identifies the implementation. Input results below are from ScummVM.

### Seven doors on one easel

Set the level with the panda, open the easel in the foyer and click the gingerbread button at 224,159. If narration intercepts a click, repeat it. The first failure on the full disc came from segment 2, data2.mxx stream 31 at 20AAB7F. Script 1B387 sends Go to `modifier.parent.childMod[project.gameLevel + 1]`. The script occupies slot 1. Once the lookup worked, the game chose the next three slots itself.

| Level | Destination modifier | Scene | Completed example |
| --- | --- | --- | --- |
| 1 | 17CBB | 10E48 | Charley, 3 pieces |
| 2 | 165F1 | 11BF9 | Maisy, 5 pieces |
| 3 | 1A7DF | 14E8D | Tallulah, 6 pieces |

Streams 30–36 share the lookup. The other six script offset/GUID pairs are 20A5214/181B8, 20B1113/82C9E, 20B7289/AB244, 20BCA02/A9AB4, 20C3D13/A73CC and 20CE1BF/DEC0C. Player B670 uses slots 194 and 1A0. C3E0 walks direct modifiers starting at one. C4B0 and 6DFD0 count siblings. In runtime.cpp the structural and modifier ordinals use separate arrays. The first run with only childMod gave repeated artwork. In data.mfx, segment 1 boot stream 2, the scripts at 2DE435, 2E3D28 and 2E68FA use childIndex minus one to choose the cel range.

### Who catches the click

Click a piece once, move the pointer and click again. A misplaced piece should return. On target, script 12FAC5 (2E026B in boot) checks global position plus registration point against the drop radius and sends 900,255. The wrong position sends 900,257. The last fit triggered EDC4 and the game switched to decorating on all three boards.

* E6779 at 2DDBEB rotates layers through incoming.layer and a list of objects. MiniScript now forwards writes through an incoming object. The temporary movement scripts at 2DF5E0, 2DF69B, 2DF771 and 2DF929 use redraw and globalOffset. Compare 64500 and 64A90 for the position access and 60220 and 62A50 for the flag. The ScummVM compositor still redraws whole frames. Old-bounds trails have no parity test.
* Script 130C5D at 2DEFFC makes the carried element the cursor. Even after the layer writes worked, FED5 occupied layer 250 and its 5 by 5 release child 14571 occupied 249. Every click went to the piece. In the player, A230 assigns the cursor at offset 12C. Both walks in 64D0 skip the exact pointer. Runtime::recursiveFindMouseCollision now skips only the cursor visual and still descends into its children. With this change the click reached unstick. No layer reversal or game-specific rule.
* Decoration script 118B7 at 2FC7E5 also sets a child element’s layer by index. The write path now references the existing child. After adding it, a blue bow and pink dress both stayed on Tallulah.

### Print check

Click the picture at 125,50 after decorating. In segment 2 stream 41, event 900,39 reached 2A753 (hlCaptureBitmap, 7613DD0) before 2E030 (hlPrintBitmap, 7613E35). Stream 43 repeated that order at 82CACC1/30C44 and 82CAD26/2DE70. Existing plugin/hoologic.cpp exportBitmap and render.cpp captured the temporary frame. The first two level 1 PDFs in the save folder contained different 496 by 452 images. Rendering both confirmed the bow on page one and the added dress on page two. The level 3 PDF included the sprinkles. The project hides bowls and buttons. Loose decorations still appear at the crop edges. The [retail frame](#the-edge-of-the-page) confirms the crop. No physical printer was used.

### Sets and lists

The boot stream in data.mfx holds the following scripts.

* At 24AFE5, 4BF9 assigns the incoming compound to DebugRegistration. Player 672F0 calls 671E0 to walk fields by name. ScummVM now copies matching members, including nested compounds and object references. At 24BBE9, 90EE has a write flag on object but only the index flag on the following value. GetChild preserves the proxy. Neither error recurred. The remaining 62FF error came from [shared-scene replacement](#the-outgoing-registry).
* Hide & Seek scripts 9FA3EB, 9F5C27 and 9F44B9 at 38842C, 388970 and 3891C6 choose a set and fill master.aCurSet by index. Window Game uses CAFF6 at 3B53C5 and scene.aClothesTypes, including 3C5D7 at 36CDE2. Both forms need the same named variable lookup as an unindexed access followed by its indexed value. The empty wardrobe filled after enabling those operations. Calc Hang C95B4 at 3B68B9 also reads sortAscend. EXTRAS.R32, x86, SHA-256 `2a4be198cd1c02fca0c921442c0f9c622838a7e14b5423b96ebf6c285b32f5f9`, RVAs 19570, 1A160 and 23900 give the count and sort the list. The implementation handles integers.
* Maisy.exe at 33340 registers named operations. Word, WordCount, Paragraph and ParagraphCount at 32370, 323B0, 32420 and 32460 use 31B50, 31C40 and 31CD0. Word collapses runs of space, tab, LF and CR. Paragraph splits on individual CR and LF bytes. Count discounts an initial delimiter and omits a trailing empty field. Extraction keeps empty paragraphs. Indices start at one. Negative indices count backwards. Ranges span the two bounds. These four calls account for 39 occurrences in the scanned revision 2003 scripts. The scan also found EqualStrings, CharToAscii, InsertString and Lowercase. The implementations follow 32640, 32EC0, 328E0 and 32FD0 for byte strings. Non-ASCII case folding, all argument coercions and the latter four functions in play still need checks.

### Activity checks

See the [completion matrix](#completion-matrix) for the latest results across all three levels.

From the foyer easel, use these coordinates after any voice interruption. Random layouts vary. A successful sample establishes only the action listed.

| Button | Level and observed result | Next check |
| --- | --- | --- |
| 224,159 Gingerbread | 1–3 completed boards, decoration and PDF checks above | [Moved and removed a candy](#three-days-and-a-candy). Compare the retail crop |
| 415,166 Window Game | 3 populated the wardrobe and equipped a striped shirt | [Three days per level](#the-higher-levels). More outfit combinations remain |
| 225,246 Hide & Seek | 1–3 advanced to a second board. 2 reached a third board in 4CDD9 | Check later sets and voice timing |
| 321,242 Messy Room | 1 cleared the playroom. The drum and horn went to the shelf and scene 88E5 advanced to AC4F | [Four rooms per level](#the-higher-levels). Check alternate layouts |
| 418,249 Train Sequence | 1 matched the snake to its flag in E15FF. The train moved on | [Completed all levels](#the-higher-levels). [199C9](#train-and-the-empty-broadcast) remains on 1 and 2 |
| 222,337 Painting Choice | 1 selected the red flower. Maisy repainted it blue and presented pigs | [Idle prompts restored](#painting-choice-idle-prompts). [Level 3 fixed](#the-placeholder-that-stopped-painting) |
| 416,335 Outside Activity | [Boat to Pool and Bridge to Rain](#outside-colors). Level 3 accepted a multipart answer | [Camping to House](#the-higher-levels). Other layouts remain |

### The silent reveal

Level 2, scene 4CDD9. On the bedroom layout click the door at 535,264, behind the bed at 276,243 and the drawer at 131,318. Previously all three characters appeared and nothing followed. The last frame of the animation fired Video Done. The child sound called reveal never sent Audio Done. The narrator’s separate Found clip did finish.

For Cyril, data2.mxx stream 57 contains a type A revision 3 SoundElement record at B7F8864, GUID 50EEA at B7F8872. Its asset index is FFFFFFFF. Maisy.exe at 64500 and 6B080 calls 6DA90. That routine skips resolution for index -1. The asset accessor passes its pointer to 54D50. An unassigned reference compares equal to none. ScummVM previously returned the empty catalog name. The engine now reports null for the unassigned sound index in 2.0 and for a graphic with no media. Actual named audio still uses the existing catalog interface. This does not implement full asset objects.

Boot stream 2 at 347F3F contains If Messenger 7F07D, revision 2002. Its expression reads element.asset, pushes null and compares for equality. Once true, 7F07D itself sent Stop Play to 50EEA, 82354 sent Stop, 857C5 sent Audio Done (900,119) to 4C938, and 653B53 joined it with Video Done to send Movie Done (900,100). 65182E could now report Character Revealed to master 7C7F4. No synthesized completion and no timer change.

All three levels sent Activity Done and loaded a second set. The level 2 garden then accepted 191,242, 243,411, 608,249 and 435,178. The last target was located with a coordinate probe and a grid of pointer clicks over the bush. Seven reveal acknowledgements, two Activity Done events and three Load Set deliveries in this process. Layouts can change on a fresh run.

### Clean build

Windows player 763 SHA-256 `eff57663c7bab04bef4f0494e82c23269338ec9fe0d0966b204d6910ffe5e266`. The clean full-disc run reached House Exterior Scene. The seven earlier titles stayed running for 65-second isolated launches. Voyage still reported BA33B on chemin. These checks do not cover full replays. The portable series matched the 38 files at the pin and the API inventory passed. Detection remains a separate developer opt-in.

### Outside colors

Full Windows disc, isolated input probes, prompt identification by AIF name in the dispatch trace with dummy audio. On level 1 in 189E59 I clicked the flower at 309,136 during OUt_L1BalloonCharley.AIF. Region 1EC16 answered Wrong Choice (900,340). The confusing part came next. Ask (900,335) caused 71F7A1 to send Correct (900,336) to mark the next target. In data.mfx, 71926D at 3776AA sets the level 1 paint color and A19E9 at 3ABDC0 sends Set Color (900,345) to the brush. Look for Right Choice (900,339) from 1D07C to score an answer.

* Level 1, Boat layout. Wait for the shield to clear after the prompt. Tallulah’s boat at 246,419 turned yellow. Maisy at 464,323, Charley at 158,295 and four bushes completed the board. Pool accepted the sun at 234,78.
* Level 2, B0E06 Bridge. Peach on the leopard produced Wrong Color (900,341). Yellow at 127,116 then 321,221 worked. Blue water (178,151 then 359,431), brown log (81,117 then 331,339), green grass (35,117 then 280,61) and blue shirt (182,116 then 519,216) led to Rain and the Tallulah prompt.
* Level 3, 164378 Camping. Green on Charley’s head (418,206), tail (559,346) and arm (545,295) earned Right Choice only after all three. Maisy’s pajamas came next.

No rendering change. Follow the current prompt when the layout varies.

### Painting Choice idle prompts

Same x86 player and Ghidra reference as above, addresses below are RVAs. Project attribute paths 59330 and 598C0 reach 5A240 and 5A220 for userTimeout at +92. Writes reset the timestamp at +96 via 5A200 (timeGetTime scaled to 60 ticks per second). Input paths include 9300, 93A0 and 9410. In 5A4B0 the 5A250 check requires a nonzero interval and a tick strictly beyond the deadline. Event 709 hex (1801,0) originates at project, shared scene first via 9610 then main via 9600 (compare 53F0 and 53E0). The player resets after delivery.

The ScummVM implementation uses elapsed play time and rearms when queuing the pair. It skips transitions, accepts zero to disable and rejects negative intervals. Any queued input resets the clock. One original polling branch tests changes on both mouse axes. Single-axis parity and projects with a nonzero startup default remain unverified.

Windows data.mfx boot stream 2, easel 222,337. Use the activity click at 321,240 to interrupt the introduction. Previously 7B2E8 at 396553 failed to set project.userTimeout on User Playing (900,166). Now its 5 × 60 write starts the clock. Diagnostic player results follow.

* Level 1 project 216B reached shared 9F55 then main B62D. 7D30D at 396793 sets 8 × 60. 7EBA8 at 39689E sends Play Prompt VO (900,169), starting DRA_L01PromptVO.AIF. Nearby frame stamps put arming at about 67.8 seconds and hints at 72.8 and 80.8. 7FB4E at 396B04 disables the listener after two hints. Further timeout events still arrive.
* Select the red sock at 217,376 for the next board. Armed near 119 seconds, moved to 301,321 near 122, hint near 127. This checks the input reset independently of the second hint.
* Level 2 main 7144 requested Play Group Specific Prompt (900,283). Level 3 main 8425 used 900,169 like level 1. These checks establish dispatch, without judging the sound.

### Build 770

Clean Windows SHA-256 `8e293f49331b65be6e09edf1c088e4207b8bfc5f5c57cfbb923ea38032520b95`. House Exterior reached. Seven earlier games passed 65-second startup checks with the known Voyage BA33B chemin diagnostic. No full replays. Patch comparison and API verification passed (1,209 entries across 137 cases).

### Train and the empty broadcast

English Windows full disc, input-hook build 767. On entry to E15FF, 11AC9 sends Show Train (900,392). 171DA broadcasts Show Car (900,415) to 593D8 without a value. In data.mfx at 3F5CE7, 199C9 tries to index element.childElem with incoming + 1. That listener fails. The same broadcast still reaches the cars. For example 20837 sends Enter to the snake car 670C9.

In the matching x86 BASIC.X32 Ghidra export cited above, RVA 19EA0 handles opcode C9 by getting two operands via 19DC0 and calling 1AE80. Its scalar path calls 19AA0. Null type 0 can acquire type 3 or 19 hex from the opposite operand, but cannot acquire integer type 1 that way. The mismatched addition returns FFF2 hex. This supports rejecting null + 1. It does not establish how the original player reported the error. Keep the diagnostic. Changing null to zero would introduce a new send to child 1.

After the close-up and the scrolling flags, click the matching animal once. This layout accepted pig (347,406), frog (135,377), sheep (179,429), goose (518,359) and snake (529,398). Wait for the train to stop between clicks. 1153D sent Activity Done (900,36), the populated reward train crossed the screen and the foyer returned. Pointer replay with isolated saves. No script edits.

### Three days and a candy

* Window, 16BF50. Confirm the scene level in the log. An attempted level 3 menu click landed during narration, so this run counts as level 1. Use the DressFor audio filename to identify the day. The swimsuit produced Wrong04 on Bike. The yellow shirt (129,213) and striped shorts (108,208) advanced to Snow. Coat, hat, shoes and blue trousers completed that day. Red shirt (166,216) and green shorts (205,212) completed Ball. CBE10 sent Activity Done and the foyer returned.
* Gingerbread, 10E48, build 773. A coordinate probe assisted the three panda placements. Once past narration, click the green candy at 486,150, move and click at 325,235. Pick it up again and place it at 352,278. Returning it to 486,150 left the bear bare. Verified each position in a frame. Print at 120,48 produced a PDF. This checks removal and export, without a retail crop comparison.

### The outgoing registry

Windows data.mfx boot stream 2, script 62FF at 24C4FD. Before the fix, F07F ran on Scene Ended, then E591 sent unRegister Debug (900,20) carrying B795 to 1937C. ScummVM materialized that shared scene during cleanup. It had no matching entries. 5125 iterated the lists and 62FF tried to shorten empty lists. The foyer had been using 37B6.

Original Maisy.exe RVAs 9610 and 7EE0 read and install the shared scene at +9E. At 81B0 the player retains that pointer through a virtual call at +234 and delivery of Parent Disabled (2002) via 6B730, then clears it. This is static evidence for lifetime, without a retail message trace. In ScummVM the transition planner assigned the destination before draining the old scene’s queued events.

Runtime::setTransitionSharedScene keeps a separate outgoing reference for 2.0 lookups until the old shared scene’s unload action. Project close also clears it. The planner can still schedule the destination. Earlier versions and list bounds checks are unchanged. Repeating the foyer exit sent B795 to 37B6. The diagnostic build entered Train, returned via House, entered Messy Room and separately reached Gingerbread with no 62FF errors. The Train arithmetic warning reproduced independently.

### Four tidy rooms

Build 773, same process after leaving Train. At the easel select 321,242. Wait for the animation after each selection. The level 1 arrangement in this run was as follows.

| Scene | Successful pointer targets |
| --- | --- |
| Playroom 88E5 | Guitar, horn, coat, crown, crane and horse |
| Bedroom AC4F | Red laundry, hat, pajamas, two books and the yellow hanging item at 405,128 |
| Kitchen 6433 | Milk, butter, rolling pin, jar, carrots and plate |
| Shed 87D9 | Paint can, shovel, broom, boards, drill and paintbrush |

The bedroom floor can be empty with one item left. A coordinate probe identified visible wardrobe item 7AE6. Clicking the yellow shape on the door sent Mouse Down to that item and opened the wardrobe. In each room ACEF0 sent Activity Done (900,36). Maisy appeared in the shed and the foyer reloaded. Across both activities 62FF ran 20 times with no failures. Only the known Train 199C9 script warning remained.

### Build 775

Clean Windows SHA-256 `42830844f6d4a319f8fb0b415c83a4f0efad5803329be3f042a4c5ff2f598235`. Same gameplay code as probe 773. House Exterior reached and seven earlier games passed isolated 65-second launches. Voyage still reports BA33B on chemin. No full regression replays. Ten patches matched 38 engine files. API checks covered 1,215 entries across 138 cases. Seven Windows launchers verified by hash.

### The higher levels

Windows full disc as hashed above. Private pointer harness, build 773 with the same engine as clean 775. The scene names and outgoing Activity Done (900,36) messages confirm the levels. Narration went to dummy audio. I used prompt filenames, screenshots and the event trace for answers. Layouts vary. Some menu clicks only stop an introduction, so check the scene before counting the run. No level or score edits.

* **Outside 3, 164378.** RNG seed 787. This run switched from 1 to 3 via the panda and reentered Outside from the foyer. Wait for Ask. The Camping sequence was Tallulah’s dress (pink), Tallulah (yellow head and both arms), Cyril (brown head, tail and feet), backpack (dark purple), blanket (lavender), Charley (green head, tail and arm), Maisy’s pajamas (red). The blanket rejected light blue. Click the strip below the characters at 409,465. Seven Right Choice messages from 1D07C, then 9FB1F sent Activity Done and House asked for windows.
* **Train 2, 187FE.** The trumpet flags look alike. Read the five Play Car for Animal targets from CA3F9. This train needed goose, duck, frog, sheep, pig. Snake got a retry. The background 199C9 warning persisted. **Train 3, 19402.** Count the groups. Load every member, waiting for each click to register. The sequence was eight birds, one snake, three geese, seven frogs and five pigs. Both levels reached 1153D and returned to the foyer.
* **Window 2, 3B423.** Vegetable picking took the straw hat, red and green striped shirt, blue overalls and red boots. Queen took the crown, costume and scepter. Train took the blue hat, yellow shirt and blue overalls. **Window 3, 14DF44.** Picnic took the black and white striped shirt and drawstring shorts. Fancy Pink took the pink party dress, pink socks and red party shoes. Farm took the straw hat, blue overalls, boots and red and green striped shirt. CBE10 sent Activity Done three times on each level. Both returned to the foyer.
* **Messy Room 2.** Playroom D9005, bedroom 190530, kitchen 18C817 and shed E237C each needed ten single-click matches. **Level 3.** D7EA3, 18C527, 192124 and DE9A5 needed fourteen each. Click to carry, move and click on the container. A bad drop snaps back. I used the object name from the mouse trace to choose containers for the later rooms. The tiny kitchen item missed at 390,304, then hit at 385,303 and went into the sink. Count 124FA2’s Item Matched to B616 and ACEF0’s Activity Done per room. Both levels returned to the foyer with no script errors.

### The placeholder that stopped Painting

In level 3 scene 8425, click an item after the introduction. Before the fix a swing (set 13) and a lemon (set 24 in a fresh process) both stopped scoring. 9FA11 sent Item Selected (900,167) to D571. The first listener 2C992 broadcast Disable Button. 9EAB9 sent Attrib Set (1200,6), cel = 1, to A303. Nothing reached the second listener 2AF3F. The screen kept drawing but no other picture would take a click.

The English Windows data2.mxx record at **0x5A51749** in stream 40 is type 8, revision 1, GUID A303, named removed. It is a graphic with no cel property. The Windows boot listeners 2C992 and 2AF3F start at data.mfx 0x2AA45A and 0x2AA4FA. The original x86 Maisy.exe at RVA 6BAD0 handles 4B0 hex by resolving the property through 17010 and calling the virtual setter or 16070. The handled flag starts at one and neither setter result replaces it. This is static evidence, without a retail replay.

In ScummVM, Structural::StructuralConsumeCommandCoroutine passed the failed lookup to CheckMiniscript in coroutine_exec.cpp, producing kVThreadError during the nested broadcast. For 2.0 Attrib Set, a failed writable reference lookup now ends only that receiver’s command. The enclosing send continues. Unresolved numeric attribute IDs, actual write failures, script assignments and earlier runtime versions keep their checks. This is a command delivery change, with no special case for a name, type or game.

Probe 792 with seed 793 accepted balloon, rake and dog. Seed 794 rejected the washing machine, then accepted chicken coop, toy box and paint can. Both produced an answer at 2AF3F on every attempt and reached 7ED80’s Activity Done and the foyer. The initial menu and random state can affect reproduction even with a fixed seed.

The same two processes returned to the easel and switched to 1 and 2 respectively. Level 1 accepted donkey, pink butterfly and little sheep. Level 2 accepted refrigerator, balloon and turtle, including recovery after scissors. Both reached Activity Done and returned to the foyer. No MiniScript errors were logged in either process.

### Completion matrix

Cumulative English Windows evidence from diagnostic builds through 792. Each cell represents at least one solved board or round. For Gingerbread the marker is Puzzle Done (900,215) to master 12E7E followed by decoration. Elsewhere the cells identify the receiver of Activity Done (900,36) in hex. The test covers all 21 combinations across builds. It does not exhaust randomized content or represent a single continuous replay.

| Activity | Level 1 | Level 2 | Level 3 |
| --- | --- | --- | --- |
| [Gingerbread](#who-catches-the-click) | Puzzle Done | Puzzle Done | Puzzle Done |
| [Window](#the-higher-levels) | 16BF50 | 3B423 | 14DF44 |
| [Hide & Seek](#the-silent-reveal) | 169F5C | 4CDD9 | 50371 |
| [Messy Room](#the-higher-levels) | 88E5, AC4F, 6433, 87D9 | D9005, 190530, 18C817, E237C | D7EA3, 18C527, 192124, DE9A5 |
| [Train](#the-higher-levels) | E15FF | 187FE | 19402 |
| [Painting](#the-placeholder-that-stopped-painting) | B62D | 7144 | 8425 |
| [Outside](#the-higher-levels) | 189E59 | B0E06 | 164378 |

### Save and input checks

* Full-disc cold restore. After Window 2, quit through the panda menu and confirm. The game passed through Credits and Exit to Project Ended. Copy only the newly written maisy.maisy1.sav into a fresh profile. On relaunch, 9EFEC7 sent Restore Game (900,15) to 37B6. At the foyer the panda showed level 2 dimmed. This verifies the selected level only.
* Keyboard. Scanned the Windows segments for type 302 hex, revision 2003. In the foyer and Outside, Space reached 48F2 and 4B71, and X and V reached the alphabet handler. Return reached 3069 in Gingerbread 2. Escape did not open a menu. The X and V records at data2.mxx 760A492 and 760A523, and 7C43D61 and 7C43DF2, sit beside editor placement notes. No corresponding show or hide command appeared during ordinary puzzle input. Treat those bindings as editor aids pending contrary evidence. The debug arrow handlers 3BEF and 47CA in data.mfx were not exercised. The harness sent key events directly to the runtime.
* Cursors. CursorMod revision 2 records in the Windows streams reference labels 10005, 10009, 10010, 10011, 10013 and 10015. Boot log at debug level 9 confirms 26 Windows groups from the player and 35 from the plug-in path. All six exist in both Maisy.exe and mPlugins/CURSORS.C32 (SHA-256 `201fb19b742d2955620de186c1c2462e46a52a8fc1726c08ce34e31504aaff51`). The original player scans .c32 at 36FF0 and 10FF0 tries module handles until LoadCursorA succeeds. ScummVM loads the player first, then CursorGraphicCollection::addWinCursorGroup replaces duplicates with the plug-in groups. It prefers the second variant when available. The [same-control comparison](#hands-and-hotspots) explains the color difference.

### Build 795

Clean Windows player SHA-256 `6fe04dfae717bf66a3c78fcfd4ce0e83ddc2daa96973b806347d69fe249a770a`. The Painting tests used the same runtime with private input instrumentation. The clean player reached House Exterior and the seven earlier games passed isolated 65-second startup checks. Voyage still logged the known BA33B chemin warning. Ten patches matched 38 engine files and 1,215 API entries passed in 138 cases. All seven local playtest folders use the same verified executable. No full earlier-game replays this pass.

### Retail comparison

I used the [English Windows disc](#full-disc) in PCem v16 with Windows 95 at 640 × 480, 256 colors. A disposable guest disk held the first segment, player and plug-ins. The mounted disc supplied segment 2. A separate guest helper moved the pointer, sent clicks and sampled the guest clock and cursor. The comparison player was the clean Windows build 795, windowed on an isolated desktop with fresh profiles, ordinary Windows input messages and no engine input hooks. Each player rendered its own audio to a private file. All media, profiles, recordings, screenshots and exports stayed local.

#### The edge of the page

Choose the Panda puzzle on level 1, complete it, put a green candy on the chest and click the picture beside the house. In retail the buttons vanished for one sampled frame. The boat, crown, wand and loose sweets stayed in place. The buttons came straight back. No print dialog appeared in this guest. This checks the composition at capture time. Paper size, printer margins and physical output remain untested.

* In data2.mxx stream 41 the 64-byte Print Frame record at 7613BC1, GUID 10CB0, contains (72,15) to (568,467) twice. Modifier 158CF sets the position from printPos and 133B7 shows the frame. The [capture and print messages](#print-check) follow.
* In the shipped x86 Bitmap.r32 (SHA-256 `9492053f007a95225d5b0e557382c7f49e7340cde2ce22e4899542eb29dd5cf5`, image base 10000000), Ghidra shows RVA 17D0 using the active window's child DC. BitBlt starts at the supplied left and top, with width and height calculated by subtraction. The print routine at RVA 4120 passes the full DIB from (0,0) to StretchDIBits after printer setup. There is no second trim to the character outline in this path.
* Compare the PDF's embedded DeviceRGB image directly, before page scaling. The best registration of the 496 × 452 image in the PCem capture was (73,16). The guest display has a one-pixel inset. Moving the comparison a pixel sideways produced over 8,000 mismatches. With the green candy aligned, 224,056 of 224,192 pixels agreed within three levels per RGB channel. The other 136 were exactly the opaque mask of cursor 10005 at the picture button. The PDF correctly excludes the system pointer.
* The clean run with seed 802 produced an undecorated page first because the introduction intercepted the first pickup. After decoration, the candy was one pixel left of the reference. Picking it up at (322,219) and dropping at (323,219) moved it one pixel. The third PDF then matched the diagnostic export byte for byte. Three distinct files survived. Keep the compositor bounds and the loose decorations.

#### Hands and hotspots

Retail at the easel (42,43) and the print button (120,48) matches all 136 opaque pixels of the monochrome 10005 hand from [CURSORS.C32](#save-and-input-checks). GetIconInfo gave (6,1). At the same easel the clean ScummVM frame matches all 136 pixels of the 8-bit variant within display rounding, with the same hotspot. The fill is white on Windows 95 and peach on ScummVM. As a control, loading CURSORS.C32 as data on the current Windows host and calling LoadCursorA on 10005 returned the peach version too. Switching the engine to the first resource would impose one Windows configuration on every game.

The retail puzzle hover at (160,241) matched all 179 opaque pixels of 10010 with hotspot (7,5). The guest helper also saw (7,5) while carrying a piece. The arrow at (160,241) on a different board matched 10011 at (0,0). A shared hotspot alone cannot distinguish 10009 from 10010. The other resource variants have no exhaustive on-screen comparison.

#### Spoken cues and keys

The two sampled sound elements use 22,050 Hz, 8-bit mono data. Offsets refer to the Windows second segment. Durations use sample counts.

| Cue | Stream | Sound record / GUID | Audio record / asset | Samples | Duration |
| --- | --- | --- | --- | ---: | ---: |
| INT_HouseIntro.AIF | 12 | 3AACB9 / 313CEE | 3AC0CC / 674 | 130431 | 5.915 s |
| PLA_FoyerIntro.AIF | 14 | 3E1EC2 / 311988 | 3E58D5 / 673 | 523970 | 23.763 s |

I matched short windows of each original voice clip against each player's output with normalized cross-correlation, using 160 ms windows and approximately 100 ms steps. I used guest GetTickCount samples alongside PCem frames. Host recording time alone makes speech seem several seconds too long when the emulator slows down.

* The first fully drawn house and first speech match were about 0.45 s apart in the guest and about 0.28 s apart on the clean player in a separate cold start. The sampling interval was roughly a quarter second. A point 5.5 s into the clip arrived about 5.4 guest seconds after onset and 5.50 s into ScummVM playback. No evidence for a timer adjustment.
* In the foyer both players matched early, middle and late speech. On the clean build the distance between source positions 0.1 and 23.39 s was 23.29 s in the output. The guest clock sampler paused during scripted pointer and key actions, including Space near the end of the line. Late audio matches are less conclusive there. This test would catch a missing line or gross drift. Exact synchronization of every prompt remains unverified.
* In the clean House Exterior window, Windows key messages for Space, X, V and Escape reached 48F2. Return reached 3069 and reset the word. Escape did not open a menu. These messages passed through SDL. The [earlier probe checks](#save-and-input-checks) used direct runtime input.

#### Clean board repeats

Use fresh profiles and pass `--random-seed=N` to the [Windows command](#build-and-play). Let the house and foyer introductions finish. Use the panda for level 3, then open the easel and choose Gingerbread. Repeat a click if it only stops the narration. Click once to pick up and again to drop. On each board the first pickup needed a retry. All three clean runs posted Puzzle Done (900,215) to 12E7E and advanced to decoration without a MiniScript error.

| Seed | Level and board | Pickup → drop in 640 × 480 game coordinates |
| --- | --- | --- |
| 801 | 1, Charley | (481,182) → (271,203), (112,324) → (356,316), (485,299) → (262,286) |
| 802 | 1, Panda | (160,241) → (339,367), (445,222) → (273,280), (154,354) → (322,213) |
| 803 | 3, Charley | (121,391) → (236,198), (547,296) → (371,360), (91,201) → (307,316), (458,215) → (260,369), (128,308) → (317,269), (494,378) → (252,263) |

Two false failures mattered. The probe's initial guess near (320,286) missed Charley. Its placed pieces report (286,285), while Panda reports (323,292). And on an inactive desktop, Windows returned the pointer to the desktop cursor position between posted events. Aligning the private window with each requested position before sending the input removed those jumps. Neither failure calls for changing the game.

Build 795 also repeated the seven 65-second startup checks, including original-data World Broke. The known Voyage BA33B chemin warning persisted. All seven local Windows packages matched their 26-file manifests. The patch and API checks repeated the [same results](#build-795). These checks cover launches and the named activities. The 21-cell table remains cumulative.

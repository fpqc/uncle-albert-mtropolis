# Maisy's Playhouse, Windows

[Reference at 02a6afc](https://github.com/NostalgiaRealm/Maisys-Playhouse/tree/02a6afc2d4031441aa60cb9185363813660cfe9b), v1.0.0. Its browser build is a separate implementation. Use its analysis as a cross-check. Keep original data, decompiled code and test captures out of commits.

## Detection and catalog

The 1999 English Windows entry is already in engines/mtropolis/detection_tables.h. GID_MAISY, MTBOOT_MAISY_WIN_EN, ADGF_UNSUPPORTED. Compared the repository's file sizes and MD5 of the first 5,000 bytes in original-game-decompiled/original/disc/z_data with the pinned detector.

| File | Bytes | First 5,000 |
| --- | ---: | --- |
| Maisy.exe | 1085952 | ed776bfe63d17a7d57d9625c3efe5a0a |
| data.mfx | 4588716 | 04f20a0a5e721ff0c4f84ee900c99530 |

The actual Windows detector later matched both files. See [the partial-data run](#the-front-door). No complete disc tested. data2.mxx is commented out in the detector. The three part lengths sum to 294743286. The catalog starts at 34 decimal. ProjectCatalog::load revision 3 reads 68 entries at 56, stride 42, then two segment records. Use winPos and winSize. The first pair describes the Mac stream. Windows boot starts at 2291742. AssetCatalog at boot +3018 has 2321 entries beginning at +3040. First boot asset at 4571220. The following counts use only project metadata before that asset.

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

Use the original English Windows disc's complete `z_data` folder. Keep `Maisy.exe`, `data.mfx`, `data2.mxx` (294743286 bytes) and the original `mPlugins` directory together. ScummVM reads the project and player resources. Do not run the old executable or copy plug-ins into ScummVM. Example from the built player folder with a writable working directory in PowerShell, replacing the disc path as needed.

```powershell
$game = 'D:\z_data'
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

The 27 unresolved cue warnings in this route are accounted for. Four ten-listener groups have 5, 1, 2 and 5 markers respectively in the actual audio headers. Only the trailing listeners fail. For example the house warns on 3–10. Cue 1 posts 900,6 with argument 1. Do not fabricate extra markers. Check spoken synchronization against complete media.

Clean player 725 (SHA-256 01223ab44f736b39bfe42cdb1e753711a6a07c8558a18d183fb07d434f56a330) reached the exterior without the input hook. The same executable passed 65-second cold launches of the seven earlier targets. Voyage retained the known BA33B chemin diagnostic. No full replays in this pass. The engine series matched all 38 files against the pin, and the seven separate developer overrides reproduced the detector after line-ending normalization.

Next check Gingerbread from the easel, then the print and capture order at event 900,39, the other two levels and the debug registry. Keep the two path variables distinct. Only Maisy1.sav was exercised by the normal exit route.

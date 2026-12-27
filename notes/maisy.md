# Maisy's Playhouse, Windows

[Reference at 02a6afc](https://github.com/NostalgiaRealm/Maisys-Playhouse/tree/02a6afc2d4031441aa60cb9185363813660cfe9b), v1.0.0. Its browser build is a separate implementation. Use its analysis as a cross-check. Keep original data, decompiled code and test captures out of commits.

## Detection and catalog

The 1999 English Windows entry is already in engines/mtropolis/detection_tables.h. GID_MAISY, MTBOOT_MAISY_WIN_EN, ADGF_UNSUPPORTED. Compared the repository's file sizes and MD5 of the first 5,000 bytes in original-game-decompiled/original/disc/z_data with the pinned detector.

| File | Bytes | First 5,000 |
| --- | ---: | --- |
| Maisy.exe | 1085952 | ed776bfe63d17a7d57d9625c3efe5a0a |
| data.mfx | 4588716 | 04f20a0a5e721ff0c4f84ee900c99530 |

This is a header match. No local disc or full launch verified. data2.mxx is commented out in the detector. The three part lengths sum to 294743286. The catalog starts at 34 decimal. ProjectCatalog::load revision 3 reads 68 entries at 56, stride 42, then two segment records. Use winPos and winSize, not the first pair, which describes the Mac stream. Windows boot starts at 2291742. AssetCatalog at boot +3018 has 2321 entries beginning at +3040. First boot asset at 4571220. The following counts use only project metadata before that asset.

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

Next use an unmodified local z_data directory with Maisy.exe, data.mfx, data2.mxx and mPlugins together. Check the first real loader failure, label resolution in Standard::MediaCueMessengerModifier::consumeMessage, and whether event 900,39 captures before printing. Verify the original image dimensions and crop, using a private print-to-file destination. This test has no access to a complete local installation.

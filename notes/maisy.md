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

Offsets and GUIDs in the table are hex. In build 700 plugin/standard_data.cpp accepts only MediaCue 1. Each of the 130 examples has a repeated revision then three tagged events, integer flags, destination label 108 in group 5, integer payload, cue label and integer timing. Check the existing MediaCueMessengerModifier loader. In contrast, all six SysInfo records end after the name. data.cpp PlugInModifier::load currently requires two more bytes in every revision 2001 record. SysInfoModifier::load also accepts only revision zero. Test both boundaries. These are static blockers. Earlier errors are possible.

The class list at 0x22F86D also declares hlPrintBitmap, hlBitmapVariable and hlCaptureBitmap. None occurs in the boot scan. boot.cpp assigns bootGeneric, which registers Standard only. Use loadHoologicPlugIn for Bitmap after checking scene records. Preserve 2.0 auto-detection. bootAlbertWin forces 1.1.2 and is unsuitable. The [EXTRAS reference](https://github.com/NostalgiaRealm/Maisys-Playhouse/tree/02a6afc2d4031441aa60cb9185363813660cfe9b/original-game-decompiled/decompiled/plugin__EXTRAS.R32) reports SHA-256 2a4be198cd1c02fca0c921442c0f9c622838a7e14b5423b96ebf6c285b32f5f9. Its x86 MediaCue export at RVA 1BE30 reports version 2.

First gameplay checks are room navigation, Messy Room, a print to file and a profile round trip. The reference's browser tests do not count as ScummVM results.

# First reversing pass on the shipped Windows kits

## Inputs and reproduction

The two original PE32 x86 DLLs come from `voyage/Data/RESOURCE/` on `Uncle Voyage.iso`, inside the supplied Fabulous Voyage ZIP. The same-named files under Album’s `ALBUM/DATA/RESOURCE/` have matching full SHA-256 hashes. This confirms byte identity for these two Windows editions. The Island kit is still inside its Windows installer.

| Input | Bytes | SHA-256 |
|---|---:|---|
| `BITMAP.R95` | 81,408 | `16295d3c8ac51c93cf9555b434f6f9f96cb370e3bf82904fcd9a5953a2278132` |
| `ROTATORK.R95` | 66,560 | `7bf5c27d0c5c393d165352aaf21a3154e003df5cd3ddc857d1277831e751d0ef` |

Extract the two DLLs to a private folder and verify with `Get-FileHash -Algorithm SHA256`. `7z l -tPE BITMAP.R95` and the corresponding Rotator command report PE32 DLLs with preferred base `0x10000000`. For Ghidra’s PE importer, the table contains RVAs, so add the preferred base when using the unrelocated address view. Both files have `.text` at RVA `0x1000` and raw file offset `0x400`. Read the export data directory and translate RVAs with the section table. The Bitmap export, import and resource directory RVAs are `0x10eb0`, `0x15000` and zero. Accordingly, discover the authored controls through editor resources and the executable dialog-call paths. The shipped Bitmap DLL has no PE resource directory.

## Exports and code anchors

| Kit | Export | Entry RVA | Direct reference to second copy of the export name |
|---|---|---:|---:|
| Bitmap | `hlPrintBitmap` | `0x1000` | `0x1029` |
| Bitmap | `hlDisplayBitmap` | `0x29a8` | `0x29d1` |
| Bitmap | `hlDeleteFile` | `0x3790` | `0x37b9` |
| Bitmap | `hlCaptureBitmap` | `0x42b9` | `0x42e2` |
| Bitmap | `hlBitmapVariable` | `0x4d3c` | `0x4d65` |
| Bitmap | `hlScaleBitmap` | `0x52a6` | `0x52cf` |
| Bitmap | `hlSaveBitmap` | `0x616d` | `0x6196` |
| Bitmap | `hlImportBitmap` | `0x7563` | `0x758c` |
| Rotator | `Rotator` | `0x1000` | `0x1026` |
| Rotator | `Tracker` | `0x7440` | `0x7467` |

Static import and instruction-byte inspection yields the following additional breakpoints. The indirect call instructions reference the documented IAT cells. Confirm which object method reaches them before equating a native helper with an authored event.

- Bitmap has direct code references to the property strings `width` and `height` in the variable and display code regions. In Ghidra, start with RVAs `0x4f41` and `0x4efe` respectively, then the candidate Display-side RVAs `0x3375` and `0x330a`. Check which object is queried at each site, and measure what is returned for an unpopulated variable.
- Bitmap calls imported `BitBlt` at RVA `0x518b` with IAT cell `0x151d0`. It calls `StretchBlt` at `0x6134` with IAT cell `0x151fc`. Both sites carry raster operation constant `0x00cc0020`. `GetDIBits` call sites are `0x4fe8` and `0x72a8`. Follow the source and destination rectangle construction before selecting a sampling rule or an indexed-palette strategy in ScummVM. The import table and call sites alone leave the resampling mode, redraw boundary and ownership open. [Win32 StretchBlt](https://learn.microsoft.com/en-us/windows/win32/api/wingdi/nf-wingdi-stretchblt)
- Bitmap’s common-dialog thunks are `0xfb52` for `GetSaveFileNameA`, `0xfb58` for `GetOpenFileNameA` and `0xfb4c` for `PrintDlgA`. Candidate relative call sites are Save `0x6e95`, Import `0x81ec` and Print `0x20fd`/`0x2431`. These anchor the success/cancel branches and the post-dialog path update. They leave authored Boolean ordering and continuation behavior to verify. Direct `CreateDIBSection` use at `0x86ed` is an Import-side lead.
- The eighth export, `hlDeleteFile`, is absent from the archived seven-modifier reference and ScummVM’s pinned Hoologic registration. The code region following its export has a call at RVA `0x3fc3` to `KERNEL32!OpenFile` through IAT cell `0x152e8`, preceded by a style argument of `0x0200` (`OF_DELETE`). This is static evidence of actual delete behavior in the shipped native kit. No runtime execution was needed to establish the call. Preserve this finding if later editions expose the class, and keep any future implementation scoped to game-owned mutable files. [Win32 OpenFile flags](https://learn.microsoft.com/en-us/windows/win32/api/winbase/nf-winbase-openfile)

## Authored instance check

Searched each accessible project fork for the plug-in envelope tag `0xffffffff`, revisions 1001 or 2001 in project byte order, and a NUL-terminated type identifier at envelope offset +14. Full segment sizes and expected `hlDisplayBitmap` instance counts serve as positive controls. The script used the cooked Windows ISO directory and the Macintosh HFS data-fork extents from the spec. Island uses `ILEMYST2.MPX` in the primary ISO tree and `ile_myst2.MPX` in Joliet. Identify the full data file by size and the pinned first-5,000-byte MD5.

| Title | Windows first segment | Windows second segment | Macintosh second data fork |
|---|---:|---:|---:|
| Magical Album | 0 Delete, 0 Display | 0 Delete, 17 Display | 0 Delete, 17 Display |
| Fabulous Voyage | 0 Delete, 0 Display | 0 Delete, 13 Display | 0 Delete, 13 Display |
| Mysterious Island | Installer pending | 0 Delete, 12 Display | 0 Delete, 12 Display |

All Macintosh first segments remain an installer dependency. This scan establishes the absence of the observed wrapper and class-name combination in the inspected segments. It does not prove absence across uninspected builds or arbitrary alternate encodings. Capture, Display, Scale and Bitmap variable semantics remain higher priority than Delete for the first compatibility slice.

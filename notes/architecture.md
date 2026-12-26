# Fun with Architecture · Windows 95 player

## Build and play

Use the [Windows build guide](../memories.md#build-the-windows-x64-player) and the pinned source archive. The regular `all` build includes this game. ScummVM already has the English Windows detector and labels it unstable. No additional detection patch is needed.

1. Copy the **MTPLAY95** directory from your disc to its own folder. Keep `MTPLAY95.EXE`, `FWA1041.MPL` and the complete `RESOURCE` subdirectory together. The parallel MTPLAY31 edition is untested.
2. Add the copied folder in ScummVM, or create a separate save directory and run the following command with your own paths. Accept the experimental support warning if shown.

```bat
scummvm.exe --path="D:\Games\Architecture\MTPLAY95" --savepath="D:\Saves\Architecture" --no-fullscreen mtropolis:architecture
```

3. Wait for the animated menu. The book opens the reading section, the house opens construction and the question mark opens Help. Use the arrows at the bottom of a page to navigate. Use the pictures at lower right to return home.
4. Drag shapes from the bottom strip. Alt-drag an existing shape to duplicate it. Click a swatch to recolor a selected piece. The landscape button chooses a background, the castle offers templates and Tab toggles the palettes.

### Two ways to save

- **Editable construction** — Click the tower, then the left chest arrow to save or the right one to restore. The helmet on the right confirms. Choose a ScummVM slot. The tested save restored the individual shapes. Select the backdrop again if needed.
- **Finished picture** — Click the camera, disk and right helmet. Find the numbered BMP in the ScummVM save directory. The picture includes scenery and excludes the tools. Export before leaving if the exact appearance matters. Use the printer in the same menu for a [printable PDF](zoom-print.md).

## The black screen

The pin detects `mtropolis:architecture` through `engines/mtropolis/detection_tables.h` and calls `BootScriptContext::bootArchitectureWin` in boot.cpp. Its Standard and Hoologic setup forces 1.1.2 for plug-in decoding. The source at the pin installs a special starting palette for Unit and supports later color table modifier messages. There is no initial Windows project table selection in that path.

In the pre-fix diagnostic player the MainMenu (4ffad) and TOC (122c6e) both accepted input. The compositor sampled indices from 0 through 255. A backend palette read returned **zero nonzero bytes out of 768** in both scenes. Publishing the runtime's built-in palette made the UI visible but gave it a blue sun and black tile corners. An indexed triangle keyed to white had corner index 255, while the fallback palette keyed white at 0.

Ghidra found the missing selection in the Windows x86 player. Addresses here are hexadecimal RVAs. In MTPLAY95.EXE at 54d0 the player requests palette ID 1 before sending event 70a. There is another selection in 7f30. The selector 290a0 looks up that ID via 534e0, obtains the palette via 54390 and installs it through 17bf0. This is separate from the display's temporary system palette at 16b10.

In the FWA1041.MPL boot stream, absolute offset 24ae8 is a revision-zero color table (type 1e, size 428 hex), asset ID 1. Entries 0 and 255 are black and white respectively. This is the only such table found in this project. There is no need to guess which channels to swap. In `Runtime::runFrame`, after `Project::loadFromDescription`, use the existing decoded asset and `setGlobalPalette` for indexed Windows 1.x projects. A missing or differently typed asset leaves the current palette alone. Later color changes still work through their usual path. No title-specific switch was added.

## Construction and input

The construction scene is MainScene 16b774. The master tile is an mToon (18a9a1 at a69e47). The first drop worked, but clicking an existing shape entered Mouse Down 301 and stopped in `setOffVars` 35faf3 at a6a0e7 on `keys.option`. Its reference points at revision-zero hlKeyState a6768 at a5a0a9. KEYSTATE.R95 dispatch 1000 registers attribute reader 11ea. Five names at 603c through 608c map to three Windows keys. Shift uses 10, Option and Alt use 12, Control and Command use 11. The response tag is Boolean 14 hex. See `Hoologic::KeyStateModifier::readAttribute` in plugin/hoologic.cpp. It reads ScummVM event manager flags on demand. Other names fall through. The Mac plug-in has not been checked. A diagnostic Alt down/up pair through ScummVM's event manager changed flags from 0 to 2 and back. Dragging then left two squares. Tab hid and restored all three palettes.

### Camera export

In the same segment, photoFrame aabb4 receives DoImgSave (900/110 decimal). Capture d94f2 at b4f619 and Save d7672 at b4f680 both reference snapshot dd77a at b4f5dc. The save fields are true, false and null. The existing Albert implementation required a path variable and a populated surface, so neither requirement held here.

BITMAP.R95 export 616d registers event handler 6cbe. Field values at +36 and +3a select the file dialog and optional path handling. This case calls GetSaveFileNameA and then 7244. Our adaptation keeps the game's confirmation and chooses an unused `<target>-image-NNNN.bmp` through SaveFileManager instead of exposing arbitrary host paths. The range is 0001–9999. An on-screen message identifies the result. Named Albert saves keep their existing path handling.

Capture allocates a shared surface before it has pixels. Export now composites a pending page immediately. The [Painting test](zoom-print.md#how-a-picture-gets-to-the-page) explains why the original deferred callback could lose it.

## Reproduction and results

These are assisted input traces at 640×480 on a Windows build with dummy video and audio. No game data was patched. The Ghidra observations above are static evidence. A separate uninstrumented executable reached MainMenu with the warning suppressed in a disposable profile.

- From MainMenu click (220,160). Advance with (350,449). The observed sequence was TOC, TOC2, page01 through page66 and back to TOC. The chapter at (210,382) jumped to page37. Page38 showed the Robie House text and illustration. The page count comes from scene transitions with selected frame checks, not a review of every illustration. Help 1–9 and all three credit screens also loaded.
- From the house (425,215), drag the square (250,411) to (288,166) and drag that tile again from (277,156) to (400,225). Select red (21,76), drag a triangle from (209,412) to (400,192) and adjust it from (382,171) to (390,191). Select the landscape (63,273) then (226,227). The triangular roof shows the sky through both corners.
- Camera (65,353), disk (242,172), confirm (413,295). The first 640×392 indexed BMP had 108 colors, with red at (391,190) and (390,220), and sky at (36,38) where the screen shows a tool. Add a template via (21,275), (112,114) and export again. Two different files survived, with SHA-256 prefixes e7a8840b1046 and f716b6ed2421. Cancel produced no picture in the control run.
- The save-on-exit route (23,315), (414,303) reached modifier 10a2b at a5a4c1. A private driver substituted slot 5 for the two modal slot selectors. It used the normal save writer and reader. Copying only that save into a clean profile and choosing tower (64,315), open (399,175), confirm (415,297) restored both tiles. Dragging the roof left the base in place. The v2 payload identified saveList 1f658c and two six-integer records ending in positions (376,204) and (376,172). There was no separate backdrop record. Help 6 describes restoring shapes. The driver is absent from the playtest.
- In a second slot-assisted run, double-click the eraser and confirm. Drag the 15 shapes from each of the two rows, advance the strip with its down arrow and drag the 15 new shapes. Save through the tower and left chest, erase everything and restore. The payload was one list of 270 integers with shape IDs 1 through 45 in the third field of each six-integer record. The cleared work area was a single color. After LoopFinished, the RGB comparison of 640×480 captures differed only in the top-left 9×15 pointer area. The entire construction matched.
- [Zoom and print checks](zoom-print.md) cover the three intro buttons and construction page. Compare timing, audio (including the sound reference of -1 in construction), manual slot selection and transform combinations against retail.

## Source fingerprints

| File | PE entry RVA | SHA-256 |
| --- | --- | --- |
| MTPLAY95.EXE | 67d40 | f4d6973a7cbe3609cfc021c4723224caaacc09563d6f567de09a91f2a423db07 |
| FWA1041.MPL | — | 68a9f8d8e839324541cbec438a1e0db3ea84cfe01b52c03adf5991e0b236c190 |
| RESOURCE/KEYSTATE.R95 | 20f0 | 6c7ef99b2218b7f4ace996559a713d18acdc3c65e28f8296ca9e8b70bba378e7 |
| RESOURCE/BITMAP.R95 | 9c20 | 16295d3c8ac51c93cf9555b434f6f9f96cb370e3bf82904fcd9a5953a2278132 |

## Real save and print dialogs

Windows MTPLAY95 with the media hashes above. The first isolated desktop trial did not advance the unsupported-game warning with window messages. A second private test build supplied mouse and keyboard events via the SDL event source. It used the real warning, save, restore and print dialogs with disposable storage. No slot chooser bypass, forced confirmation or changes to the game files. This is automated UI evidence. Physical input and printer hardware were not tested.

1. Start anyway, wait for MainMenu, click construction (425,215), drag (250,411) to (300,198). Click tower (64,315), left chest (242,171) and helmet (414,295). Click New Save, type tower and click OK. The resulting architecture.001 had 38,504 bytes.
2. Move the piece to the right and operate the four controls at X 22 and 64, Y 151 and 194. The blue square became smaller and moved. Tower, right chest (399,175) and helmet (415,297) brought up Restore game with slot 1 named tower. Selecting it restored the 32-pixel square at (268,168) instead of the 16-pixel square at (396,220).
3. Camera (65,354), disk (242,171), right helmet (414,295) wrote a BMP. Choose printer (395,166) instead. Click Cancel in the PDF prompt, repeat and click Save. There was one PDF. The complete 640 × 392 RGB buffer decoded from the BMP occurred byte for byte in the PDF.

### Windows 95 intro

PCem v16, Windows 95, Pentium 150, indexed 640 × 480. A disposable guest ran MTPLAY95.EXE with the matching project and RESOURCE folder. In the recorded sequence the Voyager title faded to the blueprint, the book and house appeared, then Credits, Help and Quit grew into place together. In consecutive guest samples 176–178 the three controls went from absent through partial size to their settled size. ScummVM's scene sequence and [Zoom geometry](zoom-print.md) agree with that order. Sample spacing was about a third of a host second and the emulator sometimes ran below full speed. The trace cannot verify 20 individual steps or audio timing.

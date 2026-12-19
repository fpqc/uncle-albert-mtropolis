# English Windows Magical Album boot trace

ScummVM revision `2bbefad4a420d18cb50a67e18749df05638f1c9e` detects the staged English Windows build as `mtropolis:albert1`. The stock table marks it unsupported. The [developer detector patch](../patches/dev/album-win-en-detector.patch) opens exactly that row for testing. It does not change fingerprints, boot configuration or any retail flags in the [engine patch](https://github.com/fpqc/uncle-albert-mtropolis/blob/b5cbcf6ba5202f145cd70303b4c7b700c470d992/patches/album-load-startup-page-index.patch).

## First startup defect

With only the detector override, ScummVM loaded the 143-stream catalog, loaded the boot data and materialized 1,599 objects in the `share` scene. The opening movies completed and the game reached the `liste_nom` name-selection scene. The startup defect is a failed authored data load during the shared scene’s initialization:

1. Event `(101,0)` starts `share` (GUID `0x19f692`, MPX stream 6). `SaveAndRestoreModifier` GUID `0x19e633` at `album412.MPX:0x243` tries to restore `l_pages` from `<Startup Segment Folder>liste_pages`.
2. `SaveAndRestoreModifier::consumeMessage` passes just the filename to `MTropolisEngine::namedLoad`. `saveload.cpp` resolves that request to the private save-manager name `albert1.liste_pages`. The fresh profile lacks this file. The disc supplies `ALBUM/DATA/liste_pages` in a different format.
3. Messenger `0x19e28f` sends `fin_init_l_pages` (`900,2`). Messenger `0x19e086` sends `init_post` (`900,3`). Boot script `0x183a61` in `album411.MPL:0x12528` then fails to read indexed attribute `chemin` for the post-it page paths.

In stream 6 the target compound `l_pages` is at `0x182` (GUID `0x1a4b64`). Its ordered string-list children are `chemin` (GUID `0x1a4d4a`, offset `0x1b4`) and `nom` (GUID `0x1a1c9a`, offset `0x1fd`). The resource is 121,811 bytes and has SHA-256 `c5bc85b9ebc71303174a672d54c151bd1c90e9106916aacc788b03659fa4c65b`. Four zero bytes precede a native compound record with the same root GUID. The two unnamed `ListMod` children start at `0x2e` and `0x144ad`. They have revision-three payloads with 1,990 path strings and 2,068 name strings. Each payload contains its tagged count and values even though its stored Boolean flag is zero. Child GUIDs differ from the live project’s list GUIDs, so the patch matches the known compound shape and uses the serialized child order.

## Patch boundary

The restore branch recognizes this startup resource in the verified Windows project `album41`. It opens the original page index through the project archive, checks both lists before changing either live variable, and installs them through the normal list variable path. Invalid sizes, tags, string lengths, missing or extra data and an unexpected compound layout fail the narrow import. No factory save, user save, Bitmap handler or generic save format is changed.

## Reproduce

Use private media from the spec. Verify the full-size `album412.MPX` and stage `liste_pages` alongside `album411.MPL`. Use a fresh source directory and private save/config paths. The verified local build uses Arch WSL, GCC and SDL 2.32.70.

```sh
bash configure --disable-all-engines --enable-engine=mtropolis --disable-detection-full \
    --enable-debug --disable-optimizations --disable-cloud --disable-libcurl \
    --disable-discord --disable-sndio --disable-alsa
make -j8
SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy ./scummvm \
    --config="$run/stock.ini" --path="$media" --detect
```

Apply only `patches/dev/album-win-en-detector.patch` and rebuild for the baseline. Apply `patches/album-load-startup-page-index.patch` and rebuild for the engine comparison. Run the same command for each with an empty private saves directory and unique config/log filenames:

```sh
SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy timeout --kill-after=3s 70s ./scummvm \
    --config="$run/album.ini" --path="$media" --savepath="$run/saves" \
    --gfx-mode=surfacesdl --no-fullscreen --platform=windows --language=en \
    --debuglevel=9 --logfile="$run/album.log" mtropolis:albert1
```

Use ordered log assertions for boot data, shared scene, authored logo completion and `liste_nom`. The valid resource should log `Loaded Album page index (1990 paths, 2068 names)` before `init_post`, with no failed `chemin` reads. The detector-only build reaches the menu but produces the missing-save warning and failed indexed reads. Repeat with one byte removed from a disposable copy of `liste_pages`. Expect the dedicated load warning, no success marker and the baseline indexed-read failure because neither list was installed. A wall-clock timeout ends each unattended probe and does not advance the title.

| Run | Page index | Failed `chemin` reads | Furthest checked state |
|---|---|---:|---|
| Detector override only, 95 seconds | Save-manager lookup failed | 30 | `liste_nom` |
| Detector override and engine patch, 65 seconds | 1,990 paths and 2,068 names loaded | 0 | `liste_nom` |
| Patched build, resource truncated by one byte, 9 seconds | Rejected before installing either list | 30 | Intro in progress at capture deadline |

No run reported a fatal engine error. The valid resource retained its original SHA-256. Both patches apply independently to the clean pin. Warnings unrelated to the index remain, including cursor script and user-save initialization warnings. This pass verified unattended startup and the page initialization trace. It did not exercise input beyond name selection or claim general title compatibility.

# Phase 2 engine and quirk audit

[Checklist](../CHECKLIST.md) · [Build](../README.md) · [Earlier Ghidra traces](quirks.md) · [Playback evidence](dev-diary.md#two-different-sizes)

The comparison hashes below describe Phase 2. [Phase 4](phase-4-gameplay.md#one-warning-in-three-books) extended the Island warning exception to all three recognized notebooks. See the [current inventory](implementation-api.md) for the updated diff.

## Reproduce the review

Start at ScummVM `2bbefad4a420d18cb50a67e18749df05638f1c9e`. The [Phase 1 snapshot](https://github.com/fpqc/uncle-albert-mtropolis/tree/b5cbcf6ba5202f145cd70303b4c7b700c470d992/patches) preserves all 69 historical engine patches for comparison. Apply those in C filename order **only** when reconstructing the old baseline. For current builds use [series](../patches/series) once. Each file now has one owner. This drops intermediate edits, reversals and the dependence on progressively longer filename prefixes. The eight groups form one build unit with cross-file declarations. Individual groups need not compile alone. The four [detectors](../patches/dev/) stay outside the series.

From the repo root with Python 3 and Git, supply the same uncompressed git archive as the build script. Omit the second command if you have no build tree.

```sh
python tools/check-series.py /path/to/source.tar
python tools/check-series.py /path/to/source.tar --compare /path/to/patched/scummvm
```

The [checker](../tools/check-series.py) verifies the archive commit marker, unique engine file ownership, strict application and canonical regeneration in a private scratch directory. Comparison covers the listed paths only, normalizing CRLF. With --compare, add --export and a new directory to regenerate candidate diffs for review. Update the manifest and ownership checks separately for new files. Treat the archive as trusted input.

The clean build and working source both matched 27 files, aggregate SHA-256 `9958126d6c7ecd35f5d0289bc5e438952317025d76ea29b2b4c9ed1d673e0998` (ordered path, NUL, binary SHA-256 of contents). Compared with Phase 1, **seven files** differ under engines/mtropolis. The changes cover registration in mtropolis.cpp, guard lifetime in hacks.cpp and runtime.cpp, factory parsing in runtime.cpp and Rotator in plugin/thereware.{cpp,h} and plugin/thereware_data.{cpp,h}. The last two were untouched in Phase 1.

## What belongs in the engine

| Group | Decision and limits | Regression or discriminating test |
| --- | --- | --- |
| [01 runtime](../patches/engine/01-runtime.patch) | Preserve authored order at load. Reparent elements at the head and splice clones after the source. Keep modifier ownership separate. Allocate a layer block for eligible visual descendants, leave the original layers unchanged on overflow. [Player call paths](quirks.md#element-order) support insertion order more strongly than frame timing. | Repeat A B C, two copies and two moves from that trace. Verify parent, previous/next, event order and sparse layers. Run Album scale and Factory. |
| [02 scripts and data](../patches/engine/02-script-and-data.patch) and [03 modifiers and saves](../patches/engine/03-modifiers-and-saves.patch) | Preserve the distinction between copying a reference and assigning through its object. Commit list insertion after RHS evaluation. Keep copied-local repairs outside generic ID lookup. Preserve dispatch through the existing runtime and cancelable timers. | Fail the RHS and check list length. Clone twice, write through one reference, then inspect the sibling. Compare same-frame Parent Changed, Cloned, kill and zero-delay callbacks in a tiny retail project. |
| 03 contact events | A detector suppresses repeat first contact with the same object at the same play time on recursive rearm. Clones clear contact history. Explicit enable-equals-disable queries remain repeatable. This clock-based boundary is provisional. | Separate two objects, re-enter before time advances, repeat against a second target and compare an MTI one-shot. Run the Nile with collisions enabled. |
| [04 Hoo Logic](../patches/engine/04-hoologic.patch) | Capture is pending until draw. Display references a bitmap slot, scaling replaces pixels and save writes BMP in the target namespace. A project path never grants arbitrary host file access. A notebook restore also needs the saved prints. | Capture, display twice, scale, save, cold reload and remove. Compare an absent print and a reused name in a second profile. Check palette changes and flattened path collisions. [Album evidence](album-progress.md). |
| [05 ThereWare](../patches/engine/05-thereware.patch) | Decode Rotator fields and refit on size or axis writes as below. Keep Tracker and geometric transforms separate from ink policy. | Replay [Istanbul](voyage.md) with axis changes and the Island lab restore. Compare odd sizes and negative offsets with retail. |
| [06 elements and rendering](../patches/engine/06-elements-and-rendering.patch) | Keep scaling, inverse hit tests, indexed compositing and text editing shared. Keep ink selection, font strike choice and authored visibility exceptions scoped. Empty geometry is allowed, negative height clamps to zero for safety. | Check transparent edges, a zero-height Factory gauge, repeated palette keys, backspace in Album and World Broke, and the first/last visible movie frames. Check retail before treating the clamp as player semantics. |
| [07 hooks](../patches/engine/07-game-quirks.patch) and [08 player](../patches/engine/08-player.patch) | Install by exact English Windows boot ID. GameQuirks defaults are inert. World Broke presentation is selected before graphics initialization. Notebook policy is revoked on a platform or project mismatch. The parent queue reads the live policy and the three registered fixed-prop hooks now check it too. | In a synthetic project reuse the same GUIDs under another boot ID and mismatch the project name after registration. Check the queue and hooks stay inactive. Exercise a second load and a non-Albert title before upstreaming. |

## Rotator field identification

Static evidence from the existing Ghidra 12.2 analysis, checked against x86 instructions. Island Windows RESOURCE/ROTATORK.R95, PE32 image base 10000000, entry RVA a110, export 1000, SHA-256 `7bf5c27d0c5c393d165352aaf21a3154e003df5cd3ddc857d1277831e751d0ef`. Addresses and offsets here are hex. No guest execution was needed for the field mapping.

* Follow stream routine 3fd0 and the same sequence at 37f0. Tagged field 15 at +a0 supplies the live dimensions at +a2/+a4 read by 20af and 2124. Field 16 at +ac is the canvas inset. Field 17 at +a6 is the reference size. Field 18 at +8e carries the fit flag at +90. Field 19 at +da is distinct. Its purpose remains open. The old loader treated it as live size.
* Setter 2330 stores axis data at +2c and calls 2f60 at 2747. Size, width and height converge there at 2948, 2a0e and 2aca. RotatorPointWriter now refits after whole or component writes. For fitting, halve each live dimension with integer division and add the absolute signed axis offset on that axis. The square side is twice (floor of the hypotenuse plus one). Compute each new inset as (side minus reference dimension) / 2 truncated toward zero. Move the origin by old inset minus new inset. This preserves the authored reference point through repeated fits.
* 2f60 tests +90 and a separate +fa flag cleared at 1719. We model the observed fit path. To determine when +fa suppresses it, watch writes to +fa in a disposable original player while enabling, disabling, cloning and changing axis on an odd-sized element. Compare bounds before/after each operation and try fractional writes. Avoid generalizing clipping from the fit calculation.

Read-only signature scan of the English Windows files, absolute offsets at the little-endian GUID after Rotator plus nine zero bytes. Skip 22 bytes plus the uint16 length at GUID+20 (decimal). Search bytes 82 through 103 from there for the first 0a 00 and retain consecutive tags 10,10,10,20,10 (decimal). This is a sample filter, not a stream census. Matching MPL/MPX counts were Album 54/128, Voyage 82/49 and Island 62/177. Field 15 differed from 19 in 37 Album MPX matches and one Island MPX match. Stream numbers were not recovered by this scan.

| Segment | GUID offset | GUID | Field 15 | Field 19 |
| --- | --- | --- | --- | --- |
| album412.MPX | 934c0af | 1a1a97 | 30 x 2 | 39 x 1 |
| album412.MPX | feac26d | 19f7df | 54 x 54 | 54 x 55 |
| ile_myst2.MPX | 11feeff | 1687ac | 56 x 56 | 125 x 125 |

Island MPL offset c99b0e, 92adb, supplies 270 x 270, inset 71 on both axes and reference 270 x 270. In a private helper harness, an 83 x 83 write with a 20-pixel horizontal axis magnitude gave side 148 and left 132 from origin zero. Restoring 270 gave side 412 and left zero. Clearing the offset gave side 382 and left 15. Minimum dimension rejection, signed axis components, odd insets, fit disabled and the sparse/overflow clone examples passed with mock owners. The [live restore](dev-diary.md#two-different-sizes) checks the result in context. It does not establish retail clipping.

## Exception register

This is the Phase 2 snapshot. Use the [current game quirks](implementation-api.md#game-quirks) for the expanded notebook policies, retail evidence and shared engine questions.

The [suite definitions](../patches/engine/07-game-quirks.patch) identify the precise predicates. IDs below are hex unless stated otherwise. Rows without an object ID are project, resource or mode predicates. These are candidates for removal, with a test in each row. A passing route with the hook enabled establishes compatibility evidence only. Before removing one, run that test with the hook disabled and a nearby unaffected case on original data. Where evidence is limited to a code predicate, treat the failure as the rationale to test.

### Notebook family

MTBOOT_ALBERT1_WIN_EN, MTBOOT_ALBERT2_WIN_EN and MTBOOT_ALBERT3_WIN_EN match album41, voyage and ile_myst respectively.

| Scope and trigger | Failure and policy | Removal test |
| --- | --- | --- |
| All three, startup folder liste_pages and sauve compound 19fbbe | Empty page index or missing initial state. Read shipped native records only on those requests. Existing named saves take precedence over factory SAUVE. | Replace with a general native reader once [factory, truncated and named cases](album-windows-factory-state.md) pass for all three. |
| All three, lists 19ecbe, 19e118, 1a14f5 | Swapped saved positions. Transpose only these notebook lists. | Compare a non-symmetric point and an unrelated list over two save cycles against the Windows player. Retire when generic serialization reproduces both. |
| All three, v_self 1a2677 .object | Photo script follows an absolute string path. Restrict dereference to that variable. | Compare a renamed string and a real Object Reference in placer_photo0 and a tiny project. Remove if the general string operation is proven. |
| All three, queued structural moves | Immediate reparenting changes sibling traversal. Drain eligible timers before deferred moves, allowing modifier moves and pending kills to progress. | Compare [opening](album-depart.md) and scale against the same-frame callback trace above. Remove only when one scheduler matches both. |
| All three, rotated default ink and mono strikes | Preserve indexed transparency and notebook glyph metrics. | Compare edge pixels at 0 and 90 degrees, caret and wrapping with retail. Remove each option when ordinary ink/font selection matches. |
| Album, textes_labo.dat and adjacent simple requests for the same scene | Load native string list for missing lab text. Merge duplicate page transitions without return or destination additions. | [Lab](album-laboratory.md) text via general reader and a listener counting two consecutive requests including one with a return entry. |
| Voyage, index miss | Try LISTE_PA.GES on short-name media. | Drop if archive lookup resolves both spellings without affecting other files. |
| Voyage and Island, rotated keyed ink | Avoid opaque moving edges. | Compare rings and telescope over contrasting backgrounds before folding into rendering. |
| Voyage, duplicate ID with matching name | Resolve noTemp2 separately from Delai Demarre2. Require the named object to share the ID. | Export duplicated IDs, compare local binding before/after cloning and run [Voyage](voyage.md). |
| Voyage, copied locals | ed38 ordre_layer to 1118c size_originale_anim, af2ef boucle_scene to aebfb indice_page, 1fd86 Messenger to 1ad6e pos_min_depart. Require matching resolution and destination name. | Check animation size, page index and frog restart individually. Remove per pair if normal binding succeeds. |
| Island, 6c471, 6c012, 68fb9 | Default show resurrects hidden warnings after shared-scene startup. | Exercise both warning and ordinary starts. Drop when activation order preserves the authored hide. |
| Island, 19ed8b | [Restore race](sequel-launch.md#restore-race-reproduced) allows page deletion before reset_pos_plat completes. Catch up elapsed timer ticks through normal dispatch. | Repeat slow and normal transitions with cancellation logged. Remove once a general scheduler matches the original. |
| Albert notebooks, 1a3b9d → 19ed3a | [Photo transition](phase-4-gameplay.md#retiring-the-full-print). Only the frame and caption belonging to this print hide on card Show. | Compare a fresh print, a restored print and a refused drop. Retire if original reparent or visibility semantics explain the asymmetry. |
| Album, 128b4c → cardass | [Stale local on expansion](phase-4-gameplay.md#which-card-did-the-ball-hide). If bound to modifier adc13, use the enclosing object's direct cardass child. | Check both directions on Frog. Review other objects using b0707 and retire if original name resolution explains this collision. |
| Album, 12bc7c → 1a125b | [Inventory clone reply](phase-4-gameplay.md#the-blue-ball-on-the-next-restart). Preserve the existing 1a4a04 receiver on the empty reference assignment, so Parent Changed can report completion. | Repeat ball and old occupied-margin saves. Retire if original ObjRefP behavior explains the null assignment more generally. Check other null assignments and dragon cloning independently. |
| Island, 1a4875 | [Margin photo weight](phase-4-gameplay.md#recovering-the-shared-photo-weight). Only after ordinary field lookup misses poids, read the saved list at indice. | Compare a mixed-weight page and margin on cold restore. Retire if the record supplies its own weight or a shared lookup rule is established. |
| Island, 1658b3 | [Cabin photo weight](phase-4-gameplay.md#the-weight-of-a-cabin-photograph). Load the zero point as an integer for the temporary photo record. | Recheck two prints after a page turn and cold load. Remove if the project fixes the declaration or retail establishes a general conversion rule. |
| Island, 118997, 5f8cf, 11178d | [Old reversed points](sequel-launch.md#three-reversed-points). Correct only the reverse of Shell B (114,308), note (343,48) and hatch (96,157) on position writes. | Compare clean and affected notebooks twice. Keep legacy compatibility until migration or proven redundant. Check an unrelated movable object. |

**Factory cleanup.** Project::loadAlbumFactoryState previously chose integer page 19fbd1 and empty Case 1a1e2c by identity. It now checks the destination variable type and the serialized child GUID. It still requires integer revision 1000, typed lists or a validated empty revision 2 ObjRefP of size 27. Nonempty references need their own evidence. This is a restricted reader. The live Album test restored 20 variables.

### The Day the World Broke

Only MTBOOT_WORLDBROKE_EN installs this suite. See [original data and route checks](quirks.md#world-broke-on-original-data). These predicates come from the consolidated restoration. Only launch was repeated here. The historical full replay does not isolate every predicate.

| Trigger | Failure and policy | Removal test |
| --- | --- | --- |
| worldbroke_linear and indexed mode | Optional RGB presentation for fades while keeping indexed project pixels. | Compare enabled and default screenshots and palette timing. Retire if standard presentation supplies the same option. |
| Pattern dissolve, 2000 ms and eight steps | Shorten to 450 ms. Review the related pattern completion path separately. | Time an original transition and an unrelated duration before dropping this pacing choice. |
| Movie d165 | On indexed output correct palette indices 0 and 255 only when swapped and the middle 254 colors agree. | Compare black and white pixels with an exact palette and a mismatched middle entry. Remove when general palette mapping handles both. |
| Script ddbe0a | True encoded for clearing cursor element. Interpret locally. | Check cursor release and a neighboring true assignment before removing. |
| At Last Cel 0, 10c09d to 12e8b7 | MN15 leaves Manny's kit disabled. Clear just that Boolean. | Original MPX, both branches, kit before/after at normal speed. Remove if ordinary execution enables it. |
| Garden 3ead4 x goal to b70e8 goal | Copied local binds the wrong variable. Require matching names in scope. | Check garden button with normal binding and unchanged x goal. |
| Terminal parent f155 | Shared alias selection for f658, a950, fe6b uses 191, 189, 192 respectively (decimal). | Compare the three terminal fields over a revisit. Remove when ordinary aliases persist correctly. |
| CR01NN 53e8c5 under dc3eaf | waitasec has no element ancestor. Use parent destination. | Trace delivery exactly once and compare another orphan timer. |
| PD03EE 16a42 and 84f03 with key names | Skip default show so the authored key selection survives. | Test both key branches after general activation changes. |
| 11f59 reddoor(t)_mToon | Door stays hidden on resume. Show it. | Pause/resume twice and compare an intentionally hidden animation. |
| 137ab / 13850 BLUE | Bounds stale on asset switch. Resize. | Check both assets, hit bounds and a fixed-size neighbor. |
| 3c429 / 3993f and 3507a / 39b88 Mask | Hidden mask on asset switch. Show it. | Replay both scenes and compare ordinary mask visibility. |
| 10cbc9 to d84434, author 488 decimal, ambient | VPVC01 placeholder fails sound lookup. Substitute Pod Room Amb Final.aiff. | Check PodRoom audio and a different ambient request without remapping. |
| dbd7d6, dbf01a to eebdf, author 113 decimal | BM03WWPush loses controls. Follow with 340 decimal. | Return twice. Remove once controls re-enable exactly once without the extra message. |

Phase 2 covers source review and targeted checks. Independent retail comparisons, Gallery D saving, unassisted timing, negative controls and full replays remain on the [completion checklist](../CHECKLIST.md). No gallery-specific workaround was added.

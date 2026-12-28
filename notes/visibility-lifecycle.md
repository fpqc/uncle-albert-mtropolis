# Why the frame stayed and the door disappeared

20 December · English Windows · [API register](implementation-api.md#game-policies)

Two missing transitions accounted for the last explicit visibility callbacks. The door becomes visible when a script assigns media. The picture frame loses its live visibility when the photograph moves to another scene. Neither rule needs an object name, script ID or game detector.

## Evidence

Fresh Ghidra 12.2 static analysis of x86 PE32 players. Image base 400000, entry RVA 67d40. Addresses, offsets, masks and object IDs below are hexadecimal. Message numbers are decimal. The runtime observations below come from ScummVM. No new retail guest run.

| Player | SHA-256 |
| --- | --- |
| TDTWB.EXE | c5d694b8f1f187db256235623d522fecdf37ba669de519c3585f96f4afea7f91 |
| VOYAGE.EXE | 2fd16dd167c64138fa6b59d9707391b2e99729bd4b3a4d725f36234a7fffe254 |

The decompilations at bdd0, be50, 5d9b0, 5da80 and 60cb0 matched across these two players. The other two Albert games are behavioral checks. Segment offsets are absolute. The [catalogue check](six-cases.md#reproducing-the-analysis) places the door in stream 173 (9721cc9) and the Island print in stream 6 (start zero).

## Reassigning a door

World Broke TDTWB2.MPX (SHA-256 7ecf629540a95a97000d44fa6aca991ab605ea2e317d046e4dcc7c1a797842ef) has the red door at 972565e, ID 11f59 at 972566c. Flags 40019000 include initially hidden (8000) and paused (10000). Under RedDoorToClose 14e7c the Parent Enabled script fef0 (ID at 9726044, name includes the asset at 972606c) assigns reddoor(t)_mToon to element.asset. This is the asset it already has. The old early return discarded the side effect.

* Follow the mToon table at 8cd70, slot +84 through 27600 to 62660. The image path shares the setter. A matching media type takes +1dc (be50). The stop result excludes states 0, 1, 4, 7 and paused playback. The caller separately admits paused media and has no same-ID shortcut.
* On successful restart, +1d8 (bdd0) enters state 5 and calls +f0(0) at 2b560 to clear hidden bit 40000000 at +36. Follow +260 (5e030 to 610a0), +274 (5de80) and +268 (5d9b0 to 60d70 to +2e0 at 60cb0).
* Unpause at +f8 (5da80) adjusts timing and delegates via 27340 to c6a0 for pause state and events 801/802. There is no corresponding reveal. The state-3 path at 5e030 and updates at 5e4a0 and 5e4e0 gate advancement (5dbb0) on visibility (+90 mask 2) and pause (+39 mask 1). A hidden animation can miss At Last Cell (805) and strand the ride.

In engines/mtropolis/elements.cpp the image and mToon scriptSetAsset paths now use VisualElement::showAfterAssetAssignment in runtime.cpp. A successful assignment with cached media on a hidden element under an active Windows 1.x main or shared scene takes the ordinary Show and yield path. Same-ID mToon assignment preserves the frame and range. First loads and inactive scenes stay out. Removed showOnResume from hacks.h and hacks.cpp and restored ordinary pause handling.

**Follow-up** — [the two-host experiment](media-lifecycle.md) supersedes the original range and pause assumptions.

Attachment plus cached media approximates restart eligibility. To test the limit, assign the same asset to hidden paused and stopped copies at cell three, record Show and the next cell, then unpause a third copy without an assignment. Check the reverse ride before its later explicit Show (11141) for a premature overlap. Full restart state parity remains open.

## Moving a print

Island ile_myst2.MPX (SHA-256 33c5e9d530ce67c8f37d23785b048fbf3893353304be1ab9d9eebbb33fe9b137). Follow photo1 1a2424 at GUID offset 14fed (record 14fdf). Draguer 1a353c sends 900/115 at 18543. The key step precedes [the thumbnail Show](phase-4-gameplay.md#retiring-the-full-print). Script 1a11a9 at 18dee compares the parent with global 8 (SharedScene in miniscript.h) and writes parent at 18fae (834) if different.

| Child | Record | Flags |
| --- | --- | --- |
| texte 19f57e | 1ecae | 42009000 |
| cadre 1a1c7b | 1f1db | 40009000 |
| cardass 19ed3a | 27b06 | 9000 |

All start hidden. Script 1a3b9d at 19f7c–19fd0 shows only cardass. The full-size frame and caption had been shown on the page. Carrying those live bits across the move left a large border around the tiny photo.

1. In VOYAGE.EXE follow 47f0 through +bc to 5ecb0 and aac0. Compare scenes through ca50. The active test at 3f10 includes +b2 and +b6 and additional lists.
2. Leaving an active scene recurses at be90 via +278. Visual teardown 60b10 calls +2e0(0,0). Check the assembly at 60cb0. The decompiler missed a parameter. RVA 60d28 tests [ESP+68] against zero and the function returns with RET 8. The second argument gates dispatch. Teardown can be silent.
3. After relinking at 1bea0, entry into a different active scene takes +1bc at 61dd0 to b750. Walk the subtree via +21c at 62e90 to b6d0. This restores hidden state from +36 mask 8000 via +f0 and reads the pause default from 10000. Parent Enabled and Play precede the queued Parent Changed (227).

Runtime::executeChangeObjectParent now calls resetReparentedVisibility after linking and before Parent Changed for moves between the active Windows 1.x main and shared scenes. VisualElement keeps _initiallyVisible through cloning separately from the mutable _visibleByDefault. Each visual restores its default and uses setVisible for redraw without extra messages. Removed hideSiblingOnShow and its two fabricated Hide events. Same-scene moves retain live state. The reverse script 19df27 explicitly shows both children again.

This implements the visibility portion only. Before extending it to pause, the +3a bit 1 exception or other active lists, move a subtree with opposite author and live flags within one scene, across scenes and back. Record child visibility, pause and message order in the native player at Parent Enabled and Parent Changed. Repeat with the exception flag set.

## Regression results

Windows build 375e8613eae1, scummvm.exe SHA-256 2ee6cf95b39aa9403d2ddca7bf88c3f51da9aebd8a724080a807da2efe8fc7f1. Clean startup passed for all four. The following targeted runs used normal-speed scripted input, isolated saves and diagnostic logging. Earlier full playthroughs are separate evidence.

* World Broke passed all five original file hashes. Run reference/border.ini with the naturalrestore saves for 204 seconds. The 137-second capture ended too soon. Require fef0, Show, preload 45bdbf, unpause f8ac, last cell, delayed Hide 1279c, handler 13f47, big door edcc last cell and scene 1504d. Run reference/briefing.ini from empty saves for 171 seconds. ReddoorRev_mToon assignment and Show precede the (260,224) click, 150f4, last cell, cavernview and scene 13117.
* Album dragon page 1a2af6. Move (182,148) to (43,118), turn at (433,42), drag (44,126) to (448,136). The thumbnail stayed compact across the turn and delivery reached 527c1. Separately expand the Frog ball, stow it, save and cold-load. The ball returned in the left margin.
* Voyage map a297b. Photograph (300,211), move (329,221) to (610,206), expand (600,174) to (459,316). Island Cabin 1a3e32. Photograph (220,136), move (329,221) to (607,146), expand (600,114) to (246,240). Both compact previews lost the oversized border and the full frame returned on expansion. Istanbul independently posted three IncScore events.

Run `python tools/check-visibility.py BORDER_LOG BRIEFING_LOG ALBUM_LOG VOYAGE_LOG ISLAND_LOG` with those five replay logs. The checker passed and rejected an intermediate build that still sent Hide to cadre between Parent Changed and cardass Show. Inspect the captured frames too. Event order alone cannot detect a stale rendered border.

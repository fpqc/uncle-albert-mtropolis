# Four Stones and ThereWare Tracker

Use the [English Windows Album detector](../patches/dev/album-win-en-detector.patch) and the media sizes in the [build guide](../README.md#stage-the-game). Offsets below are absolute, GUIDs hexadecimal and messages decimal. This continues the [two statuettes notebook](album-cellar.md). All observations are from ScummVM. No game scripts or save data were edited.

## Bring a ladybug

The [page guide](https://fr.wikipedia.org/wiki/L%27Album_secret_de_l%27oncle_Ernest) suggests using an insect. The Cellar ant 5951a received es_tu_cocci (900,369) from Collision Messenger 100981 on boule3 fedd1, but never answered (900,370). The name suggested a ladybug.

Visit Frog (104,42). Wait for coccinelle_originale 1a31b3 to land with closed wings and drag it to the left margin (18,176). Flying can send desactive_drag (900,532). Go to p11 (230,41). On 03-A-entree laboratoire 19f9fa drag the inventory square itself to the page. Let the ladybug walk into the stones. It can take minutes. A drop right on a stone may occur while the relevant behavior is disabled. Watch for 1a26ac or 5c9dc returning je_suis_cocci (900,370). MPL 1060a4 at 0x3a7c4 reads the sender's parent element position and offset. The stone walks away for a short time. It can cover another control, even Quit. Turn to another spread before saving if necessary.

## Dial trace

The four 64 by 64 vis elements in album412.MPX carry angle 90 and alias gerer_vis. The four alias names begin at 0x8a3e36d with stride 303. In album411.MPL, gerer_vis at 0x3c91d contains Rotator 9f251 called tourner and Tracker a332d (plug-in name at 0x3ca07). Rotator starts at 270 degrees with 45 by 45 artwork. Tracker has these seven tagged fields in order.

| Field | Observed value |
| --- | --- |
| Start and stop | Mouse Down 301 and Mouse Up 302 |
| Target | labelID 0x9f251, superGroupID 6 |
| Integers | 30 and 0 |
| Other label | 201 and 5 |
| Boolean | true |

Data::PlugInTypeTaggedValue::load reads these two label words in reverse order from Data::Label::load. An initial implementation checking the second word as the ID failed to receive any events. On release the unchanged dial sent quadrant_mal_place (900,384). The [Tracker patch](../patches/thereware-tracker.patch) follows pointer events in this configuration and looks up the sibling Rotator within the same behavior instance. Its screen-space angle is atan2(-dy, dx) around the element center. The renderer now descends into enabled behaviors. Script a06fa at MPL 0x3d303 reads the angle on release. Precision is 30 at 0x3cb13. The success branch a0c1c sends (900,381), a34f5 at 0x3d21b snaps to the authored angle, and the manager polls (900,382). Each correct dial answers (900,383) and MPX 19f204 at 0x8a3dd75 increments nbre_place.

| Dial | GUID | Tested drag from exposed area to north |
| --- | --- | --- |
| Top left | 1a16f9 | (195,158) to (178,113) |
| Top right | 1a4071 | (465,122) to (474,112) |
| Bottom left | 19eab8 | (203,351) to (180,309) |
| Bottom right | 1a4aad | (470,340) to (474,308) |

The mouse mode is provisional. The original authoring kit could settle whether 30 is an update interval or angular step, what the final label and flag select, and whether the displayed pointer requires a fixed offset. Compare a simple dial at four cardinal directions in the original runtime. Other target modes and object tracking are unimplemented.

## Restore issue to isolate

A notebook saved with the blue ball in the right margin stalled at Please wait, scene 1a557a. This was an accidental pickup on Frog (253,337) dragged to (601,182). The private stones trial also had a ladybug on Four Stones. On reload the shared page called prepare_clonage 1a15f9. The source reference 1a125b received (900,47), but the clone's change_parent 12b030 could not deliver (900,55) through source_clonage.object at MPL 0x62bbff to 0x62bc13. The last set_pos_plat finished normally. Compare assignment and clone storage with a fresh attempt carrying only the ball. The same warning can occur without a stall on normal page turns. No causal fix claimed. The follow-up notebook without that ball restored the ladybug and moved stone positions via the Cellar.

The clean-profile Windows test passed for f18eeedace0c. World Broke reached HMI, WNET, share, Shared Scene and intro using the sibling detector. Full regression and original runtime comparisons remain open.

## All four together

Replayed the private Four Stones ladybug notebook with normal-speed mouse automation and seed 1998. The right pair was already exposed on this save. Bottom right first, then top right using the table above. The ladybug answered boule3 31 seconds after page entry. Grabbed the exposed top left at (154,128) and released at (178,113). Three replies. Dragging a flying insect or placing it directly on a stone was unreliable. Tried repositioning the ladybug near (229,230) and let it roam. About seven minutes after entry, Collision Messenger 19fba8 asked the question and 1a26ac answered boule2 19f5b2. The lower left was now accessible at (156,318). Released at (180,309).

In the same second, 19eab8 received (900,381), a1753 posted **four** (900,383) replies to 19f0d3, and 03-B-laboratoire 19fd87 loaded automatically. No puzzle bypass. The private probe used the earlier Tracker implementation described above. Wait for the introductory film to close before quitting. Both confirmations then worked and updated all three notebook files. Keep the existing four prints with them.

## The missing laboratory text

On scene entry Save And Restore Modifier 54320 consumed (101,0) and tried the save manager's albert1.textes_labo.dat. The published project supplies a read-only file instead. MPX 0x8dc8468 names the string list l_texte (ccf90). At 0x8dc850d the filename follows the startup segment folder token. TEXTES_LABO.DAT is 23,892 bytes, SHA-256 `5aee2576f9d3a3f4ab219ac72cd176fc73a03f5714a6ce39a9ec0c967707d925`. A zero word of four bytes precedes a revision 1001 ListMod record. Its GUID d8c4c8 differs from the destination's. Starting at byte 76 there are 400 tagged strings (102, two little-endian lengths, terminated bytes), ending exactly at EOF. Entries 8-10 and 14-16 distinguish an ordinary snail from a racing snail.

[Lab loader](../patches/windows-textes-labo.patch) handles this one startup resource in Windows album41. It reuses readAlbumNativePlugin and readAlbumNativeList, checks the target and EOF, then assigns the completed list. No copied files in saves, no changes to general save lookup.

A new process opened directly in the laboratory with all 400 strings loaded. From p15 Desert (332,42) drag the shell at (300,197) to (34,143), return to p12 (259,42) and drag the card at (50,150) to slide 1a265f at (320,337). The analysis script 1a25d6 consumed (900,144). A blue scan appeared. Clicking d55aa down at (363,256) displayed the snail heading and its 20 gram weight. Tested on the English Windows disc only.

## Two animals on one slide

Drag the left pipette 5979d at (117,132) to (320,325). If Messenger 5f35e posted (900,863) and 2704b at MPX 0x8dc2487 posted (900,827) to metamorph_mt 78455. Wait about 15 seconds. Ordinary snail 1a61fc becomes spider-snail 114891. Repeat to reverse. Before the fix 7dbf7 sent Kill (228) to the original and the engine logged an ignored command. Collision Messenger 2c0a2 then sent (900,122) to **both** animals on the next drag. The snail had spider legs after changing back.

[Structural command dispatch](../patches/structural-clone-command.patch) now calls Runtime::queueKillObject next to the Clone case. Runtime::executeKillObject already generates Hide, Kill notification and Parent Disabled before teardown. Replayed both transformations. Each original received the notification and only the replacement remained on the tray. Hovering the pipette can still trigger 53178 at MPX 0x8dc684b reading a missing type. This needs a separate trace. World Broke with its private detector reached HMI, WNET, share, d, Shared Scene and intro. Startup only.

## Third statuette

The lab's MPX script compares escargot at 0x8dc39cf and speedy at 0x8dc3b48. They are separate animals. The lab can turn a normal snail into a spider-snail. The factory notebook already includes the racing snail.

* In SAUVE, object paths in the ListMod at 0xd3 have Speedy at zero-based index 21 (name at 0x5ff). The corresponding integer in the list at 0x1608 is 31. The point list at 0xd82 contains the words 223 and 105. The MPL object name is at 0x2e9a3c and its photo path at 0x2ef581.
* Select p31 (495,442). Wait for Tape to close. In 11-A-hublot 1a1b3a use the camera (232,459), then click the reddish shell, here (142,246). Check the hit reached 25ffb speedy. cd28e delivered (900,76) with object 1f50f. The caption just says snail. Move the new print from (311,209) to (35,114).
* Select Stadium p25 (342,441), 08-A-stade 1a3e32. Move the print over the right frame. The first drag stopped short. A second drag (315,156) to (449,226) worked. MPX nom_photo at 0xe8dc09c contains speedy. 3b0d5 sent (900,148) to 1a1fb2 and 19e4a1 sent (900,159) to 1a1c7b. The game opened totem 527c1, then returned to Stadium after about 46 seconds. No race was needed. Dragged the third reward (322,234) to (224,352) and saved. Keep the three notebook files and five BMPs together.

A new process reopened Stadium with Speedy's photo in the right frame and the third totem at the lower left. The private Three statuettes checkpoint is from this run. No forced wins or merged saves.

## Pond route

On p31 the If Messenger references marteau_curs (MPX 0x1028e9c7). Click the Workshop drill (98,456) then hit casse_mt be9c0 (414,235). A butterfly intercepted our first attempt. Click the broken glass (432,240) to enter 11-B-mare 19ea29, MPX 0x105a3d6a. The drill is no longer selected.

Visit p06 (104,42), click the paper at (363,107), papier_grenouille 1a4e19. The name near MPX 0x4142e75 and reference at 0x41447df led to this. Wait for the drawing to jump out. Drag the green frog 722dd to the margin (31,166), select p32 (518,437) and drag the square (27,157) onto the pond. Dropping it on the button still put it at the start. It appears very large and the miniature is offset. Test scaling separately.

Click near (320,427) on the frog. Script 18a37 sends (900,313) and (900,314) with angle 90. On landing 7388b asks (900,754), and 12fa64 can answer (900,755) from a raft. Click the frog again to jump. Drifting off the edge resulted in (900,757) and (900,758), then a reset. Saved via both prompts for the private Pond frog test.

A fresh process restored the frog and the moving rows. Our first post-restore click led straight to a splash. After the reset the frog jumped normally. The successful run used a private position trace to time ordinary mouse clicks at normal speed, seed 1998. No changes to the game scripts, speed or outcomes. Click the frog itself on each jump. The target coordinates below describe one run, not a fixed macro.

| Click on frog | What lined up |
| --- | --- |
| (318,437) | SUPP06 paper at x344, moving left |
| (302,351) | SUPP01 leaf at x339, moving left faster |
| (205,283) | Rightward raft at x181 |
| (452,207) | Top leaf at x471, moving left |
| (256,124) | Button, zone_bouton centered at (254,35) |

Wait for each landing. Aiming slightly ahead of the frog worked. All four floating objects returned (900,755) via 12fa64. The fifth reply came from e888c instead. Nine seconds later the reward scene opened. This is a timed test. In Album Playtest the Pond frog checkpoint starts before the crossing and creates a new trial each time. Please compare scale, alignment and clickability with the original, especially the sprite extending below the screen.

On returning to the Pond we moved the blue statuette from (321,235) to (487,152) and saved. The private Four statuettes checkpoint includes all eight files. A separate process verified the drained Pond and blue reward.

## Testing 120 grams

The clue is at MPX 0xfb29996. v_poids_a_atteindre at 0xfb2a302 contains 120. The lab lists 100 g for the compass and 20 g for the champion snail. From the Four statuettes checkpoint use p31 (495,442), drag Speedy from (142,246) to (28,115), select Pyramid (301,42), drag the compass (371,355) to (602,185), then p29 (445,441). After Tape, drag the right square (562,165) to (319,246), center the compass (350,268) to (314,274), then the left square (39,131) to (311,280). Speedy may crawl. Recenter him if needed. The private Scale 120 notebook has both on the tray. A separate warning from 1a41d5 change_scene_cardass on the compass pickup needs investigation.

In 07-A-bascule 1a0720, df23c asks (900,270). The snail Messenger 20912 answers (900,271) with weight 248de. The paper and compass use the same MiniScript 39c73 (MPL 0x59c79, send flags 4) with 3e372 and 3c2f4 respectively. The compass's weight variable is at MPL 0x573e33. On build a67022462863 the paper reply arrived before 19e435 closed the tally (900,467), but the compass reply arrived after 1a5768 submitted (900,468). The display stopped at 020, even after turning the page and after a fresh process restored both items.

[Order experiment](../patches/windows-scale-order.patch). On identical saves, placing transferred children first made the compass reply precede the final Messenger. The scale reached 120 and opened 07-B-usine 19e2d4. This changes neither weights nor timers. The v1.1 Reference Guide 13.252 describes traversal order and 15.288-289 explains reparenting. It does not specify the insertion index there. Test in the editor with Player Emulation off, reparent two labeled objects in sequence and inspect the resulting tree and replies relative to a preexisting listener. Until then only use this for reparenting into the English Windows scale. Verify multiple transfers and return visits.

Factory loaded at MPX 0xfea778e. On two runs the player then stopped producing frames with a busy CPU while restoring v5 1a5000. The last logged send was 19efe3 delivering tourne_droit (900,497) with 270. MPL 1a10a0 at 0x4601b and 1a1f43 at 0x4686b both received it. The latter assigns the incoming angle to tourner (local reference 1da07 at 0x468f7). Sampling the spinning thread identified PointVariableModifier::writeRefAttribute in modifiers.cpp. Its fallback called itself for any attribute except x or y. [Delegate to the base](../patches/variable-attribute-fallback.patch) and correct the matching vector fallback too. Only the point recursion was sampled.

The final diagnostic logged v_dir 1a44e6 and 1a24a7 writing an **empty** attribute in 19efe3, not a failed angle assignment in 1a1f43. MPL 19efe3 starts at 0x487e8. Its attribute table after 0x48f88 holds etat, debug, a one-byte zero string and y. For type 5, after sending 270 at 0x48c9c it assigns 0 to slot 2 and 9 to slot 3. For type 6 it sends 0, then assigns 0 to slot 3 and 9 to slot 2. The missing slot looks like x. Compare with 0x4adba where x is spelled out. Do not silently map all empty attributes. Inspect the same project on an original player, or export a point.x setter under the matching toolchain, and compare the two initial straight sections before touching anything.

The scoped reparenting change and fallback fix let the Factory run for over two minutes. In the private Scale 120 trial choose ac and wait for the transition. On entry v4 1a3d86 is a corner at 180 degrees. Message (900,488) set_tapis showed parcels reaching entree, 13 and 24. Click (210,216), (314,218), (375,218) to rotate v4, v3 and v2 respectively. With v4 at 90 degrees the observed path only reached 13. Three more clicks at (211,219) cycled v4 through corner 0, straight 270 and straight 0. At straight 0 a parcel reached 13 and disappeared. The first Factory frame had a partly assembled belt and some junctions had white corners.

The probe then stopped at 04:05:47 with isValidRect() in common/rect.h:201, the four-coordinate constructor. Last logged events were be401 posting bouge_tapis (900,494), b602 posting bouge_tapis2 (900,495) to entree 1a05f5, and If Messenger 1a276e consuming it. This establishes timing only. Capture the caller, x1/y1/x2/y2 and affected element at the assertion before assuming a collision or timer bug. Check an untouched run against the same switch sequence. The Factory reward remains unverified.

Windows build 83bab52aaa7e passed isolated startup. A smoke test of the shared changes with a private World Broke detector reached HMI, WNET, share, d, Shared Scene and intro. Later scenes remain untested in this build.

The clean Windows preview a67022462863 passed startup.

## Parcel 21 and the gauge

English Windows Album, album412.MPX SHA-256 `f0c3f1033f432cefd7029e3d2e1845b14862e644557086bab640d9b131961a94`, scene 07-B-usine 19e2d4. Use the Scale 120 notebook, select ac and leave both weights in place. The private SDL dummy probes used normal time, seed 1998 and mouse input. For a control leave the switches alone. For comparison click (210,218), (314,218), (375,218) about 55 seconds after entering, then (211,218) three times about 48 seconds later.

Both runs stopped on the **21st** colis_envoye (900,887). The last logged collision was incidental. The gauge is image niveau, GUID 1a1ee9 at MPX 0xfeab7a6. The v_nbre record 19dd70 includes a value of 20 after its name at 0xfeaa47a. Script 19f0f6 at 0xfeaa945 increments v_colis, then writes `niveau.height = (v_nbre - v_colis) * 4` at 0xfeaaa8b–0xfeaab57. It uses the new height to position the bar. Only then does it test the count, clear it and send init_compteur (900,484) to the scene at 0xfeaad93. The reset was in the log before the assertion.

Both probes measured an origin of (160,173) and dimensions 12 by −4. The four-coordinate constructor received (160,173,172,169). Private diagnostics mapped caller RVA 0xb0216 to ImageElement::render in engines/mtropolis/elements.cpp in that probe build. Keep common/rect.h assertions enabled. [Clamp negative script sizes](../patches/nonnegative-element-size.patch) in VisualElement::scriptSetHeight and scriptSetWidth after numerical conversion. Zero remains a valid empty element. The width change is symmetric and only height was reproduced. In the original editor set a 12×4 image to heights 0 and −4, read back height and position, then restore height 4. Compare whether the player clamps, ignores the write or preserves a signed value while suppressing drawing.

A separate trial treated the empty attribute on the two suspect points as x. It reached 24, which the unmodified restore also did. Early clicks reached Mouse Up but did not produce the expected rotations. MPL 0x71851 change_tapis 69fe9 first tests curseur. Wait until the talking suitcase closes before testing. The speculative attribute substitution is excluded from the patch.

After the fix the untouched replay logged 33 sends and the switch trial 26. Both reset at 21 and kept rendering. In the second run wait about 52 seconds after entry, click v3 (314,218) four times and v2 (375,218) three times at 0.86 second intervals. With v4 still at its default, set_tapis now reports entree → 13 → 24 → v3 → v2 → 20 → v1. Cycle v1 (484,218) six times to set straight 0 again by hand. On both sides of that cycle the parcel reached v1. Collision Messenger 23510 (GUID at MPX 0xfeb7814) sent tue_objet (900,489), followed by Hide. No delivery confirmed. Next log the collider owner and bounds, parcel center and type, and exit detector 2e8d6 sending quel_colis (900,480). Compare v1 with the other two exit routes before changing blank attribute handling. The Factory reward remains open.

Reapplying the separate detector and 42 engine patches at the pin reproduced the checked source files. Clean Windows preview 550cbf2db2e2 passed startup. The gameplay runs used private instrumented builds. With the private World Broke detector a 65-second check stopped at d. A longer run reached Shared Scene and intro after HMI, WNET, share and d.

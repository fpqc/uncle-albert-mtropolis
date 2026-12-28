# Four Stones and ThereWare Tracker

Use the [English Windows Album detector](../patches/dev/album-win-en-detector.patch) and the media sizes in the [build guide](../memories.md#stage-magical-album). Offsets below are absolute, GUIDs hexadecimal and messages decimal. This continues the [two statuettes notebook](album-cellar.md). All observations are from ScummVM. No game scripts or save data were edited.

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

Data::PlugInTypeTaggedValue::load reads these two label words in reverse order from Data::Label::load. An initial implementation checking the second word as the ID failed to receive any events. On release the unchanged dial sent quadrant_mal_place (900,384). The [Tracker patch](https://github.com/fpqc/uncle-albert-mtropolis/blob/b5cbcf6ba5202f145cd70303b4c7b700c470d992/patches/thereware-tracker.patch) follows pointer events in this configuration and looks up the sibling Rotator within the same behavior instance. Its screen-space angle is atan2(-dy, dx) around the element center. The renderer now descends into enabled behaviors. Script a06fa at MPL 0x3d303 reads the angle on release. Precision is 30 at 0x3cb13. The success branch a0c1c sends (900,381), a34f5 at 0x3d21b snaps to the authored angle, and the manager polls (900,382). Each correct dial answers (900,383) and MPX 19f204 at 0x8a3dd75 increments nbre_place.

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

[Lab loader](https://github.com/fpqc/uncle-albert-mtropolis/blob/b5cbcf6ba5202f145cd70303b4c7b700c470d992/patches/windows-textes-labo.patch) handles this one startup resource in Windows album41. It reuses readAlbumNativePlugin and readAlbumNativeList, checks the target and EOF, then assigns the completed list. No copied files in saves, no changes to general save lookup.

A new process opened directly in the laboratory with all 400 strings loaded. From p15 Desert (332,42) drag the shell at (300,197) to (34,143), return to p12 (259,42) and drag the card at (50,150) to slide 1a265f at (320,337). The analysis script 1a25d6 consumed (900,144). A blue scan appeared. Clicking d55aa down at (363,256) displayed the snail heading and its 20 gram weight. Tested on the English Windows disc only.

## Two animals on one slide

Drag the left pipette 5979d at (117,132) to (320,325). If Messenger 5f35e posted (900,863) and 2704b at MPX 0x8dc2487 posted (900,827) to metamorph_mt 78455. Wait about 15 seconds. Ordinary snail 1a61fc becomes spider-snail 114891. Repeat to reverse. Before the fix 7dbf7 sent Kill (228) to the original and the engine logged an ignored command. Collision Messenger 2c0a2 then sent (900,122) to **both** animals on the next drag. The snail had spider legs after changing back.

[Structural command dispatch](https://github.com/fpqc/uncle-albert-mtropolis/blob/b5cbcf6ba5202f145cd70303b4c7b700c470d992/patches/structural-clone-command.patch) now calls Runtime::queueKillObject next to the Clone case. Runtime::executeKillObject already generates Hide, Kill notification and Parent Disabled before teardown. Replayed both transformations. Each original received the notification and only the replacement remained on the tray. Hovering the pipette can still trigger 53178 at MPX 0x8dc684b reading a missing type. This needs a separate trace. World Broke with its private detector reached HMI, WNET, share, d, Shared Scene and intro. Startup only.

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

[Order experiment](https://github.com/fpqc/uncle-albert-mtropolis/blob/b5cbcf6ba5202f145cd70303b4c7b700c470d992/patches/windows-scale-order.patch). On identical saves, placing transferred children first made the compass reply precede the final Messenger. The scale reached 120 and opened 07-B-usine 19e2d4. This changes neither weights nor timers. The v1.1 Reference Guide 13.252 describes traversal order and 15.288-289 explains reparenting. It does not specify the insertion index there. Test in the editor with Player Emulation off, reparent two labeled objects in sequence and inspect the resulting tree and replies relative to a preexisting listener. Until then only use this for reparenting into the English Windows scale. Verify multiple transfers and return visits.

Factory loaded at MPX 0xfea778e. On two runs the player then stopped producing frames with a busy CPU while restoring v5 1a5000. The last logged send was 19efe3 delivering tourne_droit (900,497) with 270. MPL 1a10a0 at 0x4601b and 1a1f43 at 0x4686b both received it. The latter assigns the incoming angle to tourner (local reference 1da07 at 0x468f7). Sampling the spinning thread identified PointVariableModifier::writeRefAttribute in modifiers.cpp. Its fallback called itself for any attribute except x or y. [Delegate to the base](https://github.com/fpqc/uncle-albert-mtropolis/blob/b5cbcf6ba5202f145cd70303b4c7b700c470d992/patches/variable-attribute-fallback.patch) and correct the matching vector fallback too. Only the point recursion was sampled.

The final diagnostic logged v_dir 1a44e6 and 1a24a7 writing an **empty** attribute in 19efe3, not a failed angle assignment in 1a1f43. MPL 19efe3 starts at 0x487e8. Its attribute table after 0x48f88 holds etat, debug, a one-byte zero string and y. For type 5, after sending 270 at 0x48c9c it assigns 0 to slot 2 and 9 to slot 3. For type 6 it sends 0, then assigns 0 to slot 3 and 9 to slot 2. The missing slot looks like x. Compare with 0x4adba where x is spelled out. Do not silently map all empty attributes. Inspect the same project on an original player, or export a point.x setter under the matching toolchain, and compare the two initial straight sections before touching anything.

The scoped reparenting change and fallback fix let the Factory run for over two minutes. In the private Scale 120 trial choose ac and wait for the transition. On entry v4 1a3d86 is a corner at 180 degrees. Message (900,488) set_tapis showed parcels reaching entree, 13 and 24. Click (210,216), (314,218), (375,218) to rotate v4, v3 and v2 respectively. With v4 at 90 degrees the observed path only reached 13. Three more clicks at (211,219) cycled v4 through corner 0, straight 270 and straight 0. At straight 0 a parcel reached 13 and disappeared. The first Factory frame had a partly assembled belt and some junctions had white corners.

The probe then stopped at 04:05:47 with isValidRect() in common/rect.h:201, the four-coordinate constructor. Last logged events were be401 posting bouge_tapis (900,494), b602 posting bouge_tapis2 (900,495) to entree 1a05f5, and If Messenger 1a276e consuming it. This establishes timing only. Capture the caller, x1/y1/x2/y2 and affected element at the assertion before assuming a collision or timer bug. Check an untouched run against the same switch sequence. The Factory reward remains unverified.

Windows build 83bab52aaa7e passed isolated startup. A smoke test of the shared changes with a private World Broke detector reached HMI, WNET, share, d, Shared Scene and intro. Later scenes remain untested in this build.

The clean Windows preview a67022462863 passed startup.

## Parcel 21 and the gauge

English Windows Album, album412.MPX SHA-256 `f0c3f1033f432cefd7029e3d2e1845b14862e644557086bab640d9b131961a94`, scene 07-B-usine 19e2d4. Use the Scale 120 notebook, select ac and leave both weights in place. The private SDL dummy probes used normal time, seed 1998 and mouse input. For a control leave the switches alone. For comparison click (210,218), (314,218), (375,218) about 55 seconds after entering, then (211,218) three times about 48 seconds later.

Both runs stopped on the **21st** colis_envoye (900,887). The last logged collision was incidental. The gauge is image niveau, GUID 1a1ee9 at MPX 0xfeab7a6. The v_nbre record 19dd70 includes a value of 20 after its name at 0xfeaa47a. Script 19f0f6 at 0xfeaa945 increments v_colis, then writes `niveau.height = (v_nbre - v_colis) * 4` at 0xfeaaa8b–0xfeaab57. It uses the new height to position the bar. Only then does it test the count, clear it and send init_compteur (900,484) to the scene at 0xfeaad93. The reset was in the log before the assertion.

Both probes measured an origin of (160,173) and dimensions 12 by −4. The four-coordinate constructor received (160,173,172,169). Private diagnostics mapped caller RVA 0xb0216 to ImageElement::render in engines/mtropolis/elements.cpp in that probe build. Keep common/rect.h assertions enabled. [Clamp negative script sizes](https://github.com/fpqc/uncle-albert-mtropolis/blob/b5cbcf6ba5202f145cd70303b4c7b700c470d992/patches/nonnegative-element-size.patch) in VisualElement::scriptSetHeight and scriptSetWidth after numerical conversion. Zero remains a valid empty element. The width change is symmetric and only height was reproduced. In the original editor set a 12×4 image to heights 0 and −4, read back height and position, then restore height 4. Compare whether the player clamps, ignores the write or preserves a signed value while suppressing drawing.

A separate trial treated the empty attribute on the two suspect points as x. It reached 24, which the unmodified restore also did. Early clicks reached Mouse Up but did not produce the expected rotations. MPL 0x71851 change_tapis 69fe9 first tests curseur. Wait until the talking suitcase closes before testing. The speculative attribute substitution is excluded from the patch.

After the fix the untouched replay logged 33 sends and the switch trial 26. Both reset at 21 and kept rendering. In the second run wait about 52 seconds after entry, click v3 (314,218) four times and v2 (375,218) three times at 0.86 second intervals. With v4 still at its default, set_tapis now reports entree → 13 → 24 → v3 → v2 → 20 → v1. Cycle v1 (484,218) six times to set straight 0 again by hand. On both sides of that cycle the parcel reached v1. Collision Messenger 23510 (GUID at MPX 0xfeb7814) sent tue_objet (900,489), followed by Hide. No delivery confirmed. Next log the collider owner and bounds, parcel center and type, and exit detector 2e8d6 sending quel_colis (900,480). Compare v1 with the other two exit routes before changing blank attribute handling. The Factory reward remains open.

Reapplying the separate detector and 42 engine patches at the pin reproduced the checked source files. Clean Windows preview 550cbf2db2e2 passed startup. The gameplay runs used private instrumented builds. With the private World Broke detector a 65-second check stopped at d. A longer run reached Shared Scene and intro after HMI, WNET, share and d.

## The three Factory exits

English Windows Album, same files and fingerprints as [the gauge test](#parcel-21-and-the-gauge). Private normal-speed mouse replay in the 42-patch engine with seed 1998. No game data changes or forced deliveries. The original guess that a straight line to the right leads to Z was one row too high. At 640×480 the unlabelled element 21d3d carrying 23510 occupies (519,205)–(553,235). It removes a parcel on the upper row. The actual Z detector starts at (529,232). Turning down at v1, then right at v8, reaches it. No collision code change was necessary.

| Exit | Parcel | Zone GUID | MPX type_zone name | Observed rectangle |
| --- | --- | --- | --- | --- |
| X, left | 3 | 19ff22 | 0xfea9b68 | (63,232)–(92,286) |
| Y, bottom | 1 | 1a0988 | 0xfea8cfb | (373,401)–(431,423) |
| Z, right | 2 | 19f624 | 0xfea91ce | (529,232)–(553,292) |

At MPX 0xfeb6555, 0xfeb662d and 0xfeb6705 the type_colis names precede values 3, 2 and 1 on colis3b, colis2b and colis1b. The versions without b carry the same numbers at 0xfeb67dc, 0xfeb68b3 and 0xfeb698a. Each zone's 2e8d6 sends quel_colis (900,480). Messenger ba659 replies je_suis_colis (481). MPL 34f92 at 0x440c3 compares the incoming value to type_zone. A match increments compteur, sends allume_lumiere (482) to the panel and bon_colis (675). A mismatch sends mauvais_colis (674), starts blinking and clears that counter. MPL 2fa55 at 0x4472f then removes the parcel. A Hide alone is inconclusive.

### Switch settings

Start at Scale 120, notebook ac. Let the talking suitcase close. Click centers below. The switch cycle is corner 270 → corner 180 → corner 90 → corner 0 → straight 270 → straight 0 → repeat. Values are from tourne_coin and tourne_droit. Retain the other switches when changing destination.

| Switch | Center | Setting | Clicks from this save |
| --- | --- | --- | --- |
| v1 | 484,218 | corner 0 | 4 |
| v3 | 314,218 | straight 0 | 4 |
| v5 | 157,275 | corner 270 | 2 |
| v6 | 430,330 | corner 0 | 1 |
| v7 | 375,330 | corner 180 | 0 |
| v8 | 484,275 | corner 180 | 1 |
| v4 | 210,218 | X uses corner 270, Y and Z use corner 180 | 5 or 0 |
| v2 | 375,218 | Y uses corner 0, Z uses straight 0, X bypasses this switch | 1 or 3 |

The private driver read Element Show (222,0) for each parcel, then clicked v4 and v2 as needed. The long way around the cycle takes five clicks. Check the actual turn messages after each burst. A delayed input can send a parcel down the previous route. In the first trial v5 at corner 90 lost a parcel to eebc and an unregistered v8 click sent another to 1dc8c.

### Fifth statuette

The winning sequence after the last error was Z X Z Y X X Y X Z Y Z Y. Four correct deliveries per destination lit the panels. At 09:14:41, 09:15:09 and 09:15:15, 2dfc6 sent zone_acheve (900,478) to usine_gerant 19dd89 for X, Z then Y. MPX 1a2e8d at 0xfea8428 tracks paneau1 through paneau3. When all three were true it sent totem_acheve (900,479) at 0xfea8840. The game entered totem 527c1 and returned automatically after about 46 seconds. The movie still had black side panels. More parcels ran after the award. Dragged 1a62eb from (320,235) to (269,369), quit at (613,446) and confirmed twice at (278,254). Preserve all eight files of the private Five statuettes checkpoint.

## Garden door and the woodlouse

The fifth statuette reappeared below the middle belt on a clean restart. The gauge and parcels can run again. The earlier 19efe3 warning is still visible. Keep all eight files of the Five statuettes notebook together.

The [page guide](https://fr.wikipedia.org/wiki/L%27Album_secret_de_l%27oncle_Ernest#Liste_des_pages_de_l%27album) separates the secret door from Flowers. English Windows p08 (148,42) starts with 02-A-jardin, GUID 19db4c, name at MPX 0x7c015df. The hint at 0x7c0377f associates the code with two photographs. The frames want pomme (pine cone, 0x7c0224c) and coccinelle (ladybug, 0x7c01e9d). The watering can at p31 (125,151) activates the tool at (183,459), but watering the printed poppy here did not grow anything.

* On Frog p06 select the camera (231,458) and photograph the cone (471,362). 12e457 objets_divers was the hit target. Drag the print from (328,216) to the left margin (21,190), then choose p08. Look for photo_placee (900,148) to 19e424.
* On p11 hit coccinelle_originale 1a31b3. It wanders. Private automation detected a red cluster in screenshots and clicked immediately. A delay after hovering let it escape. Successful examples at (403,133) and (533,175) sent prend_photo with 1a22ca. Drag the print to the **right** margin (616,302) before p08. Confirm photo_placee to 19dded. The left margin left the photo vulnerable to an insect. Each frame accepted its own photo in separate trials. A picture can remain visible across pages without unlocking the code.

### When a photo stops dragging

On 02-A-jardin take a disposable shot of the background near (321,208). Wait for cloporte 1a2316 to touch it. In the control, MPL clonage_behavior 1a5082 at 0xe4e8 received je_suis (900,144), sent stop_mvt (179), disable_draguer (139) and je_suis_cloporte (178), then failed with a read-only object error. The photo would still receive Mouse Down but no longer moved.

The script writes comp.v_cadre and comp.destination, then assigns comp.parent at 0xe8b6–0xe90a and kills the previous container via this.parent.kill at 0xe910–0xe96e. MPX 0x2182b holds GUID 19e971 for comp. Modifier::writeRefAttribute in engines/mtropolis/runtime.cpp exposed the old parent as the assignment target. RuntimeObject::ParentWriteProxyInterface already handles both a direct parent change and chained writes through the current parent. The v1.1 Reference Guide 15.288 describes parent assignment for elements. This behavior transfer is inferred from the Album script.

Using the proxy alone removed the error. The old behavior 1a11a4 received Kill before comp could report Parent Changed. Album defers transfers during clone enumeration. Allowing **all** transfers ahead of a pending Kill broke restoration in a trial. The background appeared without the usual objects and a woodlouse intercepted the camera button. Keep the exception narrow.

[The modifier patch](https://github.com/fpqc/uncle-albert-mtropolis/blob/b5cbcf6ba5202f145cd70303b4c7b700c470d992/patches/windows-modifier-parent.patch) uses the existing parent proxy. When a Kill is pending and the first queued transfer moves a modifier, it lets the transfer run before Kill. It preserves FIFO order. A structural transfer at the front can still delay a later modifier transfer. Test that mixed case in a tiny project before generalizing. Also test moving into a sibling while deleting the old behavior in the original editor, recording the order of Parent Changed, Parent Enabled and Kill.

In the same saved Garden the patched comp received Parent Changed (227) and enabled its children. 19fc4a sent mange_photo (184) to the woodlouse and 19fe64 dispatched the successive bites to cadre 1a1c7b through mange_photo12 (164). The print disappeared. This is a gameplay hazard. Carry **both** pictures at once to reduce exposure.

### Door trial

From Five statuettes, take the ladybug picture on p11 first, drag it to the right margin, then go straight to Frog. Photograph the cone at (466,369) and drag it left. Enter p08. Both 148 replies and both 159 messages appeared. Move the stone, stamp and leaves away from the upper right door. On entry 1a42ca papier_code was shown but immediately hidden after loop_restaure_plat 110bf2 sent restaure_plat (300). Nudging the placed pine cone (174,143) toward (227,220) triggered a fresh 148 and revealed the code 0.0.7 in this run. Read each notebook's own code.

The door MToon porte_mt has GUID 1a2660 at MPX 0x7c04cb8, layer 15. Its Graphic modifier 19ffd0 starts at 0x7c04cee and specifies Background Matte (0x224). The visible number elements num1–3 have GUIDs 1a3023, 1a1ecc and 19f573 at 0x7c057a4, 0x7c05819 and 0x7c0588e on layers 9–11. Click (474,94), (494,94) and (514,94). The 43-patch trial delivered all three clicks to porte_mt. MPL 19f839 at 0x39ed5, in gerer_num, increments cel on Mouse Up and wraps after 10. See the v1.1 Reference Guide, Ink Effects, Background Matte. Transparent areas should let the mouse through. Background Transparent has separate event semantics.

The fix is [windows-mtoon-matte.patch](https://github.com/fpqc/uncle-albert-mtropolis/blob/b5cbcf6ba5202f145cd70303b4c7b700c470d992/patches/windows-mtoon-matte.patch). MToonElement::render and isMouseCollisionAtPoint in elements.cpp now share mToonColorKey for indexed frames. The old hit test used ARGBToColor on the indexed format. Use the first RGB match in the element palette or global fallback, leaving duplicate warnings in rendering. No change to Background Transparent. At local (13,12), (33,12) and (53,12) the sampled index and key were both 255. After restarting, the code paper survived but only the cone print was visible. Check the ladybug save and restore separately. One click per digit took 834 to 945. Another 1, 6 and 2 clicks gave 007. Clicking (495,156) reached 1c869 acces and loaded 1a0de2.

### Flowers to Spiderweb

English Windows album412.MPX, same disc as above. Search at 0x80d4aa7 for 02-B-fleurs, 0x80d7b33 for graine, 0x80d8824 and 0x80d8b83 for fleurs and papillon citron, 0x80d9afe for zone_fleur and 0x80da214 for terre. These are string locations. Take the watering can via p31 (494,441) and (125,151), return via p09 (173,42). Move grille2.pct by its handle at (426,290). Drag 19e6e7 GRAINES.PCT (442,301) onto the bed (143,337). Messenger 1a3a19 sends choc_terre (350) to 1a2fe9 and 1a34fc sends it to the seeds. They fade out. Move the roaming snail and any paper off the soil. Select 1a1219 at (185,460), hold on the bed at (145,337) for three seconds. Several fleur_mt blossoms and 19fa03 papillon appeared.

Select the camera (232,459). A first shot at (132,334) caught the snail. The one at (144,281) gave flowers. Drag the center of the new print to (202,148). For the butterfly, normal-speed mouse automation followed moving yellow pixels from screenshots, hovered briefly and clicked. Two clicks on papillon failed to give a usable print before (393,367) produced the brimstone butterfly. Drag from (300,210) to (393,126). Messenger 19e4a1 sent photo_placee2 (159) to cadre and **02-C-araignee** (19e177) started immediately. Let the video finish before quitting to save. The first Quit during the video left the web active.

The 44 engine patches and separate detector applied at the pin reproduced the checked sources. Clean Windows preview 41d1f2601735 passed startup. A separate World Broke detector smoke reached HMI, WNET, share, d, Shared Scene and intro. Gameplay observations here are from instrumented ScummVM, with no original-runtime comparison yet.

### The fly and two timers

**Follow-up.** The [original player experiment](timer-poll.md#two-hundred-milliseconds) for build 865 resolves the restart question. The historical due-loop workaround described here has been removed.

The Spiderweb notebook reopened in a new player with the fly at upper left. [The page guide](https://fr.wikipedia.org/wiki/L%27Album_secret_de_l%27oncle_Ernest#Liste_des_pages_de_l%27album) describes leading it to a hole without touching the threads. English Windows album411.MPL records start at 0x50fd07 for mouche 5370d, 0x5109a2 for Timer Messenger 52d5a, 0x510a36 for script 53ae6 and 0x5112cc for suit 58480. Both timers have flags 0xf0000000 including kTimerFlagLooping. MPX web 1a057c starts at 0x85d28f2. Hole 1a0d25 starts at 0x85d82f6 with rectangle (495,374)–(555,425).

Hover at (134,163). In build 41d1f2601735, 52d5a sent check_mouse (453) five times per second. Nearby, 53ae6 kept sending suit_mouse (615), otherwise fin_suit (616). Timer 58480 was scheduled hundreds of times without triggering. Scheduler::insertEvent in runtime.cpp preserves insertion order for ties. At each 200 ms deadline the first loop ran first and its script canceled the second loop before it could run.

The v1.1 Reference Guide pp. 12.217–218 describes looping until termination but leaves simultaneous re-execution unclear. A private control suppressed restarts of this specific timer. It sent unit_suit (617) and the fly moved. [The general change](https://github.com/fpqc/uncle-albert-mtropolis/blob/b5cbcf6ba5202f145cd70303b4c7b700c470d992/patches/windows-timer-due.patch) in TimerMessengerModifier::consumeMessage preserves an already due looping event when Execute arrives. Termination still wins. Earlier restarts and one-shot timers keep their old behavior. No GUID check ships. For direct comparison author two equal-period loops where one starts the second on every tick. Count outputs and vary the second period to 190, 200 and 210 ms. Also compare changing payloads and simultaneous termination in the original runtime.

Move slowly near the fly without holding a button. In the general build the fly followed the cursor past the page center. On contact 3362d sent touche_toile (359) and 19d908 sent araignee_toile (360). After the spider ate the fly, click BOITE_m-01.PCT 1a484c at (131,96) to release another. The 45-patch source comparison and clean-profile startup passed for Windows preview 58b8722bdf53. The private World Broke smoke reached Shared Scene and intro again.

### Sixth statuette

Two routes toward the upper right lost flies. The winning attempt in the general timer build used this lower route after clicking (130,94). Private normal-speed mouse input, no puzzle or media edits. Interpolate moves roughly every 6 pixels with 152 ms between them. Pause half a second over the start.

```text
132,98  110,160  108,243  169,236  205,227  212,261  247,317
279,366  307,378  354,369  393,367  395,404  410,415  449,415
471,395  519,391
```

The web still registered touches, including (440,399). Keep moving. At 10:07:54, If Messengers 70657 and 19d8ed sent mouche_gagne (777) to 19eaea and 5370d. Two seconds later totem 527c1 began and the green eyes appeared.

When the game returned to Spiderweb, dragged 1a62eb from (320,232) to (179,346). Quit and confirmed both prompts. The save at 10:09:01 brought back green at the lower left of Spiderweb in a fresh process at 10:11:04. The private Six statuettes checkpoint starts here. The earlier Spiderweb checkpoint is the live challenge. Both use the first notebook ac.

## Occupied margin follow-up

The [one-ball reproduction and fix](phase-4-gameplay.md#keeping-the-inventory-reply) explain the earlier missing clone reply. Retest other stalled notebooks independently. The same warning can arise outside this specific script and receiver.

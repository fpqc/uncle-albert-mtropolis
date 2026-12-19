# Windows Album restoration, Cellar and Desert

Use the [English detector fingerprint](../patches/dev/album-win-en-detector.patch), album411.MPL and 308697831-byte album412.MPX from the [dragon run](album-camera.md). Absolute offsets and static GUIDs are hexadecimal, events decimal. Replay with normal clocks, seed 1998, notebook ac, 640 by 480 coordinates. These are observations in the patched player. No original runtime comparison or puzzle-state edits.

## Restoring the notebook

* In the Yellow statuette trial MPL 502fe at 0x4d126 wrote globalposition on restore. In a broken run recursiveReadList returned (127,292) and the project wrote (292,127) to globalposition. The important observation is the transpose. A prior bad save can reverse which pair is correct. MPX reset_pos_objet 1a3716 at 0x3dd5 exchanges x and y at 0x4001 through 0x4279 before MPL prepare_clonage 9d8eb at 0x20a2c. Follow reset_pos_photo 1a2032 and reset_pos_plat 1a0aee on (900,43/45) too. A second save could flip them back. [Restore adapter](https://github.com/fpqc/uncle-albert-mtropolis/blob/b5cbcf6ba5202f145cd70303b4c7b700c470d992/patches/windows-position-restore.patch) transposes point lists after CompoundVarLoader commits ScummVM data in Windows album41 only. GUIDs 19ecbe and 19e118 in sauve1, 1a14f5 in photos1.dat. No disk format or factory changes. Test asymmetric points across two restarts, including stamp 129889 and photo 19f9e3. An already resaved misplaced notebook may need manual repositioning.
* Totem 1a62eb was visible but default-visible animation 1a522c and shadow 1a0db8 were hidden. Same pattern for escargot 1a61fc. [Clone show](https://github.com/fpqc/uncle-albert-mtropolis/blob/b5cbcf6ba5202f145cd70303b4c7b700c470d992/patches/structural-descendant-show.patch) schedules normal recursive visibility on the descendants after cloning from an unstarted library. Keep hidden-by-default cardass 19fcc2 hidden. Test overlapping clones and layer changes.
* First result was a white 98 by 98 square. [Rotator](https://github.com/fpqc/uncle-albert-mtropolis/blob/b5cbcf6ba5202f145cd70303b4c7b700c470d992/patches/thereware-rotator-transform.patch) uses tagged field 19 for sprite size, 7 for signed pivot offset and 4 for initial degrees. MPL totem 0x561083 is 46 by 87, snail 0x2bdb29 is 170 by 110 on a 238 canvas, ant 0x83977 is 35 by 42. MPX Workshop hands 0x934beab and 0x934bfa4 have offsets (-13,0) and (-12,0). Cave records at 0xdfe0bbd with stride 606 have field 4 values 10,70,90,180,0,0,30,270,0 while field 5 stays 360. Wall endpoints aligned after applying those angles. Inverse sampling and white key are provisional for default ink indexed Album images and mToons. Validate pivot sign, palette key, off-centre hit tests, enabling events and field 5 with an original two-colour sprite and off-axis pin. Other projects retain their drawing paths.

## Cellar and Workshop

1. Cellar snail trial, page 22 (1a011f). After Tape drag (225,115) to (250,153). Wait up to two minutes. BAVE01 to BAVE08 in MPX 0xda172d7 through 0xda17706 cover the trail. MPL 83b81 replies (900,745) to (900,744). MPL 9956d at 0x62e16 tests pose and a margin of 20, then emits cache (900,275) at 0x63894. In the trail run seven covers disappeared, then dragging (238,174) to (197,164) cleared the last one. This is a clue. A separate replay opened the Cave without waiting for all eight again.
2. Workshop tab (286,38), scene 1a0874. MPX 0x93489c2 and 0x93489f6 specify 10:10. Scripts 1a350a (0x9348cbf), 19ee84 (0x93493c5) and 1a26a0 (0x93497cb) select the hand, apply the negative mouse angle and test (900,388). With the pivot fix, drag the hour toward (101,375) and minute toward (148,373). If hour lands on nine drag (102,385) to (101,365). The cabinet opened again. Click drill (426,253), wait six seconds, return (510,38).
3. Select drill (98,456). Click along the triangle. MPX impact records start at 0xda1837a, stride 133, parent offset (55,55). Centers in order are

       183,132 213,128 243,124 273,119 304,107 335,101 366,96 396,87 427,82 442,115 437,142 434,171 427,200 421,229 415,257 412,285 408,312 404,341 387,362 369,330 354,302 323,278 296,255 268,229 247,203 222,177 199,154

   In the winning run click the first, reselect if a sprite intercepted, then follow from (335,101) onward about one second apart. MPL 1eb9b4 at 0x64691 sends pique (900,600), 1ea301 returns (900,750) to 14c270. MPX 15101e at 0xda1803f checks count above 20 every three seconds. At 21 hits enigme_acheve (900,307) opened 140bef. Automatic turn into 10-B-cave 19e66c. Quit, confirm and save. Both fresh replays opened the Cave.

## Fire and papyrus

The [French route](https://fr.wikipedia.org/wiki/L%27Album_secret_de_l%27oncle_Ernest) describes keeping the fuse lit and photographing a mouse beyond it. The fuse and mouse route below passed in ScummVM. Cave fuse pieces ignore ordinary dragging. MPX 0xdfe0782 checks Mouse Over (303), cel 1 and curseur.object equal to feu before (900,736). MPL 2eef6 at 0x60466 advances cels on (900,732), checks the cursor and center margin, fails at 15 or advances at 25. MPX a2365 at 0xdfe0193 selects from l_meche on (900,737), sends (900,730), ultimately (900,307). Follow the lit piece. Verify exact timing with a human player. The Cave fuse trial starts before acquiring fire. MPX 0x14045 names the fire cursor and 0xa0c07b7 places torche in 05-C-sarcophage. Check tool 1a49ae after pickup.

From the Cave click Pyramid (300,42), wait out Tape, open the scroll (320,172), click the camel (389,181). Moving the Sphinx postcard onto the left frame did not open the Desert. The camel did. MPX 05-B-desert 1a4f2b at 0x9c24438. Move the fossil aside. Five pos_puzzle names begin at 0x9c24c9b, stride 867, signed point at name +15. In piece order 1 through 5 the local targets are (236,181), (186,176), (216,82), (138,211), (120,80). Preserve the grab offset.

## Desert solution and remaining checks

Before [unconstrained drag](https://github.com/fpqc/uncle-albert-mtropolis/blob/b5cbcf6ba5202f145cd70303b4c7b700c470d992/patches/unconstrained-drag.patch), pieces received Mouse Tracking but stayed by the edges. MPL 1a57f0 at 0x3db72 only clips centers. Four Drag Motion instances 1a2b05 received Parent Enabled (2001). VisualElement::handleDragMotion applied both translation and hooks inside the constrainToParent branch. Only the clamp belongs there. Regression test free, constrained and single-axis motion with grab offsets. World Broke reached HMI, WNET, share, Shared Scene and intro with the shared drag and clone fixes and sibling detector before the final Windows Album hit test change. This smoke does not exercise its draggable objects.

On the private Desert papyrus trial the fossil has already been moved. Drag (539,298) to (209,178), (85,205) to (228,296), (547,211) to (253,264) and (294,84) to (349,315). Each now sends piece_placee (900,391). Piece 3 is intentionally locked. Visit Cellar (510,38), drag shell (230,115) to (34,143), return via Desert (332,42). A thumbnail may be offset from its inventory square. Drag the square (50,150) to (304,196). The scorpion chases the snail and 1a1204 emits libere_piece (900,392) to 19e410, enabling behavior 19ecdd. Drag (144,93) to (319,174). MPX 1a138e at 0x9c25c4d checks position. Counter 1a1580 at 0x9c26925 sends puzzle_complet (900,393), opening 05-C-sarcophage 1a204a. Wait out Tape and take torche 1a5023 at (495,350). Click (537,41) for the Cave. Quit and save to reproduce Cave torch.

Follow up the small snail offset independently of the restored full-size sprites. While the snail was in the margin, Messenger 452d4 replied je_suis (900,144) to 19f07f and If Messenger 1a0562 warned about missing type, then emitted rentre_coquille0 (900,551). This stopped after dropping the snail. Compare sender, payload and position of the card's miniature against the original player. Do not suppress missing attributes globally.

## Torch trial and mouse delivery

Replay Cave torch. Wait for the toolbar. Click (146,456), then hover (451,366). The rotation canvas of meche7 used to steal Mouse Over from meche_debut_mt a2008 even at (464,378). MToonElement::isMouseCollisionAtPoint now maps the point into authored sprite bounds with the same transform as drawing, retaining normal rectangular default ink interaction. A first attempt during page setup missed the torch. A later test deliberately let the first cable expire and observed (900,738) and (900,731). Reselect the torch and retry.

The private normal-speed driver observed a2365 posting allume_meche (900,730) to a43a8 with a 1-based cable number as payload. It moved the mouse to each center via ordinary input. Index 1 through 9 centers are (178,100), (193,255), (122,181), (519,275), (194,337), (274,127), (423,308), (524,179), (412,120). Winning order 3 4 9 7 5 1 2 6 8. Do not assume a fixed order. Event (900,307) followed and 10-C-sous-terrain 1a196d opened. Human check needed for flame readability, pacing and pointer precision. No script, speed or variable override.

The dark overlay lum 9cb59 intercepted the camera. Turn on the light (497,139), select camera (232,459), switch off again. Timer 1bb9e8 sends (900,721) to souris 10ea42. Watch for two white eyes. Click directly with minimal dwell. Two delayed shots got Mouse Over on the mouse then Mouse Down on lum, producing prints labeled darkness. One failed the frame test. Direct click (431,293) in the winning frame hit the mouse itself. MPL 132061 at 0x272e4e sent (900,76) to share with object 10b5fd. The fourth print contained the mouse. The positions move. The player warned in MPL 10fa25 at 0x2737c9 about num_page during initialization before Parent Changed. Compare scene ancestry at 0x27386e before and after reparenting. This did not prevent capture.

Switch on the light, drag the newest print (288,207) to (34,142), click Cellar (509,40). After a partial drag the mouse print was at (93,264). Drag it to (224,319) on the white frame. The reward animation 527c1 began. Check black rectangular backgrounds during that animation against the original runtime.

The second reward had white eyes. After the animation returned to the Cellar drag (321,245) to (475,148), quit (613,446) and accept both dialogs on the left. Pre-quit center approximately (475,137). The private Two statuettes trial contains the three notebook files and four Bitmap photos, including the two failed shots. Keep all seven together. Only the yellow and white rewards are on this route. No assisted red save was merged.

## Verification

Applied the detector separately then sorted engine patches using git apply --whitespace=error against files from the pin and compared all touched sources. The Windows preview script checked the uninstrumented executable with a clean profile before activation. Private input and screenshot hooks are absent from the package. Recheck interactions in the normal player, especially precise timing, hit regions on small animated objects, drag constraints and behavior after more than one resave.

## Next trial

On a fresh process the Two statuettes checkpoint restored both totems at their prior positions, the mouse print in the frame and the spare darkness photo in the margin. Returning to the Cellar from other pages preserved them too. On Pyramid the ship (382,141) and island (284,199) only closed the scroll. The camel hit region 1a25c1 is at MPX 0x96c7069.

Four Stones trial, after transferring a Cellar ant 5951a via right margin (604,193), p11 (229,43), then dragging the card (596,187) to (321,235) in 03-A-entree laboratoire 19f9fa. Dropping the ant onto the upper-left boule3 fedd1 at (173,138) did not visibly move the stone. The next click (165,135) reached the ant. Trace what the stone expects on collision, including which insect or object type and whether it must walk onto the target. The guide suggests an insect and aligning dials north. Verify that against the scripts. This save was created at the puzzle and has not been replayed.

## Pyramid lead after Spiderweb

Separate copy of the six-reward notebook. Take p14 (301,42), unroll (321,175), select camel (389,181). A restored solved Desert retains the papyrus. Photograph the scorpion at (377,219) and drag the print into the left margin. The print carried to p16 (356,39), Sarcophagus, despite 1a5082 logging an unreadable type attribute during capture.

The two Pyramid frames are for momie and scorpion (English Windows album412.MPX strings 0x96c55d3, 0x96c5947). Dragging or clicking the coffin lid alone did not reveal the mummy. Script 1a2770 at 0xa0be8c9 increments nbre_scorp on message 405, compares to nbre_ouvre (2 at 0xa0be8c5) and checks est_ouvert before sending 402. Script 1a03f2 at 0xa0bebb0 listens for 406. Follow 1a12cb forwarding 413 as 405 to 19f0ca. Try moving both scorpions into the trigger zones, then photograph the exposed mummy. This remains a hypothesis. Look for photo acceptance before testing the scroll again.

The [page list](https://fr.wikipedia.org/wiki/L%27Album_secret_de_l%27oncle_Ernest#Liste_des_pages_de_l%27album) suggests the remaining destinations. MPX scene names start at 0xa5f2fce for 05-D (Treasure Island) and 0xb0265a5 for 05-E-grotte. Look for v_pos_tresor at 0xa5f7523 and r_totem_grotte at 0xb02718a. No runtime visit confirmed.

### Pit trial on the seven-reward notebook

From Woodlice go directly to p16 (355,39). On 05-C click (361,316). Mouse Up at 10:33:48 reached 19e529 which sent ouvre_pierre (408) to 1a3169 at MPX 0xa0bfa07. Path 19edab sent attribute 24 value 920 and pierre_tombee (409) to zone_trou 1a036f at 0xa0c052d. The slab shifted slightly and continued to cover most of the pit. Check the rotation and hit area against the original. The zone has a small authored rectangle (359,310)–(369,320). Collision Messenger 1a0025 repeatedly sent tombe (412), including to the stone. The clue at 0xa0c0f3d suggests fire. Select the torch (146,455), move immediately behind a scorpion and follow it toward the pit. The scorpions moved but no 412 targeting scorpion, 413 or 405 was confirmed. Dragging a scorpion did not place it in the pit.

Next log world bounds of each scorpion and the zone when 1a0025 checks collision. Compare bounds with the drawn bodies and verify the recipient of 412, including child elements. Distinguish a near miss from a collision or dispatch bug before making an engine change. Keep the scorpion photo trial separate from this run.

### Two falls and two photos

Replayed Seven statuettes at normal speed on the 45-patch player with private position logging and automated mouse input. No new collision fix was needed. Click p16, then the slab (361,316). Before moving the scorpions select the camera (233,459), hover briefly, then click a body. (258,244) gave scorpion. Drag the print from (331,220) to (22,116).

MPL 1a1158 starts at 0x9a272. There are two instances, each with an 81 by 81 visible collision rectangle. Its animation 19eda7 at 0x9f9f3 uses a larger canvas. In the previous run 412 hit the animation 883 times without hitting the body. Runtime::recursiveFindColliders and checkCollisions distinguish these objects. The slab center moved to (392,298), but zone_trou stayed at (364,315). Select the torch (146,456). Aim **22 pixels behind the body center** along a line to the zone. Recompute about every 240 ms while the animal moves. The earlier 53-pixel offset barely helped.

At 10:46:22 and 10:46:36 bodies near (322,309) and (321,277) disappeared into the pit. Collision Messenger 1a0025 delivered tombe (412) to scorpion itself. MPL a446b remonte sent scorp_in_trou (405) to the coffin both times. The second triggered 1a2770 and ouvre_sarcophage (402). The anticipated detour through 413 was unnecessary.

The glove intercepted (484,210). Select camera, aim lower at (476,287) and click 1a2aa1 momie. Drag the labeled print to (604,126). Select p14 (300,42). The left print snapped into 19e906 (196,140) behind the postcard. Move the right print onto 1a4459 (476,130), checking actual print position after it leaves the margin. Both 159 confirmations preceded 05-D-ile au tresor 1a363d at 10:48:28. A scorpion print briefly carried onto the next page.

### Looking through the telescope

Click 19ea1e at (336,120). Move the pointer near the rim of the **right** lens to move the crosshair on the left. Move straight back to the center to stop. Mouse clicks on the map did not move the crosshair. MPX 1a02a1 at 0xa5f818e handles bouge_mire (428) from timer 19fd2e. A short movement near (385,294) brought the crosshair to (192,144) in this trial. Click the visible treasure **in the lens**. The live center of 1a2d39 was (456,228), distinct from 1a01b0 (184,109) on the map. At 10:52:16 this started 19da70 O5-D_transition1 and the island zoom sequence.

### Seven deliveries and the treasure

The zooms 1a0f5c, 1a3f2f, 19dfa2 and 1a325e led to 1a546d (05-E-grotte) at 10:53:42. Allow about 37 seconds for Tape. In a repeat, a click near the rim at (507,270) missed, then (449,288) worked. Aim well inside the lens with the island treasure in view.

Use the right margin (607,154) and optionally (592,305) to carry one or two statuettes at a time. Return via the p18 tab (408,40). Drag from the square's center even when its miniature looks offset. These are tested pickup points and observed destination centers in 640 by 480 game coordinates. The destinations correspond to MPX objects in the 0xb02ad44 to 0xb02b7f3 range. The black one also snapped home from a drop near (511,351), so exact alignment appears unnecessary.

| Color | Page and tab | Pickup | Grotto target and center | Placement animation |
| --- | --- | --- | --- | --- |
| White | Cellar 22 (507,40) | 475,139 | 40fe1 (445,253) | 16acd8 |
| Yellow | Cellar 22 (507,40) | 286,126 | 3f75e (290,356) | 16cebd |
| Red | Woodlice 28 (414,441) | 465,161 | 42488 (406,159) | 152d15 |
| Blue | Pond 32 (519,439) | 486,145 | 41597 (389,342) | 16ca4a |
| Green | Spiderweb 10 (198,40) | 181,347 | 428e4 (293,133) | 16901e |
| Orange | Stadium 25 (343,442) | 222,347 | 44575 (217,294) | 168634 |
| Black | Factory 30 (469,441) | 270,370 | 44d77 (214,192) | 167e44 |

Each placement produced fin_place_totem (766). At 10:58:18 Miniscript 115e33 sent tresor_trouve (800) to 7d3fd gestion_tresor. Scene 78371 lagrotte1 started at 10:58:21, 7ba2c lagrotte2 at 10:59:01, then 05-E returned at 10:59:59 with animated gold (ca206 tresor_mt) and a movable fifth reel. The book stayed open. This is the story win condition. No automatic exit or credits observed.

Two fresh processes restored separate copies via the first notebook ac. **Last statuette** reopened on six filled sockets. Take black from the Factory, return and drag from (596,142) to (214,192). The second 800 arrived at 11:13:13 and both scenes started again. **Treasure found** reopened directly on the gold. These private checkpoints are for regression testing. The same 45 engine patches and separate detector sufficed throughout this last stretch.

# Fabulous Voyage, English Windows

Spoilers. All runtime observations here are from private ScummVM probes. The [first comparison](sequel-launch.md#merged-engine-and-factory-data) covers the original factory data. The Windows executable and disc were never modified. The [GameBoomers route](https://www.gameboomers.com/wtcheats/pcUu/unclealbertfabulousvoyage.htm) suggests starting with the seagull at Marseilles. It is a guide to puzzle intent, not evidence of engine behavior.

## Reproduce the opening

Use the Windows Emme disc. VOYAGE1.MPL has SHA-256 e918fd51d28e2950d7a95ca3d3ca55b039815f37dd3c2f25111050409b6da06e. VOYAGE2.MPX has SHA-256 442db6cf31e568c97d02efd4cde8674be8c02be1fb1f4c9f2e31652a9f80524d. Offsets are absolute in those files. Coordinates below assume 640 by 480. The English Windows developer detector stays separate.

* Let the brass name machine finish moving. Click (312,256), enter two letters and click (530,268). An early attempt hit 1a10a5 zone sensible instead of 72fcc bouton_valide. Wait until the input is ready. A clean start reads the 39-entry table and restores 21 variables.
* On 19ead1 (00-depart), wait for the lizard to finish its first explanation. On the normal clock the scene started at 12:34:17, but 3091d gerer_sonnette only enabled at 12:35:03. Click the bell at (226,226). Earlier clicks can go to zone sensible. A drag to the toolbar is unnecessary.
* At 12:35:13 the click reached 231d7. MPX 0xe5d918, script 30a7c change_curseur on Mouse Up, sends 866 montre_sonnette. Messenger 12610f shows 1e4ccc help2. The script sets liste_objets.l_outil[4], sends 38 init_outil to 1ac056 help, hides the original bell and requests sound 188. MPL 0x3f140, script 2b02e, reads l_outil[num_outil] into est_trouve. The new tool is at (308,459).
* Wait again for 124a7 end_anim to send 1737 enable_joystick. Click (393,183) to open the sketch, then (444,130) on the exposed lever after 2069 enables the second control. Mouse Up reached 2a7c8 then 9bd81. Let the machinery and the lower-left film finish. Drag the white scroll from (325,261) to (608,140) in the right margin. Wait for 1a3508 (01-A-marseille).

## Two stale local references

MiniscriptReferences::linkInternalReferences uses ObjectLinkingScope::resolve. A valid ID usually wins over the name. In two scripts a valid ID selects an incompatible modifier. Compare the on-disk local table with the runtime result before changing the lookup.

| Script in VOYAGE1.MPL | Selected object | Intended local | Failure |
| --- | --- | --- | --- |
| fac6 tr_cardass_unit at 0x72b16, event 135 | ed38 ordre_layer, integer at 0x70eb5 | 1118c size_originale_anim, point at 0x70f24 | 0x72f04 reads this reference and 0x72f3a asks for x. Nine errors while shrinking the scroll. |
| ae6e3 chercher_page at 0x4d91b, event 50 | af2ef boucle_scene, timer | aebfb indice_page, integer at 0x4c5bd | 0x4db39 selects the destination for Inc. Assignment at 0x4dba5 fails five times on entry to Marseilles. |

The [binding patch](../patches/zzz-voyage-bindings.patch) uses the same guarded lookup as World Broke's Sculpture Garden. Require both the stale ID and its observed name and both the replacement ID and expected name in scope. Other mismatches can be benign. Preserve normal GUID precedence otherwise.

With those two corrections the same mouse route produced neither error. A 16 by 42 scroll and two seagull clones appeared in the object trace, but the progress bar cycled. The final plat reported Parent Changed before b0110 sent End_Loop_scene (53). The [deferred parent queue](../patches/zzz-voyage-clone-completion.patch) puts the final 12ffbc notification after 53. The bar cleared and Mouse Up reached the camera. This is the Windows project named voyage. There is no new timer or forced completion.

## The first tools

* Click Help (308,459) after the narration. The horn cursor follows the pointer. Click again to put it away before dragging. The film projector in the corner is a different object. The toolbar also has torche_bas and acide_bas, both hidden at this point. Do not assume Album's Tape pickup.
* Click 14f03d at (248,186) after the film. The camera goes to 1a42a8 (232,459) and the viewfinder opens. If it times out, select the camera again. Click a subject. Script 19f3cc placer_photo0 (MPX 0x29830, event 655) reads v_self 1a2677 at 0x29ca6 and .object at 0x29cdc. The [photo patch](../patches/zzz-voyage-photos.patch) shares Album's string path handling. The shot developed and 1a2424 could be dragged. The same patch enables Album's rotated cel rendering and hit testing. The opaque white rectangle around the parchment disappeared. Some city labels and a route line still leak into the margin.
* Two seagull clones (435897) fly intermittently. At 3× a click guided by the logged position captured part of a bird, but dragging to (228,269) did not reveal 2cd23 dessin_mouettes. A picture alone does not prove recognition. Check 1a47a3 viseur_reel collision timing and the label at normal speed.
* Drag 31f11 back from (583,99) to (240,164) and click to open. The handle moves while enlarging. Relative to its new center the three markers are Marseilles (-14,-1), Palermo (+6,+24), Istanbul (+64,+14). With center (232,170) the clicks were (218,169), (238,194), (296,184). All reached 4d3a2 zone_towns. Even without a seagull solution this starts 19e869 (01-B-port). This tests a known route from the guide.

## Harbor

Start on the clock (525,94) after the introduction. Switch 105ad3 at (391,159) toggles the branch. Send bombs straight through to the right and good crates onto the branch. Stamp good crates on the lower track, for example near x=544 on the right. Track 107f39 Compter Arrivee2 (MPX 0x2202402), event 953 for each credit, then 954 at the target. NbreGagne is 10 at 0x2201fd3.

The second conveyor originally stalled. MPX has two records with GUID 972c5, the integer noTemp2 (ID field 0x21fc75d) and timer Delai Demarre2 (0x21fda8c). Lance2 (92f4d, 0x21fe333) selects noTemp2 at 0x21fe484, removes the first arrival and writes at 0x21fe530. The old lookup chose the timer and rejected the assignment. The [tie breaker](../patches/zzz-voyage-duplicate-id.patch) accepts a named local only if its ID also matches. Keep GUID precedence for a different ID. Retest cloned scopes and World Broke before general release. Lance2 now posts 943 ChoixChemin2 and stamped crates score. The first 3× trial scored seven with automated mouse clicks based on live crate positions and bomb names. No game variables or saves were edited.

On the winning trial the input helper read crate centers from the live trace. It changed the switch when the leading crate was at x=316–370 on y=129, then clicked unstamped safe crates on **all** lower routes, including the left and center. Only watching the right edge missed deliveries. At 13:03:50 the tenth delivery sent 954 GagneJeux to 96325. Then came 1f539 (01-BB-voyage) and 19db4c (01-C-istanbul). This is assisted play. Verify the clock, X-ray cue and stamping at normal speed.

## Istanbul, Paris and the Archives

1. Take the three gears by their teeth. The holes can pass clicks through to the dial. Save and exit, reload AC and check that the loose gears are where you left them. This worked across processes.
2. Tab 186832 p30 (452,444) goes to 1a1b3a Paris. Click the matchbox (144,329), then the white panel (289,191). A new flame tool appears at the bottom. The screws turned logically even when the graphics looked unchanged. MPL 0xb3ff1, 33746d turn_vis adds inc_ang modulo 360 and tests the error against half a step. On 1462 go_vis_place, 29558 sends 573 croa to 998bb and 96495 requests 98519 Fun Frog 3.AIF. The probe stopped clicking each screw when 1462 arrived. Four, ten, one and six clicks in reading order worked in this run. The audio driver was silent, so verify the actual sound separately.
3. The fourth success opened the cabinet. Drag the frog to (35,169), hover over the right door, then click (355,257) to enter 1a4759 Archives. Grab the gear by its rim (118,343), release at (605,328), then take 18b0d8 p08 (151,43) back to Istanbul. The carried art can spill outside the margin.
4. MPL 0x9fe0e, 751b0 check_pos on mouse_up 125 requires page 8, stopped false, a position within 20 pixels per axis and the matching int. The four top-left points are (287,265), (299,193), (244,235), (313,227) at 0x9fc6c, 0x9fc36, 0x9fc00, 0x9fbca. For the 69 by 68 loose gear bounds aim the centers at (321,299), (333,227), (278,269), (347,261) in increasing size order. The Archives wheel was number two. All four sent stopEngren (1078) to the matching fixed element and the loose one. On the last IncScore, f676 queued 2100, then 55958 sent rotateEngren (1080) and goDisc (1084).
5. Save here to isolate the rings. A cold load sent 1084 to 1657e disc1, 15266 disc2 and 163d3 disc3. All three test clicks reached disc1. That turned out to be correct.

## Istanbul rings and frog

**Input belongs to the outer disc.** MPX 0x2845087, 14070 manage_click (125) computes the pointer distance from centerposition plus bords_page.position. The comparisons at 0x284538c, 0x2845410, 0x284586e and 0x2845ccc use 175, 147, 112 and 85. It sends 1082 at 0x28457c0, 0x2845c1e or 0x284607c. Rejecting a transparent pixel in ImageElement redirected clicks on the inner bands to 1a10a5 zone sensible. That experiment was discarded. Do not punch holes in the outer hit rectangle.

**Drawing was wrong.** The three type 7 records start at MPX 0x2844a89, 0x2847e27 and 0x284810d. In the restored scene the engine reported ink 0x24 (background transparent), indexed sprites 349 by 348, 294 by 294 and 234 by 234 on 494, 416 and 332 pixel square canvases. The original branch scaled across each canvas. Clicking at (167,211) changed the first Rotator angle from 0 to -13 while the art stayed put. The [Rotator patch](../patches/zzz-voyage-rotator.patch) uses the existing inverse transform for Windows Voyage keyed images and mToons, with the authored background color. Indexed default ink keeps the previous white key. The rings now fit the book and turn separately. The carried frog still has a visual offset from its inventory card. Compare its child animation 9bb58 and shadow 96c9b (MPL Rotator names 0x268f8b and 0x26adb7) before changing parent coordinates.

**Reproduce from the saved Istanbul notebook.** On a fresh load the angles were 0, 0, -90. Use the right side of the rings at y=240. Click x=477 twice, x=450 three times and x=420 twice. The tested order was 477, 450, 420, 477, 450, 420, 450. Let each movement finish. The MPX incAngle and EndAngle records (names at 0x2844b63/0x2844bca, 0x2847edd/0x2847f10, 0x28481c3/0x28481f6) give steps 13, 13, 30 and targets 26, 38, 330. MPL 636ed at 0x9943b steps the angle. 628fe at 0x999f3 checks the normalized angle with tolerance 10. Three IncScore events confirm alignment. Counts depend on the starting save.

**Plate.** MPX 7b3e4 (0x2843c35) sets tourner.axisoffset.y to -85 at 0x2843cb5. 7dd36 (0x2843891) restores y=0 at 0x2843a26 when the plate finishes moving. Both used to fail. Thereware now exposes its existing point pivot for reads and component writes. The repeat sent 1089 stopCache. Drag the frog by its left card (36,169) to (320,245). Script 7fcfd (0x2842ceb) checks the frog name, state and center within 10 pixels on each axis. It sent 1090 and 1091, then 7f25a sent rotateCache. 7e254 (0x28427a0) sent 1079, the frog jumped away and 14024 parchemin appeared. Drag (337,265) to (606,312). A click alone leaves it there.

**Frog restart.** MPL 1d02f redemarrer (0x266db4) reads the x or y of pos_min_depart at 0x2670d5 or 0x2675cf. The ID field at 0x266d4c belongs to Messenger 1fd86. The point 1ad6e has its ID field at 0x2679ad. The [guarded repair](../patches/zzz-voyage-frog.patch) let the restart issue 313 and 314 in the repeat. One separate warning remains. The real mouse release includes a point but 7fcfd also sends a mouse_up without a payload. 9320a forwards that value as 570 to 9adbe (MPL 0x26502d) which asks for x. Both runs awarded the parchment. Compare null message semantics in the original before changing dispatch.

## From the Archives to the Nile

* Open p32 (495,445). From the gull illustration, click the book (366,305) five times. MPX a0693 turn_page at 0xde6f44f wraps after cel 10. At cel 6 it copies the Sphinx names from a2dbf and a3781 (strings 0xde6f31b and 0xde6f3d2). Activate the camera (232,459), move over (355,319), wait briefly and click. a0a62 sends prend_photo (76), 1a180f sends 93, and the developed print visibly says Sphinx.
* Save with the print still on the page. After reloading, drag the print (330,215) to (42,322), click p09 (174,42) and drag (56,320) to (460,327). This opened 19fd87 then 13ffb (03-B-nil) on both the live and cold-load routes. A different save with the photo **already in the margin** lost the visible print and shifted the parchment to the left margin after restart. The photo name and BMP were present. Compare the page list 19ffe6, margin enumeration and save timing. Do not assume an absent BMP.
* On the Nile the boat 15b68 follows mouse movement. MPX 11478 test_curseur (0x4a8d8a9) sends 1012. After the introduction timer 1041d starts the large island after 50 seconds and 8da17 sets a 140-second game timer. 16b74 and 1226e post explose (446) on crocodile and island collisions. The private 3x test uses obstacle coordinates to steer by pointer motion. It changes no score or timer. Verify speed, controls and collisions manually.

### River test boundary

The pointer pilot at 3x reached the large island and took the narrow channel at x=122 along its left bank. It repeatedly lost to the crocodiles. MPX 16b74 (0x4a8ee88, event 1002) and 1226e (0x4a8ec1e, event 1001) check bateauCoule 16835. Suppressing just the boat explosion in a private test left stopMouv (1008) and PerdJeux (927) intact. 63576 sent ArretJeux (938) and both timers reset. A second private probe suppressed messages from those two collision scripts. Neither experiment belongs in the patch set. The normal-speed Windows build has the original collision and timer paths. Test the full 2 minutes 20 seconds with a mouse from the Cairo checkpoint. Record whether motion lags the pointer, whether the banks match the collision regions and what happens after a loss.

In one pointer-only run the large island timer fired twice across 33 losses. With both collision scripts' outgoing messages suppressed, the unchanged 8da17 timer sent GagneJeux (954) after 47 seconds of wall time at 3x. The arrival sequence opened 1a0874. Treat all subsequent progress as assisted. The private bypass and pilot were removed from the working sources.

## Zanzibar and the second parchment

These steps used pointer input after the river bypass. On the first attempt the board 5b80b caught the click aimed at the ladybug. Dropping the moving insect 1a31b3 directly on 5a07e boule1 did not solve the puzzle. The ramp route remains open.

1. Open Marseilles (103,43), drag the blue sphere 12e457 objets_divers from (455,180) to (35,342) and return via p11 (230,43). Drop the sphere from (17,310) onto the bottle at (371,315). MPX 5aa2d collision_boule (0x4e55a7e) sent break_Bottle (1826) to 5c1ac. 87cdc (0x4e55171) sent IncStep2 (1827) and bruitBottle3 (1230). The bottle visibly broke.
2. Move the sphere away and click the broken bottle at (365,314). MPX 58825 (0x4e5538a) sent wingame (991). Drag 8f9a5 big_scroll from (325,322) to (36,318). Return to Cairo (174,43).
3. Drag the roll from (16,249) onto the paper. Recenter it at (181,215) and click (182,193) to unroll it. Drag from the narrow original hit box (181,215) to (145,221). Grabbing the artwork at (225,210) hit 9ecbc zone_parchemin instead. MPL abb95 (0x139d9d5) sent papyrus_placed (1636) at 0x139df4e. MPX a6932 (0x43d92d8) sent 1634 to both objects. Collect the new piece by dragging (189,215) to (606,312). Two 14024 instances were visible at (18,223) and (593,288) before saving.

A fresh process without the river bypass restored the two pieces at (18,223) and (18,191), both on the left, and the Sphinx still in its frame. Check margin packing against the original player.

## Dakar to Bombay

* Open p27 (387,445). Catch fcf09 papillon on the move in 19fc47. The assisted drag started near (353,230) and ended in the right margin (603,305). On p12 (259,43) release it over the mirror at (183,214). Click the mirror (181,214) when the skull appears. Mouse Up reached 70d9b and 1a4f2b opened.
* MPX PiecePos names at 0x5756cea, 0x5756fd2, 0x57572b5, 0x57575d2, 0x57577ae and 0x5757a93 precede point pairs for right arm, left arm, belly, ear, head and cap. They use local top-left coordinates. For example the belly's (246,230) plus scene offset (45,30) and half of 78 by 73 gives the observed snapped center (330,296). MPL c9d19 (0xac0ca) checks both axes.
* Drag belly (168,243) to (329,289), right_harm (185,129) to (311,289), left_harm (212,401) to (371,322), head (486,229) to (328,228), ear (471,168) to (352,257) and cap (133,392) to (323,226). Move the lotus away if necessary. The bottom edge of the arm and top of the head avoid the mirrors. Check for six piecePlace messages (1300) to 12d8ec. The cap before the head gave SoundError.
* Click the mirrors at (480,321), (320,93), (162,319). MPL 11d380 (0xacd7e) increments the angle, checks it modulo 360 and sends AngleFind (1290). The assisted input stopped each series on this message. Counts depend on earlier clicks during assembly. 130de3 sent ShowShiva (1296). Select the camera and photograph 130379 at (331,270). The developed label read Shiva. Carry the print via the right margin to p12. Re-grab its center if the first drop misses and place it at (480,304).
* In a297b drag the lower left card to (270,297) and the upper one to the lower right near (387,265). MPL 9580c (0xbb429) compares only the x displacement with marge and sends inc_placed (1566). 8fdfe showed 679e2 piece01 and 68723 piece03. The center slot did not accept Cairo. Four other numbered pieces remained hidden.

## Bangkok and Borneo

From p33 (514,444) activate the camera, hover on 5161c at (491,247) and photograph Borneo. Save before moving the print. Drag it to (42,322), open Bangkok via p15 (333,43) and drag from (57,316) to (206,174). This opened 1a363d. The pointer controls 79cf0 dragonfly. Follow the active pollen on 52af9 or 4f261 and return to 4f2fe at (328,270). 1708ce sends PutPollen (983). MPX 52ac9 (0x660a763) compares the lily animation cel with 10 and sends addPollen (992) and NewPollen (993) while collecting.

On a cold load the Borneo label survived. The first drag from the Bangkok margin did not move the card and the second put it above the target. Grabbing the new center (92,91) and releasing at (204,178) opened the same scene. Compare offsets while expanding inventory cards with the original runtime.

The 3x pilot used logged positions for pointer movement only. It registered 22 addPollen messages across attempts, at most three between resets. MPL 1708ce (0x6e5556) sends 983 at 0x6e5a3b or looseGame (986) at 0x6e5c7d. The latter arms 103855 for 2000 ms. Its InitGame (990) leads through 54805 and 4f33a back to cel 1. MPX 543fd (0x660ac7d) increments cel on 992. The winning branch of 52ac9 sends 991 at 0x660a926. It never fired. Check consecutive deliveries with plant avoidance before assuming an engine defect.

## Save and return

At Marseilles use the bottom right window (618,449) then Yes (285,299) for save and again for exit. In the AC test the game wrote albert2.users.dat, albert2.sauve1, albert2.photos1.dat and two albert2.bitmap-photo1-photoN.bmp files. With only these copied to a fresh profile, choose the saved name (tested down, up, OK). Expect the attic movie before the page reopens.

Before the [restore patch](../patches/zzz-voyage-restore.patch) the globe was at the bottom and the scroll was missing. Compare MPX ID fields 0x25f2, 0x28c8, 0x2ad0 (1a14f5 pos, 19ecbe L_pos, 19e118 l_plat_pos) and scripts 1a3716 at 0x3deb, 1a2032 at 0x44ba, 1a0aee at 0x4b8c. For example 0x4177 saves x, 0x41fd through 0x4287 replaces x with y and 0x4303 selects y for the saved x. The existing Windows load correction restores the globe, leaf and margin scroll on identical save bytes. Frame 117 of the repeat showed both photographs during the page turn. The later empty frame was misleading. The clones at (184,375) and (233,266) both received Show. Then 1a11a4 gerer_mange_photo ran and 44105 sent fin_detruit (151), followed by 3e5e4 cache_image (97) and 19fc58 Hide. Test a protected, correctly labeled picture before blaming save decoding. Separately, 204c9 fin_tracking tried to read manage_page on 414eca grenier9 at the transition. The page still opened.

## Other observations

The startup warning from ba33b is independent of scroll resizing. The local at MPL 0x3d3b5 receives init_post (3), reads num_post at 0x3d475 and indexes chemin at 0x3d4ab. The failing index was 40 with only 39 paths in the shipped file. Do not synthesize a 40th path. Check the last page tab and compare the original executable. The photo-limit text visible before taking any pictures is also suspicious. At startup 6b066 posts Hide to 6c471 before the engine issues its default Show. Verify the original scene-start ordering before changing the engine globally.

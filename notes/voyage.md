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
5. **Next investigation**. Three left-side clicks at (95,235), (140,231), (177,237) all reached 1657e disc1. 63908 calcule_angle (MPL 0x997f1) and 636ed tourne_doux ran. A fresh process loaded the second save and 38b13 restaure_plat sent 1084 to all three discs. Drags starting at (285,88), (466,270) and (316,54) still hit disc1. Event 520 ran on release and no alignment was confirmed. The visible target and the logical hit area appear to differ. Inspect 628fe test_angle (0x999f3, event 520) and the ring masks. Log each ring's ink, angle, source pixel under the pointer and actual hit before changing selection. Compare rendered holes with hit masks in elements.cpp. Check if dragging, releasing or clicking advances a ring in the original. Recheck the Paris screws and carried frog alongside this. Verify the frog platform after the three rings align.

## Save and return

At Marseilles use the bottom right window (618,449) then Yes (285,299) for save and again for exit. In the AC test the game wrote albert2.users.dat, albert2.sauve1, albert2.photos1.dat and two albert2.bitmap-photo1-photoN.bmp files. With only these copied to a fresh profile, choose the saved name (tested down, up, OK). Expect the attic movie before the page reopens.

Before the [restore patch](../patches/zzz-voyage-restore.patch) the globe was at the bottom and the scroll was missing. Compare MPX ID fields 0x25f2, 0x28c8, 0x2ad0 (1a14f5 pos, 19ecbe L_pos, 19e118 l_plat_pos) and scripts 1a3716 at 0x3deb, 1a2032 at 0x44ba, 1a0aee at 0x4b8c. For example 0x4177 saves x, 0x41fd through 0x4287 replaces x with y and 0x4303 selects y for the saved x. The existing Windows load correction restores the globe, leaf and margin scroll on identical save bytes. Frame 117 of the repeat showed both photographs during the page turn. The later empty frame was misleading. The clones at (184,375) and (233,266) both received Show. Then 1a11a4 gerer_mange_photo ran and 44105 sent fin_detruit (151), followed by 3e5e4 cache_image (97) and 19fc58 Hide. Test a protected, correctly labeled picture before blaming save decoding. Separately, 204c9 fin_tracking tried to read manage_page on 414eca grenier9 at the transition. The page still opened.

## Other observations

The startup warning from ba33b is independent of scroll resizing. The local at MPL 0x3d3b5 receives init_post (3), reads num_post at 0x3d475 and indexes chemin at 0x3d4ab. The failing index was 40 with only 39 paths in the shipped file. Do not synthesize a 40th path. Check the last page tab and compare the original executable. The photo-limit text visible before taking any pictures is also suspicious. At startup 6b066 posts Hide to 6c471 before the engine issues its default Show. Verify the original scene-start ordering before changing the engine globally.

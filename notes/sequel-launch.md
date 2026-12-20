# English Windows sequel launch checks

Tested at 96a412a on the pinned source, before adding Album photography. The private auto23 player changes only GAME_NOT_IMPLEMENTED to nullptr and ADGF_UNSUPPORTED to ADGF_NO_FLAGS in the MTBOOT_ALBERT2_WIN_EN and MTBOOT_ALBERT3_WIN_EN rows, on top of the Album developer player and its input/frame probe. Neither override belongs in the Album kit. Use dummy SDL, isolated profiles, debug level 3 and the matching mtropolis:albert2 or mtropolis:albert3 target. Original installers and title players were never executed.

* Voyage uses the ISO Data executable and project, RESOURCE libraries, full root MPX and Video directory. The staged subset omitted the factory SAUVE and LISTE_PA.GES. Confirm their mapping independently.
* Island's raw image has 2352-byte sectors with ISO data at byte 16. Concatenate INSTALL.EXE and INSTALL.W02 through W09 in order. In this edition INSTALL.WSM carries a little-endian uncompressed size and offset in the eight bytes immediately before each installed source path. For the Data records add 0x1f7e1 to the offset, decompress a raw DEFLATE stream with output bounded by the stated size, and verify the following little-endian CRC32. Extract only recognized leaf names to a private Data root. This produced Ile_myst.exe (757760 bytes, MD5 of first 5000 bytes 0e513dac9d2a0d7cfcdc670cab2a9bda) and ile_myst1.MPL (22167812, 90a71952e2336bddd30d0bacd59aa510), matching the English detector. Include the five RESOURCE libraries, liste_pages, sauve, textes_labo.dat, Video directory and full ILEMYST2.MPX under the expected ile_myst2.MPX name. This is a media extraction result, not original runtime evidence.

Both reached liste_nom (73ba7). Click (312,256), type ac and click (530,268). The field looked blank in captured frames. Both advanced to patientez, dedicace, film and the grenier sequence and wrote photos1.dat and sauve1 in their respective target namespaces. Island reached Image_livre. Inspect .private/depart/runautovoy and runautoisle. Neither run proves usable inventory, correct name persistence or puzzle support.

Both reported a missing target-prefixed sauve followed by l_outil indexed reads in init (Voyage 2b02e, Island d869, both 3ece2 and 43691). Island had a factory sauve available. Compare the two factory formats with Album before extending its fallback. Both also warned about a Change Scene destination while playing film. Recheck the movie and next-page route after restoring initial state.

## Merged engine and factory data

Retested in English Windows projects voyage and ile_myst, both reporting Project Started at 1a3ad6. The private detector still enables only the two test rows. No sequel detector ships. Use the [shared startup patch](https://github.com/fpqc/uncle-albert-mtropolis/blob/b5cbcf6ba5202f145cd70303b4c7b700c470d992/patches/zzz-albert-startup.patch) after the World Broke integration patch.

| ISO or staged file | Bytes | SHA-256 prefix | Result |
| --- | ---: | --- | --- |
| Voyage /VOYAGE/DATA/LISTE_PA.GES | 2652 | fe21480521b989be | 39 paths and 39 names |
| Voyage /VOYAGE/DATA/SAUVE | 16695 | 1ee0152a5d788ac3 | 21 variables |
| Island liste_pages | 3266 | 324873cf95e3e25a | 49 paths and 50 names |
| Island sauve | 17524 | 67cb0e691f3c134d | 21 variables |

These are standalone files, with the compound type at byte 4 and static GUID at 0x14. The page compound is 1a4b64, the save compound 19fbbe. The save contains 19 ListMod records, a Case reference 1a1e2c (GUID at 0x4c) and page 19fbd1. Album has one fewer list. SaveAndRestoreModifier selects the factory save only in the absence of a named player save. Project::loadAlbumFactoryState already verifies each child and complete consumption before committing. Reuse those checks. Project::loadAlbumPageLists tries the ISO spelling only for voyage after the normal name fails.

Counterexample with the files present and the old project guard in place: the player asked for albert3.sauve and failed l_outil in d869, 3ece2 and 43691. With the new guard both traces loaded the lists at startup, then restored 21 variables at 11:59:10 after the name screen. Neither reported the earlier l_outil errors. In both cases click (312,256), type ac, click (530,268) and allow the film and attic to play. Both wrote photos1.dat and sauve1 in their own namespaces. A users.dat warning on a fresh profile and the blank-looking name field still warrant a restart test.

* Voyage reached 19ead1 (00-depart) at 12:01:51. The opening spread, lizard, bell and tabs rendered. (40,455) hit 19ed07 magneto. A drag from (224,224) to (211,441) ended on 231d7 sonnette. Check ba33b's indexed chemin read at startup and 1a10a5 zone sensible covering page clicks. These hits alone do not establish a pickup.
* Island continued from 128a6c (Image_livre) to 1a3508 (06-A-embarcadere) at 12:03:15. The map and round window rendered. Clicks at (193,297) and (421,224) and a drag ending at (409,237) hit 13f9c7 Livre_hublot. Check why this scene starts twice, why the page remains in view, and whether any hotspot should be above the book. Both films logged unresolved Change Scene targets. Island logged more near grenier9_new. Verify against original behavior before changing target resolution.

These observations use private instrumented normal-speed builds before restoring World Broke's copy-ink background. Repeat visual tests with that change. The count mismatch on Island is recorded as shipped. No padding or fabricated page entry was added.

## The dock

English Windows, Emme 2000. Use the [Island build](../memories.md#build-and-stage-mysterious-island) with the [detector](../patches/dev/island-win-en-detector.patch) and [notebook patch](https://github.com/fpqc/uncle-albert-mtropolis/blob/b5cbcf6ba5202f145cd70303b4c7b700c470d992/patches/zzzzzzzzz-island-notebook.patch). Offsets here are absolute in the installed MPL identified above or the 277412342-byte MPX (MD5 first 5000 bytes aa49de0c8337ec97045c6af57ead02a3). Scene IDs identify the runtime context. Separate stream numbers weren't established. These are ScummVM observations with a private input and frame probe, dummy devices and normal clock. No original-player comparison or audio verification yet.

* Wait for liste_nom, click (312,256), type ac and click (530,268). The text field can look blank. We saw 49 paths and 50 names, and the factory state loaded. On a new game Escape in film, grenier9_new and Image_livre shortened the introduction. Without Escape it took roughly four minutes from OK. Missing users.dat is expected before the first explicit save.
* In 1a3508, the first image with the round window is a cover. With font support alone both 55 notifications reached 1620cb before 15b221 sent End_Loop_scene (53). MPL 0x5fe0e, script 1620cb, checks nbre_clone and fin_loop_clonage before sending 51 at 0x600e0. Both notifications came too soon. Clicking the key hit 13f9c7 instead. The duplicate Scene Started events survived the fix. No page request coalescing was needed.
* With deferred clone reparenting we saw 55, 53, 55, 51. The page gets through libere_tourne (72). MPX If Messenger 144205 at 0x4807e checks visible and sends hide_cache (3081). Transition 13f1d4 at 0x48130 ends with Hide on Livre_hublot after four seconds. This reproduces the timing dependency without proving the original scheduler's rules.
* The shared notebook settings plus keyed rotation removed white rectangles around the key and robot and restored their orientation. We tested both rotation flags together. The photo path rule is inherited, still unverified here. At startup three Hide requests from 6da11, 6b066 and 6aa51 were undone by default Show. The Island skipDefaultShow exception preserves those initial hides. Verify later warnings at the photo and object limits.
* Wait for the tape and robot. After end_joystick (1850) click the red switch below the robot (273,189). This sends free_key (3156), hiding cb21. Drag the key from (356,376) to the left margin (29,222). If it is on the lower edge, move it back onto the page first. The lower edge alone did not advance the lesson. Look for a framed key, put_key_out (3099), then free_post-it (3109). Click the porthole (435,253) for open_hublot and click the green Promontory tab (201,42).
* Save via (618,449), confirm on the left (293,274). The second question is exit. On restart choose ac with down, up, OK. Escape in the attic shortened the return. A copy of the partial tutorial save reopened with the switch already collected and the robot offstage. Compare identical save bytes with and without the notebook point correction. MPX 0x2a2c and 0x2c34 hold GUIDs 19ecbe L_pos and 19e118 l_plat_pos. Without correction the key, cover and shell centers were (444,171), (257,425), (116,372). With correction they were (164,451), (439,243), (370,118). The cover fits the window again. The key can be dragged from there into the left margin.

## Promontory

13ffb, 02-A-promontoire. Restored from a separate named save here. Click the red button (501,366) and wait for init_puzzle (2348). The pelican scattered pieces on the slow trial. For human testing keep the pre-button save.

MPL script 33183 at 0xd61f9 compares both local position components against piece_place within marge on mouse_up. A successful drop sends 2354. For example MPX 0x25361c0 names the center leaf point with values (140,63) at +16. Add the board origin (152,74) and half the leaf size (73 by 119) to get a target center of (328,196). On a fresh board the following **assisted** mouse replay placed ten pieces in about eight seconds. The coordinates include grab offsets. No edits to project, save, clock or win condition.

```text
227,224 -> 328,196    center leaf
298,172 -> 330,146    nut
441,184 -> 329,338    almond
387,161 -> 371,342    small right leaf
396,288 -> 238,173    left branch
407,332 -> 284,343    small left leaf
278,288 -> 329,302    center branch
374,240 -> 253,199    big left leaf
274,353 -> 406,199    big right leaf
280,132 -> 421,172    right branch
```

At 20:43:46 af66b emitted appear_avion (2855). Takeoff (2856), end_decoll (2857) and movie_avion (2858) followed. The flight movie rendered. Two unresolved references, 904b1 v_vecteur and 8d22c distance (MPX 0x253ca81 and 0x253ca91), and a conversion warning after ea0de init_v_pos_end (0x2533e17) remain. Compare the pelican trajectory and board entry against an original run before changing bindings. Neither prevented this win.

The event that confirmed success came after the flight. Movie 7be1e reached At Last Cell at 20:44:51, then 23864 sent win_game2 (3060), de99 sent enigme_acheve (307) and 1a0874 (02-C-ilot_maudit) started at 20:44:54. Three shells, the numbered center and a moving scorpion appeared. The first Exit click during narration closed the tape. A second click once it had stopped brought up Save. The named save was written at 20:45:36. A fresh process reopened the same scene with the key still in its left frame, the shells in place and the scorpion moving.

## Four shells and a scorpion

English Windows Island, same two segments and normal clock as [the dock](#the-dock), build a4e180e89460 with private mouse and frame logging. This is an **assisted** route. The scripts and live coordinates guided mouse input. No state injection. Start from After flight, 1a0874. The left paper at (108,174) shows four sockets. The token at (468,354) obscures one. Move it to the right margin.

* Bay (260,43), scene 1a5257, has the fourth shell at (517,107). Pack it into the right margin. The Volcano tab (495,440), scene 1a1b3a, has an ant 758d7. Catch it in the left margin. The factory sauve has 47 object entries, path list at ListMod 0xd3 and page list 0x190d. Zero-based entries 35 through 37 are shells on page 11, 40 is a shell on 12, and 4 is the ant on 40.
* Return by (230,41). Drop the ant near (397,268). The scorpion refuses dragging (772). MPL 55832 at 0xbf1391 instead checks the incoming object's type and drag state, sends 375 toward the animal and 2218 at 0xbf197c. At 21:03:47 this triggered 99149, show_button (2673), making 16bf9 clickable. An early press alone did nothing.
* Put shells on A (175,138), B (174,353), C (468,353), D (467,135). MPL 6c021 at 0xc38aa checks the centers. We installed three before leaving, then the fourth. The sockets persisted but shell rotations reset on returning from Volcano. Finish rotations in one visit.
* MPX angle_win names at 0x3094ada, 0x3095183, 0x3095895, 0x3095fa7 precede little-endian 285, 305, 330, 350 respectively at +14. MPL 680c7 at 0xc4ae8 adds marge (10) on a short click. Listen for a change in sound (message 2229 instead of 2230, audio itself unverified). From reset orientations, 28, 30, 33 and 35 clicks at centers (179,139), (178,354), (472,354), (471,136) worked. Repeated clicks past a full turn gave matching artwork without a lock on C. A small rotational drag and another click recovered. Compare raw versus normalized angles in the original before changing Rotator.
* 2216 prompts each blocked shell to send 2217. MPX 125fe at 0x3096ff8 counts four, then sends 2379 at 0x30972a2. At 21:04:31 the lights started. Click (328,246) with the scorpion away. Button_Up 1e25a sent 2380 at 21:04:40. 82be8 cloned 41379 at 21:04:43. Drag the fragment (331,244) to the left margin and save. It survived a cold restart despite an invalid destination warning after 3eabc on Parent Changed. Check this on final assembly.

## Bay and the dive

Starting at First stele fragment, visit 1a0de2 (tab at 97,39). Collect a415 camera. A shot at the moving de52 colibri (463,235 on this run) developed a labeled hummingbird print. Dragging photo1 to the top right was tested, puzzle credit was not established. Take the brown pebble near (205,392) into the margin.

Return to Bay, 1a5257. The hint calls for a hard blunt object. The brass pot failed. Dropping the pebble on (250,305) caused 34810 answer_collision (MPX 0x33fc60d) to send move_accroche (2616) to 920f4. The script checks object names including galet. Pack the pebble and take the pot near (260,150) too. Click the grille near (176,309), then the revealed cockpit. In 1a4f2b the notes at (414,215) and (505,300) mention honey and a position in the cabin notebook. The notebook clue remains to be followed.

After narration, place the pot close to the left porthole. Click the three shutters near (150,138), (320,130), (475,140). They can close again. One wasp left at 21:12:38. Moving the pot back to the margin and reopening all three cleared the other two at 21:13:21 and 21:13:22. Look for 1754eb one_guepe_out (2569) and the chart. All three a9743 were hidden. The pot alone did not clear them.

**Assisted navigation** used chart coordinates from the probe. North from 94c19 (167,363) hit the coast and reset. On a fresh chart drag the wooden handle near (272,309) to (226,343) for 30 degrees. MPX 940cc at 0x37a6ffa uses 270 minus heading and magnitude 2. We stopped on 1d66d (134,295) at 340 m. Click the rim at (318,334) to continue on the same heading. At 490 m the indicator hit 91bdd (118,265). Press the red button (536,404). At 21:16:07 8f60c sent 2539. The success movie 1a5cc7 led to a297b at 21:17:13.

## Wreck and cinema

English Windows Island, same media and player as above. The Wreck save is before the deal. Click 1ba5a6 at (504,255) on a297b. The deal generated a mixer slot warning. There are twelve piles in three rows, 32 cards. Putting the queen on the king failed (2454). The original notes identified the king as hidden after placing it on the queen. A [fresh deal](fresh-notebooks.md#mysterious-island--20-december) showed the target being hidden and the dragged higher card remaining. MPL 33cff test_under_card at 0xda2f8 checks overlap, exposed target (cel 2), color and rank. Play a higher card onto a lower card of the same suit. Ranks can be skipped. Click each newly uncovered back to turn it over.

**Assisted deal**. I used the object names of hidden cards and the stagger within each stack to plan a sequence by depth-first search. The game handled all drags and flips. For this deal only, number the piles 0 to 11 in reading order from (126,124) with steps (90,120). The accepted moves were

```
3>0 2>11 4>3 6>2 7>8 0>7 9>0 1>3 8>9 8>6 0>11 1>0 1>7 9>6
3>4 10>3 2>10 0>2 11>2 11>3 4>3 5>4 7>5 7>4 5>10 2>5 6>4 3>6
```

MPX f1f30 at 0x45c8e26 checks nb_card_hidden against 28 (0x45c8f60). At 21:23:37 33cff sent hide_card (2393) to ed20e and f1f30 sent end_reussite (2396). Four aces remained. At 21:23:40 13bd5 enabled 7fb36 (2315). Click the green jewel (505,377) and drag 11ecd into the margin (597,369). Another invalid destination warning did not prevent collection. Try the cinema door 2827a at (484,143) twice.

In 19e66c, after narration, drop reel 3 from the scorpion page at (354,352). It starts automatically. At 21:26:35 54a2d sent 335 to bbb3a film3.mov. It projected on the curtain until 21:27:46. Cinema save reloaded cold in it12 with 41379 at (14,123), 11ecd at (597,369) and reel 3 on the machine. Remove that reel and drop reel 1 from (440,344) in its place. Clicking b70ea film1.mov with the camera selected stopped playback via 55806. The man on screen is a false lead for Skull Point.

## Gus and Bernie

Skull Point 1a0de2, MPX clue 0xd9db25. Get the camera here first. These are timed tests with probe-assisted targeting. The camera button is (205,458). Wait for a print at (331,215), then drag to (606,148), click (96,40), wait about five seconds, drag the protruding edge (612,148) to the indicated drop point. Start the return trip promptly. The image changes size during the drag and the print center can end up about 36 pixels left and 83 above the pointer. Aim for the center of the frame after scaling.

* Forest (395,440), 19e81e. The animal painted on the branch produced an unlabeled shot. The save identified the page itself. MPL trad_nom b18b at 0x1215a6 has Gus at 0x1215cb and is referenced next to singe in MPX at 0xbb2d8b0 and 0xc908fdc. On first visit wait for the key animation. The monkey ran to (6483,-6221) during repeated play_run_key. Leaving and returning recovered. Compare with original before treating this as normal.
* Click 81970 (299,266), wait for a peanut, drag to (413,307), arm camera and keep pointer away. After 2766 collision_food and 2769 play_take_peanut, click 94e3c (373,284 on our run). Return the labeled Gus print and release near (223,422). At 21:39:46 244a8 sent 148 to both 1a2424 and 7707a. A previous attempt missed the slot and 500f6 sent detruit_photo (149) after fade_photo4. Look for mange_photo messages if a print disappears.
* Beach (405,43), 1a546d. MPX hint 0x5fb4f3a. Offer the brown shell from the margin by dropping it away from the moving radio. Bernie abandons the radio. Move the radio to make him switch again. For another try, move the vacated shell. Watch 2445 change_coquille then 2438 and 59b5b playing walk_naked (2433). Click 4a822 **between** shells before 2439. At 21:40:14 a shot at (473,99) worked after moving the radio to (123,142). Return and drop near (502,228).
* MPX 56d7e photo_placee at 0xd9c26a handles 147. It checks nom against nom_photo (bernard), excludes mangee and checks poids equals 1. At 21:40:29 it sent 148 to both the print and 68ce8, then 188. The page turned at 21:40:30, even though the earlier Gus print was no longer visible. Check the resulting scene as well as the artwork.

## Devil's Passage

19e177, 01-B-passage_du_diable. Wait for narration before saving. The Devils Passage save cold-loaded here in it13, establishing that the photo gate stayed open. Individual print visibility on revisiting Skull Point remains untested.

Drag rubble from 50826 (105,174) to (318,159), (332,230), (323,335). These underwater targets came from the probe. MPX 163f76 at 0x11f7dce answers 2282 with 2281. To place a board drag from stock to its first support, release, then move toward the destination and click on the tip. Check that 413f2 sends 2276 in both directions. MPX 164d17 at 0x11f1dce inserts into next_stones.

| Link | Stock | Release | Click |
| --- | --- | --- | --- |
| Start to 02 | 390,90 | 257,110 | 318,159 |
| 02 to 06 | 415,105 | 318,159 | 332,230 |
| 06 to 10 | 482,109 | 335,244 | 325,319 |
| 10 to end | 390,90 | 325,337 | 382,379 |

The short stock can be reused. A medium board overshot the final stone. Clicking the crab during construction did not start the crossing. The last short link at 21:45:38 did. At 21:45:45 25be4 sent win_game2 (3060). The game loaded 15ff02 at 21:45:47.

## Secret cache

15ff02, 01-C-cache_secrete. Save after narration and before touching the skull. Read 56f39 (140,288). Fire is the key. Click the skull (310,273) to open the shutters briefly. Take the flame from 3fac1 (305,105). Look for 1a0d51 following the cursor. A stationary flame over the door did not stop the snakes.

* MPX 8b425 many_snakes_out at 0x1834199 reads list_in_fosse. 8b449 at 0x18344bd sends 2320. MPL 15a9cc at 0xce341 chooses a hole and sends 2336. In this run one snake left roughly every six seconds. The eleven 50 by 50 snake objects include three cobras, five red and three yellow snakes.
* To tell direction, follow 375 va_vers for each snake. MPL 152e27 and 1544cb are outbound. 15a8b9 time_out_hole (0xd043b) and 1553f1 (0xd0b80) are inbound. Move the flame over the incoming animation, then move off it. 4226c sends mouse_over_anim (2136). 154c92 (MPL GUID at 0xd17d9) checks push and the fire cursor, sends 2343, and 155cf6 (0xd1ad4) reverses direction. Check that its 375 targets 156930 (hole), not 159c44 (pit).
* Returning snakes send 2323. MPX 8ceb9 at 0x18346da puts them back on the list and 8ca92 disables jewel collection (2316). Count outbound 2336 minus inbound 2323. Watch for 2315 and 407be at (304,258).

**Assisted attempt, unresolved.** With fire active, sample centers every 0.15 s, move the cursor onto each incoming animation for about 0.16 s and park at (315,265) when idle. At 21:52:56 the message balance reached nine outside. Two returned at 21:52:58 and 21:53:06. Shorter cursor visits frequently missed 2136. Compare the opaque animation pixels with the logical center and try targeting just as 15a8b9 begins. Check the fire tool periodically as it disappears. Preserve a fresh pre-skull save for a human timing comparison.

## Eleven snakes and the blue jewel

English Windows Island. Cold launch of the Secret cache save in it14. Same diagnostic build and media as above. Assisted at normal speed using only mouse input during the puzzle. No forced random seed, state writes or injected messages.

Count **distinct snakes** from the start of the scene. Insert the destination GUID on 2336, remove it on 2342 (the snake going in, just before 2323). At 22:04:39 the set reached eleven. The next return was at 22:04:43. No 2315. Reading MPX clarified why. The open_door conditional messenger 8d68e (event at 0x1834d5f) checks parent.list_in_fosse.count. The opening itself tests the list.

1. Click the skull once to start. Take fire at (305,105) and refresh it when 1a0d51 disappears. Target snakes emerging from the corners on 2341 or 2134. Stop targeting on 2343, 2336 or 2342. Sample visible centers after about 108 ms, move to each for about 116 ms, leave the animation every third pass. Check 4226c then 154c92. A pointer move alone does not prove a reversal.
2. At 22:08:11 fire reversed 400e2 and 41526. At 22:08:16 3ea42 made eleven outside. Immediately click 8e970 at (310,273). This time 8d68e sent 2315 and 3da44 enabled 47bee.
3. Click 407be at (304,258) as soon as it appears. MPX 47bee at 0x1832f17 sent 225 and 2550 at 22:08:17. 11ecd received Clone. Drag the blue jewel from (309,269) to (25,176). It stayed available after the door shut.
4. Save through the exit prompt. A fresh process (it15) restored 41379 at (14,123), both 11ecd instances at (597,369) and (20,167), and hidden 407be. The Blue jewel checkpoint starts here.

## Termite collision loop

English Windows Island, same segments as [the dock](#the-dock). From Blue jewel go back to 1a0874 (230,41). Take 758d7 off the scorpion near (548,187) and put it in the margin at (32,283). Open 1a204a (359,42). The clues in MPX at 0x4f93ea9 and 0x4f94486 suggest confining the termites to one hole. Move the round object from (438,221) to (535,402), then drop the ant at (184,140).

In it14, MPX 4bdda at 0x4f98949 received 2204 and started the game via 2205/2206. Rendering stopped at frame 538. The last 2.5 MB of log had 174 posts of 2148 and no frames. MPL collision messenger 95e0f at 0xae2db has flags 0xdf500000 at 0xae2fd. The mode mask 0x01c00000 gives first contact (0x01400000). Its three events are 900/190, 900/183 and 900/2142. 57b4c answered 2143. 46c6b sent 2148, then 42422 stopped and restarted motion (183, 535, 190, 375).

Runtime::removeCollider discards activeElements. CollisionDetectionMessengerModifier::enableTask immediately calls checkCollisions(this) on the new registration. That recreates the first contact before the reaction can move either insect. The [candidate fix](https://github.com/fpqc/uncle-albert-mtropolis/blob/b5cbcf6ba5202f145cd70303b4c7b700c470d992/patches/zzzzzzzzzz-collision-rearm.patch) remembers first-contact recipients by weak reference for the current play time on each detector. A clone starts with an empty list. It leaves while-in-contact, exit and same-event enable/disable queries alone. This is an engine hypothesis. Compare an original player project where a contact handler rearms itself. Separately test leaving and re-entering within the same clock tick, where the guard could suppress a real second contact.

Replay in it16 with the guard, including pickup of the ant at the same coordinates. During narration the objects did not move. Wait for it to finish. With the same two drops the log showed 24 posts of 2148 by 22:20:21 and continued frame updates past 22:24. Two ants overlapped at (523,392) until individually dragged apart. One wandered to (419,23). Five termites were mobile. The freeze no longer blocked navigation.

**Unsolved.** MPL fefef at 0xa1ef0 steers a termite away from the mouse on 2136. 7a4fe at 0xa7ba4 counts entrants and compares with the parent value (5 at MPX 0x4f98821 + 18). Watch for 3077 then 3078 when the correct hole is covered. In the trial, 95a70 entered at 22:20:39 and left at 22:20:54. Test herding with all three ants, keeping the stone near the entrance. 7854d at 0xa8659 counts three ants for 1478. Use Termite mound to start before placing the ant.

## Tower and observatory

The following is an alternate route from the still unsolved termite page. The banana was packed by dragging from (201,409) into the right margin. At 1a2cb5 (513,41), the notes mention a southwest wind and hummingbirds. Return to Skull Point (96,40), catch de52 (624,330 here), and take it in the margin to the tower. Camera not needed.

MPX turn_fleche 1a8a6d at 0x8182b09 handles 2461. The vector uses the bird's position relative to (193,242), with y inverted. Its magnitude must be between 50 and 150. The heading also matters. v_angle_win and v_step (names at 0x8181fd6 and 0x81820b3) are 135 and 4. Aiming at the southwest corner alone failed. With the arrow near north, releasing the bird near (132,333) drove the arrow northwest. Moving the bird to (278,310) then drove it through southwest. At 22:27:57 the script sent 2458 to 1a8ca8. After 1758 click (459,257).

1a2135, 07-B-observatoire. The clue names the Cyclops. ef034 longue_vue was hidden. The manage_longue_vue records near MPX 0x86a20c1 check a dropped object. Look for the telescope in the cabin (inference from show_lvue 61dd9 at 0xacdddeb next to the parchment and spider). Once mounted check ed15b against the porthole (efe96 at 0x86a1ac7).

## Canoe and river

English Windows Island, same media. Assisted mouse route in it16. Open 08-A-pirogue 1a011f (335,441). Read the nine no_carnet fields starting at MPX 0x961ace9 with stride 0x409. In row order the values are 3 2 7 / 4 8 5 / 9 1 6. Use columns 175,322,471 and rows 146,245,344.

Click the camera (205,458), photograph the notebook (468,337), wait 4.2 seconds and drag the print from (332,215). The first attempt at top left sent 147 alone. Bottom middle gave 148. MPL 5563e photo_placee at 0xebca5 checks the notebook identity, weight and placement. Click the notebook between shots. MPL 8285f3 at 0xda2613 sends 2645 if the position didn't change. 447ca at 0xda27d3 changes the cel and poids.

Drop the nine successive prints in **8 2 1 4 6 9 3 5 7** (numbering from one). After five move the pineapple from (200,352) to (36,292), then the notebook from (461,350) to (147,348). Shoot pages six through eight at (154,335), then move it back to (462,344) for nine. Last acceptance at 22:33:40 (87d440). The game opened 08-B-riviere_a 1a196d six seconds later. River checkpoint saved before collecting the passenger.

Get de604 from Volcano 1a1b3a (495,440). Catch the moving ladybug by dragging it into the margin (596,293). Return at (350,440). Drop it from the margin frame (587,279) at (145,285). MPL fb920 at 0xe7275 accepts several insects. f906c at 0xe7b50 sent 2941 to a0d47 at 22:38:05. Try a heavier insect for 2942. The ladybug travelled right automatically and reached 08-B-riviere_b f8209 at 22:38:25, where aada6 received 2941. A save during travel overlapped the crossing. The step_cross timers continued between screen changes. it16 loaded C at 22:39:01, D at 22:39:40 and 08-C-cabane at 22:40:10. No steering needed. The Ladybug checkpoint holds the mid-trip save. Cold launch it17 started on A with de604 flying loose. Catch and drop it again on the seat. This reproduced B, C, D and arrival at the cabin at 22:43:03. Neither attempt required editing the save or controlling the RNG.

## Cabin

1a3e32. Collect the star fruit at (487,255). Avoid overlapping the pineapple in the margin. Click the crumpled paper (163,134) and let it unfold to read a secret phrase. A click on the notebook (348,342) revealed a beach illustration. Clicking the microphone alone did not open the chest. Cabin checkpoint saved after reading the paper, before turning the notebook page. Cold launch it18 restored the cabin, parrot, first fragment and both jewels. The star fruit was back on the page.

MPX 55363 at 0xacda6c3 handles recorder close 3135 and can send 3055. Look for 2930 (16953c, spider), 2933 (668ec, parchment) and 2934 (61dd9, telescope). The trigger sequence still needs testing.

## Recording the parrot

English Windows Island, same segments as [the dock](#the-dock). it19 started from a copy of it16/saves in i7island. Assisted, normal clock, game mouse input only. The [French player discussion](https://www.jeuxvideo.com/forums/1-2718-8917348-1-0-1-0-0.htm) suggests assembling separate lines. The shipped English scripts give a precise test.

* Leave Help off. The bottom left magneto plays Uncle Albert's advice. The portable recorder is 23503 radio from Beach (405,43). Move fcac7 from (530,100) to (260,292). When Bernie changes shells, drag the green radio to the right margin. Go to Cabin (379,443). The frame looked empty, but 23503 was at (578,268) and its animation at (675,347). Drag from the frame's center onto the page. Here the red and green controls were (256,216) and (278,216).
* Click Record then the perched parrot (431,179). MPL 20e2a at 0x125b2b picks a message, including special cases for 13, 14, 15 and 19. Watch its 222 destination. 2897 announces the line. 1ba3c at 0x1264ab sends 2898 at the end. 3815f at 0xeade65 inserts the completed take into record_list if still recording. Stop early to reject. Rapid parrot clicks during a line did not reliably pick another.
* Red again can overwrite a clip. 12cbb0 at 0xeacfc5 truncates to ind_current minus one when the index is positive. My first attempt at 13,14,15 left only 15 after older material. Green plays via 38756 at 0xeaea84. Check the actual sequence of destinations. 348c4 at 0xeaee68 checks current, previous and two back against 15,14,13 before sending 2885.

* To clear older material I started playback and stopped during clip one. Start Record before each click on the bird. Stop Record during the unwanted lines and after the desired ones. Once you have a good take, play the whole tape to the end after **each** attempt to reset the index. This kept 13 through multiple misses, then 13 and 14, then all three. At 23:16:48 the game sent good_sentence to 1a3e32. 7502b consumed it, the chest opened and the spider appeared via 2930.

Click (212,351) on the exposed telescope, to the right of the scroll. 2934 made 2933c available at (204,316). Drag into the right margin. Here the 13 by 52 object was at (587,248) inside another apparently empty frame. Use (534,40) for the observatory.

## Tracking the telescope

English Windows Island 07-B-observatoire 1a2135. Release the telescope at the center of the mount (202,243). From the card the first drop left its center at (211,284) so I dragged it a second time. 13eb6f sent 3091 at 23:18:47, then 2850 showed ef034 and 2573 started ece19. The shutter reached its last cel but the opening still looked boarded up. Check visibility separately from motion.

Before the change, dragging from (201,161) via (217,161) to (235,168) sent 2848, two mouse tracking events and 2849. ed3fb at MPX 0x86a2c27 kept sending angle 90 to f075e, with ed15b fixed at (340,331). The Tracker name at MPX 0x86a1fd5 belongs to ebf5b. The tagged events are (900,2848) and (900,2849), the label targets 13b5e4 in group 6. Rotator and Tracker sit directly on ef034. The old code required mouse down/up and a modifier parent. The [patch](https://github.com/fpqc/uncle-albert-mtropolis/blob/b5cbcf6ba5202f145cd70303b4c7b700c470d992/patches/zzzzzzzzzzz-tracker-events.patch) matches the configured author messages and looks for siblings on the element too. It keeps the existing mouse case and clears transient tracking on clone.

Cold launch it20 from it19/saves in i8island. At 23:23:45 ebf5b accepted the messages. The same drag rotated the sprite, changed the adjusted angle to 156.251 and moved the eye to x583. At 23:24:24 I got the eye to x450 but the click went to f0090 cache2. The whole opening showed wood.

## Two background strips

The GUIDs at MPX 0x86a1201 and 0x86a132a (ec096 cache1 and f0090 cache2) use the same image 0x22a7 on layers 120 and 121. Both rect1 fields cover (0,0)-(640,480). The second rectangles are (0,271)-(393,407) and (514,247)-(640,432). They leave an opening over ed15b on layer 119. The GUID at 0x86a1453 is the animated shutter ece19 on layer 122. Its two rectangles match.

[Image clipping](https://github.com/fpqc/uncle-albert-mtropolis/blob/b5cbcf6ba5202f145cd70303b4c7b700c470d992/patches/zzzzzzzzzzzz-image-clip.patch) uses a proper contained rect2 for local draw and click limits in ImageElement. Keep rect1 as the origin and script geometry. For evidence, scan for the Windows image header 02 00 01 00 00 00 followed by size 56 + name length, GUID, name length and flags. Compare the eight signed shorts at +24. Among named matches, 0/26 in MPL and 13/189 in MPX differ, including river masks and small animal images. Check resized and rotated images against an original player before extending this interpretation. The current clip is local in element pixels and does not change the separate rotated blit path.

On i9island, it21 restored the same Observatory save. Drag from (201,161) via (225,166) to (273,202). The view now shows the island. Click (450,331). At 23:28:31 efe96 sent 1478 and the game loaded 07-C-falaises two seconds later. This verifies rotation, panorama and hit testing together. Separately it22 cold-loaded the Ladybug save, took the insect back onto the boat and reached the cabin at 23:30:57 through B, C and D. No steering needed.

## Cliffs and the second fragment

English Windows Island, it21. 07-C-falaises 1a2af6. Save before starting for human timing tests. Click the robot 426cc at (378,385) and steer with the mouse. Clicking the destination first did nothing. Watch 4153e send 2654 and 3f2c7 send 1434 to 44878. Use the robot center minus the map center to measure progress. A route near the right bank reached (577,105) and fell. Wait for 1068 after a reset.

The successful assisted run used mouse moves every ~0.3 seconds, sampling positions from the diagnostic player. I planned an eight-direction path on an eight-pixel grid with 27 pixels of clearance around the wall, water, hole and water_hole rectangles. Aim six grid steps ahead and adjust for the map scrolling. Approximate map-relative route from (25,684) up to (24,240), then (0,128), (-8,16), (88,-96), (168,-208), (168,-320), (192,-416), (304,-512), (352,-624), (464,-632), (576,-632) toward 3f97a at (641,-620). No teleport or state edit.

At 23:36:18 3fc6b played take_stele and three seconds later 40f5b sent 2666. A second visible 41379 appeared at (529,119). Drag to the right margin (603,142). **Second stele fragment** is the post-pickup save. Cold process it23 reloaded it at the base of the cliffs with two 41379s at (14,123) and (591,119), plus both jewels.

## Forest leads

From the second fragment choose (396,441), 09-A-foret 19e81e. Click the two paper balls at (464,229) and (301,349). One mentions a recipe and the other hints at opening a door. MPX 595d5 at 0xbb2b5b7 tests the cursor object's explosif attribute on mouse down before sending 2880. Check 465d6 at 0xbb2bbfa and 3060. No successful opening yet.

The zone GUID fields at MPX 0xbb2953e, 0xbb298ee and 0xbb29c96 identify 6b6ac (175,149), 6ac28 (467,145) and 65d4a (449,361). Their nom_photo targets are dynaste, gerboise and tarentule respectively. The Bay's check_position_dynaste is not evidence of a live beetle there. The saved object's l_page entry at index 42 in this save was 39, position (202,365). Confirm where that is before chasing it. The cabin spider is named araignee. Verify photo labels before assuming a match.

## Volcano and laboratory

English Windows Island i9island, it24 and it25 from the Second stele fragment save. No engine or data edits. To make room on the second run I left the spare container, reel and pineapple on Tower (513,41). Empty looking cards can still be dragged from their centers. If the margin is full, a rejected drop can leave an object at the edge of the page. In it24 the passion fruit at (575,300) became unreachable behind f0090 after a page change. Avoid moving it without free space.

Get thermometer 7f443 from Bay (260,41) at (343,282). Take it in the margin to Volcano (494,440). Drop it centrally. MPX 74109 at 0xd8fb38b collects four contributions. MPL 7e0b5 at 0x10c9619 compares raw readings to 39 and 25, while the English note at MPX 0xd8fac10 gives 99 and 85 degrees Fahrenheit. Adjust one end button at a time on the four gauges, waiting for each movement to finish. The display and ambient temperature can change. Stop when 3114 carries the required number. Wait at least 1.2 s for 5966f to send 3113 and check 2234 good_temp_found. An immediate extra click can cost a match. Both 2 (right) and 1 (left) were confirmed in it24. Only 2 needed for the laboratory. Click (450,236) once open. Wait for the narration in 19ea29.

The game's own guide textes_labo.dat mentions dipping ingredients. MPX d37ae at 0xe9d1c8c checks carambole, passion, hibiscus on 1591. cdfa4 at 0xe9d1346 tests the list on 1590. The left porthole leads to a separate computer puzzle.

## Grate and clearing

The portable items in the second-fragment profile include a passion fruit in the Observatory (240,123), star fruit in Cabin (511,303) and hibiscus on Forest (505,318). Carry these three in the margin. Laboratory is at (531,441) after the right porthole. In it25 click (485,387) to reveal the cauldron. Drag each from its card to (491,125), waiting for the bubbling to finish before the next. I used star fruit, passion fruit then hibiscus. 22544 sent 1591 three times. Click (487,388) and (459,338). cfb72 sent 1586 at 00:11:24 and six seconds later d074a sent 1590. cdfa4 sent 1579 and d1eb2 played the ocre range. Take the middle pipette (150,147). Wait for it to settle in the toolbar. Click the Forest tab (394,436), then the pipette (161,459) and grate (151,359). At 00:12:53 595d5 sent 2880. Open grate checkpoint saved before clicking the hole at (152,350) to enter Clearing 1a3a56.

In the separate it24 run I got a beetle picture another way. On Tall grass 1a0720 at (455,442), hover then click (175,103), (300,373) and (482,276) to bring out the three crickets. This opens 19e2d4 with three sockets. Shoot the wandering 902e6 when on the page. I got it at (401,155). Carry the print via the margin to Forest. 148 at 00:06:59 confirmed the placement. That run was not the source of the Open grate save.

## Three forest photographs

English Windows Island, i9island, it25. In 19e81e click the hole for 3060 and Clearing 1a3a56. Use camera (205,458), move onto the page and wait. There are long gaps between appearances. For this assisted test I sampled live coordinates every 105-155 ms and clicked a moving center within x93-535 and y81-405. Wait about 4.5 seconds for the print, then drag it from near (332,217) to a free margin.

| Subject | Clearing object and shot | Margin drop | Drag on Forest (396,441) | Receiver |
| --- | --- | --- | --- | --- |
| Hercules beetle | f8f4c (347,327) | (600,282) | (598,281) to (132,155) | 6b6ac |
| Jerboa | f90c3 (345,392) | (20,300) | (52,302) to (457,145) | 6ac28 |
| Tarantula | f9f65 (260,400) | (601,76) | (602,72) to (409,343) | 65d4a |

These are examples from one run. Correct for the grabbed part of the print. The tarantula print included parts of earlier prints. Check the original player for capture layering. MPL 244a8 at 0x66e9f sent 148 to the three targets at 00:17:54, 56 and 57. MPX a0ae at 0xbb28bdb sent 1564. The book turned to Treetop house 19fc47 (436,439).

## Three jewels

English Windows Island it25 continued. After the page turn wait for speech. Drag the banana from (595,85) to (264,165) then move the pointer away. At 00:19:43 food_taken 2752 and play_take_banana2 2754, then 2757. MPL 60aaf at 0xf9991 adds two for a banana. Stage 3 enabled at 00:19:55.

On Tall grass (457,441) take the banana near (234,383) to the right margin. The cricket positions vary. In this run hover for about 0.63 s before clicking each of 71924 (179,362), 711b2 (262,300) and 6d5f4 (462,182). On 19e2d4 fit the first piece from (14,123) into 428fd (348,162) and the other from (592,119) into 488f2 (362,331). Only 43720 (226,247) remained empty on returning via (475,445).

Back in 19fc47 the center of the banana at (599,177) missed. Drag from solid fruit (608,183) to (261,186). Wait for 10433e manage_stade4 at 00:26:22. Save through exit, yes, then no. Verify the timestamp on sauve1. An earlier attempt during the transition left the previous save intact. The Treetop house checkpoint is after feeding. Cold it27 reopened the tree but enabled stage 1 again. Forest had blank frames and the tree tab still worked. Check the original for intended persistence. Do the feeding and rewards together until verified.

MPL d53ad at 0x103de5 checks v_enough_grat after stand_up at 0x1057d3. Hover on the moving monkey for about a second then move away. Watch for laugh_on_back, stand_up, take_drum and a run offscreen. Allow about 20 seconds per reward. Clicking instead produced unhappy_drum. In this trial I dragged the blue jewel across the monkey and returned it to the margin. Test plain hover for the first reward too.

* 00:27:20 shell (2793), 1e368 near (381,437). Left it there.
* 00:28:18 key (3067), 433e4. Drag (321,420) to (23,303).
* 00:29:16 yellow jewel (2550), d8cfc sent 47 to 11ecd. Drag (175,339) to (601,165).

Three jewels saved at 00:29:46. New process it28 showed all three 11ecd at (597,369), (13,157), (599,141), with two 433e4 at (30,222) and (23,295).

## Sealing the mound

English Windows Island it25 from Three jewels. Visit 1a204a (359,42) with all three ants already loose. Keep the stone off hole1 until the five are inside. In the first trial I pushed the stone from (393,261) to (141,107) much too early. 3075 back_galet is evidence of an insect bouncing off it.

For assisted steering I sampled the moving, visible 86 by 86 animations 98175, 929e8, 96596, 9654c and 965bd. Each has a 25 by 25 parent that can intercept the mouse. Aiming 6 or 9 pixels from center rarely triggered 527ec. Instead move to the point 18 pixels from center on the line **away** from (111,79), cycling through the visible insects. Sample and move about every 90 ms. 2136 then reaches fefef. No writes to game state. At 00:33:02 7a4fe sent 3077 for the fifth entrant. Covering the hole nine seconds later missed one. I moved the stone to (230,175) and on the next 3077 at 00:33:28 immediately dragged it onto (117,87).

48a84 sent 3078 to 986ba, 7d651 sent 2145 and timer 7a6bb sent 2147 one second later. At 00:33:30 78623 sent 2132. The three 758d7s stayed still, two above the book. Drag each into the **other** hole at (540,405). Here their starts were (419,23), (459,23), (549,133). Three 2207s, then 7854d sent 1478 with hole2 at 00:34:17. Gallery A 1a363d loaded two seconds later. Recheck timing and ant movement in the original.

## Gallery A

Saved at 00:34:55. Three ants and three balls. The apparent targets are (121,153), (152,187) and (120,220). Dragging a ball directly did nothing. Dragging 99a8e to a hole invoked MPL 9a050 at 0xb2091 but did not fill it. Watch 6de6f sending 2154 to a ball, 8f0b at 0xba39d returning 2157, 2158 and 2159, and 9adf6 at 0xb1222 stopping movement. Balls moved in 32 pixel steps. Track 96f4a, 993db and 97584. Compare dropping an ant one square behind a ball with dropping it onto the ball. The Gallery A tester save is separate from Three jewels. New process it29 opened 04-B-galeries_a with balls back at the start.

One success in it25. After repositioning the ants, the first ball went left along y180 from x367 through x207 to x143. At 00:39:14 MPL 3cda0 at 0xaf3cf sent 2168 to 96f4a and 2169 stone_in_hole to 9836c. 99571 became visible. Ants also move and push autonomously, so the exact input responsible is uncertain. 993db and 97584 reached (527,372) and (367,372). Dropping an ant just beyond the bottom and right borders did not dislodge them. Restart before they reach the edges and inspect the grid returned by 8f0b.

## Through Gallery A

English Windows Island, diagnostic it30 then it31, from Gallery A. Read MPX init_lists_game 9bcb7 at 0x5423c14. There are 154 numeric literals for 14 columns by 11 rows. Count from zero at the upper left for the directions below. The project uses one-based indices. Reconstruct the walkable cells locally from the numbers, with 1 a wall, 2 a hole and 3 a ball. MPL 8f0b calculates current and proposed cell indices. 35196 at 0xae51d takes the ant's myDir on 2154. 3b30f at 0xae843 tests the space ahead. It is possible to push a ball into an unrecoverable corner.

The ordinary player trial lost control of the bottom ball. For **assisted** validation I used a separate diagnostic executable. A private input selected a repeating series of axis-biased results for the four-way random choice at 6b609, step_random_move at MPL 0xb388a. The driver sampled live centers, chose an ant already moving the right way and dragged it to the adjacent square behind a ball. Pull it away after the ball begins to move. Keep spare ants on the top row. No direct writes to positions, inventory or progress. No gallery assistance in the published patches or playtest. Human difficulty remains unverified.

Grid centers near (111 + 32x, 84 + 32y). Directions are ball steps, including the last step into the hole.

| Ball | Start | Route | Confirmed 2169 |
| --- | --- | --- | --- |
| 96f4a | (11,4) | L2 U1 L7 U1 L2 | 01:05:02 |
| 993db | (11,6) | L2 U3 L7 D1 L2 | 01:06:11 |
| 97584 | (9,8) | U5 L8 | 01:07:46 |

2170 opened 9d016. Drop each ant near (527,116). 2178 reached MPL c6b7 at 0xbc631 three times. At 01:08:36 it sent 1478. This path led straight to **C** at 01:08:38. B has its own grid (MPX 0x56f1042). Test the opposite termite entrance before counting it as required.

## Gallery C

English Windows Island, it31. New scene a5baf. MPX a581b at 0x59c25e4 defines another 14 by 11 grid. Centers near (103 + 32x, 86 + 32y). Gallery C saved at 01:09:08 and verified on restart in it32. This save is useful for retrying D too. Twice accepting save during D left the older sauve1 timestamp. Check the save prompt while a gallery is active rather than assuming persistence from its animation.

An ant on a26ba sent 2163, then left. Instead move ball d00db from (3,8) right three, up three, right one to (7,5). After arrival let another ant bump it. At 01:10:44 8f0b sent 2165 for the current cell, b988 sent 2167 block_on_dalle, a8e1e played a6351 and 6f50 sent 2170. Move the three ants to the right exit near (519,246). 1478 at 01:11:09, D loaded two seconds later.

## Gallery D

English Windows Island it31. a4653 has two stones named boule. Grid at MPX 0x5c2ef88 (a247f). Centers near (105 + 32x, 85 + 32y). The cards are hard to read behind the diagnostic screenshot notification. Use the coordinates. Ants can be placed directly over a stone when the space behind it is blocked. Look for 2158 and check for actual motion, since a blocked step also produces the index pair.

I guided a2aeb onto the lower plate near (265,341). A subsequent collision at 01:17:22 triggered 2164, 2633 and MPL 149bc at 0xc0eac. It sent 2200 to a46f6 and 2167 to the ball. The stone rendered at (233,341) while the plate stayed engaged. Check against the original for a possible extra movement on locking.

The **opposite** bridge is now traversable. MPX a8bfd at 0x5c37838 sent 2185 with b, 2201 to a5929 and 2202 to a8ada. MPL ab9f compares b at 0xbccdb and clears three cells starting at pos_pont_a (7,3 one-based). At 01:19:59 the attempted lower crossing 118 to 119 still returned (3,1), occupied to wall.

Guide 17bcee up column 5 to row 2 and across to column 10. 8f0b returned 34 to 35 at 01:22:21, then 35 to 36, 36 to 37 and 37 to 38. Push down twice. A further collision on the button at 01:22:53 sent 2189. MPX a333a at 0x5c35d8e tests the object type. At 01:22:58 MPX 26656 at 0x5c2c429 sent 47 to 41379. Restore ordinary RNG. Drag from (345,244) to (597,239). The third fragment appeared near (591,214). Use the stele tab (475,445).

## Completing the stele

The Third stele fragment save at 01:23:44 cold-loaded in it33 with i9island. All jewels, both keys and the third piece were visible. Place the piece at (225,245). At 01:24:11 13a9e3 sent 3086 then 13b1b5 sent 1478. Wait about a minute for Ernesto to leave.

## Skull Point on the dock map

On the map (433,42) in 1a3508, MPX be132 at 0x631c696 checks relative coordinates inside 11618, not the full skull page. I used (118,334), (145,333) twice, then (145,360). That sent 2671 at 01:30:19. 4dcd1 at 0x6312a5b opened the porthole and the glass cracked. Wait, then click the glass at (439,239). 55c2c at 0x631235f checks the last cel before sending 3060.

At 01:30:31 the old reader stopped on 06-B-cotes with unknown tagged value type 16 (hex), object 0x2df. In the English Windows MPX identified [above](#the-dock), Set 1a7325 arrive_boat at 0x6d24348 carries a 0x16 source with two little-endian doubles 2.0943951000000003 and 1.8, and a 0x1c target 1a10a5 v_mouse_dir. Interpreting those as radians and magnitude agrees with VectorVariableModifier::load. The [patch](https://github.com/fpqc/uncle-albert-mtropolis/blob/b5cbcf6ba5202f145cd70303b4c7b700c470d992/patches/zzzzzzzzzzzzz-tagged-vector.patch) uses XPFloatVector::load on the existing bounded 44-byte payload, then constructs an AngleMagVector in degrees in DynamicValue::loadConstant. No change to plug-in tagged values or detectors.

The target at MPX 0x6d21d33 is a VectorVariableModifier (0x327) with GUID 1a10a5. The 0x16 tag itself is at 0x6d2437e. The script 1a1bd9 at 0x6d2448f reads v_mouse_dir during the arrival maneuver. Using the new i10island from the Third stele fragment save, 1478 at 01:38:04, 06-B-cotes loaded at 01:40:11, then frame 19e869. **Coast** saved before starting the boat. All 66 engine patches plus the separate Island detector replayed on the pinned source and matched the build inputs. Clean startup activated 51f15b2ad938. The test player for the boat has no gallery RNG code.

## Sailing the coast

Click (345,226) after narration. 1a36a4 at MPX 0x6d223b0 quantizes mouse direction into six headings. 1a2f77 at 0x6d22b8d moves map 12d824 first, then boat 1a8206 at map limits. Compute the boat location relative to the initial view as boat center minus current map center plus (286,-345). Destination 130901 initially at (94,-515). Avoid the 150 degree heading. A negative magnitude in the script explains the westward drift when I tried to head northeast. The first attempt went off the left edge and the game reset at the dock.

Successful it34 route, normal speed, mouse driver assisted with live coordinates. Aim relative to the moving boat. South (0,72) to y 344, then west (-86,40) below the rocks, reversing the vertical component at y 537 and back as needed. At x -390 turn north (0,-80) to y -415. Alternate (78,41) above the y -400 line with (0,-80) below it until x 85. Finish north. The game took over. At 01:47:05 step_arrive_boat 1a1bd9 sent 2501, then 1b317a sent 1478 at 01:47:09. 19db4c loaded at 01:47:11. Cave checkpoint saved at 01:47:56.

## The mask and egg

English Windows Island it34, 06-C-grotte. Drag blue from (12,155) to (377,185), yellow from (598,140) to (377,240) and green from (598,369) to (376,210). At 01:48:15 through 01:48:17, 1d00a sent 1566 three times. MPX 1f0fa at 0x76870f0 sent 3010. Click (354,264) three times then (394,264) five times. 75336 sent 3012. At 01:48:37 MPX 59f5b at 0x76877a5 sent 3019 and the mask split open.

Wait through the voice and recorder. MPX 2d405 at 0x768b67a sent 229 at 01:48:54 and timer 910ed sent 2555 after 31 seconds. Click the egg at (376,258). At 01:50:24 6cd3c sent 2556 and MPX 8de31 at 0x768bb4e updated the page state. Wait for Ernesto. I also clicked (229,205), visiting 06-D-grotte_as 33fe04, then went to the dock and laboratory. A key dropped on the dark spot at (474,269) behaved like a loose item. I retrieved it. None of these detours triggered the ending. Test going straight to the pit after the egg.

## Beneath the snake pit

Choose (147,40), 15ff02. Check that b228b has shown aa141 boum_page. Wait for Ernesto to leave. A bare click on the open door did nothing. Select the same explosive pipette used on the grate (162,458) then click the hole (306,273). MPX ba2a9 at 0x184078c checks the cursor. 2880 and 3020 at 01:56:56, 3021 at 01:57:00, 1478 a second later. The blast opened 01-D-souterrain 7bce0. No computer visit needed on this path.

MPX 792d5 at 0x2233869 clones the Triceratops and sets page 24 to 7. Wait for it to walk onto the page. At 01:57:48 its center was (414,324). Catch the body and drag to the right margin. My first drop at (594,224) left it walking. The next drag from (554,180) to (610,170) stuck. The frame looked empty. Triceratops checkpoint at 01:58:35. Cold restart it35 found 97c65 at (610,170) and the drag worked.

## Tom and the ending

Choose Laboratory (531,441). Wait ten seconds. Drop the Triceratops from (610,170) onto the slab (323,337) and wait for the X-ray. The red switch wasn't necessary. Click the left pipette (124,147). In it34 I also clicked the animal a second later. In it35 the pipette alone worked. MPX 251f2 at 0xe9d9801 received 863 at 01:59:36, hid the animal and sent 3149 to Tom. MPX 26dd1 at 0xe9daef8 sent 3022 at 01:59:44, then 10ee2 sent 3069. A blue and orange lizard appeared.

Wait for Tom's whole speech. MPX 184db at 0xe9c79fb handles 1478 and writes 5 to both the current page and page 22. The book returned to the dock by itself. If Messenger 17d3c3 at 0x63102fc tests page state 5 on event 72. MPX 184fd7 at 0x6310458 forwarded 3124 as 3125 at 02:00:36. In 06-fin-1 (1836c2), 18cafc sent 3122 and 189a34 played Fin_Ernest.mov (18b883) at 02:00:40. The lighthouse appeared.

At 02:01:11 the first movie handed off to 06-fin-2 (18ece6). 188937 played film5.mov (1891e4). At 02:02:19 it reached 805 At Last Cell and quitte began. The scrolling credits and changing photographs were visible in quitte2 (10a153). In it35 from the Triceratops save Tom finished at 02:01:43, Fin_Ernest.mov played at 02:01:51 and film5.mov at 02:02:22. No skip input during either ending.

This verifies an assisted English Windows story route across checkpoints. Follow-up tests below cover the alternate termite entrance, Gallery B and the computer. The key description in textes_labo.dat associates keys with the computer startup covers. Compare inventory frame rendering with the original. Rerun the galleries with standard random turns and validate the earlier games separately before claiming general compatibility.

Exit check, it34. At 02:04:24 129a10 sent 1941 last_diapo. At 02:04:48 5237d sent 1960 end_generique and 40049 sent 805 va_fin. After quitte3 and the logos in quitte4 (1e92e), timer 1a5c4 sent 96 at 02:05:00. Messenger 1d757 posted (1601,0) Close Project to 1a3ad6 ile_myst. The probe finished without intervention.

## The computer

English Windows Island it37 on i10island, from the Triceratops save with both keys. Choose Volcano (494,440). The restored thermometer looked blank. The gauges sent 2237 but the instrument did not run 2245 until I dragged it from (345,220) to (251,205). Left gauge ends reduce the reading, right ends increase it. I alternated clicks on the upper left gauge's right end (245,79) and lower right (501,396) in groups, about 560 ms apart, checking for 3114 after each click. Stop on value 1, here 99 on the display. Wait for 3113 and 2234. The initial values vary. The earlier [temperature notes](#volcano-and-laboratory) cover both targets.

At 02:50:26 80413 sent 2262 to 11178d. The door reached its last cel four seconds later. In this restore the clickable left door was displaced to (255,179) even though the background showed a port at (196,239). Move the thermometer to (328,210) and click the former point. Check this position and the missing thermometer scale against retail.

In 11-B-ordinateur 1a4759 drag the keys slowly. Fast drops at the exact lock centers failed. From (29,222) to (202,259), then (23,295) to (422,259), 47595 sent 3045 to 163b4a at 02:52:45 and 165e94 at 02:52:58. The doors revealed nine lamps and nine switches.

Number the buttons left to right, top to bottom. MPX 0xde9b9d1 through 0xde9da47 defines the LED lists. Each corner toggles its pair, the top and bottom center buttons toggle their own light and the center, and the center button toggles the whole middle row. From the dark board press **1 3 7 9 2 8 5** once each, columns 470/497/524 and rows 234/282/330. All nine lamps lit. 1645c0 sent 2694 at 02:53:56, revealing the number wheels.

MPL 3df64 at 0xf3cca sends 2691 with wheel number and cel, both one based. Leftmost is wheel six. MPX 167170 at 0xde9f126 accumulates the decimal value. I read the six target digits from MPX 1644e7 at 0xdea2f6d. This is a script-assisted solution. Click at y 362, x 288/304/319/335/351/367 to display **326356**, then press (325,406). At 02:55:40 2701 led to 2984 good_comb, 4b10d sent 3060 and 4c12c at 0xdea3f2b handled win_game2. No game or engine edits for this puzzle.

## Gallery B

From Three jewels, repeat [the mound](#sealing-the-mound) in reverse. In it36 I moved the stone to (248,377), moved a leaf away and aimed **29** pixels behind each termite relative to (541,407). At 18 pixels several stopped or headed back. Move off the insect before re-entering if only one is left. Use the visible 86 by 86 sprites and update every 170 ms or so. 7a4fe sent 3077 at 02:59:13. Move the stone onto (541,407) immediately. 48a84 sent 3078 to hole2, then 2147 and 2132 fired. Drag the three ants from (419,23), (549,133), (458,23) to (111,79). MPL 7854d at 0xa8659 sent 1478 with hole1 at 02:59:54. This opens ec296, 04-B-galeries_b. The first save attempt while busy hit the hint area. Wait for the actual question. Gallery B saved at 03:00:52.

MPX f3137 at 0x56f1042 initializes 14 columns by 11 rows. Use zero-based indices here, origin (121,89), pitch 32. The initial centers can be a few pixels off. Drag an ant traveling the intended way just behind the ball, then pull it into the right passages as the ball starts moving. Aim just inside the stone on the approaching side if there's a wall behind it. The ants keep moving while you work.

* Lower hole 88. ed48a from 29 down five, right three, up one. An extra step down at 99 is recoverable via row eight.
* Right hole 75. From 45 take efe08 right one, up one, right two to 34, down three to 76 and left once. If it moves up first, take the upper corridor to 34 instead.
* Upper left hole 74. From 58 take f1d9d left one, down three, right three and up twice. You can cross 88 after filling it. These are suggested paths from the observed moves. A ball can move again before the ant is clear.

Watch for 3cda0 sending 2169 three times, 9b00 sending 2170, then move remaining ants to the right exit near (537,307). Confirm three 2178 deliveries and 1478, then 04-B-galeries_c. The other entrance also goes to C after A.

### Five seeded runs

Private seed41 diagnostic player built on i11island, cold launches it41 through it45 from copies of the Gallery B tester save. Set Runtime::getRandom()->setSeed once on first observing ec296 in the player loop, after scene selection. No per-turn override. Record visible centers every 55 ms. Estimate direction from the last three samples. Park extra ants on the right and return the selected ant there as soon as the ball moves. Find a path by breadth-first search over open cells, replan when a ball overshoots and allow a crossing through an already filled hole. Ball coordinates alone can coincide with a hidden ball. Confirm events too.

**5/5 reached C** with seeds 41, 42, 43, 44 and 45. Each trace recorded three 2169s, one 2170, three 2178s and one 1478. The mouse controller changed during the runs. The initial fixed route stopped after two overshoots to cell 113. In seed 42 the last ball went back down through filled holes. I routed it around the left and over the top to approach 75 from 76. 2170 at 03:12:58, c6b7 sent 1478 at 03:13:49 and C loaded at 03:13:52. These are adaptive completions from a checkpoint. A seed alone cannot reproduce mouse timing or guarantee a win. No automatic steering, test seeds or save files in the release patch. For the later runs see [A, C and D](#five-seeds-across-a-c-and-d).

## Rotator inventory frames

English Windows Island. [Earlier kit analysis](quirks.md#rotator). The local RESOURCE/ROTATORK.R95 SHA-256 is 7bf5c27d0c5c393d165352aaf21a3154e003df5cd3ddc857d1277831e751d0ef, matching the Ghidra 12.2 project, PE32 x86 entry RVA a110. Rechecked the machine instructions against the decompile. Static analysis only.

The right-hand dinosaur frame was empty even though clicking it worked. In it39 from the Triceratops checkpoint, 571f8 sent 115 to 97c65, timer 96d68 sent 135, then 94f98 sent 134 and 539. MPL 0x6db77 tr_cardass_unit shrinks the parent, **Rotator** size and animation offset by the same fraction. It does not write the animation element's size. Its center in the old player was (753,313), from top left (547,107) plus half the original 412-pixel square. The frame center was (611,178). The parent was already clickable at (610,170). No missing save data or bitmap import was needed for this case.

The MPL Rotator names at 0xc99afe and 0xc99c64 precede GUIDs 92adb and 913f1. They have pivot (20,0), a 270 by 270 source, (71,71) inset and true boolean immediately before the size. In the kit, 21d1 reads size-to-fit at +90. The loader at 16c0 through 16f0 handles the boolean at +8e. 2f60 conditionally computes a radius from the two integer half-dimensions plus absolute pivot offsets. 307b adds one before truncating a positive radius. It doubles the result and writes owner width, height and adjusted position. The original side checks out as 2 times (floor(sqrt(155 squared + 135 squared)) + 1) = 412.

[Patch](https://github.com/fpqc/uncle-albert-mtropolis/blob/b5cbcf6ba5202f145cd70303b4c7b700c470d992/patches/zzzzzzzzzzzzzz-rotator-fit.patch) in plugin/thereware.cpp and .h. RotatorSizeWriter now retains the modifier when a script addresses either component of size. On a valid change with field 18 true, resizeCanvas adjusts the visual owner's square around its center. The inferred mapping to field 18, the center approximation for odd dimensions and the original +fa guard need editor comparisons. Axis or angle changes alone do not trigger a resize in this patch.

In it40, i11island from the same cold checkpoint, 9624f shrank to 148 by 148 at (621,181). The dinosaur was visible and could be transferred to the lab, where Tom's transformation and both films ran through Close Project. The sprite extends beyond the card edge. Verify against retail before changing scale or clipping. In it46 the Observatory inventory showed the fruit and jewels, and the telescope drag and click sent 1478 at 03:10:10 and opened Cliffs. This checks the mounted telescope, not the loose telescope frame. Recheck the original blank thermometer and shifted left hatch separately. Clean replay matched 67 engine patches and one separate detector. Windows startup passed on 3307f3e93986.

## Five seeds across A, C and D

English Windows Island, private seed50 diagnostic build from the same engine as i11island. Start five separate copies of the Gallery A checkpoint. Set Runtime::getRandom()->setSeed once on first observing **each** of 1a363d, a5baf and a4653. Continue between pages in one process per row. Use the [B controller](#five-seeded-runs) with adaptive mouse drags and ordinary turn selection. The tracker was restarted after a missing sample without restarting the games. No direct ball movement or synthetic victory events.

| Trial | Seed | A door 2170 | C door 2170 | D reveal 2189 | Stele clone 47 |
|---|---:|---|---|---|---|
| it51 | 41 | 03:24:49 | 03:25:30 | 03:27:41 | 03:27:46 |
| it52 | 42 | 03:23:48 | 03:24:37 | 03:26:21 | 03:26:26 |
| it53 | 43 | 03:24:02 | 03:24:47 | 03:26:17 | 03:26:21 |
| it54 | 44 | 03:24:21 | 03:25:11 | 03:27:28 | 03:27:33 |
| it55 | 45 | 03:23:48 | 03:24:48 | 03:27:27 | 03:27:32 |

Use zero-based row-major cells, width 14. In A steer 96f4a, 993db and 97584 toward 28, 43 and 56, updating the last destination as holes fill. In C steer d00db to 77. In D aim a2aeb at 117, wait for 2200 to a46f6 and route 17bcee across the upper bridge toward 80. Confirm a333a sends 2189 then 26656 sends 47 to 41379. In it52 the stones remained at (265,373) and (425,245). The first can trigger off center. The fragment was visible at (345,244). Even after narration, (618,449) and the usual confirmation sequence did not update sauve1. Dragging the fragment right and clicking (475,445) opened 19e2d4. Keep the separate Third stele fragment checkpoint. Including B this gives 20 assisted clears across four boards, not twenty full game runs.

## Three reversed points

English Windows Island, ile_myst2.MPX and ile_myst1.MPL as above. Compare mTSV v2 lists l_plat_chemin and l_plat_pos by path, not by index. In the private it13 to it14 comparison three entries changed axes. The same bad pairs survived into it37. Factory sauve ListMod at 0x2369 has little-endian y,x words after tag 0a. ScummVM saves use big-endian x,y. Offsets in the table point at the first word in sauve and the static GUID in MPX respectively.

| Prop | GUID | MPX | Factory | Local x,y | Damaged x,y |
|---|---|---|---|---|---|
| zone_coquillage_b | 118997 | 0x3094d99 | 0x2525 | 114,308 | 308,114 |
| papier | 5f8cf | 0xd8fa8ee | 0x23d5 | 343,48 | 48,343 |
| porte_int_g | 11178d | 0xd8f901e | 0x23e1 | 96,157 | 157,96 |

MPX 1a0aee at 0x4cf0 exchanges the axes one entry per 45 from timer 19ed8b. In it14 the secret cache loaded at 22:00:22 after invocation 23. There were 76 invocations against 79 in it13 and it15. MPL 3f9c8 at 0x6267c deletes entries from these lists while restoring a page via 300. The three skipped points at old zero-based indices 22, 24 and 26 are consistent with deletions behind the advancing cursor. This is a timing hypothesis. Log index and path on every deletion and swap during slow and fast attic skips to establish causality. Compare the original before changing timer scheduling.

[IslandFixedPropHooks](https://github.com/fpqc/uncle-albert-mtropolis/blob/b5cbcf6ba5202f145cd70303b4c7b700c470d992/patches/zzzzzzzzzzzzzzz-island-static-points.patch) uses StructuralHooks::onSetPosition in VisualElement::scriptSetPosition for these GUIDs and exact reversed pairs only. No global transpose or save migration. MPX 67592 at 0xd8f9514 assigns the left hatch position. In it56, i12island from Triceratops, click (494,440). The hatch center was (194,240), the note (513,172). A normal save wrote (96,157) and (343,48), leaving the right door (351,156) and the unvisited shell pair untouched. Visit (230,41). The shell B target moved from (368,159) in it14 to (174,353) beneath the lower left shell.

The brass cover on the restored thermometer is deliberate in the script. 652ded hides grad_temp and text_temp. A single click at (345,220) sent 2242 from 7b865 at 03:33:22. 7d09d sent 2243 a second later and the scale and reading appeared. No drag or forced visibility needed.

## Loose telescope retest

it57 on i12island from Cabin. Repeat the [recorder route](#recording-the-parrot) starting at Beach. The green recorder appeared at (569,254) in the margin. Drag back onto the page and use red (282,238) and green (304,238). Playback confirmed 13,14,15 and 2930 followed at 03:36:21. Take the telescope at (212,351) and drag to the right. The loose 2933c was visible at (602,260), 13 by 52. Some overhang remains. Go to (534,40). Drop from the card onto (202,243), then from (210,273) to (202,243). 13eb6f sent 3091 at 03:37:06. The shutter opened. Compare the card edges and change of drag offset when expanding with retail before altering Rotator again.

Clean patch replay matched 68 engine patches and the separate Island detector. Normal Windows preview 90ef9c053d17 passed clean startup.

## Checking the shipped gallery and cards

English Windows Island, same extraction and hashes as above. These are static checks against the shipped project and plug-in, paired with ScummVM traces. No isolated Windows guest was available here. The screenshots and timings are from our player.

**Gallery D.** At 03:28:20 in it52, sortie 7f19a received the click and 824de sent 71. At 03:28:23 the Yes button received Mouse Up, 1a1613 sent 276, 443ac sent 2005, MPL 15fc7c at 0x60d5f sent 58 and 3c529 sent 57 for the stele. The confirmation still animated away via 42667 and 273. There was no 254. Compare it56 at 03:33:35 where 254 let MPL 161144 at 0x60ddf send 2102, then 6320f sent 8 and 1a15d4 wrote the save.

Search ile_myst2.MPX for the little-endian event bytes `84 03 00 00 fe 00 00 00`. The fin scene messengers have record signature `da 02 00 00 ea 03`, GUID at +14, send event at +52 and incoming 58 split across the record.

| Page | Messenger offset | GUID |
|---|---|---|
| A | 0x5420c85 | 19e6f0 |
| B | 0x56ee0b3 | f28ec |
| C | 0x59bca35 | 108722 |
| D | No 254 or fin scene in [0x5c2a64b, 0x5fb47b9) | Next block is 05-A-plage |

The it52 exits from A and C posted exactly those messages at 03:24:06 and 03:24:47. The D result fits a missing project sender. Do not manufacture a save completion. In retail, save on C, note the named file's timestamp and page after restarting, repeat in D before and after 2189, then on the stele page. Check both the page and the piece after restarting. For now use Third stele fragment.

**Inventory.** Windows x86 RESOURCE/ROTATORK.R95 SHA-256 `7bf5c27d0c5c393d165352aaf21a3154e003df5cd3ddc857d1277831e751d0ef`, Ghidra image base 10000000, entry RVA a110, export RVA 1000. Rechecked RVAs 2f60 and 43e0 against [the size script](#rotator-inventory-frames). Both use half sizes +a2/+a4 and absolute pivot +2e/+30. A width of 83 with pivot 20 and height 83 predicts a square of 148. At 2f60 position changes by old inset minus new inset (+ae/+b0), using +a8/+aa as reference dimensions. Verify odd rounding separately. This calculation has no card-size clamp.

In it56 animation 9624f had that 148 square at (621,181), card 93964 was 44 by 42 at (611,178). In it57 telescope 2933c at (602,260) was 13 by 52 against card 2b068 at (600,255), 44 by 42. Bounds can exceed the frame. Opaque pixels, clipping and cursor attachment still need reference frames. Capture the right margin at 640 by 480 before pickup, on the first expanded frame and at release. Compare the distance from the pointer to the object's center at each step. No speculative clipping change.

## Restore race reproduced

Use a clean copy of Secret cache. Log index and point in ListVariableModifier::writeRefAttributeIndexed for l_plat_pos and the deleted index, value and path in readAttributeIndexed for l_plat_pos and l_plat_chemin. Each swap writes twice. Choose ac and skip the attic. Private probes it61 and it62 both finished all 77 swaps before the first deletion. To stress this, replace the diagnostic loop's 10 ms delay with 100 ms only on 414eca. Leave the game clock, input dispatch and notebook untouched.

In it63 the last completed index before the first deletion was 26. The page removed index zero three times (parchemin, bijou, feu), with one swap between successive removals. The next original entries visited were therefore 28, 30 and 32. The new save, compared by path, had precisely the predicted reversals at original indices 27, 29 and 31. Papier (343,48), porte_int_g (96,157) and the dock hublot (297,115) were all reversed. The first two overlap the [earlier incident](#three-reversed-points). Which props break depends on frame timing.

[Timer patch](https://github.com/fpqc/uncle-albert-mtropolis/blob/b5cbcf6ba5202f145cd70303b4c7b700c470d992/patches/zzzzzzzzzzzzzzzz-island-restore-timer.patch) makes TimerMessengerModifier::trigger reschedule Island's zero-period 19ed8b from its previous due time, retaining the one millisecond minimum. Previously each overdue tick discarded all remaining elapsed time. The normal queue delivers 45 and the finite script terminates its own loop with 44. No direct list edits, forced events or new coordinate replacements. The older prop hooks remain for already damaged notebooks. This prevents the observed race and cannot identify every previously reversed point.

it64 repeated the same slow attic. Index 76 and 44 at 04:13:53, then the first deletion at 04:13:56. Click Exit and Yes. At 04:14:04 1a15d4 consumed 8. All 77 path/point pairs matched the input save. Cold launch it65 from a copy of that new save with the normal frame delay and no list tracing. Event 44 at 04:15:38, Secret Cache loaded at 04:15:40, save at 04:15:52. All 77 pairs still matched. Clean patch replay matched 69 engine patches plus the Island detector and Windows smoke passed on 95236ba27a00.

## French automatic package

The [Abandonware France listing](https://www.abandonware-france.org/ltf_abandon/ltf_jeu.php?fic=liens&id=2914) describes native Windows operation. Checked the supplied setup-02914 installer, SHA-256 `02522fb2924b23d5390a03418047b52ca6fda1a48e7e00e5caab9c44ec7c2f40`, with [innoextract](https://constexpr.org/innoextract/) 1.9. Inspected files only. No VM or disk image in the payload. No guest OS installation or installer execution. The Dutch-titled Oom Ernest INI points Launch at Eiland.exe, bundled with QuickTime DLLs and QTC codecs. The laboratory text in textes_labo.dat is French. Launcher labels alone would misidentify the content. Treat this as a repack of uncertain provenance, outside the English detector.

* Eiland.exe SHA-256 `c7fb36df50ea3f5fc343d6d3fa5306e4f7cf8eefca929e7b0c2f649fe8d1bef3`. It differs from the English player. Neither the bundled sauve1 nor ScummVM's mTSV checkpoints have been verified as usable late-game retail slots.
* ile_myst2.MPX SHA-256 `50b149104c1fa4635c98312c225461f8f39ccc2a28f7cddffe6ed40c439f3e39`. The [English gallery test](#checking-the-shipped-gallery-and-cards) found the same three senders in this copy at 0x51313eb, 0x53e853c and 0x56a0be1, same GUIDs and send event. No 900/254 pair or fin scene name between the D and Beach name markers at 0x591cd22 and 0x5c8a74b. This strengthens the project explanation. Keep D saving unverified on the original runtime.
* ile_myst1.MPL SHA-256 `25406a223a1c772dfd08208261dbf996bfd45669c2506e16db0730d709d5f43a`. Compare 94f98 at 0x6d48f to English 0x6db77. Both respond to 900/135. All 162 opcode/flag/length triples match over 3,796 bytes. The decoded names and scaling sequence agree even though raw operands differ. GUIDs 92adb and 913f1 occur at 0xce0a5c and 0xce0bc2. RESOURCE/ROTATORK.R95 is byte-identical by SHA-256. This supports using the package for a future visual comparison. It cannot establish the visible clipping boundary without a reference frame.

## Earlier game checks after the timer fix

Same pinned 69-patch engine, separate title detectors and private SDL dummy-device input probes. No altered source media, no checks of audible output. These are targeted normal-speed regressions.

* Album ra70, Last statuette. Cold load ac, Factory, black statuette to margin, back to Grotto, drop (596,142) to (214,192). 115e33 sent 800 at 04:38:00. Both ending scenes played and the Grotto returned at 04:39:40 with gold and reel 5 visible.
* World Broke rg70, original five file hashes verified. Shop and natural-busy passed check_release.py including MN08/MN15, calculated fields, kit and menu. The 125-second shop capture ended at frame 118, one short of check_text_pixels.py's required 119. Recaptured shop as rg71 with --seconds 142. Both unmodified checks passed with the same busy capture. Choice counts (451,278) then (252,354). The [full replay](quirks.md#synchronized-3x-replay-on-original-media) remains an earlier result.
* Voyage rv70, Final boiler, assisted checkpoint inheriting the previous river bypass. Load ac and click (532,441). Drag the vial (601,311) to (490,196). The boiler, clockwork and cave sent 991 at 04:38:22, 04:39:05 and 04:39:58. Hollywood sent 2022. The first drag at 04:40:28 did not start the movie. Repeating (362,386) to (367,323) after the wait produced Play to b849d at 04:41:04. The image moved and the movie sent 805 at 04:42:16 followed by Hide and Stop. The old photo warning remained visible in both books.

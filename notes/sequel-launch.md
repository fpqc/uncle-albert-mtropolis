# English Windows sequel launch checks

Tested at 96a412a on the pinned source, before adding Album photography. The private auto23 player changes only GAME_NOT_IMPLEMENTED to nullptr and ADGF_UNSUPPORTED to ADGF_NO_FLAGS in the MTBOOT_ALBERT2_WIN_EN and MTBOOT_ALBERT3_WIN_EN rows, on top of the Album developer player and its input/frame probe. Neither override belongs in the Album kit. Use dummy SDL, isolated profiles, debug level 3 and the matching mtropolis:albert2 or mtropolis:albert3 target. Original installers and title players were never executed.

* Voyage uses the ISO Data executable and project, RESOURCE libraries, full root MPX and Video directory. The staged subset omitted the factory SAUVE and LISTE_PA.GES. Confirm their mapping independently.
* Island's raw image has 2352-byte sectors with ISO data at byte 16. Concatenate INSTALL.EXE and INSTALL.W02 through W09 in order. In this edition INSTALL.WSM carries a little-endian uncompressed size and offset in the eight bytes immediately before each installed source path. For the Data records add 0x1f7e1 to the offset, decompress a raw DEFLATE stream with output bounded by the stated size, and verify the following little-endian CRC32. Extract only recognized leaf names to a private Data root. This produced Ile_myst.exe (757760 bytes, MD5 of first 5000 bytes 0e513dac9d2a0d7cfcdc670cab2a9bda) and ile_myst1.MPL (22167812, 90a71952e2336bddd30d0bacd59aa510), matching the English detector. Include the five RESOURCE libraries, liste_pages, sauve, textes_labo.dat, Video directory and full ILEMYST2.MPX under the expected ile_myst2.MPX name. This is a media extraction result, not original runtime evidence.

Both reached liste_nom (73ba7). Click (312,256), type ac and click (530,268). The field looked blank in captured frames. Both advanced to patientez, dedicace, film and the grenier sequence and wrote photos1.dat and sauve1 in their respective target namespaces. Island reached Image_livre. Inspect .private/depart/runautovoy and runautoisle. Neither run proves usable inventory, correct name persistence or puzzle support.

Both reported a missing target-prefixed sauve followed by l_outil indexed reads in init (Voyage 2b02e, Island d869, both 3ece2 and 43691). Island had a factory sauve available. Compare the two factory formats with Album before extending its fallback. Both also warned about a Change Scene destination while playing film. Recheck the movie and next-page route after restoring initial state.

## Merged engine and factory data

Retested in English Windows projects voyage and ile_myst, both reporting Project Started at 1a3ad6. The private detector still enables only the two test rows. No sequel detector ships. Use the [shared startup patch](../patches/zzz-albert-startup.patch) after the World Broke integration patch.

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

English Windows, Emme 2000. Use the [Island build](../README.md#build-and-stage-mysterious-island) with the [detector](../patches/dev/island-win-en-detector.patch) and [notebook patch](../patches/zzzzzzzzz-island-notebook.patch). Offsets here are absolute in the installed MPL identified above or the 277412342-byte MPX (MD5 first 5000 bytes aa49de0c8337ec97045c6af57ead02a3). Scene IDs identify the runtime context. Separate stream numbers weren't established. These are ScummVM observations with a private input and frame probe, dummy devices and normal clock. No original-player comparison or audio verification yet.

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

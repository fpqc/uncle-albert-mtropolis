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

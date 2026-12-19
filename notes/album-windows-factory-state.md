# Magical Album English Windows factory state

The playback observations below describe the restore checkpoint. Continue with [first-page rendering and tool tests](album-depart.md) for the current player.

The shipped `SAUVE` is 18,497 bytes, SHA-256 `88bcfa2f6fea618ce9931035317f15fb558082d759135ce872ff357fc35c435b`. The authored restore modifier at `album412.MPX` stream 6, `0x3462`, GUID `0x19fa05`, references `Liste_objets` and asks for `<Startup Segment Folder>sauve`. After confirming a new notebook, `restaure_jeu` (900,19) sends `restaure_jeu0` (900,20) to the shared scene. The restore precedes `init_outil` (900,38) in the same route.

The file starts with a four-byte zero followed by a native compound variable, revision 1, GUID `0x19fbbe`. The 20 child GUIDs match the live variables in project order, unlike the factory page index's two lists. In the native save, a revision 3 ListMod stores its count and values after the persistence flag even when the flag is zero. These are record starts in the standalone file and in the MPX.

| Native offset | MPX offset | Variable | Content | Entries |
| --- | --- | --- | --- | ---: |
| `0x2e` | `0x275f` | `Case` | Rev 2 ObjRefP with empty path | |
| `0x7d` | `0x27b3` | `L_objet` | Object references | 0 |
| `0xc5` | `0x27fd` | `L_objet_path` | Strings | 45 |
| `0xb3d` | `0x284c` | `L_Nom` | Strings | 45 |
| `0xd74` | `0x2894` | `L_pos` | Points | 45 |
| `0xeca` | `0x28dc` | `L_vecteur` | Vectors | 45 |
| `0x13a4` | `0x2928` | `L_etat` | Strings | 45 |
| `0x15fa` | `0x2971` | `l_page` | Integers | 45 |
| `0x1750` | `0x29ba` | `l_poids` | Integers | 117 |
| `0x1a56` | `0x2a04` | `l_layer` | Integers | 45 |
| `0x1bac` | `0x2a4e` | `l_plat_page` | Integers | 102 |
| `0x1e58` | `0x2a9c` | `l_plat_pos` | Points | 102 |
| `0x2104` | `0x2ae9` | `l_plat_layer` | Integers | 102 |
| `0x23b0` | `0x2b38` | `l_plat_etat` | Strings | 102 |
| `0x2886` | `0x2b86` | `l_plat_chemin` | Strings | 102 |
| `0x437b` | `0x2bd6` | `l_plat_angle` | Integers | 102 |
| `0x4627` | `0x2c25` | `l_pages_acces` | Integers | 40 |
| `0x475f` | `0x2c75` | `l_postit` | Integers | 0 |
| `0x47a7` | `0x2cc0` | `l_outil` | Booleans, all false | 10 |
| `0x4817` | `0x2d0a` | `page` | Rev 1000 integer variable | |

The native vector tag `0x10` is followed by three little-endian IEEE binary64 values. The first includes recognizable radian values such as `-0.6981317` and `1.5707963`. The middle is zero for all 45 entries and the third is 1,000. The importer infers angle and magnitude for the first and third fields respectively, applying the same radians-to-degrees conversion as `VectorVariableModifier::load`. The middle field's meaning is unverified. Check a Windows native export with one vector set to a known angle and magnitude before allowing nonzero middle fields.

The [engine patch](https://github.com/fpqc/uncle-albert-mtropolis/blob/b5cbcf6ba5202f145cd70303b4c7b700c470d992/patches/album-restore-factory-sauve.patch) reuses the native Windows plug-in envelope and the list parser for `liste_pages`. `Project::loadAlbumFactoryState` decodes the compound, checks the live GUIDs and list types, and validates the complete file before applying values. `SaveAndRestoreModifier::consumeMessage` selects this path for the authored Slot 0 request in the Windows `album41` project. A matching ScummVM save-manager file takes precedence. Normal progress writes and restores such as `sauve1` and `photos1.dat` still use ScummVM's save manager.

The private Windows replay selects the first notebook at `(102, 200)`, types `a`, `b`, Backspace and `c`, then confirms the notebook. The successful trace prints `Restored Album factory SAUVE (20 variables)` before `init_outil`, then dispatches the six initialization handlers without the indexed-attribute errors in the previous player. It writes ScummVM files `albert1.sauve1` and `albert1.photos1.dat` in the disposable profile.

A separate copy of the media with the final byte of `SAUVE` removed produces `Could not restore Album factory state 'SAUVE'` followed by all six `l_outil` index errors. The tool flags are the penultimate record, so this also checks that parsing a valid flag list before failing on the final child does not apply it to the live project.

With the same truncated media and a ScummVM-format copy of the normal `albert1.sauve1` saved as `albert1.sauve` in a disposable profile, the restore instead proceeds through the save manager and all six tool initializers complete. The native-file restore is exercised only when the named file is absent.

## First playable page

Let the film and introductory credits finish. The game loads `00-depart` (GUID `0x19ead1`), but the book interior remains black with a visible frame and progress bar. Clicks at `(320,450)` and `(35,451)` did not dispatch mouse-down events. These points are inside the authored rectangles for `help` (MPX `0x383f8`, 287,436–330,482) and `magneto` (MPX `0x3cdc0`, −3,399–74,474), corresponding to the bottom-center and lower-left tools described in `EMMEUS.WRI`. The quit icon area `(616,445)` also did not dispatch. This is a failure of the normal-input gameplay check, even though the initializer reads the restored flags.

- Before `00-depart`, the `page_photo` event (900,92) reaches `garder_image` at `album412.MPX:0x3412b` (GUID `0x1a2935`) and `0x34ff0` (GUID `0x19edd1`). Both scripts assign `image_sauve = image.object`. The source and destination both resolve to `hlBitmapVariable` records, at `0x33f95` and `0x33fcf` for the first script, and `0x34edc` and `0x34f16` for the second. The engine's BitmapVariable class lacks the read and assignment paths. A separate `Invalid message destination` follows in the page setup trace. The evidence locates the failed copies and does not yet establish which compositor operation makes the page black.
- During `00-depart`, `prepare_clonage` sends `cloner` (900,47) to `objets_divers`, an mToon (GUID `0x12e457`, `album411.MPL:0x62821d`). It uses the restored page list to select the first object and passes the object description as message data. `Init_cloner` (GUID `0x12bc7c`, `album411.MPL:0x62ac35`) assigns fields from this data, then reaches `element.asset.preload = true` at `0x62af6c` before `element.clone = true`. `MToonElement::writeRefAttribute` currently rejects `asset`, so the script aborts before the engine queues the clone. To isolate this branch, compare a local implementation that uses the loaded MToon cache and watch for the clone and subsequent setup events. A separate Bitmap experiment should test whether assignment from `.object` snapshots pixels or aliases source storage.

A private preload experiment called `CachedMToon::optimize` on the already loaded asset when `asset.preload` was set to true. An otherwise identical run then dispatched the first natural Clone event. Two further script failures surfaced. `init_liste_trad` (GUID `0x1291fa`, `album411.MPL:0x62857f`) writes `liste_chose.l_nom.insert[1]` at `0x62864f`, which `Standard::ListVariableModifier::writeRefAttributeIndexed` cannot handle. `Init_animal_retour` (GUID `0x12e01d`, `album411.MPL:0x62b19b`) writes `element.globalposition = incoming_data.pos` at `0x62b317`, but `VisualElement` supports only the read side of `globalposition`. Replay with the original runtime or a minimal authoring project to verify that a middle insertion shifts items and that a global position assignment under a translated parent preserves the intended top-left point. The private preload change alone left the page black and both tools unresponsive. Its source and input hooks were removed from the build tree after the test.

The uninstrumented Windows staging build `463f8920b496` passed the check on the launcher’s copy of the media through name selection. The gameplay test did not pass. The activation marker therefore still points to `eeacc9646650`. The isolated replay logs are under `.private/album-sauve/` in `gameplay`, `truncated`, `precedence`, and `preload`.

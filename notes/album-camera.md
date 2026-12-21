# English Windows Album camera and dragon

Use the English [developer fingerprint](../patches/dev/album-win-en-detector.patch), full 308697831-byte album412.MPX and matching album411.MPL. Offsets below are absolute, GUIDs hexadecimal and event numbers decimal. Use the private Dragon photo trial, first notebook ac, normal speed. The [earlier trace](album-timed-games.md#camera-blocker) describes the previous build.

## Camera

From Frog click p21 (478,41), wait for the volcano to stabilize, click the camera (232,459), hover then click (326,212). Private pending and source trials recorded the following.

* On (900,93) viseur_reel 1a47a3 captures a 130 by 75 rectangle at (251,162) into Bitmap 19e681 (MPX 0x12022). Capture is queued at the owner's compositing layer, including hidden capture elements. Allocate the result at dispatch because page turn 1a2935 (MPX 0x3412b) copies image.object before redraw. A later scale replaces the surface, preserving that copy. Without this, the turn stalled at width 230. Mode 1 takes pixel dimensions.
* Display at 0x270a6 previews the result. On place_photo2 (900,655), 19f3cc at 0x28f1a reads v_self.object (0x29390–0x293c6) into photo_a_afficher.objet_ref, then increments photo_last. Despite the spelling both fields are strings (type 0x329, v_self 1a2677 near 0x27ec9, objet_ref near 0x2986f). A diagnostic read showed /album41/tome1/chap1/06-C-planete/fond_planete.pct. Returning a live reference failed assignment. The [Windows BASIC trace](variable-object.md) supersedes the original field-specific workaround.
* Save at 0x29659 writes a target-scoped BMP via SaveFileManager. Only restricted player-relative names are mapped. Command 226 queues structural cloning, separate from the resulting notification. Photo 1a2424 imports on (900,112) at 0x15726 into 19f343, displays on (900,116) at 0x15998 and accepts drag from (320,212) to (150,133).

## Dragon

The [page guide](https://fr.wikipedia.org/wiki/L%27Album_secret_de_l%27oncle_Ernest#Liste_des_pages_de_l%27album) suggests returning the picture to Space Base. Planet timer 759d0 waits 50000 ms. MPX 8cf48 at 0xd6fe125 sends cloner (900,47) to dragon 8c791 at (700,200). Init_cloner 55884 (MPL 0x4c8c8) copies the incoming compound. The ObjRefP source_clonage 1a125b near MPL 0xdbc8 subscribes to the same event within objet. ScummVM read setToSourceParentWhen but neither delivered to children of compounds nor updated this reference. With only the receiver patch, 4fdb7 parent_changed still had an invalid destination. With both fixes runautoprop at 00:24:26 reached 8a265 (MPX 0xd6fe38f) on (900,55), sent (900,888) and started real flight. No scripted spawn or puzzle override.

## Reproduction and failure isolation

* In runautopaths the second camera click followed by (180,312) produced albert1.bitmap-photo1-photo2.bmp alongside photo1. Quit at (613,446), confirm twice at (278,254). Copy all five albert1.* files to a clean trial. Runautoreloadpics reached the volcano with a recognizable framed crop. Confirm independent access to both pictures separately. Do not discard the BMPs when copying notebooks.
* In runautohunt, arm the camera before the flight. About nine seconds after (900,888), move to (360,236) and click the body as it crosses. At 00:27:07 Mouse Down hit 8c791. cd28e sent (900,76) with Object 8e9c5. That is the dragon's v_self string near MPL 0x3ffca0. The photo showed the moving dragon and a dragon caption when dragged from (313,194) to (38,112). The live dragon continued flying independently. A tail in the shot alone is insufficient. The earlier prop click hit fond_planete.pct.
* Turn to p19 (433,42). At 00:27:26 hunt reached Scene Transition Ended for 1a2cb5 then asserted in Common::Array::remove_at (common/array.h:262, idx < _size). In runtime.cpp the expired old weak reference branch removes oldIndex from collidingElements, repeatedly leaving the same expired entry in oldCollidingElements. Remove the old entry instead. Avoid build 1ee1658a0f36. For private Windows probes set _set_error_mode(_OUT_TO_STDERR) at run entry so assertions go to the isolated console log.
* The Space Base element zone_photo1 1a0fe2 (MPX name 0xc4de98c) spans (343,69) to (478,159). nom_photo 1a2bbb at 0xc4de9ba contains dragon. The center in local coordinates is (410,114).

## Limits

This implements the observed variable-backed capture, display, scale and player-file subset. The pixel result is deferred to redraw. Test direct-to-screen movies, overlapping capture requests, disabled display restoration, palette changes and alternative scale modes against the original player. Printing, external paths and native player file interchange are outside these checks. Compare the string alias and ordering of source-parent assignment in original mTropolis. Repeat the occupied-margin restore and World Broke collision tests after changes to propagation.

## Yellow reward and regression checks

Runautodeliver repeated the flight and shot at normal speed (00:32:32). No score, scene or puzzle edits. During the p19 transition at 00:32:46 the diagnostic logged expired old index 1 with old size decreasing from 16 to 12 and new size steady at 17. The corrected loop terminated. Drag (48,129) to (448,136) in screen coordinates. The serialized zone above is local to its parent. At 00:32:59 Messenger 1d7367 sent (900,643) to share and 8485d sent (900,650) to jaune_mt 84f3b. The reward animation returned to Space Base at 00:33:44. Invisible totem 1a62eb accepted Mouse Down at (323,251), drag to (17,200), then drag to (135,306). Only a brown mask appeared. No Miniscript errors in this run. This is one of seven rewards earned without puzzle overrides. The earlier assisted red was in a separate notebook.

Private checkpoints under Album Playtest/Tester checkpoints use isolated copies. Select ac. Allow about two minutes.

* Dragon delivery restores a labeled picture on Planet. Runautoredeliver dragged (182,148) to (43,118), clicked p19, then dragged (48,129) to (448,136). This again earned the yellow reward at 00:35:41.
* Yellow statuette restores the post-reward save. The first saved object path ends in totem/totem, L_etat starts with jaune and L_pos starts with (127,292). In runautoyellow the picture returned near the bottom and the stamp covered the saved coordinates. After moving the stamp (127,292) to (417,121), a hover sweep found totem at (310,145). Drag to (212,114) brought back the brown mask. The item survived. Its initial visibility, location and artwork are incorrect. Check the index passed to object, position and state lists on each clone completion and compare the child's cel, visibility, ink and parent with the live reward before changing serialization.

All 33 engine patches and separate Album detector reapplied on the pin and matched the compiled source. Build dde63e705655 passed isolated Windows startup. With the sibling detector added only to the regression build, runworlddeliver went HMI → WNET → share → d → Shared Scene → intro without Miniscript errors. Player inputs and overlap diagnostics were private.

## Cellar

In redeliver carry the reward through the margin to p22 (510,38), drop from (17,200) to (275,126), click p08 (146,38) and wait for Tape. The snail was invisible on Garden but Mouse Over hit 1a61fc at (241,258). If moved on restore, sweep the spread in small steps, logging mouse targets. Drag to (24,126), return to p22 and drag from (27,132) to (414,212). The snail crawled, drawn inside an opaque white square like the ants. At 00:41:19 collision 98527 queried (900,744), 83b81 replied (900,745) to gerer_tracer 97e85. MPL 9956d at 0x62e16 computes position and compares animation.tourner.angle and margins before sending cache (900,275) at 0x63894. I saw no new 275 during this attempt through 00:42:13. Track which BAVE images need hiding and log actual positions, angle and v_inter before assuming any opcode is broken. Check original runtime transparency and intended scale on the same animation. The private Cellar snail checkpoint follows this attempt. No cave unlock verified.

# Phase 4 gameplay checks, 19 December 2026

[Checklist](../CHECKLIST.md) · [Build and media layout](../README.md) · [Quirk register](phase-2-audit.md)

## Test boundaries

English Windows, original files, isolated copies of checkpoints, normal game clock. Input was automated. Private diagnostic builds expose scene IDs, object positions and pointer input. No progress flags, disabled hazards or speed changes for the interactions below. Later checkpoints can inherit earlier assistance. These are separate trials, not one continuous playthrough. Audio requests are visible in the log but the dummy audio driver cannot establish how they sound. Times below are local log times. IDs are hexadecimal, message pairs decimal. Coordinates are in the 640 by 480 game view.

## World Broke first

Verified all five original hashes with the launcher before reading the external game directory. Used the consolidated engine before the Albert-only warning change below. Ran twelve fixtures independently from copies of the restoration reference saves at 1x. Use the [separate restoration project](../memories.md#the-day-the-world-broke) for the fixture inputs and validators. Allow 12 seconds after each route. No edited MPX, imported media or replacement save in the public tree.

| Reference tests | Start | Acceptance observed |
| --- | --- | --- |
| shop, natural-busy | shoplater slots 4 and 5 | Both release checks and text pixel checks passed. Manny runs MN08 (e540f) then MN15 (542ca). Look for 10c09d receiving 805/0. In the busy run the kit (3cd56a) opens at 06:55:31 and closes at 06:55:34, then the menu returns. Prompt pixel pairs were 451/278 and 252/354. |
| wear, wear-small | same shop checkpoints | Both mask checks returned to the shop. Check EAnB0 at y326 and CAntB18 at y358. Photo dissolves took 458 and 454 ms. |
| brain, brain-alt | sp1 | Both board checks passed, including the alternate route. 17 and 19 clicks, transfer to SP18 and visible board. |
| diode, diode-wait | return2 | Immediate and delayed branches both issued the first reply and audio request. |
| videophone, videophone-alt | di3 | Valve checks accepted call-2 and call-1 respectively. |
| border-back, ending | border2 | Incomplete attempt rejected, back route available, complete attempt accepted once and credits reached. |

Keep the [full synchronized replay](quirks.md#synchronized-3x-replay-on-original-media) as a separate Phase 5 gate. The branch checks specifically exercise presentation and input timing at normal speed.

## One warning in three books

An ordinary restore could report too many photographs before the player even touched a print. The Album and Voyage traces show the same shared-scene startup pattern previously seen in Island. Follow 6da11 to 6c012 (trop_obj_page), 6b066 to 6c471 (trop_photo), and 6aa51 to 68fb9 (trop_obj_bord). Scripted Hide (223) precedes a target-only default Show (222). The latter undoes the decision the project just made.

[Patch 07](../patches/engine/07-game-quirks.patch) moves the existing skipDefaultShow predicate into addNotebookQuirks. Only these three objects in the recognized English notebooks skip automatic visibility. Explicit Show and capacity logic remain intact. Ordinary checkpoint starts below were clear. Still fill each capacity deliberately and check that the real warnings appear and dismiss. Retire this exception if general activation ordering is established.

## Magical Album

Start with notebook ac and wait for narration to finish. Startup seed 41 except Factory. These runs exercise pointer timing and the game's own win paths. Human difficulty, font appearance and repeated restore fidelity still need review.

| Check | Input and evidence |
| --- | --- |
| Asteroids | In 1a2cb5 open hatch (220,365), wait about 43 s, click (484,260), repeat lower rail clicks near (489,360). At 07:04:48 1a54bc sent 900/307 enigme_acheve and Rocket loaded. |
| Woodlice | In 19fc47 click approaching 19b4a3, 19759c and 19b231 inside radius 172 of (322,248), allowing 380 ms to rearm. At 07:05:20 7deae sent joue_flash and arrete_check (714 and 715) to 78952. Red reward visible. |
| Scorpions | Seven statuettes, p16, 1a204a. Move cover (361,316), take torch (146,456). Aim about 22 px behind the nearest body (1a1158) relative to (364,315), updating every 233 ms. Two a446b sends of 405 to 19f0ca at 07:04:59 and 07:05:05, then 1a2770 sent 402 to open the sarcophagus. |
| Factory | Startup seed 1998. Early setup during suitcase speech failed. Wait for control, then v1,8,6,5,3 and switch v4 and v2 on parcel Shows per [delivery notes](album-laboratory.md). zone_acheve from 19e06e, 19fe78 and 19e393 at 07:09:58, 07:10:32 and 07:10:38, followed by 1a2e8d sending 900/479 totem_acheve. |

## Voyage

### Nile with active collisions

Use the Cairo notebook from before the collision bypass. Select ac. In 1a4759 drag the Sphinx print (330,215) to (42,322), open p09 (174,42) and drag from (56,320) to (460,327) in 19f9fa. Follow 19fd87 into 13ffb. Seed 41 at process startup, no reseeding between retries. Crocodile 16b74 and island 1226e contacts really restarted the challenge. One steering attempt lasted about 100 seconds before a hit.

The driver sampled moving object centers about every 190 ms, projected velocity over fifteen 320 ms steps and scored lanes from x110 to 530 at 10 px spacing. Limit moves to 20 px per step including the first. Mouse y115 puts the boat near y133. Hold x124 while the large island sensor approaches (center y below 550 and bottom y greater than boat y minus 35). The sensor matters before the island looks dangerous.

At 07:12:54 timer 8da17 scheduled 140000 ms. At 07:13:44 1041d fired. At 07:15:14 8da17 sent 900/954 GagneJeux to 13ffb. Beach 1a0874 followed. Exit (618,449), confirm (285,299), then 1a15d4 consumed 900/8 at 07:16:07. A fresh process resumed 1a0874 at 07:22:27. This closes the isolated river test. The [earlier ending](voyage.md) still used assistance.

### Submarine and saved prints

From the Gulper checkpoint in 1a2135, check the labelled photograph on paper first. Pull the neck from (514,342) to (477,349). Six ok down messages (1215) and an attack from 1fa50. At depth pull back from (476,345) to (553,348). Drag patches from (142,404) to about 14 px above each live crack center. The log includes 57 Hide sends from 1d909 across the dive, including repairs at 07:17:54 on ascent. Seven 1214 ok up sends from 1bbe2 to 1bcaf, last at 07:18:35. Surface visible again with three red lights. This checks travel and repairs from a saved photograph, not acquisition of a fresh photo on the same dive.

A print left on the page survived the Cairo reload and could unlock the river. Moving it into the margin before saving gave a different result. With saved name and bitmap present, 1a4759 on reload had 1a2424 photo1 hidden at (326,215), size 130 by 75. Parchment 14024 and card 170c2 were at (18,223) and (14,216). A Gulper print moved to the margin also shifted and clipped. A dark oversized rectangle obscured part of the Caracas spread. Check slot identity, visibility, loaded bitmap bounds and parent-relative position before and after the restore scripts. Keep these separate from the warning fix.

### Caracas

Follow the [GameBoomers route](https://www.gameboomers.com/wtcheats/pcUu/unclealbertfabulousvoyage.htm) from the five-parchment notebook. This save inherits the earlier assisted route. No chest combination entered in this trial.

* Archives p32 (495,445), 1a4759. Pull the drawer handle from (237,168) down to (238,274) in small steps. Click and release (236,220) to create golden scarab 45d0c0, drag (212,253) to (600,301).
* Click mask 62e03 at (520,387), move blue 17cea from (508,388) to (51,330), click (540,322) and carry green 1cf15 from (518,328) to (603,385).
* Caracas p25 (342,444), 19e81e. Wait out narration, operate 18467 near (181,193) and wait ten seconds. Move the cream record away. Drop green near (182,201). It landed at (218,236), so center it again at (184,204). At 07:16:35 6c927 sent 1513 put_disk to 1c2a1.
* Move the beetle off and back onto the belt (163,373). At 07:17:04 847d7 sent Play to 7cd38, then 11b06 sent 501 and 502 to d3803 at 07:17:10 and 07:17:15. The toucan appeared over the chest. A late click missed. After departure, 2d00e kept sending 1860 out_scene and the bird reached x=-10287. Restarting the belt alone did not recall it on that attempt.

Reopen p32 then p25, wait for page animation, check the actual beetle position and replace it on the belt. At 07:23:24 a single click (430,106) about 13 seconds after placement reached d3803. Follow 31432 sending 1902 pre_fly_away. Starting at 07:23:29, repeated 1860 from 2d00e scheduled timer 2e5c8 **813 times** during that minute. It finally triggered at 07:23:46 and again a second later, sending 1903 time_out_scene. Scene 1a3a56 was present by 07:23:49.

Check the contact update in runtime.cpp and TimerMessengerModifier::consumeMessage in modifiers.cpp. Repeated Execute cancels a pending timer and starts it again. Compare an authored continuous boundary detector driving a one-second timer with a first-contact detector on retail, including movement parallel to the edge. Capture contact and fire counts before changing either globally. The single-click result cannot establish whether the second click on the previous attempt mattered.

In the Amazon wait until the case closes. A click during speech failed. Click 409387 chrysalide (102,115) to start 410525 chenille, then drag 40a078 bouffe from (235,215). It resets on release. Without steering, 3f180 sent 2113 to 28bbc at 07:25:19. A straight drag to the bottom right also ended in a spider attack. Five more timed attempts through (205,254), (363,255), (355,375) and (494,375) produced five 2113 sends. Next try moving roc1 (40f02a) out of the corridor to block a spider and steering relative to live positions instead of fixed delays.

## Mysterious Island

Save separately in Gallery C (a5baf), Third stele fragment (19e2d4) and Triceratops (7bce0). Exit at (618,449), answer at (293,274) and (383,271). Check 254 End_loop_sauve then 1a15d4 consuming 8 at 07:07:57–58. Copy each resulting profile into a fresh process. All three resumed their respective scenes at 07:09:46. The dinosaur still extends beyond its right card.

From the restored Triceratops select the lab (531,441), drag (610,170) to (323,337), X-ray and use the pipette (124,147). No more input needed through 18ece6 and 10a153 quitte2 go_generique at 07:13:44. This tests the conclusion after restore. Gallery D still lacks a matched retail comparison. Keep the [slow restore case and comparison limits](sequel-launch.md#restore-race-reproduced) open for the full suite. No new D exception.

## Release check

Patch series comparison and generated API check passed. Rebuilt Windows x64 player `4fb8c2c81d9d` (SHA-256 `e4e068b5359ada4bfd65c5f51e86215a8d5581f9541e4061e9414bc1b1158588`). Clean launch checks passed on all four directories. All three private Albert previews passed their smoke checks and now use that build. The full regression suite is still outstanding.

## Follow-up, 19 December 2026

### A photograph in the margin

In Voyage, leave a Sphinx print on the archives page, then drag it from (330,215) to (42,322). The original Phase 4 build left the visible clone at (78,342), size 130 by 75. Saving there and cold-loading the same profile on the corrected diagnostic player produced a visible 40 by 23 print centered at (20,316). The hidden 1a2424 at (326,215) is also present. **A static GUID alone cannot distinguish the prototype from the loose copy.** The earlier observation of a hidden object did not establish a lost save. From this old save, open p09 and drag (20,316) to (460,327). Scene 19fd87 led to the Nile at 07:50:14.

At 07:48:34 on a separate Five parchments reload, 1a3b9d tr_cardass_unit sent 900/136 scale_image to 1a2424 with Object 1a2d70 (echelle). Modifier 1a3e07 needs its current value. A probe in ScaleBitmapModifier::consumeMessage reported absolute mode 1 and points stepping from (120,69) to (40,23) in nine steps. 1a501b sends 116 to refresh, and 1a5125 displays the result. The old code ignored the object and refreshed a full-size print over the book.

[Patch 04](../patches/engine/04-hoologic.patch) now reads one variable reference before the existing point/scalar conversion. An expired object, structural or non-variable modifier does nothing. This leaves general message payloads, other plug-ins and the save format alone. No asset conversion. The oversized dark area on Five parchments shrank to its frame. One stored photo was itself very dark, so this is a geometry check rather than a guarantee about every capture.

With the change active, dragging to the margin ended at (33,316) with 40 by 23 pixels. Save (900/8 at 07:49:18), cold-load, drag the thumbnail at (20,316) to (340,168) and check its size again. At 07:52:34 the visible copy was (340,169), 130 by 75, and save ran again at 07:52:36. A second cold process showed the same copy at (340,169), 130 by 75 at 07:56:39. The horizontal snap to the card on reload is observable. Retail placement has not been compared.

### Page capacity

On an isolated copy of Five parchments in a297b, repeatedly click the camera (232,459), move over the map, wait and shoot. The probe logged eleven 1a3af4 Save Bitmap calls. At 07:52:07 6a3f9 sent explicit Show (222) to 6c012 trop_obj_page, 7e164 sent 219, and 6f10f sent Hide (223) at 07:52:08. This recurred on further attempts. This checks the page-full message, not the distinct total-photo or margin limits.

### Four trips through the Amazon

The gameplay run used the previous normal-speed diagnostic player with the Five parchments save, seed 41 at startup. The later thumbnail fix was tested separately. The route inherited the older river assistance. This time the chest stayed untouched until the game showed the digits.

* Let the record player finish lowering. It took about 25 seconds here. The cream and green discs can occupy the same spindle. Move both away if necessary, then put green back alone. If the bird goes offscreen and the timer keeps restarting, turn to p32, return to p25 and replace the beetle. Click the toucan once near (431,106) when it settles. This took retries. On the successful attempt the click arrived at 07:57:03, 2e5c8 triggered at 07:57:13 and 07:57:14 and the probe saw 1a3a56 at 07:57:18. This was during a build, so do not assume a fixed timeout or a reliable transition at every frame rate.
* Once narration finishes, put the rock (40f02a) at **(161,266)** just above the long lower-left log. The other placements I tried left the lower spider a clear route or trapped the caterpillar at the upper obstacle. Wait for both spiders to retreat between attempts.
* Start at (103,114). Hold the yellow leaf (40a078) by its center. Follow the caterpillar, not a stopwatch. Guide it right to (218,169), down to (217,272), right through the gap to (354,258), down to (351,374), then right to (505,375). The last successful run advanced the pointer when the caterpillar center was within 13 pixels of each waypoint. If it sticks at (201,220), pull right to (232,222) before going down. From (221,250), pull down to (215,273) before moving right. Re-grab the leaf where it actually rests. Clicking the cocoon too early between runs can miss it entirely.
* Count **3dd72 eating** sending 900/2113 to **1de48 sound_chenille_mange**. The spider uses the same event number via 3f180 to 28bbc for a loss. Four successes at 08:03:13, 08:03:49, 08:05:21 and 08:05:49 advanced ceb7a. The last run reached its last cel at 08:05:53. The bottom-right leaf showed **0762**, top to bottom.
* Return via p25 (342,444). Starting at 0000, click y299 at x394 seven times, x406 six times and x418 twice. At 08:06:26 12a41 hid the digits and sent Play to 1a2e5 with label (3,997) open. The bottle and parchment were visible. This confirms the clue and chest together. Inputs were automated from live coordinates. No puzzle skip, forced victory or game-data edits.

### Album cross-check

Use [Dragon delivery](album-camera.md) in a fresh copy with the same Bitmap change. In 1a2af6 the visible photo was 130 by 75 at (186,174). Drag (182,148) to (43,118). At 08:09:40 1a2424 was 40 by 23 at (44,126). Click p19 (433,42). The thumbnail retained its size and center in 1a2cb5. Dragging from x22 missed. At 08:10:34 Mouse Down at (44,126) hit 1a2424. Drop at (448,136). At 08:10:37 8485d sent 900/650 to 84f3b jaune_mt and scene 527c1 appeared. This verifies the restored photo, margin transfer and yellow reward. It does not establish all Album inventory placement or human timing.

### Updated Windows verification

The [API inventory](implementation-api.md) and clean-build comparison agreed on eight patches and 27 files, digest `744e2ecae279909dd2d6b69f2c478d375aec44fdbf390d4a0aab4be66f944cbe`. Windows build `1abe28b23818`, executable SHA-256 `5c502825831c666815c160f6e6b8fdb2a10d6f90f919e3d9c9d6d809fc24e53d`, passed the four-directory check and each of the three Albert preview smoke tests. All three previews were activated with existing media and profiles preserved.

## The toucan and the boundary flag

19 December 2026 · [Earlier trace](#caracas) · [Checklist](../CHECKLIST.md#4-outstanding-gameplay-work)

**Correction to the earlier diagnosis.** The project asks for first detection. ScummVM interpreted that bit backwards. The repeated timer resets were a consequence. Changing how all timers handle a second start would contradict the retail Windows code.

### Reproduce the static check

English Windows Voyage, VOYAGE1.MPL SHA-256 `e918fd51d28e2950d7a95ca3d3ca55b039815f37dd3c2f25111050409b6da06e`. In the toucan definition find the little-endian 0x2f8 revision 1002 record at absolute 0x5c6e76 (GUID 2d00e at +14, out_scene). The flags after the name are 0x1ec0. All four edges, complete exit, 0x0080 and 0x0040. Next is 0x2e4 at 0x5c6efc (2e5c8), execute 900/1860 and send 900/1903. On the earlier run the moving bird repeatedly restarted the same one-second deadline after it had already left the screen.

Use Ghidra on RESOURCE/BASIC.X95, Windows PE32 x86, SHA-256 `fcd892715608118b0e926d96209ac8c8986909c991fd8a91a187f72d1485ed6b`. Addresses below are hex RVAs, image base 10000000. This is static analysis of the original library paired with ScummVM observations. No Windows 98 runtime capture.

| Entry | Observation |
| --- | --- |
| 1bc00, 1c046 | The boundary modifier dispatches to the loader. Its current-format branch copies the flags word to instance offset 0x0c. |
| 1f184 | Flag indices count from the high bit. Index 8 is 0x0080, index 9 is 0x0040. |
| 1d747, 1cc92 | Activation clears the contact bits at +0x66 and records position. The detector builds four edge bits. Index 9 gates direction checks. With index 8 clear, any matching contact can send. With it set, at least one active edge must be new relative to +0x66. Save the mask and send via 1d26c when eligible. |
| d2e0, e1e4, e0e6, e05b | timemsgmod receives Execute, copies the message and sets the deadline at +0x7c in 60 Hz ticks. A second Execute writes a new deadline. The update path checks it before dispatch. |

[Data flag](../patches/engine/02-script-and-data.patch) and [loader](../patches/engine/03-modifiers-and-saves.patch) now map 0x0080 to kOnFirstDetection. Runtime::checkBoundaries already compares against currentContacts. No timer, speed, scene, or GUID exception. The existing movement filter remains in place. Check projects without 0x0040 separately before changing that filter. A small editor control would move a child completely past one edge, continue moving, return and cross again. With 0x0080 expect two reports, with it clear expect repeats during outward travel. Test an additional edge while already outside the first.


### Two departures at normal speed

Use independent copies of Five parchments, which inherits the earlier assisted Nile crossing. Repeat the [green record setup](#four-trips-through-the-amazon) and wait for the bird to settle. The diagnostic player used automated mouse input at 1x. Setup included missed drags and repositioning. In each run one click at (431,106) hit d3803. Each log has exactly one 2d00e post. No forced transition or clock adjustment.

| Seed | Click | 1860 and 1000 ms schedule | Trigger and 1903 | First sampled Amazon frame 1a3a56 |
| --- | --- | --- | --- | --- |
| 41 | 10:54:01 | 10:54:05 | 10:54:07 | 10:54:10 |
| 1998 | 10:56:08 | 10:56:12 | 10:56:13 | 10:56:15 |

These are wall clock log stamps rounded to seconds. The test checks message order and multiplicity. Recheck other boundary users during full replays.

## Filling the notebooks

English Windows, separate throwaway copies of Dragon delivery, Five parchments and the Island cabin. These pointer runs used the preceding thumbnail fix before the boundary change. Keep backups. **Extra shots can reuse a filename and put an earlier picture at risk.**

Repeatedly select the camera near (232,458), or (205,458) on Island. Move onto the page, pause, shoot and wait for development. For the margin test drag developed prints from near (332,215) to alternating edges x32 and x604 at different heights. To stress the total, move to another page whenever the current one refuses a shot. Keep the pictures. Do not use a single page or count bitmap files as a proxy for occupied slots.

| Game | First observed page Show → Hide | Margin Show → Hide | Save Bitmap deliveries across the run | Last filename suffix |
| --- | --- | --- | ---: | --- |
| Album | 10:38:43 → 10:38:43 | 10:42:27 → 10:42:28 | 67 | photo51 |
| Voyage | 10:54:56 → 10:54:57 | 10:43:36 → 10:43:37 | 59 | photo40 |
| Island | 10:39:41 → 10:39:42 | 10:42:17 → 10:42:18 | 82 | photo40 |

Page messenger 6a3f9 shows 6c012, timer 6f10f hides it. Margin messenger 6d0b2 shows 68fb9, timer 6b7d3 hides it. The startup Hides were excluded. In Island a rejected print hung over the right margin, still 130 × 75 at (575,270) at 10:48:37. On revisiting 1a3e32 at 10:55:02 the sampled visible photo was 40 × 23 at (20,261). This does not identify the same clone. Compare a single failed drop, page turn and cold reload with retail before changing clipping or snapping.

### Why the total warning is still open

None of the three runs showed 6c471. The delivery counts include reuse. Voyage and Island had files 1–40. Album had 1–40 and 51. The last write times of the final files matched the last searches at 10:57:38, 10:58:34 and 10:56:01 respectively. Repeated completed searches took 40 calls in Voyage and Island. Album took 51 and logged 280 indexed occupe errors over 28 such shots. Check whether a fresh Album profile also has only 40 occupancy entries. Island also logged 16762e afficher proxy assignment failures during page changes. No claim of a lossless round trip.

Trace the English Windows [Voyage MPX](voyage.md), SHA-256 442db6cf31e568c97d02efd4cde8674be8c02be1fb1f4c9f2e31652a9f80524d. Absolute offsets below. The other games share observed dispatch patterns. Verify their exact scripts independently.

* At 0x2ac46, mouse event 302 invokes 2c5de. It checks both page layers, liste_photos.nom.count and the viewfinder. For the photo check, 0x2ae0c allows count <= nbre_max_photo. Only count > maximum at 0x2b05c sends 900/884 (trop_de_photo) via 0x2b0b4. Page overflow uses 900/856. These are different branches.
* Timer 10b0e7 sends 900/656. At 0x29180, 105a87 increments v_int and tests **strictly less** at 0x292e4 before reading liste_photos.occupe at 0x29368. Finding a free slot and reaching the upper bound both send 900/657. At equality the latter path skips the occupancy check and write. If Messengers 10b190 and 109ab1 test > and <= respectively. The second sends 900/655. At 0x29830, 19f3cc builds the photo path with v_int, then 1a3af4 handles Save Bitmap. This explains the repeated terminal slot without assuming a broken warning renderer.
* In the same BASIC.X95 identified above, RVA 2208b dispatches comparisons. RVA 24ca0 implements d4, d5, d6 and d7 as <=, <, >= and > for both integers and doubles, matching engines/mtropolis/miniscript.cpp. Do not change those operators or impose a global 40-file limit.
* Next use distinct subjects in the last two slots of a clean notebook on retail and ScummVM. Record nom.count, occupe length, v_int, maximum, event 884, last-file hash and both visible photos before and after one extra shot and cold reload. Delete an earlier shot and retry. If retail rejects the extra shot, compare list initialization, growth and restored lengths first. If it reuses the slot too, consider a separately reviewed game safeguard.

### Windows verification after the boundary fix

Build `fb5ee1fb74f5`, executable SHA-256 `185310062e8c76fc5d5678815e8b2c0a71f950385094edfc0c7e41bf00ce0b5b`. The clean-tree comparison and [API inventory](implementation-api.md) agree on digest `16a01aae6440b1b24d33584ad21f74630acb5598c90e2d22e69aca8005023818`. The same executable launched all four titles. Each Albert preview passed its own clean-profile smoke test before activation. Full regression playthroughs remain separate.

## The original Windows notebook

19 December 2026. **Partial retail comparison.** Two clean English Voyage runs entered a name and wrote native saves. The loading bar over the first spread kept cycling before the bell and camera were usable. Neither run reached the last photograph. No retail overwrite, warning, placement or deletion result can be inferred from that screen.

* English Windows VOYAGE.EXE SHA-256 `2fd16dd167c64138fa6b59d9707391b2e99729bd4b3a4d725f36234a7fffe254`, original ISO `db6bd22438dc3d884b5d277a4c0cb2cb5f3e5b8363d92e35c1b042e138b4792e`, mounted read-only. No project or player edits. Used a private Windows desktop and local copies. Without QuickTime, the player reports the missing dependency. Extracting the disc's components into the working directory got past that dialog but stopped in combase.dll with 0xc0000602 even without optional OLE and MCI files.
* Both successful starts used the [French package](sequel-launch.md#french-automatic-package) QTIM32.DLL `cbfe4a5f1bb43c668024ad283fe3441ad11bcf0baa95587ae4fea4de2b08198f` in place of the disc DLL `94da07c0326f586f25368754f77dba797f37366da2b0d60f5e17d609a1f485eb`. Both report 2.1.2.59. Treat this as a compatibility environment. No installer or VM. The retry used a shorter directory and ten empty photo directories. Send characters to the visible Edit child, then click (530,268). Capture the 640 Ã— 480 child client area. PrintWindow sometimes gave a black frame where BitBlt showed the game.
* Both runs produced a 1,166-byte photos1.dat. The last ListMod name begins at 0x3b4, GUID 105469 at +16, Boolean type 9 at +40 and count 40 at +54. The list at 0x234 is the page index, GUID 19ffe6. Both begin with 40 entries. The name list at 0x3c starts empty. File hashes differ, compare the decoded fields.
* In a clean ScummVM Album run, select the first notebook, enter a, b, Backspace, c and select again. The game advanced to the film and created sauve1 and photos1.dat. The mTSV list headers show 40 Booleans in occupe, 40 integers in page and zero names and indices. Dragon delivery also has 40 occupancy flags. The 41â€“50 lookup failures cannot be attributed solely to an old checkpoint.
* Compare the [Voyage slot search](#why-the-total-warning-is-still-open) with both English siblings. The following offsets are absolute. Filter on 105a87 (900/656) and 2c5de (302/0).

| Project and SHA-256 | Search / strict less / occupancy read | Shutter / less or equal / greater / send 884 |
| --- | --- | --- |
| album412.MPX `f0c3f1033f432cefd7029e3d2e1845b14862e644557086bab640d9b131961a94` | 2886a / 289ce / 28a52 | 2a8ae / 2aac4 / 2ad14 / 2ad6c |
| ile_myst2.MPX `33c5e9d530ce67c8f37d23785b048fbf3893353304be1ab9d9eebbb33fe9b137` | 297f7 / 2995b / 299df | 2b40b / 2b5d1 / 2b821 / 2b879 |

The same comparisons occur in all three projects. The [later native experiment](#the-fortieth-photograph-in-retail-voyage) resolves the Voyage comparison. Album and Island still need their own native checks.

### Confirmed overwrite in ScummVM

On a disposable Island Cabin checkpoint with the preceding engine, take pictures while turning through the cabin, volcano and later pages. After 40 files exist, stay on a page with space. Select the camera (205,458), aim at (212,143), click and wait five seconds. Repeat at (435,179). The SHA-256 prefix of photo39 stayed 7bfe0a6ce20e. For photo40 it went from 8cfcbba89369 to 8bd68e41d21c to 7424a3fb6d86. This establishes replacement of actual bytes. Neither the total-limit logic nor Bitmap file handling changed in the cabin fix.

## The weight of a cabin photograph

English Windows Island, ile_myst1.MPL SHA-256 `3cea634aedec67d23082bc28dbe7742039c6c9a19154531c71494b216a21b74c`. Offsets are absolute. The runtime comparison used automated pointer input at normal speed in private Windows builds, seed 41.

1. Start with the Cabin checkpoint, scene 1a3e32. Take only **two** photos at (220,136) and (397,144), reselecting the camera for each. Let each print develop. Turn to the volcano (494,444) then return (376,444). This reproduces the failure without approaching capacity.
2. On return, timer 165f58 sends 900/63. Script 16762e afficher at 0x5c099 removes matching page and index entries, tests occupancy and fills photo_a_afficher. At 0x5c714 it reads liste_photos.poids by index. Assignment 0x5c71e fails with integer type 2 to point type 4, diagnostic instruction counter 78. The old player logged two failures and displayed neither print. A previous stress run had ten failures. The separate plan2 warning at notebook selection occurs on both builds.
3. The temporary compound at 0x5cf96 contains Poids 1658b3 at 0x5d160, a 0x326 point initialized to (0,0). Scanning the English MPL and MPX for standard named variable records finds 28 and eight integer (0x322) declarations respectively for this name and only that one point. The saved list 85c451 contains integers.
4. [Island registration](../patches/engine/07-game-quirks.patch) selects this GUID. [Project::loadModifierObject](../patches/engine/01-runtime.patch) routes that zero point through the existing integer factory with the same header. The correction is confined to the in-memory variable, leaves ordinary point assignments strict and preserves modifier hooks. Retire it if a matching player shows a different type rule or the project corrects the declaration.
5. On the candidate both 130 × 75 prints reappeared at (332,215). Move the top one to (195,257) to see both. Exit (618,449), confirm (293,274), then cancel leaving (383,271). The trace shows End_loop_sauve (254) and 1a15d4 consuming 900/8 at 11:43:59. The two saved page identifiers were both 34. The indices were 6 and 7, with top-left positions (267,178) and (130,220). At 11:46:37 a fresh process loaded both 130 × 75 prints at the expected centers with no 16762e failures.

### One accepted drop and one refusal

From that cold restore drag the print at (195,257) to (36,400). It shrinks to 40 × 23. Drag (332,215) to (604,270). The margin warning 68fb9 appeared at 11:47:03 and 6b7d3 hid it at 11:47:04. The second print stayed full-size at (575,270), overlapping the right margin.

Save the same way. At 11:47:25 the save completed. Pair the page and index lists before looking up positions by index. Index 7 was now on page 41 at (16,389), the accepted thumbnail. Index 6 stayed on page 34 at (510,233), a full-size print extending exactly to the screen edge. The project recorded the overhang before any reload. This explains why a restore-only clamp would be premature.

A second cold start restored the refused print at (575,270) and snapped the thumbnail from x36 to x20 at y400. Both were usable. Grab (552,270) and drag to (378,201), then (20,400) to (201,276). At 11:50:54 the two full prints were centered on (401,201) and (201,277). The first drag preserves the 23-pixel grab offset. Keep the retail snap and clipping comparison open.

There is a separate script mismatch on this margin path. English Island MPX 0x9058, 1a2ef4 afficher, prepares 1a4875 without copying poids. It sends 900/64 and 19e2b0 forwards 900/117. Script 1a005a fails reading incoming poids at 0x16682 before its final v_self assignment. The clone still appears. Compare two different saved weights and test a weight-sensitive destination before deciding what the missing field should mean. No default weight was invented.

### Windows verification after the cabin fix

The same executable launched all four original directories. Windows build `a5c9cb55c02f`, SHA-256 `2c1ef49ecc3591883926cbcdb4fe2c3bf91fedc749eb263309192c8c4af762f9`. The eight-patch comparison with the build tree and API check both gave digest `911bc231ac587e92c650fdd0d4daf24668be4ee6ef98325824c836b0206b746d`. Each Albert preview also passed its own clean-profile launch before activation. Gameplay probes were separate diagnostic builds. These are startup checks for the distributed patch series, not full replays.

## Past the native loading screen

19 December 2026. The [previous native setup](#the-original-windows-notebook) now reaches the playable English Windows Voyage notebook. Use the same original EXE, MPL, MPX, local QuickTime compatibility DLL and read-only ISO. Keep the ten photo directories. In the **disposable native install only**, add byte-identical copies of the disc files under their long names. ScummVM already accepts the short names.

| ISO file | Native working name | SHA-256 |
| --- | --- | --- |
| LISTE_PA.GES | liste_pages | `fe21480521b989be338d233d3f2995bd0d1c6045a55e6d2d088c1bca0bf39159` |
| TEXTESLA.DAT | textes_labo.dat | `59f99ce4f585d0d44b6413e306d69d3d1143add0d104012a5596393e7769f90c` |

VOYAGE2.MPX has the startup-folder reference to liste_pages at absolute 0x285 and textes_labo.dat at 0xce04474. The page list is the likely startup dependency. Both filenames changed together. No edits to the project, player or supplied files.

Enter a new name in the Edit control. At 12:01:36 the player wrote its initial photo file. By 12:03:57 the bell, lizard and tabs were visible. Wait for narration. Use (226,226), (393,183), then (444,130). Let the projector finish and drag the exposed scroll from (325,261) to (608,140). Marseilles opened. Take the camera (248,186). The native player creates extensionless photo1/photoN files with BM signatures. The observed 130 × 75 files used 8-bit pixels and data offset 54. The private Windows desktop showed white paper with captions, so do not use these frames as a color reference.

The woodlice in Marseilles eat prints. One bit through the border and the next photograph reused photo1. The [walkthrough](https://www.gameboomers.com/wtcheats/pcUu/unclealbertfabulousvoyage.htm) also describes this deletion mechanic. Keep the full-book test on other pages. The camera is at (232,458). Let each print develop and check actual file writes.

## Recovering the shared photo weight

English Windows Island. The [cabin type correction](#the-weight-of-a-cabin-photograph) handles prints stored **on the page**. A different script restores the margin. In the same MPX, shared compound 1a4875 at 0xa13a has nine children. Its final field at 0xa304 is indice_page. There is no poids. The script at 0x9058 does supply indice (0x9a57) before sending 900/64 at 0x9b4b. The receiver needs poids at 0x16682 and assigns v_self afterward. A missing-field failure cuts off both operations.

Controlled test on a throwaway copy of the [two-print notebook](#one-accepted-drop-and-one-refusal). Set only the seventh integer in the saved poids list to 1. Keep the page print at index 6 with weight 0. This is a synthetic save experiment. No project or player edits. Reopen the notebook, drag (20,400) to (201,276) and save. Compare weights using indice rather than list order.

| Build | Page 34, index 6 | Margin 41 → page 34, index 7 | Script 1a005a |
| --- | ---: | ---: | --- |
| Before | 0 → 0 | 1 → 2 | Failed at instruction 52 |
| After | 0 → 0 | 1 → 1 | No error |

[The field lookup](../patches/engine/03-modifiers-and-saves.patch) tries actual children first. [Island alone](../patches/engine/07-game-quirks.patch) handles the missing poids of 1a4875 by looking up the saved value in 1a18f4 using the record's own index. No fabricated default. A weight matters when [Bernie's frame](sequel-launch.md#gus-and-bernie) requires exactly 1. This test checks the round trip, not a new solution at that frame.

The early 2c5de plan2 warning came from (316,325) hitting 1a10a5 zone sensible in the notebook scene. Waiting ten seconds after 73ba7 and using just (318,192) then (530,268) selected the notebook without that warning in both runs. Avoid the stray click in the replay. No engine suppression.

### Windows verification after the margin fix

Build `dec7ef44b184`, executable SHA-256 `3ea6a43d6a8a5a5847581a99ae9aadc4da598cbcb23e8b2fc9de1b26bec9abfc`. The patch series matched the working engine and the API inventory check passed. The same executable passed isolated startup checks for Album, Voyage, Island and World Broke. Each Albert preview passed another clean-profile probe before activation. All three active executables match by hash. The gameplay comparison above used a separate instrumented build.

## Editing an Album name

English Windows, isolated profile, instrumented margin build. At 1a3d71 unwrap the first book (102,200), click (108,273), send a, c, Backspace, b and Return. The label read ab. Early in the opening film the save directory had photos1.dat and sauve1 but no users.dat (ScummVM target prefix omitted). A separate process given just those two files offered a blank name. Allow the opening to finish. In 19ead1 click (615,452), then the left choice (279,261) on both the quit and save prompts. The right choice on the first prompt cancelled.

This time all three files were written. The two letters appear at byte 42 of users.dat. A fresh process with the three files displayed ab above the first slot's lower edge. The diagnostic driver sent pointer and key events, so host keyboard layout and text composition remain untested.

Selecting (102,200) on two independent cold starts from the same saved profile reached 19ead1 both times. Both showed the bell on its cord and the sketch on the right. This covers repeated opening restores. Later inventory changes need separate checks.

The fourth run also tested input after restore. The whistle stayed on its cord even after (155,206), while a drag (395,210) to (12,252) did produce a smaller ball in the left margin. The trace showed 79fc4 setting attribute 58 false on 8e5d0 and a later Show, with no observed pickup. In the fresh run 1222bd consumed 900/852, sent check_sonnette (900/844), then 126170 enabled 11b5be. On the fourth run, 126170 never appeared in the trace and 1a10a5 got Mouse Up at (155,206). The 900/849 tutorial handoff was also absent before timeout. Reproduce saving before pickup in the original Album and compare that message chain with a post-pickup save before changing the engine. See [first spread](album-depart.md).

## The fortieth photograph in retail Voyage

English Windows, original player and data as [above](#past-the-native-loading-screen), automated pointer input at normal speed. An earlier helper stopped at 25 shots before a save. Restarted from an empty notebook. Wait for each film to close. Use the camera at (232,458). Cancel a lingering viewfinder there before turning pages. Count files and saved indices, since the white prints can overlap exactly.

| Tab | Aim | Successful shots | Saved page |
| --- | --- | ---: | ---: |
| 480,41 | 110,248 | 10 | 21 |
| 332,41 | 500,188 | 8 | 15 |
| 251,41 | 281,364 | 8 | 12 |
| 174,41 | 437,394 | 8 | 9 |
| 548,444 | 197,306 | 5 | 35 |

Save at 26 and again at 39. Click (618,449), yes at (284,296), wait, then no to exit at (378,291). At 39, only slot 40 was free. Stay on page 35. Hash every file in photo1 after each exposure.

| Shot | Aim | Only file written | SHA-256 prefix |
| ---: | --- | --- | --- |
| 39 | 197,306 | photo39 | 0f7c281c41f316 |
| 40 | 154,169 | photo40 | 33826d479ee796 |
| 41 | 453,143 | photo40 | 6ea4740521746b |
| 42 | 466,342 | photo40 | bf00261dcdd2e1 |

No total warning was observed. The directory stopped at 40 files. The hash of photo39 stayed unchanged. Save again. In photos1.dat, locate ListMod, read the little-endian GUID at +16 and count at +54. The first scalar follows its two-byte tag at +60. Integer entries occupy six bytes with tag, Booleans four.

| List | After 26 | After 39 | After 42 |
| --- | --- | --- | --- |
| 105469 occupe | 26 true | 39 true | 39 true, slot 40 still false |
| 1a0cac indice, sorted | 1–26 | 1–39 | 1–39 and three 40s |
| 19f55b nom, count | 26 | 39 | 40 |
| 19ffe6 page, count including 40 zero entries | 66 | 79 | 82 |

This confirms the [strict comparison in the shipped project](#why-the-total-warning-is-still-open). Preserve the current Voyage behavior. Do not change the comparison operators, invent a total warning or silently redirect writes. [Island](#confirmed-overwrite-in-scummvm) has the same pattern in ScummVM. Album's attempted index 51 still needs its own comparison.

### Cold start with 42 exposures

Close the original player. Relaunch with the same files. Choose the saved name with (318,192) then (530,268). Wait through the film. Page 35 returned with overlapping white prints. Save immediately, before dragging or using the camera. **All three references to index 40 disappeared on resave.** There were 39 indices (1–39), five entries for page 35 and 39 occupied slots. The file photo40 still had hash prefix bf00261dcdd2e1. These are observations across a load and a save. They do not distinguish which operation discarded the references.

Drag (329,221) to (22,250) and (276,186) to (18,315). No visible margin print. Another exposure (441,143) replaced only photo40, SHA-256 prefix 33f42e5fdf7c58. Drag (329,221) to (610,206), save. Page 35 now had six references, indices 1–40 overall, still 39 occupied. No margin record was added. The white paper and private desktop make this inconclusive for drag behavior. Repeat with a known working draggable print before drawing any conclusion about alignment.

For the ScummVM comparison, log the indices as page 35 loads, then save without input. Compare the sequence 42 → 39 → 40 and the untouched file before the next exposure. Distinguish page reconstruction from save filtering. Keep all notebooks private.

## The whistle after a retail restore

English Windows Magical Album. Use the [original EXE](quirks.md) SHA-256 `713826a1b03ea42df2181ac2ab137d5f2f8512b72123e6c5eeeb4b349d4b1ce8`, album411.MPL `fd4b9a00230fe5a3521ffbdb5bc75d9cbf4512d7af7c5d8a619c7e743c80c671` and [album412.MPX](#the-original-windows-notebook). On a private Windows desktop, run a disposable copy of ALBUM/DATA with the disc mounted read-only and the same local QuickTime compatibility files as Voyage. No project edits. The first loose-file run stayed black. The second kept the disc layout and used clicks at (314,274), (320,282), (414,219), (530,275) to get past the opening movies. The test does not isolate which change mattered.

Unwrap (102,200), use the native name control and click the book. Wait for the recorder to close and Tom to leave. As in the [ScummVM run](#editing-an-album-name), open the quit door at (615,452), cancel at (380,252), reopen, then choose yes twice at (279,261) after the prompts settle. The whistle and ball were both untouched. The player wrote users.dat, photos1.dat and sauve1. Start a new process and select the named notebook at (102,200).

On retail reload, clicks at (155,206), (157,214) and (155,206) left the whistle on its cord. Dragging the blue ball (395,210) → (12,252) put a small ball in the left margin centered near (20,251). The spread stayed put. Another whistle click and the second tab (105,43) started a page turn. The native process exited mid-turn. This was a compatibility setup, so the cause of the exit is unknown.

Repeat from the [pre-pickup ScummVM notebook](#editing-an-album-name) using the instrumented margin build. Same stationary whistle. Same small ball centered near (20,251) once the animation settled. The second tab reached 1a3508 with the ball intact. This is a manual route around the tutorial. For Help, collect the whistle on the initial visit before saving. No change to the whistle or ordinary click dispatch.

### The blue ball on the next restart

Pick up the camera at (174,143) then click (480,150). No photo file appeared. Quit and save with the ball still at the left. Start from all three saved files, select the first book, and wait. Scene 1a557a stayed at Please wait even after reset_pos_plat finished. This reproduces the [older inventory failure](album-laboratory.md) without the ladybug.

The missing message is on the clone path. In album412.MPX, 19f0f9 at 0x5dba searches l_page. On a match, 1a15f9 at 0x6556 passes the object record with 900/47 at 0x6e36. The trace shows a send to 12e457 with value 1a2916. In album411.MPL the receiver 1a125b (name at 0xdbc8) takes the source parent. Then 12bc7c at 0x62ac35 assigns the incoming source_clonage.object to the receiver at 0x62acea–0x62ad12, immediately before copying the remaining fields. Parent Changed reaches 12b030 at 0x62baa1. Its 900/55 at 0x62bc13 has an invalid destination. The search never emits the normal 900/51 completion.

### Keeping the inventory reply

The diagnostic run logged a null write to 1a125b from 12bc7c. Skipping null assignments from that script restored the reply. The final [Album predicate](../patches/engine/07-game-quirks.patch) is narrower. Only a null variable assignment from that script to that variable with an existing live reference to 1a4a04 keeps the receiver. The [standard plug-in](../patches/engine/03-modifiers-and-saves.patch) continues to handle all other assignments normally. No messages are injected. This is an Album compatibility quirk. A general ObjRefP rule would need independent evidence.

At 13:39:15 the corrected diagnostic player sent 900/55 to 1a4a04 gerer_sauvegarde_objet. Its 1a2f35 sent 900/51 to the shared scene. The frog page opened with the left-margin ball. At 13:39:32 the same sequence unblocked the [old flute notebook](album-timed-games.md), which opened on the instruments with its ball too. These tests use game-created saves, with automated pointer input. No save edits.

Drag the recovered ball from (20,251) to (241,275) and from (235,278) to (615,333). The full-size ball reappeared between drags. The card settled on the right near (602,294). Save again and cold-load. The second run delivered 900/55 at 13:42:07 and reached 1a3508 with the card in the same place. The flute run reached 1a3a56. All three logs still have a separate invalid destination after 1a4441 receives 900/232 during page entry. No MiniScript errors were logged in those three runs. Do not suppress unrelated warnings.

## Voyage photo counts in ScummVM

Repeat the [native test](#the-fortieth-photograph-in-retail-voyage) on the instrumented margin build. Use a copy of the Istanbul checkpoint. Its existing image file is unoccupied. Verify zero entries in indice and 40 false flags before starting. The five tabs above reached 1a011f, 1a204a, 1a5257, 19f9fa and 1a4d84 respectively. Take 10, 8, 8, 8 and 8 pictures. The last page used four at (197,306), the three retail targets and (441,143). Count 1a3af4 deliveries, then save at (618,449) → (285,299).

In the ScummVM mTSV photos1.dat, locate the big-endian four-byte GUID, skip the two-byte length and name, then read big-endian 32-bit type and count. For these fields type 2 uses 32-bit integers and type 6 uses byte flags. Compare the same four lists as retail.

| Observation | indice | Page 35 references | Occupied | nom length |
| --- | ---: | ---: | ---: | ---: |
| 42 exposures | 42, including three 40s | 8 | 39 | 40 |
| Cold start, save without a shutter click | 39, only 1–39 | 5 | 39 | 40 |
| Next shot and save | 40, one 40 | 6 | 39 | 40 |

The loss is visible **before saving**. On reload at 13:24:05, only five 1a005a duplique_photo receivers consumed 900/117 before the save prompt at 13:24:22. The sixth followed a fresh 1a3af4 at 13:25:04. The last aim was repeated, so the unchanged image hash here cannot establish a different picture. The [retail hash sequence](#the-fortieth-photograph-in-retail-voyage) does. No capacity patch.

Afterwards drag (329,221) to (610,206). The timer ended via 900/134, but the diagnostic object list showed a visible 40 × 23 photo centered at (600,174) and its visible 150 × 100 cadre at (646,206). This separates the frame overhang from the resized bitmap. The equivalent retail drag did not yield a margin record. Do not infer a correct frame position from the white retail print.

The first Voyage process also logged 1a4b2a and 39dc9 errors on exit at 13:21:54, after the notebook had been copied to the new process. The latter logged ba33b reading chemin at startup. These counts verify the photo lists only.

## Windows verification after the clone fix

Build `d0a9bcd95fa2`, executable SHA-256 `347e74ce36226bf3ae6707719f7451f35b382ecc5ae6c841a7ac8e8580ace6d1`. Eight patches matched the release source across 27 files. The API inventory verified 386 entries in 46 cases. The same release executable passed four clean-profile startup checks. The saved-game tests above used separate diagnostic binaries.

## Two replies on Frog

English Windows Magical Album, diagnostic player with the clone fix. On Frog with the ball on the right, wait for ladybug 1a31b3 to stop (here at 270,335), then drag it to 18,176. Save via 615,452 and confirm the prompts at 279,261. Restart the player and select the same notebook. On spread 1a3508 at 13:49:31, ball 12b030 and ladybug 4fdb7 each sent 900/55 to 1a4a04. Handler 1a2f35 ran twice before 900/51 reached 19f692. Drag the ball from 600,294 to 230,280 and the ladybug from 18,175 to 406,311. Both expanded and the insect walked again. The ball kept a square behind it. The ladybug did not.

## Bernie after a cold start

English Windows Island, diagnostic player. From Cinema with the shell on the right go to Beach (405,43). Wait for the film to finish. Drag the shell from 593,285 to 180,150, select the camera at 205,458 and photograph the moving crab without its shell (4a822, here 354,265). The insect and crab tests used object coordinates to time mouse input. Drag the Hermit crab print from 331,215 to 606,148. The thumbnail was already trailing a large border and caption before the save (618,449 then 293,274).

The game's own albert3.photos1.dat, compound 1a18f4, had indices [2,1] (1a0cac), pages starting [41,6] (19ffe6), names [colibri,bernard] (19f55b) and weights [0,1] (85c451). No save edits. Cold-start and go to Skull Point (96,40). Photo1 1a2424 was visible at 600,122 (40 × 23). Its cadre 1a1c7b at 646,154 (150 × 100) was now hidden. Move the hummingbird from 461,171 to 283,131 and drag the restored thumbnail from 600,123 to 502,228. At 13:53:31 [56d7e at MPX 0xd9c26a](sequel-launch.md#gus-and-bernie) consumed 900/147. The bernard and weight-1 check passed, with 900/148 to the print and 68ce8 and 900/188 to zone_photo1. This exercises the recovered weight in gameplay. Gus was not placed in this run.

### What the thumbnail script changes

English Windows Island, ile_myst2.MPX (SHA-256 `33c5e9d530ce67c8f37d23785b048fbf3893353304be1ab9d9eebbb33fe9b137`). During the drag, 1a3b9d sends 900/136 at 0x19eae. Scale Bitmap 1a3e07 receives it and Messenger 1a501b requests 900/116 on photo1. At 0x19f7c–0x19fd0 the script sets the element's cardass.visible to true, then finishes via 900/134 at 0x1a09a. The cardass and cadre are distinct children. The reverse transition 1a5003 clears cardass.visible at 0x17a59 and 19df27 sets cadre.visible to true at 0x19110. This does not establish which mechanism should hide the large border during shrink. Inspect the cadre's own modifiers and visibility messages before changing scaling or clipping.

## Which card did the ball hide?

The [later retail trace](retail-binding.md#the-ball) supersedes the binding correction below. The target was a sound-effect modifier, and shared scene activation now hides the square.

English Windows Album, album411.MPL SHA-256 `fd4b9a00230fe5a3521ffbdb5bc75d9cbf4512d7af7c5d8a619c7e743c80c671`. On 900/119, b0707 init_tr_objet (0x1769c) writes false to local cardass.visible at 0x176f4–0x1776a. The only little-endian occurrence of 128b4c in the two segments is the reference at 0x17770. The ball's actual child is 1309f4 (record 0x62d015), within 12e457. The complementary show uses element.cardass at 0x19f85.

A first diagnostic with an extra visibility trace stopped at the page transition following Attrib Set. Discard that run. With just a probe at the local push in miniscript.cpp, slot zero in b0707 resolved to modifier adc13 (GUID at 0x18cf2), including instance f80 on the ball drag. ObjectLinkingScope::resolve falls back to the name. At modifier materialization the child elements are outside that lookup scope. The expanded ball left a visible 41 × 41 square centered at 191,243.

In hacks.cpp, addMagicalAlbumQuirks uses the existing repairLocal callback. Only the 128b4c/cardass pair already bound to modifier adc13 qualifies. Walk up the modifier parents to the enclosing structure and bind its direct child named cardass, if present. Leave the existing reference intact on a miss. This follows the inverse show script and keeps the reference local to each copy. The original runtime's general lookup rules remain unverified. On load the diagnostic recorded 12e457 → 1309f4, 12f693 → 12d0ba and 12ffbc → 12ee73. Only the ball was selected for this specific before/after comparison.

With the correction, 1a2f35 again received both replies at 14:04:44. Card 1309f4 showed on restore, hid on expansion (223 at 14:05:54), showed on the return drag from 231,280 to 609,293 (222 at 14:06:10) and hid again on the pull from 600,256 to 230,280 (223 at 14:06:19). Screenshots confirmed the square disappeared on both expansions. The ladybug could still be released.

### Windows verification after the card fix

Build `247ba8835ba2`, executable SHA-256 `94e1071274aaab32c3b1f450cea152a005c3935a8ca0da8ef104223b59daaf45`. All four clean-profile auto-detection launches passed on one executable. The release source matched eight patches across 27 files, with 386 API entries verified across 46 cases. Gameplay used a separate diagnostic player. Long replays remain pending.

## Retiring the full print

English Windows. Continue from [the thumbnail script](#what-the-thumbnail-script-changes). In Island's ile_myst2.MPX the 150 × 20 texte child 19f57e starts at 0x1ecae and the 150 × 100 cadre 1a1c7b at 0x1f1db. Messenger 19e189 at 0x1eeaf and montre 1a3f0f at 0x1f658 show them on 900/94. The paired hide handlers 1a3839 and 1a4f78 listen for 900/97. The hide during initial development targets 1a0138 image_vide. Draguer 1a353c sends 900/115 to the actual print at 0x18543. Neither that transition nor 900/136 delivered 900/97 to the print. In the opposite direction 19df27 explicitly sets both visible at 0x19106–0x191aa.

All three players reached 1a3b9d, photo1 1a2424 and cardass 19ed3a. The shared notebook policy in hacks.cpp selects just the two siblings of that card when that script shows it. VisualElement::scriptSetVisibility in runtime.cpp applies their normal false writes and Hide notifications. No change to bitmap dimensions, default clipping, position, other clones or the detector. This is an inferred presentation quirk. Retail placement remains unverified.

| Diagnostic run | Input and result |
| --- | --- |
| Island | Repeat [Bernie](#bernie-after-a-cold-start). Wait for the film to end. Automated pointer tracked the crab at 205,98. The camera prop overlaps this shot, but the game labeled it Hermit crab. Drag to 606,148. At 16:15:08 both children hid. Photo at 600,122, visible 40 × 23, card at 598,122, visible 50 × 30. Border at 646,154 and caption at 646,196 hidden. Drag back to 246,240. Both showed at 16:15:28. Repeat the drop, save and restart. The thumbnail returned, and after the same Skull Point drags 56d7e sent 148 and 188 again. |
| Voyage | From the 42-exposure cold start, select 232,458 and shoot 441,143. Drag 329,221 to 610,206. Same two Hides at 16:15:08. The thumbnail at 600,174 was clear and the underlying page print kept its frame. Drag back to 459,316. Both Shows at 16:15:28. |
| Album | [Dragon delivery](#album-cross-check). The restored full print hid both children on storage. Drag the card from 40,125 after the page turn to 448,136. The yellow reward scene 527c1 loaded. |

## Album slot 51

Controlled boundary test. Copy a Dragon delivery notebook and set just the remaining 39 bytes in its 40-entry boolean occupe list to one in the disposable albert1.photos1.dat. This simulates occupied slots without manufacturing photographs. It isolates the same failure as the [ordinary long run](#filling-the-notebooks).

On 1a2af6 use the camera at 232,458, aim at 396,142 then repeat at 174,277. Each exposure took 51 calls to [105a87](#the-original-windows-notebook) and logged ten failed indexed reads at album412.MPX 0x28a52. The second shot replaced photo51 (SHA-256 prefixes ce1b5a63c1f7 → 455593a9c65a). Both continued past slot 40. Save via 615,452 and 279,261. The game wrote indice [1,51,51], with occupe still length 40. Reopen in a new process. In [album411.MPL](#which-card-did-the-ball-hide), 10c795 afficher at 0x1e8d0 failed twice on the occupancy read at 0x1ec01. Only the original dragon appeared. Saving without another shot gave [1].

The notebook has independent lengths for these lists. Extending an out-of-range read would still leave the strict upper bound unchecked. Avoid altering generic list semantics or claiming slot 51 is safe. See the [later retail check](#retail-album-and-slot-51) for forced occupancy. A natural Album save after shots 41–42 could distinguish a runtime list-growth rule from an original project defect. Back up notebooks before the limit.

### Rejected drop control

Repeat [the Cabin test](#one-accepted-drop-and-one-refusal) with the new hook. The accepted print at 36,400 was 40 × 23 with the small card visible, and both large children hidden. The refused print at 575,270 remained 130 × 75 with both large children visible and the small card hidden. Drag 552,270 to 378,201 and 36,400 to 201,276 without a restart. Both full prints were visible at 401,201 and 201,277, each with its own frame and caption. This is why a screen-edge clamp would be inappropriate. A refused full print can still extend beyond the page.

## Windows verification after the print fix

Build `8c8b8a4d93b2`, executable SHA-256 `47b50feabb723433c4e042271a9d33f923039f7ef3821cb8ef6c9ba2c52a1c77`. Eight patches matched all 27 files of the clean build. The API generator verified 387 entries in 46 cases. Four clean-profile auto-detection launches passed. Each Albert preview passed a separate startup test and its active executable matched the clean build hash. Gameplay used private diagnostic builds. Full replays are separate.

## The dark Voyage prints

Follow the [fourth parchment](voyage.md#fourth-parchment) in English Windows Voyage. This is a retrospective check against the screenshots taken during the original ScummVM run, without retail claims. Across 77 checkpoint BMPs there were eight distinct files. They are 130 × 75, uncompressed 8-bit indexed color. Decode each row at stride 132 without the two padding bytes, look up the palette and compute floor((299 R + 587 G + 114 B) / 1000) per pixel. The two lowest mean values, rounded down, belong to two successive shots through the submarine porthole in 1a2135. Both used 232,459 then 318,250.

| Save Bitmap 1a3af4 | Slot / SHA-256 prefix | Mean / peak / black pixels | Visible subject |
| --- | --- | --- | --- |
| 19:31:03 | 5 / f17ea0693b27 | 7 / 121 / 5588 | Empty water, with a sliver of the porthole at left. Saved name la page. |
| 19:33:37 | 6 / 390d047e23d3 | 34 / 173 / 6 | The gulper. Saved name grandgousier. |

The prints were visible as they developed. Compare the decoded RGB files to the same-size print interiors on the 640 × 480 frames just before each save, top left 266,299 and 266,285 respectively. Mean absolute differences per channel were 1.28 and 2.82 on a 0–255 scale. The water was already dark before saving. This checks persistence of the observed picture, not pixel fidelity against a native player. The current 40-file Voyage test directory had 18 distinct images and none had mean below 156. No brightness adjustment.

## Deleting one of two references

Synthetic alias test, English Windows Island. Copy the two-photo save produced after the [fresh drag](#retiring-the-full-print). Change only the first indice integer in albert3.photos1.dat from 2 to 1. The two page records now point to the same valid image. The unused second slot remains marked occupied. This is intentionally inconsistent test input. It exercises shared references without claiming the game naturally makes a duplicate at index 1.

1. Open the copy and turn from Beach to Skull Point (96,40). The same picture appeared twice, once as a card at 600,132 and once full size at 471,158.
2. Leave the full print for the woodlice. At 16:23:03 Messenger 500f6 sent 900/149. In [ile_myst2.MPX](#what-the-thumbnail-script-changes) 43764 at 0x1ca19 writes false to liste_photos.occupe[photo_a_afficher.indice] at 0x1cb5e. The on-screen thumbnail survived.
3. Save via 618,449 and 293,274. The new lists began indice [1], page [41,…], occupe [0,1,…]. The other reference survived in the page list but lost its occupancy flag.
4. A new process returned to Skull Point without the thumbnail. No 900/117 was logged before shooting. Select 205,458 and shoot 152,137. The file for slot 1 changed from SHA-256 prefix cf34fc445789 to 72020088a3c5.

The explicit clear is in the game script. Do not add engine reference counting on this evidence. For actual repeated maximum indices, check a naturally duplicated last slot separately. Its occupancy flag may already be false before any deletion.

## Two successive Frog restores

On the diagnostic build corresponding to 8c8b8a4d93b2 open the [two-item save](#two-replies-on-frog) in a new process. Both replies reached 1a2f35. The ball and insect cards were centered at 602,293 and 19,174. Save immediately via 615,452 and confirm at 279,261. Launch another process using only that resave. Repeat the two drags. At 16:27:48 the expanded ball was at 234,279 and the ladybug at 420,328. The two small cards 1309f4 and 1a0243 were both hidden. Automated mouse input, no save edits.

## The last pixel of the page

English Windows Island. Restore the [refused Cabin print](#one-accepted-drop-and-one-refusal) in a fresh process. These are diagnostic mouse events in 640 × 480 game coordinates. The small print returned centered at 20,400, its 50 × 30 card at 18,400. The refused print returned at 575,270. The following are object centers, not bounding box origins.

| Grab | During motion | Release |
| --- | --- | --- |
| Rightmost pixel 639,270 | 301 reached 1a2424. At 610,270 the center was 546,270. | At 421,196 the center was 357,196. The 64-pixel offset survived. |
| Leftmost pixel 0,400 | 301 also reached 1a2424. At 75,390 the expanded 130 × 75 print was at 140,416. | At 220,300 the center settled at 285,301. The horizontal grab stayed at the left edge as the size changed. |

From Triceratops, page 7bce0, a press at 553,125 inside the [148-square animation bounds](sequel-launch.md#gallery-d) went to 1a10a5 zone sensible. At 587,144 near the projecting tip there was no 301 to the dinosaur. The center 610,172 hit 97c65, a 25 × 25 object at 610,170. Card 93964 was 44 × 42 at 611,178. Animation 9624f centered at 621,181. On movement to 570,184 then 500,200 the object was 80 × 80 and its 412-square animation shared its center at 598,210 then 528,226. Release at 400,265 gave 431,291.

Both edges allow recovery. The dinosaur is usable from the small object, though its projecting artwork is not a reliable handle. Changing clipping or centering on the animation's bounds would not explain the grab behavior. Exact native alignment is unverified.

## Font coverage in the previews

Run `python tools/check-albert-fonts.py` with the staged Windows build and three active preview directories. Sixteen UA Mono strikes passed, 218 codes apiece. Their bytes and OFL.txt matched all four directories. The test also checks bitmap row counts, fixed advances and visible ink for non-space characters except soft hyphen. See [the font notes](../fonts/README.md#checking-a-build).

Project SHA-256 prefixes (MPL, MPX) were Album fd4b9a00230fe5a3 and f0c3f1033f432cef, Voyage e918fd51d28e2950 and 442db6cf31e568c9, and Island 3cea634aedec67d2 and 33c5e9d530ce67c8.

Scan the six English Windows project segments for Courier New, reading the little-endian point size 32 bytes before the family name and the style byte 34 bytes before it. Album had 11 MPL and 10 MPX occurrences, Voyage 18 MPL and Island 16 MPL. The two sequel MPX files had none. The size and weight combinations all have matching strikes. In Island ile_myst1.MPL the family at 0x119ebc in style_texte_boule2 (3ea75) has size 9 and flags 3. TextStyleFlags::load interprets bits 1 and 2 as bold and italic. With no registered native font, the fallback selects ua-mono-9b.bdf using the bold bit only. No italic face is supplied. These checks cover presence and encoding. Line breaks, weight and exact glyph shapes still need visual review.

## Saving across the last gallery

English Windows Island, ile_myst2.MPX SHA-256 prefix 33c5e9d530ce67c8, ile_myst1.MPL 3cea634aedec67d2. Diagnostic players from the 8c8b8a4d93b2 engine. The first mouse driver polled positions too slowly to solve C reliably. Use it as a save control. Press 618,449 and confirm at 293,274. At 16:35:24 in a5baf, 15fc7c sent 900/58. Both 108722 and 101594 sent 900/254. Handler 161144 posted 900/2102 and 1a15d4 consumed 900/8. The saved notebook SHA-256 prefix changed from db968f016808 to 22ad7f2aa8f3.

For the C to D run, reopen the untouched C checkpoint and use the earlier 55 ms coordinate probe with RNG seed 42 at each gallery. The first steering attempt lost an ant between samples. Resume from its live positions with a missing-sample guard. Use the [gallery route](sequel-launch.md#gallery-d) and ordinary drags. Neither stone nor puzzle state was written by the driver.

Before solving D, repeat the save clicks at a4653. At 16:43:09 Yes sent 900/276, 443ac sent 900/2005 and 15fc7c sent 900/58 to D. No scene completion followed. The save timestamp and db968f016808 digest stayed unchanged. The visibility of the confirmation dialog does not establish that the save completed. In the D segment [0x5c2a64b,0x5fb47b9) both the little-endian 900/254 pair and the ASCII name fin scene are absent. C has the 108722 messenger at 0x59bca35. The missing sender is consistent with the data, but native D behavior has not been observed.

At 16:43:52 the first plate engaged (149bc → 2200). At 16:45:27 a333a sent 2189 and the third fragment appeared. Repeat the same save clicks. At 16:45:41 the request reached D, again without a 254 or 1a15d4 write. The file timestamp and hash were unchanged a second time.

**Two different Yes buttons share the same coordinates.** After the save confirmation, 42667 requests the next prompt via 273. At 16:45:55 drag the fragment 41379 from 345,244 to 597,239. At 16:45:59 turn to the stele with 475,445. The piece is visible in the right margin. At 16:46:17 the pending prompt's Yes at 293,274 sent 277 (quitte_projet) from 3f4c5. The credits ran. The file was still the original C checkpoint. During exit, 15d952 and 3faef reported missing list attributes. This was an exit, not a new save request on the stele page.

**Safe route.** Save in C, decline exit, then play D without relying on a save there. Bring the fragment to the stele page. Dismiss a pending exit question with No (383,271). Start a fresh save there using 618,449. In the earlier continuous run, Yes at 01:23:44 sent 276, then 2005 to 19e2d4, and 6320f sent 8 to the save writer. No at 01:23:48 sent 272. That notebook [cold-loaded with the third fragment](sequel-launch.md#completing-the-stele).

This is a save limitation, not a progression lock. Adding a synthetic 254 would assert that D's game state is ready for serialization. There is no evidence yet that the gallery restores its moving stones or bridge state. Before considering that change, test the native game before and after 2189, including which scene and inventory survive restart.

**Current stele control.** Use the separate Third stele fragment checkpoint with the current diagnostic engine. Discard an early driver attempt that reused the startup input number and failed to open the dialog. With unique input numbers, 41379 was visible at 591,214 at 16:51:24. Click 618,449, then 293,274. At 16:51:27 443ac sent 2005 to 19e2d4, 1a15d4 consumed 8 and the albert3.sauve1 SHA-256 prefix changed from c84fe194014b to 90e9d1ec7acd. No at 383,271 sent 272. This verifies a separate save on the stele page. It does not establish recovery from the failed D save in the same process.

All three preview refreshes passed isolated Windows startup with unchanged build `8c8b8a4d93b2`. Island passed again after adding the D warning to the launcher notes. No engine or detector change.

## Retail Album and slot 51

19 December 2026. English Windows, [same original player, data and QuickTime setup](#the-whistle-after-a-retail-restore), read-only disc, isolated Windows desktop and disposable working copies. The local DOSBox-X package had no bootable Windows guest. These results come from the original executable on modern Windows. No game project or player edits. Hashes below are SHA-256 prefixes.

**Controlled boundary.** In a copy of the retail opening save, set all ten l_outil booleans (1a1baf) in sauve1 and the forty occupe booleans (105469) in photos1.dat. Leave the photo references empty. Identify ListMod by the little-endian GUID at marker +16, count at +54 and payload at +58. Each boolean is tag 20 followed by a 16-bit value. The earlier 40-integer list 19ffe6 is page. An initial trial changed that wrong list and exited during a page turn. Exclude it.

On page 1 select the camera at (232,458), move, then click (396,142). Repeat with (174,277). Both captures wrote PHOTO1/photo51, first 0a7c341092b5 then 08a6ee3ce281. Save with (615,452) and (279,261) twice. Native photos1.dat 65433a24b58c held indice 1a0cac = [51,51], page length 42, layer length 51 and exactly 40 true occupancy flags. This confirms the [ScummVM boundary result](#album-slot-51) with forced occupancy. It does not establish how often a player reaches it.

### Loading a ScummVM notebook in retail

Renaming the three files and putting BMPs in PHOTO1 left all eight books wrapped. ScummVM writes mTSV version 2 with big-endian fields (engines/mtropolis/saveload.cpp, kSavegameSignature). Retail uses little-endian object records. Keeping retail users.dat alone did not produce a usable restore.

For this experiment only, keep a native name and use its empty English Album slot as a structural template. Match the two saved object trees by GUID. For each ListMod preserve the native descriptor, replace the count and tagged values, and set the record size at marker −4 to 72 plus payload bytes. Integer, point, boolean and string tags here are 1, 10, 20 and 102. Strings carry the NUL-inclusive byte length twice. For vectors (16) the test used eight zero bytes then the two doubles in little-endian order. Copy the page integer (19fbd1) and put the original ScummVM BMPs in PHOTO1 as photoN without extensions. Preserve the originals separately.

The first conversions stalled on the loading bar, including a trial using palette-stripped photos. Rewriting the saved path prefix `/album41/` to `/<project>/` and keeping the BMPs intact worked on both Dragon saves. This is a limited diagnostic conversion. It does not prove every object, vector or string round-trips.

* Dragon save bee7da0695fe1acc restored page 21, camera and a recognizable labeled dragon. The 10,978-byte photo1 matched 02c7370edc91a3ea in both directories. Take another shot at (396,142) and save. Retail added a 9,954-byte photo2 and recorded [1,2] on [21,21] with two occupied slots.
* The [controlled duplicate](#album-slot-51) 7f5b0c209409ab60 loaded with indices [1,51,51]. Only the dragon was visible. Two attempts to shoot produced no new bitmap. Retail resaved [1], with 40 true flags and the unchanged photo51 file 455593a9c65a. The metadata loss across restart matches ScummVM. The exact moment of removal remains unknown.

## A woodlouse and two forties

English Windows Voyage, [retail setup](#past-the-native-loading-screen). Restore the [39-shot native checkpoint](#the-fortieth-photograph-in-retail-voyage) with the matching first 39 photos. No edited lists or flags. Select (318,192), confirm (530,268), wait for page 35. Use (232,458) and aim at (421,133), then turn to Marseilles (103,43) and photograph (175,175). Save before the woodlice eat the new print. After the visible bite and disappearance, save again without leaving. Use the save prompts from the earlier run.

| Native photos1.dat | Index count | Pages referencing 40 | Flag 40 | photo40 |
| --- | ---: | --- | --- | --- |
| Before bite a3fcd1ba0279 | 41 | 6 and 35 | false | 582b04ce8c43 |
| After bite eaa03ba6b20f | 40 | 35 | false | 582b04ce8c43 |

The first shot wrote e48605d985b6. Marseilles replaced those pixels. After deletion the next shot at (448,180) wrote 87b6c7f15e24 to the same file. The surviving page reference did not protect it. Compare the [synthetic Island test](#deleting-one-of-two-references). This resolves the natural maximum-index question for Voyage. It cannot tell whether deletion explicitly cleared an already false flag. Keep the capacity warnings in the player documentation. Neither result justifies a generic list extension or engine-managed reference counting.

## Original Windows players, 20 December 2026

I tested the English Windows editions at normal speed with automated mouse input on isolated Windows desktops. DOSBox-X was present. The supplied package and workspace contained no bootable Windows virtual disk. I mounted the original images read-only and used disposable native game folders with the [QuickTime setup](#past-the-native-loading-screen). These are native Windows player results, with no Windows 98 guest or game project edits. SHA-256 prefixes for ALBUM.EXE, VOYAGE.EXE and Ile_myst.exe were 713826a1b03ea42d, 2fd16dd167c64138 and 2fd16dd167c64138 respectively.

### Translating the sequel checkpoints

Start with a copy of a [checkpoint](human-playtest.md). Apply the [native template method](#loading-a-scummvm-notebook-in-retail) to the matching edition. Preserve each native list descriptor. Island adds a photo list 85c451. Rewrite the saved root /voyage/ or /ile_myst/ to `/<project>/` in path strings and keep the captured BMPs intact. Use the up arrow (318,192) and OK (530,268) to select the native test slot.

**Correction to the earlier translation.** ScummVM tag 4 stores x then y, each big-endian. The retail list payload after little-endian tag 10 stores y then x, each little-endian. Reverse all four bytes together. In a Voyage resave the visible card near (35,314) had values 303 and 17 in file order. Reversing only within each half made Island inventory items pile up at the top, hid the dinosaur and misplaced the pressure plate art. Discard those placements. The earlier Album test establishes that retail can read the image, without verifying its position.

### Voyage card placement

The fresh Five Parchments shot on this setup stayed white. Several drags left it in place. I used the labeled **Borneo** print instead. It was visible on the map. This first conversion still had the point error. The following drop, save and reload all ran in retail and the player generated the new position itself.

1. Drag (240,310) to (36,316). The new frame spanned approximately x10 through 59, centered near 35. The large white border disappeared.
2. Save with (618,449), (284,296), (378,291). In photos1.dat a43f73c7af29c1b5, page 41 referenced index 4 at (17,303).
3. Restart the player. The frame extended off the left edge to about x42 on its right, with the image centered near x20. Drag (20,316) to (320,200). The full Borneo image and caption returned.

This is the same inward adjustment observed in [ScummVM](#a-photograph-in-the-margin). Keep the stored coordinates intact. No new snap or clipping rule is needed.

### Island edge grabs in retail

Use the [refused Cabin notebook](#one-accepted-drop-and-one-refusal), with the point correction above. The card at the lower left and the full print extending to the right edge both returned. Drag (639,270) to (421,196), then (0,400) to (220,300). Save with (618,449) then (293,274). In photos1.dat 22c053e87e7c, indices 6 and 7 were both on page 34. Their origins (292,159) and (220,264) give centers (357,196) and (285,301). Both match the [engine trace](#the-last-pixel-of-the-page).

The Triceratops artwork projected across the right card. Dragging (587,144) to (400,265) left the card in place. From (610,172) the same drag expanded the animal on the page. The third object record in sauve1 736f24317a92 moved from page 41 to page 9. The drawing is a poor guide to the hit area in both players.

### Retail Gallery C to D

With corrected points, load **Gallery C** from the tester pack. In Island liste_pages (324873cf95e3e25a), the first ListMod contains 49 strings including empty entries. Slots 19 and 20 contain the C and D scene paths at 0x363 and 0x394. Save in C with (618,449), (293,274). The native page and photo hashes changed from 5ac16b4bc7ac and adb9813d1c41 to 4d2d402edd97 and bac0fc3ca282. Restart the original player. The single stone returned near (202,341).

Use [the gallery route](sequel-launch.md#gallery-c). A private mouse driver tracked the sprites by comparing screen frames. It used the game grid for planning, with no RNG override, object edits or script changes. In C the stone reached (328,248) and the exit opened. Drop the ants at (519,246). Watch for a page turn, two stones and two bridges. Now repeat the save and decline exit at (380,271). Both hashes and modification times stayed at their C values.

For a second control I changed only the converted C save's final page integer to 20 in a disposable copy before launching. D offered the same two prompts, including after stone movement. Choosing Yes twice left both files unchanged (51ad0cc5b709 and adb9813d1c41). This bypasses the puzzle entry and is weaker evidence than the continuous test above.

Back on the uninterrupted C-to-D run, use the ants to push the lower stone onto cell 117, then steer the other across the upper bridge to cell 80. Both held, near (265,341) and (425,245). The fragment appeared. No extra lateral slide was apparent in these samples. The earlier one-cell offset in the engine remains worth watching. Repeat Save and Yes. Both files still matched C, including modification times. Decline exit (383,271). Drag the fragment from (345,244) to (597,239), turn to the stele (475,445), then start a **fresh** save. The hashes changed to 0bed7381a97e and 414d43cf0f3a, with final page 39. A new retail process opened a copy on the stele with the fragment still visible in the right margin.

**Release decision.** Preserve this behavior and warn players. The [missing completion message](#saving-across-the-last-gallery) aligns with retail. Do not synthesize a completion message or persist unsupported puzzle state.

### Album timing and display checks

* **Scale 120.** A series of frames from the corrected checkpoint showed the snail on the scale, a settled **120** and then the Factory. Retail supports the [ordering test](album-laboratory.md) that distinguished 120 from 020. In a separate earlier trial two clicks at (375,218) changed the conveyor corner and then produced a straight section. No complete delivery sequence was timed here.
* **Asteroids.** The hatch at (220,355) and the round door at (484,260) opened. Moving and repeatedly firing at (489,360) took the visible counter from 0 to 2. No ten-hit claim. **Spiderweb.** Dragging the fly toward the spider removed it. Selecting the fly picture at (127,91) brought it back. Both were early conversion trials. Use them only for these local interactions.
* **Seven statuettes.** The private Album process stopped on attempted travel from page 28. For a separate controlled start I set the page scalar in the translated save to 16, the sarcophagus entry in liste_pages. The slab moved at (361,316). The flame could be selected at (146,456). Screen-guided sweeps moved the scorpions, but the tracker also picked up stale silhouettes. No reliable flame offset or double fall established.

* **Woodlice.** The converted checkpoint opened page 28. A trial sending clicks around the playing area ended with native process exit 0xc0000005 before I could measure paired deflections. A control using the original opening notebook with only its final page integer set to 28, without those clicks, showed the suitcase and exited with the same code. This also happened without translating a ScummVM object list. Neither trial establishes the cause or a fault on period hardware.

Keep the [human review](human-playtest.md) open. These checks cannot rate difficulty, manual aim, font readability, audio cues or timing under a normal interactive desktop.

## Forty usable photo slots and a Gallery D save

English Windows, December 20. These two deliberate departures from the original players are confined to the Albert suites in [07-game-quirks](../patches/engine/07-game-quirks.patch). No changes to game files, serialization, detection or the number of flags. Keep backups of older notebooks. The change cannot recover overwritten pixels or reconstruct missing references. Previously damaged notebooks can still have stale references or orphaned files.

### Photo test

Follow the [original slot search](#why-the-total-warning-is-still-open). In OrderedCompareInstruction::execute the optional adjustComparison hook runs after numeric conversion. Restrict it to the known scripts and limits 40 and 51. Search 105a87 stops at 41 so it actually checks and marks slot 40. The guards 10b190 and 109ab1 cut off at 40. The shutter takes its existing warning path if all 40 entries in 1a18f4.occupe are true. The length of the name list alone cannot tell us whether a slot is free. The original comparison survives a failed occupancy lookup.

To find the shutter copies, scan the MPL and MPX MiniScript records for Mouse Up (302) with a local reference named nbre_max_photo. Album has cd28e (album411.MPL 0xeb29), 132061, 18b7d5 and 2c5de. Voyage has 1bb184, 106ae, 2c5de, 5264d, 18417 and a0a62. Island has 15f16, 888536, 106ae and 2c5de. The first trial matched only 2c5de. Album and Island stopped writing via 659 but showed no warning. The second trial covered the other copies. We exercised one shutter per game.

Use private copies with 39 busy flags and slot 40 free. Album and Island used **synthetic occupancy** on Dragon delivery and Cabin. Voyage used the resaved [older page 35 notebook](#voyage-photo-counts-in-scummvm) with a stale index. Input was automated on an instrumented build.

| Title and scene | Shutter | First aim | SHA-256 prefix of photo40 after restart | Resaved indices |
| --- | --- | --- | --- | --- |
| Album 1a2af6 | cd28e | 396,142 | ce1b5a63c1 | 1,40 |
| Voyage 1a4d84 | 2c5de | 441,143 | 6b49ab377b | 40 entries, one 40 |
| Island 1a3e32 | 15f16 | 441,143 | e1134aeae6 | 40 alone |

Select the camera at (232,458) or (205,458) on Island. Take the first shot and repeat at (174,277). Each run made 40 search iterations in total. The second shot sent 884, showed 6c471 and hid it on timer 68021. Put away the camera and confirm Save once the prompt settles. Reopen in a new process, try (398,127) and save again. All three showed the warning with zero search iterations on restart. No bitmap replacement. Each second save retained 40 true flags and one reference to 40. The equal Voyage hash alone is inconclusive because the previous test used the same aim. The dispatch counts distinguish a refusal from another exposure.

For an ordinary deletion, open Voyage page 35 with 39 busy flags, turn to Marseilles (103,43) and shoot (175,175). Wait for 500f6 to send 149 and 43764 to consume it. Now shoot (380,165). Two 1a3af4 writes bracketed the deletion. Slot 40 changed from db97a67d61 to c64ed616ea with no full warning. The second exposure reused the newly freed slot.

### Gallery D test

Compare [Gallery C and the original D failure](#saving-across-the-last-gallery). The first experiment supplied only 254. Modifier 161144 delivered 2102 but the photo loop never finished, so there was still no save. C also answers 65 with 255. In D (active scene and destination a4653), Island now supplies 255 for 165dd4 sending 65 and 254 for 15fc7c sending 58. MessengerSendSpec::sendFromMessengerWithCustomData schedules each reply under the immediate dispatch on the virtual thread. This leaves the original save request and the shared writer in control. Look for both 2103 and 2102 on 19f692, then 1a15d4 consuming 900/8.

Start from a private Gallery C save with only the final 19fbd1 page integer pointed to 20. This is an assisted entry. Use (618,449), wait for the save question, then (293,274). The first save changed SHA-256 prefix 422a9f9e5a to 1ef91d6118. A cold process reopened D. The seed 42 ant driver pushed the stones through 2200 and a333a sent 2189. Save again with the fragment on screen. The prefix changed to 5839ac3be4. These are notebook saves. Do not promise a snapshot of moving ants or partly pushed stones.

A second cold process restored D with 41379 visible at (345,242), 75 × 77. Drag (345,244) to (597,239), then turn at (475,445). Scene 19e2d4 showed the fragment at (591,214), 29 × 30. This verifies a usable reward after reload. The earlier retail result and advice still apply to original players.

### Windows verification after the save fixes

The clean Windows x64 player e40519ab998f (executable SHA-256 79914f360132b40bb0d7ec6ddc2feadae4c07f104a265afb566a0a3a2107d2a9) auto-detected and launched World Broke on original data and all three Alberts from separate fresh profiles. All Albert preview smoke tests passed. The eight patches matched all 27 engine files in that build. The regenerated [API inventory](implementation-api.md) covers 390 entries. The gameplay traces above used the separately instrumented player.

The [Woodlice checkpoint](human-playtest.md) opened 19fc47. A circular click stress test logged 448 inputs on that scene and the player remained live. The driver attempted 1,200 clicks faster than the probe consumed them. No reproduction of the native Windows crash here. This does not measure paired deflections or human difficulty. No crash quirk added.

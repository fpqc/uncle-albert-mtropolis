# Phase 4 gameplay checks, 19 December 2026

[Checklist](../CHECKLIST.md) · [Build and media layout](../README.md) · [Quirk register](phase-2-audit.md)

## Test boundaries

English Windows, original files, isolated copies of checkpoints, normal game clock. Input was automated. Private diagnostic builds expose scene IDs, object positions and pointer input. No progress flags, disabled hazards or speed changes for the interactions below. Later checkpoints can inherit earlier assistance. These are separate trials, not one continuous playthrough. Audio requests are visible in the log but the dummy audio driver cannot establish how they sound. Times below are local log times. IDs are hexadecimal, message pairs decimal. Coordinates are in the 640 by 480 game view.

## World Broke first

Verified all five original hashes with the launcher before reading the external game directory. Used the consolidated engine before the Albert-only warning change below. Ran twelve fixtures independently from copies of the restoration reference saves at 1x. Use the [separate restoration project](../README.md#the-day-the-world-broke) for the fixture inputs and validators. Allow 12 seconds after each route. No edited MPX, imported media or replacement save in the public tree.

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

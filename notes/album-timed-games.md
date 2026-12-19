# Magical Album timed games and rocket

English Windows, [same pin and coordinate system](album-progress.md). Use 640×480 game coordinates. Run names below refer to private .private/depart/runauto<name>/startup.log and adjacent frames. Use the [page guide](https://fr.wikipedia.org/wiki/L%27Album_secret_de_l%27oncle_Ernest#Liste_des_pages_de_l%27album) as an exploration metric across runs.

## Human test log

Run `Album Playtest/Tester checkpoints/<folder>/Start.cmd`. Select the first notebook (ac) and wait about a minute. Each launch copies albert1.users.dat, albert1.photos1.dat and albert1.sauve1 to a new trial on Y. Keep the trial's playtest.log. Ordinary Play.cmd uses separate saves and ordinary RNG. Never distribute these files.

| Folder | Entry and action | Record |
|---|---|---|
| Asteroids | Unassisted space base save. Click (220,365), wait for Help, click (484,260) and let the hatch open. Move along the bottom rail and fire repeatedly. | Best streak, collisions versus resets, whether ten opens the rocket. |
| Woodlice | Unassisted 09-B entry after five flute rounds. Timing starts on entry. Click rocks to protect the insects while they eat the wrapping. | Can you redirect rocks reliably, does progress reverse, is the exposed reward draggable? Human win outstanding. |
| Rocket | Unassisted post-asteroid save. Clear the reel and pendant from the pieces. Build from the feet up. | Does the chart label the pendant and slide away? |
| Dragon photo | Unassisted save on Frog with camera collected. Click p21 (478,41), wait about 50 seconds, use camera (232,459) and click the target. | Does the dragon enter fully? Can you take, move and reload a recognizable photo? |
| Red statuette - recovery test | Assisted reward on notebook page 1. Try dragging near (395,196). | Does it render, respond and survive another save? Visible restore failed in journal. |

Quit (613,446) and confirm twice at (278,254). Save with the left margin empty when possible. Occupied-margin trial saveplay → fluter stalled on Please Wait. Investigate change_parent 12b030 at MPL 0x62baa1 sending (900,55) through null objet.source_clonage.object at 0x62bc13. Objects may move or overlap on restore. Flute progress before the fifth tune reset on reload, so capture the woodlice page itself. Capture a new trial before starting each subsequent timed activity, including a race if encountered.

## Asteroids at 1x

Unseeded aim reached nine. ScummVM accepts `--random-seed=1998` in base/commandLine.cpp and common/random.cpp RandomSource::generateNewSeed. The trial launchers set it. Timing still affects the sequence. In seedr with untouched media, wait 43 seconds between the two hatch clicks above, then five seconds. Repeat press and release at (489,360) roughly every 45 ms in scene 1a2cb5 until 1a54bc posts (900,307) enigme_acheve. See private asteroid-replay.py. Multiple resets preceded 06-B-fusee. A separate assisted run changed the increment at MPX 0xc4d8d3d on a disposable copy. No score edit was used for seedr or its descendants.

## Woodlice and red statuette

Replay all five demonstrated flute sequences (licer). At 1x in wood, stone 8455 received mouse down and sent change_angle (900,376). Scripted clicks around the ring failed to protect enough insects. MPX 7deae at 0xf603c6d increments v_mange on (900,178) and advances a cel past v_etape (10). Timer 7c156 fires (900,712) into 78deb at 0xf60356d to undo progress toward num_sac. For the assisted test only, zeroed the threshold at 0xf604382 and decrement at 0xf603649 on a private copy. Regular messages advanced to cel 12, flash (900,714) and stop (900,715). Both private media variants were removed.

In unwrap, 7e485 at 0xf5ff2c1 handles completion, sets etat rouge and fails reading global10.bibliotheque.objets.totem.totem at 0xf5ff548–570. [Scene lookup](https://github.com/fpqc/uncle-albert-mtropolis/blob/b5cbcf6ba5202f145cd70303b4c7b700c470d992/patches/scene-child-hotload.patch) ports World Broke hotload.patch into Structural::readAttribute. Load the inactive scene before searching its children. In hotwood the template 1a62eb now receives (900,47) and clones. After Tape drag (323,251) to (17,200), verify fin_tr_cardass, select p33 (550,441), wait for Tape and drag (17,202) to (385,186). The brown mask was draggable. The saved first L_etat is rouge and L_pos is (380,179). With untouched media journal reloads 00-A-1 and totem and sends init_totem and active_drag. Clicks hit zone sensible instead. Compare cel, layer, visibility and parent at fin_tr_objet with the live pickup before counting a persistent collectible.

## Rocket at 1x

Bring the oval dragon from p25 to p20 (455,42) via the margin. The vertical laboratory jewel differs. In the Rocket save drag (192,198) to (67,90). Clear the reel if it covers p4. Starting mouse positions and signed displacements follow. Retry any piece without incremente_ordre before proceeding up that side.

```text
piece  x   y    dx   dy
   11  257  239  152   18
   12  128  263  312   19
    7  179  237  223    9
    8  155  126  291  119
    5  271  354  165 -153
    4  136  193  283   11
    2  121  366  296 -191
    3  210  361  226 -190
    9  281  137  110  143
   10  179  345  294  -68
    6  160  373  231 -136
    1  270  104  160   28
```

MPX 0xcce939b gives p11 v_pos_dte (347,211). MPL 1a691a at 0x415eb checks v_ordre and margin per side and posts (900,785) then (900,458). After 12 placements drag (18,63) to (222,182). MPX 17181a dragon.pct near 0xcceb4e5 has v_nom const dragon, v_pos (157,128). Collision Messenger 12f2bd posts (900,262). MPL 15425 at 0x43475 checks name and coordinates, then writes source.element.position (0x4369f–0x436f3). The [element reference](https://github.com/fpqc/uncle-albert-mtropolis/blob/b5cbcf6ba5202f145cd70303b4c7b700c470d992/patches/modifier-element-reference.patch) exposes the structural owner for nested writes. In owner, (900,125) reaches dragon.pct, the label appears, 144a6d plays and 1713f2 sends (900,307). Four seconds later 16fffc consumes (900,640) ardoise_sors but the chart stays put. SimpleMotionModifier::consumeMessage only handled random bounce.

## Leaving the chart

In fly, replay the Rocket checkpoint with private rocket-replay.py. Wait for the incoming chart to finish. Slide 16fa1e brings it in, 16fffc takes it up and out. Each posts events 501 and 502. Read the numbers because the debug log also calls 502 “Motion Started”. The chart disappears but no page change follows. Compare direction, interruption, nested offsets and timing against the original before treating slide semantics as complete.

At album412.MPX 0xccead7a, GUID 1762be has high flags 0x10c0. In Data::BoundaryDetectionMessengerModifier the top bit 0x1000 is set and kDetectExiting 0x0100 is clear. This enables on (900,307) and should send (900,96) change_page once entirely out. Runtime::checkBoundaries tests the exclusive bottom edge against zero. A chart of height h at y = -h has no visible pixels. The old strict comparison misses this final step and the stationary check masks all later frames. [Boundary fix](https://github.com/fpqc/uncle-albert-mtropolis/blob/b5cbcf6ba5202f145cd70303b4c7b700c470d992/patches/boundary-fully-exited.patch) includes equality only for complete left and top exit. Regression cases for each axis with size 10 follow.

| Origin moving toward zero from inside | First partial exit | Complete exit |
|---|---|---|
| 0 | no | no |
| -1 | yes | no |
| -9 | already outside in part | no |
| -10 | already outside in part | yes |

Check single delivery, no repeats at rest and the opposite edges with origin at parent width or height. In edge at normal speed on untouched media, all twelve placements registered, 1713f2 posted puzzle completion at 22:25:18, and 1762be posted change_page once at 22:25:29. This loaded 06-depart_fusee, followed by 06-espace. Exclude both interstitials from exploration counts.

## Planet and shared engine behavior

The flight continued through 06-lune and loaded 06-C-planete (1a2af6) at 22:26:24. The volcanic spread rendered, played Tape and accepted p06 to return to Frog. That makes 15/27 explored (56%), one assisted reward pickup out of seven, zero verified unassisted statuettes. The two reward routes are separate notebooks. An invalid message destination warning during transition did not block navigation.

As a limited measure of reuse, collect unique names from `Modifier <hex> '<name>' consumed message` lines ending the name with Messenger, Modifier or Behavior. Compare seedr from 06-A-base spaciale up to 06-B-fusee and wood from 09-B-combat cloporte through the end against edge from 06-B-fusee up to 01-A-grenouille. Fourteen of the latter sixteen labels occur in the earlier pair. Drag Motion Modifier and Scene Transition Modifier are the two exceptions in this sample. Names can be customized and a message consumption log does not prove the effect. Both Simple Motion and Boundary Detection already appeared before their rocket-specific cases failed. Track tested actions and attribute semantics separately from label coverage.

### Camera blocker

In edge after flight, take p06 (104,42), click camera (177,143), quit and save. The camera trial restored that notebook and p21 returned directly to the volcano. In camera, 759d0 scheduled 50000 ms on (900,72) then posted (900,677) clone_dragon to 8928e. The dragon template loaded and 8c791 received Element Show. Only part was visible at the right edge. Retest without a prior photo.

To isolate the camera, click (232,459) and aim and click (319,225) before the timer fires. Viewfinder works. At 22:30:17, 1a180f posted (900,93) prend_photo2 to 1a47a3 viseur_reel. Compare the spec's Capture record MPX 0x12022, bitmap 19e681. Only sound and Messenger consumed that event. In plugin/hoologic.cpp CaptureBitmapModifier::respondsToEvent always returns false. A black rectangle appeared. One second later image_vide 1a0138 received (900,656), (900,657), then (900,655) place_photo2 from 109ab1. Modifier 19f3cc placer_photo0 (MPX name 0x28f3c) failed reading object, then command 226 was ignored. Log the operand type and reference path there before assuming Capture alone fixes placement. Verify redraw-layer selection with a synthetic image and then require recognizable photo pixels after notebook reload.

## Provenance and scope

The 28 engine patches add 878 lines and remove 85, excluding the detector. Approximate grouping by whole patch, including comments and whitespace, compared to the sibling's patches at 722e066.

| Added | Primary purpose |
|---:|---|
| 316 | Album startup index, merge, SAUVE and Windows clone completion |
| 210 | Bitmap bootstrap, Rotator state, global position, modifier element writing, hotspot, scaling and mToon preload |
| 75 | Sibling references, loop, comparisons, palette ink, point assignment, post-clone show, visibility and boundary checks |
| 83 | Direct or near-direct ports of behavior, list-edit, vector, cursor-element, hotload and movie-stop |
| 125 | Shared text edit and calculated field adaptations |
| 69 | [Slide motion](https://github.com/fpqc/uncle-albert-mtropolis/blob/b5cbcf6ba5202f145cd70303b4c7b700c470d992/patches/simple-motion-slide.patch) adapted from motion.patch with callback owner validation and wider interpolation |

Apply only the sibling developer detector to the patched engine for World Broke. In runworldslide and runworldedge HMI → WNET → share → d → Shared Scene → intro completed without Miniscript errors. Full playthrough remains untested. Remove that detector before packaging Album. Windows build 15a91c81095f passed clean startup and its manifest matches the separate Album detector and all 28 patches. The first four trial launchers passed a dry run copying their three files. The gameplay tests used instrumented dummy SDL players.

## Return to the flute with six statuettes

Start from the green reward and click p27 at (389,441). Let the recording finish. Click the music at (215,250). The first notebook demonstrated 339 then 3398. After two accepted rounds, quit and save. A fresh process with the private replay seed 1998 returned to 09-A-flute magique 1a3a56 but started again at three notes, 741. Do not assume a partially completed melody survives a restart.

Read 237aa joue_flute (690) for the complete demonstration. Wait until the sound stops before the first click and between notes. Pipe n is near (323 + 16n, 119 − 4n). Move off to (320,60) between clicks. Check a9941 rather than Mouse Up alone, and 125401 air_suivant (703). In a failed replay the click at (387,103) went to flute07 instead of flute04. Even a sweep past pipe 1 hit 7. Both MPX images share the rectangle (268,8)–(471,269), at 0xf050778 and 0xf04fc53. The prior highlight was still active. In the successful replay son_flute 121a96 sent Stop, then 44a3b sent cache (275) to 126fa9 before the next click. Allow 3.6 seconds per clicked note in this setup. Fifteen seconds to listen truncated the six-note tune. Retry with 24 seconds. Compare early clicks with the original runtime before changing image hit testing.

### Stone reversals

MPL 8455 at 0x6292d responds to Mouse Down by adding 180 to v_dir.angle and sending change_angle (376). On a separate original-data Woodlice checkpoint, a private driver watched the centers of 19b4a3, 19759c and 19b231. Click if approaching within 172 pixels of (322,248) and inside the page. Leave at least 380 ms between clicks on the same stone. Use the regular mouse path. This test reads live positions and automates inputs. No changes to original files, threshold, timer, messages or score. At 10:21:09, after about one minute at normal speed, 7deae sent joue_flash (714) to 78952 and stop (715) followed. The red statuette appeared. A human win remains unverified.

On the six-reward notebook the first three demonstrations were 741, 7412 and 74128. The fourth played 741288. A replay sampling just 15 seconds saw 74128, then clicked through the final note of the demonstration. After extending the wait the fourth and fifth (7412889) both passed. At 10:29:40 the page automatically changed to 19fc47, 09-B-combat cloporte. Read the notes your game actually plays.

### Seventh statuette

With the same defense on the six-reward route the wrapping opened at 10:30:36. Both 714 and 715 reached 78952. The red eyes were visible. Mouse Down at (323,251) reached 1a62eb totem at 10:30:51. Automatic clicks continued after the win and interrupted the drag, leaving the token at upper right. Disable the driver on 715 in future tests. Quit and save through the two left buttons. The 10:31:10 private notebook contains seven distinct rewards. No merge or earlier assisted state was used.

For a reproducible check on this particular mTSV v2 file, read L_objet_path, L_etat and L_pos as parallel lists of 55 entries. The first two are type 12 with big-endian 32-bit byte lengths. Positions are type 4 with signed big-endian 16-bit pairs. Offsets depend on the save. Here L_etat starts at 0x1099 and the first position at 0xc30. Select paths ending in /totem/totem. These are stored positions, not click centers.

| Zero-based row | State | Position |
| --- | --- | --- |
| 0 | rouge | 446,140 |
| 3 | vert | 161,329 |
| 23 | noir | 251,349 |
| 26 | orange | 204,333 |
| 32 | bleu | 468,132 |
| 36 | blanc | 456,118 |
| 40 | jaune | 267,112 |

Fresh restart at 10:33:14 without the stone driver restored the red statuette at upper right. At 10:33:24 Mouse Down (464,159) hit 1a62eb. The seven records are verified in the same file. Delivery to the final slots remains untested.

## Flute restore follow-up

The [Album clone correction](phase-4-gameplay.md#keeping-the-inventory-reply) reopens the previously stalled save with the ball still in its margin. The flute puzzle's own partial progress is a separate question.

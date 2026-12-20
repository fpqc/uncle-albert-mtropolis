# Fresh notebook runs

## Magical Album · 20 December

English Windows [media and detector](album-camera.md), [scheduler build](scheduler.md#regression-results) with private input and observation hooks. Normal speed, random seed 42, 640 × 480 game coordinates. The driver issued mouse and keyboard events, read object positions and watched message delivery. Seed alone does not reproduce frame timing. No score writes, scene jumps, imported saves or modified media.

### Getting to the chart

* Started with an empty save directory. Typed a, b, Backspace, c in slot one. Skipped the film. Waited out the recording before picking up the whistle. Moved the blue planet from (395,210) into the margin and reached Frog. After the recorder closed (900,227), picked up the camera at (177,143).
* Cellar p22 to Space Base p19 as in the [route notes](album-progress.md#space-base). The key returned to the margin at first. Grabbing at (18,132) worked. Wait for the chains to disappear and verify that the door click reaches 133444.
* At 1a2cb5 the original fixed aim (489,360) reached nine. Steering towards the lowest rock brought the cannon into danger. Held position at (506,360) with repeated clicks instead. Count ten (900,440) messages after the last (900,438), then 1a54bc posting (900,307) and entry to 1a2135. This is an automated win.
* The [rocket checkpoint](album-timed-games.md) hides a prerequisite. We could build the rocket and drop the blue planet onto the chart. We even saw 12f2bd contact 17181a. That object did not solve the chart. Leaving the page reset all twelve parts.
* Visit Stadium p25 before building. Find the oval pendant with red and green stones. Its open spaces passed clicks through to 1a10a5. The left rim at (181,348) worked in this run. The icon landed at (37,176). On return to p20 clear loose items off the parts and place p11, p12, p7, p8, p5, p4, p2, p3, p9, p10, p6, p1. Check for one incremente_ordre per piece. Wait for the chart to slide down.
* Pick up the pendant icon on its drawn outline. From (31,168) the drop at (217,174) landed too low. Move (200,177) to (188,161), then (188,162) to (187,152). The last ten pixels up triggered the dragon caption and 144a6d, then 06-depart_fusee. Match the resulting centre near (220,167) if the grab offset differs.

### The first statuette and the Cave

* Entered Planet through the launch and lunar scenes. At (360,236) the first shot hit 1a1891 and sent Object c9d30. The dragon crossed in front of the print, but the stored picture was scenery. Put that print in the margin. Returning from Space Base preserved the dragon's location rather than replaying the entrance.
* With 8c791 near the lower edge, (469,403) produced the dragon caption, and cd28e sent (900,76) with Object 8e9c5. Moved the cropped picture from (320,212) to (30,213). On p19 dragged (31,215) to (448,136). 1d7367 sent (900,643) and 8485d sent (900,650) to 84f3b jaune_mt. After the animation, dragged the first statuette from (323,251) to (20,200).
* Set the Workshop clock to 10:10. The last two adjustments were (106,386) to (101,372) and (144,375) to (151,375). Collected the drill at (426,253). On p22 selected (98,456) and clicked the [triangle](album-cellar.md) in order with about a second between impacts. Used the known solution without waiting for the snail clue. 15101e sent (900,307) and the Cave opened. Saved there using both left confirmations. Five files including two prints.

### Why the paper vanished

The Space Base backdrop was black behind the print after delivery. The key, photo and other objects remained. With the Cave save, start a new process, open p19, switch to Workshop p13, then return to p19. Before the fix, the first visit rendered the telescope. Departure hid 1a2cb5 and deactivated it. On the second visit ImageElement::activate ran but ImageElement::render did not. The root was present at (320,240), 640 × 480, visible = 0. No second Show. The same symptom appeared on the Stadium and Cellar spreads.

The [initial Hide change](player-binding.md#explicit-hide-before-initialization) treated a scene's automatic Hide like an explicit script command. Unlike the scene children, the root object survives teardown. Its changed default prevented Runtime::applyDefaultVisibility from scheduling the next Show. Mark the engine's default-visibility command in MessageProperties. VisualElementConsumeCommandCoroutine leaves the default alone on that path and still runs the Hide and notification. Explicit commands retain the previous behavior, including a redundant Hide during initialization. This is a shared lifecycle fix with no game or GUID check.

Repeated the same cold restore and p19 → p13 → p19 loop with the change. The telescope, paper, rocket, stored picture and first statuette were visible. Continued from this same save. The [API inventory](implementation-api.md#visibility-and-mouse-routing) covers the change. The clean Windows build abf4ca35a7b6 launched all four games and passed all three isolated preview refresh checks.

### White and the Stadium

* Carried the snail directly from Garden, before the Desert. No Cellar detour necessary. Moved the fossil, placed the four loose pieces and dropped the snail from (35,318) to (304,196). Placed the last piece, took the torch and returned to the Cave.
* The flame expired once. Followed the integer payload sent to a43a8, in this run 7, 1, 9, 5, 2, 6, 3, 4, 8. Entered 1a196d. Switched the light on, selected the camera and switched off again. Used live object coordinates for the shutter. At (458,134) Mouse Down hit 10ea42 and 132061 sent object 10b5fd. Dropped the print from (598,143) to (224,319) in the Cellar. White reward 876d2. Left yellow and white together in Cellar.
* Picked up the frog at (621,330) and carried it to Porthole. Clicked Speedy at (136,251), confirmed object 1f50f and a snail caption. Picked up the watering can. At Stadium the photo went from (599,131) to (450,221) and opened the third reward scene without racing.

### Pond

Used the drill at the Porthole and brought the paper frog from the left margin. Adapted the [platform timing](album-laboratory.md#pond-route) to live coordinates and clicked the frog. At least one reset. The successful crossing included (318,437), (318,363), (205,283), (357,207) and the top row near x=256. Stored blue at (487,152), then saved via both confirmations. Reopened in a separate process with the four BMPs, two index files and SAUVE. The blue statuette and drained Pond returned. The frog still extends below the screen.

### Seven deliveries from the same notebook

Continued the Pond save with the re-entry fix. All subsequent restarts used copies of this run's own saves and prints.

* Moved the butterfly away from Speedy. Took the compass from Pyramid (371,355) and put it on the Scale at (319,246). Recentered it from (350,268) to (314,274). Snail from (42,237) to (311,280) gave 120. The [Factory](album-cellar.md) driver chose destinations from live crate identities. 2dfc6 sent three zone_acheve messages, then 479 and black.
* Got both insect prints on Frog. Dropped the ladybug at (449,319), the cone at (174,153). Code 007, dials initially 408. One click on each gave 519, then five, nine and eight clicks. Watered the flowers and got the brimstone caption. The lower flight path produced 777 and green.
* The five [flute](album-progress.md) rounds started at 664 and grew to 6649289. Read the demonstrations from the messages and allowed about 3.6 seconds per note. For Woodlice the driver clicked approaching stones within about 172 pixels, spacing repeats on each stone by at least 380 ms. 7deae sent 714 at 12:25:26. Red was visible. No scoring or decay changes.
* On p16 opened the slab at (361,316), photographed the scorpion at (228,173). Kept the torch about 22 pixels behind the nearer moving target relative to the pit at (364,315). Two 405s nine seconds apart, then 402. Photographed the mummy at (476,287). On p14 dropped the left print at (193,141) and right at (476,130). Two 159s.
* At 1a363d clicked (336,120). Timer 19fd2e drove the sight via 428. The [poll budget](scheduler.md#scummvm-policy) matters here. A single rim and center pair can produce 16 sends, enough to cross the map in a cardinal direction. Alternate a diagonal toward the upper left (384,187) with (471,172), returning immediately to (440,240) after each move. Click 1a2d39 **inside the right lens** when visible. The zoom reached 1a546d. This demonstrates reachability with input assistance. Check fine control by hand before changing the generic scheduler.
* Saved, restarted, then followed the [delivery table](album-cellar.md#seven-deliveries-and-the-treasure). Yellow was at (360,162). Aim at the square itself on return. For green and black (602,155) missed, but (594,140) and (595,138) worked. Seven 766s. At 12:47:12 script 115e33 sent 800. Scenes 78371 and 7ba2c began at 12:47:15 and 12:47:54. At 12:48:51 the book reopened on 1a546d with animated gold ca206 and reel five. Saved from this page at 12:49:08. A separate process reopened on the same gold and reel with all ten BMP files present.

## Fabulous Voyage · 20 December

English Windows, fresh profile on the visibility fix, private normal-speed input driver, seed 42. Wait for narration before acting. Rang the bell at (226,226), pulled the lever at (393,183), watched for 2069 and used (444,130). Moved the scroll into the right margin and took the camera in Marseille. On the [Harbor](voyage.md#harbor) first attempt Lance2 sent 943 once, with no 953 credits. Restarted on the clock, switched at (391,159) when an approaching crate crossed x=288–351 at y=129 and stamped safe crates along all lower paths. The driver knew bomb identities. Ten credits then 954, 1f539 and Istanbul. The failed attempt alone would have been misleading evidence of a binding regression.

In Paris wait for 290 before the matchbox. The paper must burn away before all four screws respond. Confirmed four 1462s and four croaks requested via 573. Carried the frog to the left margin. VOYAGE2.MPX 0xc6dc989 (324041) samples mouse position on 1459. At 0xc6ddf5e (323860) the click script checks the side and d_open. A left click at (272,241) reached 19ea29, the radio.
 Returning via p30, hovering at (370,250) for three seconds and clicking (355,257) reached Archives 1a4759. Took the gear at (118,343) back to Istanbul.

### Across the Nile

* At Istanbul moved the Archives wheel again by (−20,−10) after expansion. All four fixed gears received 1078. Used the [seven ring clicks](voyage.md#istanbul-rings-and-frog) at two-second intervals. 1089 arrived. The frog hopped away on the first drop. Grabbed it at (428,301) from a live sample and released at (320,245). Collected parchment one.
* Took the Sphinx shot at cel 6 as in [Archives](voyage.md#from-the-archives-to-the-nile). A Cairo butterfly took the first drag at (21,298). The second at (16,298) hit photo1 and the Nile opened. Used the [normal-speed steering strategy](phase-4-gameplay.md#nile-with-active-collisions) without changing the seed or suppressing hazards. Starts at 13:00:54, 13:01:43 and 13:02:25. The last attempt reached the large island timer at 13:03:15. At 13:04:45 timer 8da17 sent 954. Saved on the beach.
* Broke the bottle with the sphere from Marseilles. The Cairo scroll expanded to center (164,289), so moved it to (181,215) before unrolling. Collected parchment two. At Bombay repeated the butterfly drop after the narration, clicked the skull, assembled the statue and aligned all three mirrors. The lotus took the first ear drag. Move it to (487,397) and use (467,157) to (348,246) before the cap. Dropped the Shiva print at (480,304).
* Accepted the Borneo shot in Bangkok. The [dragonfly steering test](voyage.md#normal-speed-dragonfly-win) lost after five deliveries and won on the next ten. The driver waited near the lily when the sensors covered the route. 52ac9 sent 991 at 13:20:26. Collected parchment three.
* On p14 do not count visible paper alone. For this run the green fragment belongs bottom left, the pale one bottom right. Two convincing drops on the opposite sides left both draggable. Moving green from (336,258) to (268,277) and pale from (395,364) to (394,273) worked. The Bangkok piece went to (326,200). Check three 1566 sends from 9580c and fixed pieces 01, 03, 06. Saved on the map, then again after the Bangkok key exposed the red Manila button.

### Two fuel stops and four ants

Followed the [motorboat route](voyage.md#crocodile-island) by clicking relative to the live center of map 80663. Recompute position as (954 − center x, 898 − center y). The initial center was (625,698). The probe reports centers, so do not subtract half the map size again. The first fuel stop held at (566,421), the second near (708,706). Continue to the next waypoint after refueling. The game sent 1165 and 1261 at both stops, then reached 1a2cb5 after approaching from the east. No fuel edits.

On p33 caught four 758d7 ants from the live coordinates. The driver kept using (30,127) because the stored ants disappeared from the active scene sample. All four occupied essentially the same visible card. After saving and returning to p18, **four separate drags from (30,128)** to the four wheel positions each registered 1103. Started 1105 through 1108, then 1109. The submarine lowered without an assertion. Short clicks and 760 ms holds on (201,162) entered 34. Movie 5290f and Sydney 1a2135 followed.

### Fourth placement

At Sydney pulled the neck from (514,342) to (477,349). The repair driver took boards from (142,404) to 14 pixels above visible water_crack centers. On the Play from 1fa50 to 1d3cc selected the camera at (232,459) and took the shot at (318,250). The developed print read gulper. Pulled the lever back and kept repairing. Counted five 1215 and six 1214 sends for this run. Verified daylight, the print and the three red lamps before saving. This counts observed messages, not a claim that exactly that many are required.

Moved the photo into the right margin. On p17 dragged (600,284) to (400,205). Event 2028 played the opening sequence. Moved the piece at (423,216) to (597,182). On p14 dropped (589,168) at (395,185). At 13:42:08 9580c sent the fourth 1566. Confirmed the top right piece visually and saved.

## Mysterious Island · 20 December

Fresh English Windows profile, same normal-speed diagnostic build and seed 42. Entered ac. On the [dock](sequel-launch.md#the-dock) released the key and moved it to the left margin. On 13ffb used the ten recorded drags after 2348. All ten sent 2354. The game sent 2855 and 2858, played the flight and reached 1a0874. Saved there.

* Used the [shell and scorpion route](sequel-launch.md). Took the fourth shell at Bay, caught 758d7 at Volcano by its live position and dropped it by the scorpion. After 2673 placed all four shells, stopping each series of clicks on 2229. The center released the first fragment. Moved it to the left margin and saved. Checked its thumbnail on Bay.
* Picked up the camera at Skull Point. Dropped the pebble at (250,305), opened the grille and took the brass pot. Put it near the left shutter, then back in the margin. Reopened shutters as they closed. Three 2569 sends at 13:05:42, 13:06:25 and 13:06:50. Used the 30 degree chart route. Attempts at 340 m and after seeing 490 m played 1cfe33. On the successful run waited for 2971, clicked the wheel at (318,334) to resume and dove promptly after the next enable from find_check_point2. Confirmed 490 m, 2539 at 13:14:32 and **1a5cc7**, then Wreck a297b. The same 2539 and 1478 can precede a loss.
* On the [Wreck](sequel-launch.md#wreck-and-cinema) used hidden card names and pile offsets to plan legal moves, clicking each newly exposed back. The queen of diamonds covered the ten of diamonds. 33cff sent 2393 to f00ac, the ten. The queen stayed on top. Aces rank high. Here are the 28 moves for this deal only, piles 0–11 in reading order, source to destination.

```text
0>3 7>3 7>11 10>0 8>10 6>2 1>6 4>1 4>5 0>5 9>6 2>4 3>0 2>3
1>2 6>1 3>6 5>6 5>11 4>5 8>6 9>10 3>2 5>2 7>11 11>0 11>10 1>10
```

At 13:20:53 f1f30 sent 2396. Four aces remained. Took the green jewel and opened the cinema. Reel three played to its last cel at 13:24:08. Saved with the jewel, first fragment and reel on the machine.

### Both photographs

In Forest on first entry 94e3c ran to (14259,−2422). Timer 723eb sent 2726. MPL 713fb at 0xf521d adds v_point_speed components to position. Script 73250 at 0xf6fb5 repeatedly sent 2738. Compare the direction and collision with the key before altering the motion code. Left via p06, then returned via (395,440). The peanut remained. Dropped it at (413,307), waited for 2769, photographed Gus at (295,313). On Skull Point a hummingbird intercepted the first drag. Releasing near (223,422) registered 148 on 7707a.

On Beach moved the brown shell, then the radio. Watched for 2438, sampled 4a822 during the walk and photographed the hermit crab. The print fell wide of the target and 500f6 sent 149. Repeated by moving the empty shell from (359,252) to (469,369), photographed at (279,109) and brought the print back. Drag (592,122) to (454,133). The game entered 19e177. Saved after narration.

### Passage to the pit

The [four board links](sequel-launch.md#devils-passage) gave eight sends of 2276. Scene 15ff02 opened at 13:37:08. Saved after narration. First clicked the skull and took the flame about a second later. No 2320 or 2336 in four minutes. In the same process clicked the skull again, waited two seconds and moved away to (105,246). This time 8b449 started 2320 and 15a9cc sent 2336. Wait for a snake before starting the flame driver. This distinguishes the attempts without assigning a cause to the timer.

### Loose frames

An empty frame stayed over the Istanbul gear, Island shell D and cinema projector after a drag from inventory. Revisiting the shell board cleared the frame. In the shell trace, 43e1e showed 1702a6 on storage. The release sent 134 from 42dbf, then 264 from 1ebc3. Modifier 4218e consumed 264. Island MPL 0x9c63b gates its Hide on est_objet. Messenger 14ceb2 hid 173b28 and 16fcb1. No Hide to 1702a6 until page exit. Check the value of 3f5dd and the expansion sequence for a drag within the current page versus a page change. This trace alone cannot establish that retail hides the frame. Avoid a blanket child visibility change.

## World Broke control

Original data, same visibility fix. Twelve normal-speed branch checks passed across runs. The first mask check took 549 ms against a 450 ms target. The repeat measured 470 and 457 ms with one completion each. The first 3× attempt hit hider 4934fa at reference 951. Retrying the click in that process reached Close Project but added a delivery. Excluded that run. Repeated the [synchronized route](scheduler.md#synchronizing-the-3-replay) from scratch with an extra 4,800 game ms before 951. From 12:42:39 to 13:13:06 all 1,024 actions matched, final game time 5,350,254 ms. Both validators passed, including all 15 story checks. Exit code zero. Dummy audio throughout.

## Mexico and the last two pieces

English Windows, same fresh Voyage process. After the gulper print, caught the crab on the Bangkok page, cut both ropes in Tahiti and took the sextant. On the Los Angeles page before [Mexico](voyage.md#mexico-city), waited for narration and repeated the missed robot drags. Oiled the robot, set the three clocks and punched the flight pattern. Waited for the flight and the Mexican narration before returning to Crocodile Island (406,42). Collected moving 758d7, then saved in Mexico before offering the ant.

* After 1801 to c6c21, clicked the face and waited for 1795. Yellow, white, black, green, blue led to 1782. On the next face click b496 showed black, blue, green, blue, black, black, white. After 1789 the driver retried any press without 1796, including the second black. At 13:55:45 the trace showed 2018. At 13:56:12 9580c sent 1566 for the fifth placement.
* Saved before Caracas. Used the known combination 0762. This run does not exercise the [toucan and caterpillar](phase-4-gameplay.md#the-toucan-and-the-boundary-flag). Moved the bottle, then the parchment. At (597,332) the down event hit 19eb45, the page edge. At (599,333) it hit 14024. Releasing at (323,232) led to 1566 at 13:58:46. The map turned over to the golden scarab clue. Saved again.
* Took the snail, installed the sextant on the map and saw the coordinate displays. Three pulls at y 168,199,222 brought drawer 146f8f to center y 162. Clicking (235,225) already freed 45d0c0. Caught it moving at (276,336), then dropped it at (144,305) on the map. Reached 19e177. Left after the recorder closed, without selecting the boiler oil. Collected frangipani, cinnamon and the red lotus. On this visit the flower was at (479,359) on 1a4f2b. The old (113,131) drag missed.

## Ten at the door

Island 15ff02, same fresh route and a cold copy of its own pre-skull save. In the copy, waiting after the first attempt with the flame gave zero exits. Clicked the skull again and moved away. Six 2336 sends at 13:51:20. This rules out a permanently inert restored room. The exact prerequisite for the first click is still unclear.

Tracked [distinct GUIDs](sequel-launch.md#eleven-snakes-and-the-blue-jewel) from 2336 until 2342. Refreshed the flame on Hide of 1a0d51. Aiming slightly ahead of the centers toward the pit and moving off every third move reached ten at 14:01:22, :28 and :34. The eleventh never overlapped. The copy logged 167 exits, 162 returns and 46 reversals (2343). No 2315 or 2550. This is an incomplete timing test. Do not mark blue collected based on the cumulative total or import the previous successful notebook.

## The lab remembers fewer ingredients than it draws

Voyage, English Windows. VOYAGE2.MPX SHA-256 442db6cf31e568c97d02efd4cde8674be8c02be1fb1f4c9f2e31652a9f80524d. At 0xcdf0342, cdfa4 handles 900/1590. For receipe 1 it checks four indexed values in cdc45 against 1. The other branch for recipes 2 through 4 checks three. The failure path clears the counter and list. After missing cinnamon on the first attempt, adding just the stick and turning d04c6 still gave 222 and 1568. Repeating the snail alone after 1593 did too. The three static ingredients were still drawn on the pot. VOYAGE1.MPL 0x752b6, 13d0f tests the released animal's center before sending 1591. The snail can crawl away after this event.

Moved lotus, cinnamon and frangipani out of the pot. Added lotus, frangipani, snail and cinnamon to (499,131), waiting for 1593 each time. Saw four 1591 sends at 14:09:47, :51, :57 and 14:10:03. Turned the burner. At 14:10:12 cdfa4 sent 1579 and the pipe turned blue. The snail was already outside by then. The important observation is the accepted drop, not the animal remaining in the vessel.

## One drop of oil

The full trace has six posted 1566 messages and exactly one 1466. At 13:49:04 da326 sent oiled_here to the Los Angeles scene 1a011f with (126,379). No 1466 went to the boiler. Picked up the blue vial and saved in the lab. Dropped from (599,315) to (490,196). At 14:10:59 e16df sent 1761. The ants moved along the pipe. At 14:11:42 164e12 sent 991 to 19e177. At 14:12:24 1c6f0 sent 991 to 19953. The [earlier five wheel clicks](voyage.md#easter-island-and-the-boiler) can be omitted on this route. This does not test omitting oil from the robot.

At 14:13:17 515d82 sent 991 to 15ff02. Hollywood 19e66c received 2023 and 2022 at 14:13:25 and :26. Waited through fin_message at 14:13:48. Dragged reel five from (362,386) to (367,323). At 14:14:04 3f294 sent Play to b849d. The movie appeared between the curtains. At 14:15:15 b849d posted At Last Cell (805), then stopped and hid. This is a fresh assisted story completion in one process, with direct entry of the Caracas code. Audio and human timing remain unverified.

## Eleven out in one round

English Windows Island, same diagnostic player, seed 42. Cold copies of the fresh pre-skull notebook. The center-seeking driver was aiming at the wrong object. In the earlier ten-snake trace, of 120 Mouse Over events on animations matched to recent coordinate samples, 108 were at least 25 pixels from the sampled center on one axis. At (238,130) the receiver was 42d0d snake_cobra. At (110,218) it was 3f66c animation. The logical snake has a 50 × 50 rectangle. The animation can be 106 or 114 pixels across. Runtime::recursiveFindMouseCollision picks a single winner. This explains why movement alone was weak evidence. No change to hit priority.

* Waited out the intro, clicked (305,105), then the skull (310,273) and moved away. At 14:36:31 9157f sent 2317. Tracked incoming GUIDs from 2341 or 2134 until 2343, 2336 or 2342. Extrapolated the last two visible centers by two sample intervals, capped at ten pixels per axis. Aim roughly 35 pixels left, right, above or below that point, alternating directions. Move off every third pass when only one target is active. Refresh fire when hidden.
* Eleven distinct 2336 destinations before any 2342. At 14:37:01 3e0cc was last. Clicked the skull, saw 8d68e send 2315, then clicked (304,258). At 14:37:02 47bee sent 2550. Dragged 11ecd from (309,269) to (25,176) and saved. Both jewels were visible on the canoe spread. Assisted mouse input, no change to scripts or game state outside normal play. See the [earlier route](sequel-launch.md#eleven-snakes-and-the-blue-jewel).

## River to the recorder

Used the [nine print placements](sequel-launch.md#canoe-and-river), checking 148 before turning each page. 87d440 accepted the last at 14:39:29. Save clicks during speech at 14:39:48 did not update the file. Repeated after 290 at 14:40:00. Stored de604 from Volcano at (600,275). On the river page dropped the card at (145,285). Saw 2941 in B, C and D and reached Cabin without steering. Read the paper before going to Beach.

At 14:45:14 15b221 prepare_clonage sent 47 to 23503 twice. Two visible radios at (130,139) and (240,79) corresponded to two Clone messages. The same notebook before the pit had seen 94f85 clone_coquille issue 47 for a radio at 13:32:37, then another at 13:35:25 after the second attempt at the crab. Check retail before deciding whether to limit shell rewards. No evidence that one Clone produced two objects.

Dragged the first radio to (595,288) and its frame at (577,276) to (222,169) in Cabin. Record and playback sat at (248,215) and (269,215). After the first good clip, the stop arrived too late on message 8. Used dispatch logs and dummy audio. Playback showed 13,8. Played and stopped on 8, recorded another attempt, verified 13 alone, and repeated playback after every take. At 14:50:04 348c4 sent 2885 after 13,14,15. 169e14 sent 2930 two seconds later. (212,351) released the telescope. Stored it from (204,316).

## Telescope and cliffs

Took de52 from Skull Point with the telescope already in inventory. At Tower, steering around the four corners in sequence kept missing. After a drag from (289,111) to (90,182), 1a8a6d sent 2458 at 14:53:33. Entered the observatory via (459,257). After 290, the (593,206) to (202,243) drag placed the telescope center at (210,281). Dragging that center back to the mount triggered 3091 at 14:54:46. Rotated from (201,161) via (225,166) to (273,202). Saw 2848, 2849 and the island in the porthole. (450,331) reached 1a2af6. Saved after narration.

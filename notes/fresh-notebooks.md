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

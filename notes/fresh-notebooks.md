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

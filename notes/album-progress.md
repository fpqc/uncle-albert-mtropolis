# Magical Album gameplay checkpoints

The figures and outstanding tasks below describe the first exploration pass. See [timed games and rocket](album-timed-games.md) for the subsequent normal-speed win, assisted reward, restore tests and current coverage.

English Windows release, same media and pin as [first page](album-depart.md). The [French page-by-page puzzle guide](https://fr.wikipedia.org/wiki/L%27Album_secret_de_l%27oncle_Ernest#Liste_des_pages_de_l%27album) describes a nonlinear hunt for seven statuettes. Count the 27 entries from Grenouille through Mare once each. Omit Tom's tutorial and the personal notebook. This is a proxy for the English map. The [English video walkthrough](https://www.youtube.com/watch?v=Tu3fCixnHvQ) was indexed but I could not inspect its frames.

I reached 13/27 locations (48%) across isolated runs. Zero of seven statuettes confirmed. A page counts when its playable spread appeared. Loading a library, opening a tool or hearing a clue earns no additional credit. This measures exploration. It overstates puzzle completion because most tabs are unlocked initially. I used mouse and keyboard input through a private Windows driver, reading the actual message trace and frames. The 3x play clock affects timers and motion differently from audio. Recheck timing at 1x. No scene jumps or game variable edits. Progress across an application restart is untested.

## Reproduction at 640 × 480

Follow the [opening route](album-depart.md). Wait for the automatic tape to close before using a tab. A tab can remember a deeper page. Coordinates refer to the game viewport.

| Tab | Locations reached | Check or limit |
| --- | --- | --- |
| p06 (104,42) | Frog | Click the camera at (177,143). Viewfinder appears and tool moves below. Taking a usable picture remains unverified. |
| p08 (148,42) | Flowers | Garden contains the snail template. I could move the grey stone into the margin. No verified flower growth. |
| p11 (229,42) | Four Stones | Laboratory entrance with four stones. White squares obscure the page. |
| p13 (284,42) | Workshop | Clock at (128,383) receives clicks and sends check_heure. Face partly obscured. |
| p14 (301,42) | Pyramid | Compass needle and tabs appear. Click the scroll (321,178) to open a map. Moving the Sphinx picture from (466,319) to (188,148) reached zone_photo2 via pose_sur_qui, with no confirmed unlock. |
| p19 (433,42) | Space base | Carry the key from p22. See below. |
| p22 (506,42) | Cellar | Three moving ants. The key fits the space base lock. |
| p25 (342,441) | Stadium and racetrack | Click the grille (151,198), then the exposed track (146,174). acces_stade opens 08-B-piste de course with three lanes. No race completed. |
| p27 (389,441) | Magic flute and woodlice | Five correct rounds opened 09-B-combat cloporte automatically. Rocks move around the wrapped statuette. Protection mechanic unresolved. |
| p29 (445,441) | Balance | Display starts at 000. Black and white rectangles obscure the scale. |
| p31 (495,442) | Porthole | Watering can pickup at (124,156). No passage to pond yet. |

The personal notebook at p33 (550,441) also provides the printer at (153,339). The flute and racetrack routes were first exercised on the pre-fix player. Repeat on the release candidate before using these as 1x acceptance tests.

## Script evidence and regression routes

- Leave Frog for the notebook and return. Previously four instances of MPL `sauve objet` (GUID 19e4a3 at 0x1b30a, event 900,58) failed reading `draguer_objet.ordre_layer` at 0x1b51a. The tree stamp disappeared. On Frog → Cellar → Frog, both walnuts and the stamp reappeared. In Cellar, MPL `balade_animal` (5d86a at 0x81b0e, 900,595) writes `demarre.tourne.v_speed_rot` at 0x81c9a–0x81ce4. A variable-only lookup failed at tourne and the ants did not appear. [Behavior child lookup](https://github.com/fpqc/uncle-albert-mtropolis/blob/b5cbcf6ba5202f145cd70303b4c7b700c470d992/patches/behavior-child-attributes.patch) moves the earlier variable write out of the clone patch and uses the same direct, case-insensitive lookup and object proxy as Structural. Built-ins win. The proxy still calls varSetValue for variable assignment. No recursive search.
- On Pyramid, `prepare_clonage` (9d8eb) sends (900,47) to boussole (1a4c6f). MPL `Init_cloner` (55884 at 0x4c8c8) writes `animation.asset.preload` at 0x4cc8f–0x4cce3. The receiver was ImageElement asset 452 in a private write probe. Previously the tape and tabs never returned. [Shared preload proxy](https://github.com/fpqc/uncle-albert-mtropolis/blob/b5cbcf6ba5202f145cd70303b4c7b700c470d992/patches/mtoon-asset-preload.patch) optimizes the active image or mToon cache on true. False keeps the existing eviction policy. The project now sends (900,51) fin_clonage_objet and navigation to Cellar works.
- Click the sheet music at (215,250) once per round. Wait for active_flute (900,699). Messenger 237aa demonstrates (900,690) on fluteNN.pct. Number pipes from left, aiming near (323 + 16n,119 − 4n). In one run the first tune was 395, then append one note per round from 5345. Follow the actual demonstration. Move off between notes and let highlights clear. MPL a6e77 at 0x5d399 consumes mouse_up (900,125), compares l_partition.value[v_inc] against num and sends check_air (900,704) on a match. 125401 sends air_suivant (900,703) and the sheet changes. After air_faux (900,836), replay the sheet before retrying. Five advances led to the wrapped bundle (sac_mt 78952).

## Space base

Drag the key in Cellar from (493,320) to (17,155). Switch to p19. Drag the inventory icon (17,135) onto the padlock (278,392). The chains disappear. Click porte_2_mt (220,365), wait for help, then click sas_mt (484,260). Move on the lower rail at y=360. Clicking the black sky only invokes the Help check (MPL 15a54 at 0x15843).

The rail zone_cannon (19da9d) sends ajuste_cannon (900,454). MPX 1a4144 at 0xc4da7f2 sets globalposition.x to pointer x minus half the cannon width. A point-only setter failed at 0xc4da850. The [axis setters](https://github.com/fpqc/uncle-albert-mtropolis/blob/b5cbcf6ba5202f145cd70303b4c7b700c470d992/patches/visual-global-position.patch) round the input and subtract the corresponding parent origin before delegating to the local axis setter. Check that vertical position is stable. MPX 19f14b at 0xc4da8e7 handles Mouse Up on the cannon and sends (900,441) with its center x. MPX 1a54bc at 0xc4d8c7f increments score and compares to score_acheve before sending (900,307). Count consecutive hits between init_score events. The collision path can send both reset and increment in one tick.

In the corrected run, a click on cannon (1a0220) sent tire with x=459. If Messenger 19e411 passed the same x to missile (19f1a3) via missile_part (900,442). I saw the gun move along the rail and the projectile rise. Earlier in the broken run the sky clicks produced no shots. Collision 1a283c sends aster (900,447), which can trigger both explose_cannon via 2295f → 1a457d and incremente_score via 2378f. Check cannon and projectile collision bounds and order against the original at 1x. The guide gives ten as the objective. Require 1a54bc sending enigme_acheve and an actual page unlock before crediting success. The opening tutorial also uses that message.

The best accelerated run had seven increments between resets. Holding the pointer near (450,360) and repeatedly clicking worked better than sweeping the full rail. No space-base completion event or rocket spread observed. Repeat this first at normal speed before attributing the remaining difficulty to the engine. Check the Y setter separately with a nested owner and nonzero parent offset.

## Verification

Applied the isolated detector and sorted engine patches with git apply --whitespace=error against clean pinned files and compared to the clean player sources. The private full route was Frog → Cellar → Space base with no Miniscript errors through firing. The sibling [World Broke smoke route](album-depart.md#world-broke-smoke-test) with its private N03 shim reached HMI → WNET → share → d → Shared Scene → intro at 1x with no Miniscript errors. The normal-speed Windows package passed clean-profile startup to name selection. It contains no replay driver, 3x override, World override or N03 shim.

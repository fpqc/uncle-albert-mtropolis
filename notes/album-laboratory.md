# Four Stones and ThereWare Tracker

Use the [English Windows Album detector](../patches/dev/album-win-en-detector.patch) and the media sizes in the [build guide](../README.md#stage-the-game). Offsets below are absolute, GUIDs hexadecimal and messages decimal. This continues the [two statuettes notebook](album-cellar.md). All observations are from ScummVM. No game scripts or save data were edited.

## Bring a ladybug

The [page guide](https://fr.wikipedia.org/wiki/L%27Album_secret_de_l%27oncle_Ernest) suggests using an insect. The Cellar ant 5951a received es_tu_cocci (900,369) from Collision Messenger 100981 on boule3 fedd1, but never answered (900,370). The name suggested a ladybug.

Visit Frog (104,42). Wait for coccinelle_originale 1a31b3 to land with closed wings and drag it to the left margin (18,176). Flying can send desactive_drag (900,532). Go to p11 (230,41). On 03-A-entree laboratoire 19f9fa drag the inventory square itself to the page. Let the ladybug walk into the stones. It can take minutes. A drop right on a stone may occur while the relevant behavior is disabled. Watch for 1a26ac or 5c9dc returning je_suis_cocci (900,370). MPL 1060a4 at 0x3a7c4 reads the sender's parent element position and offset. The stone walks away for a short time. It can cover another control, even Quit. Turn to another spread before saving if necessary.

## Dial trace

The four 64 by 64 vis elements in album412.MPX carry angle 90 and alias gerer_vis. The four alias names begin at 0x8a3e36d with stride 303. In album411.MPL, gerer_vis at 0x3c91d contains Rotator 9f251 called tourner and Tracker a332d (plug-in name at 0x3ca07). Rotator starts at 270 degrees with 45 by 45 artwork. Tracker has these seven tagged fields in order.

| Field | Observed value |
| --- | --- |
| Start and stop | Mouse Down 301 and Mouse Up 302 |
| Target | labelID 0x9f251, superGroupID 6 |
| Integers | 30 and 0 |
| Other label | 201 and 5 |
| Boolean | true |

Data::PlugInTypeTaggedValue::load reads these two label words in reverse order from Data::Label::load. An initial implementation checking the second word as the ID failed to receive any events. On release the unchanged dial sent quadrant_mal_place (900,384). The [Tracker patch](../patches/thereware-tracker.patch) follows pointer events in this configuration and looks up the sibling Rotator within the same behavior instance. Its screen-space angle is atan2(-dy, dx) around the element center. The renderer now descends into enabled behaviors. Script a06fa at MPL 0x3d303 reads the angle on release. Precision is 30 at 0x3cb13. The success branch a0c1c sends (900,381), a34f5 at 0x3d21b snaps to the authored angle, and the manager polls (900,382). Each correct dial answers (900,383) and MPX 19f204 at 0x8a3dd75 increments nbre_place.

| Dial | GUID | Tested drag from exposed area to north |
| --- | --- | --- |
| Top left | 1a16f9 | (195,158) to (178,113) |
| Top right | 1a4071 | (465,122) to (474,112) |
| Bottom left | 19eab8 | (203,351) to (180,309) |
| Bottom right | 1a4aad | (470,340) to (474,308) |

The mouse mode is provisional. The original authoring kit could settle whether 30 is an update interval or angular step, what the final label and flag select, and whether the displayed pointer requires a fixed offset. Compare a simple dial at four cardinal directions in the original runtime. Other target modes and object tracking are unimplemented.

## Restore issue to isolate

A notebook saved with the blue ball in the right margin stalled at Please wait, scene 1a557a. This was an accidental pickup on Frog (253,337) dragged to (601,182). The private stones trial also had a ladybug on Four Stones. On reload the shared page called prepare_clonage 1a15f9. The source reference 1a125b received (900,47), but the clone's change_parent 12b030 could not deliver (900,55) through source_clonage.object at MPL 0x62bbff to 0x62bc13. The last set_pos_plat finished normally. Compare assignment and clone storage with a fresh attempt carrying only the ball. The same warning can occur without a stall on normal page turns. No causal fix claimed. The follow-up notebook without that ball restored the ladybug and moved stone positions via the Cellar.

The clean-profile Windows test passed for f18eeedace0c. World Broke reached HMI, WNET, share, Shared Scene and intro using the sibling detector. Full regression and original runtime comparisons remain open.


## Gameplay checkpoint

Normal-speed mouse probes produced three replies on one page and accepted the upper left separately. All four individual drags have worked. A single four-reply poll and entry into the laboratory remain unverified. The probe predates the final restriction to enabled behaviors. Repeat in the packaged build.

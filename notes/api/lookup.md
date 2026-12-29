# Event and attribute lookup

[API index](../implementation-api.md) · [Events](#events-and-numeric-attributes) · [Attributes](#script-attributes) · [Hacks](../implementation-api.md#hacks) · [Quirks](../implementation-api.md#quirks)

## Events and numeric attributes

Direct EventIDs and AttributeIDs references in added lines, resolved against runtime.h. These IDs already exist at the pin. An event type and its eventInfo are separate.

| Constant | Decimal | Use |
| --- | ---: | --- |
| `kAttribLoop` | 57 | [Element identity and loop](runtime.md#element-identity-and-loop) |
| `kSceneStarted` | 101 | [Scene stack and return](runtime.md#scene-stack-and-return) |
| `kSceneEnded` | 102 | [Removing a tree of elements](messages.md#removing-a-tree-of-elements) |
| `kStop` | 202 | [Movie commands and ranges](media.md#movie-commands-and-ranges) |
| `kElementEnableEdit` | 207 | [Text focus and editing](interaction.md#text-focus-and-editing) |
| `kElementSelect` | 209 | [Text focus and editing](interaction.md#text-focus-and-editing) |
| `kElementDeselect` | 210 | [Text focus and editing](interaction.md#text-focus-and-editing) |
| `kElementUpdatedCalculated` | 219 | [Text focus and editing](interaction.md#text-focus-and-editing), [Visibility and mouse routing](interaction.md#visibility-and-mouse-routing) |
| `kElementDisableEdit` | 220 | [Text focus and editing](interaction.md#text-focus-and-editing) |
| `kClone` | 226 | [Command queue and frame order](messages.md#command-queue-and-frame-order) |
| `kKill` | 228 | [Command queue and frame order](messages.md#command-queue-and-frame-order), [Removing a tree of elements](messages.md#removing-a-tree-of-elements) |
| `kMouseDown` | 301 | [Tracker input](thereware.md#tracker-input) |
| `kMouseUp` | 302 | [Tracker input](thereware.md#tracker-input) |
| `kMouseTracking` | 307 | [Painter and writable cels](hoologic.md#painter-and-writable-cels), [Tracker input](thereware.md#tracker-input) |
| `kSharedSceneSceneChanged` | 402 | [Scene stack and return](runtime.md#scene-stack-and-return) |
| `kSharedSceneNoNextScene` | 403 | [Scene stack and return](runtime.md#scene-stack-and-return) |
| `kSharedSceneNoPrevScene` | 404 | [Scene stack and return](runtime.md#scene-stack-and-return) |
| `kMotionStarted` | 501 | [Motion and path endpoints](interaction.md#motion-and-path-endpoints) |
| `kMotionEnded` | 502 | [Motion and path endpoints](interaction.md#motion-and-path-endpoints) |
| `kDo` | 505 | [List iteration](standard.md#list-iteration) |
| `kPause` | 801 | [Command queue and frame order](messages.md#command-queue-and-frame-order) |
| `kUnpause` | 802 | [Command queue and frame order](messages.md#command-queue-and-frame-order) |
| `kTogglePause` | 803 | [Command queue and frame order](messages.md#command-queue-and-frame-order) |
| `kAtFirstCel` | 804 | [Asset writes and preloading](media.md#asset-writes-and-preloading) |
| `kAtLastCel` | 805 | [World Broke registration](saves.md#world-broke-registration) |
| `kAuthorMessage` | 900 | [AlienWriter and ACod](fairy.md#alienwriter-and-acod), [Boot and project policy](runtime.md#boot-and-project-policy), [Script sends and destination](messages.md#script-sends-and-destination), [Tracker input](thereware.md#tracker-input), [World Broke registration](saves.md#world-broke-registration) |
| `kElementScrollUp` | 1001 | [Opal startup](opal.md#opal-startup), [Scrolled media and viewport geometry](graphics.md#scrolled-media-and-viewport-geometry) |
| `kElementScrollDown` | 1002 | [Opal startup](opal.md#opal-startup), [Scrolled media and viewport geometry](graphics.md#scrolled-media-and-viewport-geometry) |
| `kElementScrollRight` | 1005 | [Scrolled media and viewport geometry](graphics.md#scrolled-media-and-viewport-geometry) |
| `kElementScrollLeft` | 1006 | [Scrolled media and viewport geometry](graphics.md#scrolled-media-and-viewport-geometry) |
| `kUserTimeout` | 1801 | [Project inactivity timer](messages.md#project-inactivity-timer) |
| `kProjectEnded` | 1803 | [Project close notification](runtime.md#project-close-notification) |
| `kParentEnabled` | 2001 | [Rubber band selection](fairy.md#rubber-band-selection), [Scene stack and return](runtime.md#scene-stack-and-return) |
| `kParentDisabled` | 2002 | [Removing a tree of elements](messages.md#removing-a-tree-of-elements), [Rubber band selection](fairy.md#rubber-band-selection) |

Additional context includes Show 222, Hide 223 and Parent Changed 227. Movie Stop 202 replaces Pause 801 in the modified notification. Attribute 57 is loop. Other existing attribute codes include width 2, height 3, range 5, text 7 and visible 58. Get 1300 and Set 1200 are events. Script name lookup also works independently of numeric IDs. For Author Message 900, World Broke info 488 selects the ambient repair and 113 can enqueue 340. At Last Cel 805 uses info zero for Manny. See the [exact predicates](../phase-2-audit.md#the-day-the-world-broke).

## Script attributes

Literal attribute tests on added lines are indexed below. Also follow loop, visible, parent, range.start and range.end through their existing dispatch branches. Behavior children and calculated label names come from each project.

| Attribute | Implementation |
| --- | --- |
| `advanceturn` | [Opal startup](opal.md#opal-startup) |
| `advancing` | [Opal startup](opal.md#opal-startup) |
| `adviceheight` | [Opal encounter preview](opal-events.md#opal-encounter-preview), [Opal startup](opal.md#opal-startup) |
| `advicetext` | [Opal encounter preview](opal-events.md#opal-encounter-preview), [Opal startup](opal.md#opal-startup) |
| `age` | [Opal startup](opal.md#opal-startup) |
| `allianceok` | [Opal startup](opal.md#opal-startup) |
| `alltext` | [Opal startup](opal.md#opal-startup) |
| `alt` | [Hoo Logic modifier keys](hoologic.md#hoo-logic-modifier-keys) |
| `angle` | [Rotator fields and geometry](thereware.md#rotator-fields-and-geometry) |
| `answer` | [Opal startup](opal.md#opal-startup) |
| `append` | [Journal line access](interaction.md#journal-line-access) |
| `asset` | [Asset writes and preloading](media.md#asset-writes-and-preloading), [Movie commands and ranges](media.md#movie-commands-and-ranges), [Names and display properties](scripting.md#names-and-display-properties), [Opal encounter preview](opal-events.md#opal-encounter-preview) |
| `autosharedscene` | [World manager and cursor](interaction.md#world-manager-and-cursor) |
| `axisoffset` | [Rotator fields and geometry](thereware.md#rotator-fields-and-geometry) |
| `backgroundhght` | [Opal encounter preview](opal-events.md#opal-encounter-preview) |
| `backgroundpos` | [Opal encounter preview](opal-events.md#opal-encounter-preview) |
| `barley` | [Opal land and herd projections](opal.md#opal-land-and-herd-projections) |
| `canimprove` | [Opal startup](opal.md#opal-startup) |
| `caption` | [Opal encounter preview](opal-events.md#opal-encounter-preview) |
| `captionheight` | [Opal encounter preview](opal-events.md#opal-encounter-preview) |
| `caravans` | [Opal startup](opal.md#opal-startup) |
| `carlmorale` | [Opal startup](opal.md#opal-startup) |
| `cattle` | [Opal land and herd projections](opal.md#opal-land-and-herd-projections) |
| `childelem` | [Element identity and loop](runtime.md#element-identity-and-loop), [Indexed children](scripting.md#indexed-children) |
| `childelemcount` | [Element identity and loop](runtime.md#element-identity-and-loop) |
| `childindex` | [Behavior navigation](scripting.md#behavior-navigation), [Element identity and loop](runtime.md#element-identity-and-loop) |
| `childmod` | [Behavior navigation](scripting.md#behavior-navigation), [Element identity and loop](runtime.md#element-identity-and-loop), [Indexed children](scripting.md#indexed-children) |
| `childmodcount` | [Behavior navigation](scripting.md#behavior-navigation), [Element identity and loop](runtime.md#element-identity-and-loop) |
| `childobject` | [Indexed children](scripting.md#indexed-children) |
| `childobjectcount` | [Behavior navigation](scripting.md#behavior-navigation) |
| `children` | [Opal startup](opal.md#opal-startup) |
| `clan` | [Opal startup](opal.md#opal-startup) |
| `clancenter` | [Opal startup](opal.md#opal-startup) |
| `clancount` | [Opal startup](opal.md#opal-startup) |
| `claninfo` | [Opal startup](opal.md#opal-startup) |
| `clanlist` | [Opal encounter preview](opal-events.md#opal-encounter-preview) |
| `clannames` | [Opal startup](opal.md#opal-startup) |
| `clansknowntext` | [Opal startup](opal.md#opal-startup) |
| `clantype` | [Opal startup](opal.md#opal-startup) |
| `clantypetext` | [Opal startup](opal.md#opal-startup) |
| `classid` | [Asset writes and preloading](media.md#asset-writes-and-preloading), [Journal line access](interaction.md#journal-line-access), [Movie commands and ranges](media.md#movie-commands-and-ranges), [Names and display properties](scripting.md#names-and-display-properties), [Opal encounter preview](opal-events.md#opal-encounter-preview) |
| `clearreturnlist` | [World manager and cursor](interaction.md#world-manager-and-cursor) |
| `color` | [Opal startup](opal.md#opal-startup) |
| `command` | [Hoo Logic modifier keys](hoologic.md#hoo-logic-modifier-keys) |
| `completed` | [Opal startup](opal.md#opal-startup) |
| `continue` | [Opal startup](opal.md#opal-startup) |
| `control` | [Hoo Logic modifier keys](hoologic.md#hoo-logic-modifier-keys) |
| `cropland` | [Opal land and herd projections](opal.md#opal-land-and-herd-projections) |
| `cropsize` | [Geometry and dragging](interaction.md#geometry-and-dragging), [Scrolled media and viewport geometry](graphics.md#scrolled-media-and-viewport-geometry) |
| `cursor` | [World manager and cursor](interaction.md#world-manager-and-cursor) |
| `cursorelement` | [World manager and cursor](interaction.md#world-manager-and-cursor) |
| `cursorhotspot` | [World manager and cursor](interaction.md#world-manager-and-cursor) |
| `curtemple` | [Opal startup](opal.md#opal-startup) |
| `debugfile` | [Opal startup](opal.md#opal-startup) |
| `deitye` | [Opal startup](opal.md#opal-startup) |
| `deitym` | [Opal startup](opal.md#opal-startup) |
| `dest` | [Motion destination and completion](fairy.md#motion-destination-and-completion) |
| `done` | [Opal encounter preview](opal-events.md#opal-encounter-preview) |
| `doresponse` | [Opal startup](opal.md#opal-startup) |
| `editable` | [Journal line access](interaction.md#journal-line-access) |
| `element` | [Behavior navigation](scripting.md#behavior-navigation) |
| `elementatpoint` | [World manager operands](scripting.md#world-manager-operands), [World manager spatial queries](scripting.md#world-manager-spatial-queries) |
| `elementindex` | [Element identity and loop](runtime.md#element-identity-and-loop) |
| `elementinrect` | [World manager operands](scripting.md#world-manager-operands), [World manager spatial queries](scripting.md#world-manager-spatial-queries) |
| `emissaries` | [Opal startup](opal.md#opal-startup) |
| `expectedharvest` | [Opal startup](opal.md#opal-startup) |
| `expectedherds` | [Opal startup](opal.md#opal-startup) |
| `expectedhunting` | [Opal startup](opal.md#opal-startup) |
| `favorok` | [Opal startup](opal.md#opal-startup) |
| `feudok` | [Opal startup](opal.md#opal-startup) |
| `firstturn` | [Opal startup](opal.md#opal-startup) |
| `food` | [Opal land and herd projections](opal.md#opal-land-and-herd-projections) |
| `foralldo` | [List iteration](standard.md#list-iteration) |
| `forecast` | [Opal startup](opal.md#opal-startup) |
| `frequency` | [Motion destination and completion](fairy.md#motion-destination-and-completion) |
| `gamemode` | [Names and display properties](scripting.md#names-and-display-properties) |
| `gender` | [Opal startup](opal.md#opal-startup) |
| `globaloffset` | [Geometry and dragging](interaction.md#geometry-and-dragging), [Scrolled media and viewport geometry](graphics.md#scrolled-media-and-viewport-geometry) |
| `globalposition` | [Geometry and dragging](interaction.md#geometry-and-dragging), [Scrolled media and viewport geometry](graphics.md#scrolled-media-and-viewport-geometry) |
| `goods` | [Opal startup](opal.md#opal-startup) |
| `hasadvice` | [Opal encounter preview](opal-events.md#opal-encounter-preview) |
| `havefortification` | [Opal startup](opal.md#opal-startup) |
| `havemagic` | [Opal startup](opal.md#opal-startup) |
| `height` | [Bitmap variable and storage](bitmap.md#bitmap-variable-and-storage), [Rotator fields and geometry](thereware.md#rotator-fields-and-geometry) |
| `horses` | [Opal land and herd projections](opal.md#opal-land-and-herd-projections) |
| `housecarls` | [Opal founding snapshot and turns](opal.md#opal-founding-snapshot-and-turns) |
| `initialize` | [Opal startup](opal.md#opal-startup) |
| `ink` | [Rotator fields and geometry](thereware.md#rotator-fields-and-geometry) |
| `innerpatrol` | [Opal land and herd projections](opal.md#opal-land-and-herd-projections) |
| `insert` | [List insertion and types](standard.md#list-insertion-and-types) |
| `isalive` | [Opal startup](opal.md#opal-startup) |
| `isavailable` | [Opal startup](opal.md#opal-startup) |
| `ishealthy` | [Opal startup](opal.md#opal-startup) |
| `ishome` | [Opal startup](opal.md#opal-startup) |
| `isonring` | [Opal startup](opal.md#opal-startup) |
| `issick` | [Opal startup](opal.md#opal-startup) |
| `iswounded` | [Opal startup](opal.md#opal-startup) |
| `king` | [Opal startup](opal.md#opal-startup) |
| `kingship` | [Opal startup](opal.md#opal-startup) |
| `knownclan` | [Opal encounter preview](opal-events.md#opal-encounter-preview), [Opal startup](opal.md#opal-startup) |
| `knowndeity` | [Opal heroquests](opal-campaign.md#opal-heroquests) |
| `leader` | [Opal heroquests](opal-campaign.md#opal-heroquests), [Opal startup](opal.md#opal-startup) |
| `lifemax` | [Sparkle and image masks](fairy.md#sparkle-and-image-masks) |
| `lifemin` | [Sparkle and image masks](fairy.md#sparkle-and-image-masks) |
| `linecount` | [Journal line access](interaction.md#journal-line-access) |
| `lineheight` | [Journal line access](interaction.md#journal-line-access) |
| `list` | [Opal encounter preview](opal-events.md#opal-encounter-preview), [Opal startup](opal.md#opal-startup) |
| `listcount` | [Opal encounter preview](opal-events.md#opal-encounter-preview), [Opal startup](opal.md#opal-startup) |
| `macintosh` | [Opal startup](opal.md#opal-startup) |
| `macsndbuffersize` | [World manager and cursor](interaction.md#world-manager-and-cursor) |
| `magic` | [Opal startup](opal.md#opal-startup) |
| `magicexplain` | [Opal startup](opal.md#opal-startup) |
| `magicknown` | [Opal startup](opal.md#opal-startup) |
| `magictext` | [Opal startup](opal.md#opal-startup) |
| `marketsizetext` | [Opal startup](opal.md#opal-startup) |
| `maxmagic` | [Opal startup](opal.md#opal-startup) |
| `maxtemple` | [Opal heroquests](opal-campaign.md#opal-heroquests) |
| `maxvalue` | [Opal encounter preview](opal-events.md#opal-encounter-preview) |
| `mediasize` | [Asset writes and preloading](media.md#asset-writes-and-preloading) |
| `midinfo` | [Opal startup](opal.md#opal-startup) |
| `minvalue` | [Opal encounter preview](opal-events.md#opal-encounter-preview) |
| `minwildland` | [Opal startup](opal.md#opal-startup) |
| `modifier` | [Opal startup](opal.md#opal-startup) |
| `moodtext` | [Opal startup](opal.md#opal-startup) |
| `music` | [Opal encounter preview](opal-events.md#opal-encounter-preview) |
| `muster` | [Opal founding snapshot and turns](opal.md#opal-founding-snapshot-and-turns) |
| `myth` | [Opal heroquests](opal-campaign.md#opal-heroquests) |
| `mythname` | [Opal startup](opal.md#opal-startup) |
| `name` | [Opal startup](opal.md#opal-startup), [Reading a variable through .object](messages.md#reading-a-variable-through-object) |
| `namee` | [Opal startup](opal.md#opal-startup) |
| `namel` | [Opal startup](opal.md#opal-startup) |
| `namen` | [Opal startup](opal.md#opal-startup) |
| `newsresponseh` | [Opal encounter preview](opal-events.md#opal-encounter-preview) |
| `nextscene` | [Opal startup](opal.md#opal-startup) |
| `nthelement` | [Indexed children](scripting.md#indexed-children) |
| `object` | [Bitmap variable and storage](bitmap.md#bitmap-variable-and-storage), [Reading a variable through .object](messages.md#reading-a-variable-through-object), [Reference comparison](scripting.md#reference-comparison) |
| `objectid` | [Element identity and loop](runtime.md#element-identity-and-loop) |
| `opint` | [World manager operands](scripting.md#world-manager-operands) |
| `oppoint` | [World manager and cursor](interaction.md#world-manager-and-cursor), [World manager operands](scripting.md#world-manager-operands) |
| `oprect` | [World manager and cursor](interaction.md#world-manager-and-cursor), [World manager operands](scripting.md#world-manager-operands) |
| `option` | [Hoo Logic modifier keys](hoologic.md#hoo-logic-modifier-keys) |
| `oslvariable` | [Opal startup](opal.md#opal-startup) |
| `outerpatrol` | [Opal land and herd projections](opal.md#opal-land-and-herd-projections) |
| `paintbrush` | [Painter and writable cels](hoologic.md#painter-and-writable-cels) |
| `paintentirepane` | [Painter and writable cels](hoologic.md#painter-and-writable-cels) |
| `pastures` | [Opal land and herd projections](opal.md#opal-land-and-herd-projections) |
| `picture` | [Opal encounter preview](opal-events.md#opal-encounter-preview) |
| `picturee` | [Opal startup](opal.md#opal-startup) |
| `picturel` | [Opal startup](opal.md#opal-startup) |
| `picturem` | [Opal startup](opal.md#opal-startup) |
| `pigs` | [Opal land and herd projections](opal.md#opal-land-and-herd-projections) |
| `playertype` | [Names and display properties](scripting.md#names-and-display-properties) |
| `population` | [Opal startup](opal.md#opal-startup) |
| `powerpoints` | [Opal land and herd projections](opal.md#opal-land-and-herd-projections) |
| `prefs` | [Opal startup](opal.md#opal-startup) |
| `preload` | [Asset writes and preloading](media.md#asset-writes-and-preloading) |
| `priorityscene` | [Opal startup](opal.md#opal-startup) |
| `quest` | [Opal startup](opal.md#opal-startup) |
| `quester` | [Opal startup](opal.md#opal-startup) |
| `questexplain` | [Opal heroquests](opal-campaign.md#opal-heroquests) |
| `questperformed` | [Opal heroquests](opal-campaign.md#opal-heroquests) |
| `questtext` | [Opal heroquests](opal-campaign.md#opal-heroquests) |
| `radiusmax` | [Sparkle and image masks](fairy.md#sparkle-and-image-masks) |
| `radiusmin` | [Sparkle and image masks](fairy.md#sparkle-and-image-masks) |
| `rate` | [Motion destination and completion](fairy.md#motion-destination-and-completion), [Sparkle and image masks](fairy.md#sparkle-and-image-masks) |
| `recap` | [Opal startup](opal.md#opal-startup) |
| `recommendations` | [Opal encounter preview](opal-events.md#opal-encounter-preview) |
| `redraw` | [Geometry and dragging](interaction.md#geometry-and-dragging), [Scrolled media and viewport geometry](graphics.md#scrolled-media-and-viewport-geometry) |
| `resetresult` | [Opal startup](opal.md#opal-startup) |
| `response` | [Opal encounter preview](opal-events.md#opal-encounter-preview) |
| `responsecount` | [Opal encounter preview](opal-events.md#opal-encounter-preview) |
| `responseheight` | [Opal encounter preview](opal-events.md#opal-encounter-preview) |
| `restore` | [Opal startup](opal.md#opal-startup) |
| `result` | [Opal encounter preview](opal-events.md#opal-encounter-preview) |
| `resultheight` | [Opal encounter preview](opal-events.md#opal-encounter-preview) |
| `resulttext` | [Opal encounter preview](opal-events.md#opal-encounter-preview) |
| `ringmember` | [Opal startup](opal.md#opal-startup) |
| `ringposition` | [Opal startup](opal.md#opal-startup) |
| `rye` | [Opal land and herd projections](opal.md#opal-land-and-herd-projections) |
| `sacrifices` | [Opal heroquests](opal-campaign.md#opal-heroquests) |
| `sacrifknown` | [Opal startup](opal.md#opal-startup) |
| `saga` | [Opal startup](opal.md#opal-startup) |
| `sagafirst` | [Opal startup](opal.md#opal-startup) |
| `sagaheight` | [Opal startup](opal.md#opal-startup) |
| `sagaindex` | [Opal startup](opal.md#opal-startup) |
| `sagalast` | [Opal startup](opal.md#opal-startup) |
| `save` | [Opal startup](opal.md#opal-startup) |
| `scenetype` | [Opal startup](opal.md#opal-startup) |
| `scrolloffset` | [Geometry and dragging](interaction.md#geometry-and-dragging), [Scrolled media and viewport geometry](graphics.md#scrolled-media-and-viewport-geometry) |
| `season` | [Opal startup](opal.md#opal-startup) |
| `sheep` | [Opal land and herd projections](opal.md#opal-land-and-herd-projections) |
| `shift` | [Hoo Logic modifier keys](hoologic.md#hoo-logic-modifier-keys) |
| `shortinfo` | [Opal startup](opal.md#opal-startup) |
| `sick` | [Opal startup](opal.md#opal-startup) |
| `size` | [Rotator fields and geometry](thereware.md#rotator-fields-and-geometry) |
| `skilltext` | [Opal startup](opal.md#opal-startup) |
| `sortascend` | [List iteration](standard.md#list-iteration) |
| `sortdescend` | [List iteration](standard.md#list-iteration) |
| `sortedleaders` | [Opal startup](opal.md#opal-startup) |
| `sortorder` | [Opal startup](opal.md#opal-startup) |
| `sourcepane` | [Painter and writable cels](hoologic.md#painter-and-writable-cels) |
| `speaker` | [Opal encounter preview](opal-events.md#opal-encounter-preview) |
| `steletemple` | [Opal startup](opal.md#opal-startup) |
| `steps` | [Motion destination and completion](fairy.md#motion-destination-and-completion) |
| `stmagic` | [Opal startup](opal.md#opal-startup) |
| `templename` | [Opal heroquests](opal-campaign.md#opal-heroquests), [Opal startup](opal.md#opal-startup) |
| `temples` | [Opal heroquests](opal-campaign.md#opal-heroquests) |
| `templetext` | [Opal heroquests](opal-campaign.md#opal-heroquests) |
| `text` | [Opal encounter preview](opal-events.md#opal-encounter-preview), [Opal startup](opal.md#opal-startup) |
| `textheight` | [Journal line access](interaction.md#journal-line-access), [Opal encounter preview](opal-events.md#opal-encounter-preview) |
| `textscrolls` | [Opal encounter preview](opal-events.md#opal-encounter-preview) |
| `thralls` | [Opal founding snapshot and turns](opal.md#opal-founding-snapshot-and-turns) |
| `trade` | [Opal startup](opal.md#opal-startup) |
| `tradeclan` | [Opal startup](opal.md#opal-startup) |
| `trademarkettext` | [Opal startup](opal.md#opal-startup) |
| `tradeok` | [Opal startup](opal.md#opal-startup) |
| `treasurecount` | [Opal startup](opal.md#opal-startup) |
| `treasureexplain` | [Opal startup](opal.md#opal-startup) |
| `treasuretext` | [Opal startup](opal.md#opal-startup) |
| `tribename` | [Opal startup](opal.md#opal-startup) |
| `tribenames` | [Opal startup](opal.md#opal-startup) |
| `tula` | [Opal startup](opal.md#opal-startup) |
| `type` | [Motion destination and completion](fairy.md#motion-destination-and-completion), [Rubber band selection](fairy.md#rubber-band-selection) |
| `usertimeout` | [Project inactivity timer](messages.md#project-inactivity-timer) |
| `value` | [Opal startup](opal.md#opal-startup) |
| `version` | [Opal startup](opal.md#opal-startup) |
| `warriormorale` | [Opal startup](opal.md#opal-startup) |
| `whatchoice` | [Opal encounter preview](opal-events.md#opal-encounter-preview) |
| `wheat` | [Opal land and herd projections](opal.md#opal-land-and-herd-projections) |
| `wideresponseh` | [Opal encounter preview](opal-events.md#opal-encounter-preview) |
| `width` | [Bitmap variable and storage](bitmap.md#bitmap-variable-and-storage), [Rotator fields and geometry](thereware.md#rotator-fields-and-geometry) |
| `wildland` | [Opal land and herd projections](opal.md#opal-land-and-herd-projections) |
| `windows` | [Opal startup](opal.md#opal-startup) |
| `winlose` | [Opal encounter preview](opal-events.md#opal-encounter-preview) |
| `winsndbuffersize` | [World manager and cursor](interaction.md#world-manager-and-cursor) |
| `wounded` | [Opal startup](opal.md#opal-startup) |
| `wrap` | [Opal startup](opal.md#opal-startup) |
| `x` | [Rotator fields and geometry](thereware.md#rotator-fields-and-geometry) |
| `y` | [Rotator fields and geometry](thereware.md#rotator-fields-and-geometry) |
| `year` | [Opal startup](opal.md#opal-startup) |

# mTropolis implementation and API inventory

[Build](../README.md) / [Game policies](#game-policies) / [Hacks](#hacks) / [Quirks](#quirks) / [Phase 2 audit](phase-2-audit.md) / [Reproduction](#regeneration) / [Diary](dev-diary.md#following-a-photograph)

ScummVM `2bbefad4a420d18cb50a67e18749df05638f1c9e` with [patches/series](../patches/series). Verified 1352 mapped entries in 39 files across 153 cases. Engine digest `57ea6302c33436a73fad015c8fb4e77fbfc647594e0bd1b55c2108b2c794136f`.

Every section gives the behavior, game requirement and a proposed regression. Use the [checklist](../CHECKLIST.md) for actual validation status. The tables count declarations and definitions separately. Fields, nested types, helpers and macro handlers are included. These are internal C++ contracts. The script interface is a smaller subset. Jump to [events](#events-and-numeric-attributes), [attributes](#script-attributes), [plug-ins](#plug-in-dispatch) or [integration](#c-integration-notes).

Paths start at engines/mtropolis/ in the patched tree. Line links open the first changed line in the corresponding patch. The source number is the declaration start. Scope omits MTropolis. Inside a namespace or class, combine Scope with the name in the signature. A previous signature is shown only when it differs. Removed rows use the original source line. A field rename appears as removal plus addition.

## Find a subsystem

| Cases | Entries |
| --- | ---: |
| [Boot and project policy](#boot-and-project-policy) | 12 |
| [Binding copied locals](#binding-copied-locals) | 3 |
| [Aliases and clone ownership](#aliases-and-clone-ownership) | 12 |
| [Command queue and frame order](#command-queue-and-frame-order) | 2 |
| [Tree insertion and layers](#tree-insertion-and-layers) | 6 |
| [Element identity and loop](#element-identity-and-loop) | 2 |
| [Behavior navigation](#behavior-navigation) | 3 |
| [World manager and cursor](#world-manager-and-cursor) | 9 |
| [World manager operands](#world-manager-operands) | 9 |
| [Rectangle values and spatial literals](#rectangle-values-and-spatial-literals) | 25 |
| [World manager spatial queries](#world-manager-spatial-queries) | 9 |
| [Overlapping scene assets](#overlapping-scene-assets) | 4 |
| [Project redraw timing](#project-redraw-timing) | 8 |
| [Scene stack and return](#scene-stack-and-return) | 6 |
| [Visibility and mouse routing](#visibility-and-mouse-routing) | 9 |
| [Visibility across a parent change](#visibility-across-a-parent-change) | 8 |
| [Geometry and dragging](#geometry-and-dragging) | 12 |
| [Contacts and boundaries](#contacts-and-boundaries) | 9 |
| [Vectors and point writes](#vectors-and-point-writes) | 9 |
| [Point fields](#point-fields) | 10 |
| [Reference comparison](#reference-comparison) | 2 |
| [Failed If Messenger conditions](#failed-if-messenger-conditions) | 1 |
| [Notebook capacity](#notebook-capacity) | 2 |
| [Messenger variables and incoming data](#messenger-variables-and-incoming-data) | 8 |
| [Script sends and destination](#script-sends-and-destination) | 5 |
| [Windows Set assignments](#windows-set-assignments) | 3 |
| [Object reference variables](#object-reference-variables) | 8 |
| [List insertion and types](#list-insertion-and-types) | 9 |
| [Notebook position order](#notebook-position-order) | 3 |
| [Startup file selection](#startup-file-selection) | 6 |
| [Native records and notebook data](#native-records-and-notebook-data) | 11 |
| [Motion and path endpoints](#motion-and-path-endpoints) | 11 |
| [Timer fairness](#timer-fairness) | 11 |
| [Cabin photograph weight](#cabin-photograph-weight) | 2 |
| [Empty object references](#empty-object-references) | 2 |
| [Margin photograph weight](#margin-photograph-weight) | 3 |
| [Manny kit state](#manny-kit-state) | 2 |
| [Reading a variable through .object](#reading-a-variable-through-object) | 1 |
| [Bitmap variable and storage](#bitmap-variable-and-storage) | 20 |
| [Bitmap capture and compositing](#bitmap-capture-and-compositing) | 17 |
| [Bitmap files](#bitmap-files) | 24 |
| [Bitmap display and removal](#bitmap-display-and-removal) | 18 |
| [Bitmap scaling](#bitmap-scaling) | 10 |
| [Rotator fields and geometry](#rotator-fields-and-geometry) | 41 |
| [Tracker input](#tracker-input) | 8 |
| [Movie commands and ranges](#movie-commands-and-ranges) | 6 |
| [Movie colors](#movie-colors) | 3 |
| [Asset writes and preloading](#asset-writes-and-preloading) | 25 |
| [Image clipping and conversion](#image-clipping-and-conversion) | 9 |
| [Indexed transparent color](#indexed-transparent-color) | 2 |
| [Rotated drawing and hit tests](#rotated-drawing-and-hit-tests) | 12 |
| [Media cue ranges](#media-cue-ranges) | 8 |
| [Animation range assignments](#animation-range-assignments) | 5 |
| [Sound activation](#sound-activation) | 1 |
| [Text focus and editing](#text-focus-and-editing) | 17 |
| [Calculated labels and fonts](#calculated-labels-and-fonts) | 6 |
| [Transitions and palettes](#transitions-and-palettes) | 22 |
| [World Broke registration](#world-broke-registration) | 2 |
| [Island legacy props](#island-legacy-props) | 4 |
| [Motion destination and completion](#motion-destination-and-completion) | 55 |
| [Sparkle and image masks](#sparkle-and-image-masks) | 47 |
| [Painter and writable cels](#painter-and-writable-cels) | 26 |
| [On-demand sound selection](#on-demand-sound-selection) | 2 |
| [Missing host animation range](#missing-host-animation-range) | 4 |
| [Scrolled media and viewport geometry](#scrolled-media-and-viewport-geometry) | 8 |
| [Hoo Logic modifier keys](#hoo-logic-modifier-keys) | 3 |
| [Hoo Logic picture export](#hoo-logic-picture-export) | 2 |
| [Element Zoom and Iris](#element-zoom-and-iris) | 12 |
| [Printable bitmap pages](#printable-bitmap-pages) | 13 |
| [Journal line access](#journal-line-access) | 4 |
| [Keyboard control characters](#keyboard-control-characters) | 3 |
| [Project close notification](#project-close-notification) | 1 |
| [AlienWriter and ACod](#alienwriter-and-acod) | 39 |
| [Rubber band selection](#rubber-band-selection) | 25 |
| [Windows 2.0 records](#windows-20-records) | 8 |
| [Embedded Windows palettes](#embedded-windows-palettes) | 9 |
| [Named MiniScript functions](#named-miniscript-functions) | 11 |
| [Windows 2.0 integer arithmetic](#windows-20-integer-arithmetic) | 15 |
| [Text replacement and append](#text-replacement-and-append) | 6 |
| [Standalone Windows projects](#standalone-windows-projects) | 2 |
| [Opal startup](#opal-startup) | 23 |
| [World Manager return history](#world-manager-return-history) | 4 |
| [Opal founding snapshot and turns](#opal-founding-snapshot-and-turns) | 50 |
| [Opal land and herd projections](#opal-land-and-herd-projections) | 17 |
| [Opal council generation and advice](#opal-council-generation-and-advice) | 19 |
| [Opal encounter preview](#opal-encounter-preview) | 27 |
| [Opal in-memory Saga](#opal-in-memory-saga) | 3 |
| [Graphic overlays and Mercury timers](#graphic-overlays-and-mercury-timers) | 18 |
| [Opal partial random events and referrals](#opal-partial-random-events-and-referrals) | 23 |
| [Opal hunting and clan state](#opal-hunting-and-clan-state) | 10 |
| [Nested returns](#nested-returns) | 1 |
| [Opal treasure inventory](#opal-treasure-inventory) | 4 |
| [Opal triggers and news](#opal-triggers-and-news) | 11 |
| [Opal escort choices and leaders](#opal-escort-choices-and-leaders) | 12 |
| [Opal Sacred Time comparison](#opal-sacred-time-comparison) | 7 |
| [Opal divination](#opal-divination) | 7 |
| [Opal age cohorts and births](#opal-age-cohorts-and-births) | 6 |
| [Opal markets and craft production](#opal-markets-and-craft-production) | 9 |
| [Opal farming and rations](#opal-farming-and-rations) | 17 |
| [Cropped scrolling images](#cropped-scrolling-images) | 2 |
| [Opal map and mission controls](#opal-map-and-mission-controls) | 5 |
| [Opal fractional news effects](#opal-fractional-news-effects) | 4 |
| [Opal health changes](#opal-health-changes) | 5 |
| [Opal script variables](#opal-script-variables) | 2 |
| [Opal barter](#opal-barter) | 4 |
| [Opal caravan dispatch and return](#opal-caravan-dispatch-and-return) | 7 |
| [Opal interactive news](#opal-interactive-news) | 5 |
| [Opal treasure transactions](#opal-treasure-transactions) | 6 |
| [Opal mission contests](#opal-mission-contests) | 3 |
| [Opal mission dialogue](#opal-mission-dialogue) | 5 |
| [Opal personal injuries](#opal-personal-injuries) | 2 |
| [Opal interception on the map](#opal-interception-on-the-map) | 3 |
| [Opal mission priority](#opal-mission-priority) | 1 |
| [Opal disputed treasure](#opal-disputed-treasure) | 1 |
| [Opal clan names on the map](#opal-clan-names-on-the-map) | 3 |
| [Opal scheduled reports and missions](#opal-scheduled-reports-and-missions) | 4 |
| [Opal encounter panels](#opal-encounter-panels) | 6 |
| [Opal encounter setup](#opal-encounter-setup) | 7 |
| [Shared save errors](#shared-save-errors) | 1 |
| [Opal campaign checkpoints](#opal-campaign-checkpoints) | 12 |
| [Opal names](#opal-names) | 10 |
| [Opal clan selection](#opal-clan-selection) | 10 |
| [Opal encounter effects](#opal-encounter-effects) | 4 |
| [Opal emissaries and trade orders](#opal-emissaries-and-trade-orders) | 7 |
| [Opal relations](#opal-relations) | 2 |
| [Opaque color conversion](#opaque-color-conversion) | 1 |
| [Opal temples](#opal-temples) | 13 |
| [Opal nested encounters](#opal-nested-encounters) | 8 |
| [Opal heroquests](#opal-heroquests) | 10 |
| [Opal prophecy](#opal-prophecy) | 2 |
| [Opal set iteration](#opal-set-iteration) | 3 |
| [Opal negotiation context](#opal-negotiation-context) | 3 |
| [Opal diplomacy and membership](#opal-diplomacy-and-membership) | 7 |
| [Opal annual duties](#opal-annual-duties) | 2 |
| [Opal nominees](#opal-nominees) | 2 |
| [Opal campaign tests](#opal-campaign-tests) | 2 |
| [Opal ending](#opal-ending) | 2 |
| [Opal skill changes](#opal-skill-changes) | 2 |
| [Opal skill descriptions](#opal-skill-descriptions) | 3 |
| [Opal Sacred Time allocations](#opal-sacred-time-allocations) | 2 |
| [Opal opposed tests](#opal-opposed-tests) | 1 |
| [Opal skill amounts](#opal-skill-amounts) | 1 |
| [Windows 2.0 cue, system and printing records](#windows-20-cue-system-and-printing-records) | 8 |
| [Windows 2.0 effects and save destinations](#windows-20-effects-and-save-destinations) | 11 |
| [Loops and display updates](#loops-and-display-updates) | 10 |
| [Named font fallback](#named-font-fallback) | 1 |
| [Names and display properties](#names-and-display-properties) | 8 |
| [List iteration](#list-iteration) | 13 |
| [Indexed children](#indexed-children) | 9 |
| [Write through a message or list](#write-through-a-message-or-list) | 6 |
| [Cursor hit testing and visual state](#cursor-hit-testing-and-visual-state) | 3 |
| [Project inactivity timer](#project-inactivity-timer) | 12 |
| [Shared scene during teardown](#shared-scene-during-teardown) | 6 |

## Events and numeric attributes

Direct EventIDs and AttributeIDs references in added lines, resolved against runtime.h. These IDs already exist at the pin. An event type and its eventInfo are separate.

| Constant | Decimal | Use |
| --- | ---: | --- |
| `kAttribLoop` | 57 | [Element identity and loop](#element-identity-and-loop) |
| `kSceneStarted` | 101 | [Scene stack and return](#scene-stack-and-return) |
| `kStop` | 202 | [Movie commands and ranges](#movie-commands-and-ranges) |
| `kElementEnableEdit` | 207 | [Text focus and editing](#text-focus-and-editing) |
| `kElementSelect` | 209 | [Text focus and editing](#text-focus-and-editing) |
| `kElementDeselect` | 210 | [Text focus and editing](#text-focus-and-editing) |
| `kElementUpdatedCalculated` | 219 | [Text focus and editing](#text-focus-and-editing), [Visibility and mouse routing](#visibility-and-mouse-routing) |
| `kElementDisableEdit` | 220 | [Text focus and editing](#text-focus-and-editing) |
| `kClone` | 226 | [Command queue and frame order](#command-queue-and-frame-order) |
| `kKill` | 228 | [Command queue and frame order](#command-queue-and-frame-order) |
| `kMouseDown` | 301 | [Tracker input](#tracker-input) |
| `kMouseUp` | 302 | [Tracker input](#tracker-input) |
| `kMouseTracking` | 307 | [Painter and writable cels](#painter-and-writable-cels), [Tracker input](#tracker-input) |
| `kSharedSceneSceneChanged` | 402 | [Scene stack and return](#scene-stack-and-return) |
| `kSharedSceneNoNextScene` | 403 | [Scene stack and return](#scene-stack-and-return) |
| `kSharedSceneNoPrevScene` | 404 | [Scene stack and return](#scene-stack-and-return) |
| `kMotionStarted` | 501 | [Motion and path endpoints](#motion-and-path-endpoints) |
| `kMotionEnded` | 502 | [Motion and path endpoints](#motion-and-path-endpoints) |
| `kDo` | 505 | [List iteration](#list-iteration) |
| `kPause` | 801 | [Command queue and frame order](#command-queue-and-frame-order) |
| `kUnpause` | 802 | [Command queue and frame order](#command-queue-and-frame-order) |
| `kTogglePause` | 803 | [Command queue and frame order](#command-queue-and-frame-order) |
| `kAtFirstCel` | 804 | [Asset writes and preloading](#asset-writes-and-preloading) |
| `kAtLastCel` | 805 | [World Broke registration](#world-broke-registration) |
| `kAuthorMessage` | 900 | [AlienWriter and ACod](#alienwriter-and-acod), [Boot and project policy](#boot-and-project-policy), [Script sends and destination](#script-sends-and-destination), [Tracker input](#tracker-input), [World Broke registration](#world-broke-registration) |
| `kElementScrollUp` | 1001 | [Opal startup](#opal-startup), [Scrolled media and viewport geometry](#scrolled-media-and-viewport-geometry) |
| `kElementScrollDown` | 1002 | [Opal startup](#opal-startup), [Scrolled media and viewport geometry](#scrolled-media-and-viewport-geometry) |
| `kElementScrollRight` | 1005 | [Scrolled media and viewport geometry](#scrolled-media-and-viewport-geometry) |
| `kElementScrollLeft` | 1006 | [Scrolled media and viewport geometry](#scrolled-media-and-viewport-geometry) |
| `kUserTimeout` | 1801 | [Project inactivity timer](#project-inactivity-timer) |
| `kProjectEnded` | 1803 | [Project close notification](#project-close-notification) |
| `kParentEnabled` | 2001 | [Rubber band selection](#rubber-band-selection), [Scene stack and return](#scene-stack-and-return) |
| `kParentDisabled` | 2002 | [Rubber band selection](#rubber-band-selection) |

Additional context includes Show 222, Hide 223 and Parent Changed 227. Movie Stop 202 replaces Pause 801 in the modified notification. Attribute 57 is loop. Other existing attribute codes include width 2, height 3, range 5, text 7 and visible 58. Get 1300 and Set 1200 are events. Script name lookup also works independently of numeric IDs. For Author Message 900, World Broke info 488 selects the ambient repair and 113 can enqueue 340. At Last Cel 805 uses info zero for Manny. See the [exact predicates](phase-2-audit.md#the-day-the-world-broke).

## Script attributes

Literal attribute tests on added lines are indexed below. Also follow loop, visible, parent, range.start and range.end through their existing dispatch branches. Behavior children and calculated label names come from each project.

| Attribute | Implementation |
| --- | --- |
| `advanceturn` | [Opal startup](#opal-startup) |
| `advancing` | [Opal startup](#opal-startup) |
| `adviceheight` | [Opal encounter preview](#opal-encounter-preview), [Opal startup](#opal-startup) |
| `advicetext` | [Opal encounter preview](#opal-encounter-preview), [Opal startup](#opal-startup) |
| `age` | [Opal startup](#opal-startup) |
| `allianceok` | [Opal startup](#opal-startup) |
| `alltext` | [Opal startup](#opal-startup) |
| `alt` | [Hoo Logic modifier keys](#hoo-logic-modifier-keys) |
| `angle` | [Rotator fields and geometry](#rotator-fields-and-geometry) |
| `answer` | [Opal startup](#opal-startup) |
| `append` | [Journal line access](#journal-line-access) |
| `asset` | [Asset writes and preloading](#asset-writes-and-preloading), [Movie commands and ranges](#movie-commands-and-ranges), [Names and display properties](#names-and-display-properties), [Opal encounter preview](#opal-encounter-preview) |
| `autosharedscene` | [World manager and cursor](#world-manager-and-cursor) |
| `axisoffset` | [Rotator fields and geometry](#rotator-fields-and-geometry) |
| `backgroundhght` | [Opal encounter preview](#opal-encounter-preview) |
| `backgroundpos` | [Opal encounter preview](#opal-encounter-preview) |
| `barley` | [Opal land and herd projections](#opal-land-and-herd-projections) |
| `canimprove` | [Opal startup](#opal-startup) |
| `caption` | [Opal encounter preview](#opal-encounter-preview) |
| `captionheight` | [Opal encounter preview](#opal-encounter-preview) |
| `caravans` | [Opal startup](#opal-startup) |
| `carlmorale` | [Opal startup](#opal-startup) |
| `cattle` | [Opal land and herd projections](#opal-land-and-herd-projections) |
| `childelem` | [Element identity and loop](#element-identity-and-loop), [Indexed children](#indexed-children) |
| `childelemcount` | [Element identity and loop](#element-identity-and-loop) |
| `childindex` | [Behavior navigation](#behavior-navigation), [Element identity and loop](#element-identity-and-loop) |
| `childmod` | [Behavior navigation](#behavior-navigation), [Element identity and loop](#element-identity-and-loop), [Indexed children](#indexed-children) |
| `childmodcount` | [Behavior navigation](#behavior-navigation), [Element identity and loop](#element-identity-and-loop) |
| `childobject` | [Indexed children](#indexed-children) |
| `childobjectcount` | [Behavior navigation](#behavior-navigation) |
| `children` | [Opal startup](#opal-startup) |
| `clan` | [Opal startup](#opal-startup) |
| `clancenter` | [Opal startup](#opal-startup) |
| `clancount` | [Opal startup](#opal-startup) |
| `claninfo` | [Opal startup](#opal-startup) |
| `clanlist` | [Opal encounter preview](#opal-encounter-preview) |
| `clannames` | [Opal startup](#opal-startup) |
| `clansknowntext` | [Opal startup](#opal-startup) |
| `clantype` | [Opal startup](#opal-startup) |
| `clantypetext` | [Opal startup](#opal-startup) |
| `classid` | [Asset writes and preloading](#asset-writes-and-preloading), [Journal line access](#journal-line-access), [Movie commands and ranges](#movie-commands-and-ranges), [Names and display properties](#names-and-display-properties), [Opal encounter preview](#opal-encounter-preview) |
| `clearreturnlist` | [World manager and cursor](#world-manager-and-cursor) |
| `color` | [Opal startup](#opal-startup) |
| `command` | [Hoo Logic modifier keys](#hoo-logic-modifier-keys) |
| `completed` | [Opal startup](#opal-startup) |
| `continue` | [Opal startup](#opal-startup) |
| `control` | [Hoo Logic modifier keys](#hoo-logic-modifier-keys) |
| `cropland` | [Opal land and herd projections](#opal-land-and-herd-projections) |
| `cropsize` | [Geometry and dragging](#geometry-and-dragging), [Scrolled media and viewport geometry](#scrolled-media-and-viewport-geometry) |
| `cursor` | [World manager and cursor](#world-manager-and-cursor) |
| `cursorelement` | [World manager and cursor](#world-manager-and-cursor) |
| `cursorhotspot` | [World manager and cursor](#world-manager-and-cursor) |
| `curtemple` | [Opal startup](#opal-startup) |
| `debugfile` | [Opal startup](#opal-startup) |
| `deitye` | [Opal startup](#opal-startup) |
| `deitym` | [Opal startup](#opal-startup) |
| `dest` | [Motion destination and completion](#motion-destination-and-completion) |
| `done` | [Opal encounter preview](#opal-encounter-preview) |
| `doresponse` | [Opal startup](#opal-startup) |
| `editable` | [Journal line access](#journal-line-access) |
| `element` | [Behavior navigation](#behavior-navigation) |
| `elementatpoint` | [World manager operands](#world-manager-operands), [World manager spatial queries](#world-manager-spatial-queries) |
| `elementindex` | [Element identity and loop](#element-identity-and-loop) |
| `elementinrect` | [World manager operands](#world-manager-operands), [World manager spatial queries](#world-manager-spatial-queries) |
| `emissaries` | [Opal startup](#opal-startup) |
| `expectedharvest` | [Opal startup](#opal-startup) |
| `expectedherds` | [Opal startup](#opal-startup) |
| `expectedhunting` | [Opal startup](#opal-startup) |
| `favorok` | [Opal startup](#opal-startup) |
| `feudok` | [Opal startup](#opal-startup) |
| `firstturn` | [Opal startup](#opal-startup) |
| `food` | [Opal land and herd projections](#opal-land-and-herd-projections) |
| `foralldo` | [List iteration](#list-iteration) |
| `forecast` | [Opal startup](#opal-startup) |
| `frequency` | [Motion destination and completion](#motion-destination-and-completion) |
| `gamemode` | [Names and display properties](#names-and-display-properties) |
| `gender` | [Opal startup](#opal-startup) |
| `globaloffset` | [Geometry and dragging](#geometry-and-dragging), [Scrolled media and viewport geometry](#scrolled-media-and-viewport-geometry) |
| `globalposition` | [Geometry and dragging](#geometry-and-dragging), [Scrolled media and viewport geometry](#scrolled-media-and-viewport-geometry) |
| `goods` | [Opal startup](#opal-startup) |
| `hasadvice` | [Opal encounter preview](#opal-encounter-preview) |
| `havefortification` | [Opal startup](#opal-startup) |
| `havemagic` | [Opal startup](#opal-startup) |
| `height` | [Bitmap variable and storage](#bitmap-variable-and-storage), [Rotator fields and geometry](#rotator-fields-and-geometry) |
| `horses` | [Opal land and herd projections](#opal-land-and-herd-projections) |
| `housecarls` | [Opal founding snapshot and turns](#opal-founding-snapshot-and-turns) |
| `initialize` | [Opal startup](#opal-startup) |
| `ink` | [Rotator fields and geometry](#rotator-fields-and-geometry) |
| `innerpatrol` | [Opal land and herd projections](#opal-land-and-herd-projections) |
| `insert` | [List insertion and types](#list-insertion-and-types) |
| `isalive` | [Opal startup](#opal-startup) |
| `isavailable` | [Opal startup](#opal-startup) |
| `ishealthy` | [Opal startup](#opal-startup) |
| `ishome` | [Opal startup](#opal-startup) |
| `isonring` | [Opal startup](#opal-startup) |
| `issick` | [Opal startup](#opal-startup) |
| `iswounded` | [Opal startup](#opal-startup) |
| `king` | [Opal startup](#opal-startup) |
| `kingship` | [Opal startup](#opal-startup) |
| `knownclan` | [Opal encounter preview](#opal-encounter-preview), [Opal startup](#opal-startup) |
| `knowndeity` | [Opal heroquests](#opal-heroquests) |
| `leader` | [Opal heroquests](#opal-heroquests), [Opal startup](#opal-startup) |
| `lifemax` | [Sparkle and image masks](#sparkle-and-image-masks) |
| `lifemin` | [Sparkle and image masks](#sparkle-and-image-masks) |
| `linecount` | [Journal line access](#journal-line-access) |
| `lineheight` | [Journal line access](#journal-line-access) |
| `list` | [Opal encounter preview](#opal-encounter-preview), [Opal startup](#opal-startup) |
| `listcount` | [Opal encounter preview](#opal-encounter-preview), [Opal startup](#opal-startup) |
| `macintosh` | [Opal startup](#opal-startup) |
| `macsndbuffersize` | [World manager and cursor](#world-manager-and-cursor) |
| `magic` | [Opal startup](#opal-startup) |
| `magicexplain` | [Opal startup](#opal-startup) |
| `magicknown` | [Opal startup](#opal-startup) |
| `magictext` | [Opal startup](#opal-startup) |
| `marketsizetext` | [Opal startup](#opal-startup) |
| `maxmagic` | [Opal startup](#opal-startup) |
| `maxtemple` | [Opal heroquests](#opal-heroquests) |
| `maxvalue` | [Opal encounter preview](#opal-encounter-preview) |
| `mediasize` | [Asset writes and preloading](#asset-writes-and-preloading) |
| `midinfo` | [Opal startup](#opal-startup) |
| `minvalue` | [Opal encounter preview](#opal-encounter-preview) |
| `minwildland` | [Opal startup](#opal-startup) |
| `modifier` | [Opal startup](#opal-startup) |
| `moodtext` | [Opal startup](#opal-startup) |
| `music` | [Opal encounter preview](#opal-encounter-preview) |
| `muster` | [Opal founding snapshot and turns](#opal-founding-snapshot-and-turns) |
| `myth` | [Opal heroquests](#opal-heroquests) |
| `mythname` | [Opal startup](#opal-startup) |
| `name` | [Opal startup](#opal-startup), [Reading a variable through .object](#reading-a-variable-through-object) |
| `namee` | [Opal startup](#opal-startup) |
| `namel` | [Opal startup](#opal-startup) |
| `namen` | [Opal startup](#opal-startup) |
| `newsresponseh` | [Opal encounter preview](#opal-encounter-preview) |
| `nextscene` | [Opal startup](#opal-startup) |
| `nthelement` | [Indexed children](#indexed-children) |
| `object` | [Bitmap variable and storage](#bitmap-variable-and-storage), [Reading a variable through .object](#reading-a-variable-through-object), [Reference comparison](#reference-comparison) |
| `objectid` | [Element identity and loop](#element-identity-and-loop) |
| `opint` | [World manager operands](#world-manager-operands) |
| `oppoint` | [World manager and cursor](#world-manager-and-cursor), [World manager operands](#world-manager-operands) |
| `oprect` | [World manager and cursor](#world-manager-and-cursor), [World manager operands](#world-manager-operands) |
| `option` | [Hoo Logic modifier keys](#hoo-logic-modifier-keys) |
| `oslvariable` | [Opal startup](#opal-startup) |
| `outerpatrol` | [Opal land and herd projections](#opal-land-and-herd-projections) |
| `paintbrush` | [Painter and writable cels](#painter-and-writable-cels) |
| `paintentirepane` | [Painter and writable cels](#painter-and-writable-cels) |
| `pastures` | [Opal land and herd projections](#opal-land-and-herd-projections) |
| `picture` | [Opal encounter preview](#opal-encounter-preview) |
| `picturee` | [Opal startup](#opal-startup) |
| `picturel` | [Opal startup](#opal-startup) |
| `picturem` | [Opal startup](#opal-startup) |
| `pigs` | [Opal land and herd projections](#opal-land-and-herd-projections) |
| `playertype` | [Names and display properties](#names-and-display-properties) |
| `population` | [Opal startup](#opal-startup) |
| `powerpoints` | [Opal land and herd projections](#opal-land-and-herd-projections) |
| `prefs` | [Opal startup](#opal-startup) |
| `preload` | [Asset writes and preloading](#asset-writes-and-preloading) |
| `priorityscene` | [Opal startup](#opal-startup) |
| `quest` | [Opal startup](#opal-startup) |
| `quester` | [Opal startup](#opal-startup) |
| `questexplain` | [Opal heroquests](#opal-heroquests) |
| `questperformed` | [Opal heroquests](#opal-heroquests) |
| `questtext` | [Opal heroquests](#opal-heroquests) |
| `radiusmax` | [Sparkle and image masks](#sparkle-and-image-masks) |
| `radiusmin` | [Sparkle and image masks](#sparkle-and-image-masks) |
| `rate` | [Motion destination and completion](#motion-destination-and-completion), [Sparkle and image masks](#sparkle-and-image-masks) |
| `recap` | [Opal startup](#opal-startup) |
| `recommendations` | [Opal encounter preview](#opal-encounter-preview) |
| `redraw` | [Geometry and dragging](#geometry-and-dragging), [Scrolled media and viewport geometry](#scrolled-media-and-viewport-geometry) |
| `resetresult` | [Opal startup](#opal-startup) |
| `response` | [Opal encounter preview](#opal-encounter-preview) |
| `responsecount` | [Opal encounter preview](#opal-encounter-preview) |
| `responseheight` | [Opal encounter preview](#opal-encounter-preview) |
| `restore` | [Opal startup](#opal-startup) |
| `result` | [Opal encounter preview](#opal-encounter-preview) |
| `resultheight` | [Opal encounter preview](#opal-encounter-preview) |
| `resulttext` | [Opal encounter preview](#opal-encounter-preview) |
| `ringmember` | [Opal startup](#opal-startup) |
| `ringposition` | [Opal startup](#opal-startup) |
| `rye` | [Opal land and herd projections](#opal-land-and-herd-projections) |
| `sacrifices` | [Opal heroquests](#opal-heroquests) |
| `sacrifknown` | [Opal startup](#opal-startup) |
| `saga` | [Opal startup](#opal-startup) |
| `sagafirst` | [Opal startup](#opal-startup) |
| `sagaheight` | [Opal startup](#opal-startup) |
| `sagaindex` | [Opal startup](#opal-startup) |
| `sagalast` | [Opal startup](#opal-startup) |
| `save` | [Opal startup](#opal-startup) |
| `scenetype` | [Opal startup](#opal-startup) |
| `scrolloffset` | [Geometry and dragging](#geometry-and-dragging), [Scrolled media and viewport geometry](#scrolled-media-and-viewport-geometry) |
| `season` | [Opal startup](#opal-startup) |
| `sheep` | [Opal land and herd projections](#opal-land-and-herd-projections) |
| `shift` | [Hoo Logic modifier keys](#hoo-logic-modifier-keys) |
| `shortinfo` | [Opal startup](#opal-startup) |
| `sick` | [Opal startup](#opal-startup) |
| `size` | [Rotator fields and geometry](#rotator-fields-and-geometry) |
| `skilltext` | [Opal startup](#opal-startup) |
| `sortascend` | [List iteration](#list-iteration) |
| `sortdescend` | [List iteration](#list-iteration) |
| `sortedleaders` | [Opal startup](#opal-startup) |
| `sortorder` | [Opal startup](#opal-startup) |
| `sourcepane` | [Painter and writable cels](#painter-and-writable-cels) |
| `speaker` | [Opal encounter preview](#opal-encounter-preview) |
| `steletemple` | [Opal startup](#opal-startup) |
| `steps` | [Motion destination and completion](#motion-destination-and-completion) |
| `stmagic` | [Opal startup](#opal-startup) |
| `templename` | [Opal heroquests](#opal-heroquests), [Opal startup](#opal-startup) |
| `temples` | [Opal heroquests](#opal-heroquests) |
| `templetext` | [Opal heroquests](#opal-heroquests) |
| `text` | [Opal encounter preview](#opal-encounter-preview), [Opal startup](#opal-startup) |
| `textheight` | [Journal line access](#journal-line-access), [Opal encounter preview](#opal-encounter-preview) |
| `textscrolls` | [Opal encounter preview](#opal-encounter-preview) |
| `thralls` | [Opal founding snapshot and turns](#opal-founding-snapshot-and-turns) |
| `trade` | [Opal startup](#opal-startup) |
| `tradeclan` | [Opal startup](#opal-startup) |
| `trademarkettext` | [Opal startup](#opal-startup) |
| `tradeok` | [Opal startup](#opal-startup) |
| `treasurecount` | [Opal startup](#opal-startup) |
| `treasureexplain` | [Opal startup](#opal-startup) |
| `treasuretext` | [Opal startup](#opal-startup) |
| `tribename` | [Opal startup](#opal-startup) |
| `tribenames` | [Opal startup](#opal-startup) |
| `tula` | [Opal startup](#opal-startup) |
| `type` | [Motion destination and completion](#motion-destination-and-completion), [Rubber band selection](#rubber-band-selection) |
| `usertimeout` | [Project inactivity timer](#project-inactivity-timer) |
| `value` | [Opal startup](#opal-startup) |
| `version` | [Opal startup](#opal-startup) |
| `warriormorale` | [Opal startup](#opal-startup) |
| `whatchoice` | [Opal encounter preview](#opal-encounter-preview) |
| `wheat` | [Opal land and herd projections](#opal-land-and-herd-projections) |
| `wideresponseh` | [Opal encounter preview](#opal-encounter-preview) |
| `width` | [Bitmap variable and storage](#bitmap-variable-and-storage), [Rotator fields and geometry](#rotator-fields-and-geometry) |
| `wildland` | [Opal land and herd projections](#opal-land-and-herd-projections) |
| `windows` | [Opal startup](#opal-startup) |
| `winlose` | [Opal encounter preview](#opal-encounter-preview) |
| `winsndbuffersize` | [World manager and cursor](#world-manager-and-cursor) |
| `wounded` | [Opal startup](#opal-startup) |
| `wrap` | [Opal startup](#opal-startup) |
| `x` | [Rotator fields and geometry](#rotator-fields-and-geometry) |
| `y` | [Rotator fields and geometry](#rotator-fields-and-geometry) |
| `year` | [Opal startup](#opal-startup) |

## Plug-in dispatch

For the Hoo Logic operations, load validates tagged fields and reads the trigger. linkInternalReferences resolves the variable in scope. visitInternalReferences exposes that binding for clone remapping. respondsToEvent matches the stored trigger and consumeMessage performs the operation. Display can also match removal. These triggers are serialized Event pairs, so there is no single universal capture message number. See [the Bitmap contract](../Uncle%20Albert%20ScummVM%20Technical%20Specification.md) and [kit observations](windows-kit-probe.md).

| Modifier | Tagged fields in record order | Dispatch input or result |
| --- | --- | --- |
| Capture | 1 trigger, 2 bitmap reference | Visual owner bounds at draw time |
| Display | 1 apply, 2 remove, 3 bitmap reference | Apply or restore the original dimensions |
| Scale | 1 trigger, 2 bitmap reference, 4 mode | Current message value supplies the dimensions |
| Import | 1 trigger, 4 path reference, 5 bitmap reference | Read a BMP into the destination slot |
| Save | 1 trigger, 2 bitmap reference, 5 path reference | Write a nonempty slot to a BMP |

Field numbers follow the loader names. Only consumed fields are listed. Import and Save can load with unbound references. Without a valid slot and path their messages have no effect.

For a photograph follow [Bitmap capture and compositing](#bitmap-capture-and-compositing) -> [Bitmap variable and storage](#bitmap-variable-and-storage) -> [Bitmap scaling](#bitmap-scaling) -> [Bitmap files](#bitmap-files) -> [Bitmap display and removal](#bitmap-display-and-removal). Capture can be copied in the same dispatch before the renderer supplies the pixels. File import is the cold-start path.

**Album example.** In the [English Windows camera trace](album-camera.md#camera), album412.MPX offset 0x12022 binds event (900,93) to Bitmap 19e681. At dispatch the owner 1a47a3 reserves the surface. The page-turn script at 0x3412b can copy image.object before renderNormalElement fills the 130 by 75 image. The display record at 0x270a6 uses (900,94). Replacing the surface on scale preserves the earlier copy. On (900,655) script 19f3cc at 0x28f1a copies a string path. Treating that string as an object reference would change the value type. Album supplies these info numbers.

For a drag follow [Tracker input](#tracker-input) -> [Rotator fields and geometry](#rotator-fields-and-geometry) -> [Rotated drawing and hit tests](#rotated-drawing-and-hit-tests). See [field identification and rounding](phase-2-audit.md#rotator-field-identification).

## Boot and project policy

Install the edition suite at player startup. Before project events, Windows 1.x and 2.0 indexed projects select boot asset 1 if it is a color table. Later color table messages still override it. Notebook defaults are shared, then specialized by project. World Broke can request RGB output while the game stays indexed. The root policy is checked again in runFrame. Expected notebook names are album41, voyage and ile_myst.

**Regression** - All four. Launch from separate cold directories, then try a mismatched project and verify no notebook remap.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [hacks.cpp:125](../patches/engine/07-game-quirks.patch#L61) | `HackSuites` | `static void addNotebookQuirks(GameQuirks &q)` |
| Added | [hacks.cpp:186](../patches/engine/07-game-quirks.patch#L122) | `HackSuites` | `void addMagicalAlbumQuirks(const MTropolisGameDescription &desc, Hacks &hacks)` |
| Added | [hacks.cpp:201](../patches/engine/07-game-quirks.patch#L137) | `HackSuites` | `void addFabulousVoyageQuirks(const MTropolisGameDescription &desc, Hacks &hacks)` |
| Added | [hacks.cpp:250](../patches/engine/07-game-quirks.patch#L186) | `HackSuites` | `void addMysteriousIslandQuirks(const MTropolisGameDescription &desc, Hacks &hacks)` |
| Added | [hacks.h:51](../patches/engine/07-game-quirks.patch#L237) | - | `struct GameQuirks` |
| Added | [hacks.h:52](../patches/engine/07-game-quirks.patch#L238) | `GameQuirks` | `const char *expectedProject = nullptr` |
| Added | [hacks.h:53](../patches/engine/07-game-quirks.patch#L239) | `GameQuirks` | `bool nativeStartupFiles = false` |
| Added | [hacks.h:96](../patches/engine/07-game-quirks.patch#L264) | `Hacks` | `GameQuirks game` |
| Added | [hacks.h:114](../patches/engine/07-game-quirks.patch#L274) | `HackSuites` | `void addMagicalAlbumQuirks(const MTropolisGameDescription &desc, Hacks &hacks)` |
| Added | [hacks.h:115](../patches/engine/07-game-quirks.patch#L275) | `HackSuites` | `void addFabulousVoyageQuirks(const MTropolisGameDescription &desc, Hacks &hacks)` |
| Added | [hacks.h:116](../patches/engine/07-game-quirks.patch#L276) | `HackSuites` | `void addMysteriousIslandQuirks(const MTropolisGameDescription &desc, Hacks &hacks)` |
| Changed | [mtropolis.cpp:107](../patches/engine/08-player.patch#L8) | - | `Common::Error MTropolisEngine::run()` |

## Binding copied locals

For MiniScript locals, keep an ID match with the expected name. For a mismatched modifier, look up a named modifier from the nearest scope outwards, keeping the ID if no candidate exists. Preserve the existing fallback on missing IDs. Global references and structural matches keep their old path. Album retains the same-name sound-effect modifier. [The card returns to its initial hidden state](retail-binding.md#the-ball) on the scene move. No title policy participates in binding. See the [original player trace](player-binding.md).

**Regression** - Album ball expansion after restoring Frog, Voyage frog restart and World Broke garden. On expansion require Parent Changed and no extra Hide from the local. Return the ball to the margin and reload.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [runtime.cpp:4443](../patches/engine/01-runtime.patch#L976) | - | `Common::WeakPtr<RuntimeObject> ObjectLinkingScope::resolveLocal(uint32 guid, const Common::String &name) const` |
| Added | [runtime.h:1334](../patches/engine/01-runtime.patch#L3088) | `ObjectLinkingScope` | `Common::WeakPtr<RuntimeObject> resolveLocal(uint32 guid, const Common::String &name) const` |
| Changed | [miniscript.cpp:93](../patches/engine/02-script-and-data.patch#L241) | - | `void MiniscriptReferences::linkInternalReferences(ObjectLinkingScope *scope)` |

## Aliases and clone ownership

Walk structural and modifier children during remapping. Visit the Messenger with-value rather than relying on a cached source. Register instantiated aliases under the authored ID. When instantiating a Windows alias, let nested string and list copies share storage only with a project variable matching the header key, one-based slot, kind and name. Copy the header fields with the variable. A missing or stale slot keeps the clone private.

**Regression** - World Broke terminal and Album copied tools. Change a shared terminal value, revisit and check that ordinary clone-local variables remain separate.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [runtime.cpp:254](../patches/engine/01-runtime.patch#L44) | - | `void ModifierChildCloner::visitChildModifierRef(Common::SharedPtr<Modifier> &modifier)` |
| Changed | [runtime.cpp:367](../patches/engine/01-runtime.patch#L62) | - | `void ObjectRefRemapper::visitChildStructuralRef(Common::SharedPtr<Structural> &structural)` |
| Changed | [runtime.cpp:372](../patches/engine/01-runtime.patch#L73) | - | `void ObjectRefRemapper::visitChildModifierRef(Common::SharedPtr<Modifier> &modifier)` |
| Changed | [runtime.cpp:2355](../patches/engine/01-runtime.patch#L276) | - | `void MessengerSendSpec::visitInternalReferences(IStructuralReferenceVisitor *visitor)` |
| Changed | [runtime.cpp:4097](../patches/engine/01-runtime.patch#L876) | - | `void Structural::materializeDescendents(Runtime *runtime, ObjectLinkingScope *outerScope)` |
| Removed | [runtime.h:1140](../patches/engine/01-runtime.patch#L3080) | `MessengerSendSpec` | `Common::WeakPtr<Modifier> _resolvedVarSource` |
| Added | [runtime.cpp:11732](../patches/engine/01-runtime.patch#L2968) | - | `void VariableModifier::linkSharedStorage(Project *project)` |
| Added | [runtime.h:3269](../patches/engine/01-runtime.patch#L3527) | `VariableModifier` | `void linkSharedStorage(Project *project)` |
| Added | [runtime.h:3297](../patches/engine/01-runtime.patch#L3537) | `VariableModifier` | `uint32 _aliasKey = 0` |
| Added | [runtime.h:3298](../patches/engine/01-runtime.patch#L3538) | `VariableModifier` | `uint16 _aliasSlot = 0` |
| Changed | [runtime.cpp:11711](../patches/engine/01-runtime.patch#L2957) | - | `VariableModifier::VariableModifier(const VariableModifier &other)` |
| Changed | [modifiers.cpp:3806](../patches/engine/03-modifiers-and-saves.patch#L636) | - | `bool StringVariableModifier::load(ModifierLoaderContext &context, const Data::StringVariableModifier &data)` |

## Command queue and frame order

Queue Clone and Kill for runtime handling. Before a move or clone, run eligible scheduled work. Deliver queued messages before a waiting move unless a low-level scene transition is pending. Drain moves in order, including moves enqueued by a move. Once cloning begins, further moves wait for the next poll. Default clone visibility waits for the move queue. Kill still follows clone processing. Also revoke notebook policy on platform or project mismatch and gate transition presentation and autoplay. For 2.0 Attrib Set commands, return from this receiver if the named property has no writable reference. Preserve the enclosing message and normal proxy writes. Direct script assignment still uses normal error handling. For Pause (801), Unpause (802) and Toggle Pause (803), update the state on change and post the resulting 801 or 802 to the receiver’s modifiers. Redundant commands send no second notification. See [the IronWorks timers](player-controls.md#pause-commands).

**Regression** - Album 00-depart. Enumerate tools at zero delay, reparent one, kill its old owner and verify one visible surviving copy. Compare the [native restore trace](scheduler.md#native-order). Verify Garden 9f8a8 sends 51, then 19e971 receives Parent Changed before Kill of 1a11a4. In [Painting level 3](maisy.md#the-placeholder-that-stopped-painting), verify that setting cel on graphic A303 does not prevent 2AF3F forwarding the answer.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [runtime.cpp:4150](../patches/engine/01-runtime.patch#L889) | - | `CORO_BEGIN_DEFINITION(Structural::StructuralConsumeCommandCoroutine)` |
| Changed | [runtime.cpp:4986](../patches/engine/01-runtime.patch#L1046) | - | `bool Runtime::runFrame()` |

## Tree insertion and layers

Default addChild appends on load. A move prepends and can [reset visibility across scenes](#visibility-across-a-parent-change). A clone follows its source and queues visibility after initialization. Collect eligible scene layers before splicing, reserve a block for the copy and guard overflow.

**Regression** - Album scale. Check Previous and Next Element, successive copies, sparse layers 2 and 5 and overflow at 65534. Factory must open.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [runtime.cpp:3953](../patches/engine/01-runtime.patch#L858) | - | `void Structural::addChild(const Common::SharedPtr<Structural> &child, const Structural *after, bool prepend)`<br>Previously `void Structural::addChild(const Common::SharedPtr<Structural>& child)` |
| Changed | [runtime.cpp:5797](../patches/engine/01-runtime.patch#L1419) | - | `void Runtime::executeChangeObjectParent(RuntimeObject *object, RuntimeObject *newParent)` |
| Added | [runtime.cpp:5876](../patches/engine/01-runtime.patch#L1443) | - | `static void collectSceneLayers(Structural *parent, Common::Array<VisualElement *> &layers)` |
| Added | [runtime.cpp:5884](../patches/engine/01-runtime.patch#L1451) | - | `static void insertCloneLayers(VisualElement *scene, Structural *copy)` |
| Changed | [runtime.cpp:5916](../patches/engine/01-runtime.patch#L1491) | - | `void Runtime::executeCloneObject(RuntimeObject *object)` |
| Changed | [runtime.h:2273](../patches/engine/01-runtime.patch#L3277) | `Structural` | `void addChild(const Common::SharedPtr<Structural> &child, const Structural *after = nullptr, bool prepend = false)`<br>Previously `void addChild(const Common::SharedPtr<Structural> &child)` |

## Element identity and loop

Read objectid as the element runtime GUID so clones differ. Return the Boolean loop flag instead of the paused flag and register loop for Get/Set. Attribute lookup can hot-load a scene to resolve its contents.

**Regression** - Album libraries. Read two copies, verify distinct IDs and query a dormant page without starting its audio.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [runtime.cpp:3655](../patches/engine/01-runtime.patch#L772) | - | `bool Structural::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |
| Changed | [runtime.cpp:4919](../patches/engine/01-runtime.patch#L1038) | - | `Runtime::Runtime(OSystem *system, Audio::Mixer *mixer, ISaveUIProvider *saveProvider, ILoadUIProvider *loadProvider, const Common::SharedPtr<SubtitleRenderer> &subRenderer)` |

## Behavior navigation

Resolve behavior children by case-insensitive name. A child variable yields its own write proxy. Distinguish assigning parent from a chained parent write and address the structural owner through element. Compound variables expose their child message container.

**Regression** - Album tools. Set a behavior child, change its parent, then send a cascading message to the compound and count deliveries.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [runtime.cpp:11397](../patches/engine/01-runtime.patch#L2877) | - | `bool Modifier::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |
| Changed | [runtime.cpp:11479](../patches/engine/01-runtime.patch#L2925) | - | `MiniscriptInstructionOutcome Modifier::writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &writeProxy, const Common::String &attrib)` |
| Added | [modifiers.h:1126](../patches/engine/03-modifiers-and-saves.patch#L702) | `CompoundVariableModifier` | `IModifierContainer *getMessagePropagationContainer() override` |

## World manager and cursor

Accept Boolean autosharedscene, point cursorhotspot and cursor or cursorelement writes. Subtract the hotspot from the cached pointer position. Log missing cursor graphics. The Windows setter in [1.x](owner-and-cursor.md#cursor-element) and [2.0](maisy.md#who-catches-the-click) releases the tracked element on failed conversion, empty references and unsuitable targets. A visual element still attaches. Other platforms still require null to clear.

**Regression** - World Broke cursor release and Album tools. Set a nonzero hotspot and verify the tip stays under the mouse through a scene change.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [runtime.cpp:3235](../patches/engine/01-runtime.patch#L566) | - | `MiniscriptInstructionOutcome WorldManagerInterface::writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &result, const Common::String &attrib)` |
| Added | [runtime.cpp:3373](../patches/engine/01-runtime.patch#L676) | - | `MiniscriptInstructionOutcome WorldManagerInterface::setAutoSharedScene(MiniscriptThread *thread, const DynamicValue &value)` |
| Changed | [runtime.cpp:3403](../patches/engine/01-runtime.patch#L709) | - | `MiniscriptInstructionOutcome WorldManagerInterface::setCursor(MiniscriptThread *thread, const DynamicValue &value)` |
| Changed | [runtime.cpp:7204](../patches/engine/01-runtime.patch#L1722) | - | `void Runtime::updateMainWindowCursor()` |
| Changed | [runtime.cpp:7675](../patches/engine/01-runtime.patch#L1839) | - | `void Runtime::updateCursorElementPosition()` |
| Added | [runtime.h:1700](../patches/engine/01-runtime.patch#L3178) | `Runtime` | `void setAutoSharedScene(bool enabled)` |
| Added | [runtime.h:2182](../patches/engine/01-runtime.patch#L3249) | `WorldManagerInterface` | `const Common::Point &getCursorHotspot() const` |
| Added | [runtime.h:2194](../patches/engine/01-runtime.patch#L3261) | `WorldManagerInterface` | `MiniscriptInstructionOutcome setAutoSharedScene(MiniscriptThread *thread, const DynamicValue &value)` |
| Added | [runtime.h:2199](../patches/engine/01-runtime.patch#L3266) | `WorldManagerInterface` | `Common::Point _cursorHotspot` |

## World manager operands

Read opInt and opPoint from the world manager. Point assignments and coordinate writes use the standard proxy. In Windows projects, writes to opInt accept integers and truncate in-range floating values toward zero. Keep the previous value on failure. All three operands, including opRect, reset on project unload. On Windows wm.gameMode and system.gameMode share a false getter. In 1.x either Boolean write stops the script. In 2.0 the same write succeeds. See [the game mode controls](labels-and-numbers.md#game-mode). A valid currentScene assignment samples the mode without clearing it. Mode 7 retains the caller on the scene stack. Values at most 3 and mode 7 request a return entry. Other values request neither flag. A missing parent fails scene validation. See [native calls and limits](scene-operands.md).

**Regression** - Use [the isolated scene test](../tools/check-scene-returns.py) and the [pending queue test](../tools/check-pending-scene.py). Set a mode once, change scene twice and check the saved callers. Verify point coordinates independently. Other platforms retain their former integer writer and one-shot bit tests.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [runtime.cpp:3159](../patches/engine/01-runtime.patch#L493) | - | `WorldManagerInterface::WorldManagerInterface()` |
| Changed | [runtime.cpp:3170](../patches/engine/01-runtime.patch#L509) | - | `bool WorldManagerInterface::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |
| Changed | [runtime.cpp:3477](../patches/engine/01-runtime.patch#L762) | - | `MiniscriptInstructionOutcome SystemInterface::writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &result, const Common::String &attrib)` |
| Added | [runtime.cpp:3162](../patches/engine/01-runtime.patch#L496) | - | `void WorldManagerInterface::resetOperands()` |
| Changed | [runtime.cpp:3321](../patches/engine/01-runtime.patch#L646) | - | `MiniscriptInstructionOutcome WorldManagerInterface::setCurrentScene(MiniscriptThread *thread, const DynamicValue &value)` |
| Added | [runtime.cpp:3306](../patches/engine/01-runtime.patch#L625) | - | `MiniscriptInstructionOutcome WorldManagerInterface::setOpInt(MiniscriptThread *thread, const DynamicValue &value)` |
| Added | [runtime.h:2200](../patches/engine/01-runtime.patch#L3267) | `WorldManagerInterface` | `Common::Point _opPoint` |
| Added | [runtime.h:2178](../patches/engine/01-runtime.patch#L3245) | `WorldManagerInterface` | `void resetOperands()` |
| Added | [runtime.h:2190](../patches/engine/01-runtime.patch#L3257) | `WorldManagerInterface` | `MiniscriptInstructionOutcome setOpInt(MiniscriptThread *thread, const DynamicValue &value)` |

## Rectangle values and spatial literals

Decode internal tag 0x13 as four signed 16-bit coordinates. PushValue accepts points (0x10) and rectangles (0x13) via the existing platform readers. Retain inverted corners. DynamicValue appends a distinct rectangle kind with value equality, copying, destruction and homogeneous list storage. This is an in-memory kind, with no new saved-list tag. See [native conversion and limits](player-controls.md#spatial-queries).

**Regression** - Run a two-instruction script with a negative top and left. Read back the cached operand and copy it through a list. No direct game use found in the eight-project scan.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [data.h:432](../patches/engine/02-script-and-data.patch#L195) | `Data::InternalTypeTaggedValue::TypeCode` | `kRect = 0x13` |
| Added | [data.h:457](../patches/engine/02-script-and-data.patch#L211) | `Data::InternalTypeTaggedValue::ValueUnion` | `Rect asRect` |
| Changed | [miniscript.cpp:286](../patches/engine/02-script-and-data.patch#L307) | - | `template<> bool MiniscriptInstructionLoader<MiniscriptInstructions::PushValue>::loadInstruction(void *dest, uint32 instrFlags, Data::DataReader &instrDataReader, IMiniscriptInstructionParserFeedback &feedback)` |
| Changed | [miniscript.cpp:2066](../patches/engine/02-script-and-data.patch#L856) | `MiniscriptInstructions` | `PushValue::PushValue(DataType dataType, const void *value, bool isLValue)` |
| Changed | [miniscript.cpp:2165](../patches/engine/02-script-and-data.patch#L869) | `MiniscriptInstructions` | `MiniscriptInstructionOutcome PushValue::execute(MiniscriptThread *thread) const` |
| Added | [miniscript.h:346](../patches/engine/02-script-and-data.patch#L1037) | `MiniscriptInstructions::PushValue::DataType` | `kDataTypePoint` |
| Added | [miniscript.h:347](../patches/engine/02-script-and-data.patch#L1038) | `MiniscriptInstructions::PushValue::DataType` | `kDataTypeRect` |
| Added | [miniscript.h:372](../patches/engine/02-script-and-data.patch#L1046) | `MiniscriptInstructions::PushValue::ValueUnion` | `Common::Point point` |
| Added | [miniscript.h:373](../patches/engine/02-script-and-data.patch#L1047) | `MiniscriptInstructions::PushValue::ValueUnion` | `Common::Rect rect` |
| Changed | [runtime.cpp:1124](../patches/engine/01-runtime.patch#L132) | - | `bool DynamicList::createContainerAndSetType(DynamicValueTypes::DynamicValueType type)` |
| Added | [runtime.cpp:655](../patches/engine/01-runtime.patch#L96) | - | `void DynamicListDefaultSetter::defaultSet(Common::Rect &value)` |
| Added | [runtime.cpp:789](../patches/engine/01-runtime.patch#L123) | - | `void DynamicListValueExporter::exportValue(DynamicValue &dynValue, const Common::Rect &value)` |
| Added | [runtime.cpp:713](../patches/engine/01-runtime.patch#L107) | - | `bool DynamicListValueImporter::importValue(const DynamicValue &dynValue, const Common::Rect *&outPtr)` |
| Changed | [runtime.cpp:1772](../patches/engine/01-runtime.patch#L220) | - | `void DynamicValue::clear()` |
| Added | [runtime.cpp:1453](../patches/engine/01-runtime.patch#L182) | - | `const Common::Rect &DynamicValue::getRect() const` |
| Changed | [runtime.cpp:1730](../patches/engine/01-runtime.patch#L211) | - | `bool DynamicValue::operator==(const DynamicValue &other) const` |
| Changed | [runtime.cpp:1911](../patches/engine/01-runtime.patch#L230) | - | `void DynamicValue::setFromOther(const DynamicValue &other)` |
| Added | [runtime.cpp:1533](../patches/engine/01-runtime.patch#L197) | - | `void DynamicValue::setRect(const Common::Rect &value)` |
| Added | [runtime.h:592](../patches/engine/01-runtime.patch#L3032) | `DynamicListDefaultSetter` | `static void defaultSet(Common::Rect &value)` |
| Added | [runtime.h:629](../patches/engine/01-runtime.patch#L3048) | `DynamicListValueExporter` | `static void exportValue(DynamicValue &dynValue, const Common::Rect &value)` |
| Added | [runtime.h:614](../patches/engine/01-runtime.patch#L3040) | `DynamicListValueImporter` | `static bool importValue(const DynamicValue &dynValue, const Common::Rect *&outPtr)` |
| Added | [runtime.h:899](../patches/engine/01-runtime.patch#L3072) | `DynamicValue::ValueUnion` | `Common::Rect asRect` |
| Added | [runtime.h:846](../patches/engine/01-runtime.patch#L3056) | `DynamicValue` | `const Common::Rect &getRect() const` |
| Added | [runtime.h:862](../patches/engine/01-runtime.patch#L3064) | `DynamicValue` | `void setRect(const Common::Rect &value)` |
| Added | [runtime.h:192](../patches/engine/01-runtime.patch#L2990) | `DynamicValueTypes` | `enum DynamicValueType { kInvalid = 0, kNull = 1, kInteger = 2, kFloat = 3, kPoint = 4, kIntegerRange = 5, kBoolean = 6, kVector = 7, kLabel = 8, kEvent = 9, kString = 12, kList = 13, kObject = 14, kWriteProxy = 15, kUnspecified = 16, kRect = 17, }` |

## World manager spatial queries

wm.opRect accepts a rectangle. wm.elementAtPoint and wm.elementInRect read stored operands. A matching index replaces the operand before the search. Other types leave it intact. Search visible elements from front to back, direct bucket first. A point needs a nonzero visual layer, drawable area and mask hit in parent coordinates. A rectangle needs strict overlap in project coordinates, including layer zero. A miss returns an empty object reference.

**Regression** - Run [the isolated controls](../tools/check-player-controls.py) on the patched tree. Check a hidden capture, a transparent pixel, a translated parent, a layer-zero element, a touching edge and an inverted query.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [render.cpp:311](../patches/engine/06-elements-and-rendering.patch#L2201) | `Render` | `static void collectRenderItems(Runtime *runtime, Common::Array<RenderItem> &normalBucket, Common::Array<RenderItem> &directBucket)` |
| Added | [render.cpp:352](../patches/engine/06-elements-and-rendering.patch#L2243) | `Render` | `VisualElement *findElement(Runtime *runtime, const Common::Point *point, const Common::Rect *rect)` |
| Added | [render.cpp:325](../patches/engine/06-elements-and-rendering.patch#L2216) | `Render` | `static VisualElement *findInBucket(const Common::Array<RenderItem> &bucket, const Common::Point *point, const Common::Rect *rect)` |
| Added | [render.h:147](../patches/engine/06-elements-and-rendering.patch#L2404) | `Render` | `VisualElement *findElement(Runtime *runtime, const Common::Point *point, const Common::Rect *rect)` |
| Added | [runtime.cpp:3217](../patches/engine/01-runtime.patch#L540) | - | `bool WorldManagerInterface::readAttributeIndexed(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib, const DynamicValue &index)` |
| Added | [runtime.cpp:3299](../patches/engine/01-runtime.patch#L618) | - | `MiniscriptInstructionOutcome WorldManagerInterface::setOpRect(MiniscriptThread *thread, const DynamicValue &value)` |
| Added | [runtime.h:2201](../patches/engine/01-runtime.patch#L3268) | `WorldManagerInterface` | `Common::Rect _opRect` |
| Added | [runtime.h:2185](../patches/engine/01-runtime.patch#L3252) | `WorldManagerInterface` | `bool readAttributeIndexed(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib, const DynamicValue &index) override` |
| Added | [runtime.h:2189](../patches/engine/01-runtime.patch#L3256) | `WorldManagerInterface` | `MiniscriptInstructionOutcome setOpRect(MiniscriptThread *thread, const DynamicValue &value)` |

## Overlapping scene assets

Project::getAssetNameByID returns an empty name for a deleted or out-of-bounds slot. This lets scene loading continue to normal missing-media handling. Project::assignAssets registers each instance weakly in catalog order of arrival, discards expired registrations on the next load and applies asset hooks once per newly loaded instance. Project::getAssetByID returns the oldest live registration or an empty weak pointer. Streams keep independent payload offsets and caches. Scene teardown can expose the next copy without pinning the prior one. Supersedes the palette-only reuse in [the earlier test](player-controls.md#shared-palettes).

**Regression** - Check the [Hall of Records sound and IronWorks palettes](idle-and-owners.md#the-sound-in-the-second-scene). Run check-asset-owners.py for overlapping loads, both teardown orders, a retained owner, ID errors and repeated reentry.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [runtime.cpp:9594](../patches/engine/01-runtime.patch#L2426) | - | `void Project::assignAssets(const Common::Array<Common::SharedPtr<Asset> >& assets, const Hacks &hacks)` |
| Changed | [runtime.cpp:9066](../patches/engine/01-runtime.patch#L2322) | - | `Common::String Project::getAssetNameByID(uint32 assetID) const` |
| Changed | [runtime.cpp:9073](../patches/engine/01-runtime.patch#L2331) | - | `Common::WeakPtr<Asset> Project::getAssetByID(uint32 assetID) const` |
| Changed | [runtime.h:2650](../patches/engine/01-runtime.patch#L3364) | `Project` | `struct AssetDesc { AssetDesc(); uint32 typeCode; uint32 streamID; uint32 filePosition; size_t id; Common::String name; Common::Array<Common::WeakPtr<Asset> > instances; }`<br>Previously `struct AssetDesc { AssetDesc(); uint32 typeCode; uint32 streamID; uint32 filePosition; size_t id; Common::String name; Common::WeakPtr<Asset> asset; }` |

## Project redraw timing

Hold the current project frame and preserve dirty state while wm.postponeRedraws is true. Keep servicing the screen and media. Clear the hold on a different main scene or project unload. With wm.combineRedraws false, a visible non-direct move outside transitions presents after updating child origins. That extra presentation does not tick media. Explicit capture and transition rendering retain separate paths.

**Regression** - In [Fairy Tale and Maisy](player-controls.md#redraws), compare finished boards. Separately hold two frames, release, and compare combined and immediate moves. Include a transition and a missing window.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [runtime.cpp:5515](../patches/engine/01-runtime.patch#L1310) | - | `void Runtime::presentFrame()` |
| Added | [runtime.cpp:5508](../patches/engine/01-runtime.patch#L1303) | - | `void Runtime::redrawAfterMove()` |
| Changed | [runtime.cpp:11057](../patches/engine/01-runtime.patch#L2865) | - | `void VisualElement::offsetTranslate(int32 xDelta, int32 yDelta, bool cachedOriginOnly)` |
| Added | [runtime.h:1871](../patches/engine/01-runtime.patch#L3186) | `Runtime` | `void presentFrame()` |
| Added | [runtime.h:1613](../patches/engine/01-runtime.patch#L3162) | `Runtime` | `void redrawAfterMove()` |
| Added | [runtime.h:2180](../patches/engine/01-runtime.patch#L3247) | `WorldManagerInterface` | `bool combinesRedraws() const` |
| Added | [runtime.h:2179](../patches/engine/01-runtime.patch#L3246) | `WorldManagerInterface` | `bool postponesRedraws() const` |
| Added | [runtime.h:2181](../patches/engine/01-runtime.patch#L3248) | `WorldManagerInterface` | `void resumeRedraws()` |

## Scene stack and return

Preserve an additive caller while replacing its overlay. Allow no distinct shared scene when the first child is the destination. Queue shared lifecycle messages only for valid scenes, skip empty entries on enumeration and [use the last pending Windows 1.x main-scene request](six-cases.md#one-pending-destination). Replace the destination and both list flags together if the queue tail is another main-scene change. Other transition types remain barriers. An already dispatched request can still be followed by a fresh visit to the same page.

**Regression** - Album laboratory and World Broke room return. Count starts, no-next and no-previous notifications. Return from a replaced overlay to the original caller. Run [the isolated queue test](../tools/check-pending-scene.py) on the patched source.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [runtime.cpp:6043](../patches/engine/01-runtime.patch#L1512) | - | `void Runtime::executeCompleteTransitionToScene(const Common::SharedPtr<Structural> &targetScene)` |
| Changed | [runtime.cpp:6181](../patches/engine/01-runtime.patch#L1582) | - | `void Runtime::executeHighLevelSceneTransition(const HighLevelSceneTransition &transition)` |
| Changed | [runtime.cpp:6323](../patches/engine/01-runtime.patch#L1627) | - | `void Runtime::executeSharedScenePostSceneChangeActions()` |
| Changed | [runtime.cpp:7256](../patches/engine/01-runtime.patch#L1740) | - | `void Runtime::getScenesInRenderOrder(Common::Array<Structural*> &scenes) const` |
| Changed | [runtime.cpp:8067](../patches/engine/01-runtime.patch#L1911) | - | `void Runtime::addSceneStateTransition(const HighLevelSceneTransition &transition)` |
| Changed | [runtime.cpp:8196](../patches/engine/01-runtime.patch#L1950) | - | `void Runtime::getSceneStack(Common::Array<Common::SharedPtr<Structural> >& sceneStack) const` |

## Visibility and mouse routing

Skip vacant scene slots for mouse state and motion. Runtime::applyDefaultVisibility marks its transition sends in MessageProperties. The flag defaults to false for existing callers. A transition Hide still changes current visibility and sends notifications, preserving the default for re-entry. An explicit Hide command clears default visibility even when already hidden. This preserves key selection and notebook warning hides across the initial visibility pass. Explicit Show remains available. Ignore duplicate Show or Hide commands and run scripted visible changes through the visibility task. Windows visuals receiving command 219 through the shared coroutine mark their drawing dirty without changing visibility. Text labels still handle calculated fields directly. See [the image test](timer-poll.md#updating-a-picture).

**Regression** - Check World Broke’s two Lugnuts images and the name-entry label. Return to Album Space Base via Workshop. Require a second Show on 1a2cb5 and check the telescope. World Broke PD03EE keys and all three Albert notebooks. Toggle twice, click the visible target and ensure the hidden alternate stays hidden. Store a new print with another on the page, retrieve it and check both captions.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [runtime.cpp:3096](../patches/engine/01-runtime.patch#L436) | - | `MessageProperties::MessageProperties(const Event &evt, const DynamicValue &value, const Common::WeakPtr<RuntimeObject> &source, bool isDefaultVisibility)`<br>Previously `MessageProperties::MessageProperties(const Event &evt, const DynamicValue &value, const Common::WeakPtr<RuntimeObject> &source)` |
| Changed | [runtime.cpp:7181](../patches/engine/01-runtime.patch#L1714) | - | `VThreadState Runtime::applyDefaultVisibility(const ApplyDefaultVisibilityTaskData &data)` |
| Changed | [runtime.h:2142](../patches/engine/01-runtime.patch#L3221) | `MessageProperties` | `MessageProperties(const Event &evt, const DynamicValue &value, const Common::WeakPtr<RuntimeObject> &source, bool isDefaultVisibility = false)`<br>Previously `MessageProperties(const Event &evt, const DynamicValue &value, const Common::WeakPtr<RuntimeObject> &source)` |
| Added | [runtime.h:2155](../patches/engine/01-runtime.patch#L3236) | `MessageProperties` | `bool _isDefaultVisibility` |
| Added | [runtime.h:2149](../patches/engine/01-runtime.patch#L3230) | `MessageProperties` | `bool isDefaultVisibility() const` |
| Changed | [runtime.cpp:6986](../patches/engine/01-runtime.patch#L1692) | - | `VThreadState Runtime::updateMouseStateTask(const UpdateMouseStateTaskData &data)` |
| Changed | [runtime.cpp:7060](../patches/engine/01-runtime.patch#L1703) | - | `VThreadState Runtime::updateMousePositionTask(const UpdateMousePositionTaskData &data)` |
| Changed | [runtime.cpp:10213](../patches/engine/01-runtime.patch#L2526) | - | `CORO_BEGIN_DEFINITION(VisualElement::VisualElementConsumeCommandCoroutine)` |
| Changed | [runtime.cpp:10762](../patches/engine/01-runtime.patch#L2736) | - | `MiniscriptInstructionOutcome VisualElement::scriptSetVisibility(MiniscriptThread *thread, const DynamicValue &result)` |

## Visibility across a parent change

Keep the original hidden and paused bits separate from live state and copy both when cloning. After moving a subtree between the active main and shared scenes on Windows, restore the default and current visibility and live pause bit before Parent Changed. Update the playback clock on a changed pause bit. No extra Pause or Hide messages. A move within one scene or involving an inactive scene leaves the live flags alone. See [native move controls and limits](media-lifecycle.md#moving-a-group).

**Regression** - Check Album’s dragon delivery, Voyage and Island thumbnails, the return to full size and the Frog ball after cold reload.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [runtime.cpp:10145](../patches/engine/01-runtime.patch#L2492) | - | `VisualElement::VisualElement()` |
| Changed | [runtime.cpp:10150](../patches/engine/01-runtime.patch#L2499) | - | `VisualElement::VisualElement(const VisualElement &other)` |
| Changed | [runtime.cpp:10784](../patches/engine/01-runtime.patch#L2749) | - | `bool VisualElement::loadCommon(const Common::String &name, uint32 guid, const Data::Rect &rect, uint32 elementFlags, uint16 layer, uint32 streamLocator, uint16 sectionID)` |
| Added | [runtime.cpp:5790](../patches/engine/01-runtime.patch#L1405) | - | `static void resetReparentedState(Runtime *runtime, Structural *root)` |
| Added | [runtime.cpp:10174](../patches/engine/01-runtime.patch#L2510) | - | `void VisualElement::resetStateOnSceneChange(Runtime *runtime)` |
| Added | [runtime.h:3086](../patches/engine/01-runtime.patch#L3482) | `VisualElement` | `bool _initiallyVisible` |
| Added | [runtime.h:3087](../patches/engine/01-runtime.patch#L3483) | `VisualElement` | `bool _initiallyPaused` |
| Added | [runtime.h:2943](../patches/engine/01-runtime.patch#L3428) | `VisualElement` | `void resetStateOnSceneChange(Runtime *runtime)` |

## Geometry and dragging

Set globalposition from a point by subtracting the parent origin. Component writes preserve the other axis. Route drag targets through position hooks and translation. Clamp negative width and height to zero.

**Regression** - Album Factory gauge and Island props. Drag under a translated parent, write globalposition.x, then deliver the last parcel without invalid bounds.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [runtime.cpp:10493](../patches/engine/01-runtime.patch#L2632) | - | `MiniscriptInstructionOutcome VisualElement::writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &writeProxy, const Common::String &attrib)` |
| Changed | [runtime.cpp:10589](../patches/engine/01-runtime.patch#L2663) | - | `void VisualElement::handleDragMotion(Runtime *runtime, const Common::Point &initialPoint, const Common::Point &targetPointRef)` |
| Added | [runtime.cpp:10808](../patches/engine/01-runtime.patch#L2760) | - | `MiniscriptInstructionOutcome VisualElement::scriptSetGlobalPosition(MiniscriptThread *thread, const DynamicValue &value)` |
| Added | [runtime.cpp:10817](../patches/engine/01-runtime.patch#L2769) | - | `MiniscriptInstructionOutcome VisualElement::scriptSetGlobalPositionX(MiniscriptThread *thread, const DynamicValue &value)` |
| Added | [runtime.cpp:10827](../patches/engine/01-runtime.patch#L2779) | - | `MiniscriptInstructionOutcome VisualElement::scriptSetGlobalPositionY(MiniscriptThread *thread, const DynamicValue &value)` |
| Changed | [runtime.cpp:10955](../patches/engine/01-runtime.patch#L2794) | - | `MiniscriptInstructionOutcome VisualElement::scriptSetWidth(MiniscriptThread *thread, const DynamicValue &value)` |
| Changed | [runtime.cpp:10970](../patches/engine/01-runtime.patch#L2802) | - | `MiniscriptInstructionOutcome VisualElement::scriptSetHeight(MiniscriptThread *thread, const DynamicValue &value)` |
| Added | [runtime.cpp:11009](../patches/engine/01-runtime.patch#L2812) | - | `MiniscriptInstructionOutcome VisualElement::scriptWriteRefGlobalPositionAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &writeProxy, const Common::String &attrib)` |
| Added | [runtime.h:3023](../patches/engine/01-runtime.patch#L3450) | `VisualElement` | `MiniscriptInstructionOutcome scriptSetGlobalPosition(MiniscriptThread *thread, const DynamicValue &value)` |
| Added | [runtime.h:3025](../patches/engine/01-runtime.patch#L3452) | `VisualElement` | `MiniscriptInstructionOutcome scriptSetGlobalPositionX(MiniscriptThread *thread, const DynamicValue &dest)` |
| Added | [runtime.h:3027](../patches/engine/01-runtime.patch#L3454) | `VisualElement` | `MiniscriptInstructionOutcome scriptSetGlobalPositionY(MiniscriptThread *thread, const DynamicValue &dest)` |
| Added | [runtime.h:3044](../patches/engine/01-runtime.patch#L3471) | `VisualElement` | `MiniscriptInstructionOutcome scriptWriteRefGlobalPositionAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &writeProxy, const Common::String &attrib)` |

## Contacts and boundaries

After the bounds test reject pairs of polygons separated along an edge normal of either outline. This is exact for convex shapes and conservative for concave ones. Skip null scenes, maintain the old collision list, and include an exact edge for complete departure. Boundary bit 0x0080 selects newly detected edges. When clear, allow repeated reports. Clear history in clones. Suppress same-target recursive first contact at one play time, except explicit enable-equals-disable queries.

**Regression** - Voyage toucan, Nile and Album moving targets. Check one departure starts one timeout. Rearm while touching, try two targets in a tick and leave then re-enter. Compare the MTI one-shot case. In the [Darkroom](find-the-word.md#darkroom-trays), check idle and occupied trays.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [runtime.cpp:7492](../patches/engine/01-runtime.patch#L1765) | - | `static bool hasSeparatingEdge(const Common::Array<Common::Point> &a, const Common::Rect &aRect, const Common::Array<Common::Point> &b, const Common::Rect &bRect)` |
| Changed | [runtime.cpp:7524](../patches/engine/01-runtime.patch#L1804) | - | `void Runtime::checkCollisions(ICollider *optRestrictToCollider)` |
| Changed | [runtime.cpp:7757](../patches/engine/01-runtime.patch#L1867) | - | `void Runtime::checkBoundaries()` |
| Changed | [modifiers.cpp:2169](../patches/engine/03-modifiers-and-saves.patch#L441) | - | `bool BoundaryDetectionMessengerModifier::load(ModifierLoaderContext &context, const Data::BoundaryDetectionMessengerModifier &data)` |
| Changed | [data.h:1546](../patches/engine/02-script-and-data.patch#L230) | `Data::BoundaryDetectionMessengerModifier` | `enum Flags { kDetectTopEdge = 0x1000, kDetectBottomEdge = 0x0800, kDetectLeftEdge = 0x0400, kDetectRightEdge = 0x0200, kDetectExiting = 0x0100, kOnFirstDetection = 0x0080, }`<br>Previously `enum Flags { kDetectTopEdge = 0x1000, kDetectBottomEdge = 0x0800, kDetectLeftEdge = 0x0400, kDetectRightEdge = 0x0200, kDetectExiting = 0x0100, kWhileDetected = 0x0080, }` |
| Changed | [modifiers.cpp:2357](../patches/engine/03-modifiers-and-saves.patch#L449) | - | `Common::SharedPtr<Modifier> CollisionDetectionMessengerModifier::shallowClone() const` |
| Changed | [modifiers.cpp:2376](../patches/engine/03-modifiers-and-saves.patch#L457) | - | `void CollisionDetectionMessengerModifier::triggerCollision(Runtime *runtime, Structural *collidingElement, bool wasInContact, bool isInContact, bool &shouldStop)` |
| Added | [modifiers.h:876](../patches/engine/03-modifiers-and-saves.patch#L693) | `CollisionDetectionMessengerModifier` | `uint64 _contactTime = 0` |
| Added | [modifiers.h:877](../patches/engine/03-modifiers-and-saves.patch#L694) | `CollisionDetectionMessengerModifier` | `Common::Array<Common::WeakPtr<Structural> > _firstContacts` |

## Vectors and point writes

Read internal tag 0x16 as an XPFloat vector. Convert stored radians to degrees. VectorCreate consumes numeric angle then magnitude and replaces two stack slots with a vector. Reject underflow and non-numbers. Use dereferenced points and delegate unknown attributes to the variable base instead of recursing.

**Regression** - Albert motion scripts. Compare a right angle constant with VectorCreate(90, 2), reject a string and write a point via another variable.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [runtime.cpp:1319](../patches/engine/01-runtime.patch#L155) | - | `bool DynamicValue::loadConstant(const Data::InternalTypeTaggedValue &data, const Common::String &varString)` |
| Changed | [runtime.cpp:2192](../patches/engine/01-runtime.patch#L241) | - | `MiniscriptInstructionOutcome DynamicValueWritePointHelper::write(MiniscriptThread *thread, const DynamicValue &value, void *objectRef, uintptr ptrOrOffset)` |
| Changed | [data.cpp:429](../patches/engine/02-script-and-data.patch#L7) | `Data` | `bool InternalTypeTaggedValue::load(DataReader &reader)` |
| Added | [data.h:434](../patches/engine/02-script-and-data.patch#L197) | `Data::InternalTypeTaggedValue::TypeCode` | `kVector = 0x16` |
| Added | [data.h:451](../patches/engine/02-script-and-data.patch#L205) | `Data::InternalTypeTaggedValue::ValueUnion` | `XPFloatVector asVector` |
| Added | [miniscript.cpp:1749](../patches/engine/02-script-and-data.patch#L764) | `MiniscriptInstructions` | `MiniscriptInstructionOutcome VectorCreate::execute(MiniscriptThread *thread) const` |
| Changed | [miniscript.h:312](../patches/engine/02-script-and-data.patch#L1027) | `MiniscriptInstructions` | `class VectorCreate : public MiniscriptInstruction`<br>Previously `class VectorCreate : public UnimplementedInstruction` |
| Added | [miniscript.h:314](../patches/engine/02-script-and-data.patch#L1029) | `MiniscriptInstructions::VectorCreate` | `MiniscriptInstructionOutcome execute(MiniscriptThread *thread) const override` |
| Changed | [modifiers.cpp:3539](../patches/engine/03-modifiers-and-saves.patch#L586) | - | `MiniscriptInstructionOutcome VectorVariableModifier::writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &result, const Common::String &attrib)` |

## Point fields

Read a point or a point variable with x or h for horizontal and y or v for vertical. Compare each single letter case-insensitively. Select the same signed coordinate proxy on point variables and list elements. Position, global position, center and size still run the existing element setters. See [the player and tests](script-warnings.md#point-fields). The Album hook handles one malformed restore program before normal variable fallback.

**Regression** - Read (-21,14) through all eight spellings, write each field to 63 and preserve its neighbor. Reject blank and horizontal outside the Album repair. Check both Factory directions after cold restore.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [hacks.h:60](../patches/engine/07-game-quirks.patch#L246) | `GameQuirks` | `bool (*restoreMissingPointX)(MiniscriptThread *) = nullptr` |
| Changed | [modifiers.cpp:3638](../patches/engine/03-modifiers-and-saves.patch#L595) | - | `bool PointVariableModifier::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |
| Changed | [modifiers.cpp:3653](../patches/engine/03-modifiers-and-saves.patch#L618) | - | `MiniscriptInstructionOutcome PointVariableModifier::writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &writeProxy, const Common::String &attrib)` |
| Changed | [runtime.cpp:2205](../patches/engine/01-runtime.patch#L264) | - | `MiniscriptInstructionOutcome DynamicValueWritePointHelper::refAttrib(MiniscriptThread *thread, DynamicValueWriteProxy &proxy, void *objectRef, uintptr ptrOrOffset, const Common::String &attrib)` |
| Changed | [runtime.cpp:11033](../patches/engine/01-runtime.patch#L2839) | - | `MiniscriptInstructionOutcome VisualElement::scriptWriteRefCenterPositionAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &writeProxy, const Common::String &attrib)` |
| Changed | [runtime.cpp:11021](../patches/engine/01-runtime.patch#L2826) | - | `MiniscriptInstructionOutcome VisualElement::scriptWriteRefPositionAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &writeProxy, const Common::String &attrib)` |
| Changed | [runtime.cpp:11045](../patches/engine/01-runtime.patch#L2852) | - | `MiniscriptInstructionOutcome VisualElement::scriptWriteRefSizeAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &writeProxy, const Common::String &attrib)` |
| Changed | [runtime.cpp:545](../patches/engine/01-runtime.patch#L83) | - | `MiniscriptInstructionOutcome pointWriteRefAttrib(Common::Point &point, MiniscriptThread *thread, DynamicValueWriteProxy &proxy, const Common::String &attrib)` |
| Added | [runtime.h:330](../patches/engine/01-runtime.patch#L3007) | - | `inline bool isPointXAttribute(const Common::String &name)` |
| Added | [runtime.h:334](../patches/engine/01-runtime.patch#L3011) | - | `inline bool isPointYAttribute(const Common::String &name)` |

## Reference comparison

Before unordered comparison, try reading object on each variable operand. Normalize an expired object to null on both sides of equality and inequality, including an explicit .object result. Preserve the typed object for assignment. Leave other operands alone. See [the drag regression](generic-operations.md#empty-object-references).

**Regression** - Album tool selection. Compare two references to one owner, then clear one and compare with an empty reference.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [miniscript.cpp:1133](../patches/engine/02-script-and-data.patch#L722) | `MiniscriptInstructions` | `static void resolveComparisonOperand(MiniscriptThread *thread, DynamicValue &value)` |
| Changed | [miniscript.cpp:1148](../patches/engine/02-script-and-data.patch#L744) | `MiniscriptInstructions` | `MiniscriptInstructionOutcome UnorderedCompareInstruction::execute(MiniscriptThread *thread) const` |

## Failed If Messenger conditions

When a condition failed during execution, treat it as a non-send and continue the surrounding message dispatch. The return value of evaluateTruthOfResult indicates whether dispatch can proceed. The output parameter is false. Do not coerce a partial stack to a successful condition. Preserve the original script warning and the normal checks for a successfully completed expression.

**Regression** - [Island attic](keyboard-dispatch.md#an-unfinished-condition). Restore the Cabin with the key while grenier1 is current. On a missing num_page, 2D2F1 must not emit 900/3099. Verify subsequent object clones and toolbar release. Test a successful If Messenger separately.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [miniscript.cpp:2452](../patches/engine/02-script-and-data.patch#L939) | - | `bool MiniscriptThread::evaluateTruthOfResult(bool &isTrue)` |

## Notebook capacity

The notebook hook receives the current instruction and adjusts numeric operands after coercion. Match its address against the compiled program at the verified zero-based index. Require the script GUID and an upper bound of 40 or 51. Shutters also require the project-specific site list. See [36 comparisons](keyboard-dispatch.md#thirty-six-comparisons). Search 105a87 uses an exclusive upper bound of 41. Guards 10b190 and 109ab1 accept slots through 40. Each shutter compares against actual availability in liste_photos.occupe so a gap permits reuse and a full roll takes the existing 884 warning branch. Other comparisons keep their original operands.

**Regression** - All three Alberts. Fill the last slot, refuse another picture, save, restart, delete one print and reuse the gap. Check that no bitmap changes on refusal.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [miniscript.cpp:1351](../patches/engine/02-script-and-data.patch#L754) | `MiniscriptInstructions` | `MiniscriptInstructionOutcome OrderedCompareInstruction::execute(MiniscriptThread *thread) const` |
| Added | [hacks.h:66](../patches/engine/07-game-quirks.patch#L252) | `GameQuirks` | `void (*adjustComparison)(MiniscriptThread *, const MiniscriptInstruction *, double &, double &) = nullptr` |

## Messenger variables and incoming data

Windows Messenger [copies a bound reference through With Incoming Data](message-relays.md). setMessengerVariable saves the variable descriptor until dispatch. resolveMessengerVariable searches by name on a missing ID. In 1.1.2 and 2.0 it checks a live ID against the name and retains an unmatched ID as fallback. ObjectReference::isMessengerVariable records tag 1c independently of object identity. writeIncomingValue implements Set and [Get Attribute](sending-messages.md#a-click-that-became-a-drag) destination semantics. Write through 1c, replace a 19 payload in this message. MiniScript PushGlobal converts either tag to a script object and assignment to a variable writes its value.

**Regression** - Check Relay with each hop delayed, change a variable name while waiting, compare Set with script assignment, and click and drag an inventory item in World Broke.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [runtime.cpp:3112](../patches/engine/01-runtime.patch#L447) | - | `void MessageProperties::resolveMessengerVariable(RuntimeVersion version)` |
| Added | [runtime.cpp:3139](../patches/engine/01-runtime.patch#L474) | - | `void MessageProperties::writeIncomingValue(MiniscriptThread *thread, const DynamicValue &value)` |
| Added | [runtime.h:433](../patches/engine/01-runtime.patch#L3024) | `ObjectReference` | `bool isMessengerVariable = false` |
| Added | [runtime.h:2156](../patches/engine/01-runtime.patch#L3237) | `MessageProperties` | `Common::ScopedPtr<VarReference> _pendingVariable` |
| Added | [runtime.h:2150](../patches/engine/01-runtime.patch#L3231) | `MessageProperties` | `void setMessengerVariable(const VarReference &ref)` |
| Added | [runtime.h:2151](../patches/engine/01-runtime.patch#L3232) | `MessageProperties` | `void resolveMessengerVariable(RuntimeVersion version)` |
| Added | [runtime.h:2152](../patches/engine/01-runtime.patch#L3233) | `MessageProperties` | `void writeIncomingValue(MiniscriptThread *thread, const DynamicValue &value)` |
| Changed | [miniscript.cpp:2209](../patches/engine/02-script-and-data.patch#L884) | `MiniscriptInstructions` | `MiniscriptInstructionOutcome PushGlobal::execute(MiniscriptThread *thread) const` |

## Script sends and destination

Resolve [Element destination 201](owner-and-cursor.md#element-destination) to the nearest structural owner of a Windows 1.x modifier. An owner can be a subsection. Other versions retain the element filter. A script send may fix the payload or queue an extra author message based on sender, destination, scene and event. For immediate Messenger sends in Island Gallery D only, schedule the missing list replies 255 and 254 behind requests 65 and 58 on the virtual thread. The shared save still performs the writes.

**Regression** - World Broke CR01NN, PodRoom and BM03WWPush. Check one timer delivery, ambient playback and control recovery after return. In Island confirm both list completions, save and reopen D.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [runtime.cpp:2499](../patches/engine/01-runtime.patch#L301) | - | `void MessengerSendSpec::sendFromMessengerWithCustomData(Runtime *runtime, Modifier *sender, RuntimeObject *triggerSource, const DynamicValue &data, RuntimeObject *customDestination) const` |
| Changed | [runtime.cpp:2361](../patches/engine/01-runtime.patch#L285) | - | `void MessengerSendSpec::resolveDestination(Runtime *runtime, Modifier *sender, RuntimeObject *triggerSource, Common::WeakPtr<Structural> &outStructuralDest, Common::WeakPtr<Modifier> &outModifierDest, RuntimeObject *customDestination) const` |
| Changed | [miniscript.cpp:863](../patches/engine/02-script-and-data.patch#L588) | `MiniscriptInstructions` | `MiniscriptInstructionOutcome Send::execute(MiniscriptThread *thread) const` |
| Added | [hacks.h:65](../patches/engine/07-game-quirks.patch#L251) | `GameQuirks` | `void (*fixMessage)(uint32 sender, uint32 target, const Event &, DynamicValue &) = nullptr` |
| Added | [hacks.h:67](../patches/engine/07-game-quirks.patch#L253) | `GameQuirks` | `uint32 (*extraMessage)(uint32 sender, uint32 target, const Event &, const Structural *) = nullptr` |

## Windows Set assignments

SetModifier::consumeMessage resolves a variable source by name at delivery, reads it with varGetValue and looks up the destination separately. Set reads an incoming variable through varGetValue. A 1c destination writes through the variable while other incoming destinations pass a replacement to subsequent listeners. Windows completes a failed lookup or rejected write without a redraw. Zero requests name-only lookup in VarReference::resolveSingleModifier. VarReference::resolve stops at a detached parent. Retain link diagnostics, non-Windows prelinking and MiniScript local binding. See [object and variable controls](message-relays.md).

**Regression** - [Feed and Airfield](reading-set.md) and [Order111](set-and-masks.md#set). Change the source between assignments and test stale names and IDs on both ends. Keep Hide listeners together when v_totem is absent.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [modifiers.cpp:592](../patches/engine/03-modifiers-and-saves.patch#L128) | - | `VThreadState SetModifier::consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| Changed | [runtime.cpp:2610](../patches/engine/01-runtime.patch#L331) | - | `bool VarReference::resolve(Modifier *modifierScope, Common::WeakPtr<RuntimeObject> &outObject) const` |
| Changed | [runtime.cpp:2659](../patches/engine/01-runtime.patch#L349) | - | `bool VarReference::resolveSingleModifier(Modifier *modifier, Common::WeakPtr<RuntimeObject> &outObject) const` |

## Object reference variables

Recognize the serialized set-to-source-parent event. Store the sender parent when available. Set modifiers copy a reference value. A scalar write through object targets the referenced variable, while object or null assigns the reference itself.

**Regression** - Album notebook. Copy a reference, mutate its target, clear the copy and check the source still addresses the original.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [runtime.h:3263](../patches/engine/01-runtime.patch#L3521) | `VariableModifier` | `virtual bool isObjectReferenceVariable() const` |
| Added | [plugin/standard.cpp:509](../patches/engine/03-modifiers-and-saves.patch#L750) | `Standard` | `bool ObjectReferenceVariableModifier::respondsToEvent(const Event &evt) const` |
| Added | [plugin/standard.cpp:513](../patches/engine/03-modifiers-and-saves.patch#L754) | `Standard` | `VThreadState ObjectReferenceVariableModifier::consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| Changed | [plugin/standard.cpp:560](../patches/engine/03-modifiers-and-saves.patch#L784) | `Standard` | `bool ObjectReferenceVariableModifier::varSetValue(MiniscriptThread *thread, const DynamicValue &value)` |
| Changed | [plugin/standard.cpp:866](../patches/engine/03-modifiers-and-saves.patch#L820) | `Standard` | `MiniscriptInstructionOutcome ObjectReferenceVariableModifier::ObjectWriteInterface::write(MiniscriptThread *thread, const DynamicValue &value, void *objectRef, uintptr ptrOrOffset)` |
| Added | [plugin/standard.h:176](../patches/engine/03-modifiers-and-saves.patch#L1035) | `Standard::ObjectReferenceVariableModifier` | `bool respondsToEvent(const Event &evt) const override` |
| Added | [plugin/standard.h:177](../patches/engine/03-modifiers-and-saves.patch#L1036) | `Standard::ObjectReferenceVariableModifier` | `VThreadState consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg) override` |
| Added | [plugin/standard.h:180](../patches/engine/03-modifiers-and-saves.patch#L1039) | `Standard::ObjectReferenceVariableModifier` | `bool isObjectReferenceVariable() const override` |

## List insertion and types

Expose preferred list type for native loading. Preserve it on empty list value assignment. Empty and nonpersistent object lists initialize without a warning. A persistent Windows 1001 object list in revision 3 uses nine untagged 32-bit words per row. Require exactly count times 36 remaining bytes. Read each row, set hasObjectSlots and expand the typed list with empty references. Native EXTRAS appends from an unrelated buffer. See [the original controls and format](timer-poll.md#the-wrong-buffer). Other populated object imports remain unsupported. Validate an indexed insert proxy, then append for normal conversion and shift to the requested position on assignment. A failed RHS must leave the list unchanged.

**Regression** - Check World Broke’s 18 lists, 732 initial slots and Diode after startup. Album opening. Insert between two entries, append and try an invalid index and failed conversion. Verify order and length.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [plugin/standard_data.cpp:119](../patches/engine/03-modifiers-and-saves.patch#L1092) | `Data::Standard` | `DataReadErrorCode ListVariableModifier::load(PlugIn &plugIn, const PlugInModifier &prefix, DataReader &reader)` |
| Added | [plugin/standard_data.h:123](../patches/engine/03-modifiers-and-saves.patch#L1149) | `Data::Standard::ListVariableModifier` | `bool hasObjectSlots = false` |
| Changed | [plugin/standard.cpp:942](../patches/engine/03-modifiers-and-saves.patch#L840) | `Standard` | `bool ListVariableModifier::load(const PlugInModifierLoaderContext &context, const Data::Standard::ListVariableModifier &data)` |
| Changed | [plugin/standard.cpp:1022](../patches/engine/03-modifiers-and-saves.patch#L885) | `Standard` | `bool ListVariableModifier::varSetValue(MiniscriptThread *thread, const DynamicValue &value)` |
| Added | [plugin/standard.cpp:1018](../patches/engine/03-modifiers-and-saves.patch#L874) | `Standard` | `DynamicValueTypes::DynamicValueType ListVariableModifier::getPreferredContentType() const` |
| Added | [plugin/standard.cpp:1241](../patches/engine/03-modifiers-and-saves.patch#L993) | `Standard` | `struct ListInsert : DynamicValueWriteDiscardHelper` |
| Added | [plugin/standard.cpp:1242](../patches/engine/03-modifiers-and-saves.patch#L994) | `Standard::ListInsert` | `static MiniscriptInstructionOutcome write(MiniscriptThread *, const DynamicValue &value, void *objectRef, uintptr index)` |
| Changed | [plugin/standard.cpp:1260](../patches/engine/03-modifiers-and-saves.patch#L1014) | `Standard` | `MiniscriptInstructionOutcome ListVariableModifier::writeRefAttributeIndexed(MiniscriptThread *thread, DynamicValueWriteProxy &writeProxy, const Common::String &attrib, const DynamicValue &index)` |
| Added | [plugin/standard.h:290](../patches/engine/03-modifiers-and-saves.patch#L1055) | `Standard::ListVariableModifier` | `DynamicValueTypes::DynamicValueType getPreferredContentType() const` |

## Notebook position order

After a Windows 1.x compound restore, reverse the two components of each point in direct child ListMod variables. This reproduces the [typed stream round trip](windows-streams.md#point-order) while keeping the ScummVM file encoding, standalone imports and non-point lists unchanged.

**Regression** - All three notebooks. Restore asymmetric coordinates twice, including Island shell and hatch, and compare a control point list.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [modifiers.cpp:54](../patches/engine/03-modifiers-and-saves.patch#L15) | - | `bool CompoundVarLoader::readSave(Common::ReadStream *stream, uint32 saveFileVersion)` |
| Added | [plugin/standard.cpp:1089](../patches/engine/03-modifiers-and-saves.patch#L893) | `Standard` | `void ListVariableModifier::transposePoints()` |
| Added | [plugin/standard.h:282](../patches/engine/03-modifiers-and-saves.patch#L1047) | `Standard::ListVariableModifier` | `void transposePoints()` |

## Startup file selection

Keep prompt operations separate. For recognized startup folder requests route page and lab data to native readers. Test for a target-specific named save before substituting factory sauve for compound 19fbbe.

**Regression** - Album. Compare a blank profile, a user save and a corrupt existing save. Do not silently reset the last two to factory state.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [modifiers.cpp:419](../patches/engine/03-modifiers-and-saves.patch#L47) | - | `VThreadState SaveAndRestoreModifier::consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| Added | [saveload.cpp:193](../patches/engine/03-modifiers-and-saves.patch#L1187) | - | `bool MTropolisEngine::namedSaveExists(const Common::String &fileName)` |
| Added | [saveload.h:61](../patches/engine/03-modifiers-and-saves.patch#L1198) | `ILoadUIProvider` | `virtual bool namedSaveExists(const Common::String &fileName) = 0` |
| Added | [mtropolis.h:70](../patches/engine/08-player.patch#L48) | `MTropolisEngine` | `bool namedSaveExists(const Common::String &fileName) override` |
| Added | [hacks.cpp:79](../patches/engine/07-game-quirks.patch#L15) | - | `bool GameQuirks::isFactorySave(uint32 guid) const` |
| Added | [hacks.h:69](../patches/engine/07-game-quirks.patch#L255) | `GameQuirks` | `bool isFactorySave(uint32 guid) const` |

## Native records and notebook data

Parse bounded tagged plug-in records and typed lists. Load page paths and names, with Voyage short-name fallback. For standalone ListMod exports match the destination type, not its name or GUID. Require the zero prefix, revision 1001, ListMod revision 3, valid tags and exact EOF before assignment. Only the notebooks' startup-folder textes_labo.dat uses this path. The archive owns the source and the caller owns the returned stream. Validate factory child identities and types before assigning integers, lists and explicitly empty object references.

**Regression** - Albert startup. Expect 20 Album factory variables. Truncate a private copy, reject a wrong child and check both Voyage aliases. Expect 400 laboratory strings in Album and 600 each in Voyage and Island.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [runtime.cpp:8539](../patches/engine/01-runtime.patch#L2030) | - | `static bool readAlbumNativePlugin(Data::DataReader &reader, Data::PlugInModifier &header)` |
| Added | [runtime.cpp:8546](../patches/engine/01-runtime.patch#L2037) | - | `static bool readAlbumNativeList(Data::DataReader &reader, int64 fileEnd, const Data::PlugInModifier &header, DynamicValueTypes::DynamicValueType expectedType, DynamicList &list)` |
| Added | [runtime.cpp:8675](../patches/engine/01-runtime.patch#L2166) | - | `bool Project::loadAlbumPageLists(Modifier &target)` |
| Added | [runtime.cpp:8664](../patches/engine/01-runtime.patch#L2155) | - | `Common::SeekableReadStream *Project::openStartupFile(const Common::String &name) const` |
| Added | [runtime.cpp:8722](../patches/engine/01-runtime.patch#L2213) | - | `bool Project::loadNativeList(const Common::String &name, Modifier &target)` |
| Added | [runtime.cpp:8748](../patches/engine/01-runtime.patch#L2239) | - | `bool Project::loadAlbumFactoryState(Modifier &target)` |
| Added | [runtime.h:2554](../patches/engine/01-runtime.patch#L3322) | `Project` | `bool loadAlbumPageLists(Modifier &target)` |
| Added | [runtime.h:2555](../patches/engine/01-runtime.patch#L3323) | `Project` | `bool loadAlbumFactoryState(Modifier &target)` |
| Added | [runtime.h:2600](../patches/engine/01-runtime.patch#L3353) | `Project` | `Common::SeekableReadStream *openStartupFile(const Common::String &name) const` |
| Added | [runtime.h:2556](../patches/engine/01-runtime.patch#L3324) | `Project` | `bool loadNativeList(const Common::String &name, Modifier &target)` |
| Added | [hacks.h:54](../patches/engine/07-game-quirks.patch#L240) | `GameQuirks` | `const char *(*startupFileAlias)(const Common::String &) = nullptr` |

## Motion and path endpoints

Reject a path index equal to point count. Save the layout during linking. Compute an offscreen endpoint for the direction. Interpolate translation from elapsed time using the stored delay divided by 4800 for milliseconds per step. Zero delay jumps to the last step. Send start and end notifications through runtime dispatch. The existing disable path cancels scheduled work.

**Regression** - Albert moving props. Run in both directions under an offset parent. Disable halfway and check no late completion. Exercise a final path point.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [modifiers.cpp:1147](../patches/engine/03-modifiers-and-saves.patch#L228) | - | `VThreadState PathMotionModifier::advanceFrameTask(const AdvanceFrameTaskData &taskData)` |
| Changed | [modifiers.cpp:1290](../patches/engine/03-modifiers-and-saves.patch#L236) | - | `VThreadState SimpleMotionModifier::consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| Added | [modifiers.cpp:1320](../patches/engine/03-modifiers-and-saves.patch#L248) | - | `void SimpleMotionModifier::linkInternalReferences(ObjectLinkingScope *scope)` |
| Added | [modifiers.cpp:1328](../patches/engine/03-modifiers-and-saves.patch#L256) | - | `void SimpleMotionModifier::notifyMotion(Runtime *runtime, uint32 event)` |
| Added | [modifiers.cpp:1334](../patches/engine/03-modifiers-and-saves.patch#L262) | - | `void SimpleMotionModifier::startSlide(Runtime *runtime)` |
| Added | [modifiers.cpp:1361](../patches/engine/03-modifiers-and-saves.patch#L289) | - | `void SimpleMotionModifier::advanceSlide(Runtime *runtime)` |
| Added | [modifiers.h:515](../patches/engine/03-modifiers-and-saves.patch#L672) | `SimpleMotionModifier` | `void linkInternalReferences(ObjectLinkingScope *scope) override` |
| Added | [modifiers.h:516](../patches/engine/03-modifiers-and-saves.patch#L673) | `SimpleMotionModifier` | `void startSlide(Runtime *runtime)` |
| Added | [modifiers.h:517](../patches/engine/03-modifiers-and-saves.patch#L674) | `SimpleMotionModifier` | `void advanceSlide(Runtime *runtime)` |
| Added | [modifiers.h:518](../patches/engine/03-modifiers-and-saves.patch#L675) | `SimpleMotionModifier` | `void notifyMotion(Runtime *runtime, uint32 event)` |
| Added | [modifiers.h:519](../patches/engine/03-modifiers-and-saves.patch#L676) | `SimpleMotionModifier` | `Common::Point _layout, _from, _to` |

## Timer fairness

Execute replaces the pending deadline and input even when due. A Timer Messenger sets timerMessenger on scheduleMethod. After each immediate task chain runFrame activates the next consecutive due Timer Messenger before draining posts. Stop at a different event or a future deadline. A posted payload survives cancellation of the next pulse. Schedule positive delays from play time. For zero delay, scheduleMethod with nextPoll true parks the event until beginPoll inserts it in deadline order. Re-arm before sending so cancellation reaches the replacement. removeEvent searches both queues. Destruction detaches outstanding handles. Runtime::runFrame permits up to 16 passes before yielding for rendering and input. This is a fairness bound. The native player has no known limit of 16.

**Regression** - Island attic. Repeat slow and ordinary notebook restores and verify reset_pos_plat finishes before the page deletes positions. Use check-timer-poll.py for two peers and mixed callbacks. Check Album’s fly and World Broke’s cows in timer-poll.md.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [modifiers.cpp:2093](../patches/engine/03-modifiers-and-saves.patch#L411) | - | `VThreadState TimerMessengerModifier::consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| Changed | [modifiers.cpp:2146](../patches/engine/03-modifiers-and-saves.patch#L431) | - | `void TimerMessengerModifier::trigger(Runtime *runtime)` |
| Added | [runtime.h:1475](../patches/engine/01-runtime.patch#L3115) | `ScheduledEvent` | `bool _timerMessenger = false` |
| Added | [runtime.h:1464](../patches/engine/01-runtime.patch#L3107) | `ScheduledEvent` | `bool isTimerMessenger() const` |
| Changed | [runtime.h:1485](../patches/engine/01-runtime.patch#L3124) | `Scheduler` | `template<class T, void (T::*TMethodPtr)(Runtime *)> Common::SharedPtr<ScheduledEvent> scheduleMethod(uint64 scheduledTime, T* obj, bool nextPoll = false, bool timerMessenger = false)`<br>Previously `template<class T, void (T::*TMethodPtr)(Runtime *)> Common::SharedPtr<ScheduledEvent> scheduleMethod(uint64 scheduledTime, T* obj)` |
| Added | [runtime.h:1499](../patches/engine/01-runtime.patch#L3138) | `Scheduler` | `void beginPoll()` |
| Added | [runtime.h:1498](../patches/engine/01-runtime.patch#L3137) | `Scheduler` | `bool hasPendingPoll() const` |
| Added | [runtime.h:1511](../patches/engine/01-runtime.patch#L3146) | `Scheduler` | `Common::Array<Common::SharedPtr<ScheduledEvent>> _nextPoll` |
| Added | [runtime.cpp:4628](../patches/engine/01-runtime.patch#L1007) | - | `void Scheduler::beginPoll()` |
| Changed | [runtime.cpp:4665](../patches/engine/01-runtime.patch#L1023) | - | `void Scheduler::removeEvent(const ScheduledEvent *evt)` |
| Changed | [runtime.cpp:4634](../patches/engine/01-runtime.patch#L1014) | - | `Scheduler::~Scheduler()` |

## Cabin photograph weight

Project::loadModifierObject uses the integer factory for the configured zero point only. Keep the original header and normal hook dispatch. Island registers 1658b3, the Poids field of the temporary photo record. Other points retain their authored type.

**Regression** - Island cabin. Take two photos, turn away and return. Script 16762e should assign the weight, finish the record and redisplay both prints. Check cold reload separately.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [runtime.cpp:9477](../patches/engine/01-runtime.patch#L2401) | - | `Common::SharedPtr<Modifier> Project::loadModifierObject(ModifierLoaderContext &loaderContext, const Data::DataObject &dataObject)` |
| Added | [hacks.h:59](../patches/engine/07-game-quirks.patch#L245) | `GameQuirks` | `uint32 integerPointVariable = 0` |

## Empty object references

Read .object as a typed object even if resolution fails. A typed empty object assigned to ObjRefP succeeds without changing its target. Explicit null clears the target and path. See [Windows dispatch and the clone reply](generic-operations.md#empty-object-references).

**Regression** - Album. Save on the frog page with the blue ball in a margin. On cold load, check 12b030 sends 900/55 to 1a4a04, then 1a2f35 sends 900/51. Confirm the ball can be moved and saved again.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [plugin/standard.cpp:526](../patches/engine/03-modifiers-and-saves.patch#L775) | `Standard` | `bool ObjectReferenceVariableModifier::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |
| Changed | [plugin/standard.cpp:624](../patches/engine/03-modifiers-and-saves.patch#L808) | `Standard` | `MiniscriptInstructionOutcome ObjectReferenceVariableModifier::scriptSetObject(MiniscriptThread *thread, const DynamicValue &value)` |

## Margin photograph weight

After ordinary child lookup misses, the optional readMissingField hook can supply a value. Island resolves poids only on the margin record 1a4875. It dereferences indice and reads that entry from the shared photo list. Absent records and invalid indices retain normal lookup failure.

**Regression** - Island cabin. Restore a margin print and a page print with different saved weights. Return the thumbnail to the page, save and compare by photo index. Check that missing unrelated fields still fail.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [modifiers.cpp:3017](../patches/engine/03-modifiers-and-saves.patch#L519) | - | `bool CompoundVariableModifier::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |
| Added | [hacks.h:62](../patches/engine/07-game-quirks.patch#L248) | `GameQuirks` | `bool (*readMissingField)(MiniscriptThread *, Modifier &, const Common::String &, DynamicValue &) = nullptr` |
| Added | [hacks.cpp:234](../patches/engine/07-game-quirks.patch#L170) | `HackSuites` | `static bool readIslandPhotoWeight(MiniscriptThread *thread, Modifier &record, const Common::String &name, DynamicValue &result)` |

## Manny kit state

Filter a Boolean true write by script, variable and triggering event. MN15 script 10c09d clears 12e8b7 on At Last Cel with info zero. Leave the shared-scene assignment intact.

**Regression** - World Broke original data. Verify the kit before and after MN15 on both branches at normal speed.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [modifiers.cpp:3241](../patches/engine/03-modifiers-and-saves.patch#L571) | - | `bool BooleanVariableModifier::varSetValue(MiniscriptThread *thread, const DynamicValue &value)` |
| Added | [hacks.h:63](../patches/engine/07-game-quirks.patch#L249) | `GameQuirks` | `bool (*clearBoolean)(uint32 sender, uint32 variable, const Event &evt) = nullptr` |

## Reading a variable through .object

For non-indexed MiniScript rvalues, preserve specialized object readers (including ObjRefP and Bitmap). If the object has no such getter, Windows 1.x variables supply their typed value for the exact attribute object. A path remains a string. See the [BASIC dispatch](variable-object.md). Other failed names still stop the instruction.

**Regression** - Album and Voyage placer_photo0. Verify fresh prints and check plain text, a misspelled attribute and a reference separately.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [miniscript.cpp:1946](../patches/engine/02-script-and-data.patch#L810) | `MiniscriptInstructions` | `MiniscriptInstructionOutcome GetChild::readRValueAttrib(MiniscriptThread *thread, DynamicValue &valueSrcDest, const Common::String &attrib) const` |

## Bitmap variable and storage

Make the Bitmap modifier a variable backed by a slot. A clone gets a distinct slot initially sharing pixels. Assign a bitmap object to share its surface or null to clear it. Return self for a populated slot and null otherwise. Width and height read zero without pixels. No inline image save handler. Keep named saves on an outstanding capture until the compositor has pixels. On a self-referencing save path, accept a unique sibling variable with the same ID. See the [Darkroom trace](find-the-word.md#darkroom-trays).

**Regression** - Album dragon. Copy a pending photo, clear one variable and check the other. Cold load requires the companion print.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [runtime.h:2917](../patches/engine/01-runtime.patch#L3414) | - | `struct BitmapSlot` |
| Added | [runtime.h:2918](../patches/engine/01-runtime.patch#L3415) | `BitmapSlot` | `Common::SharedPtr<Graphics::ManagedSurface> pixels` |
| Added | [runtime.h:2919](../patches/engine/01-runtime.patch#L3416) | `BitmapSlot` | `Common::Array<Common::String> captureSaves` |
| Added | [runtime.h:2921](../patches/engine/01-runtime.patch#L3418) | `BitmapSlot` | `void saveBMP(Runtime *runtime, const Common::String &name) const` |
| Added | [plugin/hoologic.cpp:38](../patches/engine/04-hoologic.patch#L22) | - | `void BitmapSlot::saveBMP(Runtime *runtime, const Common::String &name) const` |
| Added | [runtime.h:3180](../patches/engine/01-runtime.patch#L3513) | `Modifier` | `virtual Common::SharedPtr<BitmapSlot> getBitmapSlot() const` |
| Added | [plugin/hoologic.cpp:54](../patches/engine/04-hoologic.patch#L39) | `Hoologic` | `class BitmapStorage : public VariableStorage` |
| Added | [plugin/hoologic.cpp:56](../patches/engine/04-hoologic.patch#L41) | `Hoologic::BitmapStorage` | `Common::SharedPtr<BitmapSlot> slot{new BitmapSlot()}` |
| Added | [plugin/hoologic.cpp:58](../patches/engine/04-hoologic.patch#L43) | `Hoologic::BitmapStorage` | `Common::SharedPtr<ModifierSaveLoad> getSaveLoad(Runtime *runtime) override` |
| Added | [plugin/hoologic.cpp:62](../patches/engine/04-hoologic.patch#L47) | `Hoologic::BitmapStorage` | `Common::SharedPtr<VariableStorage> clone() const override` |
| Changed | [plugin/hoologic.cpp:69](../patches/engine/04-hoologic.patch#L54) | `Hoologic` | `BitmapVariableModifier::BitmapVariableModifier()` |
| Added | [plugin/hoologic.cpp:72](../patches/engine/04-hoologic.patch#L57) | `Hoologic` | `Common::SharedPtr<BitmapSlot> BitmapVariableModifier::getBitmapSlot() const` |
| Added | [plugin/hoologic.cpp:76](../patches/engine/04-hoologic.patch#L61) | `Hoologic` | `bool BitmapVariableModifier::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |
| Added | [plugin/hoologic.cpp:89](../patches/engine/04-hoologic.patch#L74) | `Hoologic` | `bool BitmapVariableModifier::varSetValue(MiniscriptThread *thread, const DynamicValue &value)` |
| Added | [plugin/hoologic.cpp:106](../patches/engine/04-hoologic.patch#L91) | `Hoologic` | `void BitmapVariableModifier::varGetValue(DynamicValue &dest) const` |
| Changed | [plugin/hoologic.h:34](../patches/engine/04-hoologic.patch#L774) | `Hoologic` | `class BitmapVariableModifier : public VariableModifier`<br>Previously `class BitmapVariableModifier : public Modifier` |
| Added | [plugin/hoologic.h:39](../patches/engine/04-hoologic.patch#L779) | `Hoologic::BitmapVariableModifier` | `bool readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib) override` |
| Added | [plugin/hoologic.h:40](../patches/engine/04-hoologic.patch#L780) | `Hoologic::BitmapVariableModifier` | `bool varSetValue(MiniscriptThread *thread, const DynamicValue &value) override` |
| Added | [plugin/hoologic.h:41](../patches/engine/04-hoologic.patch#L781) | `Hoologic::BitmapVariableModifier` | `void varGetValue(DynamicValue &dest) const override` |
| Added | [plugin/hoologic.h:55](../patches/engine/04-hoologic.patch#L791) | `Hoologic::BitmapVariableModifier` | `Common::SharedPtr<BitmapSlot> getBitmapSlot() const override` |

## Bitmap capture and compositing

Resolve the visual owner and allocate a shared result immediately. Queue a weak capture for drawing. Pass the runtime through the drawing helpers so a pending one-shot export sees the active palette after capture. Include pending owners even when hidden. After normal compositing copy the clipped bounds for a non-direct owner. Disable cancels pending work. The renderer also follows display replacements and draws overrides. An active empty display suppresses the owner's normal draw and lets input reach the controls underneath.

**Regression** - Album camera. Capture near a screen edge, copy in the same message chain and verify both see the completed pixels on redraw.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [runtime.cpp:10316](../patches/engine/01-runtime.patch#L2593) | - | `bool VisualElement::isMouseInsideDrawableArea(int32 relativeX, int32 relativeY) const` |
| Added | [runtime.h:2970](../patches/engine/01-runtime.patch#L3439) | `VisualElement` | `Common::WeakPtr<BitmapSlot> pendingCapture` |
| Added | [plugin/hoologic.cpp:113](../patches/engine/04-hoologic.patch#L98) | `Hoologic` | `static VisualElement *getVisualOwner(Modifier *modifier)` |
| Changed | [plugin/hoologic.cpp:158](../patches/engine/04-hoologic.patch#L111) | `Hoologic` | `bool CaptureBitmapModifier::load(const PlugInModifierLoaderContext &context, const Data::Hoologic::CaptureBitmapModifier &data)` |
| Added | [plugin/hoologic.cpp:168](../patches/engine/04-hoologic.patch#L120) | `Hoologic` | `void CaptureBitmapModifier::linkInternalReferences(ObjectLinkingScope *scope)` |
| Added | [plugin/hoologic.cpp:172](../patches/engine/04-hoologic.patch#L124) | `Hoologic` | `void CaptureBitmapModifier::visitInternalReferences(IStructuralReferenceVisitor *visitor)` |
| Changed | [plugin/hoologic.cpp:176](../patches/engine/04-hoologic.patch#L130) | `Hoologic` | `bool CaptureBitmapModifier::respondsToEvent(const Event &evt) const` |
| Changed | [plugin/hoologic.cpp:180](../patches/engine/04-hoologic.patch#L134) | `Hoologic` | `VThreadState CaptureBitmapModifier::consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| Changed | [plugin/hoologic.cpp:197](../patches/engine/04-hoologic.patch#L151) | `Hoologic` | `void CaptureBitmapModifier::disable(Runtime *runtime)` |
| Added | [plugin/hoologic.h:79](../patches/engine/04-hoologic.patch#L800) | `Hoologic::CaptureBitmapModifier` | `void linkInternalReferences(ObjectLinkingScope *scope) override` |
| Added | [plugin/hoologic.h:80](../patches/engine/04-hoologic.patch#L801) | `Hoologic::CaptureBitmapModifier` | `void visitInternalReferences(IStructuralReferenceVisitor *visitor) override` |
| Added | [plugin/hoologic.h:83](../patches/engine/04-hoologic.patch#L804) | `Hoologic::CaptureBitmapModifier` | `VarReference _bitmap` |
| Added | [plugin/hoologic.h:84](../patches/engine/04-hoologic.patch#L805) | `Hoologic::CaptureBitmapModifier` | `Event _applyWhen` |
| Changed | [render.cpp:223](../patches/engine/06-elements-and-rendering.patch#L2134) | `Render` | `static void recursiveCollectDrawElementsAndUpdateOrigins(const Common::Point &parentOrigin, Structural *structural, size_t sceneStackDepth, Common::Array<RenderItem> &normalBucket, Common::Array<RenderItem> &directBucket)` |
| Changed | [render.cpp:264](../patches/engine/06-elements-and-rendering.patch#L2154) | `Render` | `static void renderNormalElement(Runtime *runtime, const RenderItem &item, Window *mainWindow)`<br>Previously `static void renderNormalElement(const RenderItem &item, Window *mainWindow)` |
| Changed | [render.cpp:307](../patches/engine/06-elements-and-rendering.patch#L2197) | `Render` | `static void renderDirectElement(Runtime *runtime, const RenderItem &item, Window *mainWindow)`<br>Previously `static void renderDirectElement(const RenderItem &item, Window *mainWindow)` |
| Changed | [render.cpp:364](../patches/engine/06-elements-and-rendering.patch#L2255) | `Render` | `void renderProject(Runtime *runtime, Window *mainWindow, bool *outSkipped)` |

## Bitmap files

Resolve the path and bitmap references. Lowercase a logical `<player>/` path of at most 120 characters. Allow alphanumerics, underscore and slash after the prefix. Reject empty path components. Read from the target save first. Only when absent, look up the original relative path in the read-only project archive. An empty or damaged local file still overrides the packaged file. Flatten slashes to hyphens in `<target>.bitmap-<name>.bmp`. Write BMP with the active palette. Import only bounded uncompressed 8 or 24 bit BMPs up to 4096 per axis and convert to render format. For 24-bit images in an indexed window, read each packed pixel and look up its nearest project color. For a valid named import, missing or malformed input clears the path string and preserves the bitmap. Scripts can test the path to hide an empty pocket. Invalid logical names never reach the save manager.

**Regression** - Albert print albums. Save, restart and import. Check an absent print, oversized dimensions and two profiles with the same logical name. Test [Fairy Tale journal pockets](find-the-word.md#empty-journal-pockets) with distinct colors.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [runtime.h:2590](../patches/engine/01-runtime.patch#L3345) | `Project` | `Common::SeekableReadStream *openProjectFile(const Common::Path &relativePath) const` |
| Added | [runtime.cpp:8660](../patches/engine/01-runtime.patch#L2151) | - | `Common::SeekableReadStream *Project::openProjectFile(const Common::Path &relativePath) const` |
| Added | [plugin/hoologic.cpp:225](../patches/engine/04-hoologic.patch#L163) | `Hoologic` | `static Common::String bitmapFileName(const VarReference &path, Common::Path *projectPath = nullptr)` |
| Added | [plugin/hoologic.cpp:254](../patches/engine/04-hoologic.patch#L192) | `Hoologic` | `static bool importBitmap(Runtime *runtime, const Common::String &name, const Common::Path &projectPath, BitmapSlot &slot)` |
| Added | [plugin/hoologic.cpp:296](../patches/engine/04-hoologic.patch#L234) | `Hoologic` | `void ImportBitmapModifier::linkInternalReferences(ObjectLinkingScope *scope)` |
| Added | [plugin/hoologic.cpp:301](../patches/engine/04-hoologic.patch#L239) | `Hoologic` | `void ImportBitmapModifier::visitInternalReferences(IStructuralReferenceVisitor *visitor)` |
| Changed | [plugin/hoologic.cpp:306](../patches/engine/04-hoologic.patch#L245) | `Hoologic` | `bool ImportBitmapModifier::load(const PlugInModifierLoaderContext &context, const Data::Hoologic::ImportBitmapModifier &data)` |
| Changed | [plugin/hoologic.cpp:318](../patches/engine/04-hoologic.patch#L258) | `Hoologic` | `bool ImportBitmapModifier::respondsToEvent(const Event &evt) const` |
| Changed | [plugin/hoologic.cpp:322](../patches/engine/04-hoologic.patch#L262) | `Hoologic` | `VThreadState ImportBitmapModifier::consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| Added | [plugin/hoologic.cpp:541](../patches/engine/04-hoologic.patch#L429) | `Hoologic` | `void SaveBitmapModifier::linkInternalReferences(ObjectLinkingScope *scope)` |
| Added | [plugin/hoologic.cpp:564](../patches/engine/04-hoologic.patch#L452) | `Hoologic` | `void SaveBitmapModifier::visitInternalReferences(IStructuralReferenceVisitor *visitor)` |
| Changed | [plugin/hoologic.cpp:569](../patches/engine/04-hoologic.patch#L458) | `Hoologic` | `bool SaveBitmapModifier::load(const PlugInModifierLoaderContext &context, const Data::Hoologic::SaveBitmapModifier &data)` |
| Changed | [plugin/hoologic.cpp:589](../patches/engine/04-hoologic.patch#L479) | `Hoologic` | `bool SaveBitmapModifier::respondsToEvent(const Event &evt) const` |
| Changed | [plugin/hoologic.cpp:688](../patches/engine/04-hoologic.patch#L578) | `Hoologic` | `VThreadState SaveBitmapModifier::consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| Added | [plugin/hoologic.h:107](../patches/engine/04-hoologic.patch#L815) | `Hoologic::ImportBitmapModifier` | `void linkInternalReferences(ObjectLinkingScope *scope) override` |
| Added | [plugin/hoologic.h:108](../patches/engine/04-hoologic.patch#L816) | `Hoologic::ImportBitmapModifier` | `void visitInternalReferences(IStructuralReferenceVisitor *visitor) override` |
| Added | [plugin/hoologic.h:111](../patches/engine/04-hoologic.patch#L819) | `Hoologic::ImportBitmapModifier` | `VarReference _bitmap` |
| Added | [plugin/hoologic.h:112](../patches/engine/04-hoologic.patch#L820) | `Hoologic::ImportBitmapModifier` | `Event _applyWhen` |
| Added | [plugin/hoologic.h:114](../patches/engine/04-hoologic.patch#L822) | `Hoologic::ImportBitmapModifier` | `VarReference _path` |
| Added | [plugin/hoologic.h:196](../patches/engine/04-hoologic.patch#L865) | `Hoologic::SaveBitmapModifier` | `void linkInternalReferences(ObjectLinkingScope *scope) override` |
| Added | [plugin/hoologic.h:197](../patches/engine/04-hoologic.patch#L866) | `Hoologic::SaveBitmapModifier` | `void visitInternalReferences(IStructuralReferenceVisitor *visitor) override` |
| Added | [plugin/hoologic.h:200](../patches/engine/04-hoologic.patch#L869) | `Hoologic::SaveBitmapModifier` | `VarReference _bitmap` |
| Added | [plugin/hoologic.h:201](../patches/engine/04-hoologic.patch#L870) | `Hoologic::SaveBitmapModifier` | `Event _applyWhen` |
| Added | [plugin/hoologic.h:204](../patches/engine/04-hoologic.patch#L873) | `Hoologic::SaveBitmapModifier` | `VarReference _path` |

## Bitmap display and removal

Interpret the second tagged field as a removal event. On apply remember original dimensions once, bind the displayed slot and resize to its pixels. Removal or disable clears the override, restores size and dirties the scene.

**Regression** - Voyage photo pages. Apply twice, replace the pixels and remove once. Verify the host returns to its initial size.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [runtime.h:2971](../patches/engine/01-runtime.patch#L3440) | `VisualElement` | `Common::WeakPtr<BitmapSlot> displayedBitmap` |
| Added | [runtime.h:2972](../patches/engine/01-runtime.patch#L3441) | `VisualElement` | `Common::SharedPtr<Graphics::ManagedSurface> bitmapOverride` |
| Changed | [plugin/hoologic.cpp:365](../patches/engine/04-hoologic.patch#L286) | `Hoologic` | `bool DisplayBitmapModifier::load(const PlugInModifierLoaderContext &context, const Data::Hoologic::DisplayBitmapModifier &data)` |
| Added | [plugin/hoologic.cpp:377](../patches/engine/04-hoologic.patch#L297) | `Hoologic` | `void DisplayBitmapModifier::linkInternalReferences(ObjectLinkingScope *scope)` |
| Added | [plugin/hoologic.cpp:381](../patches/engine/04-hoologic.patch#L301) | `Hoologic` | `void DisplayBitmapModifier::visitInternalReferences(IStructuralReferenceVisitor *visitor)` |
| Changed | [plugin/hoologic.cpp:385](../patches/engine/04-hoologic.patch#L307) | `Hoologic` | `bool DisplayBitmapModifier::respondsToEvent(const Event &evt) const` |
| Changed | [plugin/hoologic.cpp:389](../patches/engine/04-hoologic.patch#L311) | `Hoologic` | `VThreadState DisplayBitmapModifier::consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| Changed | [plugin/hoologic.cpp:415](../patches/engine/04-hoologic.patch#L337) | `Hoologic` | `void DisplayBitmapModifier::disable(Runtime *runtime)` |
| Added | [plugin/hoologic.h:136](../patches/engine/04-hoologic.patch#L831) | `Hoologic::DisplayBitmapModifier` | `void linkInternalReferences(ObjectLinkingScope *scope) override` |
| Added | [plugin/hoologic.h:137](../patches/engine/04-hoologic.patch#L832) | `Hoologic::DisplayBitmapModifier` | `void visitInternalReferences(IStructuralReferenceVisitor *visitor) override` |
| Added | [plugin/hoologic.h:140](../patches/engine/04-hoologic.patch#L835) | `Hoologic::DisplayBitmapModifier` | `VarReference _bitmap` |
| Added | [plugin/hoologic.h:141](../patches/engine/04-hoologic.patch#L836) | `Hoologic::DisplayBitmapModifier` | `Event _applyWhen` |
| Added | [plugin/hoologic.h:142](../patches/engine/04-hoologic.patch#L837) | `Hoologic::DisplayBitmapModifier` | `Event _removeWhen` |
| Added | [plugin/hoologic.h:143](../patches/engine/04-hoologic.patch#L838) | `Hoologic::DisplayBitmapModifier` | `Common::Point _originalSize` |
| Added | [plugin/hoologic.h:144](../patches/engine/04-hoologic.patch#L839) | `Hoologic::DisplayBitmapModifier` | `bool _applied = false` |
| Changed | [plugin/hoologic_data.cpp:59](../patches/engine/04-hoologic.patch#L951) | `Data::Hoologic` | `DataReadErrorCode DisplayBitmapModifier::load(PlugIn &plugIn, const PlugInModifier &prefix, DataReader &reader)` |
| Removed | [plugin/hoologic_data.h:77](../patches/engine/04-hoologic.patch#L1004) | `Data::Hoologic::DisplayBitmapModifier` | `PlugInTypeTaggedValue unknown2VarRef` |
| Added | [plugin/hoologic_data.h:77](../patches/engine/04-hoologic.patch#L1005) | `Data::Hoologic::DisplayBitmapModifier` | `PlugInTypeTaggedValue removeWhen` |

## Bitmap scaling

Resolve one variable reference in the incoming message at execution time. Ignore expired and non-variable objects. Accept a point or rounded scalar for both axes. Mode 1 is absolute, other modes calculate integer percentages constrained to 0 through 10000. Clamp output to at least one pixel and reject output above 4096 or unchanged. Replace the slot surface and request redraw.

**Regression** - Album and Voyage thumbnails. Check Voyage 1a3e07 reads echelle 1a2d70 through nine steps ending at 40 by 23. Try a nonsquare target, a half-scale copy and oversized output. Check an already displayed slot updates.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [plugin/hoologic.cpp:450](../patches/engine/04-hoologic.patch#L357) | `Hoologic` | `bool ScaleBitmapModifier::load(const PlugInModifierLoaderContext &context, const Data::Hoologic::ScaleBitmapModifier &data)` |
| Added | [plugin/hoologic.cpp:463](../patches/engine/04-hoologic.patch#L369) | `Hoologic` | `void ScaleBitmapModifier::linkInternalReferences(ObjectLinkingScope *scope)` |
| Added | [plugin/hoologic.cpp:467](../patches/engine/04-hoologic.patch#L373) | `Hoologic` | `void ScaleBitmapModifier::visitInternalReferences(IStructuralReferenceVisitor *visitor)` |
| Changed | [plugin/hoologic.cpp:471](../patches/engine/04-hoologic.patch#L379) | `Hoologic` | `bool ScaleBitmapModifier::respondsToEvent(const Event &evt) const` |
| Changed | [plugin/hoologic.cpp:475](../patches/engine/04-hoologic.patch#L383) | `Hoologic` | `VThreadState ScaleBitmapModifier::consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| Added | [plugin/hoologic.h:167](../patches/engine/04-hoologic.patch#L849) | `Hoologic::ScaleBitmapModifier` | `void linkInternalReferences(ObjectLinkingScope *scope) override` |
| Added | [plugin/hoologic.h:168](../patches/engine/04-hoologic.patch#L850) | `Hoologic::ScaleBitmapModifier` | `void visitInternalReferences(IStructuralReferenceVisitor *visitor) override` |
| Added | [plugin/hoologic.h:171](../patches/engine/04-hoologic.patch#L853) | `Hoologic::ScaleBitmapModifier` | `VarReference _bitmap` |
| Added | [plugin/hoologic.h:172](../patches/engine/04-hoologic.patch#L854) | `Hoologic::ScaleBitmapModifier` | `Event _applyWhen` |
| Added | [plugin/hoologic.h:174](../patches/engine/04-hoologic.patch#L856) | `Hoologic::ScaleBitmapModifier` | `int32 _mode = 0` |

## Rotator fields and geometry

Read degrees from field 4. Decode field 7 axisoffset, 8 ink, 15 sprite size, 16 canvas inset, 17 reference size and 18 fit. Expose ink as an integer. Round the input, accept 0 for copy or 1 for keyed, fail otherwise. Dirty the scene on change. Expose angle in degrees, signed axisoffset, size, width and height. Component x and y writes share validation. A wrong type fails. Whole sizes below two or rounded scalar dimensions outside 2 through 32767 are ignored with Continue. Axis scalars accept -32768 through 32767. Refit about the saved reference point after size or axis changes. See the [audit](phase-2-audit.md#rotator-field-identification) for integer rounding.

**Regression** - Voyage rings and Island Triceratops. At 83 square with horizontal offset 20 expect fitted side 148. Reverse the resize and check the origin.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [runtime.h:3178](../patches/engine/01-runtime.patch#L3511) | `Modifier` | `virtual bool setRotationAngle(double degrees)` |
| Added | [runtime.h:3179](../patches/engine/01-runtime.patch#L3512) | `Modifier` | `virtual bool getRotation(double &degrees, Common::Point &size, Common::Point &pivot, bool &keyed) const` |
| Changed | [plugin/thereware.cpp:30](../patches/engine/05-thereware.patch#L14) | `Thereware` | `RotatorModifier::RotatorModifier()` |
| Changed | [plugin/thereware.cpp:36](../patches/engine/05-thereware.patch#L22) | `Thereware` | `bool RotatorModifier::load(const PlugInModifierLoaderContext &context, const Data::Thereware::RotatorModifier &data)` |
| Added | [plugin/thereware.cpp:185](../patches/engine/05-thereware.patch#L170) | `Thereware` | `MiniscriptInstructionOutcome RotatorModifier::scriptSetInk(MiniscriptThread *thread, const DynamicValue &value)` |
| Added | [plugin/thereware.h:109](../patches/engine/05-thereware.patch#L320) | `Thereware::RotatorModifier` | `MiniscriptInstructionOutcome scriptSetInk(MiniscriptThread *thread, const DynamicValue &value)` |
| Added | [plugin/thereware.h:108](../patches/engine/05-thereware.patch#L319) | `Thereware::RotatorModifier` | `bool _keyed = true` |
| Removed | [plugin/thereware_data.h:113](../patches/engine/05-thereware.patch#L368) | `Data::Thereware::RotatorModifier` | `PlugInTypeTaggedValue unknown8Int` |
| Added | [plugin/thereware_data.h:113](../patches/engine/05-thereware.patch#L370) | `Data::Thereware::RotatorModifier` | `PlugInTypeTaggedValue ink` |
| Added | [plugin/thereware.cpp:70](../patches/engine/05-thereware.patch#L55) | `Thereware` | `bool RotatorModifier::getRotation(double &degrees, Common::Point &size, Common::Point &pivot, bool &keyed) const` |
| Added | [plugin/thereware.cpp:78](../patches/engine/05-thereware.patch#L63) | `Thereware` | `bool RotatorModifier::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |
| Added | [plugin/thereware.cpp:112](../patches/engine/05-thereware.patch#L97) | `Thereware` | `void RotatorModifier::resizeCanvas()` |
| Added | [plugin/thereware.cpp:140](../patches/engine/05-thereware.patch#L125) | `Thereware` | `struct RotatorPointWriter : DynamicValueWritePointHelper` |
| Added | [plugin/thereware.cpp:141](../patches/engine/05-thereware.patch#L126) | `Thereware::RotatorPointWriter` | `enum Dimension { kSize, kWidth, kHeight, kAxis, kAxisX, kAxisY }` |
| Added | [plugin/thereware.cpp:143](../patches/engine/05-thereware.patch#L128) | `Thereware::RotatorPointWriter` | `static MiniscriptInstructionOutcome write(MiniscriptThread *thread, const DynamicValue &value, void *object, uintptr dim)` |
| Added | [plugin/thereware.cpp:174](../patches/engine/05-thereware.patch#L159) | `Thereware::RotatorPointWriter` | `static MiniscriptInstructionOutcome refAttrib(MiniscriptThread *, DynamicValueWriteProxy &proxy, void *object, uintptr dim, const Common::String &attrib)` |
| Added | [plugin/thereware.cpp:196](../patches/engine/05-thereware.patch#L181) | `Thereware` | `MiniscriptInstructionOutcome RotatorModifier::writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &result, const Common::String &attrib)` |
| Added | [plugin/thereware.h:82](../patches/engine/05-thereware.patch#L300) | `Thereware::RotatorModifier` | `bool setRotationAngle(double degrees) override` |
| Added | [plugin/thereware.h:83](../patches/engine/05-thereware.patch#L301) | `Thereware::RotatorModifier` | `bool getRotation(double &degrees, Common::Point &size, Common::Point &pivot, bool &keyed) const override` |
| Added | [plugin/thereware.h:85](../patches/engine/05-thereware.patch#L303) | `Thereware::RotatorModifier` | `bool readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib) override` |
| Added | [plugin/thereware.h:86](../patches/engine/05-thereware.patch#L304) | `Thereware::RotatorModifier` | `MiniscriptInstructionOutcome writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &result, const Common::String &attrib) override` |
| Added | [plugin/thereware.h:101](../patches/engine/05-thereware.patch#L312) | `Thereware::RotatorModifier` | `double _angle` |
| Added | [plugin/thereware.h:102](../patches/engine/05-thereware.patch#L313) | `Thereware::RotatorModifier` | `Common::Point _size` |
| Added | [plugin/thereware.h:103](../patches/engine/05-thereware.patch#L314) | `Thereware::RotatorModifier` | `Common::Point _pivot` |
| Added | [plugin/thereware.h:104](../patches/engine/05-thereware.patch#L315) | `Thereware::RotatorModifier` | `Common::Point _canvasInset` |
| Added | [plugin/thereware.h:105](../patches/engine/05-thereware.patch#L316) | `Thereware::RotatorModifier` | `Common::Point _referenceSize` |
| Added | [plugin/thereware.h:106](../patches/engine/05-thereware.patch#L317) | `Thereware::RotatorModifier` | `bool _hasSize` |
| Added | [plugin/thereware.h:107](../patches/engine/05-thereware.patch#L318) | `Thereware::RotatorModifier` | `bool _sizeToFit = false` |
| Added | [plugin/thereware.h:111](../patches/engine/05-thereware.patch#L322) | `Thereware::RotatorModifier` | `friend struct RotatorPointWriter` |
| Added | [plugin/thereware.h:112](../patches/engine/05-thereware.patch#L323) | `Thereware::RotatorModifier` | `void resizeCanvas()` |
| Changed | [plugin/thereware_data.cpp:30](../patches/engine/05-thereware.patch#L351) | `Data::Thereware` | `DataReadErrorCode RotatorModifier::load(PlugIn &plugIn, const PlugInModifier &prefix, DataReader &reader)` |
| Added | [plugin/thereware_data.h:112](../patches/engine/05-thereware.patch#L369) | `Data::Thereware::RotatorModifier` | `PlugInTypeTaggedValue axisOffset` |
| Added | [plugin/thereware_data.h:120](../patches/engine/05-thereware.patch#L381) | `Data::Thereware::RotatorModifier` | `PlugInTypeTaggedValue spriteSize` |
| Added | [plugin/thereware_data.h:121](../patches/engine/05-thereware.patch#L382) | `Data::Thereware::RotatorModifier` | `PlugInTypeTaggedValue canvasInset` |
| Added | [plugin/thereware_data.h:122](../patches/engine/05-thereware.patch#L383) | `Data::Thereware::RotatorModifier` | `PlugInTypeTaggedValue referenceSize` |
| Added | [plugin/thereware_data.h:123](../patches/engine/05-thereware.patch#L384) | `Data::Thereware::RotatorModifier` | `PlugInTypeTaggedValue sizeToFit` |
| Removed | [plugin/thereware_data.h:112](../patches/engine/05-thereware.patch#L367) | `Data::Thereware::RotatorModifier` | `PlugInTypeTaggedValue unknown7Point` |
| Removed | [plugin/thereware_data.h:120](../patches/engine/05-thereware.patch#L377) | `Data::Thereware::RotatorModifier` | `PlugInTypeTaggedValue unknown15Point` |
| Removed | [plugin/thereware_data.h:121](../patches/engine/05-thereware.patch#L378) | `Data::Thereware::RotatorModifier` | `PlugInTypeTaggedValue unknown16Point` |
| Removed | [plugin/thereware_data.h:122](../patches/engine/05-thereware.patch#L379) | `Data::Thereware::RotatorModifier` | `PlugInTypeTaggedValue unknown17Point` |
| Removed | [plugin/thereware_data.h:123](../patches/engine/05-thereware.patch#L380) | `Data::Thereware::RotatorModifier` | `PlugInTypeTaggedValue unknown18Bool` |

## Tracker input

Support the observed mouse-down/up or distinct author-message pair with label group 6 and mode zero. Track point payloads relative to the owner center. Use atan2 with inverted y and normalize degrees to rotate the named sibling. A stop can supply the last sample. Disable and cloning clear tracking.

**Regression** - Island telescope. Drag through four quadrants, release and move away. Verify only the matching Rotator in this instance changes.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [plugin/thereware.cpp:256](../patches/engine/05-thereware.patch#L215) | `Thereware` | `bool TrackerModifier::load(const PlugInModifierLoaderContext &context, const Data::Thereware::TrackerModifier &data)` |
| Changed | [plugin/thereware.cpp:274](../patches/engine/05-thereware.patch#L234) | `Thereware` | `bool TrackerModifier::respondsToEvent(const Event &evt) const` |
| Changed | [plugin/thereware.cpp:279](../patches/engine/05-thereware.patch#L239) | `Thereware` | `VThreadState TrackerModifier::consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| Changed | [plugin/thereware.cpp:319](../patches/engine/05-thereware.patch#L279) | `Thereware` | `void TrackerModifier::disable(Runtime *runtime)` |
| Changed | [plugin/thereware.cpp:329](../patches/engine/05-thereware.patch#L288) | `Thereware` | `Common::SharedPtr<Modifier> TrackerModifier::shallowClone() const` |
| Added | [plugin/thereware.h:135](../patches/engine/05-thereware.patch#L331) | `Thereware::TrackerModifier` | `Event _start, _stop` |
| Added | [plugin/thereware.h:136](../patches/engine/05-thereware.patch#L332) | `Thereware::TrackerModifier` | `uint32 _rotatorID = 0` |
| Added | [plugin/thereware.h:137](../patches/engine/05-thereware.patch#L333) | `Thereware::TrackerModifier` | `bool _tracking = false` |

## Movie commands and ranges

Expose asset by name. Resolve the new movie, reset playback and reactivate when needed. Route range.start and range.end to their respective setters and return Continue. Notify Stop on the stop path.

**Regression** - World Broke movie transitions. Swap the clip, change range.end and check that a Stop listener fires.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [elements.cpp:564](../patches/engine/06-elements-and-rendering.patch#L55) | - | `bool MovieElement::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |
| Changed | [elements.cpp:589](../patches/engine/06-elements-and-rendering.patch#L70) | - | `MiniscriptInstructionOutcome MovieElement::writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &result, const Common::String &attrib)` |
| Changed | [elements.cpp:610](../patches/engine/06-elements-and-rendering.patch#L82) | - | `CORO_BEGIN_DEFINITION(MovieElement::MovieElementConsumeCommandCoroutine)` |
| Added | [elements.cpp:1105](../patches/engine/06-elements-and-rendering.patch#L156) | - | `MiniscriptInstructionOutcome MovieElement::scriptSetAsset(MiniscriptThread *thread, const DynamicValue &value)` |
| Changed | [elements.cpp:1209](../patches/engine/06-elements-and-rendering.patch#L201) | - | `MiniscriptInstructionOutcome MovieElement::scriptRangeWriteRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &result, const Common::String &attrib)` |
| Added | [elements.h:145](../patches/engine/06-elements-and-rendering.patch#L1984) | `MovieElement` | `MiniscriptInstructionOutcome scriptSetAsset(MiniscriptThread *thread, const DynamicValue &value)` |

## Movie colors

Request QuickTime dithering to the indexed project palette when necessary. On indexed output [match movie colors](windows-streams.md#movie-colors) by RGB. Return false for missing, identical or incompatible tables. A true result supplies a complete index permutation for a scratch frame. Preserve decoder references.

**Regression** - World Broke. Compare black and white in d165, then play a movie with a different palette.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [elements.cpp:671](../patches/engine/06-elements-and-rendering.patch#L90) | - | `void MovieElement::activate()` |
| Changed | [elements.cpp:836](../patches/engine/06-elements-and-rendering.patch#L133) | - | `void MovieElement::render(Window *window)` |
| Added | [elements.cpp:813](../patches/engine/06-elements-and-rendering.patch#L105) | - | `static bool buildMoviePaletteMap(const byte *src, const byte *dst, byte *map)` |

## Asset writes and preloading

Read image and mToon asset names. In v2 read mediasize from the cached image dimensions so the news layout can center its panel. The asset proxy supports direct replacement and chained Boolean asset.preload on cached media. True optimizes the cache. Rebind images or reset animation state on replacement. Image assignment retains the current top left and adopts the new media dimensions. Mark geometry dirty when dimensions change. [Restart attached Windows media](media-lifecycle.md#assigning-the-same-media) on a successful repeat binding. Keep the logical mToon cel and restore the full range. Skip an unavailable frame. At the next forward step past the media, wrap a loop or pause without manufacturing a Last Cel. An explicitly stopped, unpaused mToon stays stopped. A paused restart keeps pause. On 1.x show even a previously visible element. On 2.0 signal the temporary visibility changes and restore the previous hidden state. Deliver First Cel after Show for animations even when the retained cel is above one. First bindings and inactive elements do not run this restart sequence.

**Regression** - World Broke BLUE and Mask, Album page graphics. Replace an asset, preload it and reject an unknown name without losing the current graphic.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [elements.cpp:1330](../patches/engine/06-elements-and-rendering.patch#L230) | - | `bool ImageElement::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |
| Added | [elements.cpp:1358](../patches/engine/06-elements-and-rendering.patch#L254) | - | `template<class T> struct AssetPreloadWriteProxy : DynamicValueWriteDiscardHelper` |
| Added | [elements.cpp:1360](../patches/engine/06-elements-and-rendering.patch#L256) | `AssetPreloadWriteProxy` | `static MiniscriptInstructionOutcome write(MiniscriptThread *thread, const DynamicValue &value, void *objectRef, uintptr)` |
| Added | [elements.cpp:1364](../patches/engine/06-elements-and-rendering.patch#L260) | `AssetPreloadWriteProxy` | `static MiniscriptInstructionOutcome refAttrib(MiniscriptThread *, DynamicValueWriteProxy &proxy, void *objectRef, uintptr, const Common::String &attrib)` |
| Added | [elements.cpp:1373](../patches/engine/06-elements-and-rendering.patch#L269) | - | `MiniscriptInstructionOutcome ImageElement::scriptSetPreload(MiniscriptThread *thread, const DynamicValue &value)` |
| Added | [elements.cpp:1955](../patches/engine/06-elements-and-rendering.patch#L784) | - | `MiniscriptInstructionOutcome MToonElement::finishAssetAssignment(MiniscriptThread *thread)` |
| Added | [elements.h:305](../patches/engine/06-elements-and-rendering.patch#L2049) | `MToonElement` | `MiniscriptInstructionOutcome finishAssetAssignment(MiniscriptThread *thread)` |
| Added | [runtime.cpp:10731](../patches/engine/01-runtime.patch#L2694) | - | `CORO_BEGIN_DEFINITION(VisualElement::RestartAssignedAssetCoroutine)` |
| Added | [runtime.cpp:10713](../patches/engine/01-runtime.patch#L2676) | - | `bool VisualElement::canRestartAssignedAsset() const` |
| Added | [runtime.cpp:10725](../patches/engine/01-runtime.patch#L2688) | - | `MiniscriptInstructionOutcome VisualElement::restartAssignedAsset(MiniscriptThread *thread, bool firstCel)` |
| Added | [runtime.h:3034](../patches/engine/01-runtime.patch#L3461) | `VisualElement` | `struct RestartAssignedAssetCoroutine { CORO_DEFINE_RETURN_TYPE(void); CORO_DEFINE_PARAMS_3(VisualElement *, self, Runtime *, runtime, bool, firstCel); }` |
| Added | [runtime.h:3032](../patches/engine/01-runtime.patch#L3459) | `VisualElement` | `bool canRestartAssignedAsset() const` |
| Added | [runtime.h:3033](../patches/engine/01-runtime.patch#L3460) | `VisualElement` | `MiniscriptInstructionOutcome restartAssignedAsset(MiniscriptThread *thread, bool firstCel)` |
| Added | [elements.cpp:1382](../patches/engine/06-elements-and-rendering.patch#L278) | - | `MiniscriptInstructionOutcome ImageElement::scriptSetAsset(MiniscriptThread *thread, const DynamicValue &value)` |
| Changed | [elements.cpp:1417](../patches/engine/06-elements-and-rendering.patch#L314) | - | `MiniscriptInstructionOutcome ImageElement::writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &writeProxy, const Common::String &attrib)` |
| Changed | [elements.cpp:1865](../patches/engine/06-elements-and-rendering.patch#L706) | - | `bool MToonElement::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |
| Added | [elements.cpp:1902](../patches/engine/06-elements-and-rendering.patch#L731) | - | `MiniscriptInstructionOutcome MToonElement::scriptSetPreload(MiniscriptThread *thread, const DynamicValue &value)` |
| Added | [elements.cpp:1911](../patches/engine/06-elements-and-rendering.patch#L740) | - | `MiniscriptInstructionOutcome MToonElement::scriptSetAsset(MiniscriptThread *thread, const DynamicValue &value)` |
| Changed | [elements.cpp:1978](../patches/engine/06-elements-and-rendering.patch#L808) | - | `MiniscriptInstructionOutcome MToonElement::writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &result, const Common::String &attrib)` |
| Added | [elements.h:199](../patches/engine/06-elements-and-rendering.patch#L1992) | `ImageElement` | `MiniscriptInstructionOutcome scriptSetAsset(MiniscriptThread *thread, const DynamicValue &value)` |
| Added | [elements.h:222](../patches/engine/06-elements-and-rendering.patch#L2008) | `ImageElement` | `template<class T> friend struct AssetPreloadWriteProxy` |
| Added | [elements.h:223](../patches/engine/06-elements-and-rendering.patch#L2009) | `ImageElement` | `MiniscriptInstructionOutcome scriptSetPreload(MiniscriptThread *thread, const DynamicValue &value)` |
| Added | [elements.h:302](../patches/engine/06-elements-and-rendering.patch#L2046) | `MToonElement` | `template<class T> friend struct AssetPreloadWriteProxy` |
| Added | [elements.h:303](../patches/engine/06-elements-and-rendering.patch#L2047) | `MToonElement` | `MiniscriptInstructionOutcome scriptSetPreload(MiniscriptThread *thread, const DynamicValue &value)` |
| Added | [elements.h:306](../patches/engine/06-elements-and-rendering.patch#L2050) | `MToonElement` | `MiniscriptInstructionOutcome scriptSetAsset(MiniscriptThread *thread, const DynamicValue &value)` |

## Image clipping and conversion

Keep the full origin for child and script coordinates. Check the far edges in 32 bits before constructing the signed 16-bit destination. Skip an empty, inverted or unrepresentable image destination without changing the script object. Apply a local image clip to rendering and mouse tests. For matte ink map the pointer back to the source. Windows indexed images ignore only the selected index. Retain the duplicate RGB remap on other static image paths. Transparent ink remains interactive. Cache indexed conversions by asset and palette to avoid copying packed RGB into an indexed window.

**Regression** - Island notebook and telescope. Click on either side of a strip boundary and change palette without replacing the image. Also check an image moving beyond the positive coordinate range and ordinary partial clipping. See the [3x observation](scheduler.md#image-destination-assertion). Click the overlapping [Houdini locks](find-the-word.md#houdinis-locks).

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [elements.cpp:1312](../patches/engine/06-elements-and-rendering.patch#L215) | - | `bool ImageElement::load(ElementLoaderContext &context, const Data::ImageElement &data)` |
| Added | [elements.cpp:1601](../patches/engine/06-elements-and-rendering.patch#L474) | - | `static uint32 imageColorKey(const Graphics::PixelFormat &format, const Palette &palette, bool monochrome, const ColorRGB8 &color, const Project *project, byte *map, bool &remap)` |
| Added | [elements.cpp:1628](../patches/engine/06-elements-and-rendering.patch#L501) | - | `bool ImageElement::isMouseCollisionAtPoint(int32 relativeX, int32 relativeY) const` |
| Changed | [elements.cpp:1656](../patches/engine/06-elements-and-rendering.patch#L534) | - | `void ImageElement::render(Window *window)` |
| Added | [elements.h:210](../patches/engine/06-elements-and-rendering.patch#L2000) | `ImageElement` | `bool isMouseCollisionAtPoint(int32 relativeX, int32 relativeY) const override` |
| Added | [elements.h:227](../patches/engine/06-elements-and-rendering.patch#L2013) | `ImageElement` | `Common::Rect _imageClip` |
| Added | [elements.h:232](../patches/engine/06-elements-and-rendering.patch#L2018) | `ImageElement` | `Common::SharedPtr<Graphics::ManagedSurface> _indexedImage` |
| Added | [elements.h:233](../patches/engine/06-elements-and-rendering.patch#L2019) | `ImageElement` | `uint32 _indexedAssetID = 0` |
| Added | [elements.h:234](../patches/engine/06-elements-and-rendering.patch#L2020) | `ImageElement` | `byte _indexedPalette[256 * 3] = {}` |

## Indexed transparent color

indexedColorKey returns one exact RGB match. On Windows try slots 0 and 255 before intermediate indices in ascending order. Otherwise start at 0 and scan in order. A miss returns 0 except on Windows 2.0. There choose the closest palette entry to the center of the 4-bit-per-channel cell by squared RGB distance, breaking ties toward the lowest index. This replaces the duplicate warning and per-element warning flag. Share the result between mToon blitting and matte mouse tests, and with indexed Windows static images. Monochrome stills, packed pixels and rotation have separate rules.

**Regression** - [Fairy Tale Painting](set-and-masks.md#palette). The arrows use slot 255, even though slot 10 also holds white. Verify both key priority and hit bits with check-element-geometry.py.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [elements.cpp:1562](../patches/engine/06-elements-and-rendering.patch#L435) | - | `static byte indexedColorKey(const Palette &palette, const ColorRGB8 &color, const Project *project)` |
| Removed | [elements.h:331](../patches/engine/06-elements-and-rendering.patch#L2084) | `MToonElement` | `bool _hasIssuedRenderWarning` |

## Rotated drawing and hit tests

Find active rotation, inverse-map destination coordinates through angle and pivot, and scale frame bounds. For default ink in indexed output, copy spans for Rotator ink 0 and skip index 255 for ink 1. Background transparent and matte use the explicit background color. See [the kit](generic-operations.md#rotator-ink). Exclude unused canvas from rotated default-ink hits while retaining white interior pixels. Adjust relative collision bounds for scaled animation.

**Regression** - Voyage rings and Island inventory. Click inside the rotated sprite and then in an empty canvas corner. Try keyed and default ink.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [elements.cpp:1466](../patches/engine/06-elements-and-rendering.patch#L339) | - | `static bool findRotation(const IModifierContainer &container, double &angle, Common::Point &size, Common::Point &pivot, bool &keyed)` |
| Added | [elements.cpp:1477](../patches/engine/06-elements-and-rendering.patch#L350) | - | `struct RotatedCelTransform` |
| Added | [elements.cpp:1478](../patches/engine/06-elements-and-rendering.patch#L351) | `RotatedCelTransform` | `RotatedCelTransform(double angle, Common::Point size, Common::Point pivot)` |
| Added | [elements.cpp:1484](../patches/engine/06-elements-and-rendering.patch#L357) | `RotatedCelTransform` | `bool map(double dx, double dy, double &u, double &v) const` |
| Added | [elements.cpp:1492](../patches/engine/06-elements-and-rendering.patch#L365) | `RotatedCelTransform` | `Common::Point _size, _pivot` |
| Added | [elements.cpp:1493](../patches/engine/06-elements-and-rendering.patch#L366) | `RotatedCelTransform` | `double _c, _s` |
| Added | [elements.cpp:1498](../patches/engine/06-elements-and-rendering.patch#L371) | - | `static bool renderRotatedCel(VisualElement *element, Graphics::ManagedSurface &dest, const Graphics::ManagedSurface &src, const Common::Rect &rect, const Palette &palette, const ColorRGB8 *key = nullptr)` |
| Added | [elements.cpp:1534](../patches/engine/06-elements-and-rendering.patch#L407) | - | `static bool isRotatedKeyedInk(VisualElementRenderProperties::InkMode ink)` |
| Added | [elements.cpp:2117](../patches/engine/06-elements-and-rendering.patch#L855) | - | `static Common::Rect scaleMToonFrame(const Common::Rect &frame, const Common::Rect &asset, const Common::Rect &element)` |
| Changed | [elements.cpp:2135](../patches/engine/06-elements-and-rendering.patch#L878) | - | `void MToonElement::render(Window *window)` |
| Changed | [elements.cpp:2244](../patches/engine/06-elements-and-rendering.patch#L970) | - | `bool MToonElement::isMouseCollisionAtPoint(int32 relativeX, int32 relativeY) const` |
| Changed | [elements.cpp:2304](../patches/engine/06-elements-and-rendering.patch#L1017) | - | `Common::Rect MToonElement::getRelativeCollisionRect() const` |

## Media cue ranges

Allow a single marker to supply both endpoints. Resolve an mToon label case-insensitively against frame range names, convert zero-based bounds to one-based cels and check cues at playback boundaries. In Windows reverse playback, count down from an out-of-bounds logical cel after switching media. Suppress First Cel on simple reentry. Windows 1.x sends First Cel on Play and skips clock advancement for equal endpoints. In Windows 2.0 a multi-cel range sends First Cel when leaving its initial cel, before Last Cel on a two-cel step. For a one-cel loop the first due poll sends Last Cel. Later polls send First then Last without advancing the deadline. A nonlooping one-cel range sends Last then Pause. See [the tick controls](media-lifecycle.md#counting-backwards) and [the outer loop](idle-and-owners.md#the-idle-loop).

**Regression** - World Broke animation sequences. Check a one-cel marker and a named range at entry, exit and loop. Run check-media-restart.py with reverse, loop, deadline and non-Windows controls.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [runtime.h:2790](../patches/engine/01-runtime.patch#L3384) | `Element` | `virtual bool resolveMediaMarkerRange(const Label &label, int32 &first, int32 &last) const` |
| Changed | [plugin/standard.cpp:377](../patches/engine/03-modifiers-and-saves.patch#L742) | `Standard` | `VThreadState MediaCueMessengerModifier::consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| Added | [elements.cpp:2387](../patches/engine/06-elements-and-rendering.patch#L1029) | - | `bool MToonElement::resolveMediaMarkerRange(const Label &label, int32 &first, int32 &last) const` |
| Changed | [elements.cpp:2408](../patches/engine/06-elements-and-rendering.patch#L1056) | - | `void MToonElement::playMedia(Runtime *runtime, Project *project)` |
| Added | [elements.h:328](../patches/engine/06-elements-and-rendering.patch#L2066) | `MToonElement` | `bool _singleCelLoopStarted` |
| Changed | [elements.cpp:2768](../patches/engine/06-elements-and-rendering.patch#L1314) | - | `void MToonElement::onPauseStateChanged()` |
| Changed | [elements.cpp:2773](../patches/engine/06-elements-and-rendering.patch#L1322) | - | `MiniscriptInstructionOutcome MToonElement::scriptSetRate(MiniscriptThread *thread, const DynamicValue &value)` |
| Changed | [elements.cpp:2548](../patches/engine/06-elements-and-rendering.patch#L1156) | - | `MiniscriptInstructionOutcome MToonElement::scriptSetCel(MiniscriptThread *thread, const DynamicValue &value)` |

## Animation range assignments

Windows range writes order and clip the endpoints, move to the first cel in the authored direction and request a redraw, including repeated assignments. Windows 2.0 tries scalar values as marker names after the normal range, point and label forms. An unmatched scalar leaves playback alone and permits the next instruction. A numeric 1.0 is a different marker from integer 1. The lookup shares the case-insensitive, one-based endpoint conversion with cues.

**Regression** - [Bedroom buttons and Bathroom towel](idle-and-owners.md#the-bedroom-buttons). Test a missing scalar, a matching string, a repeated interval, reversed endpoints and the independent Fairy Tale fallback.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [elements.cpp:2605](../patches/engine/06-elements-and-rendering.patch#L1205) | - | `MiniscriptInstructionOutcome MToonElement::scriptSetRange(MiniscriptThread *thread, const DynamicValue &value)` |
| Changed | [elements.cpp:2674](../patches/engine/06-elements-and-rendering.patch#L1231) | - | `MiniscriptInstructionOutcome MToonElement::scriptSetRangeTyped(MiniscriptThread *thread, const IntRange &intRangeRef)` |
| Added | [elements.cpp:2395](../patches/engine/06-elements-and-rendering.patch#L1037) | - | `bool MToonElement::findFrameRange(const Common::String &name, int32 &first, int32 &last) const` |
| Added | [elements.h:315](../patches/engine/06-elements-and-rendering.patch#L2058) | `MToonElement` | `bool findFrameRange(const Common::String &name, int32 &first, int32 &last) const` |
| Added | [elements.h:245](../patches/engine/06-elements-and-rendering.patch#L2030) | `MToonElement` | `bool resolveMediaMarkerRange(const Label &label, int32 &first, int32 &last) const override` |

## Sound activation

Avoid starting unpaused sounds just because a lookup loaded their scene. Active autoplay remains responsible for Play.

**Regression** - Album dormant pages. Verify a hot lookup adds no audio.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [elements.cpp:3447](../patches/engine/06-elements-and-rendering.patch#L1937) | - | `bool SoundElement::load(ElementLoaderContext &context, const Data::SoundElement &data)` |

## Text focus and editing

Subscribe the label to keyboard events on Enable Edit. Select arms replacement and Deselect cancels replacement. Handle printable ASCII and Backspace on keydown. Disable and deactivation release the listener. Only active text subscribers report text input. While editing, the translated character belongs to the editor. A Return key reaches the project keyboard messengers once. Direct text and line writes invalidate calculated display. On Windows 2.0, text uses the same scalar conversion as named animation ranges. See [the numeric controls](labels-and-numbers.md).

**Regression** - Album first notebook and World Broke terminal. Type a, b, Backspace, c and expect ac. Disable editing and confirm subsequent keystrokes do nothing.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [elements.cpp:2797](../patches/engine/06-elements-and-rendering.patch#L1330) | - | `TextLabelElement::TextLabelElement(const TextLabelElement &other)` |
| Changed | [elements.cpp:2808](../patches/engine/06-elements-and-rendering.patch#L1338) | - | `TextLabelElement::~TextLabelElement()` |
| Changed | [elements.cpp:2914](../patches/engine/06-elements-and-rendering.patch#L1391) | - | `void TextLabelElement::activate()` |
| Added | [elements.cpp:2993](../patches/engine/06-elements-and-rendering.patch#L1453) | - | `VThreadState TextLabelElement::asyncConsumeCommand(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| Added | [runtime.h:2467](../patches/engine/01-runtime.patch#L3285) | `IKeyboardEventReceiver` | `virtual bool isTextInput() const` |
| Added | [runtime.h:2476](../patches/engine/01-runtime.patch#L3294) | `KeyboardEventSignaller` | `bool hasTextInput() const` |
| Added | [runtime.cpp:8368](../patches/engine/01-runtime.patch#L1961) | - | `bool KeyboardEventSignaller::hasTextInput() const` |
| Added | [runtime.h:2577](../patches/engine/01-runtime.patch#L3332) | `Project` | `bool hasTextInput() const` |
| Added | [elements.h:361](../patches/engine/06-elements-and-rendering.patch#L2096) | `TextLabelElement` | `bool isTextInput() const override` |
| Added | [elements.cpp:3020](../patches/engine/06-elements-and-rendering.patch#L1480) | - | `void TextLabelElement::onKeyboardEvent(Runtime *runtime, const KeyboardInputEvent &event)` |
| Changed | [elements.cpp:3041](../patches/engine/06-elements-and-rendering.patch#L1502) | - | `void TextLabelElement::deactivate()` |
| Changed | [elements.cpp:3360](../patches/engine/06-elements-and-rendering.patch#L1892) | - | `MiniscriptInstructionOutcome TextLabelElement::scriptSetLine(MiniscriptThread *thread, size_t lineIndex, const DynamicValue &value)` |
| Changed | [elements.h:355](../patches/engine/06-elements-and-rendering.patch#L2090) | - | `class TextLabelElement : public VisualElement, public IKeyboardEventReceiver`<br>Previously `class TextLabelElement : public VisualElement` |
| Added | [elements.h:360](../patches/engine/06-elements-and-rendering.patch#L2095) | `TextLabelElement` | `VThreadState asyncConsumeCommand(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg) override` |
| Added | [elements.h:362](../patches/engine/06-elements-and-rendering.patch#L2097) | `TextLabelElement` | `void onKeyboardEvent(Runtime *runtime, const KeyboardInputEvent &evt) override` |
| Added | [elements.h:413](../patches/engine/06-elements-and-rendering.patch#L2117) | `TextLabelElement` | `Common::SharedPtr<KeyboardEventSignaller> _editSignaller` |
| Added | [elements.h:414](../patches/engine/06-elements-and-rendering.patch#L2118) | `TextLabelElement` | `bool _replaceOnType = false` |

## Calculated labels and fonts

Expand angle-bracket variable names from scope into cached display text for string and integer values. Refresh on activation or Update Calculated. Skip bitmap text and formatted Mac spans. Use optional mono strikes for notebook fallback when the requested font is unavailable. On indexed windows without a local palette, map the glyph mask to the closest global ink color, testing transparency before remapping. Keep bitmap text on its original path. Plain Windows text with default ink paints the field background before its glyphs.

**Regression** - Albert counters and names. Change a variable, request recalculation and check wrapping with and without the fallback font.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [elements.cpp:2944](../patches/engine/06-elements-and-rendering.patch#L1404) | - | `void TextLabelElement::updateCalculatedFields()` |
| Changed | [elements.cpp:3194](../patches/engine/06-elements-and-rendering.patch#L1779) | - | `void TextLabelElement::render(Window *window)` |
| Added | [elements.h:416](../patches/engine/06-elements-and-rendering.patch#L2120) | `TextLabelElement` | `bool _hasCalculatedText = false` |
| Added | [elements.h:417](../patches/engine/06-elements-and-rendering.patch#L2121) | `TextLabelElement` | `Common::String _calculatedText` |
| Added | [elements.h:419](../patches/engine/06-elements-and-rendering.patch#L2123) | `TextLabelElement` | `void updateCalculatedFields()` |
| Added | [hacks.h:55](../patches/engine/07-game-quirks.patch#L241) | `GameQuirks` | `bool useMonoStrikes = false` |

## Transitions and palettes

Keep indexed pixels and the outgoing palette. Convert for optional RGB presentation using transfer tables for blending. Only program the host palette in indexed output. Fade the outgoing frame to black then bring up the incoming frame. The [Windows 1.1.2 pattern dissolve](keyboard-dispatch.md#the-retirement-photo) draws a transposed 8×8 ordered dither, starting with one group. Divide 64 by the step count, treating zero or over 64 as 64. Wait floor(rate / 100000) ticks at 60 Hz after each complete group. Round total time up to milliseconds. Finish any partial group at the end. The optional RGB blend uses the same duration.

**Regression** - World Broke intro. Compare default and worldbroke_linear with a palette change and check both endpoints and the fade midpoint.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [runtime.cpp:5447](../patches/engine/01-runtime.patch#L1242) | - | `struct WorldBrokeTransfer` |
| Added | [runtime.cpp:5448](../patches/engine/01-runtime.patch#L1243) | `WorldBrokeTransfer` | `uint16 decode[256]` |
| Added | [runtime.cpp:5449](../patches/engine/01-runtime.patch#L1244) | `WorldBrokeTransfer` | `byte encode[65536]` |
| Added | [runtime.cpp:5451](../patches/engine/01-runtime.patch#L1246) | `WorldBrokeTransfer` | `WorldBrokeTransfer()` |
| Added | [runtime.cpp:5462](../patches/engine/01-runtime.patch#L1257) | `WorldBrokeTransfer` | `byte mix(byte a, byte b, uint weight) const` |
| Added | [runtime.cpp:5467](../patches/engine/01-runtime.patch#L1262) | - | `static void presentIndexed(OSystem *system, const Graphics::ManagedSurface &surface, const Common::Rect &src, int left, int top, const byte *palette, const Graphics::ManagedSurface *old, const byte *oldPalette, uint weight)` |
| Changed | [runtime.cpp:5502](../patches/engine/01-runtime.patch#L1298) | - | `void Runtime::drawFrame()` |
| Changed | [runtime.cpp:7737](../patches/engine/01-runtime.patch#L1855) | - | `void Runtime::setGlobalPalette(const Palette &palette)` |
| Added | [runtime.h:2059](../patches/engine/01-runtime.patch#L3212) | `Runtime` | `Palette _outgoingPalette` |
| Added | [render.cpp:529](../patches/engine/06-elements-and-rendering.patch#L2304) | `Render` | `template<typename Pixel> static void fadeFrame(Graphics::ManagedSurface &dst, const Graphics::ManagedSurface &src, uint32 gain)` |
| Changed | [render.cpp:551](../patches/engine/06-elements-and-rendering.patch#L2327) | `Render` | `void renderSceneTransition(Runtime *runtime, Window *mainWindow, const SceneTransitionEffect &effect, uint32 startTime, uint32 endTime, uint32 currentTime, const Graphics::ManagedSurface &oldFrame, const Graphics::ManagedSurface &newFrame)` |
| Added | [hacks.h:57](../patches/engine/07-game-quirks.patch#L243) | `GameQuirks` | `bool linearPresentation = false` |
| Changed | [modifiers.cpp:1685](../patches/engine/03-modifiers-and-saves.patch#L328) | - | `VThreadState SceneTransitionModifier::consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| Changed | [runtime.h:1399](../patches/engine/01-runtime.patch#L3097) | `SceneTransitionEffect` | `uint32 _duration` |
| Added | [runtime.h:1401](../patches/engine/01-runtime.patch#L3099) | `SceneTransitionEffect` | `uint8 _patternGroupSize = 0` |
| Added | [render.cpp:409](../patches/engine/06-elements-and-rendering.patch#L2282) | `Render` | `class WindowsDissolvePattern` |
| Added | [render.cpp:411](../patches/engine/06-elements-and-rendering.patch#L2284) | `Render::WindowsDissolvePattern` | `WindowsDissolvePattern()` |
| Added | [render.cpp:415](../patches/engine/06-elements-and-rendering.patch#L2288) | `Render::WindowsDissolvePattern` | `uint8 getNext()` |
| Added | [render.cpp:416](../patches/engine/06-elements-and-rendering.patch#L2289) | `Render::WindowsDissolvePattern` | `void nextLine()` |
| Added | [render.cpp:419](../patches/engine/06-elements-and-rendering.patch#L2292) | `Render::WindowsDissolvePattern` | `uint8 _pattern[8][8]` |
| Added | [render.cpp:420](../patches/engine/06-elements-and-rendering.patch#L2293) | `Render::WindowsDissolvePattern` | `uint16 _x = 0` |
| Added | [render.cpp:421](../patches/engine/06-elements-and-rendering.patch#L2294) | `Render::WindowsDissolvePattern` | `uint16 _y = 0` |

## World Broke registration

Register presentation, Boolean and message callbacks for the English Windows boot ID. The [exception register](phase-2-audit.md#the-day-the-world-broke) lists each nested lambda predicate and its control.

**Regression** - World Broke original MPX. Run the 3x route, then Manny separately at normal speed. Verify notebook policies stay off.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [hacks.cpp:102](../patches/engine/07-game-quirks.patch#L38) | `HackSuites` | `void addWorldBrokeQuirks(const MTropolisGameDescription &desc, Hacks &hacks)` |
| Added | [hacks.h:113](../patches/engine/07-game-quirks.patch#L273) | `HackSuites` | `void addWorldBrokeQuirks(const MTropolisGameDescription &desc, Hacks &hacks)` |

## Island legacy props

Store an expected point for each fixed prop and repair just its reversed pair while notebook policy is active. The registration covers Shell B, the note and the left hatch.

**Regression** - Island. Compare new and legacy saves twice. Move an unrelated object through a reversed point and verify it stays there.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [hacks.cpp:218](../patches/engine/07-game-quirks.patch#L154) | `HackSuites` | `class IslandFixedPropHooks : public StructuralHooks` |
| Added | [hacks.cpp:220](../patches/engine/07-game-quirks.patch#L156) | `HackSuites::IslandFixedPropHooks` | `IslandFixedPropHooks(int16 x, int16 y)` |
| Added | [hacks.cpp:222](../patches/engine/07-game-quirks.patch#L158) | `HackSuites::IslandFixedPropHooks` | `void onSetPosition(Runtime *runtime, Structural *, const Common::Point &, Common::Point &pt) override` |
| Added | [hacks.cpp:229](../patches/engine/07-game-quirks.patch#L165) | `HackSuites::IslandFixedPropHooks` | `const Common::Point _position` |

## Motion destination and completion

Load a point destination, steps, rate, frequency, mode and completion message. Start schedules movement of the owning visual. Each tick advances by a fraction of the remaining steps or by rate divided by frequency. Stop cancels pending work. Arrival sends the linked notification.

**Regression** - Watch the butterfly chain in Beck and check that changing dest succeeds. Compare interrupted motion against retail.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [plugin/ftts.cpp:538](../patches/engine/09-fairy-tale.patch#L523) | `FTTS` | `VThreadState MotionModifier::consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| Changed | [plugin/ftts.cpp:590](../patches/engine/09-fairy-tale.patch#L575) | `FTTS` | `void MotionModifier::disable(Runtime *runtime)` |
| Changed | [plugin/ftts.cpp:609](../patches/engine/09-fairy-tale.patch#L594) | `FTTS` | `const char *MotionModifier::getDefaultName() const` |
| Added | [plugin/ftts.cpp:527](../patches/engine/09-fairy-tale.patch#L510) | `FTTS` | `VisualElement *MotionModifier::getVisual()` |
| Added | [plugin/ftts.cpp:487](../patches/engine/09-fairy-tale.patch#L470) | `FTTS` | `void MotionModifier::linkInternalReferences(ObjectLinkingScope *scope)` |
| Changed | [plugin/ftts.cpp:468](../patches/engine/09-fairy-tale.patch#L452) | `FTTS` | `bool MotionModifier::load(const PlugInModifierLoaderContext &context, const Data::FTTS::MotionModifier &data)` |
| Added | [plugin/ftts.cpp:495](../patches/engine/09-fairy-tale.patch#L478) | `FTTS` | `bool MotionModifier::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |
| Changed | [plugin/ftts.cpp:534](../patches/engine/09-fairy-tale.patch#L519) | `FTTS` | `bool MotionModifier::respondsToEvent(const Event &evt) const` |
| Changed | [plugin/ftts.cpp:603](../patches/engine/09-fairy-tale.patch#L587) | `FTTS` | `Common::SharedPtr<Modifier> MotionModifier::shallowClone() const` |
| Added | [plugin/ftts.cpp:548](../patches/engine/09-fairy-tale.patch#L532) | `FTTS` | `void MotionModifier::tick(Runtime *runtime)` |
| Added | [plugin/ftts.cpp:491](../patches/engine/09-fairy-tale.patch#L474) | `FTTS` | `void MotionModifier::visitInternalReferences(IStructuralReferenceVisitor *visitor)` |
| Added | [plugin/ftts.cpp:511](../patches/engine/09-fairy-tale.patch#L494) | `FTTS` | `MiniscriptInstructionOutcome MotionModifier::writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &result, const Common::String &attrib)` |
| Changed | [plugin/ftts.cpp:464](../patches/engine/09-fairy-tale.patch#L448) | `FTTS` | `MotionModifier::~MotionModifier()` |
| Added | [plugin/ftts.h:98](../patches/engine/09-fairy-tale.patch#L862) | `FTTS::MotionModifier` | `bool _bySteps = false` |
| Added | [plugin/ftts.h:96](../patches/engine/09-fairy-tale.patch#L860) | `FTTS::MotionModifier` | `MessengerSendSpec _completion` |
| Added | [plugin/ftts.h:97](../patches/engine/09-fairy-tale.patch#L861) | `FTTS::MotionModifier` | `Common::Point _dest` |
| Added | [plugin/ftts.h:102](../patches/engine/09-fairy-tale.patch#L866) | `FTTS::MotionModifier` | `Common::Point _last` |
| Added | [plugin/ftts.h:105](../patches/engine/09-fairy-tale.patch#L869) | `FTTS::MotionModifier` | `uint64 _next = 0` |
| Added | [plugin/ftts.h:100](../patches/engine/09-fairy-tale.patch#L864) | `FTTS::MotionModifier` | `double _rate = 0` |
| Added | [plugin/ftts.h:104](../patches/engine/09-fairy-tale.patch#L868) | `FTTS::MotionModifier` | `int32 _remaining = 0` |
| Added | [plugin/ftts.h:99](../patches/engine/09-fairy-tale.patch#L863) | `FTTS::MotionModifier` | `int32 _steps = 0, _frequency = 0` |
| Added | [plugin/ftts.h:95](../patches/engine/09-fairy-tale.patch#L859) | `FTTS::MotionModifier` | `Event _start, _stop` |
| Added | [plugin/ftts.h:101](../patches/engine/09-fairy-tale.patch#L865) | `FTTS::MotionModifier` | `Common::SharedPtr<ScheduledEvent> _timer` |
| Added | [plugin/ftts.h:103](../patches/engine/09-fairy-tale.patch#L867) | `FTTS::MotionModifier` | `double _x = 0, _y = 0` |
| Added | [plugin/ftts.h:94](../patches/engine/09-fairy-tale.patch#L858) | `FTTS::MotionModifier` | `VisualElement *getVisual()` |
| Added | [plugin/ftts.h:84](../patches/engine/09-fairy-tale.patch#L848) | `FTTS::MotionModifier` | `void linkInternalReferences(ObjectLinkingScope *scope) override` |
| Added | [plugin/ftts.h:82](../patches/engine/09-fairy-tale.patch#L846) | `FTTS::MotionModifier` | `bool readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib) override` |
| Added | [plugin/ftts.h:93](../patches/engine/09-fairy-tale.patch#L857) | `FTTS::MotionModifier` | `void tick(Runtime *runtime)` |
| Added | [plugin/ftts.h:85](../patches/engine/09-fairy-tale.patch#L849) | `FTTS::MotionModifier` | `void visitInternalReferences(IStructuralReferenceVisitor *visitor) override` |
| Added | [plugin/ftts.h:83](../patches/engine/09-fairy-tale.patch#L847) | `FTTS::MotionModifier` | `MiniscriptInstructionOutcome writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &result, const Common::String &attrib) override` |
| Changed | [plugin/ftts_data.cpp:55](../patches/engine/09-fairy-tale.patch#L955) | `Data::FTTS` | `DataReadErrorCode MotionModifier::load(PlugIn &plugIn, const PlugInModifier &prefix, DataReader &reader)` |
| Added | [plugin/ftts_data.h:61](../patches/engine/09-fairy-tale.patch#L1023) | `Data::FTTS::MotionModifier` | `PlugInTypeTaggedValue arrived` |
| Added | [plugin/ftts_data.h:56](../patches/engine/09-fairy-tale.patch#L1018) | `Data::FTTS::MotionModifier` | `PlugInTypeTaggedValue bySteps` |
| Added | [plugin/ftts_data.h:55](../patches/engine/09-fairy-tale.patch#L1017) | `Data::FTTS::MotionModifier` | `PlugInTypeTaggedValue dest` |
| Added | [plugin/ftts_data.h:64](../patches/engine/09-fairy-tale.patch#L1026) | `Data::FTTS::MotionModifier` | `PlugInTypeTaggedValue flags` |
| Added | [plugin/ftts_data.h:60](../patches/engine/09-fairy-tale.patch#L1022) | `Data::FTTS::MotionModifier` | `PlugInTypeTaggedValue frequency` |
| Added | [plugin/ftts_data.h:63](../patches/engine/09-fairy-tale.patch#L1025) | `Data::FTTS::MotionModifier` | `PlugInTypeTaggedValue payload` |
| Added | [plugin/ftts_data.h:59](../patches/engine/09-fairy-tale.patch#L1021) | `Data::FTTS::MotionModifier` | `PlugInTypeTaggedValue rate` |
| Added | [plugin/ftts_data.h:62](../patches/engine/09-fairy-tale.patch#L1024) | `Data::FTTS::MotionModifier` | `PlugInTypeTaggedValue receiver` |
| Added | [plugin/ftts_data.h:57](../patches/engine/09-fairy-tale.patch#L1019) | `Data::FTTS::MotionModifier` | `PlugInTypeTaggedValue savedDelta` |
| Added | [plugin/ftts_data.h:53](../patches/engine/09-fairy-tale.patch#L1015) | `Data::FTTS::MotionModifier` | `PlugInTypeTaggedValue start` |
| Added | [plugin/ftts_data.h:58](../patches/engine/09-fairy-tale.patch#L1020) | `Data::FTTS::MotionModifier` | `PlugInTypeTaggedValue steps` |
| Added | [plugin/ftts_data.h:54](../patches/engine/09-fairy-tale.patch#L1016) | `Data::FTTS::MotionModifier` | `PlugInTypeTaggedValue stop` |
| Removed | [plugin/ftts_data.h:48](../patches/engine/09-fairy-tale.patch#L1012) | `Data::FTTS::MotionModifier` | `PlugInTypeTaggedValue unknown10Label` |
| Removed | [plugin/ftts_data.h:49](../patches/engine/09-fairy-tale.patch#L1013) | `Data::FTTS::MotionModifier` | `PlugInTypeTaggedValue unknown11Null` |
| Removed | [plugin/ftts_data.h:50](../patches/engine/09-fairy-tale.patch#L1014) | `Data::FTTS::MotionModifier` | `PlugInTypeTaggedValue unknown12Int` |
| Removed | [plugin/ftts_data.h:39](../patches/engine/09-fairy-tale.patch#L1003) | `Data::FTTS::MotionModifier` | `PlugInTypeTaggedValue unknown1Event` |
| Removed | [plugin/ftts_data.h:40](../patches/engine/09-fairy-tale.patch#L1004) | `Data::FTTS::MotionModifier` | `PlugInTypeTaggedValue unknown2Event` |
| Removed | [plugin/ftts_data.h:41](../patches/engine/09-fairy-tale.patch#L1005) | `Data::FTTS::MotionModifier` | `PlugInTypeTaggedValue unknown3Point` |
| Removed | [plugin/ftts_data.h:42](../patches/engine/09-fairy-tale.patch#L1006) | `Data::FTTS::MotionModifier` | `PlugInTypeTaggedValue unknown4Bool` |
| Removed | [plugin/ftts_data.h:43](../patches/engine/09-fairy-tale.patch#L1007) | `Data::FTTS::MotionModifier` | `PlugInTypeTaggedValue unknown5Point` |
| Removed | [plugin/ftts_data.h:44](../patches/engine/09-fairy-tale.patch#L1008) | `Data::FTTS::MotionModifier` | `PlugInTypeTaggedValue unknown6Int` |
| Removed | [plugin/ftts_data.h:45](../patches/engine/09-fairy-tale.patch#L1009) | `Data::FTTS::MotionModifier` | `PlugInTypeTaggedValue unknown7Float` |
| Removed | [plugin/ftts_data.h:46](../patches/engine/09-fairy-tale.patch#L1010) | `Data::FTTS::MotionModifier` | `PlugInTypeTaggedValue unknown8Int` |
| Removed | [plugin/ftts_data.h:47](../patches/engine/09-fairy-tale.patch#L1011) | `Data::FTTS::MotionModifier` | `PlugInTypeTaggedValue unknown9Event` |

## Sparkle and image masks

The activation event installs an effect. Read or set rate, radiusmin, radiusmax, lifemin and lifemax. Sample the rectangle or eligible white mask points and animate up to five glints. Disable releases the effect. Shape and sampling are approximate.

**Regression** - Open Trivia. The silhouette should leave glints over the background without an opaque rectangle.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [plugin/ftts.cpp:687](../patches/engine/09-fairy-tale.patch#L673) | `FTTS` | `VThreadState SparkleModifier::consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| Changed | [plugin/ftts.cpp:698](../patches/engine/09-fairy-tale.patch#L684) | `FTTS` | `void SparkleModifier::disable(Runtime *runtime)` |
| Changed | [plugin/ftts.cpp:790](../patches/engine/09-fairy-tale.patch#L776) | `FTTS` | `const char *SparkleModifier::getDefaultName() const` |
| Changed | [plugin/ftts.cpp:621](../patches/engine/09-fairy-tale.patch#L606) | `FTTS` | `bool SparkleModifier::load(const PlugInModifierLoaderContext &context, const Data::FTTS::SparkleModifier &data)` |
| Added | [plugin/ftts.cpp:636](../patches/engine/09-fairy-tale.patch#L620) | `FTTS` | `int32 *SparkleModifier::property(const Common::String &attrib)` |
| Added | [plugin/ftts.cpp:650](../patches/engine/09-fairy-tale.patch#L634) | `FTTS` | `bool SparkleModifier::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |
| Added | [plugin/ftts.cpp:748](../patches/engine/09-fairy-tale.patch#L733) | `FTTS` | `void SparkleModifier::renderPostEffect(Graphics::ManagedSurface &surface) const` |
| Changed | [plugin/ftts.cpp:683](../patches/engine/09-fairy-tale.patch#L669) | `FTTS` | `bool SparkleModifier::respondsToEvent(const Event &evt) const` |
| Changed | [plugin/ftts.cpp:779](../patches/engine/09-fairy-tale.patch#L764) | `FTTS` | `Common::SharedPtr<Modifier> SparkleModifier::shallowClone() const` |
| Added | [plugin/ftts.cpp:714](../patches/engine/09-fairy-tale.patch#L699) | `FTTS` | `void SparkleModifier::tick(Runtime *runtime)` |
| Added | [plugin/ftts.cpp:666](../patches/engine/09-fairy-tale.patch#L650) | `FTTS` | `bool SparkleModifier::useImageMask(const VisualElement *element, const Graphics::ManagedSurface &mask)` |
| Added | [plugin/ftts.cpp:658](../patches/engine/09-fairy-tale.patch#L642) | `FTTS` | `MiniscriptInstructionOutcome SparkleModifier::writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &result, const Common::String &attrib)` |
| Changed | [plugin/ftts.cpp:616](../patches/engine/09-fairy-tale.patch#L601) | `FTTS` | `SparkleModifier::~SparkleModifier()` |
| Changed | [plugin/ftts.h:111](../patches/engine/09-fairy-tale.patch#L876) | `FTTS` | `class SparkleModifier : public Modifier, public IPostEffect`<br>Previously `class SparkleModifier : public Modifier` |
| Added | [plugin/ftts.h:138](../patches/engine/09-fairy-tale.patch#L894) | `FTTS::SparkleModifier` | `struct Particle { Common::Point point; int age = 0, radius = 0, hold = 0; }` |
| Added | [plugin/ftts.h:145](../patches/engine/09-fairy-tale.patch#L901) | `FTTS::SparkleModifier` | `Common::Array<Common::Point> _maskPoints` |
| Added | [plugin/ftts.h:146](../patches/engine/09-fairy-tale.patch#L902) | `FTTS::SparkleModifier` | `bool _maskReady = false` |
| Added | [plugin/ftts.h:144](../patches/engine/09-fairy-tale.patch#L900) | `FTTS::SparkleModifier` | `int32 _mode = 0` |
| Added | [plugin/ftts.h:143](../patches/engine/09-fairy-tale.patch#L899) | `FTTS::SparkleModifier` | `Particle _particles[5]` |
| Added | [plugin/ftts.h:148](../patches/engine/09-fairy-tale.patch#L904) | `FTTS::SparkleModifier` | `int32 _rate = 0, _radiusMin = 0, _radiusMax = 0, _lifeMin = 0, _lifeMax = 0` |
| Added | [plugin/ftts.h:149](../patches/engine/09-fairy-tale.patch#L905) | `FTTS::SparkleModifier` | `Runtime *_runtime = nullptr` |
| Added | [plugin/ftts.h:147](../patches/engine/09-fairy-tale.patch#L903) | `FTTS::SparkleModifier` | `Event _start, _stop` |
| Added | [plugin/ftts.h:150](../patches/engine/09-fairy-tale.patch#L906) | `FTTS::SparkleModifier` | `Common::SharedPtr<ScheduledEvent> _timer` |
| Added | [plugin/ftts.h:142](../patches/engine/09-fairy-tale.patch#L898) | `FTTS::SparkleModifier` | `int32 *property(const Common::String &attrib)` |
| Added | [plugin/ftts.h:117](../patches/engine/09-fairy-tale.patch#L882) | `FTTS::SparkleModifier` | `bool readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib) override` |
| Added | [plugin/ftts.h:119](../patches/engine/09-fairy-tale.patch#L884) | `FTTS::SparkleModifier` | `void renderPostEffect(Graphics::ManagedSurface &surface) const override` |
| Added | [plugin/ftts.h:136](../patches/engine/09-fairy-tale.patch#L892) | `FTTS::SparkleModifier` | `void tick(Runtime *runtime)` |
| Added | [plugin/ftts.h:116](../patches/engine/09-fairy-tale.patch#L881) | `FTTS::SparkleModifier` | `bool useImageMask(const VisualElement *element, const Graphics::ManagedSurface &mask) override` |
| Added | [plugin/ftts.h:118](../patches/engine/09-fairy-tale.patch#L883) | `FTTS::SparkleModifier` | `MiniscriptInstructionOutcome writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &result, const Common::String &attrib) override` |
| Changed | [plugin/ftts_data.cpp:71](../patches/engine/09-fairy-tale.patch#L972) | `Data::FTTS` | `DataReadErrorCode SparkleModifier::load(PlugIn &plugIn, const PlugInModifier &prefix, DataReader &reader)` |
| Added | [plugin/ftts_data.h:77](../patches/engine/09-fairy-tale.patch#L1047) | `Data::FTTS::SparkleModifier` | `PlugInTypeTaggedValue lifeMax` |
| Added | [plugin/ftts_data.h:76](../patches/engine/09-fairy-tale.patch#L1046) | `Data::FTTS::SparkleModifier` | `PlugInTypeTaggedValue lifeMin` |
| Added | [plugin/ftts_data.h:72](../patches/engine/09-fairy-tale.patch#L1042) | `Data::FTTS::SparkleModifier` | `PlugInTypeTaggedValue mode` |
| Added | [plugin/ftts_data.h:75](../patches/engine/09-fairy-tale.patch#L1045) | `Data::FTTS::SparkleModifier` | `PlugInTypeTaggedValue radiusMax` |
| Added | [plugin/ftts_data.h:74](../patches/engine/09-fairy-tale.patch#L1044) | `Data::FTTS::SparkleModifier` | `PlugInTypeTaggedValue radiusMin` |
| Added | [plugin/ftts_data.h:73](../patches/engine/09-fairy-tale.patch#L1043) | `Data::FTTS::SparkleModifier` | `PlugInTypeTaggedValue rate` |
| Added | [plugin/ftts_data.h:70](../patches/engine/09-fairy-tale.patch#L1040) | `Data::FTTS::SparkleModifier` | `PlugInTypeTaggedValue start` |
| Added | [plugin/ftts_data.h:71](../patches/engine/09-fairy-tale.patch#L1041) | `Data::FTTS::SparkleModifier` | `PlugInTypeTaggedValue stop` |
| Removed | [plugin/ftts_data.h:56](../patches/engine/09-fairy-tale.patch#L1032) | `Data::FTTS::SparkleModifier` | `PlugInTypeTaggedValue unknown1Event` |
| Removed | [plugin/ftts_data.h:57](../patches/engine/09-fairy-tale.patch#L1033) | `Data::FTTS::SparkleModifier` | `PlugInTypeTaggedValue unknown2Event` |
| Removed | [plugin/ftts_data.h:58](../patches/engine/09-fairy-tale.patch#L1034) | `Data::FTTS::SparkleModifier` | `PlugInTypeTaggedValue unknown3Int` |
| Removed | [plugin/ftts_data.h:59](../patches/engine/09-fairy-tale.patch#L1035) | `Data::FTTS::SparkleModifier` | `PlugInTypeTaggedValue unknown4Int` |
| Removed | [plugin/ftts_data.h:60](../patches/engine/09-fairy-tale.patch#L1036) | `Data::FTTS::SparkleModifier` | `PlugInTypeTaggedValue unknown5Int` |
| Removed | [plugin/ftts_data.h:61](../patches/engine/09-fairy-tale.patch#L1037) | `Data::FTTS::SparkleModifier` | `PlugInTypeTaggedValue unknown6Int` |
| Removed | [plugin/ftts_data.h:62](../patches/engine/09-fairy-tale.patch#L1038) | `Data::FTTS::SparkleModifier` | `PlugInTypeTaggedValue unknown7Int` |
| Removed | [plugin/ftts_data.h:63](../patches/engine/09-fairy-tale.patch#L1039) | `Data::FTTS::SparkleModifier` | `PlugInTypeTaggedValue unknown8Int` |
| Added | [runtime.h:2506](../patches/engine/01-runtime.patch#L3303) | `IPostEffect` | `virtual bool useImageMask(const VisualElement *element, const Graphics::ManagedSurface &mask)` |

## Painter and writable cels

Read the Windows revision 1 brush table. Select paintbrush by name or index and sourcepane by one-based number. During a drag copy masked pixels from a horizontal color pane into the element’s private canvas. A write to paintEntirePane queues a one-based source pane for the next rendered cel. Copy the complete viewport without changing the brush or the selected paint color. Ignore out-of-range panes.

**Regression** - Choose red in Painting and drag over the portrait. Look for shaded red under the brush and intact source pixels.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [runtime.h:2968](../patches/engine/01-runtime.patch#L3437) | `VisualElement` | `virtual void queuePaintPane(int32 pane)` |
| Added | [elements.h:243](../patches/engine/06-elements-and-rendering.patch#L2028) | `MToonElement` | `void queuePaintPane(int32 pane) override` |
| Added | [elements.h:344](../patches/engine/06-elements-and-rendering.patch#L2074) | `MToonElement` | `int32 _pendingPaintPane = 0` |
| Added | [plugin/hoologic.cpp:820](../patches/engine/04-hoologic.patch#L672) | `Hoologic` | `MiniscriptInstructionOutcome PainterModifier::paintEntirePane(MiniscriptThread *thread, const DynamicValue &value)` |
| Added | [plugin/hoologic.h:245](../patches/engine/04-hoologic.patch#L900) | `Hoologic::PainterModifier` | `MiniscriptInstructionOutcome paintEntirePane(MiniscriptThread *thread, const DynamicValue &value)` |
| Added | [elements.cpp:2124](../patches/engine/06-elements-and-rendering.patch#L862) | - | `Graphics::ManagedSurface *MToonElement::getPaintCanvas(const Graphics::ManagedSurface *&source)` |
| Added | [elements.h:345](../patches/engine/06-elements-and-rendering.patch#L2075) | `MToonElement` | `Common::SharedPtr<Graphics::ManagedSurface> _paintCanvas` |
| Added | [elements.h:244](../patches/engine/06-elements-and-rendering.patch#L2029) | `MToonElement` | `Graphics::ManagedSurface *getPaintCanvas(const Graphics::ManagedSurface *&source) override` |
| Changed | [plugin/hoologic.cpp:851](../patches/engine/04-hoologic.patch#L705) | `Hoologic` | `VThreadState PainterModifier::consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| Changed | [plugin/hoologic.cpp:886](../patches/engine/04-hoologic.patch#L740) | `Hoologic` | `void PainterModifier::disable(Runtime *runtime)` |
| Changed | [plugin/hoologic.cpp:798](../patches/engine/04-hoologic.patch#L651) | `Hoologic` | `bool PainterModifier::load(const PlugInModifierLoaderContext &context, const Data::Hoologic::PainterModifier &data)` |
| Changed | [plugin/hoologic.cpp:847](../patches/engine/04-hoologic.patch#L701) | `Hoologic` | `bool PainterModifier::respondsToEvent(const Event &evt) const` |
| Added | [plugin/hoologic.cpp:833](../patches/engine/04-hoologic.patch#L685) | `Hoologic` | `MiniscriptInstructionOutcome PainterModifier::setBrush(MiniscriptThread *thread, const DynamicValue &value)` |
| Added | [plugin/hoologic.cpp:808](../patches/engine/04-hoologic.patch#L660) | `Hoologic` | `MiniscriptInstructionOutcome PainterModifier::writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &result, const Common::String &attrib)` |
| Added | [plugin/hoologic.h:263](../patches/engine/04-hoologic.patch#L911) | `Hoologic::PainterModifier` | `int32 _brush = 1, _pane = 1` |
| Added | [plugin/hoologic.h:261](../patches/engine/04-hoologic.patch#L909) | `Hoologic::PainterModifier` | `Common::Array<Data::Hoologic::PainterModifier::Brush> _brushes` |
| Added | [plugin/hoologic.h:265](../patches/engine/04-hoologic.patch#L913) | `Hoologic::PainterModifier` | `Common::Point _last` |
| Added | [plugin/hoologic.h:264](../patches/engine/04-hoologic.patch#L912) | `Hoologic::PainterModifier` | `bool _painting = false` |
| Added | [plugin/hoologic.h:262](../patches/engine/04-hoologic.patch#L910) | `Hoologic::PainterModifier` | `Event _start, _stop` |
| Added | [plugin/hoologic.h:246](../patches/engine/04-hoologic.patch#L901) | `Hoologic::PainterModifier` | `MiniscriptInstructionOutcome setBrush(MiniscriptThread *thread, const DynamicValue &value)` |
| Added | [plugin/hoologic.h:244](../patches/engine/04-hoologic.patch#L899) | `Hoologic::PainterModifier` | `MiniscriptInstructionOutcome writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &result, const Common::String &attrib) override` |
| Changed | [plugin/hoologic_data.cpp:102](../patches/engine/04-hoologic.patch#L969) | `Data::Hoologic` | `DataReadErrorCode PainterModifier::load(PlugIn &plugIn, const PlugInModifier &prefix, DataReader &reader)` |
| Added | [plugin/hoologic_data.h:116](../patches/engine/04-hoologic.patch#L1013) | `Data::Hoologic::PainterModifier` | `struct Brush { uint16 id, y, x; uint16 rows[16]; Common::String name; }` |
| Added | [plugin/hoologic_data.h:122](../patches/engine/04-hoologic.patch#L1019) | `Data::Hoologic::PainterModifier` | `Common::Array<Brush> brushes` |
| Added | [plugin/hoologic_data.h:121](../patches/engine/04-hoologic.patch#L1018) | `Data::Hoologic::PainterModifier` | `PlugInTypeTaggedValue start, stop, tool, pane, skip, drawFirst, color, enabled` |
| Added | [runtime.h:2969](../patches/engine/01-runtime.patch#L3438) | `VisualElement` | `virtual Graphics::ManagedSurface *getPaintCanvas(const Graphics::ManagedSurface *&source)` |

## On-demand sound selection

Resolve a catalogued sound on assignment even if its stream has yet to load. Reject a missing or mistyped asset.

**Regression** - Start Trivia and verify the question sound loads before the answers.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [elements.cpp:3737](../patches/engine/06-elements-and-rendering.patch#L1972) | - | `MiniscriptInstructionOutcome SoundElement::scriptSetAsset(MiniscriptThread *thread, const DynamicValue &value)` |
| Changed | [runtime.cpp:9089](../patches/engine/01-runtime.patch#L2340) | - | `void Project::forceLoadAsset(uint32 assetID, Common::Array<Common::SharedPtr<Asset> > &outHoldAssets)` |

## Missing host animation range

Install the Windows Fairy Tale range lookup on that boot ID only. Prefer real labels. On a miss, consult the scoped alias. Windows accepts a known group-3 label with no matching marker without moving the animation. Unknown project labels and absent metadata still fail. See [the ID lookup](labels-and-numbers.md#a-real-label-with-no-marker).

**Regression** - Open Set Builder and check the host requests chesttap. Leave unrelated unknown ranges unresolved.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [elements.cpp:2733](../patches/engine/06-elements-and-rendering.patch#L1293) | - | `MiniscriptInstructionOutcome MToonElement::scriptSetRangeTyped(MiniscriptThread *thread, const Label &label)` |
| Added | [hacks.cpp:85](../patches/engine/07-game-quirks.patch#L21) | `HackSuites` | `void addFairyTaleQuirks(const MTropolisGameDescription &desc, Hacks &hacks)` |
| Added | [hacks.h:58](../patches/engine/07-game-quirks.patch#L244) | `GameQuirks` | `const char *(*rangeAlias)(uint32, const Common::String &) = nullptr` |
| Added | [hacks.h:112](../patches/engine/07-game-quirks.patch#L272) | `HackSuites` | `void addFairyTaleQuirks(const MTropolisGameDescription &desc, Hacks &hacks)` |

## Scrolled media and viewport geometry

Keep scrolloffset separate from position. Apply directional commands with a default distance of 20. Intersect the shifted media with its authored viewport and the visible area. A large cel can supply several tiles.

**Regression** - Hold the forest edge to reach the house. In Jigsaw check six distinct cropped tiles and drag them to completion.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [elements.cpp:1823](../patches/engine/06-elements-and-rendering.patch#L671) | - | `MToonElement::MToonElement()` |
| Changed | [elements.cpp:1828](../patches/engine/06-elements-and-rendering.patch#L680) | - | `MToonElement::MToonElement(const MToonElement &other)` |
| Changed | [elements.cpp:1842](../patches/engine/06-elements-and-rendering.patch#L690) | - | `bool MToonElement::load(ElementLoaderContext &context, const Data::MToonElement &data)` |
| Added | [elements.cpp:1541](../patches/engine/06-elements-and-rendering.patch#L414) | - | `static bool clipScrolledMedia(Common::Rect &src, Common::Rect &dst, Common::Point offset, Common::Rect clip, const Common::Rect &canvas, Common::Point origin)` |
| Added | [elements.h:346](../patches/engine/06-elements-and-rendering.patch#L2076) | `MToonElement` | `Common::Rect _mediaSize` |
| Changed | [runtime.cpp:10270](../patches/engine/01-runtime.patch#L2568) | - | `VThreadState VisualElement::asyncConsumeCommand(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| Changed | [runtime.cpp:10449](../patches/engine/01-runtime.patch#L2605) | - | `bool VisualElement::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |
| Added | [runtime.h:3090](../patches/engine/01-runtime.patch#L3486) | `VisualElement` | `Common::Point _scrollOffset` |

## Hoo Logic modifier keys

The stateless revision-zero KeyState modifier reads current input flags on demand. Its Windows aliases are shift, option or alt, and control or command. Return a Boolean and delegate unrelated names to Modifier. Macintosh key mappings are unverified.

**Regression** - Architecture. Place a tile, drag it again and verify setOffVars gets past keys.option and leaves the original in the new location. Check held Alt duplication separately.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [plugin/hoologic.cpp:910](../patches/engine/04-hoologic.patch#L748) | `Hoologic` | `bool KeyStateModifier::load(const PlugInModifierLoaderContext &context, const Data::Hoologic::KeyStateModifier &data)` |
| Added | [plugin/hoologic.cpp:914](../patches/engine/04-hoologic.patch#L751) | `Hoologic` | `bool KeyStateModifier::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |
| Added | [plugin/hoologic.h:277](../patches/engine/04-hoologic.patch#L922) | `Hoologic::KeyStateModifier` | `bool readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib) override` |

## Hoo Logic picture export

Export a prompted picture with no destination or a self-reference to an unused target-image-NNNN.bmp. Print uses target-print-NNNN.pdf. If pixels are pending, composite the scene before the script can move its temporary page. Both paths use SaveFileManager, stop at 9999 and report failure. Named notebook paths retain their existing behavior.

**Regression** - Architecture. Choose the camera, disk and OK twice with a changed design. Decode both BMPs, check the first remains intact and verify no tool palette is included. Cancel must create no file.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/hoologic.cpp:648](../patches/engine/04-hoologic.patch#L537) | `Hoologic` | `static void exportBitmap(Runtime *runtime, BitmapSlot &slot, bool print, int orientation = 0, bool fit = false)` |
| Added | [plugin/hoologic.h:203](../patches/engine/04-hoologic.patch#L872) | `Hoologic::SaveBitmapModifier` | `bool _exportImage = false` |

## Element Zoom and Iris

Pass Runtime through activation, tick and completion to select the Windows implementation. Clamp the current step and reverse conceal progress. Scale each edge about the integer midpoint of the destination, truncating distances separately. Image and mToon rendering use the resulting rectangle without moving the element. For rectangular Iris, scale the source and map the cropped edges into the full destination. Windows BASIC 1.x uses this same path for Oval Iris. Zero total steps selects the identity. Operate on local rectangles before scroll clipping. See [the mask controls](timer-poll.md#the-mask).

**Regression** - Architecture. In buttons on, check Credits at 8/20 covers [79,365,146,393) and at 20/20 covers [28,344,197,415). Check Help and Quit reach full size too. World Broke. Wear both masks, check the 4/8 crop, Hide and completion.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [modifiers.cpp:1783](../patches/engine/03-modifiers-and-saves.patch#L351) | - | `VThreadState ElementTransitionModifier::consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| Changed | [modifiers.cpp:1850](../patches/engine/03-modifiers-and-saves.patch#L360) | - | `void ElementTransitionModifier::continueTransition(Runtime *runtime)` |
| Changed | [modifiers.cpp:1872](../patches/engine/03-modifiers-and-saves.patch#L369) | - | `void ElementTransitionModifier::completeTransition(Runtime *runtime)` |
| Changed | [modifiers.h:661](../patches/engine/03-modifiers-and-saves.patch#L685) | `ElementTransitionModifier` | `void setTransitionProgress(Runtime *runtime, uint32 step, uint32 maxSteps)`<br>Previously `void setTransitionProgress(uint32 steps, uint32 maxSteps)` |
| Changed | [modifiers.cpp:1890](../patches/engine/03-modifiers-and-saves.patch#L374) | - | `void ElementTransitionModifier::setTransitionProgress(Runtime *runtime, uint32 step, uint32 maxSteps)`<br>Previously `void ElementTransitionModifier::setTransitionProgress(uint32 step, uint32 maxSteps)` |
| Added | [runtime.cpp:9992](../patches/engine/01-runtime.patch#L2450) | - | `void VisualElementTransitionProperties::applyGeometry(Common::Rect &source, Common::Rect &dest) const` |
| Added | [runtime.cpp:9985](../patches/engine/01-runtime.patch#L2443) | - | `void VisualElementTransitionProperties::setGeometry(uint32 step, uint32 steps, bool iris)` |
| Added | [runtime.h:2828](../patches/engine/01-runtime.patch#L3406) | `VisualElementTransitionProperties` | `bool _iris = false` |
| Added | [runtime.h:2826](../patches/engine/01-runtime.patch#L3404) | `VisualElementTransitionProperties` | `uint32 _geometryStep = 1` |
| Added | [runtime.h:2827](../patches/engine/01-runtime.patch#L3405) | `VisualElementTransitionProperties` | `uint32 _geometrySteps = 1` |
| Added | [runtime.h:2820](../patches/engine/01-runtime.patch#L3398) | `VisualElementTransitionProperties` | `void applyGeometry(Common::Rect &source, Common::Rect &dest) const` |
| Added | [runtime.h:2819](../patches/engine/01-runtime.patch#L3397) | `VisualElementTransitionProperties` | `void setGeometry(uint32 step, uint32 steps, bool iris)` |

## Printable bitmap pages

Link and visit the source variable, match the authored event and honor the extra confirmation. Write a one-page RGB PDF using the runtime palette for indexed images. Support centered pages with automatic, portrait or landscape orientation and optional fit. Letter size and 96 dpi are portable defaults. No host printer is accessed.

**Regression** - Architecture and Fairy Tale. Confirm Print, decode the resulting page and compare its image with the separate BMP. Test a painted frame as well as a stage. Cancel must leave existing files untouched.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [plugin/hoologic.cpp:761](../patches/engine/04-hoologic.patch#L633) | `Hoologic` | `VThreadState PrintBitmapModifier::consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| Added | [plugin/hoologic.cpp:733](../patches/engine/04-hoologic.patch#L603) | `Hoologic` | `void PrintBitmapModifier::linkInternalReferences(ObjectLinkingScope *scope)` |
| Changed | [plugin/hoologic.cpp:741](../patches/engine/04-hoologic.patch#L612) | `Hoologic` | `bool PrintBitmapModifier::load(const PlugInModifierLoaderContext &context, const Data::Hoologic::PrintBitmapModifier &data)` |
| Changed | [plugin/hoologic.cpp:757](../patches/engine/04-hoologic.patch#L629) | `Hoologic` | `bool PrintBitmapModifier::respondsToEvent(const Event &evt) const` |
| Added | [plugin/hoologic.cpp:737](../patches/engine/04-hoologic.patch#L607) | `Hoologic` | `void PrintBitmapModifier::visitInternalReferences(IStructuralReferenceVisitor *visitor)` |
| Added | [plugin/hoologic.cpp:595](../patches/engine/04-hoologic.patch#L484) | `Hoologic` | `static bool writePrintPage(Common::WriteStream &out, const Graphics::ManagedSurface &image, const byte *palette, int orientation, bool fit)` |
| Added | [plugin/hoologic.h:230](../patches/engine/04-hoologic.patch#L886) | `Hoologic::PrintBitmapModifier` | `Event _applyWhen` |
| Added | [plugin/hoologic.h:231](../patches/engine/04-hoologic.patch#L887) | `Hoologic::PrintBitmapModifier` | `VarReference _bitmap` |
| Added | [plugin/hoologic.h:233](../patches/engine/04-hoologic.patch#L889) | `Hoologic::PrintBitmapModifier` | `bool _fit = false` |
| Added | [plugin/hoologic.h:234](../patches/engine/04-hoologic.patch#L890) | `Hoologic::PrintBitmapModifier` | `int32 _orientation = 0` |
| Added | [plugin/hoologic.h:232](../patches/engine/04-hoologic.patch#L888) | `Hoologic::PrintBitmapModifier` | `bool _prompt = false` |
| Added | [plugin/hoologic.h:226](../patches/engine/04-hoologic.patch#L882) | `Hoologic::PrintBitmapModifier` | `void linkInternalReferences(ObjectLinkingScope *scope) override` |
| Added | [plugin/hoologic.h:227](../patches/engine/04-hoologic.patch#L883) | `Hoologic::PrintBitmapModifier` | `void visitInternalReferences(IStructuralReferenceVisitor *visitor) override` |

## Journal line access

Store editable and expose linecount. Advance past each carriage return before reading or replacing the next one-based line. The flag alone does not implement native editing.

**Regression** - Write two lines in Diary. Replace only line two and read both back.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [elements.cpp:3390](../patches/engine/06-elements-and-rendering.patch#L1920) | - | `bool TextLabelElement::findLineRange(size_t lineIndex, uint32 &outStartPos, uint32 &outEndPos) const` |
| Changed | [elements.cpp:2826](../patches/engine/06-elements-and-rendering.patch#L1346) | - | `bool TextLabelElement::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |
| Changed | [elements.cpp:2880](../patches/engine/06-elements-and-rendering.patch#L1376) | - | `MiniscriptInstructionOutcome TextLabelElement::writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &writeProxy, const Common::String &attrib)` |
| Added | [elements.h:415](../patches/engine/06-elements-and-rendering.patch#L2119) | `TextLabelElement` | `bool _editable = false` |

## Keyboard control characters

Encode printable keys as Windows-1252 in Windows projects and Mac Roman otherwise. Supply Backspace, Return and Escape as bytes 8, 13 and 27, and Windows keypad Enter as 3. On Windows runtime 1.1.2, queue a [second keyboard messenger traversal](keyboard-dispatch.md) for Backspace, Return and keypad Enter down or repeat without Ctrl or Alt when no text editor owns input. Each pass discovers listeners anew. Runtime::runFrame forwards only the physical event to raw subscribers. Key up stays single.

**Regression** - Fairy Tale journal. Type abc, Backspace, d, Return, ef. Check abd and ef on separate lines after reopening. On Maisy 2.0 require one Return at 3069. Check raw editable fields delete once.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [runtime.cpp:137](../patches/engine/01-runtime.patch#L21) | - | `void MainWindow::onKeyboardEvent(const Common::EventType evtType, bool repeat, const Common::KeyState &keyEvt)` |
| Added | [runtime.h:1514](../patches/engine/01-runtime.patch#L3154) | - | `enum OSEventType { kOSEventTypeMouseDown, kOSEventTypeMouseUp, kOSEventTypeMouseMove, kOSEventTypeKeyboard, kOSEventTypeKeyboardChar, kOSEventTypeAction, }` |
| Changed | [modifiers.cpp:2507](../patches/engine/03-modifiers-and-saves.patch#L479) | - | `bool KeyboardMessengerModifier::checkKeyEventTrigger(Runtime *runtime, Common::EventType evtType, bool repeat, const Common::KeyState &keyEvt, Common::String &outCharStr) const` |

## Project close notification

On the first close command queue Project Ended on the root and drain messages before quitting.

**Regression** - Quit through the game. Check 36140 saves the journal and a cold process restores both pages.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [runtime.cpp:8028](../patches/engine/01-runtime.patch#L1894) | - | `void Runtime::closeProject()` |

## AlienWriter and ACod

Decode the Windows revision-one envelope. Interpret ACod with bounded operands, local storage, an instruction limit and signed branches. Support assignment, AND, point fields, integer division, rounding and authored message flags for [Find the Word](find-the-word.md). Dispatch by descriptor name to engine objects, variable and indexed access, strings and author messages. The stop tag is parsed but synchronous execution leaves no pending task. See [AlienWriter](alienwriter.md).

**Regression** - Open the journal, type, wrap a word, deactivate, change spreads and return. Confirm two saved entries survive a cold launch.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/ftts.cpp:113](../patches/engine/09-fairy-tale.patch#L96) | `FTTS` | `class AlienExecution` |
| Added | [plugin/ftts.cpp:115](../patches/engine/09-fairy-tale.patch#L98) | `FTTS::AlienExecution` | `AlienExecution(Runtime *runtime, Modifier *owner, const Common::SharedPtr<MessageProperties> &msg)` |
| Added | [plugin/ftts.cpp:121](../patches/engine/09-fairy-tale.patch#L104) | `FTTS::AlienExecution` | `struct Argument { int slot = -1; DynamicValue literal; }` |
| Added | [plugin/ftts.cpp:130](../patches/engine/09-fairy-tale.patch#L113) | `FTTS::AlienExecution` | `Common::Array<Argument> _args` |
| Added | [plugin/ftts.cpp:129](../patches/engine/09-fairy-tale.patch#L112) | `FTTS::AlienExecution` | `Common::Array<DynamicValue> _locals` |
| Added | [plugin/ftts.cpp:127](../patches/engine/09-fairy-tale.patch#L110) | `FTTS::AlienExecution` | `Modifier *_owner` |
| Added | [plugin/ftts.cpp:126](../patches/engine/09-fairy-tale.patch#L109) | `FTTS::AlienExecution` | `Runtime *_runtime` |
| Added | [plugin/ftts.cpp:128](../patches/engine/09-fairy-tale.patch#L111) | `FTTS::AlienExecution` | `MiniscriptThread _thread` |
| Added | [plugin/ftts.cpp:256](../patches/engine/09-fairy-tale.patch#L239) | `FTTS` | `bool AlienExecution::access(RuntimeObject *object, Common::String attr, const DynamicValue &index, DynamicValue &value, bool writing)` |
| Added | [plugin/ftts.cpp:133](../patches/engine/09-fairy-tale.patch#L116) | `FTTS::AlienExecution` | `bool access(RuntimeObject *object, Common::String attr, const DynamicValue &index, DynamicValue &value, bool writing)` |
| Added | [plugin/ftts.cpp:274](../patches/engine/09-fairy-tale.patch#L257) | `FTTS` | `bool AlienExecution::invoke(const Common::String &name, uint count)` |
| Added | [plugin/ftts.cpp:132](../patches/engine/09-fairy-tale.patch#L115) | `FTTS::AlienExecution` | `bool invoke(const Common::String &name, uint count)` |
| Added | [plugin/ftts.cpp:136](../patches/engine/09-fairy-tale.patch#L119) | `FTTS` | `bool AlienExecution::run(const Common::Array<byte> &code)` |
| Added | [plugin/ftts.cpp:118](../patches/engine/09-fairy-tale.patch#L101) | `FTTS::AlienExecution` | `bool run(const Common::Array<byte> &code)` |
| Added | [plugin/ftts.cpp:454](../patches/engine/09-fairy-tale.patch#L437) | `FTTS` | `VThreadState AlienWriterModifier::consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| Added | [plugin/ftts.cpp:98](../patches/engine/09-fairy-tale.patch#L81) | `FTTS` | `bool AlienWriterModifier::load(const PlugInModifierLoaderContext &context, const Data::FTTS::AlienWriterModifier &data)` |
| Added | [plugin/ftts.cpp:103](../patches/engine/09-fairy-tale.patch#L86) | `FTTS` | `bool AlienWriterModifier::respondsToEvent(const Event &evt) const` |
| Added | [plugin/ftts.cpp:107](../patches/engine/09-fairy-tale.patch#L90) | `FTTS` | `Common::SharedPtr<Modifier> AlienWriterModifier::shallowClone() const` |
| Changed | [plugin/ftts.cpp:794](../patches/engine/09-fairy-tale.patch#L781) | `FTTS` | `FTTSPlugIn::FTTSPlugIn()` |
| Changed | [plugin/ftts.cpp:804](../patches/engine/09-fairy-tale.patch#L791) | `FTTS` | `void FTTSPlugIn::registerModifiers(IPlugInModifierRegistrar *registrar) const` |
| Added | [plugin/ftts.h:54](../patches/engine/09-fairy-tale.patch#L822) | `FTTS` | `class AlienWriterModifier : public Modifier` |
| Added | [plugin/ftts.h:65](../patches/engine/09-fairy-tale.patch#L833) | `FTTS::AlienWriterModifier` | `Event _execute` |
| Added | [plugin/ftts.h:66](../patches/engine/09-fairy-tale.patch#L834) | `FTTS::AlienWriterModifier` | `Common::Array<byte> _program` |
| Added | [plugin/ftts.h:58](../patches/engine/09-fairy-tale.patch#L826) | `FTTS::AlienWriterModifier` | `VThreadState consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg) override` |
| Added | [plugin/ftts.h:61](../patches/engine/09-fairy-tale.patch#L829) | `FTTS::AlienWriterModifier` | `const char *debugGetTypeName() const override` |
| Added | [plugin/ftts.h:62](../patches/engine/09-fairy-tale.patch#L830) | `FTTS::AlienWriterModifier` | `void debugInspect(IDebugInspectionReport *report) const override` |
| Added | [plugin/ftts.h:59](../patches/engine/09-fairy-tale.patch#L827) | `FTTS::AlienWriterModifier` | `void disable(Runtime *runtime) override` |
| Added | [plugin/ftts.h:68](../patches/engine/09-fairy-tale.patch#L836) | `FTTS::AlienWriterModifier` | `const char *getDefaultName() const override` |
| Added | [plugin/ftts.h:56](../patches/engine/09-fairy-tale.patch#L824) | `FTTS::AlienWriterModifier` | `bool load(const PlugInModifierLoaderContext &context, const Data::FTTS::AlienWriterModifier &data)` |
| Added | [plugin/ftts.h:57](../patches/engine/09-fairy-tale.patch#L825) | `FTTS::AlienWriterModifier` | `bool respondsToEvent(const Event &evt) const override` |
| Added | [plugin/ftts.h:67](../patches/engine/09-fairy-tale.patch#L835) | `FTTS::AlienWriterModifier` | `Common::SharedPtr<Modifier> shallowClone() const override` |
| Added | [plugin/ftts.h:162](../patches/engine/09-fairy-tale.patch#L915) | `FTTS::FTTSPlugIn` | `PlugInModifierFactory<AlienWriterModifier, Data::FTTS::AlienWriterModifier> _alienWriterFactory` |
| Added | [plugin/ftts_data.cpp:36](../patches/engine/09-fairy-tale.patch#L931) | `Data::FTTS` | `DataReadErrorCode AlienWriterModifier::load(PlugIn &plugIn, const PlugInModifier &prefix, DataReader &reader)` |
| Added | [plugin/ftts_data.h:44](../patches/engine/09-fairy-tale.patch#L994) | `Data::FTTS` | `struct AlienWriterModifier : public PlugInModifierData` |
| Added | [plugin/ftts_data.h:48](../patches/engine/09-fairy-tale.patch#L998) | `Data::FTTS::AlienWriterModifier` | `DataReadErrorCode load(PlugIn &plugIn, const PlugInModifier &prefix, DataReader &reader) override` |
| Added | [plugin/ftts_data.h:46](../patches/engine/09-fairy-tale.patch#L996) | `Data::FTTS::AlienWriterModifier` | `Common::Array<byte> program` |
| Added | [plugin/ftts_data.h:45](../patches/engine/09-fairy-tale.patch#L995) | `Data::FTTS::AlienWriterModifier` | `PlugInTypeTaggedValue execute, stop` |
| Added | [runtime.cpp:9260](../patches/engine/01-runtime.patch#L2380) | - | `bool Project::findAuthorMessage(const Common::String &name, Event &event) const` |
| Added | [runtime.h:2582](../patches/engine/01-runtime.patch#L3337) | `Project` | `bool findAuthorMessage(const Common::String &name, Event &event) const` |

## Rubber band selection

Read the empty revision-zero modifier. Parent enable registers a post-effect and disable removes it. A type write selects a rectangle or one of two diagonals inside the visible owner on an indexed surface.

**Regression** - Hold a horizontal drag and a diagonal drag in [Find the Word](find-the-word.md). Check that release clears the outline and only a new match changes the tiles.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/ftts.cpp:47](../patches/engine/09-fairy-tale.patch#L30) | `FTTS` | `VThreadState RubberBandModifier::consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| Added | [plugin/ftts.cpp:57](../patches/engine/09-fairy-tale.patch#L40) | `FTTS` | `void RubberBandModifier::disable(Runtime *runtime)` |
| Added | [plugin/ftts.cpp:75](../patches/engine/09-fairy-tale.patch#L58) | `FTTS` | `void RubberBandModifier::renderPostEffect(Graphics::ManagedSurface &surface) const` |
| Added | [plugin/ftts.cpp:43](../patches/engine/09-fairy-tale.patch#L26) | `FTTS` | `bool RubberBandModifier::respondsToEvent(const Event &evt) const` |
| Added | [plugin/ftts.cpp:37](../patches/engine/09-fairy-tale.patch#L20) | `FTTS` | `Common::SharedPtr<Modifier> RubberBandModifier::shallowClone() const` |
| Added | [plugin/ftts.cpp:65](../patches/engine/09-fairy-tale.patch#L48) | `FTTS` | `MiniscriptInstructionOutcome RubberBandModifier::writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &result, const Common::String &attrib)` |
| Added | [plugin/ftts.cpp:33](../patches/engine/09-fairy-tale.patch#L16) | `FTTS` | `RubberBandModifier::~RubberBandModifier()` |
| Added | [plugin/ftts.h:161](../patches/engine/09-fairy-tale.patch#L914) | `FTTS::FTTSPlugIn` | `PlugInModifierFactory<RubberBandModifier, Data::FTTS::RubberBandModifier> _rubberBandFactory` |
| Added | [plugin/ftts.h:34](../patches/engine/09-fairy-tale.patch#L802) | `FTTS` | `class RubberBandModifier : public Modifier, public IPostEffect` |
| Added | [plugin/ftts.h:48](../patches/engine/09-fairy-tale.patch#L816) | `FTTS::RubberBandModifier` | `Runtime *_runtime = nullptr` |
| Added | [plugin/ftts.h:49](../patches/engine/09-fairy-tale.patch#L817) | `FTTS::RubberBandModifier` | `int32 _type = 0` |
| Added | [plugin/ftts.h:39](../patches/engine/09-fairy-tale.patch#L807) | `FTTS::RubberBandModifier` | `VThreadState consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg) override` |
| Added | [plugin/ftts.h:44](../patches/engine/09-fairy-tale.patch#L812) | `FTTS::RubberBandModifier` | `const char *debugGetTypeName() const override` |
| Added | [plugin/ftts.h:45](../patches/engine/09-fairy-tale.patch#L813) | `FTTS::RubberBandModifier` | `void debugInspect(IDebugInspectionReport *report) const override` |
| Added | [plugin/ftts.h:40](../patches/engine/09-fairy-tale.patch#L808) | `FTTS::RubberBandModifier` | `void disable(Runtime *runtime) override` |
| Added | [plugin/ftts.h:51](../patches/engine/09-fairy-tale.patch#L819) | `FTTS::RubberBandModifier` | `const char *getDefaultName() const override` |
| Added | [plugin/ftts.h:37](../patches/engine/09-fairy-tale.patch#L805) | `FTTS::RubberBandModifier` | `bool load(const PlugInModifierLoaderContext &context, const Data::FTTS::RubberBandModifier &data)` |
| Added | [plugin/ftts.h:41](../patches/engine/09-fairy-tale.patch#L809) | `FTTS::RubberBandModifier` | `void renderPostEffect(Graphics::ManagedSurface &surface) const override` |
| Added | [plugin/ftts.h:38](../patches/engine/09-fairy-tale.patch#L806) | `FTTS::RubberBandModifier` | `bool respondsToEvent(const Event &evt) const override` |
| Added | [plugin/ftts.h:50](../patches/engine/09-fairy-tale.patch#L818) | `FTTS::RubberBandModifier` | `Common::SharedPtr<Modifier> shallowClone() const override` |
| Added | [plugin/ftts.h:42](../patches/engine/09-fairy-tale.patch#L810) | `FTTS::RubberBandModifier` | `MiniscriptInstructionOutcome writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &result, const Common::String &attrib) override` |
| Added | [plugin/ftts.h:36](../patches/engine/09-fairy-tale.patch#L804) | `FTTS::RubberBandModifier` | `~RubberBandModifier()` |
| Added | [plugin/ftts_data.cpp:30](../patches/engine/09-fairy-tale.patch#L925) | `Data::FTTS` | `DataReadErrorCode RubberBandModifier::load(PlugIn &plugIn, const PlugInModifier &prefix, DataReader &reader)` |
| Added | [plugin/ftts_data.h:39](../patches/engine/09-fairy-tale.patch#L989) | `Data::FTTS` | `struct RubberBandModifier : public PlugInModifierData` |
| Added | [plugin/ftts_data.h:41](../patches/engine/09-fairy-tale.patch#L991) | `Data::FTTS::RubberBandModifier` | `DataReadErrorCode load(PlugIn &plugIn, const PlugInModifier &prefix, DataReader &reader) override` |

## Windows 2.0 records

Read extended headers and counted strings, the extra compound field and the kit revision repeated in nonempty payloads. Accept ObjRefP 3 and ListMod 5. Reject conflicting revisions.

**Regression** - King of Dragon Pass. Load project variables and check the initial clan name.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [data.cpp:1907](../patches/engine/02-script-and-data.patch#L82) | `Data` | `DataReadErrorCode CompoundVariableModifier::load(DataReader &reader)` |
| Changed | [data.cpp:1566](../patches/engine/02-script-and-data.patch#L55) | `Data` | `DataReadErrorCode DragMotionModifier::load(DataReader &reader)` |
| Changed | [data.cpp:1643](../patches/engine/02-script-and-data.patch#L64) | `Data` | `DataReadErrorCode ElementTransitionModifier::load(DataReader &reader)` |
| Changed | [data.cpp:1989](../patches/engine/02-script-and-data.patch#L106) | `Data` | `DataReadErrorCode FloatingPointVariableModifier::load(DataReader &reader)` |
| Changed | [data.cpp:2038](../patches/engine/02-script-and-data.patch#L133) | `Data` | `DataReadErrorCode PlugInModifier::load(DataReader &reader)` |
| Changed | [data.cpp:1976](../patches/engine/02-script-and-data.patch#L97) | `Data` | `DataReadErrorCode PointVariableModifier::load(DataReader &reader)` |
| Changed | [data.cpp:2002](../patches/engine/02-script-and-data.patch#L118) | `Data` | `DataReadErrorCode StringVariableModifier::load(DataReader &reader)` |
| Changed | [plugin/standard_data.cpp:85](../patches/engine/03-modifiers-and-saves.patch#L1083) | `Data::Standard` | `DataReadErrorCode ObjectReferenceVariableModifier::load(PlugIn &plugIn, const PlugInModifier &prefix, DataReader &reader)` |

## Embedded Windows palettes

Mask the Windows RLE format flag while retaining depth checks. Read 256 BGRx entries supplied with indexed frames or trailing image data. Apply on activation and mToon changes.

**Regression** - King of Dragon Pass. Inspect title buttons and questionnaire art.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [assets.cpp:374](../patches/engine/10-opal.patch#L7) | - | `void CachedMToon::loadRLEFrames(const Common::Array<uint8> &data)` |
| Changed | [assets.cpp:1004](../patches/engine/10-opal.patch#L34) | - | `const Common::SharedPtr<CachedImage> &ImageAsset::loadAndCacheImage(Runtime *runtime)` |
| Added | [assets.cpp:878](../patches/engine/10-opal.patch#L19) | - | `Common::SharedPtr<Palette> readWindowsAssetPalette(const byte *data)` |
| Added | [assets.h:253](../patches/engine/10-opal.patch#L59) | `CachedImage` | `Common::SharedPtr<Palette> embeddedPalette` |
| Added | [assets.h:247](../patches/engine/10-opal.patch#L53) | - | `Common::SharedPtr<Palette> readWindowsAssetPalette(const byte *data)` |
| Changed | [elements.cpp:1435](../patches/engine/06-elements-and-rendering.patch#L327) | - | `void ImageElement::activate()` |
| Changed | [elements.cpp:2064](../patches/engine/06-elements-and-rendering.patch#L838) | - | `void MToonElement::activate()` |
| Added | [elements.cpp:2054](../patches/engine/06-elements-and-rendering.patch#L821) | - | `void MToonElement::applyEmbeddedPalette()` |
| Added | [elements.h:277](../patches/engine/06-elements-and-rendering.patch#L2038) | `MToonElement` | `void applyEmbeddedPalette()` |

## Named MiniScript functions

Opcode 312 separates arguments. Opcode 1002 resolves a name and consumes counted arguments to return one value. StringLength counts bytes, DeleteString removes an inclusive position or range and FindStringRange returns one-based bounds or 0 to 0. See [examples](king-of-dragon-pass.md). For [Maisy](maisy.md#sets-and-lists), Word and Paragraph accept a one-based position or inclusive range then text. Negative positions count from the end. WordCount and ParagraphCount take the text alone. EqualStrings compares two strings with optional case sensitivity. Lowercase folds case. CharToAscii reads the first byte or zero. InsertString takes inserted text, destination text and a position before which to insert.

**Regression** - King of Dragon Pass. Backspace and type a new name, then click Play.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [miniscript.cpp:211](../patches/engine/02-script-and-data.patch#L250) | - | `class ArgumentSeparator : public MiniscriptInstruction` |
| Added | [miniscript.cpp:214](../patches/engine/02-script-and-data.patch#L253) | `ArgumentSeparator` | `MiniscriptInstructionOutcome execute(MiniscriptThread *) const override` |
| Added | [miniscript.cpp:238](../patches/engine/02-script-and-data.patch#L277) | - | `template<> bool MiniscriptInstructionLoader<NamedFunction>::loadInstruction(void *dest, uint32 instrFlags, Data::DataReader &reader, IMiniscriptInstructionParserFeedback &feedback)` |
| Changed | [miniscript.cpp:699](../patches/engine/02-script-and-data.patch#L504) | - | `SIMiniscriptInstructionFactory *MiniscriptParser::resolveOpcode(uint16 opcode)` |
| Added | [miniscript.cpp:528](../patches/engine/02-script-and-data.patch#L331) | - | `static bool readTextUnit(const Common::String &text, bool word, const DynamicValue *index, DynamicValue &result)` |
| Added | [miniscript.cpp:228](../patches/engine/02-script-and-data.patch#L267) | - | `class NamedFunction : public MiniscriptInstruction` |
| Added | [miniscript.cpp:230](../patches/engine/02-script-and-data.patch#L269) | `NamedFunction` | `NamedFunction(uint32 name, uint32 count)` |
| Added | [miniscript.cpp:235](../patches/engine/02-script-and-data.patch#L274) | `NamedFunction` | `uint32 _count` |
| Added | [miniscript.cpp:234](../patches/engine/02-script-and-data.patch#L273) | `NamedFunction` | `uint32 _name` |
| Added | [miniscript.cpp:590](../patches/engine/02-script-and-data.patch#L393) | - | `MiniscriptInstructionOutcome NamedFunction::execute(MiniscriptThread *thread) const` |
| Added | [miniscript.cpp:231](../patches/engine/02-script-and-data.patch#L270) | `NamedFunction` | `MiniscriptInstructionOutcome execute(MiniscriptThread *thread) const override` |

## Windows 2.0 integer arithmetic

For two integers in Windows 2.0, preserve the 32-bit result of addition, subtraction and multiplication. Integer division truncates toward zero and the integer remainder has the dividend's sign. Widen before signed division and use unsigned intermediates for wraparound. DivInt::roundsOperands requests floor(x + 0.5) on scalar operands before integer division. Reject invalid conversions and send a rounded zero divisor to the normal error path. Mixed or floating mod floors the floating quotient before subtracting the product. Ordinary division keeps a floating result.

**Regression** - [Div20 and the native arithmetic callback](reading-set.md#floating-operands-in-div-and-mod) and [Ints20](labels-and-numbers.md#integer-and-floating-results). Compare Maisy Train and Dragon Pass Food and Slaughter.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [miniscript.h:145](../patches/engine/02-script-and-data.patch#L984) | `MiniscriptInstructions::BinaryArithInstruction` | `virtual bool roundsOperands() const` |
| Added | [miniscript.h:180](../patches/engine/02-script-and-data.patch#L1011) | `MiniscriptInstructions::DivInt` | `bool roundsOperands() const override` |
| Changed | [miniscript.cpp:1098](../patches/engine/02-script-and-data.patch#L701) | `MiniscriptInstructions` | `MiniscriptInstructionOutcome Modulo::arithExecute(MiniscriptThread *thread, double &result, double left, double right) const` |
| Added | [miniscript.cpp:1027](../patches/engine/02-script-and-data.patch#L646) | `MiniscriptInstructions` | `bool Add::tryIntegerOp(int32 &result, int32 left, int32 right) const` |
| Changed | [miniscript.cpp:925](../patches/engine/02-script-and-data.patch#L615) | `MiniscriptInstructions` | `MiniscriptInstructionOutcome BinaryArithInstruction::execute(MiniscriptThread *thread) const` |
| Added | [miniscript.cpp:1075](../patches/engine/02-script-and-data.patch#L676) | `MiniscriptInstructions` | `bool DivInt::tryIntegerOp(int32 &result, int32 left, int32 right) const` |
| Added | [miniscript.cpp:1091](../patches/engine/02-script-and-data.patch#L690) | `MiniscriptInstructions` | `bool Modulo::tryIntegerOp(int32 &result, int32 left, int32 right) const` |
| Added | [miniscript.cpp:1047](../patches/engine/02-script-and-data.patch#L666) | `MiniscriptInstructions` | `bool Mul::tryIntegerOp(int32 &result, int32 left, int32 right) const` |
| Added | [miniscript.cpp:1037](../patches/engine/02-script-and-data.patch#L656) | `MiniscriptInstructions` | `bool Sub::tryIntegerOp(int32 &result, int32 left, int32 right) const` |
| Added | [miniscript.h:152](../patches/engine/02-script-and-data.patch#L991) | `MiniscriptInstructions::Add` | `bool tryIntegerOp(int32 &result, int32 left, int32 right) const override` |
| Added | [miniscript.h:146](../patches/engine/02-script-and-data.patch#L985) | `MiniscriptInstructions::BinaryArithInstruction` | `virtual bool tryIntegerOp(int32 &result, int32 left, int32 right) const` |
| Added | [miniscript.h:181](../patches/engine/02-script-and-data.patch#L1012) | `MiniscriptInstructions::DivInt` | `bool tryIntegerOp(int32 &result, int32 left, int32 right) const override` |
| Added | [miniscript.h:187](../patches/engine/02-script-and-data.patch#L1018) | `MiniscriptInstructions::Modulo` | `bool tryIntegerOp(int32 &result, int32 left, int32 right) const override` |
| Added | [miniscript.h:164](../patches/engine/02-script-and-data.patch#L1003) | `MiniscriptInstructions::Mul` | `bool tryIntegerOp(int32 &result, int32 left, int32 right) const override` |
| Added | [miniscript.h:158](../patches/engine/02-script-and-data.patch#L997) | `MiniscriptInstructions::Sub` | `bool tryIntegerOp(int32 &result, int32 left, int32 right) const override` |

## Text replacement and append

The 2.0 append attribute is a write target. Windows 2.0 shares conversion with animation marker lookup. Keep a decimal point on integral floats and spell Booleans true or false. Convert the value as for text assignment and add it to the current source string without a separator. Keep existing formatting on append and clear spans on replacement. Invalidate calculated text and redraw. Preserve the absence of this target in 1.x.

**Regression** - Run [CelOnce and CelLog](authoring-fixtures.md). Expect LogFL once and repeated FL respectively. Check that Log11 still uses text assignment in the earlier version.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [elements.cpp:3314](../patches/engine/06-elements-and-rendering.patch#L1843) | - | `MiniscriptInstructionOutcome TextLabelElement::scriptSetText(MiniscriptThread *thread, const DynamicValue &value)` |
| Added | [elements.cpp:2584](../patches/engine/06-elements-and-rendering.patch#L1179) | - | `static bool formatWindowsScalar(const DynamicValue &value, Common::String &text)` |
| Added | [elements.cpp:3318](../patches/engine/06-elements-and-rendering.patch#L1846) | - | `MiniscriptInstructionOutcome TextLabelElement::scriptAppend(MiniscriptThread *thread, const DynamicValue &value)` |
| Added | [elements.h:401](../patches/engine/06-elements-and-rendering.patch#L2105) | `TextLabelElement` | `MiniscriptInstructionOutcome scriptAppend(MiniscriptThread *thread, const DynamicValue &value)` |
| Added | [elements.cpp:3322](../patches/engine/06-elements-and-rendering.patch#L1850) | - | `MiniscriptInstructionOutcome TextLabelElement::scriptWriteText(MiniscriptThread *thread, const DynamicValue &value, bool append)` |
| Added | [elements.h:402](../patches/engine/06-elements-and-rendering.patch#L2106) | `TextLabelElement` | `MiniscriptInstructionOutcome scriptWriteText(MiniscriptThread *thread, const DynamicValue &value, bool append)` |

## Standalone Windows projects

An explicit main segment in a Windows boot script can run with no player EXE. In that case skip player and plug-in cursor resource discovery. Continue to load the named engine plug-ins. If executables exist, keep the original validation and selection rules.

**Regression** - Open each [cel control](authoring-fixtures.md) with the generic Windows target. Check that a missing startup file still fails and a normal game still loads its cursors.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [boot.cpp:3123](../patches/engine/10-opal.patch#L118) | - | `BootConfiguration bootProject(const MTropolisGameDescription &gameDesc)` |
| Changed | [boot.cpp:2552](../patches/engine/10-opal.patch#L99) | `Boot` | `void findWindowsPlayer(Common::Archive &fs, Common::Path &resolvedPath, PlayerType &resolvedPlayerType, bool allowMissing)`<br>Previously `void findWindowsPlayer(Common::Archive &fs, Common::Path &resolvedPath, PlayerType &resolvedPlayerType)` |

## Opal startup

Register for the Windows boot ID. Check server events and Mercury record sizes. Expose the platform, session preferences, writable name and indexed letter codes. Read a shared campaign per kit. HotText revision 4 validates tagged data, fonts, colors, runs, links and trailer. Links and styled text are inactive.

**Regression** - King of Dragon Pass. Compare edited name to stockade label, then open and close the spiral controls.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:5537](../patches/engine/10-opal.patch#L5714) | `Opal` | `class Component : public Modifier` |
| Added | [plugin/opal.cpp:6948](../patches/engine/10-opal.patch#L7125) | `Opal::Component` | `Common::String _type` |
| Added | [plugin/opal.cpp:5583](../patches/engine/10-opal.patch#L5760) | `Opal::Component` | `VThreadState consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg) override` |
| Added | [plugin/opal.cpp:6939](../patches/engine/10-opal.patch#L7116) | `Opal::Component` | `const char *debugGetTypeName() const override` |
| Added | [plugin/opal.cpp:5607](../patches/engine/10-opal.patch#L5784) | `Opal::Component` | `void disable(Runtime *) override` |
| Added | [plugin/opal.cpp:6947](../patches/engine/10-opal.patch#L7124) | `Opal::Component` | `const char *getDefaultName() const override` |
| Added | [plugin/opal.cpp:5539](../patches/engine/10-opal.patch#L5716) | `Opal::Component` | `bool load(const PlugInModifierLoaderContext &context, const ComponentData &data)` |
| Added | [plugin/opal.cpp:5801](../patches/engine/10-opal.patch#L5978) | `Opal::Component` | `bool readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib) override` |
| Added | [plugin/opal.cpp:6023](../patches/engine/10-opal.patch#L6200) | `Opal::Component` | `bool readAttributeIndexed(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib, const DynamicValue &index) override` |
| Added | [plugin/opal.cpp:5577](../patches/engine/10-opal.patch#L5754) | `Opal::Component` | `bool respondsToEvent(const Event &evt) const override` |
| Added | [plugin/opal.cpp:6942](../patches/engine/10-opal.patch#L7119) | `Opal::Component` | `Common::SharedPtr<Modifier> shallowClone() const override` |
| Added | [plugin/opal.cpp:6798](../patches/engine/10-opal.patch#L6975) | `Opal::Component` | `MiniscriptInstructionOutcome writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &result, const Common::String &attrib) override` |
| Added | [plugin/opal.cpp:6906](../patches/engine/10-opal.patch#L7083) | `Opal::Component` | `MiniscriptInstructionOutcome writeRefAttributeIndexed(MiniscriptThread *thread, DynamicValueWriteProxy &result, const Common::String &attrib, const DynamicValue &index) override` |
| Added | [plugin/opal.cpp:5423](../patches/engine/10-opal.patch#L5600) | `Opal` | `struct ComponentData : public Data::PlugInModifierData` |
| Added | [plugin/opal.cpp:5425](../patches/engine/10-opal.patch#L5602) | `Opal::ComponentData` | `Data::PlugInTypeTaggedValue enableWhen, disableWhen` |
| Added | [plugin/opal.cpp:5469](../patches/engine/10-opal.patch#L5646) | `Opal::ComponentData` | `Data::DataReadErrorCode load(PlugIn &, const Data::PlugInModifier &prefix, Data::DataReader &reader) override` |
| Added | [plugin/opal.cpp:5424](../patches/engine/10-opal.patch#L5601) | `Opal::ComponentData` | `Common::String type` |
| Added | [plugin/opal.cpp:6968](../patches/engine/10-opal.patch#L7145) | `Opal` | `class OpalPlugIn : public PlugIn` |
| Added | [plugin/opal.cpp:6971](../patches/engine/10-opal.patch#L7148) | `Opal::OpalPlugIn` | `OpalPlugIn()` |
| Added | [plugin/opal.cpp:6983](../patches/engine/10-opal.patch#L7160) | `Opal::OpalPlugIn` | `PlugInModifierFactory<Component, ComponentData> _factory` |
| Added | [plugin/opal.cpp:6976](../patches/engine/10-opal.patch#L7153) | `Opal::OpalPlugIn` | `void registerModifiers(IPlugInModifierRegistrar *registrar) const override` |
| Added | [plugin/opal.cpp:6994](../patches/engine/10-opal.patch#L7171) | `PlugIns` | `Common::SharedPtr<PlugIn> createOpal()` |
| Added | [plugins.h:43](../patches/engine/10-opal.patch#L7183) | `PlugIns` | `Common::SharedPtr<PlugIn> createOpal()` |

## World Manager return history

A true clearReturnList write empties the scene return list without changing the current scene or pending transitions. False is inert. Ignore the platform audio buffer requests because ScummVM manages its buffers.

**Regression** - Dragon Pass. Proceed from the stockade to Sacred Time and check ac84f8.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [runtime.cpp:8081](../patches/engine/01-runtime.patch#L1924) | - | `void Runtime::clearSceneReturnList()` |
| Added | [runtime.cpp:3390](../patches/engine/01-runtime.patch#L691) | - | `MiniscriptInstructionOutcome WorldManagerInterface::setClearReturnList(MiniscriptThread *thread, const DynamicValue &value)` |
| Added | [runtime.h:1622](../patches/engine/01-runtime.patch#L3170) | `Runtime` | `void clearSceneReturnList()` |
| Added | [runtime.h:2195](../patches/engine/01-runtime.patch#L3262) | `WorldManagerInterface` | `MiniscriptInstructionOutcome setClearReturnList(MiniscriptThread *thread, const DynamicValue &value)` |

## Opal founding snapshot and turns

Read the matched original default.Opal and plug-in tables. One kit owns the starting clan, ring slots, household counts, settlement cells, numeric OSL values and the eleven ticks per year. Apply part of the questionnaire on initialize. Advancing may prepare a random encounter but leaves future orders queued. AdvanceTurn runs the economy and commits the tick before evaluating any newly due program. See [the annual assessment](king-of-dragon-pass.md#two-bills-in-one-winter). See [limitations](king-of-dragon-pass.md#first-season).

**Regression** - King of Dragon Pass. Start with 773 people and allocate two points. Confirm a five point reserve in 1330 and two actions to Fire.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:2926](../patches/engine/10-opal.patch#L3103) | `Opal` | `struct Campaign` |
| Added | [plugin/opal.cpp:3173](../patches/engine/10-opal.patch#L3350) | `Opal::Campaign` | `byte active[100] = {}` |
| Added | [plugin/opal.cpp:3202](../patches/engine/10-opal.patch#L3379) | `Opal::Campaign` | `int32 allocated[12] = {}` |
| Added | [plugin/opal.cpp:3211](../patches/engine/10-opal.patch#L3388) | `Opal::Campaign` | `int32 answers[10] = {}` |
| Added | [plugin/opal.cpp:3172](../patches/engine/10-opal.patch#L3349) | `Opal::Campaign` | `byte blessings[100] = {}` |
| Added | [plugin/opal.cpp:3212](../patches/engine/10-opal.patch#L3389) | `Opal::Campaign` | `byte buildings[21][21] = {}` |
| Added | [plugin/opal.cpp:3176](../patches/engine/10-opal.patch#L3353) | `Opal::Campaign` | `int children = 0` |
| Added | [plugin/opal.cpp:3203](../patches/engine/10-opal.patch#L3380) | `Opal::Campaign` | `int clanType = 0` |
| Added | [plugin/opal.cpp:3209](../patches/engine/10-opal.patch#L3386) | `Opal::Campaign` | `int craftsmen = 0` |
| Added | [plugin/opal.cpp:3208](../patches/engine/10-opal.patch#L3385) | `Opal::Campaign` | `int farmers = 0` |
| Added | [plugin/opal.cpp:3193](../patches/engine/10-opal.patch#L3370) | `Opal::Campaign` | `Common::String forecast` |
| Added | [plugin/opal.cpp:3205](../patches/engine/10-opal.patch#L3382) | `Opal::Campaign` | `int fort = 0` |
| Added | [plugin/opal.cpp:3199](../patches/engine/10-opal.patch#L3376) | `Opal::Campaign` | `int goods = 0` |
| Added | [plugin/opal.cpp:3177](../patches/engine/10-opal.patch#L3354) | `Opal::Campaign` | `int households[6][4] = {}` |
| Added | [plugin/opal.cpp:3210](../patches/engine/10-opal.patch#L3387) | `Opal::Campaign` | `int hunters = 0` |
| Added | [plugin/opal.cpp:3188](../patches/engine/10-opal.patch#L3365) | `Opal::Campaign` | `int32 innerPatrol = 0` |
| Added | [plugin/opal.cpp:3204](../patches/engine/10-opal.patch#L3381) | `Opal::Campaign` | `int kingship = 0` |
| Added | [plugin/opal.cpp:3070](../patches/engine/10-opal.patch#L3247) | `Opal::Campaign` | `byte known[100] = {}` |
| Added | [plugin/opal.cpp:4227](../patches/engine/10-opal.patch#L4404) | `Opal::Campaign` | `bool load()` |
| Added | [plugin/opal.cpp:4885](../patches/engine/10-opal.patch#L5062) | `Opal::Campaign` | `bool loadSettlement()` |
| Added | [plugin/opal.cpp:3201](../patches/engine/10-opal.patch#L3378) | `Opal::Campaign` | `int32 magic = 0` |
| Added | [plugin/opal.cpp:3195](../patches/engine/10-opal.patch#L3372) | `Opal::Campaign` | `Common::String mood` |
| Added | [plugin/opal.cpp:3196](../patches/engine/10-opal.patch#L3373) | `Opal::Campaign` | `Common::String morale` |
| Added | [plugin/opal.cpp:3213](../patches/engine/10-opal.patch#L3390) | `Opal::Campaign` | `Common::String name` |
| Added | [plugin/opal.cpp:3207](../patches/engine/10-opal.patch#L3384) | `Opal::Campaign` | `int nobles = 0` |
| Added | [plugin/opal.cpp:3189](../patches/engine/10-opal.patch#L3366) | `Opal::Campaign` | `int32 outerPatrol = 0` |
| Added | [plugin/opal.cpp:3175](../patches/engine/10-opal.patch#L3352) | `Opal::Campaign` | `int population = 0` |
| Added | [plugin/opal.cpp:2933](../patches/engine/10-opal.patch#L3110) | `Opal::Campaign` | `int32 prefs[2] = {0, 3}` |
| Added | [plugin/opal.cpp:4225](../patches/engine/10-opal.patch#L4402) | `Opal::Campaign` | `bool ready = false` |
| Added | [plugin/opal.cpp:3214](../patches/engine/10-opal.patch#L3391) | `Opal::Campaign` | `Common::String recap` |
| Added | [plugin/opal.cpp:3178](../patches/engine/10-opal.patch#L3355) | `Opal::Campaign` | `int sick = 0` |
| Added | [plugin/opal.cpp:3071](../patches/engine/10-opal.patch#L3248) | `Opal::Campaign` | `byte spellMap[100] = {}` |
| Added | [plugin/opal.cpp:3073](../patches/engine/10-opal.patch#L3250) | `Opal::Campaign` | `uint32 templeMask = 0` |
| Added | [plugin/opal.cpp:2930](../patches/engine/10-opal.patch#L3107) | `Opal::Campaign` | `int tick = 0` |
| Added | [plugin/opal.cpp:3174](../patches/engine/10-opal.patch#L3351) | `Opal::Campaign` | `Common::String typeNames[3]` |
| Added | [plugin/opal.cpp:3194](../patches/engine/10-opal.patch#L3371) | `Opal::Campaign` | `Common::String typeText` |
| Added | [plugin/opal.cpp:3197](../patches/engine/10-opal.patch#L3374) | `Opal::Campaign` | `bool valid = false` |
| Added | [plugin/opal.cpp:3180](../patches/engine/10-opal.patch#L3357) | `Opal::Campaign` | `int32 variables[1411] = {}` |
| Added | [plugin/opal.cpp:3206](../patches/engine/10-opal.patch#L3383) | `Opal::Campaign` | `int warriors = 0` |
| Added | [plugin/opal.cpp:3179](../patches/engine/10-opal.patch#L3356) | `Opal::Campaign` | `int wounded = 0` |
| Added | [plugin/opal.cpp:6963](../patches/engine/10-opal.patch#L7140) | `Opal::Component` | `Common::SharedPtr<Campaign> _game` |
| Added | [plugin/opal.cpp:6964](../patches/engine/10-opal.patch#L7141) | `Opal::Component` | `int32 _temple = 0` |
| Added | [plugin/opal.cpp:6772](../patches/engine/10-opal.patch#L6949) | `Opal::Component` | `MiniscriptInstructionOutcome advanceTurn(MiniscriptThread *thread, const DynamicValue &value)` |
| Added | [plugin/opal.cpp:6755](../patches/engine/10-opal.patch#L6932) | `Opal::Component` | `MiniscriptInstructionOutcome advancing(MiniscriptThread *thread, const DynamicValue &value)` |
| Added | [plugin/opal.cpp:6309](../patches/engine/10-opal.patch#L6486) | `Opal::Component` | `MiniscriptInstructionOutcome initialize(MiniscriptThread *thread, const DynamicValue &value)` |
| Added | [plugin/opal.cpp:5760](../patches/engine/10-opal.patch#L5937) | `Opal::Component` | `bool readGroup(DynamicValue &result, const Common::String &attrib, int32 index)` |
| Added | [plugin/opal.cpp:5430](../patches/engine/10-opal.patch#L5607) | `Opal::ComponentData` | `Data::DataReadErrorCode loadHotText(Data::DataReader &reader, uint32 size)` |
| Added | [plugin/opal.cpp:6970](../patches/engine/10-opal.patch#L7147) | `Opal::OpalPlugIn` | `Common::SharedPtr<Campaign> game` |
| Added | [plugin/opal.cpp:6986](../patches/engine/10-opal.patch#L7163) | `Opal` | `static Common::SharedPtr<Campaign> getCampaign(PlugIn *kit)` |
| Added | [plugin/opal.cpp:5419](../patches/engine/10-opal.patch#L5596) | `Opal` | `static Common::SharedPtr<Campaign> getCampaign(PlugIn *kit)` |

## Opal land and herd projections

Expose writable resource fields to the shipped scripts. Harvest weights the three crop fractions with labor, blessings and magic. Herd income uses cattle, pigs and sheep. Hunting uses available hunters and wilderness. Only starting conditions are covered.

**Regression** - King of Dragon Pass. Drag wheat and cropland sliders. Check estimates change and an animal transaction credits food once.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:3185](../patches/engine/10-opal.patch#L3362) | `Opal::Campaign` | `int32 barley = 0` |
| Added | [plugin/opal.cpp:3198](../patches/engine/10-opal.patch#L3375) | `Opal::Campaign` | `int32 cattle = 0` |
| Added | [plugin/opal.cpp:3182](../patches/engine/10-opal.patch#L3359) | `Opal::Campaign` | `int32 cropland = 0` |
| Added | [plugin/opal.cpp:4537](../patches/engine/10-opal.patch#L4714) | `Opal::Campaign` | `int expectedHarvest() const` |
| Added | [plugin/opal.cpp:4542](../patches/engine/10-opal.patch#L4719) | `Opal::Campaign` | `int expectedHerds() const` |
| Added | [plugin/opal.cpp:4549](../patches/engine/10-opal.patch#L4726) | `Opal::Campaign` | `int expectedHunting() const` |
| Added | [plugin/opal.cpp:3200](../patches/engine/10-opal.patch#L3377) | `Opal::Campaign` | `int32 food = 0` |
| Added | [plugin/opal.cpp:4523](../patches/engine/10-opal.patch#L4700) | `Opal::Campaign` | `bool hasBlessing(int god, int spell, int benefit) const` |
| Added | [plugin/opal.cpp:3192](../patches/engine/10-opal.patch#L3369) | `Opal::Campaign` | `int32 horses = 0` |
| Added | [plugin/opal.cpp:3183](../patches/engine/10-opal.patch#L3360) | `Opal::Campaign` | `int32 pastures = 0` |
| Added | [plugin/opal.cpp:3191](../patches/engine/10-opal.patch#L3368) | `Opal::Campaign` | `int32 pigs = 0` |
| Added | [plugin/opal.cpp:3187](../patches/engine/10-opal.patch#L3364) | `Opal::Campaign` | `int32 rye = 0` |
| Added | [plugin/opal.cpp:3190](../patches/engine/10-opal.patch#L3367) | `Opal::Campaign` | `int32 sheep = 0` |
| Added | [plugin/opal.cpp:3186](../patches/engine/10-opal.patch#L3363) | `Opal::Campaign` | `int32 wheat = 0` |
| Added | [plugin/opal.cpp:3184](../patches/engine/10-opal.patch#L3361) | `Opal::Campaign` | `int32 wildland = 0` |
| Added | [plugin/opal.cpp:3072](../patches/engine/10-opal.patch#L3249) | `Opal::Campaign` | `int wildlandFloor = 0` |
| Added | [plugin/opal.cpp:5694](../patches/engine/10-opal.patch#L5871) | `Opal::Component` | `int32 *resource(const Common::String &attrib)` |

## Opal council generation and advice

Generate regular candidates from the matched Windows plug-in tables. Track one-based seat and person IDs, paired deities, age, portrait names and seven skills in hundredths. Select a provisional ring, count deity bonuses once and prepare limited advice per topic. The v2 asset.name lookup resolves a registered asset name. See [evidence and approximations](king-of-dragon-pass.md#council-and-advice).

**Regression** - King of Dragon Pass. Start twice, compare all seven faces, inspect the magic limits and click through the seats before and after Proceed. Verify the same people remain through Fire.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:2934](../patches/engine/10-opal.patch#L3111) | `Opal::Campaign` | `Council council` |
| Added | [plugin/opal.cpp:6301](../patches/engine/10-opal.patch#L6478) | `Opal::Component` | `MiniscriptInstructionOutcome selectAdvice(MiniscriptThread *thread, const DynamicValue &value)` |
| Added | [plugin/opal.cpp:84](../patches/engine/10-opal.patch#L261) | `Opal` | `struct Council` |
| Added | [plugin/opal.cpp:87](../patches/engine/10-opal.patch#L264) | `Opal::Council` | `Common::String advice[7]` |
| Added | [plugin/opal.cpp:280](../patches/engine/10-opal.patch#L457) | `Opal::Council` | `void advise(int scene, Common::RandomSource &random, int population, int cattle, int magic)` |
| Added | [plugin/opal.cpp:98](../patches/engine/10-opal.patch#L275) | `Opal::Council` | `Common::String fallback[5], health, morale, shortage[2], reserve, lowMagic` |
| Added | [plugin/opal.cpp:120](../patches/engine/10-opal.patch#L297) | `Opal::Council` | `void generate(Common::File &file, Common::RandomSource &random, int difficulty, int patron)` |
| Added | [plugin/opal.cpp:101](../patches/engine/10-opal.patch#L278) | `Opal::Council` | `int magicBonus(int category) const` |
| Added | [plugin/opal.cpp:86](../patches/engine/10-opal.patch#L263) | `Opal::Council` | `Common::Array<Person> members` |
| Added | [plugin/opal.cpp:99](../patches/engine/10-opal.patch#L276) | `Opal::Council` | `int ring[7] = {}` |
| Added | [plugin/opal.cpp:45](../patches/engine/10-opal.patch#L222) | `Opal` | `struct Person` |
| Added | [plugin/opal.cpp:71](../patches/engine/10-opal.patch#L248) | `Opal::Person` | `int age = 0` |
| Added | [plugin/opal.cpp:76](../patches/engine/10-opal.patch#L253) | `Opal::Person` | `int best = 0` |
| Added | [plugin/opal.cpp:75](../patches/engine/10-opal.patch#L252) | `Opal::Person` | `uint32 deities = 0` |
| Added | [plugin/opal.cpp:72](../patches/engine/10-opal.patch#L249) | `Opal::Person` | `int gender = 0` |
| Added | [plugin/opal.cpp:74](../patches/engine/10-opal.patch#L251) | `Opal::Person` | `int god = 0` |
| Added | [plugin/opal.cpp:79](../patches/engine/10-opal.patch#L256) | `Opal::Person` | `Common::String picture(char size) const` |
| Added | [plugin/opal.cpp:73](../patches/engine/10-opal.patch#L250) | `Opal::Person` | `int position = 0` |
| Added | [plugin/opal.cpp:77](../patches/engine/10-opal.patch#L254) | `Opal::Person` | `int skills[7] = {}` |

## Opal encounter preview

Read one counted OSL program from a random proposal or boot_param. Run bounded setup and selected answer paths on a copy. Handle static text, layout, active choices, partial advice, integer morale tests, two demographic increments and queued triggers. Commit supported changes and queue the original author messages. Sound elements expose catalog names to v2. An [unassigned sound](maisy.md#the-silent-reveal) returns null. Text labels expose fallback line height. See [supported paths](king-of-dragon-pass.md#encounter-playtest).

**Regression** - King of Dragon Pass. Request 646, compare both adoption outcomes, ask a question then decline. Unsupported responses must leave population unchanged.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [elements.cpp:3465](../patches/engine/06-elements-and-rendering.patch#L1948) | - | `bool SoundElement::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |
| Added | [plugin/opal.cpp:2935](../patches/engine/10-opal.patch#L3112) | `Opal::Campaign` | `Encounter encounter` |
| Added | [plugin/opal.cpp:2937](../patches/engine/10-opal.patch#L3114) | `Opal::Campaign` | `bool pending = false` |
| Added | [plugin/opal.cpp:2938](../patches/engine/10-opal.patch#L3115) | `Opal::Campaign` | `int preview = 0` |
| Added | [plugin/opal.cpp:6453](../patches/engine/10-opal.patch#L6630) | `Opal::Component` | `MiniscriptInstructionOutcome respond(MiniscriptThread *thread, const DynamicValue &value)` |
| Added | [plugin/opal.cpp:307](../patches/engine/10-opal.patch#L484) | `Opal` | `struct Encounter` |
| Added | [plugin/opal.cpp:637](../patches/engine/10-opal.patch#L814) | `Opal::Encounter` | `struct Advice { uint32 mask; uint level; uint type; uint ref; uint recommended; }` |
| Added | [plugin/opal.cpp:374](../patches/engine/10-opal.patch#L551) | `Opal::Encounter` | `struct Choice { uint16 target; uint number; Common::String label; }` |
| Added | [plugin/opal.cpp:644](../patches/engine/10-opal.patch#L821) | `Opal::Encounter` | `Common::Array<Advice> advice` |
| Added | [plugin/opal.cpp:648](../patches/engine/10-opal.patch#L825) | `Opal::Encounter` | `void assignAdvice(const Council &ringCouncil)` |
| Added | [plugin/opal.cpp:624](../patches/engine/10-opal.patch#L801) | `Opal::Encounter` | `int childDelta = 0` |
| Added | [plugin/opal.cpp:625](../patches/engine/10-opal.patch#L802) | `Opal::Encounter` | `int farmerDelta = 0` |
| Added | [plugin/opal.cpp:2820](../patches/engine/10-opal.patch#L2997) | `Opal::Encounter` | `static int height(const Common::String &text, int width)` |
| Added | [plugin/opal.cpp:381](../patches/engine/10-opal.patch#L558) | `Opal::Encounter` | `Common::String picture, music, caption, history` |
| Added | [plugin/opal.cpp:382](../patches/engine/10-opal.patch#L559) | `Opal::Encounter` | `int id = 0` |
| Added | [plugin/opal.cpp:1170](../patches/engine/10-opal.patch#L1347) | `Opal::Encounter` | `bool load(int number)` |
| Added | [plugin/opal.cpp:623](../patches/engine/10-opal.patch#L800) | `Opal::Encounter` | `int morale[3] = {}` |
| Added | [plugin/opal.cpp:622](../patches/engine/10-opal.patch#L799) | `Opal::Encounter` | `Common::String outcome` |
| Added | [plugin/opal.cpp:2827](../patches/engine/10-opal.patch#L3004) | `Opal::Encounter` | `bool read(DynamicValue &result, const Common::String &attrib, int index) const` |
| Added | [plugin/opal.cpp:1195](../patches/engine/10-opal.patch#L1372) | `Opal::Encounter` | `bool readText(uint ref, Common::String &out)` |
| Added | [plugin/opal.cpp:646](../patches/engine/10-opal.patch#L823) | `Opal::Encounter` | `uint recommendations[7] = {}` |
| Added | [plugin/opal.cpp:609](../patches/engine/10-opal.patch#L786) | `Opal::Encounter` | `int response = 0` |
| Added | [plugin/opal.cpp:610](../patches/engine/10-opal.patch#L787) | `Opal::Encounter` | `int resultCode = 0` |
| Added | [plugin/opal.cpp:1720](../patches/engine/10-opal.patch#L1897) | `Opal::Encounter` | `bool run(uint pc, Common::RandomSource *random = nullptr)` |
| Added | [plugin/opal.cpp:645](../patches/engine/10-opal.patch#L822) | `Opal::Encounter` | `Common::String speech[7]` |
| Added | [plugin/opal.cpp:383](../patches/engine/10-opal.patch#L560) | `Opal::Encounter` | `int variant = 0` |
| Added | [plugin/opal.cpp:379](../patches/engine/10-opal.patch#L556) | `Opal::Encounter` | `Common::Array<uint16> words` |

## Opal in-memory Saga

Load Ancient Lore and 1329 from default.Opal.txt. Append successful encounter history by year. Expose a carriage-return year index, page text and estimated page height. No file writes.

**Regression** - King of Dragon Pass. Compare the referral and adoption entries for 1330. Select Lore.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:4177](../patches/engine/10-opal.patch#L4354) | `Opal::Campaign` | `void appendHistory(int year, const Common::String &paragraph)` |
| Added | [plugin/opal.cpp:4174](../patches/engine/10-opal.patch#L4351) | `Opal::Campaign` | `static const int kFirstYear = 1328` |
| Added | [plugin/opal.cpp:4175](../patches/engine/10-opal.patch#L4352) | `Opal::Campaign` | `Common::Array<Common::String> saga` |

## Graphic overlays and Mercury timers

Let a modifier paint inside an empty graphic or over a scrolled image after the blit. TransMod clips and scrolls rows. Repeater schedules the serialized messenger with an initial delay, interval and cancellation event. See [the arrows](king-of-dragon-pass.md#from-a-word-in-the-file-to-a-name-on-screen).

**Regression** - King of Dragon Pass. Scroll six rows, release and verify Greenwing stays in row two and matches the selected details.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [elements.cpp:95](../patches/engine/06-elements-and-rendering.patch#L40) | - | `void GraphicElement::render(Window *window)` |
| Added | [plugin/opal.cpp:6956](../patches/engine/10-opal.patch#L7133) | `Opal::Component` | `int32 _color = 0` |
| Added | [plugin/opal.cpp:6952](../patches/engine/10-opal.patch#L7129) | `Opal::Component` | `uint _delay = 0, _interval = 0` |
| Added | [plugin/opal.cpp:6953](../patches/engine/10-opal.patch#L7130) | `Opal::Component` | `bool _initial = false` |
| Added | [plugin/opal.cpp:6957](../patches/engine/10-opal.patch#L7134) | `Opal::Component` | `int _scroll = 0` |
| Added | [plugin/opal.cpp:6950](../patches/engine/10-opal.patch#L7127) | `Opal::Component` | `MessengerSendSpec _send` |
| Added | [plugin/opal.cpp:6949](../patches/engine/10-opal.patch#L7126) | `Opal::Component` | `Event _start, _stop` |
| Added | [plugin/opal.cpp:6954](../patches/engine/10-opal.patch#L7131) | `Opal::Component` | `Common::String _text` |
| Added | [plugin/opal.cpp:6951](../patches/engine/10-opal.patch#L7128) | `Opal::Component` | `Common::SharedPtr<ScheduledEvent> _timer` |
| Added | [plugin/opal.cpp:6958](../patches/engine/10-opal.patch#L7135) | `Opal::Component` | `bool _wrap = true` |
| Added | [plugin/opal.cpp:5644](../patches/engine/10-opal.patch#L5821) | `Opal::Component` | `bool drawGraphic(Window *window, const Common::Rect &bounds, const Common::Point &offset) const override` |
| Added | [plugin/opal.cpp:5565](../patches/engine/10-opal.patch#L5742) | `Opal::Component` | `void linkInternalReferences(ObjectLinkingScope *scope) override` |
| Added | [plugin/opal.cpp:6697](../patches/engine/10-opal.patch#L6874) | `Opal::Component` | `void prepareEncounter(int next)` |
| Added | [plugin/opal.cpp:5602](../patches/engine/10-opal.patch#L5779) | `Opal::Component` | `void repeat(Runtime *runtime)` |
| Added | [plugin/opal.cpp:5570](../patches/engine/10-opal.patch#L5747) | `Opal::Component` | `void visitInternalReferences(IStructuralReferenceVisitor *visitor) override` |
| Added | [plugin/opal.cpp:5575](../patches/engine/10-opal.patch#L5752) | `Opal::Component` | `~Component() override` |
| Added | [plugin/opal.cpp:5426](../patches/engine/10-opal.patch#L5603) | `Opal::ComponentData` | `Data::PlugInTypeTaggedValue delay, interval, send, destination, initial` |
| Added | [runtime.h:3167](../patches/engine/01-runtime.patch#L3502) | `Modifier` | `virtual bool drawGraphic(Window *, const Common::Rect &, const Common::Point &) const` |

## Opal partial random events and referrals

Compare integer operands for equality, inequality, greater, less, at least or at most (830–835). A response may [roll against a computed threshold](king-of-dragon-pass.md#the-kittens-and-the-plow). Resolve DC00 in a news speaker expression with the same estimated war leader as in an assignment. Evaluate supported directory conditions, reject repeats and cooldowns, and require a working exit before opening an event. Suspend the clan prompt and resume with the selected ID for the name and opinion. Commit goods only on success. See [the tested subset](king-of-dragon-pass.md#random-encounters).

**Regression** - King of Dragon Pass. Run seeds 93 and 839 without boot_param. Check Greenwing in Saga and goods falling from 140 to 138.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:2968](../patches/engine/10-opal.patch#L3145) | `Opal::Campaign` | `int chooseRandom(Encounter &state)` |
| Added | [plugin/opal.cpp:2943](../patches/engine/10-opal.patch#L3120) | `Opal::Campaign` | `Common::Array<uint16> conditions` |
| Added | [plugin/opal.cpp:2944](../patches/engine/10-opal.patch#L3121) | `Opal::Campaign` | `Common::Array<uint16> cooldowns` |
| Added | [plugin/opal.cpp:2939](../patches/engine/10-opal.patch#L3116) | `Opal::Campaign` | `int lastRandom = 0` |
| Added | [plugin/opal.cpp:2947](../patches/engine/10-opal.patch#L3124) | `Opal::Campaign` | `void loadDirectory()` |
| Added | [plugin/opal.cpp:2940](../patches/engine/10-opal.patch#L3117) | `Opal::Campaign` | `int requestedAt = -1` |
| Added | [plugin/opal.cpp:2941](../patches/engine/10-opal.patch#L3118) | `Opal::Campaign` | `Common::RandomSource sceneRandom{"opal-scenes"}` |
| Added | [plugin/opal.cpp:2945](../patches/engine/10-opal.patch#L3122) | `Opal::Campaign` | `Common::Array<uint16> visits` |
| Added | [plugin/opal.cpp:384](../patches/engine/10-opal.patch#L561) | `Opal::Encounter` | `struct Neighbor { int id; int attitude; int tradePenalty; int tribute; int favors; bool allied; bool feuding; bool trading; bool marked; int type, kind, strength; int traits[4] = {}; int herd = 0, allocation = 0, population = 0; Common::String name, plural, chief; int chiefGender = 0; }` |
| Added | [plugin/opal.cpp:695](../patches/engine/10-opal.patch#L872) | `Opal::Encounter` | `int cattle = 0` |
| Added | [plugin/opal.cpp:941](../patches/engine/10-opal.patch#L1118) | `Opal::Encounter` | `static bool compareNumbers(uint op, int a, int b)` |
| Added | [plugin/opal.cpp:954](../patches/engine/10-opal.patch#L1131) | `Opal::Encounter` | `bool condition(const Common::Array<uint16> &code, uint &pc, bool &pass, uint depth = 0)` |
| Added | [plugin/opal.cpp:696](../patches/engine/10-opal.patch#L873) | `Opal::Encounter` | `int cooldown = 0x7fff` |
| Added | [plugin/opal.cpp:693](../patches/engine/10-opal.patch#L870) | `Opal::Encounter` | `int goods = 0` |
| Added | [plugin/opal.cpp:1135](../patches/engine/10-opal.patch#L1312) | `Opal::Encounter` | `bool hasExit(const Common::RandomSource &random) const` |
| Added | [plugin/opal.cpp:400](../patches/engine/10-opal.patch#L577) | `Opal::Encounter` | `Common::Array<Neighbor> neighbors` |
| Added | [plugin/opal.cpp:401](../patches/engine/10-opal.patch#L578) | `Opal::Encounter` | `Common::String prompt` |
| Added | [plugin/opal.cpp:402](../patches/engine/10-opal.patch#L579) | `Opal::Encounter` | `uint resumePC = 0` |
| Added | [plugin/opal.cpp:793](../patches/engine/10-opal.patch#L970) | `Opal::Encounter` | `bool scalar(uint token, int &number)` |
| Added | [plugin/opal.cpp:431](../patches/engine/10-opal.patch#L608) | `Opal::Encounter` | `int32 selected = 0` |
| Added | [plugin/opal.cpp:433](../patches/engine/10-opal.patch#L610) | `Opal::Encounter` | `Neighbor *selectedClan()` |
| Added | [plugin/opal.cpp:694](../patches/engine/10-opal.patch#L871) | `Opal::Encounter` | `int thanes = 0` |
| Added | [plugin/opal.cpp:789](../patches/engine/10-opal.patch#L966) | `Opal::Encounter` | `const int32 *variables = nullptr` |

## Opal hunting and clan state

Read current resources again at response time. Derive the best ring hunt score, resolve an ordinary opposed test, commit its margin and transfer injuries separately from population loss. See [tested limits](king-of-dragon-pass.md#hunting-and-injuries).

**Regression** - King of Dragon Pass. Compare seeds 839 and 5719 after hunting. Verify eight plus two versus ten plus zero. Preview 476 after slaughter and check that asking for myths preserves cattle and food.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:4506](../patches/engine/10-opal.patch#L4683) | `Opal::Campaign` | `int huntScore() const` |
| Added | [plugin/opal.cpp:2932](../patches/engine/10-opal.patch#L3109) | `Opal::Campaign` | `bool lateStart = false` |
| Added | [plugin/opal.cpp:6341](../patches/engine/10-opal.patch#L6518) | `Opal::Component` | `void readClanState(Encounter &trial) const` |
| Added | [plugin/opal.cpp:1323](../patches/engine/10-opal.patch#L1500) | `Opal::Encounter` | `bool contest(Common::RandomSource &random, int score, int difficulty)` |
| Added | [plugin/opal.cpp:687](../patches/engine/10-opal.patch#L864) | `Opal::Encounter` | `int food = 0` |
| Added | [plugin/opal.cpp:689](../patches/engine/10-opal.patch#L866) | `Opal::Encounter` | `int hunt = 0` |
| Added | [plugin/opal.cpp:691](../patches/engine/10-opal.patch#L868) | `Opal::Encounter` | `int injured = 0` |
| Added | [plugin/opal.cpp:692](../patches/engine/10-opal.patch#L869) | `Opal::Encounter` | `bool lateCampaign = false` |
| Added | [plugin/opal.cpp:688](../patches/engine/10-opal.patch#L865) | `Opal::Encounter` | `int magic = 0` |
| Added | [plugin/opal.cpp:690](../patches/engine/10-opal.patch#L867) | `Opal::Encounter` | `int margin = 0` |

## Nested returns

After copying the latest return destination, consume it in Windows 1.x and all v2 projects. The next return must reach the preceding caller. The [Windows 1.x control](scene-operands.md#two-returns) uses the real player’s ten-byte history entries.

**Regression** - King of Dragon Pass. Choose an escort leader, close the story and verify Food accepts another action.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [runtime.cpp:6135](../patches/engine/01-runtime.patch#L1558) | - | `void Runtime::executeHighLevelSceneReturn()` |

## Opal treasure inventory

Load counts and strings by ID, stage two supported grants, enumerate distinct owned items in ID order and map a one-based row to detail.

**Regression** - King of Dragon Pass. Preview 476, give gifts, inspect Ralian Jewelry in Trade and check the ten goods cost.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:2990](../patches/engine/10-opal.patch#L3167) | `Opal::Campaign` | `int treasure[121] = {}` |
| Added | [plugin/opal.cpp:2995](../patches/engine/10-opal.patch#L3172) | `Opal::Campaign` | `Common::String treasureList(int &count, int row = 0) const` |
| Added | [plugin/opal.cpp:2993](../patches/engine/10-opal.patch#L3170) | `Opal::Campaign` | `Common::String treasureName[121], treasureDescription[121]` |
| Added | [plugin/opal.cpp:635](../patches/engine/10-opal.patch#L812) | `Opal::Encounter` | `Common::Array<int> grants` |

## Opal triggers and news

Stage variable writes, rewards and departures. Queue signed delays by deadline, oldest due first. On news initialization apply supported arithmetic, magic and companion loss once. A terminal quest can also [remove a fallen participant](king-of-dragon-pass.md#the-last-roll) on initialization. Keep the ID, release the seat, clear wounds and mark status 17. Royal succession remains separate. See [travelers](king-of-dragon-pass.md#travelers-and-news).

**Regression** - King of Dragon Pass. Preview 476 answer five for immediate 477. Advance the test clock to the escort deadline and check four magic gained for seven warriors.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:3062](../patches/engine/10-opal.patch#L3239) | `Opal::Campaign` | `int due(int when)` |
| Added | [plugin/opal.cpp:3045](../patches/engine/10-opal.patch#L3222) | `Opal::Campaign` | `void schedule(const Encounter::Trigger &request)` |
| Added | [plugin/opal.cpp:2989](../patches/engine/10-opal.patch#L3166) | `Opal::Campaign` | `Common::Array<Encounter::Trigger> scheduled` |
| Added | [plugin/opal.cpp:6597](../patches/engine/10-opal.patch#L6774) | `Opal::Component` | `void commitResponse(Encounter &trial)` |
| Added | [plugin/opal.cpp:626](../patches/engine/10-opal.patch#L803) | `Opal::Encounter` | `struct Trigger { int id; int delay; uint sequence; bool raw; Trigger(int scene = 0, int when = 0, uint order = 0, bool rawTicks = false) : id(scene), delay(when), sequence(order), raw(rawTicks) {} }` |
| Added | [plugin/opal.cpp:411](../patches/engine/10-opal.patch#L588) | `Opal::Encounter` | `int casualty = 0` |
| Added | [plugin/opal.cpp:413](../patches/engine/10-opal.patch#L590) | `Opal::Encounter` | `bool news = false` |
| Added | [plugin/opal.cpp:1387](../patches/engine/10-opal.patch#L1564) | `Opal::Encounter` | `bool number(uint &pc, int &v, uint depth = 0, Common::RandomSource *dice = nullptr)` |
| Added | [plugin/opal.cpp:412](../patches/engine/10-opal.patch#L589) | `Opal::Encounter` | `int speaker = 0` |
| Added | [plugin/opal.cpp:634](../patches/engine/10-opal.patch#L811) | `Opal::Encounter` | `Common::Array<Trigger> triggers` |
| Added | [plugin/opal.cpp:636](../patches/engine/10-opal.patch#L813) | `Opal::Encounter` | `Common::HashMap<uint, int> writes` |

## Opal escort choices and leaders

Suspend an answer for troop counts, confirmation and optional leader selection. Sort eligible people by skill, show partial biographies and record the departing person.

**Regression** - King of Dragon Pass. Preview 476 and send three mounted and four on foot. Test both confirmation branches and check Saga or news.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:6955](../patches/engine/10-opal.patch#L7132) | `Opal::Component` | `int32 _sortOrder = 3` |
| Added | [plugin/opal.cpp:403](../patches/engine/10-opal.patch#L580) | `Opal::Encounter` | `const Council *council = nullptr` |
| Added | [plugin/opal.cpp:410](../patches/engine/10-opal.patch#L587) | `Opal::Encounter` | `int departed = 0` |
| Added | [plugin/opal.cpp:420](../patches/engine/10-opal.patch#L597) | `Opal::Encounter` | `int escortBonus = 0` |
| Added | [plugin/opal.cpp:429](../patches/engine/10-opal.patch#L606) | `Opal::Encounter` | `int farmers = 0` |
| Added | [plugin/opal.cpp:425](../patches/engine/10-opal.patch#L602) | `Opal::Encounter` | `int32 foot = 0` |
| Added | [plugin/opal.cpp:430](../patches/engine/10-opal.patch#L607) | `Opal::Encounter` | `int horses = 0` |
| Added | [plugin/opal.cpp:415](../patches/engine/10-opal.patch#L592) | `Opal::Encounter` | `int limit = 0` |
| Added | [plugin/opal.cpp:426](../patches/engine/10-opal.patch#L603) | `Opal::Encounter` | `int32 mounted = 0` |
| Added | [plugin/opal.cpp:409](../patches/engine/10-opal.patch#L586) | `Opal::Encounter` | `Common::Array<int> people` |
| Added | [plugin/opal.cpp:414](../patches/engine/10-opal.patch#L591) | `Opal::Encounter` | `int picker = 1` |
| Added | [plugin/opal.cpp:47](../patches/engine/10-opal.patch#L224) | `Opal::Person` | `int status = 0` |

## Opal Sacred Time comparison

Record the four household and livestock totals at founding and on departure from the first Sea turn. On entry to Sacred Time, replace the founding text with signed changes from that baseline, using the matched plug-in strings. Append births, initiations, food and goods from separate counters.

**Regression** - King of Dragon Pass. Complete ten actions, compare the report with the actual losses and proceed into Sea 1331.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:4132](../patches/engine/10-opal.patch#L4309) | `Opal::Campaign` | `int lastCattle = 0` |
| Added | [plugin/opal.cpp:4133](../patches/engine/10-opal.patch#L4310) | `Opal::Campaign` | `int lastHorses = 0` |
| Added | [plugin/opal.cpp:4131](../patches/engine/10-opal.patch#L4308) | `Opal::Campaign` | `int lastPopulation = 0` |
| Added | [plugin/opal.cpp:4134](../patches/engine/10-opal.patch#L4311) | `Opal::Campaign` | `int lastSheep = 0` |
| Added | [plugin/opal.cpp:3215](../patches/engine/10-opal.patch#L3392) | `Opal::Campaign` | `Common::String recapWords[25]` |
| Added | [plugin/opal.cpp:4136](../patches/engine/10-opal.patch#L4313) | `Opal::Campaign` | `void recordHoldings()` |
| Added | [plugin/opal.cpp:4144](../patches/engine/10-opal.patch#L4321) | `Opal::Campaign` | `void summarizeHoldings()` |

## Opal divination

Select a ring specialist or rank candidates by Custom for the law god. For a deity mask and skill, search active worshippers on the ring before the rest of the ring. Spend available magic in tiers, evaluate the opposed roll with addition binding before the score modifier and stage myth knowledge with other response effects. Resolve subject and possessive pronouns from a named person.

**Regression** - King of Dragon Pass. Preview 476, answer five and try [all four rituals](king-of-dragon-pass.md#divination). Check the name, magic after closing and jewelry in Trade.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:2992](../patches/engine/10-opal.patch#L3169) | `Opal::Campaign` | `int lore[16] = {}` |
| Added | [plugin/opal.cpp:422](../patches/engine/10-opal.patch#L599) | `Opal::Encounter` | `bool inspired = false` |
| Added | [plugin/opal.cpp:1516](../patches/engine/10-opal.patch#L1693) | `Opal::Encounter` | `int lawSpeaker(Common::RandomSource &random) const` |
| Added | [plugin/opal.cpp:424](../patches/engine/10-opal.patch#L601) | `Opal::Encounter` | `int lore[16] = {}` |
| Added | [plugin/opal.cpp:1559](../patches/engine/10-opal.patch#L1736) | `Opal::Encounter` | `int ringExpert(uint32 mask, int skill) const` |
| Added | [plugin/opal.cpp:421](../patches/engine/10-opal.patch#L598) | `Opal::Encounter` | `int ritualBonus = 0` |
| Added | [plugin/opal.cpp:1593](../patches/engine/10-opal.patch#L1770) | `Opal::Encounter` | `bool ritualTest(uint &pc, Common::RandomSource &random)` |

## Opal age cohorts and births

Count independent trials against a scaled probability. Fed adults can add newborns to the youngest of fifteen cohorts. At Sacred Time shift the cohorts and assign the oldest to households using recruitment limits sampled before the first assignment. Initiation leaves the total unchanged.

**Regression** - King of Dragon Pass. Check the [children and household totals](king-of-dragon-pass.md#feeding-the-clan) across Sacred Time.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:4566](../patches/engine/10-opal.patch#L4743) | `Opal::Campaign` | `void addBirths(int count)` |
| Added | [plugin/opal.cpp:4123](../patches/engine/10-opal.patch#L4300) | `Opal::Campaign` | `int ages[15] = {}` |
| Added | [plugin/opal.cpp:4124](../patches/engine/10-opal.patch#L4301) | `Opal::Campaign` | `int births = 0` |
| Added | [plugin/opal.cpp:4574](../patches/engine/10-opal.patch#L4751) | `Opal::Campaign` | `void initiate()` |
| Added | [plugin/opal.cpp:4125](../patches/engine/10-opal.patch#L4302) | `Opal::Campaign` | `int initiations = 0` |
| Added | [plugin/opal.cpp:4557](../patches/engine/10-opal.patch#L4734) | `Opal::Campaign` | `int successes(int count, double rate)` |

## Opal markets and craft production

Read starting trade relations and industries. Sort partners by name and resolve their one-based selection to a clan. Build the short tribute and feud or alliance summary. Partner count sets the market schedule and craft capacity. Record gross craft output and market profit separately from changes in stock.

**Regression** - King of Dragon Pass. Open Trade and select Jenestni. Compare annual market income with the [year-end report](king-of-dragon-pass.md#feeding-the-clan).

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:4118](../patches/engine/10-opal.patch#L4295) | `Opal::Campaign` | `int crafted = 0` |
| Added | [plugin/opal.cpp:4805](../patches/engine/10-opal.patch#L4982) | `Opal::Campaign` | `void holdMarket(int season)` |
| Added | [plugin/opal.cpp:4120](../patches/engine/10-opal.patch#L4297) | `Opal::Campaign` | `int8 industries[7] = {}` |
| Added | [plugin/opal.cpp:4780](../patches/engine/10-opal.patch#L4957) | `Opal::Campaign` | `void makeGoods()` |
| Added | [plugin/opal.cpp:3216](../patches/engine/10-opal.patch#L3393) | `Opal::Campaign` | `Common::String marketNames[3]` |
| Added | [plugin/opal.cpp:4774](../patches/engine/10-opal.patch#L4951) | `Opal::Campaign` | `int marketSize() const` |
| Added | [plugin/opal.cpp:4116](../patches/engine/10-opal.patch#L4293) | `Opal::Campaign` | `Common::Array<Encounter::Neighbor> partners` |
| Added | [plugin/opal.cpp:4119](../patches/engine/10-opal.patch#L4296) | `Opal::Campaign` | `int profit = 0` |
| Added | [plugin/opal.cpp:4115](../patches/engine/10-opal.patch#L4292) | `Opal::Campaign` | `Common::String relationPhrases[6]` |

## Opal farming and rations

Reset annual counters on departure from the first Sea turn and simulate the arriving turn. Accumulate workers and draft teams, apply weather and labor to the two Earth harvests, add hunting and herd food, charge available rations and spoil remaining stores. Breed livestock in Sea and Storm. Roll the next forecast in Dark. Seasonal draws use a separate random stream.

**Regression** - King of Dragon Pass. Follow the [two-year route](king-of-dragon-pass.md#feeding-the-clan). Slaughter changes stores directly and never increments production.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:4836](../patches/engine/10-opal.patch#L5013) | `Opal::Campaign` | `void advanceEconomy()` |
| Added | [plugin/opal.cpp:4820](../patches/engine/10-opal.patch#L4997) | `Opal::Campaign` | `void breedHerds()` |
| Added | [plugin/opal.cpp:4621](../patches/engine/10-opal.patch#L4798) | `Opal::Campaign` | `void eatFood(int amount)` |
| Added | [plugin/opal.cpp:4127](../patches/engine/10-opal.patch#L4304) | `Opal::Campaign` | `int eaten = 0` |
| Added | [plugin/opal.cpp:4738](../patches/engine/10-opal.patch#L4915) | `Opal::Campaign` | `void feedClan()` |
| Added | [plugin/opal.cpp:4594](../patches/engine/10-opal.patch#L4771) | `Opal::Campaign` | `int fieldWorkers() const` |
| Added | [plugin/opal.cpp:4529](../patches/engine/10-opal.patch#L4706) | `Opal::Campaign` | `double grainYield(double labor) const` |
| Added | [plugin/opal.cpp:4615](../patches/engine/10-opal.patch#L4792) | `Opal::Campaign` | `void harvestFood(int amount)` |
| Added | [plugin/opal.cpp:4605](../patches/engine/10-opal.patch#L4782) | `Opal::Campaign` | `int harvestShare() const` |
| Added | [plugin/opal.cpp:4121](../patches/engine/10-opal.patch#L4298) | `Opal::Campaign` | `Common::String outlook[4]` |
| Added | [plugin/opal.cpp:4129](../patches/engine/10-opal.patch#L4306) | `Opal::Campaign` | `int oxen = 0` |
| Added | [plugin/opal.cpp:4128](../patches/engine/10-opal.patch#L4305) | `Opal::Campaign` | `int planting = 0` |
| Added | [plugin/opal.cpp:4126](../patches/engine/10-opal.patch#L4303) | `Opal::Campaign` | `int produced = 0` |
| Added | [plugin/opal.cpp:4130](../patches/engine/10-opal.patch#L4307) | `Opal::Campaign` | `int quality = 0` |
| Added | [plugin/opal.cpp:4122](../patches/engine/10-opal.patch#L4299) | `Opal::Campaign` | `Common::RandomSource seasonRandom{"opal-seasons"}` |
| Added | [plugin/opal.cpp:4761](../patches/engine/10-opal.patch#L4938) | `Opal::Campaign` | `void spoilFood()` |
| Added | [plugin/opal.cpp:4117](../patches/engine/10-opal.patch#L4294) | `Opal::Campaign` | `int spoiled = 0` |

## Cropped scrolling images

Expose cropSize as a writable point separate from size and scrollOffset. A positive size limits the local display rectangle to the element extent. Use it for image rendering, image hit testing and the graphic drawing callback. Unset crop size preserves the existing clip.

**Regression** - King of Dragon Pass. Compare the [two synchronized map layers](king-of-dragon-pass.md#putting-trade-on-the-map) after changing partners.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [runtime.h:3091](../patches/engine/01-runtime.patch#L3487) | `VisualElement` | `Common::Point _cropSize` |
| Added | [runtime.h:3093](../patches/engine/01-runtime.patch#L3489) | `VisualElement` | `Common::Rect cropBounds(const Common::Rect &fallback) const` |

## Opal map and mission controls

Average local region anchors translated to map coordinates by owner. Read clanCenter with optional clan ID. Draw enabled trade lines from home to partner centers with the scrolled image. Store tribe label visibility pending text rendering. Sort contacted clans by name for one-based mission selection. Report an empty queue or format the active destinations.

**Regression** - King of Dragon Pass. [Switch partners, toggle Routes and open Mission](king-of-dragon-pass.md#putting-trade-on-the-map).

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:4185](../patches/engine/10-opal.patch#L4362) | `Opal::Campaign` | `Common::Point centers[45]` |
| Added | [plugin/opal.cpp:4184](../patches/engine/10-opal.patch#L4361) | `Opal::Campaign` | `Common::Array<Encounter::Neighbor> knownClans` |
| Added | [plugin/opal.cpp:4189](../patches/engine/10-opal.patch#L4366) | `Opal::Campaign` | `void loadCenters(Common::File &kit)` |
| Added | [plugin/opal.cpp:6961](../patches/engine/10-opal.patch#L7138) | `Opal::Component` | `bool _trade = false` |
| Added | [plugin/opal.cpp:6962](../patches/engine/10-opal.patch#L7139) | `Opal::Component` | `bool _tribeNames = false` |

## Opal fractional news effects

Keep a fractional word alongside the floored campaign variable. Stage a fractional subtraction with borrow in the news evaluation and commit the remainder with its whole part. The kingship field accepts only the floored result.

**Regression** - King of Dragon Pass. Check the [starvation report](king-of-dragon-pass.md#when-the-grain-runs-out) and the stockpile after dismissal.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:3181](../patches/engine/10-opal.patch#L3358) | `Opal::Campaign` | `uint16 fractions[1411] = {}` |
| Added | [plugin/opal.cpp:790](../patches/engine/10-opal.patch#L967) | `Opal::Encounter` | `const uint16 *fractions = nullptr` |
| Added | [plugin/opal.cpp:427](../patches/engine/10-opal.patch#L604) | `Opal::Encounter` | `int kingship = 0` |
| Added | [plugin/opal.cpp:791](../patches/engine/10-opal.patch#L968) | `Opal::Encounter` | `Common::HashMap<uint, uint16> remainders` |

## Opal health changes

Apply recovery before feeding. On a short main ration distribute deaths across age cohorts, sick adults, wounded adults and finally healthy households. Transfer survivors affected by shortage to sickness, trim patrols and request news. Count all four temple sources for production and three for healing.

**Regression** - King of Dragon Pass. Compare the [four controlled meals](king-of-dragon-pass.md#controlled-replay), including the singular report and recovery.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:4627](../patches/engine/10-opal.patch#L4804) | `Opal::Campaign` | `void adjustPatrols()` |
| Added | [plugin/opal.cpp:4639](../patches/engine/10-opal.patch#L4816) | `Opal::Campaign` | `int changeHealth(int count, int from, int to)` |
| Added | [plugin/opal.cpp:3171](../patches/engine/10-opal.patch#L3348) | `Opal::Campaign` | `uint32 productionMask = 0` |
| Added | [plugin/opal.cpp:4691](../patches/engine/10-opal.patch#L4868) | `Opal::Campaign` | `void recoverHealth()` |
| Added | [plugin/opal.cpp:4711](../patches/engine/10-opal.patch#L4888) | `Opal::Campaign` | `void shortRation(int shortage)` |

## Opal script variables

Convert the incoming value to an integer, tag slots 33, 99 and 100 as clan references, clear the fractional remainder and store in the checked campaign slot. The open escort picker keeps its pending guard counts until confirmation.

**Regression** - King of Dragon Pass. [Mission setup](king-of-dragon-pass.md#the-mission-button) writes through SceneServer.oslVariable. Negative six submits a [barter order](king-of-dragon-pass.md#a-caravan-comes-home).

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:5521](../patches/engine/10-opal.patch#L5698) | `Opal` | `struct VariableWrite : DynamicValueWriteIntegerHelper<int32>` |
| Added | [plugin/opal.cpp:5522](../patches/engine/10-opal.patch#L5699) | `Opal::VariableWrite` | `static MiniscriptInstructionOutcome write(MiniscriptThread *thread, const DynamicValue &value, void *objectRef, uintptr slot)` |

## Opal barter

Read local surpluses from the founding records. Score the returning leader against the destination. Apply the contest margin, buy in rounds and restore unspent cargo. Update the destination balance and format the receipt from the installed kit.

**Regression** - King of Dragon Pass. Repeat the [Anzarni order](king-of-dragon-pass.md#player-checks) to exhaust available cattle and verify the full refund.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:3218](../patches/engine/10-opal.patch#L3395) | `Opal::Campaign` | `struct Market { Common::String plural; int surplus[4] = {}; Common::Array<int> items; }` |
| Added | [plugin/opal.cpp:3374](../patches/engine/10-opal.patch#L3551) | `Opal::Campaign` | `Common::String barter(Caravan c)` |
| Added | [plugin/opal.cpp:3350](../patches/engine/10-opal.patch#L3527) | `Opal::Campaign` | `Common::String describeCargo(const int *amount) const` |
| Added | [plugin/opal.cpp:3223](../patches/engine/10-opal.patch#L3400) | `Opal::Campaign` | `Market markets[33]` |

## Opal caravan dispatch and return

Validate the signed −6 order and reserve the leader, guards, mounts and cargo. Name the destinations in departure order. A due mission restores the party and prepares news once. Load the scene words separately for the ordinary receipt and interpret a snowbound return with a tagged speaker and random text choice. Keep history separate from settlement.

**Regression** - King of Dragon Pass. [Check the Jenestni receipt and the Dark Season avalanche](king-of-dragon-pass.md#a-caravan-comes-home).

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:3224](../patches/engine/10-opal.patch#L3401) | `Opal::Campaign` | `struct Caravan { int leader, target, goal, size, mounted, foot, due; bool isEmissary() const { return size == 0; } uint sequence = 0; bool snowbound = false; bool passed = false; int item = 0; int raider = 0; int cargo[4] = {}; }` |
| Added | [plugin/opal.cpp:3236](../patches/engine/10-opal.patch#L3413) | `Opal::Campaign` | `Common::Array<Caravan> caravans` |
| Added | [plugin/opal.cpp:3258](../patches/engine/10-opal.patch#L3435) | `Opal::Campaign` | `void moveEscort(const Caravan &c, int direction)` |
| Added | [plugin/opal.cpp:3237](../patches/engine/10-opal.patch#L3414) | `Opal::Campaign` | `Common::String outbound[2], tradeWords[13]` |
| Added | [plugin/opal.cpp:3977](../patches/engine/10-opal.patch#L4154) | `Opal::Campaign` | `void returnCaravan()` |
| Added | [plugin/opal.cpp:1168](../patches/engine/10-opal.patch#L1345) | `Opal::Encounter` | `Common::String destination` |
| Added | [plugin/opal.cpp:1174](../patches/engine/10-opal.patch#L1351) | `Opal::Encounter` | `bool loadWords(int number)` |

## Opal interactive news

Preserve an intercepted order while the trader bargains, fights, protects the load or abandons it. Charge losses against the escort without replacement. Settle only the lost cargo or toll with the raider. Requeue surviving cargo once, bypassing a second interception. Continue after a final result finishes the scene. Measure newsResponseH at width 244.

**Regression** - King of Dragon Pass. [Protect the goods](king-of-dragon-pass.md#the-interrupted-order) and compare the receipt with the original load.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:3520](../patches/engine/10-opal.patch#L3697) | `Opal::Campaign` | `void escortLoss(Encounter &r, int count, bool wound)` |
| Added | [plugin/opal.cpp:3433](../patches/engine/10-opal.patch#L3610) | `Opal::Campaign` | `Caravan interrupted = {}` |
| Added | [plugin/opal.cpp:3487](../patches/engine/10-opal.patch#L3664) | `Opal::Campaign` | `void prepareAmbush(const Caravan &c, Encounter &r, int attacker)` |
| Added | [plugin/opal.cpp:3546](../patches/engine/10-opal.patch#L3723) | `Opal::Campaign` | `void resolveAmbush(Encounter &r, int action)` |
| Added | [plugin/opal.cpp:1150](../patches/engine/10-opal.patch#L1327) | `Opal::Encounter` | `int opposition = 0` |

## Opal treasure transactions

Resolve a one-based owned row to a treasure ID. Draw from the shared founding pool for partner stock. Resume a bid with the saved clan, preserving both currencies until agreement. Apply exchanges and accepted or renegotiated sales to both inventories. Foreign chiefs are generated on demand. Exceptional redirects remain incomplete.

**Regression** - King of Dragon Pass. Compare [buy, swap and sell](king-of-dragon-pass.md#treasure-orders) after returning to Trade.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:3661](../patches/engine/10-opal.patch#L3838) | `Opal::Campaign` | `void nameTreasure(Encounter &r, int id, uint key, uint article)` |
| Added | [plugin/opal.cpp:3674](../patches/engine/10-opal.patch#L3851) | `Opal::Campaign` | `void prepareTreasure(const Caravan &c, Encounter &r)` |
| Added | [plugin/opal.cpp:3735](../patches/engine/10-opal.patch#L3912) | `Opal::Campaign` | `void resolveTreasure(Encounter &r, int action, bool resume)` |
| Added | [plugin/opal.cpp:3434](../patches/engine/10-opal.patch#L3611) | `Opal::Campaign` | `Common::Array<int> treasurePool` |
| Added | [plugin/opal.cpp:3652](../patches/engine/10-opal.patch#L3829) | `Opal::Campaign` | `static int treasureValue(int id)` |
| Added | [plugin/opal.cpp:1151](../patches/engine/10-opal.patch#L1328) | `Opal::Encounter` | `int offered = 0, price = 0` |

## Opal mission contests

Choose the leader skill or skill pair. Include favors and applicable campaign adjustments in the opposed roll. A successful route proposal sets the relationship and inserts a single sorted partner. A failed one can still pay out.

**Regression** - King of Dragon Pass. [A fourth trading partner](king-of-dragon-pass.md#permanent-routes) changes the market tier.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:3436](../patches/engine/10-opal.patch#L3613) | `Opal::Campaign` | `int missionSkill(const Caravan &c, int op) const` |
| Added | [plugin/opal.cpp:3443](../patches/engine/10-opal.patch#L3620) | `Opal::Campaign` | `bool negotiate(const Caravan &c, Encounter &report, int difficulty, int bonus, bool route)` |
| Added | [plugin/opal.cpp:3464](../patches/engine/10-opal.patch#L3641) | `Opal::Campaign` | `void negotiateRoute(const Caravan &c, Encounter &report)` |

## Opal mission dialogue

Read lines and response labels from the scene word table. Keep action numbers when optional responses are absent. Resolve named substitutions and pronouns, selecting slash-delimited variants with a separate random stream.

**Regression** - King of Dragon Pass. Compare [interactive news and negotiations](king-of-dragon-pass.md#the-road-to-market).

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:2942](../patches/engine/10-opal.patch#L3119) | `Opal::Campaign` | `Common::RandomSource wordingRandom{"opal-wording"}` |
| Added | [plugin/opal.cpp:1153](../patches/engine/10-opal.patch#L1330) | `Opal::Encounter` | `void addLine(uint ref, Common::String &text)` |
| Added | [plugin/opal.cpp:1149](../patches/engine/10-opal.patch#L1326) | `Opal::Encounter` | `Common::HashMap<uint, Common::String> labels` |
| Added | [plugin/opal.cpp:1162](../patches/engine/10-opal.patch#L1339) | `Opal::Encounter` | `void offerChoice(uint action, uint ref)` |
| Added | [plugin/opal.cpp:1148](../patches/engine/10-opal.patch#L1325) | `Opal::Encounter` | `Common::RandomSource *phrasing = nullptr` |

## Opal personal injuries

Track remaining healing steps separately from absence. Require a healthy person at home for mission selection. A failed attack can add two or four steps. Each campaign tick removes one, or two with the bonus.

**Regression** - King of Dragon Pass. [A wounded trader at home](king-of-dragon-pass.md#a-wounded-trader-at-home) temporarily loses the default assignment.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:70](../patches/engine/10-opal.patch#L247) | `Opal::Person` | `bool available() const` |
| Added | [plugin/opal.cpp:48](../patches/engine/10-opal.patch#L225) | `Opal::Person` | `int woundTicks = 0` |

## Opal interception on the map

Retain region anchors and owner IDs. Given the destination and contacted neighbors, rank the clans along the trail after the feud roll. Zero means independent raiders.

**Regression** - King of Dragon Pass. [Picking an attacker](king-of-dragon-pass.md#picking-an-attacker) changes the ambush and receiving inventory by destination.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:3827](../patches/engine/10-opal.patch#L4004) | `Opal::Campaign` | `struct TrailZone { Common::Point anchor; uint owner; }` |
| Added | [plugin/opal.cpp:3836](../patches/engine/10-opal.patch#L4013) | `Opal::Campaign` | `int trailAttacker(int target, const Common::Array<Encounter::Neighbor> &neighbors)` |
| Added | [plugin/opal.cpp:3831](../patches/engine/10-opal.patch#L4008) | `Opal::Campaign` | `Common::Array<TrailZone> trailZones` |

## Opal mission priority

For a nonempty list, return the index of the earliest due caravan, preserving send order for ties. GameServer.priorityScene peeks for negative remaining time. GameServer.nextScene can deliver an eligible order at zero or earlier when no report is pending. A resumed order has delay −50.

**Regression** - King of Dragon Pass. [Protect Blacktail with a second mission underway](king-of-dragon-pass.md#one-bull-and-two-caravans). Proceed should open bargaining before the turn changes.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:3887](../patches/engine/10-opal.patch#L4064) | `Opal::Campaign` | `uint firstCaravan() const` |

## Opal disputed treasure

Return a one-based claim selector for the four marked items when the destination is their recorded owner. Return zero otherwise. Scene 910 removes the item from the order and clears the claim. Duck clans refuse ordinary treasure deals through scene 101.

**Regression** - King of Dragon Pass. Check the [two exceptional reports](king-of-dragon-pass.md#exceptional-treasure-reports) against normal negotiation.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:3897](../patches/engine/10-opal.patch#L4074) | `Opal::Campaign` | `int treasureClaim(const Caravan &c) const` |

## Opal clan names on the map

Writing clanCenter stores a local pick point. Reading it still computes the requested clan center. With a surface, draw the names about their centers when clanNames is enabled. Without one, test the saved point against the same widths and return the first hit, home last, or −1.

**Regression** - King of Dragon Pass. [Click Jenestni and empty terrain](king-of-dragon-pass.md#clicking-a-name-on-the-trade-map).

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:6960](../patches/engine/10-opal.patch#L7137) | `Opal::Component` | `bool _clanNames = true` |
| Added | [plugin/opal.cpp:6959](../patches/engine/10-opal.patch#L7136) | `Opal::Component` | `Common::Point _mapClick` |
| Added | [plugin/opal.cpp:5614](../patches/engine/10-opal.patch#L5791) | `Opal::Component` | `int mapLabels(Graphics::ManagedSurface *surface, Common::Point origin) const` |

## Opal scheduled reports and missions

Assign sequence numbers across both collections. A scheduled search returns the array size on a miss. Compare eligible entries by time then sequence and prepare the winner only when the previous report is finished.

**Regression** - King of Dragon Pass. [Reverse the order of a same-turn receipt and news](king-of-dragon-pass.md#a-receipt-and-a-scheduled-report) and verify both appear exactly once.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:3054](../patches/engine/10-opal.patch#L3231) | `Opal::Campaign` | `uint firstScheduled(int when) const` |
| Added | [plugin/opal.cpp:3906](../patches/engine/10-opal.patch#L4083) | `Opal::Campaign` | `bool nextIsMission(int when) const` |
| Added | [plugin/opal.cpp:2988](../patches/engine/10-opal.patch#L3165) | `Opal::Campaign` | `uint nextSequence = 0` |
| Added | [plugin/opal.cpp:6688](../patches/engine/10-opal.patch#L6865) | `Opal::Component` | `void prepareDue()` |

## Opal encounter panels

Pause an assignment and retain the original response state and clan selection. Resume with a bounded number, an owned treasure ID or the sum of cattle and goods. Charge a sacrifice once and let the script deduct gifts. Remove a treasure only on explicit loss. Discard failed response changes before offering another choice.

**Regression** - King of Dragon Pass. Compare [lending a treasure and offering cattle](king-of-dragon-pass.md#repeating-the-visits).

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:2936](../patches/engine/10-opal.patch#L3113) | `Opal::Campaign` | `Common::SharedPtr<Encounter> beforePicker` |
| Added | [plugin/opal.cpp:698](../patches/engine/10-opal.patch#L875) | `Opal::Encounter` | `int lostTreasure = 0` |
| Added | [plugin/opal.cpp:416](../patches/engine/10-opal.patch#L593) | `Opal::Encounter` | `int minimum = 1` |
| Added | [plugin/opal.cpp:697](../patches/engine/10-opal.patch#L874) | `Opal::Encounter` | `Common::Array<int> owned` |
| Added | [plugin/opal.cpp:419](../patches/engine/10-opal.patch#L596) | `Opal::Encounter` | `uint pickerTarget = 0, personTarget = 0` |
| Added | [plugin/opal.cpp:418](../patches/engine/10-opal.patch#L595) | `Opal::Encounter` | `int savedSelection = 0` |

## Opal encounter setup

Resolve the home population, third offering stock and temple mask. Use the clan tag for attitude reads and writes, including factions outside the trading list. Skip a recognized unsupported advice test only when its optional arm consists of a single advice record.

**Regression** - King of Dragon Pass. [The three hunter encounters](king-of-dragon-pass.md#three-visits-from-the-hunters) each open with five choices.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:2991](../patches/engine/10-opal.patch#L3168) | `Opal::Campaign` | `int offerings = 0` |
| Added | [plugin/opal.cpp:726](../patches/engine/10-opal.patch#L903) | `Opal::Encounter` | `int *attitudeFor(uint token)` |
| Added | [plugin/opal.cpp:722](../patches/engine/10-opal.patch#L899) | `Opal::Encounter` | `int offerings = 0` |
| Added | [plugin/opal.cpp:1679](../patches/engine/10-opal.patch#L1856) | `Opal::Encounter` | `bool omitAdvice(uint &pc) const` |
| Added | [plugin/opal.cpp:724](../patches/engine/10-opal.patch#L901) | `Opal::Encounter` | `Common::HashMap<int, int> otherAttitudes` |
| Added | [plugin/opal.cpp:417](../patches/engine/10-opal.patch#L594) | `Opal::Encounter` | `int population = 0` |
| Added | [plugin/opal.cpp:699](../patches/engine/10-opal.patch#L876) | `Opal::Encounter` | `uint32 temples = 0` |

## Shared save errors

Check file creation and the serializer result. Finalize the output before testing for a write error. Report failure to the caller. This does not provide atomic replacement.

**Regression** - King of Dragon Pass. [Return the save result to the script](king-of-dragon-pass.md#campaign-checkpoints).

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [saveload.cpp:94](../patches/engine/03-modifiers-and-saves.patch#L1159) | - | `bool MTropolisEngine::save(ISaveWriter *writer, const Graphics::Surface *screenshotOverride, const Common::String &saveFileName, const Common::String &desc)` |

## Opal campaign checkpoints

Use the shared slot chooser. Bound and checksum the OPA1 record, regenerate founding data from its seed, then restore campaign state, outstanding reports, orders and random streams. Load into temporary state before replacing the live clan.

**Regression** - King of Dragon Pass. [Cold restore](king-of-dragon-pass.md#campaign-checkpoints) during two overlapping missions or between an encounter and its follow-up.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:2927](../patches/engine/10-opal.patch#L3104) | `Opal::Campaign` | `uint32 foundingSeed = 0` |
| Added | [plugin/opal.cpp:5032](../patches/engine/10-opal.patch#L5209) | `Opal` | `class CampaignSave : public ISaveReader, public ISaveWriter` |
| Added | [plugin/opal.cpp:5034](../patches/engine/10-opal.patch#L5211) | `Opal::CampaignSave` | `CampaignSave(Campaign &game, Common::RandomSource &random)` |
| Added | [plugin/opal.cpp:5201](../patches/engine/10-opal.patch#L5378) | `Opal::CampaignSave` | `Campaign &_game` |
| Added | [plugin/opal.cpp:5202](../patches/engine/10-opal.patch#L5379) | `Opal::CampaignSave` | `Common::RandomSource &_random` |
| Added | [plugin/opal.cpp:5204](../patches/engine/10-opal.patch#L5381) | `Opal::CampaignSave` | `static bool count(Common::Serializer &s, uint &size, uint limit)` |
| Added | [plugin/opal.cpp:5209](../patches/engine/10-opal.patch#L5386) | `Opal::CampaignSave` | `static bool items(Common::Serializer &s, Common::Array<int> &ids)` |
| Added | [plugin/opal.cpp:5200](../patches/engine/10-opal.patch#L5377) | `Opal::CampaignSave` | `static const uint32 kLimit = 4 * 1024 * 1024` |
| Added | [plugin/opal.cpp:5087](../patches/engine/10-opal.patch#L5264) | `Opal::CampaignSave` | `bool readSave(Common::ReadStream *stream, uint32 version) override` |
| Added | [plugin/opal.cpp:5036](../patches/engine/10-opal.patch#L5213) | `Opal::CampaignSave` | `int result = 0` |
| Added | [plugin/opal.cpp:5222](../patches/engine/10-opal.patch#L5399) | `Opal::CampaignSave` | `static bool sync(Common::Serializer &s, Campaign &g, uint32 &seed)` |
| Added | [plugin/opal.cpp:5038](../patches/engine/10-opal.patch#L5215) | `Opal::CampaignSave` | `bool writeSave(Common::WriteStream *stream) override` |

## Opal names

Draw by sex from the shipped lists. Track expiry by year or reserve a name until release. Generate a missing foreign chief once per clan and keep the name and sex across encounters.

**Regression** - King of Dragon Pass. [A chief for the Vostang](king-of-dragon-pass.md#a-chief-for-the-vostang) and a named returning warrior.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:2928](../patches/engine/10-opal.patch#L3105) | `Opal::Campaign` | `NamePool names` |
| Added | [plugin/opal.cpp:85](../patches/engine/10-opal.patch#L262) | `Opal::Council` | `Common::Array<Common::String> names[2]` |
| Added | [plugin/opal.cpp:317](../patches/engine/10-opal.patch#L494) | `Opal::Encounter` | `bool chooseName(uint target, uint op, Common::RandomSource &random)` |
| Added | [plugin/opal.cpp:578](../patches/engine/10-opal.patch#L755) | `Opal::Encounter` | `bool ensureChief(Neighbor &clan)` |
| Added | [plugin/opal.cpp:596](../patches/engine/10-opal.patch#L773) | `Opal::Encounter` | `int nameGender(uint slot)` |
| Added | [plugin/opal.cpp:308](../patches/engine/10-opal.patch#L485) | `Opal::Encounter` | `NamePool names` |
| Added | [plugin/opal.cpp:309](../patches/engine/10-opal.patch#L486) | `Opal::Encounter` | `int year = 0` |
| Added | [plugin/opal.cpp:302](../patches/engine/10-opal.patch#L479) | `Opal` | `struct NamePool` |
| Added | [plugin/opal.cpp:303](../patches/engine/10-opal.patch#L480) | `Opal::NamePool` | `Common::HashMap<Common::String, int> until` |
| Added | [plugin/opal.cpp:304](../patches/engine/10-opal.patch#L481) | `Opal::NamePool` | `Common::HashMap<uint, Common::String> values` |

## Opal clan selection

Evaluate nested candidate lists, filter by contact, type, alliances, feuds or estimated strength and choose from the remaining clans. Allow exclusions and read the founding tribe field. 6A2 retains the first candidate of minimum strength. The [wedding route](king-of-dragon-pass.md#the-kittens-and-the-plow) uses it before selecting the best available ring member for a combined skill test. Strength remains approximate.

**Regression** - King of Dragon Pass. [The two traders](king-of-dragon-pass.md#the-two-traders) must come from distinct clans.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:2929](../patches/engine/10-opal.patch#L3106) | `Opal::Campaign` | `Common::HashMap<int, int> contacts` |
| Added | [plugin/opal.cpp:2931](../patches/engine/10-opal.patch#L3108) | `Opal::Campaign` | `int tribe = 0` |
| Added | [plugin/opal.cpp:541](../patches/engine/10-opal.patch#L718) | `Opal::Encounter` | `bool chooseClan(uint &pc, int &value, Common::RandomSource &random)` |
| Added | [plugin/opal.cpp:457](../patches/engine/10-opal.patch#L634) | `Opal::Encounter` | `Neighbor *clanFor(uint token)` |
| Added | [plugin/opal.cpp:469](../patches/engine/10-opal.patch#L646) | `Opal::Encounter` | `bool clanSet(uint &pc, Common::Array<int> &ids, uint depth)` |
| Added | [plugin/opal.cpp:313](../patches/engine/10-opal.patch#L490) | `Opal::Encounter` | `int clanType = 0` |
| Added | [plugin/opal.cpp:315](../patches/engine/10-opal.patch#L492) | `Opal::Encounter` | `Common::HashMap<int, int> contacts` |
| Added | [plugin/opal.cpp:451](../patches/engine/10-opal.patch#L628) | `Opal::Encounter` | `int homeStrength = 0` |
| Added | [plugin/opal.cpp:447](../patches/engine/10-opal.patch#L624) | `Opal::Encounter` | `static int strength(int type, int adults, int guards)` |
| Added | [plugin/opal.cpp:455](../patches/engine/10-opal.patch#L632) | `Opal::Encounter` | `int tribe = 0` |

## Opal encounter effects

Select available worshippers, score the council for Custom and leadership and stage changes to the sick population until the response completes.

**Regression** - King of Dragon Pass. [The haunting and the well](king-of-dragon-pass.md#four-more-encounters-and-two-timers).

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:340](../patches/engine/10-opal.patch#L517) | `Opal::Encounter` | `int devotee(uint32 mask, Common::RandomSource &random) const` |
| Added | [plugin/opal.cpp:314](../patches/engine/10-opal.patch#L491) | `Opal::Encounter` | `int illness = 0` |
| Added | [plugin/opal.cpp:452](../patches/engine/10-opal.patch#L629) | `Opal::Encounter` | `int leadershipBonus = 0` |
| Added | [plugin/opal.cpp:354](../patches/engine/10-opal.patch#L531) | `Opal::Encounter` | `int ringCustom(int *leader = nullptr) const` |

## Opal emissaries and trade orders

Read the tagged destination and one-based leader, validate the party and resources, and queue a mission. A size of zero denotes an emissary and one through three a caravan. Use distinct status text. On arrival calculate the gift value, apply the opposed test and interpret the shipped scene. Credit only retained cargo. Resolve returned resources once and share bounded variable writes with other scenes.

**Regression** - King of Dragon Pass. [The first alliance](king-of-dragon-pass.md#the-first-alliance) and a refused gift. Send a non-treasure gift or propose an alliance. Other emissary goals and interception remain open.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:3917](../patches/engine/10-opal.patch#L4094) | `Opal::Campaign` | `void applyWrites(Encounter &trial)` |
| Added | [plugin/opal.cpp:3931](../patches/engine/10-opal.patch#L4108) | `Opal::Campaign` | `bool deliverGifts(const Caravan &c, Encounter &r)` |
| Added | [plugin/opal.cpp:3217](../patches/engine/10-opal.patch#L3394) | `Opal::Campaign` | `Common::String noCaravans, noEmissaries, sentEmissaries, joinEmissaries` |
| Added | [plugin/opal.cpp:3239](../patches/engine/10-opal.patch#L3416) | `Opal::Campaign` | `Common::String missionStatus(bool emissaries) const` |
| Added | [plugin/opal.cpp:3269](../patches/engine/10-opal.patch#L3446) | `Opal::Campaign` | `bool sendMission(bool emissary)` |
| Added | [plugin/opal.cpp:453](../patches/engine/10-opal.patch#L630) | `Opal::Encounter` | `int emissaryMagic = 0` |
| Added | [plugin/opal.cpp:454](../patches/engine/10-opal.patch#L631) | `Opal::Encounter` | `int returned[4] = {}` |

## Opal relations

Use the same alphabetical rows to draw and select allies, enemies and the two directions of favors. Resolve by ID against the current relationship, including newly signed alliances.

**Regression** - King of Dragon Pass. [Relations](king-of-dragon-pass.md#the-first-alliance) lists the Anzarni under Favors Due and later under Alliances.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:5728](../patches/engine/10-opal.patch#L5905) | `Opal::Component` | `bool relationList(DynamicValue &result, const Common::String &attrib, int row = -1)` |
| Added | [plugin/opal.cpp:437](../patches/engine/10-opal.patch#L614) | `Opal::Encounter` | `Neighbor *neighbor(int clanID)` |

## Opaque color conversion

Set the destination alpha bit for opaque 32-bit image data when reducing to a 16-bit format with alpha. Preserve RGB conversion for destinations without alpha.

**Regression** - King of Dragon Pass. [T23](king-of-dragon-pass.md#a-successful-return) now covers the Magic screen during the meeting.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [render.cpp:669](../patches/engine/06-elements-and-rendering.patch#L2367) | `Render` | `void convert32To16(Graphics::ManagedSurface &destSurface, const Graphics::ManagedSurface &srcSurface)` |

## Opal temples

Translate visible rows using the known deity mask. Read the patron, active spells, effect names and knowledge, temple levels and upgrade constraints for an independent clan. Evaluate the ancestor protection predicate. Tribe allowances are outstanding.

**Regression** - King of Dragon Pass. [Magic and Death Week](king-of-dragon-pass.md#from-a-god-to-a-quest) use the same clan data.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:3096](../patches/engine/10-opal.patch#L3273) | `Opal::Campaign` | `int canImprove(int god) const` |
| Added | [plugin/opal.cpp:3079](../patches/engine/10-opal.patch#L3256) | `Opal::Campaign` | `Common::String gods[21], deityText[21], myths[16], questNames[10], questDetails[11]` |
| Added | [plugin/opal.cpp:3130](../patches/engine/10-opal.patch#L3307) | `Opal::Campaign` | `int knownGod(int row) const` |
| Added | [plugin/opal.cpp:3074](../patches/engine/10-opal.patch#L3251) | `Opal::Campaign` | `uint32 knownGods = 0` |
| Added | [plugin/opal.cpp:3078](../patches/engine/10-opal.patch#L3255) | `Opal::Campaign` | `Common::String magicNames[100], magicDescriptions[100]` |
| Added | [plugin/opal.cpp:3077](../patches/engine/10-opal.patch#L3254) | `Opal::Campaign` | `uint16 maxTemple[21] = {}` |
| Added | [plugin/opal.cpp:3082](../patches/engine/10-opal.patch#L3259) | `Opal::Campaign` | `uint32 patron[10] = {}` |
| Added | [plugin/opal.cpp:3076](../patches/engine/10-opal.patch#L3253) | `Opal::Campaign` | `byte sacrificed[20] = {}` |
| Added | [plugin/opal.cpp:3089](../patches/engine/10-opal.patch#L3266) | `Opal::Campaign` | `int spellKnowledge(int slot) const` |
| Added | [plugin/opal.cpp:3084](../patches/engine/10-opal.patch#L3261) | `Opal::Campaign` | `int templeLevel(int god) const` |
| Added | [plugin/opal.cpp:3080](../patches/engine/10-opal.patch#L3257) | `Opal::Campaign` | `uint32 templeLevels[4] = {}` |
| Added | [plugin/opal.cpp:6414](../patches/engine/10-opal.patch#L6591) | `Opal::Component` | `MiniscriptInstructionOutcome selectTemple(MiniscriptThread *, const DynamicValue &value)` |
| Added | [plugin/opal.cpp:423](../patches/engine/10-opal.patch#L600) | `Opal::Encounter` | `bool protection = false` |

## Opal nested encounters

Keep subject gender and caller positions inside a scene. Rebuild response lists in place. Resolve a deferred choice-free result on Continue, or commit a terminal reward on initialize. Dispatch the next quest through the shipped result messages.

**Regression** - King of Dragon Pass. Compare [two kinds of Proceed](king-of-dragon-pass.md#two-kinds-of-proceed) and repeat the poem submenu.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:6558](../patches/engine/10-opal.patch#L6735) | `Opal::Component` | `MiniscriptInstructionOutcome finishResponse(MiniscriptThread *thread, Encounter &trial, bool supported, bool resume, const Common::RandomSource &probe)` |
| Added | [plugin/opal.cpp:6431](../patches/engine/10-opal.patch#L6608) | `Opal::Component` | `MiniscriptInstructionOutcome startScene(MiniscriptThread *, const DynamicValue &value)` |
| Added | [plugin/opal.cpp:616](../patches/engine/10-opal.patch#L793) | `Opal::Encounter` | `bool autoAdvance = false` |
| Added | [plugin/opal.cpp:613](../patches/engine/10-opal.patch#L790) | `Opal::Encounter` | `int lastGender = 0` |
| Added | [plugin/opal.cpp:612](../patches/engine/10-opal.patch#L789) | `Opal::Encounter` | `Common::String parentPrompt` |
| Added | [plugin/opal.cpp:611](../patches/engine/10-opal.patch#L788) | `Opal::Encounter` | `bool rebuilt = false` |
| Added | [plugin/opal.cpp:701](../patches/engine/10-opal.patch#L878) | `Opal::Encounter` | `Common::Array<uint> returnPCs` |
| Added | [plugin/opal.cpp:615](../patches/engine/10-opal.patch#L792) | `Opal::Encounter` | `bool terminal = false` |

## Opal heroquests

Gate entry on myth knowledge. Select a worshipper, score the named quester and track helper settings, patrols, wounds and completed quests. Store ten performed flags in the optional save extension.

**Regression** - King of Dragon Pass. [The Making of the Storm Tribe](king-of-dragon-pass.md#the-making-of-the-storm-tribe) and the kinstrife route through Orlanth and Aroka.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:3075](../patches/engine/10-opal.patch#L3252) | `Opal::Campaign` | `byte performed[10] = {}` |
| Added | [plugin/opal.cpp:3140](../patches/engine/10-opal.patch#L3317) | `Opal::Campaign` | `int questLeader(int quest, Common::Array<int> &eligible) const` |
| Added | [plugin/opal.cpp:3081](../patches/engine/10-opal.patch#L3258) | `Opal::Campaign` | `int questLore[10] = {}, questScenes[10] = {}` |
| Added | [plugin/opal.cpp:6965](../patches/engine/10-opal.patch#L7142) | `Opal::Component` | `Common::Array<int> _questLeaders` |
| Added | [plugin/opal.cpp:6422](../patches/engine/10-opal.patch#L6599) | `Opal::Component` | `MiniscriptInstructionOutcome chooseQuester(MiniscriptThread *, const DynamicValue &value)` |
| Added | [plugin/opal.cpp:5995](../patches/engine/10-opal.patch#L6172) | `Opal::Component` | `bool readQuest(DynamicValue &result, const Common::String &attrib, int i)` |
| Added | [plugin/opal.cpp:700](../patches/engine/10-opal.patch#L877) | `Opal::Encounter` | `int innerPatrol = 0, outerPatrol = 0` |
| Added | [plugin/opal.cpp:617](../patches/engine/10-opal.patch#L794) | `Opal::Encounter` | `int questRecord = -1` |
| Added | [plugin/opal.cpp:614](../patches/engine/10-opal.patch#L791) | `Opal::Encounter` | `int woundTarget = 0, woundDuration = 0` |
| Added | [plugin/opal.cpp:50](../patches/engine/10-opal.patch#L227) | `Opal::Person` | `int skillScore(uint op) const` |

## Opal prophecy

Check eligibility on advancing, before selecting a random proposal. Queue a scene with a raw tick delay and a stable sequence number. The prophecy checks the year, tribe, score, history, flags and quest record.

**Regression** - King of Dragon Pass. [Einarth arrives](king-of-dragon-pass.md#einarth-arrives) after the reputation reward.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:3032](../patches/engine/10-opal.patch#L3209) | `Opal::Campaign` | `void checkProphecy()` |
| Added | [plugin/opal.cpp:3023](../patches/engine/10-opal.patch#L3200) | `Opal::Campaign` | `void scheduleTicks(int scene, int delay)` |

## Opal set iteration

Snapshot a group when entering a loop. Assign its next one-based member to the iterator before each call and unwind to the same caller after the final member.

**Regression** - King of Dragon Pass. [Counting clans](king-of-dragon-pass.md#hunting-with-greenwing) after each agreement.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:702](../patches/engine/10-opal.patch#L879) | `Opal::Encounter` | `struct Loop { uint depth, resume, target, key; uint64 members; int tag; }` |
| Added | [plugin/opal.cpp:710](../patches/engine/10-opal.patch#L887) | `Opal::Encounter` | `Common::Array<Loop> loops` |
| Added | [plugin/opal.cpp:711](../patches/engine/10-opal.patch#L888) | `Opal::Encounter` | `uint nextMember()` |

## Opal negotiation context

Preserve original response numbers when hiding or showing a choice. Supply the patron bit mask and season number to the encounter interpreter. The current patron mapping is approximate.

**Regression** - King of Dragon Pass. [The changing moot choices](king-of-dragon-pass.md#the-orlevi-moot).

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:380](../patches/engine/10-opal.patch#L557) | `Opal::Encounter` | `Common::Array<Choice> choices, hidden` |
| Added | [plugin/opal.cpp:428](../patches/engine/10-opal.patch#L605) | `Opal::Encounter` | `int patronMask = 0` |
| Added | [plugin/opal.cpp:310](../patches/engine/10-opal.patch#L487) | `Opal::Encounter` | `int season = 0` |

## Opal diplomacy and membership

Decode a slot as empty, one clan or a set. Use the initial groups as a fallback. Stash changed memberships by slot and collapse to a scalar when one remains. Carry affiliations, obligations, the tribe name, membership and royal clan across responses and campaign saves. Resolve a foreign ruler through the royal clan and resume a nested question after its answer returns. Count a stored clan set in a condition. Carry the signed player-clan value CB00 through property arithmetic and DIP7 saves. See [Storm Tribe after the election](king-of-dragon-pass.md#storm-tribe-after-the-election).

**Regression** - King of Dragon Pass. [The Orlevi moot](king-of-dragon-pass.md#the-orlevi-moot) and [election](king-of-dragon-pass.md#the-first-king) test membership and kingship on both sides of a restart.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:3018](../patches/engine/10-opal.patch#L3195) | `Opal::Campaign` | `Encounter::Diplomacy diplomacy` |
| Added | [plugin/opal.cpp:3019](../patches/engine/10-opal.patch#L3196) | `Opal::Campaign` | `Common::HashMap<uint, uint32> initialGroups` |
| Added | [plugin/opal.cpp:738](../patches/engine/10-opal.patch#L915) | `Opal::Encounter` | `struct Diplomacy { int affiliations[33] = {}; int obligations[33] = {}; int created = 0; int royalClan = 0; int royalDisfavor = 0; int ruler = 0; int contributions[33] = {}; bool related[33] = {}; int herds[33] = {}; int goods[33] = {}; int food[33] = {}; int guards[33] = {}; uint32 members = 0; Common::String name; Common::HashMap<uint, uint32> groups; }` |
| Added | [plugin/opal.cpp:758](../patches/engine/10-opal.patch#L935) | `Opal::Encounter` | `bool clanBits(uint key, uint32 &mask)` |
| Added | [plugin/opal.cpp:755](../patches/engine/10-opal.patch#L932) | `Opal::Encounter` | `Diplomacy diplomacy` |
| Added | [plugin/opal.cpp:756](../patches/engine/10-opal.patch#L933) | `Opal::Encounter` | `const Common::HashMap<uint, uint32> *initialGroups = nullptr` |
| Added | [plugin/opal.cpp:775](../patches/engine/10-opal.patch#L952) | `Opal::Encounter` | `void storeClans(uint key, uint32 mask)` |

## Opal annual duties

Supply the next year boundary in ticks and a cult mask for rites that cannot run because the selected effect is unknown. Defer unsupported sacrifices instead of fabricating their effects.

**Regression** - King of Dragon Pass. [The price of a promise](king-of-dragon-pass.md#the-price-of-a-promise).

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:312](../patches/engine/10-opal.patch#L489) | `Opal::Encounter` | `uint32 unavailableRites = 0` |
| Added | [plugin/opal.cpp:311](../patches/engine/10-opal.patch#L488) | `Opal::Encounter` | `int yearEnd = 0` |

## Opal nominees

Build a set of eligible people, rank candidates, add officeholders and filter a snapshot by cult. Prefer a ring member for the war leader. Special skill and war leader scoring are approximate.

**Regression** - King of Dragon Pass. [Orlev stands for election](king-of-dragon-pass.md#orlev-stands-for-election).

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:709](../patches/engine/10-opal.patch#L886) | `Opal::Encounter` | `Common::HashMap<uint, uint64> nobleLists` |
| Added | [plugin/opal.cpp:1493](../patches/engine/10-opal.patch#L1670) | `Opal::Encounter` | `int warLeader() const` |

## Opal campaign tests

Keep the cropland count and a ten-bit quest record during evaluation. Compare the herd against population and plowing demand. Query one quest or count all completed quests after the most recent reset.

**Regression** - King of Dragon Pass. [The ten-year ring](king-of-dragon-pass.md#the-ten-year-ring).

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:619](../patches/engine/10-opal.patch#L796) | `Opal::Encounter` | `int fields = 0` |
| Added | [plugin/opal.cpp:618](../patches/engine/10-opal.patch#L795) | `Opal::Encounter` | `uint16 questBits = 0` |

## Opal ending

Resolve the player's name in text and expose a signed scene result through winlose. Commit a choice-free ending once on initialization so the final saga can be saved.

**Regression** - King of Dragon Pass. [Testing the judgment](king-of-dragon-pass.md#testing-the-judgment) with isolated inputs.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:621](../patches/engine/10-opal.patch#L798) | `Opal::Encounter` | `Common::String clanName` |
| Added | [plugin/opal.cpp:620](../patches/engine/10-opal.patch#L797) | `Opal::Encounter` | `int ending = 0` |

## Opal skill changes

Stage adjustments in a private copy of a person during the script. Use the revised scores for later tests and transfer the seven skills to the council only when the trial commits. Persist the scores and both sides of [tribal arbitration](king-of-dragon-pass.md#who-testified).

**Regression** - King of Dragon Pass. [A wound and a lost skill](king-of-dragon-pass.md#a-wound-and-a-lost-skill).

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:404](../patches/engine/10-opal.patch#L581) | `Opal::Encounter` | `Common::HashMap<uint, Person> changedSkills` |
| Added | [plugin/opal.cpp:406](../patches/engine/10-opal.patch#L583) | `Opal::Encounter` | `const Person &member(uint index) const` |

## Opal skill descriptions

Append rank labels from the current scores to the biography or the person's name when the script requests a description. The quest list uses the existing sorter on eligible people only.

**Regression** - King of Dragon Pass. [A shorter list of heroes](king-of-dragon-pass.md#a-shorter-list-of-heroes).

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:90](../patches/engine/10-opal.patch#L267) | `Opal::Council` | `Common::String describe(const Person &person, bool detailed) const` |
| Added | [plugin/opal.cpp:88](../patches/engine/10-opal.patch#L265) | `Opal::Council` | `Common::String skillLabels[7], ranks[6]` |
| Added | [plugin/opal.cpp:46](../patches/engine/10-opal.patch#L223) | `Opal::Person` | `Common::String name, portrait, deityName, biography` |

## Opal Sacred Time allocations

Write the indexed ClanServer.stMagic amount as a signed byte. Slot 8 also sets script variable E3 and slot 11 sets 28E, clearing the fractional part. A quest can spend E3 independently of the allocation. Campaign::advanceEconomy clears the separate repeat penalty 157 when leaving Sacred Time.

**Regression** - King of Dragon Pass. [Compare the two winters](king-of-dragon-pass.md#two-different-penalties) before attempting Orlanth and Aroka.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:5503](../patches/engine/10-opal.patch#L5680) | `Opal` | `struct MagicWrite : DynamicValueWriteIntegerHelper<int8>` |
| Added | [plugin/opal.cpp:5504](../patches/engine/10-opal.patch#L5681) | `Opal::MagicWrite` | `static MiniscriptInstructionOutcome write(MiniscriptThread *thread, const DynamicValue &value, void *objectRef, uintptr slot)` |

## Opal opposed tests

Return the modifier shared by ring and named tests. For 65E add EB and one for owning treasure 91. For 65F add EB, 223 and the leadership blessing. Other tests get zero from this helper. The caller handles skills and the script modifier.

**Regression** - King of Dragon Pass. [The last roll](king-of-dragon-pass.md#the-last-roll) also exercises the second response to the Dark Woman.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:1579](../patches/engine/10-opal.patch#L1756) | `Opal::Encounter` | `int testBonus(uint test) const` |

## Opal skill amounts

Read a signed scalar, nonnegative fixed literal, grouped value, inclusive roll, minimum, maximum or quotient by a positive scalar. Advance the word cursor on success. Retain hundredths during the calculation, cap nesting and reject unknown operands. The skill setter applies the sign and the minimum of one.

**Regression** - King of Dragon Pass. [A fraction of Combat](king-of-dragon-pass.md#a-fraction-of-combat) tests an injury from Daga and a margin-based loss fighting beside Storm Bull.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/opal.cpp:1346](../patches/engine/10-opal.patch#L1523) | `Opal::Encounter` | `bool skillAmount(uint &pc, int &amount, Common::RandomSource *dice, uint depth = 0)` |

## Windows 2.0 cue, system and printing records

Boot Maisy with Standard and Hoo Logic under automatic version detection. The shared reader checks the repeated revision when a payload exists. Revision 2001 records may use MediaCue 2, empty SysInfo 1 and revision 1 of Bitmap Variable, Capture and Print. The loaders retain the existing typed fields. These checks cover decoding. For actual dispatch and PDF checks see [the full disc](maisy.md#full-disc).

**Regression** - Maisy's Playhouse. See [loader replay and negative controls](maisy.md#loader-replay).

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [boot.cpp:1683](../patches/engine/10-opal.patch#L77) | `Boot` | `void BootScriptContext::bootMaisyWin()` |
| Added | [boot.cpp:1161](../patches/engine/10-opal.patch#L69) | `Boot::BootScriptContext` | `void bootMaisyWin()` |
| Changed | [boot.cpp:1941](../patches/engine/10-opal.patch#L90) | `Boot::Games` | `const Game games[] = { { MTBOOT_USE_BOOT_SCRIPT, &BootScriptContext::bootUsingBootScript }, { MTBOOT_OBSIDIAN_RETAIL_MAC_EN, &BootScriptContext::bootObsidianRetailMacEn }, { MTBOOT_OBSIDIAN_RETAIL_MAC_JP, &BootScriptContext::bootObsidianRetailMacJp }, { MTBOOT_OBSIDIAN_RETAIL_WIN_EN, &BootScriptContext::bootObsidianGeneric }, { MTBOOT_OBSIDIAN_RETAIL_WIN_DE_INSTALLED, &BootScriptContext::bootObsidianGeneric }, { MTBOOT_OBSIDIAN_RETAIL_WIN_DE_DISC, &BootScriptContext::bootObsidianRetailWinDe }, { MTBOOT_OBSIDIAN_RETAIL_WIN_IT, &BootScriptContext::bootObsidianGeneric }, { MTBOOT_OBSIDIAN_DEMO_MAC_EN, &BootScriptContext::bootObsidianGeneric }, { MTBOOT_OBSIDIAN_DEMO_WIN_EN_1, &BootScriptContext::bootObsidianGeneric }, { MTBOOT_OBSIDIAN_DEMO_WIN_EN_2, &BootScriptContext::bootObsidianGeneric }, { MTBOOT_OBSIDIAN_DEMO_WIN_EN_3, &BootScriptContext::bootObsidianGeneric }, { MTBOOT_OBSIDIAN_DEMO_WIN_EN_4, &BootScriptContext::bootObsidianGeneric }, { MTBOOT_OBSIDIAN_DEMO_WIN_EN_5, &BootScriptContext::bootObsidianGeneric }, { MTBOOT_OBSIDIAN_DEMO_WIN_EN_6, &BootScriptContext::bootObsidianGeneric }, { MTBOOT_OBSIDIAN_DEMO_WIN_EN_7, &BootScriptContext::bootObsidianGeneric }, { MTBOOT_MTI_RETAIL_MAC, &BootScriptContext::bootMTIRetailMac }, { MTBOOT_MTI_RETAIL_WIN, &BootScriptContext::bootMTIGeneric }, { MTBOOT_MTI_RETAIL_WIN_RU_INSTALLED, &BootScriptContext::bootMTIGeneric }, { MTBOOT_MTI_RETAIL_WIN_RU_DISC, &BootScriptContext::bootMTIRetailWinRu }, { MTBOOT_MTI_DEMO_WIN, &BootScriptContext::bootMTIGeneric }, { MTBOOT_ALBERT1_WIN_DE, &BootScriptContext::bootAlbertWin }, { MTBOOT_ALBERT1_WIN_EN, &BootScriptContext::bootAlbertWin }, { MTBOOT_ALBERT1_WIN_FR, &BootScriptContext::bootAlbertWin }, { MTBOOT_ALBERT1_WIN_NL, &BootScriptContext::bootAlbertWin }, { MTBOOT_ALBERT2_WIN_DE, &BootScriptContext::bootAlbertWin }, { MTBOOT_ALBERT2_WIN_EN, &BootScriptContext::bootAlbertWin }, { MTBOOT_ALBERT2_WIN_FR, &BootScriptContext::bootAlbertWin }, { MTBOOT_ALBERT2_WIN_NL, &BootScriptContext::bootAlbertWin }, { MTBOOT_ALBERT3_WIN_DE, &BootScriptContext::bootAlbertWin }, { MTBOOT_ALBERT3_WIN_EN, &BootScriptContext::bootAlbertWin }, { MTBOOT_ALBERT3_WIN_FR, &BootScriptContext::bootAlbertWin }, { MTBOOT_ALBERT3_WIN_NL, &BootScriptContext::bootAlbertWin }, { MTBOOT_ALBERT3_WIN_CA, &BootScriptContext::bootAlbertWin }, { MTBOOT_SPQR_RETAIL_WIN, &BootScriptContext::bootSPQRWin }, { MTBOOT_SPQR_RETAIL_MAC, &BootScriptContext::bootSPQRMac }, { MTBOOT_STTGS_RETAIL_WIN, &BootScriptContext::bootStarTrekWin }, { MTBOOT_STTGS_DEMO_WIN, &BootScriptContext::bootStarTrekWin }, { MTBOOT_UNIT_REBOOTED_WIN, &BootScriptContext::bootGeneric }, { MTBOOT_MINDGYM_WIN_EN, &BootScriptContext::bootMindGymWin }, { MTBOOT_MINDGYM_WIN_DE, &BootScriptContext::bootMindGymWin }, { MTBOOT_ARCHITECTURE_EN, &BootScriptContext::bootArchitectureWin }, { MTBOOT_BEATRIX_EN, &BootScriptContext::bootBeatrixWin }, { MTBOOT_BEATRIX_DEMO_EN, &BootScriptContext::bootBeatrixWin }, { MTBOOT_WT_IMPACT_EN, &BootScriptContext::bootWhitetailWin }, { MTBOOT_WORLDBROKE_EN, &BootScriptContext::bootWorldBrokeWin }, { MTBOOT_DILBERT_WIN_EN, &BootScriptContext::bootDilbertWin }, { MTBOOT_FREEWILLY_WIN_EN, &BootScriptContext::bootFreeWillyWin }, { MTBOOT_HERCULES_WIN_EN, &BootScriptContext::bootHerculesWin }, { MTBOOT_WANNADINO_RETAIL_EN, &BootScriptContext::bootWannaBeADinoFinderWin }, { MTBOOT_IDINO_RETAIL_EN, &BootScriptContext::bootICanBeADinosaurFinderWin }, { MTBOOT_IDOCTOR_RETAIL_EN, &BootScriptContext::bootAnimalDoctorWin }, { MTBOOT_DRAWMARVELWAY_WIN_EN, &BootScriptContext::bootDrawMarvelWin, }, { MTBOOT_FTTS_WIN_EN, &BootScriptContext::bootFTTSWin }, { MTBOOT_PURPLEMOON_WIN_EN, &BootScriptContext::bootPurpleMoonWin }, { MTBOOT_CHOMP_RETAIL_WIN_EN, &BootScriptContext::bootGeneric }, { MTBOOT_CHOMP_DEMO_WIN_EN, &BootScriptContext::bootGeneric }, { MTBOOT_CYBER24_WIN_EN, &BootScriptContext::bootGeneric }, { MTBOOT_IVOCLAR_WIN_EN, &BootScriptContext::bootIvoclarWin }, { MTBOOT_REALWILD_WIN_EN, &BootScriptContext::bootRWCWin }, { MTBOOT_TELEMED_WIN_EN, &BootScriptContext::bootTelemedWin }, { MTBOOT_ANGELICA_WIN_EN, &BootScriptContext::bootAngelicaWin }, { MTBOOT_BABE_WIN_EN, &BootScriptContext::bootGeneric }, { MTBOOT_BIOCELLEVO_WIN_IT, &BootScriptContext::bootGeneric }, { MTBOOT_EASYBAKE_WIN_EN, &BootScriptContext::bootEasyBakeWin }, { MTBOOT_FORGOTTEN_WIN_EN, &BootScriptContext::bootGeneric }, { MTBOOT_GREVEHOLM2_WIN_SE, &BootScriptContext::bootGeneric }, { MTBOOT_ITACANTE_WIN_FR, &BootScriptContext::bootGeneric }, { MTBOOT_KINGOFDRAGONPASS_WIN_EN, &BootScriptContext::bootGeneric }, { MTBOOT_KS1ENG_WIN_EN, &BootScriptContext::bootGeneric }, { MTBOOT_MAISY_WIN_EN, &BootScriptContext::bootMaisyWin }, { MTBOOT_MSB_ANIMAL_WIN_EN, &BootScriptContext::bootMsbAnimalWin }, { MTBOOT_MSB_BUGS_WIN_EN, &BootScriptContext::bootMsbBugsWin }, { MTBOOT_MSB_CONCERT_WIN_EN, &BootScriptContext::bootMsbConcertWin }, { MTBOOT_MSB_FLIGHT_WIN_EN, &BootScriptContext::bootMsbFlightWin }, { MTBOOT_MSB_MARS_WIN_EN, &BootScriptContext::bootMsbMarsWin }, { MTBOOT_MSB_VOLCANO_WIN_EN, &BootScriptContext::bootMsbVolcanoWin }, { MTBOOT_MSB_WHALES_WIN_EN, &BootScriptContext::bootMsbWhalesWin }, { MTBOOT_MYKROPOLIS_WIN_DE, &BootScriptContext::bootGeneric }, { MTBOOT_NOTEBOOK_WIN_EN, &BootScriptContext::bootNotebookWin }, { MTBOOT_PFERDPONY_WIN_DE, &BootScriptContext::bootGeneric }, { MTBOOT_MIRODC10_WIN_EN, &BootScriptContext::bootGeneric }, { MTBOOT_MIRODC10_WIN_DE, &BootScriptContext::bootGeneric }, { MTBOOT_POSER3_SAMPLER_ZYGOTE_WIN_EN, &BootScriptContext::bootPoserWin }, { MTBOOT_POSER3_ZYGOTE_WIN_EN, &BootScriptContext::bootPoserWin }, { MTBOOT_WT_EXTREME_WIN_EN, &BootScriptContext::bootWhitetailWin }, { MTBOOT_C9SAMPLER_WIN_EN, &BootScriptContext::bootC9SamplerWin }, { MTBOOT_ADOBE24_WIN_EN, &BootScriptContext::bootGeneric }, { MTBOOT_BYZANTINE_DEMO_WIN_EN, &BootScriptContext::bootGeneric }, { MTBOOT_OD_LIVING_WIN_EN, &BootScriptContext::bootODLivingWin }, { MTBOOT_FOODGENES_WIN_EN, &BootScriptContext::bootGeneric }, { MTBOOT_UTS_SHADOW_WARRIOR_WIN_EN, &BootScriptContext::bootOTSSWWin }, }`<br>Previously `const Game games[] = { { MTBOOT_USE_BOOT_SCRIPT, &BootScriptContext::bootUsingBootScript }, { MTBOOT_OBSIDIAN_RETAIL_MAC_EN, &BootScriptContext::bootObsidianRetailMacEn }, { MTBOOT_OBSIDIAN_RETAIL_MAC_JP, &BootScriptContext::bootObsidianRetailMacJp }, { MTBOOT_OBSIDIAN_RETAIL_WIN_EN, &BootScriptContext::bootObsidianGeneric }, { MTBOOT_OBSIDIAN_RETAIL_WIN_DE_INSTALLED, &BootScriptContext::bootObsidianGeneric }, { MTBOOT_OBSIDIAN_RETAIL_WIN_DE_DISC, &BootScriptContext::bootObsidianRetailWinDe }, { MTBOOT_OBSIDIAN_RETAIL_WIN_IT, &BootScriptContext::bootObsidianGeneric }, { MTBOOT_OBSIDIAN_DEMO_MAC_EN, &BootScriptContext::bootObsidianGeneric }, { MTBOOT_OBSIDIAN_DEMO_WIN_EN_1, &BootScriptContext::bootObsidianGeneric }, { MTBOOT_OBSIDIAN_DEMO_WIN_EN_2, &BootScriptContext::bootObsidianGeneric }, { MTBOOT_OBSIDIAN_DEMO_WIN_EN_3, &BootScriptContext::bootObsidianGeneric }, { MTBOOT_OBSIDIAN_DEMO_WIN_EN_4, &BootScriptContext::bootObsidianGeneric }, { MTBOOT_OBSIDIAN_DEMO_WIN_EN_5, &BootScriptContext::bootObsidianGeneric }, { MTBOOT_OBSIDIAN_DEMO_WIN_EN_6, &BootScriptContext::bootObsidianGeneric }, { MTBOOT_OBSIDIAN_DEMO_WIN_EN_7, &BootScriptContext::bootObsidianGeneric }, { MTBOOT_MTI_RETAIL_MAC, &BootScriptContext::bootMTIRetailMac }, { MTBOOT_MTI_RETAIL_WIN, &BootScriptContext::bootMTIGeneric }, { MTBOOT_MTI_RETAIL_WIN_RU_INSTALLED, &BootScriptContext::bootMTIGeneric }, { MTBOOT_MTI_RETAIL_WIN_RU_DISC, &BootScriptContext::bootMTIRetailWinRu }, { MTBOOT_MTI_DEMO_WIN, &BootScriptContext::bootMTIGeneric }, { MTBOOT_ALBERT1_WIN_DE, &BootScriptContext::bootAlbertWin }, { MTBOOT_ALBERT1_WIN_EN, &BootScriptContext::bootAlbertWin }, { MTBOOT_ALBERT1_WIN_FR, &BootScriptContext::bootAlbertWin }, { MTBOOT_ALBERT1_WIN_NL, &BootScriptContext::bootAlbertWin }, { MTBOOT_ALBERT2_WIN_DE, &BootScriptContext::bootAlbertWin }, { MTBOOT_ALBERT2_WIN_EN, &BootScriptContext::bootAlbertWin }, { MTBOOT_ALBERT2_WIN_FR, &BootScriptContext::bootAlbertWin }, { MTBOOT_ALBERT2_WIN_NL, &BootScriptContext::bootAlbertWin }, { MTBOOT_ALBERT3_WIN_DE, &BootScriptContext::bootAlbertWin }, { MTBOOT_ALBERT3_WIN_EN, &BootScriptContext::bootAlbertWin }, { MTBOOT_ALBERT3_WIN_FR, &BootScriptContext::bootAlbertWin }, { MTBOOT_ALBERT3_WIN_NL, &BootScriptContext::bootAlbertWin }, { MTBOOT_ALBERT3_WIN_CA, &BootScriptContext::bootAlbertWin }, { MTBOOT_SPQR_RETAIL_WIN, &BootScriptContext::bootSPQRWin }, { MTBOOT_SPQR_RETAIL_MAC, &BootScriptContext::bootSPQRMac }, { MTBOOT_STTGS_RETAIL_WIN, &BootScriptContext::bootStarTrekWin }, { MTBOOT_STTGS_DEMO_WIN, &BootScriptContext::bootStarTrekWin }, { MTBOOT_UNIT_REBOOTED_WIN, &BootScriptContext::bootGeneric }, { MTBOOT_MINDGYM_WIN_EN, &BootScriptContext::bootMindGymWin }, { MTBOOT_MINDGYM_WIN_DE, &BootScriptContext::bootMindGymWin }, { MTBOOT_ARCHITECTURE_EN, &BootScriptContext::bootArchitectureWin }, { MTBOOT_BEATRIX_EN, &BootScriptContext::bootBeatrixWin }, { MTBOOT_BEATRIX_DEMO_EN, &BootScriptContext::bootBeatrixWin }, { MTBOOT_WT_IMPACT_EN, &BootScriptContext::bootWhitetailWin }, { MTBOOT_WORLDBROKE_EN, &BootScriptContext::bootWorldBrokeWin }, { MTBOOT_DILBERT_WIN_EN, &BootScriptContext::bootDilbertWin }, { MTBOOT_FREEWILLY_WIN_EN, &BootScriptContext::bootFreeWillyWin }, { MTBOOT_HERCULES_WIN_EN, &BootScriptContext::bootHerculesWin }, { MTBOOT_WANNADINO_RETAIL_EN, &BootScriptContext::bootWannaBeADinoFinderWin }, { MTBOOT_IDINO_RETAIL_EN, &BootScriptContext::bootICanBeADinosaurFinderWin }, { MTBOOT_IDOCTOR_RETAIL_EN, &BootScriptContext::bootAnimalDoctorWin }, { MTBOOT_DRAWMARVELWAY_WIN_EN, &BootScriptContext::bootDrawMarvelWin, }, { MTBOOT_FTTS_WIN_EN, &BootScriptContext::bootFTTSWin }, { MTBOOT_PURPLEMOON_WIN_EN, &BootScriptContext::bootPurpleMoonWin }, { MTBOOT_CHOMP_RETAIL_WIN_EN, &BootScriptContext::bootGeneric }, { MTBOOT_CHOMP_DEMO_WIN_EN, &BootScriptContext::bootGeneric }, { MTBOOT_CYBER24_WIN_EN, &BootScriptContext::bootGeneric }, { MTBOOT_IVOCLAR_WIN_EN, &BootScriptContext::bootIvoclarWin }, { MTBOOT_REALWILD_WIN_EN, &BootScriptContext::bootRWCWin }, { MTBOOT_TELEMED_WIN_EN, &BootScriptContext::bootTelemedWin }, { MTBOOT_ANGELICA_WIN_EN, &BootScriptContext::bootAngelicaWin }, { MTBOOT_BABE_WIN_EN, &BootScriptContext::bootGeneric }, { MTBOOT_BIOCELLEVO_WIN_IT, &BootScriptContext::bootGeneric }, { MTBOOT_EASYBAKE_WIN_EN, &BootScriptContext::bootEasyBakeWin }, { MTBOOT_FORGOTTEN_WIN_EN, &BootScriptContext::bootGeneric }, { MTBOOT_GREVEHOLM2_WIN_SE, &BootScriptContext::bootGeneric }, { MTBOOT_ITACANTE_WIN_FR, &BootScriptContext::bootGeneric }, { MTBOOT_KINGOFDRAGONPASS_WIN_EN, &BootScriptContext::bootGeneric }, { MTBOOT_KS1ENG_WIN_EN, &BootScriptContext::bootGeneric }, { MTBOOT_MAISY_WIN_EN, &BootScriptContext::bootGeneric }, { MTBOOT_MSB_ANIMAL_WIN_EN, &BootScriptContext::bootMsbAnimalWin }, { MTBOOT_MSB_BUGS_WIN_EN, &BootScriptContext::bootMsbBugsWin }, { MTBOOT_MSB_CONCERT_WIN_EN, &BootScriptContext::bootMsbConcertWin }, { MTBOOT_MSB_FLIGHT_WIN_EN, &BootScriptContext::bootMsbFlightWin }, { MTBOOT_MSB_MARS_WIN_EN, &BootScriptContext::bootMsbMarsWin }, { MTBOOT_MSB_VOLCANO_WIN_EN, &BootScriptContext::bootMsbVolcanoWin }, { MTBOOT_MSB_WHALES_WIN_EN, &BootScriptContext::bootMsbWhalesWin }, { MTBOOT_MYKROPOLIS_WIN_DE, &BootScriptContext::bootGeneric }, { MTBOOT_NOTEBOOK_WIN_EN, &BootScriptContext::bootNotebookWin }, { MTBOOT_PFERDPONY_WIN_DE, &BootScriptContext::bootGeneric }, { MTBOOT_MIRODC10_WIN_EN, &BootScriptContext::bootGeneric }, { MTBOOT_MIRODC10_WIN_DE, &BootScriptContext::bootGeneric }, { MTBOOT_POSER3_SAMPLER_ZYGOTE_WIN_EN, &BootScriptContext::bootPoserWin }, { MTBOOT_POSER3_ZYGOTE_WIN_EN, &BootScriptContext::bootPoserWin }, { MTBOOT_WT_EXTREME_WIN_EN, &BootScriptContext::bootWhitetailWin }, { MTBOOT_C9SAMPLER_WIN_EN, &BootScriptContext::bootC9SamplerWin }, { MTBOOT_ADOBE24_WIN_EN, &BootScriptContext::bootGeneric }, { MTBOOT_BYZANTINE_DEMO_WIN_EN, &BootScriptContext::bootGeneric }, { MTBOOT_OD_LIVING_WIN_EN, &BootScriptContext::bootODLivingWin }, { MTBOOT_FOODGENES_WIN_EN, &BootScriptContext::bootGeneric }, { MTBOOT_UTS_SHADOW_WARRIOR_WIN_EN, &BootScriptContext::bootOTSSWWin }, }` |
| Changed | [plugin/hoologic_data.cpp:30](../patches/engine/04-hoologic.patch#L933) | `Data::Hoologic` | `DataReadErrorCode BitmapVariableModifier::load(PlugIn &plugIn, const PlugInModifier &prefix, DataReader &reader)` |
| Changed | [plugin/hoologic_data.cpp:39](../patches/engine/04-hoologic.patch#L942) | `Data::Hoologic` | `DataReadErrorCode CaptureBitmapModifier::load(PlugIn &plugIn, const PlugInModifier &prefix, DataReader &reader)` |
| Changed | [plugin/hoologic_data.cpp:89](../patches/engine/04-hoologic.patch#L960) | `Data::Hoologic` | `DataReadErrorCode PrintBitmapModifier::load(PlugIn &plugIn, const PlugInModifier &prefix, DataReader &reader)` |
| Changed | [plugin/standard_data.cpp:72](../patches/engine/03-modifiers-and-saves.patch#L1074) | `Data::Standard` | `DataReadErrorCode MediaCueMessengerModifier::load(PlugIn &plugIn, const PlugInModifier &prefix, DataReader &reader)` |
| Changed | [plugin/standard_data.cpp:202](../patches/engine/03-modifiers-and-saves.patch#L1139) | `Data::Standard` | `DataReadErrorCode SysInfoModifier::load(PlugIn &plugIn, const PlugInModifier &prefix, DataReader &reader)` |

## Windows 2.0 effects and save destinations

Read Image Effect revision 2000 and map 0x4e2 revision 2000 to the existing save modifier. Bind the second source with the same scope and clone visitor as the value. At dispatch resolve a startup folder filename through the target-specific provider. Reject nested paths. Only the variable destination mode is verified.

**Regression** - Maisy's Playhouse. See [the Windows startup trace](maisy.md#the-front-door).

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [data.cpp:1852](../patches/engine/02-script-and-data.patch#L73) | `Data` | `DataReadErrorCode ImageEffectModifier::load(DataReader &reader)` |
| Changed | [data.cpp:1325](../patches/engine/02-script-and-data.patch#L33) | `Data` | `DataReadErrorCode SaveAndRestoreModifier::load(DataReader &reader)` |
| Changed | [data.cpp:2535](../patches/engine/02-script-and-data.patch#L168) | `Data` | `DataReadErrorCode loadDataObject(const PlugInModifierRegistry &registry, DataReader &reader, Common::SharedPtr<DataObject> &outObject)` |
| Added | [data.h:163](../patches/engine/02-script-and-data.patch#L187) | `Data::DataObjectTypes` | `enum DataObjectType : uint { kUnknown = 0, kProjectLabelMap = 0x22, kProjectCatalog = 0x3e8, kStreamHeader = 0x3e9, kProjectHeader = 0x3ea, kPresentationSettings = 0x3ec, kAssetCatalog = 0xd, kGlobalObjectInfo = 0x17, kUnknown19 = 0x19, kUnknown2B = 0x2b, kProjectStructuralDef = 0x2, kSectionStructuralDef = 0x3, kSubsectionStructuralDef = 0x21, kGraphicElement = 0x8, kMovieElement = 0x5, kMToonElement = 0x6, kImageElement = 0x7, kSoundElement = 0xa, kTextLabelElement = 0x15, kAVIMovieElement = 0x25, kAliasModifier = 0x27, kChangeSceneModifier = 0x136, kReturnModifier = 0x140, kSoundEffectModifier = 0x1a4, kSimpleMotionModifier = 0x1fe, kDragMotionModifier = 0x208, kPathMotionModifierV1 = 0x21c, kPathMotionModifierV2 = 0x21b, kVectorMotionModifier = 0x226, kSceneTransitionModifier = 0x26c, kElementTransitionModifier = 0x276, kSharedSceneModifier = 0x29a, kIfMessengerModifier = 0x2bc, kBehaviorModifier = 0x2c6, kMessengerModifier = 0x2da, kSetModifier = 0x2df, kTimerMessengerModifier = 0x2e4, kCollisionDetectionMessengerModifier = 0x2ee, kBoundaryDetectionMessengerModifier = 0x2f8, kKeyboardMessengerModifier = 0x302, kTextStyleModifier = 0x32a, kGraphicModifier = 0x334, kImageEffectModifier = 0x384, kMiniscriptModifier = 0x3c0, kCursorModifierV1 = 0x3ca, kGradientModifier = 0x4b0, kColorTableModifier = 0x4c4, kSoundFadeModifier = 0x4ce, kSaveAndRestoreModifier = 0x4d8, kSaveAndRestoreModifierV2 = 0x4e2, kCompoundVariableModifier = 0x2c7, kBooleanVariableModifier = 0x321, kIntegerVariableModifier = 0x322, kIntegerRangeVariableModifier = 0x324, kVectorVariableModifier = 0x327, kPointVariableModifier = 0x326, kFloatingPointVariableModifier = 0x328, kStringVariableModifier = 0x329, kObjectReferenceVariableModifierV1 = 0x33e, kDebris = 0xfffffffe, kPlugInModifier = 0xffffffff, kMovieAsset = 0x10, kAudioAsset = 0x11, kColorTableAsset = 0x1e, kImageAsset = 0xe, kMToonAsset = 0xf, kTextAsset = 0x1f, kAVIMovieAsset = 0x24, kAssetDataChunk = 0xffff, }` |
| Added | [data.h:1144](../patches/engine/02-script-and-data.patch#L220) | `Data::SaveAndRestoreModifier` | `Common::String pathName` |
| Added | [data.h:1143](../patches/engine/02-script-and-data.patch#L219) | `Data::SaveAndRestoreModifier` | `InternalTypeTaggedValue pathSource` |
| Added | [data.h:1145](../patches/engine/02-script-and-data.patch#L221) | `Data::SaveAndRestoreModifier` | `Common::String pathString` |
| Changed | [modifiers.cpp:515](../patches/engine/03-modifiers-and-saves.patch#L111) | - | `void SaveAndRestoreModifier::linkInternalReferences(ObjectLinkingScope *scope)` |
| Changed | [modifiers.cpp:359](../patches/engine/03-modifiers-and-saves.patch#L37) | - | `bool SaveAndRestoreModifier::load(ModifierLoaderContext &context, const Data::SaveAndRestoreModifier &data)` |
| Changed | [modifiers.cpp:522](../patches/engine/03-modifiers-and-saves.patch#L118) | - | `void SaveAndRestoreModifier::visitInternalReferences(IStructuralReferenceVisitor *visitor)` |
| Added | [modifiers.h:210](../patches/engine/03-modifiers-and-saves.patch#L648) | `SaveAndRestoreModifier` | `DynamicValueSource _pathSource` |

## Loops and display updates

Interpret the instruction delta as signed and relative to the jump. Permit a target just after the last instruction. Fail zero and out-of-bounds jumps. The guard allows one million taken back edges per invocation. Opcode 0x908 presents a frame inside the loop without moving the program clock.

**Regression** - Maisy's Playhouse. See [the Windows startup trace](maisy.md#the-front-door).

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [miniscript.cpp:268](../patches/engine/02-script-and-data.patch#L296) | - | `template<> bool MiniscriptInstructionLoader<MiniscriptInstructions::Jump>::loadInstruction(void *dest, uint32 instrFlags, Data::DataReader &instrDataReader, IMiniscriptInstructionParserFeedback &feedback)` |
| Changed | [miniscript.cpp:2322](../patches/engine/02-script-and-data.patch#L909) | `MiniscriptInstructions` | `Jump::Jump(int32 instrOffset, bool isConditional)`<br>Previously `Jump::Jump(uint32 instrOffset, bool isConditional)` |
| Changed | [miniscript.cpp:2434](../patches/engine/02-script-and-data.patch#L919) | - | `void MiniscriptThread::jumpOffset(int32 offset)`<br>Previously `void MiniscriptThread::jumpOffset(size_t offset)` |
| Added | [miniscript.cpp:220](../patches/engine/02-script-and-data.patch#L259) | - | `class Redraw : public MiniscriptInstruction` |
| Added | [miniscript.cpp:222](../patches/engine/02-script-and-data.patch#L261) | `Redraw` | `MiniscriptInstructionOutcome execute(MiniscriptThread *thread) const override` |
| Changed | [miniscript.h:420](../patches/engine/02-script-and-data.patch#L1061) | `MiniscriptInstructions::Jump` | `Jump(int32 instrOffset, bool isConditional)`<br>Previously `Jump(uint32 instrOffset, bool isConditional)` |
| Changed | [miniscript.h:425](../patches/engine/02-script-and-data.patch#L1066) | `MiniscriptInstructions::Jump` | `int32 _instrOffset`<br>Previously `uint32 _instrOffset` |
| Changed | [miniscript.h:423](../patches/engine/02-script-and-data.patch#L1064) | `MiniscriptInstructions::Jump` | `MiniscriptInstructionOutcome execute(MiniscriptThread *thread) const override` |
| Added | [miniscript.h:488](../patches/engine/02-script-and-data.patch#L1083) | `MiniscriptThread` | `uint32 _backwardJumps = 0` |
| Changed | [miniscript.h:453](../patches/engine/02-script-and-data.patch#L1075) | `MiniscriptThread` | `void jumpOffset(int32 offset)`<br>Previously `void jumpOffset(size_t offset)` |

## Named font fallback

After registered fonts and available strikes, getDefaultUsageForNamedFont chooses ScummVM’s built-in big GUI font for bold 12-point Arial as well as 14-point Arial. Rendering and line height share the selection. Other sizes keep their former defaults.

**Regression** - [Empty20](set-and-masks.md#bold-text) gains a bold face without distributing a Windows font. Compare ink height, width and the baseline.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [elements.cpp:3291](../patches/engine/06-elements-and-rendering.patch#L1833) | - | `Graphics::FontManager::FontUsage TextLabelElement::getDefaultUsageForNamedFont(const Common::String &fontFamilyName, uint size)` |

## Names and display properties

Revision 4 aliases inherit the template name so copied local references can bind. Element classid returns the player class string. In 2.0, a graphic without backing media reports a null asset. system.playerType identifies the player. Measure textheight at the field width using the drawing path without a target surface. Omit the empty line after a final carriage return.

**Regression** - Maisy's Playhouse. See [the Windows startup trace](maisy.md#the-front-door).

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [elements.cpp:66](../patches/engine/06-elements-and-rendering.patch#L22) | - | `bool GraphicElement::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |
| Added | [elements.cpp:3049](../patches/engine/06-elements-and-rendering.patch#L1509) | - | `int TextLabelElement::layoutText(Graphics::ManagedSurface *surface)` |
| Added | [elements.h:407](../patches/engine/06-elements-and-rendering.patch#L2111) | `TextLabelElement` | `int layoutText(Graphics::ManagedSurface *surface)` |
| Changed | [modifiers.cpp:671](../patches/engine/03-modifiers-and-saves.patch#L219) | - | `bool AliasModifier::load(ModifierLoaderContext &context, const Data::AliasModifier &data)` |
| Added | [modifiers.h:289](../patches/engine/03-modifiers-and-saves.patch#L664) | `AliasModifier` | `bool _inheritsTemplateName = false` |
| Added | [modifiers.h:273](../patches/engine/03-modifiers-and-saves.patch#L656) | `AliasModifier` | `bool inheritsTemplateName() const` |
| Changed | [runtime.cpp:7263](../patches/engine/01-runtime.patch#L1750) | - | `void Runtime::instantiateIfAlias(Common::SharedPtr<Modifier> &modifier, const Common::WeakPtr<RuntimeObject> &relinkParent)` |
| Changed | [runtime.cpp:3428](../patches/engine/01-runtime.patch#L748) | - | `bool SystemInterface::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |

## List iteration

Assign a receiver to forAllDo. Capture the initial count and dispatch Do (505,0) with each item as incoming data and the list as source. Resume on the virtual thread after each delivery. Read the next item from current storage, stop on a missing entry or expired receiver. Reading sortAscend or sortDescend sorts an integer list in a private copy and returns its count. Other element types remain unverified.

**Regression** - Maisy's Playhouse. See [the Windows startup trace](maisy.md#the-front-door).

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [plugin/standard.cpp:1101](../patches/engine/03-modifiers-and-saves.patch#L908) | `Standard` | `bool ListVariableModifier::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |
| Added | [plugin/standard.cpp:1177](../patches/engine/03-modifiers-and-saves.patch#L930) | `Standard` | `struct ListIteration` |
| Added | [plugin/standard.cpp:1182](../patches/engine/03-modifiers-and-saves.patch#L935) | `Standard::ListIteration` | `size_t count` |
| Added | [plugin/standard.cpp:1181](../patches/engine/03-modifiers-and-saves.patch#L934) | `Standard::ListIteration` | `size_t index` |
| Added | [plugin/standard.cpp:1178](../patches/engine/03-modifiers-and-saves.patch#L931) | `Standard::ListIteration` | `Runtime *runtime` |
| Added | [plugin/standard.cpp:1179](../patches/engine/03-modifiers-and-saves.patch#L932) | `Standard::ListIteration` | `Common::WeakPtr<RuntimeObject> source` |
| Added | [plugin/standard.cpp:1184](../patches/engine/03-modifiers-and-saves.patch#L937) | `Standard::ListIteration` | `static VThreadState step(const ListIteration &state)` |
| Added | [plugin/standard.cpp:1180](../patches/engine/03-modifiers-and-saves.patch#L933) | `Standard::ListIteration` | `Common::WeakPtr<RuntimeObject> target` |
| Added | [plugin/standard.cpp:1215](../patches/engine/03-modifiers-and-saves.patch#L968) | `Standard` | `MiniscriptInstructionOutcome ListVariableModifier::scriptForAllDo(MiniscriptThread *thread, const DynamicValue &target)` |
| Changed | [plugin/standard.cpp:1227](../patches/engine/03-modifiers-and-saves.patch#L981) | `Standard` | `MiniscriptInstructionOutcome ListVariableModifier::writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &writeProxy, const Common::String &attrib)` |
| Added | [plugin/standard.h:304](../patches/engine/03-modifiers-and-saves.patch#L1063) | `Standard::ListVariableModifier` | `MiniscriptInstructionOutcome scriptForAllDo(MiniscriptThread *thread, const DynamicValue &target)` |
| Changed | [runtime.cpp:6535](../patches/engine/01-runtime.patch#L1671) | - | `void Runtime::sendMessageOnVThread(const Common::SharedPtr<MessageDispatch> &dispatch)` |
| Added | [runtime.h:247](../patches/engine/01-runtime.patch#L2998) | `EventIDs` | `enum EventID { kNothing = 0, kElementEnableEdit = 207, kElementDisableEdit = 220, kElementSelect = 209, kElementDeselect = 210, kElementToggleSelect = 213, kElementUpdatedCalculated = 219, kElementShow = 222, kElementHide = 223, kElementScrollUp = 1001, kElementScrollDown = 1002, kElementScrollRight = 1005, kElementScrollLeft = 1006, kMotionStarted = 501, kMotionEnded = 502, kTransitionStarted = 503, kTransitionEnded = 504, kDo = 505, kMouseDown = 301, kMouseUp = 302, kMouseOver = 303, kMouseOutside = 304, kMouseTrackedInside = 305, kMouseTrackedOutside = 306, kMouseTracking = 307, kMouseUpInside = 309, kMouseUpOutside = 310, kSceneStarted = 101, kSceneEnded = 102, kSceneDeactivated = 103, kSceneReactivated = 104, kSceneTransitionEnded = 506, kSharedSceneReturnedToScene = 401, kSharedSceneSceneChanged = 402, kSharedSceneNoNextScene = 403, kSharedSceneNoPrevScene = 404, kParentEnabled = 2001, kParentDisabled = 2002, kParentChanged = 227, kPreloadMedia = 1701, kFlushMedia = 1703, kPrerollMedia = 1704, kCloseProject = 1601, kUserTimeout = 1801, kProjectStarted = 1802, kProjectEnded = 1803, kFlushAllMedia = 1804, kAttribGet = 1300, kAttribSet = 1200, kClone = 226, kKill = 228, kPlay = 201, kStop = 202, kPause = 801, kUnpause = 802, kTogglePause = 803, kAtFirstCel = 804, kAtLastCel = 805, kAuthorMessage = 900, }` |

## Indexed children

Read childElem and childMod in separate one-based structural and modifier lists. The unindexed form selects the first. childIndex gives the sibling ordinal or zero when detached. Missing modifier slots yield null. Resolve a named list on a scene or behavior for indexed reads and writes. Compound variables expose childObjectCount and one-based childObject references. Writes preserve the child variable or object as the target of subsequent access. See [the level selector](maisy.md#seven-doors-on-one-easel).

**Regression** - Maisy's Playhouse. See [the Windows startup trace](maisy.md#the-front-door).

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [modifiers.cpp:3030](../patches/engine/03-modifiers-and-saves.patch#L525) | - | `Modifier *CompoundVariableModifier::findChildByIndex(const DynamicValue &index) const` |
| Changed | [modifiers.cpp:3040](../patches/engine/03-modifiers-and-saves.patch#L536) | - | `bool CompoundVariableModifier::readAttributeIndexed(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib, const DynamicValue &index)` |
| Changed | [modifiers.cpp:3072](../patches/engine/03-modifiers-and-saves.patch#L552) | - | `MiniscriptInstructionOutcome CompoundVariableModifier::writeRefAttributeIndexed(MiniscriptThread *thread, DynamicValueWriteProxy &writeProxy, const Common::String &attrib, const DynamicValue &index)` |
| Added | [modifiers.h:1171](../patches/engine/03-modifiers-and-saves.patch#L711) | `CompoundVariableModifier` | `Modifier *findChildByIndex(const DynamicValue &index) const` |
| Changed | [runtime.cpp:3919](../patches/engine/01-runtime.patch#L848) | - | `bool Structural::readAttributeIndexed(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib, const DynamicValue &index)` |
| Changed | [runtime.cpp:2964](../patches/engine/01-runtime.patch#L397) | - | `bool RuntimeObject::readAttributeIndexed(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib, const DynamicValue &index)` |
| Changed | [runtime.cpp:3018](../patches/engine/01-runtime.patch#L412) | - | `MiniscriptInstructionOutcome RuntimeObject::writeRefAttributeIndexed(MiniscriptThread *thread, DynamicValueWriteProxy &writeProxy, const Common::String &attrib, const DynamicValue &index)` |
| Added | [runtime.cpp:2949](../patches/engine/01-runtime.patch#L381) | - | `static Modifier *findIndexedVariable(RuntimeObject *owner, const Common::String &attrib)` |
| Added | [runtime.cpp:2927](../patches/engine/01-runtime.patch#L359) | - | `static bool readChildModifier(IModifierContainer *container, DynamicValue &result, const DynamicValue *index)` |

## Write through a message or list

Forward a field or indexed write on incoming to the live object carried by the message. Continue a chained assignment when the parent is already a writable proxy. Propagate failures from a list member and reject expired references. Compound assignment copies matching variable fields by name, recursively, using Set semantics for object references. A failed copy can leave earlier fields written.

**Regression** - Maisy's Playhouse. Check [layer rotation](maisy.md#who-catches-the-click) and [registration](maisy.md#sets-and-lists).

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [miniscript.cpp:1838](../patches/engine/02-script-and-data.patch#L799) | `MiniscriptInstructions` | `MiniscriptInstructionOutcome GetChild::execute(MiniscriptThread *thread) const` |
| Changed | [miniscript.cpp:815](../patches/engine/02-script-and-data.patch#L567) | `MiniscriptInstructions` | `MiniscriptInstructionOutcome Set::execute(MiniscriptThread *thread) const` |
| Added | [miniscript.cpp:783](../patches/engine/02-script-and-data.patch#L519) | `MiniscriptInstructions` | `static bool copyCompoundValue(Modifier *target, Modifier *source)` |
| Changed | [miniscript.cpp:2492](../patches/engine/02-script-and-data.patch#L956) | - | `MiniscriptInstructionOutcome MiniscriptThread::IncomingDataWriteInterface::refAttrib(MiniscriptThread *thread, DynamicValueWriteProxy &proxy, void *objectRef, uintptr ptrOrOffset, const Common::String &attrib)` |
| Changed | [miniscript.cpp:2502](../patches/engine/02-script-and-data.patch#L968) | - | `MiniscriptInstructionOutcome MiniscriptThread::IncomingDataWriteInterface::refAttribIndexed(MiniscriptThread *thread, DynamicValueWriteProxy &proxy, void *objectRef, uintptr ptrOrOffset, const Common::String &attrib, const DynamicValue &index)` |
| Changed | [runtime.cpp:1238](../patches/engine/01-runtime.patch#L143) | - | `MiniscriptInstructionOutcome DynamicList::WriteProxyInterface::refAttribIndexed(MiniscriptThread *thread, DynamicValueWriteProxy &proxy, void *objectRef, uintptr ptrOrOffset, const Common::String &attrib, const DynamicValue &index)` |

## Cursor hit testing and visual state

Pass the active cursor visual through the click and hover walks. Exclude that visual from selection but keep testing its children. globalOffset uses the globalPosition point accessors. Store and read redraw as a Boolean. The compositor still redraws the frame.

**Regression** - Maisy's Playhouse. Try [dropping a piece on and off target](maisy.md#who-catches-the-click).

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [runtime.cpp:6442](../patches/engine/01-runtime.patch#L1643) | - | `void Runtime::recursiveFindMouseCollision(Structural *&bestResult, int32 &bestLayer, int32 &bestStackHeight, bool &bestDirect, Structural *candidate, int32 stackHeight, int32 relativeX, int32 relativeY, MouseInteractivityTestType testType, const VisualElement *cursor)`<br>Previously `void Runtime::recursiveFindMouseCollision(Structural *&bestResult, int32 &bestLayer, int32 &bestStackHeight, bool &bestDirect, Structural *candidate, int32 stackHeight, int32 relativeX, int32 relativeY, MouseInteractivityTestType testType)` |
| Changed | [runtime.h:1889](../patches/engine/01-runtime.patch#L3195) | `Runtime` | `static void recursiveFindMouseCollision(Structural *&bestResult, int32 &bestLayer, int32 &bestStackHeight, bool &bestDirect, Structural *candidate, int32 stackHeight, int32 relativeX, int32 relativeY, MouseInteractivityTestType testType, const VisualElement *cursor)`<br>Previously `static void recursiveFindMouseCollision(Structural *&bestResult, int32 &bestLayer, int32 &bestStackHeight, bool &bestDirect, Structural *candidate, int32 stackHeight, int32 relativeX, int32 relativeY, MouseInteractivityTestType testType)` |
| Added | [runtime.h:3083](../patches/engine/01-runtime.patch#L3479) | `VisualElement` | `bool _redraw = true` |

## Project inactivity timer

Read or write project.userTimeout in 60 Hz ticks. A positive value arms a repeating timer. Zero disables it. A write or queued player input restarts the interval. After the deadline send User Timeout (1801,0) from the project to the shared scene and then the main scene. Dispatch waits through scene transitions. Scene scripts choose the prompt, change the interval and disable listeners.

**Regression** - Maisy's Playhouse. See [Painting Choice](maisy.md#painting-choice-idle-prompts). Wait five seconds for a hint, then eight for another. Move the pointer during a new countdown and verify the delay restarts.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [runtime.cpp:8487](../patches/engine/01-runtime.patch#L1978) | - | `void Project::checkUserTimeout()` |
| Added | [runtime.cpp:8507](../patches/engine/01-runtime.patch#L1998) | - | `bool Project::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |
| Added | [runtime.cpp:8483](../patches/engine/01-runtime.patch#L1974) | - | `void Project::resetUserTimeout()` |
| Added | [runtime.cpp:8515](../patches/engine/01-runtime.patch#L2006) | - | `MiniscriptInstructionOutcome Project::scriptSetUserTimeout(MiniscriptThread *thread, const DynamicValue &value)` |
| Changed | [runtime.cpp:8524](../patches/engine/01-runtime.patch#L2016) | - | `MiniscriptInstructionOutcome Project::writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &result, const Common::String &attrib)` |
| Changed | [runtime.cpp:7246](../patches/engine/01-runtime.patch#L1730) | - | `void Runtime::queueOSEvent(const Common::SharedPtr<OSEvent> &osEvent)` |
| Added | [runtime.h:2717](../patches/engine/01-runtime.patch#L3375) | `Project` | `uint32 _lastInputTick = 0` |
| Added | [runtime.h:2716](../patches/engine/01-runtime.patch#L3374) | `Project` | `int32 _userTimeout = 0` |
| Added | [runtime.h:2541](../patches/engine/01-runtime.patch#L3313) | `Project` | `void checkUserTimeout()` |
| Added | [runtime.h:2539](../patches/engine/01-runtime.patch#L3311) | `Project` | `bool readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib) override` |
| Added | [runtime.h:2540](../patches/engine/01-runtime.patch#L3312) | `Project` | `void resetUserTimeout()` |
| Added | [runtime.h:2715](../patches/engine/01-runtime.patch#L3373) | `Project` | `MiniscriptInstructionOutcome scriptSetUserTimeout(MiniscriptThread *thread, const DynamicValue &value)` |

## Shared scene during teardown

In mTropolis 2.0, retain the outgoing shared scene for script lookup while the planner schedules its replacement. Release that reference at the old scene’s unload action or on project close. The transition planner continues to use the target. Earlier runtimes keep their previous lookup order.

**Regression** - Maisy's Playhouse. See [the outgoing registry](maisy.md#the-outgoing-registry). Check the receiver of unRegister Debug when leaving the foyer. The old registry must release its own entries.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [runtime.cpp:5733](../patches/engine/01-runtime.patch#L1393) | - | `void Runtime::executeLowLevelSceneStateTransition(const LowLevelSceneStateTransitionAction &action)` |
| Changed | [runtime.cpp:8192](../patches/engine/01-runtime.patch#L1943) | - | `const Common::SharedPtr<Structural> &Runtime::getActiveSharedScene() const` |
| Added | [runtime.cpp:8184](../patches/engine/01-runtime.patch#L1933) | - | `void Runtime::setTransitionSharedScene(const Common::SharedPtr<Structural> &scene)` |
| Changed | [runtime.cpp:7995](../patches/engine/01-runtime.patch#L1881) | - | `void Runtime::unloadProject()` |
| Added | [runtime.h:1955](../patches/engine/01-runtime.patch#L3203) | `Runtime` | `Common::SharedPtr<Structural> _outgoingSharedScene` |
| Added | [runtime.h:1956](../patches/engine/01-runtime.patch#L3204) | `Runtime` | `void setTransitionSharedScene(const Common::SharedPtr<Structural> &scene)` |

## Regression evidence

Compare the cases above with [World Broke playback](quirks.md#synchronized-3x-replay-on-original-media), [Album factory state](album-windows-factory-state.md), [camera](album-camera.md), [Voyage rings](voyage.md#istanbul-rings-and-frog), [Nile](voyage.md#from-the-archives-to-the-nile), [Island telescope](sequel-launch.md#tracking-the-telescope) and [restore race](sequel-launch.md#restore-race-reproduced). These traces span different builds. Use the [four-title checklist](../CHECKLIST.md) to plan a new run.

## C++ integration notes

* ILoadUIProvider::namedSaveExists is pure virtual. Update test doubles and other providers alongside MTropolisEngine. A negative answer enables a factory fallback only on a matching startup request.
* Structural::addChild keeps one-argument calls valid via defaults. Its function type changed. Rebuild code that stores a pointer to that member.
* Modifier defaults decline rotation, return an empty bitmap slot and report no object-reference capability. Check the Boolean or pointer before using an output. Element marker range lookup defaults to one resolved marker at both ends.
* Read methods return success separately from the DynamicValue output. A successful writeRefAttribute prepares a proxy. The actual value can still fail validation on assignment. A returned VThread state describes dispatch progress, so verify the target state separately.

## Developer detection

The [developer overrides](../patches/dev/) edit English Windows rows in detection_tables.h for albert1, albert2, albert3 and worldbroke. They clear the warning text and replace ADGF_UNSUPPORTED with ADGF_NO_FLAGS for preview testing. Fairy Tale and King of Dragon Pass have separate patches. The latter adds a GOG row and preserves CD status. They introduce no engine function and are excluded from the digest. Check each directory with the [one-player smoke test](../memories.md#one-player-four-directories).

## Regeneration

Use the uncompressed git archive from the build instructions. From the repository root with Python 3.13 and Git, run the following in PowerShell. Only the inventory tool needs the Python packages.

~~~powershell
$env:TEMP = $env:TMP = (New-Item -Force -ItemType Directory .private/api-temp).FullName
python -B -m pip install --no-cache-dir --no-compile --target .private/api-deps tree-sitter==0.27.0 tree-sitter-cpp==0.23.4
$env:PYTHONPATH = (Resolve-Path .private/api-deps).Path
python -B tools/api-inventory.py .private/source.tar --check
~~~

Edit [case assignments](../tools/api-cases.txt) in blocks of heading, behavior, regression and one file-qualified key per line. In the [quirk register](../tools/api-quirks.txt) use @member for each GameQuirks field and method. Generation checks the names and links them to the signature tables. Review individual callback branches manually. Omit --check to regenerate. [The generator](../tools/api-inventory.py) replays the manifest, parses both sides with Tree-sitter and checks changed lines against declarations. It rejects unknown edited code, duplicate assignments, missing keys and stale entries. It treats CORO_BEGIN_DEFINITION blocks as single handlers and nested lambdas as part of their owner. Signatures omit bodies, initializer lists and comments. The two data containers show their edited members. Includes, access labels, forward declarations and brace-only edits are excluded. This checks source coverage. ABI and gameplay tests remain separate.

<a id="game-quirks"></a>

## Game policies

The register groups the policies in [07-game-quirks.patch](../patches/engine/07-game-quirks.patch) by cause. Follow a policy name to its signature. GUIDs are hexadecimal. Counts treat a shared rule once and count the two unrelated extraMessage actions separately. The project guard selects policies and is excluded.

| Game | Compatibility | Presentation | Unresolved | [Hacks](#hacks) | [Quirks](#quirks) | Total |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| World Broke | 0 | 1 | 0 | 0 | 3 | 4 |
| Album | 2 | 0 | 0 | 0 | 2 | 4 |
| Voyage | 3 | 0 | 0 | 0 | 1 | 4 |
| Island | 3 | 0 | 0 | 0 | 4 | 7 |
| Fairy Tale | 1 | 0 | 0 | 0 | 1 | 2 |

Three rules apply to each Albert title. Across five games there are 14 distinct policies. [The retail checks](retail-binding.md) retired the Album local override and confirmed the World Broke bar fault. [The pending scene slot](six-cases.md#one-pending-destination) replaces Album’s page filter. The two weight repairs and one missing asset name remain in code and are classified by their shipped data defects. [Moving between scenes and restarting media](visibility-lifecycle.md) replace the thumbnail and door hooks. [Variable .object](variable-object.md) now uses the Windows BASIC rule. The [cursor setter and Element destination](owner-and-cursor.md) now use Windows player rules. [Terminal variable sharing](inline-aliases.md), [image sizing, rotation and clone assignment](generic-operations.md), [scheduling](scheduler.md) and [startup visibility](player-binding.md) now live in shared code.

### Registration and shared notebook policies

[Boot and project policy](#boot-and-project-policy) installs Hacks::game by boot ID. [`expectedProject`](#boot-and-project-policy) is a guard. After loadFromDescription, Runtime::runFrame clears the policy unless the platform is Windows and the selected Albert project matches album41, voyage or ile_myst respectively. This check happens after loading. A negative test should inspect load-time decisions as well as the final flags. World Broke relies on MTBOOT_WORLDBROKE_EN. The [developer detection overrides](#developer-detection) only affect launch eligibility.

### File, font and save compatibility

ScummVM already opens files through its archive and save interfaces. The engine still needs the game's names, record layout and fallback order. For example, Voyage tries two known CD spellings. It never generates DOS filenames. The font row selects glyphs from a substitute font. The Island hook preserves playability of earlier saves.

| Scope | Policy | Evidence and effect | Control or limit |
| --- | --- | --- | --- |
| Trilogy | [`nativeStartupFiles`](#boot-and-project-policy) and [`isFactorySave`](#startup-file-selection) | Startup-folder liste_pages supplies native page lists. All three laboratories use [standalone typed lists](native-lists.md). The factory sauve compound 19fbbe seeds the [first notebook](album-windows-factory-state.md). An empty user profile lacks both. | Replace the readers when native records load by type. Check blank, existing and corrupt named saves. Only absence permits factory fallback. Keep the prompt path separate. |
| Trilogy and Fairy Tale | [`useMonoStrikes`](#calculated-labels-and-fonts) | Missing requested fonts change notebook glyph advances. The fallback can select monochrome strikes. This is separate from distributing a substitute font. | Compare [font coverage](phase-4-gameplay.md#font-coverage-in-the-previews), caret, wrap and a present-font control before selecting by font capability. |
| Voyage | [`startupFileAlias`](#native-records-and-notebook-data) | Media can expose LISTE_PA.GES for liste_pages and TEXTESLA.DAT for textes_labo.dat. Try the short spelling only after the long lookup misses. | Supply both names with different contents, then only the short one. Prefer archive-level resolution if it respects precedence. |
| Island | [IslandFixedPropHooks](#island-legacy-props) | [Older notebooks](sequel-launch.md#three-reversed-points) can retain reversed points. On position writes with policy active, correct only the reverse of Shell B 118997 (114,308), Volcano note 5f8cf (343,48) and left hatch 11178d (96,157). | The hook sees every position write, without a save-version check. Compare an old and a clean notebook twice and move a different prop. Fixing future timer order cannot repair already persisted pairs. |

### Presentation settings

| Scope | Policy | Evidence and effect | Control or limit |
| --- | --- | --- | --- |
| World Broke | [`linearPresentation`](#transitions-and-palettes) | Indexed frames cannot directly represent every blended color. worldbroke_linear can request true-color output for an indexed project. The game keeps its indexed pixels. | Compare default and enabled fades with palette changes. Consider an independent renderer option. |

The [Windows pattern dissolve](keyboard-dispatch.md#the-retirement-photo) now gets its timing and pixel order from shared engine rules. Only the optional color blending remains specific to World Broke.

### Unresolved cases

No remaining title policies await classification. The [two retail controls](retail-binding.md) close the last cases from the [six-case audit](six-cases.md). This count covers the policies in this table only. General engine behavior still has the limits described below.

#### Control bar message order

English Windows TDTWB1.MPL, SHA-256 `f68ac3bd4662f5ef98f014224e95523d06a1077a578be38b4a6d9812b106b2bd`. In the bootStream starting at 0x9d4a, the GUID at absolute 0x8150d is dbf01a. Decode the instruction at 0x81612 as three little-endian 16-bit words and two 32-bit words. Opcode 0x898, flags zero, size 14, event 900/113. The Send loader in miniscript.cpp treats clear bit 0x04 as immediate. The next eight sends carry 171, 173, 172, 50, 5, 7, 6 and 526.

In the [3x replay](phase-5-regressions.md#full-replay) at 05:05:11, Back Behavior de054b consumed 113. Scene dbd7d6 then received Scene Started. Only afterwards did 3cde50 and 3cef25 consume 340 to enable and show the bar. Send::execute queues the extra before dispatching the original, but the immediate send runs on the virtual thread ahead of the FIFO queue. A queued original would reverse the order. Gallery D instead schedules its replies under the immediate Messenger dispatch. Sharing the callback does not give the two sites identical timing. The [original runtime](retail-binding.md#the-bar) reproduced the lost bar twice. The [disabled control](six-cases.md#the-control-bar) took the same wrong turn.

### Shared engine tests

Run each probe against the original Windows player and the patched engine with just the relevant predicate disabled. Use small independently authored scenes where possible. Capture the first differing event, target, value type and visible state. Promote a rule only when it explains the positive cases and preserves the controls. These are proposed experiments.

1. **Activation order.** Check PD03EE and the three startup warnings with the common Hide rule. Verify a redundant Hide produces no duplicate event, a visible peer appears, and a later Show works. Distinguish command Hides from silent teardown during a parent change.
2. **Local resolution.** Run [binding controls](player-binding.md) on duplicate names, missing names and aliases. Check the Album sound-effect modifier and visual child independently across scene moves. The [terminal variables](inline-aliases.md) now use the serialized project slots.
3. **Scheduler and initialization.** See [native order and remaining differences](scheduler.md), [frame order](#command-queue-and-frame-order) and [timer fairness](#timer-fairness). Still compare removing one active timer during another callback, a mixed queue of moves with Kill and the separate null ObjRefP assignment in Album.
4. **Visual lifecycle.** Compare [asset reassignment](visibility-lifecycle.md#reassigning-a-door) with an ordinary unpause, a stopped element and an inactive scene. Asset geometry and Rotator ink now use the [shared implementations](generic-operations.md).
5. **Native serialization and value types.** Startup readers already share typed list decoding. Compare the bytes and script-visible values of a point list and an ordinary scalar list in native and ScummVM restores. Check point assignment independently of the .object read. Neither the absent margin field nor the legacy fixed positions follow from a generic coercion rule.

**Keep content corrections separate.** A missing pair of Gallery D listeners and a disabled kit have different causes even though both involve messages. Do not auto-complete unanswered broadcasts, force-enable controls on scene return or change numerical comparisons globally. Check the [provisional contact rearm rule](phase-2-audit.md#what-belongs-in-the-engine) as well. It lives outside GameQuirks and can affect every title. Test two real contacts in one clock tick against recursive rearming before treating it as general player behavior.

### Hacks

A hack is a title-specific substitute for missing engine behavior. No such substitute remains in this register. The [Windows keyboard investigation](keyboard-dispatch.md) retired the last one. The Fairy Tale journal now uses [keyboard control characters](#keyboard-control-characters) shared with other projects. [Shared engine tests](#shared-engine-tests) describe limits on generalization.

### Quirks

A quirk corrects a specific mistake in the shipped game. The controls below distinguish direct evidence from a matching script in another edition.

#### Album

[`restoreMissingPointX`](#point-fields) repairs an [empty point field in the Factory](script-warnings.md#the-factory-belt). Only the Windows album41 suite installs it. Require a blank member write on a point variable by script 19efe3 with exactly four attributes in order, `etat`, `debug`, empty, `y`. Use the ordinary x proxy there. Both manual turn scripts explicitly write x. With the damaged script, a restored belt could face down and still pass horizontal parcels. Test rejection on a vertical belt, then turn it and deliver to Z. No saved fields change.

#### Fairy Tale

| Scope | Policy | Evidence and effect | Control or limit |
| --- | --- | --- | --- |
| English Windows | [`rangeAlias`](#missing-host-animation-range) | [Host spelling](fairy-tale.md) resolves chesttap to cheattap on the Set Builder host. Painting maps handflick to handfick on its host and Enabled to enable on three buttons. | Only after real label lookup fails. |

#### Island

| Scope | Policy | Evidence and effect | Control or limit |
| --- | --- | --- | --- |
| Island | [`integerPointVariable`](#cabin-photograph-weight) | [Cabin photo_a_afficher.Poids](phase-4-gameplay.md#the-weight-of-a-cabin-photograph) 1658b3 is declared as point (0,0) but receives a scalar weight. Construct an integer zero only for that declaration. | The [two-weight test](variable-object.md#two-different-island-weight-problems) caught data loss despite both prints appearing. [No inline alias](six-cases.md#two-weights) connects the two types. Retail loss remains unverified. |
| Island | [`readMissingField`](#margin-photograph-weight) | [Margin record](phase-4-gameplay.md#recovering-the-shared-photo-weight) 1a4875 lacks poids. On a miss read indice and fetch the corresponding poids from shared 1a18f4, as the page loader does. | An [ordinary failed lookup](variable-object.md#native-read-path) cannot supply the indexed weight. Retest a present field and an absent index separately. |
| Island | [`extraMessage`](#script-sends-and-destination) | [Retail C saves and D silently fails](phase-4-gameplay.md#retail-gallery-c-to-d). D lacks C's two loop completions. For active scene and target a4653, supply 255 for 165dd4 sending 65 and 254 for 15fc7c sending 58. The immediate Messenger path runs the original first. | [254 alone failed](phase-4-gameplay.md#gallery-d-test). Require 2103 and 2102 on 19f692 and writer 1a15d4 receiving 8 once. Check C unchanged. [Mid-D reload](phase-5-regressions.md#gallery-routes) resets stones. Saving after the win retains the fragment. |

#### World Broke

| Scope | Policy | Evidence and effect | Control or limit |
| --- | --- | --- | --- |
| World Broke | [`extraMessage`](#script-sends-and-destination) | [Retail loses the control bar](retail-binding.md#the-bar) after leaving the keypad. In dbd7d6 only, dbf01a sending 900/113 to eebdf also queues 900/340. | [Keep the immediate send first](#control-bar-message-order). After returning, require 3cde50, 3cef25 and menu 378ed0. The extra enable duplicates a restore-time send on initial entry. |
| World Broke | [`fixMessage`](#script-sends-and-destination) | VPVC01 sends the placeholder ambient to PodRoom. On 10cbc9 to d84434, author 488, replace that exact string with Pod Room Amb Final.aiff so lookup succeeds. | [Catalogue search](six-cases.md#the-missing-sound) found no such asset. Listen on entry and revisit. |
| World Broke | [`clearBoolean`](#manny-kit-state) | MN15 10c09d explicitly sets EkitDisabled 12e8b7 true at PC 56/57. On At Last Cel 805/0 clear that write so Manny's kit opens. Preserve PC 61's shared-scene assignment. | [Original MPX before and after](quirks.md#world-broke-on-original-data). Run shop and natural-busy at normal speed. The full route skips MN15. |

#### Forty photo slots

[`adjustComparison`](#notebook-capacity) protects all three notebooks with a comparison hook. The notebooks save 40 occupancy flags. [Retail Voyage](phase-4-gameplay.md#the-fortieth-photograph-in-retail-voyage) overwrote photo40 on shot 41 from an empty notebook. [Retail Album](phase-4-gameplay.md#retail-album-and-slot-51) wrote photo51 twice with occupancy forced full. Island shares the script pattern and has [ScummVM boundary tests](phase-4-gameplay.md#photo-test). Keep the evidence for the three games distinct.

| Site in OrderedCompareInstruction::execute | Why change that comparison |
| --- | --- |
| 105a87 | The search stops before the bound. Use 41 so it tests and marks slot 40. |
| 10b190 and 109ab1 | Limit the guards to 40. Album's nominal 51 exceeds the persisted flags. |
| Shutters 2c5de, 106ae, cd28e, 132061, 18b7d5, 1bb184, 5264d, 18417, a0a62, 15f16, 888536 | The name list can have holes. Read shared 1a18f4.occupe from 1 through 40. At the first free flag use left operand zero. If all are true use right plus one to select the game's warning 884. A failed read before a decision leaves operands alone. |

The [site checker](../tools/check-notebook-sites.py) verifies each opcode and its preceding reference to nbre_max_photo on the English Windows media. The hook matches instruction identity, script and upper bound. Shutter IDs and instruction positions vary by project. See [the site map and limits](keyboard-dispatch.md#thirty-six-comparisons). Recheck edited or localized programs separately. Preserve the existing save layout and warning script.

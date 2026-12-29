# mTropolis engine reference

[Build](../README.md) · [Engine](#engine) · [Plug-ins](#plug-ins) · [Game policies](#game-policies) · [Hacks](#hacks) · [Quirks](#quirks) · [Regenerate](#regeneration)

Start with a [numeric event](api/lookup.md#events-and-numeric-attributes) or [script attribute](api/lookup.md#script-attributes) to find the code behind a project record. Each case describes the behavior, a test to try and the affected C++ declarations. The [checklist](../CHECKLIST.md) records actual test results.

## Engine

| Guide | What to look for |
| --- | --- |
| [Project and scene lifecycle](api/runtime.md) | Loading, scene changes, parent changes, cloning and teardown |
| [Messages and scheduling](api/messages.md) | Delivery order, binding, incoming values, timers and script sends |
| [MiniScript and object access](api/scripting.md) | Functions, arithmetic, comparisons, child lookup, world manager and geometry |
| [Input, motion and text](api/interaction.md) | Mouse routing, cursors, collisions, focus, text editing and fonts |
| [Rendering and scrolling](api/graphics.md) | Frame updates, transitions, image conversion, viewports and effects |
| [Animation, video and sound](api/media.md) | Media loading, ranges, movie commands, cues and audio |
| [Saves and game integration](api/saves.md) | Files, notebook order, capacity and title-specific callbacks |

## Plug-ins

| Guide | What to look for |
| --- | --- |
| [Standard](api/standard.md) | Lists, object references and Windows 2.0 records |
| [Hoo Logic Bitmap](api/bitmap.md) | Capture, copy, scale, save and display a photograph |
| [Hoo Logic tools](api/hoologic.md) | Painting, key state, picture export and printing |
| [Thereware](api/thereware.md) | Rotator, Tracker, drawing and hit tests |
| [Fairy Tale](api/fairy.md) | Motion, Sparkle, AlienWriter and selection |
| [Opal · Clan and seasons](api/opal.md) | Startup, founding a clan, population, food and annual decisions |
| [Opal · Encounters and news](api/opal-events.md) | Event panels, scripting, outcomes, delayed news and the Saga |
| [Opal · Missions and trade](api/opal-trade.md) | Barter, caravans, diplomacy, treasure and competing orders |
| [Opal · Skills and campaign](api/opal-campaign.md) | Tests, injuries, quests, checkpoints and endings |

## Reading the tables

The [patch series](../patches/series) changes **1,392 entries in 39 files across 155 cases** at ScummVM `2bbefad4a420d18cb50a67e18749df05638f1c9e`. Declarations and definitions count separately. The script interface is a subset.

File names start at `engines/mtropolis/`. A link shows the declaration line in the patched source and opens the first relevant patch line. Removed entries use the original line. Scope omits `MTropolis`. Field renames appear as removal and addition. For a changed signature the earlier form appears below the current one.

Engine digest `ac425b89722f7d9003742ff0cd6beccdd55263ed299cdf874757bfe34a56b273`.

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

For a photograph follow [Bitmap capture and compositing](api/bitmap.md#bitmap-capture-and-compositing) -> [Bitmap variable and storage](api/bitmap.md#bitmap-variable-and-storage) -> [Bitmap scaling](api/bitmap.md#bitmap-scaling) -> [Bitmap files](api/bitmap.md#bitmap-files) -> [Bitmap display and removal](api/bitmap.md#bitmap-display-and-removal). Capture can be copied in the same dispatch before the renderer supplies the pixels. File import is the cold-start path.

**Album example.** In the [English Windows camera trace](album-camera.md#camera), album412.MPX offset 0x12022 binds event (900,93) to Bitmap 19e681. At dispatch the owner 1a47a3 reserves the surface. The page-turn script at 0x3412b can copy image.object before renderNormalElement fills the 130 by 75 image. The display record at 0x270a6 uses (900,94). Replacing the surface on scale preserves the earlier copy. On (900,655) script 19f3cc at 0x28f1a copies a string path. Treating that string as an object reference would change the value type. Album supplies these info numbers.

For a drag follow [Tracker input](api/thereware.md#tracker-input) -> [Rotator fields and geometry](api/thereware.md#rotator-fields-and-geometry) -> [Rotated drawing and hit tests](api/thereware.md#rotated-drawing-and-hit-tests). See [field identification and rounding](phase-2-audit.md#rotator-field-identification).

## Regression evidence

Compare the cases above with [World Broke playback](quirks.md#synchronized-3x-replay-on-original-media), [Album factory state](album-windows-factory-state.md), [camera](album-camera.md), [Voyage rings](voyage.md#istanbul-rings-and-frog), [Nile](voyage.md#from-the-archives-to-the-nile), [Island telescope](sequel-launch.md#tracking-the-telescope) and [restore race](sequel-launch.md#restore-race-reproduced). These traces span different builds. Use the [checklist](../CHECKLIST.md) to plan a new run.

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

Edit [case assignments](../tools/api-cases.txt) in blocks of heading, behavior, regression and one file-qualified key per line. Assign each heading once in [page order](../tools/api-pages.txt). In the [quirk register](../tools/api-quirks.txt) use @member for each GameQuirks field and method. Generation checks the names and links them to the signature tables. Review individual callback branches manually. Omit --check to regenerate. [The generator](../tools/api-inventory.py) replays the manifest, parses both sides with Tree-sitter and checks changed lines against declarations. It rejects unknown edited code, duplicate assignments, missing keys and stale entries. It treats CORO_BEGIN_DEFINITION blocks as single handlers and nested lambdas as part of their owner. Signatures omit bodies, initializer lists and comments. Edited enums and unions show just the relevant members. The game table omits its initializer. Includes, access labels, forward declarations and brace-only edits are excluded. This checks source coverage. ABI and gameplay tests remain separate.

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

[Boot and project policy](api/runtime.md#boot-and-project-policy) installs Hacks::game by boot ID. [`expectedProject`](api/runtime.md#boot-and-project-policy) is a guard. After loadFromDescription, Runtime::runFrame clears the policy unless the platform is Windows and the selected Albert project matches album41, voyage or ile_myst respectively. This check happens after loading. A negative test should inspect load-time decisions as well as the final flags. World Broke relies on MTBOOT_WORLDBROKE_EN. The [developer detection overrides](#developer-detection) only affect launch eligibility.

### File, font and save compatibility

ScummVM already opens files through its archive and save interfaces. The engine still needs the game's names, record layout and fallback order. For example, Voyage tries two known CD spellings. It never generates DOS filenames. The font row selects glyphs from a substitute font. The Island hook preserves playability of earlier saves.

| Scope | Policy | Evidence and effect | Control or limit |
| --- | --- | --- | --- |
| Trilogy | [`nativeStartupFiles`](api/runtime.md#boot-and-project-policy) and [`isFactorySave`](api/saves.md#startup-file-selection) | Startup-folder liste_pages supplies native page lists. All three laboratories use [standalone typed lists](native-lists.md). The factory sauve compound 19fbbe seeds the [first notebook](album-windows-factory-state.md). An empty user profile lacks both. | Replace the readers when native records load by type. Check blank, existing and corrupt named saves. Only absence permits factory fallback. Keep the prompt path separate. |
| Trilogy and Fairy Tale | [`useMonoStrikes`](api/interaction.md#calculated-labels-and-fonts) | Missing requested fonts change notebook glyph advances. The fallback can select monochrome strikes. This is separate from distributing a substitute font. | Compare [font coverage](phase-4-gameplay.md#font-coverage-in-the-previews), caret, wrap and a present-font control before selecting by font capability. |
| Voyage | [`startupFileAlias`](api/saves.md#native-records-and-notebook-data) | Media can expose LISTE_PA.GES for liste_pages and TEXTESLA.DAT for textes_labo.dat. Try the short spelling only after the long lookup misses. | Supply both names with different contents, then only the short one. Prefer archive-level resolution if it respects precedence. |
| Island | [IslandFixedPropHooks](api/saves.md#island-legacy-props) | [Older notebooks](sequel-launch.md#three-reversed-points) can retain reversed points. On position writes with policy active, correct only the reverse of Shell B 118997 (114,308), Volcano note 5f8cf (343,48) and left hatch 11178d (96,157). | The hook sees every position write, without a save-version check. Compare an old and a clean notebook twice and move a different prop. Fixing future timer order cannot repair already persisted pairs. |

### Presentation settings

| Scope | Policy | Evidence and effect | Control or limit |
| --- | --- | --- | --- |
| World Broke | [`linearPresentation`](api/graphics.md#transitions-and-palettes) | Indexed frames cannot directly represent every blended color. worldbroke_linear can request true-color output for an indexed project. The game keeps its indexed pixels. | Compare default and enabled fades with palette changes. Consider an independent renderer option. |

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
3. **Scheduler and initialization.** See [native order and remaining differences](scheduler.md), [frame order](api/messages.md#command-queue-and-frame-order) and [timer fairness](api/messages.md#timer-fairness). Still compare removing one active timer during another callback, a mixed queue of moves with Kill and the separate null ObjRefP assignment in Album.
4. **Visual lifecycle.** Compare [asset reassignment](visibility-lifecycle.md#reassigning-a-door) with an ordinary unpause, a stopped element and an inactive scene. Asset geometry and Rotator ink now use the [shared implementations](generic-operations.md).
5. **Native serialization and value types.** Startup readers already share typed list decoding. Compare the bytes and script-visible values of a point list and an ordinary scalar list in native and ScummVM restores. Check point assignment independently of the .object read. Neither the absent margin field nor the legacy fixed positions follow from a generic coercion rule.

**Keep content corrections separate.** A missing pair of Gallery D listeners and a disabled kit have different causes even though both involve messages. Do not auto-complete unanswered broadcasts, force-enable controls on scene return or change numerical comparisons globally. Check the [provisional contact rearm rule](phase-2-audit.md#what-belongs-in-the-engine) as well. It lives outside GameQuirks and can affect every title. Test two real contacts in one clock tick against recursive rearming before treating it as general player behavior.

### Hacks

A hack is a title-specific substitute for missing engine behavior. No such substitute remains in this register. The [Windows keyboard investigation](keyboard-dispatch.md) retired the last one. The Fairy Tale journal now uses [keyboard control characters](api/interaction.md#keyboard-control-characters) shared with other projects. [Shared engine tests](#shared-engine-tests) describe limits on generalization.

### Quirks

A quirk corrects a specific mistake in the shipped game. The controls below distinguish direct evidence from a matching script in another edition.

#### Album

[`restoreMissingPointX`](api/scripting.md#point-fields) repairs an [empty point field in the Factory](script-warnings.md#the-factory-belt). Only the Windows album41 suite installs it. Require a blank member write on a point variable by script 19efe3 with exactly four attributes in order, `etat`, `debug`, empty, `y`. Use the ordinary x proxy there. Both manual turn scripts explicitly write x. With the damaged script, a restored belt could face down and still pass horizontal parcels. Test rejection on a vertical belt, then turn it and deliver to Z. No saved fields change.

#### Fairy Tale

| Scope | Policy | Evidence and effect | Control or limit |
| --- | --- | --- | --- |
| English Windows | [`rangeAlias`](api/media.md#missing-host-animation-range) | [Host spelling](fairy-tale.md) resolves chesttap to cheattap on the Set Builder host. Painting maps handflick to handfick on its host and Enabled to enable on three buttons. | Only after real label lookup fails. |

#### Island

| Scope | Policy | Evidence and effect | Control or limit |
| --- | --- | --- | --- |
| Island | [`integerPointVariable`](api/saves.md#cabin-photograph-weight) | [Cabin photo_a_afficher.Poids](phase-4-gameplay.md#the-weight-of-a-cabin-photograph) 1658b3 is declared as point (0,0) but receives a scalar weight. Construct an integer zero only for that declaration. | The [two-weight test](variable-object.md#two-different-island-weight-problems) caught data loss despite both prints appearing. [No inline alias](six-cases.md#two-weights) connects the two types. Retail loss remains unverified. |
| Island | [`readMissingField`](api/saves.md#margin-photograph-weight) | [Margin record](phase-4-gameplay.md#recovering-the-shared-photo-weight) 1a4875 lacks poids. On a miss read indice and fetch the corresponding poids from shared 1a18f4, as the page loader does. | An [ordinary failed lookup](variable-object.md#native-read-path) cannot supply the indexed weight. Retest a present field and an absent index separately. |
| Island | [`extraMessage`](api/messages.md#script-sends-and-destination) | [Retail C saves and D silently fails](phase-4-gameplay.md#retail-gallery-c-to-d). D lacks C's two loop completions. For active scene and target a4653, supply 255 for 165dd4 sending 65 and 254 for 15fc7c sending 58. The immediate Messenger path runs the original first. | [254 alone failed](phase-4-gameplay.md#gallery-d-test). Require 2103 and 2102 on 19f692 and writer 1a15d4 receiving 8 once. Check C unchanged. [Mid-D reload](phase-5-regressions.md#gallery-routes) resets stones. Saving after the win retains the fragment. |

#### World Broke

| Scope | Policy | Evidence and effect | Control or limit |
| --- | --- | --- | --- |
| World Broke | [`extraMessage`](api/messages.md#script-sends-and-destination) | [Retail loses the control bar](retail-binding.md#the-bar) after leaving the keypad. In dbd7d6 only, dbf01a sending 900/113 to eebdf also queues 900/340. | [Keep the immediate send first](#control-bar-message-order). After returning, require 3cde50, 3cef25 and menu 378ed0. The extra enable duplicates a restore-time send on initial entry. |
| World Broke | [`fixMessage`](api/messages.md#script-sends-and-destination) | VPVC01 sends the placeholder ambient to PodRoom. On 10cbc9 to d84434, author 488, replace that exact string with Pod Room Amb Final.aiff so lookup succeeds. | [Catalogue search](six-cases.md#the-missing-sound) found no such asset. Listen on entry and revisit. |
| World Broke | [`clearBoolean`](api/saves.md#manny-kit-state) | MN15 10c09d explicitly sets EkitDisabled 12e8b7 true at PC 56/57. On At Last Cel 805/0 clear that write so Manny's kit opens. Preserve PC 61's shared-scene assignment. | [Original MPX before and after](quirks.md#world-broke-on-original-data). Run shop and natural-busy at normal speed. The full route skips MN15. |

#### Forty photo slots

[`adjustComparison`](api/saves.md#notebook-capacity) protects all three notebooks with a comparison hook. The notebooks save 40 occupancy flags. [Retail Voyage](phase-4-gameplay.md#the-fortieth-photograph-in-retail-voyage) overwrote photo40 on shot 41 from an empty notebook. [Retail Album](phase-4-gameplay.md#retail-album-and-slot-51) wrote photo51 twice with occupancy forced full. Island shares the script pattern and has [ScummVM boundary tests](phase-4-gameplay.md#photo-test). Keep the evidence for the three games distinct.

| Site in OrderedCompareInstruction::execute | Why change that comparison |
| --- | --- |
| 105a87 | The search stops before the bound. Use 41 so it tests and marks slot 40. |
| 10b190 and 109ab1 | Limit the guards to 40. Album's nominal 51 exceeds the persisted flags. |
| Shutters 2c5de, 106ae, cd28e, 132061, 18b7d5, 1bb184, 5264d, 18417, a0a62, 15f16, 888536 | The name list can have holes. Read shared 1a18f4.occupe from 1 through 40. At the first free flag use left operand zero. If all are true use right plus one to select the game's warning 884. A failed read before a decision leaves operands alone. |

The [site checker](../tools/check-notebook-sites.py) verifies each opcode and its preceding reference to nbre_max_photo on the English Windows media. The hook matches instruction identity, script and upper bound. Shutter IDs and instruction positions vary by project. See [the site map and limits](keyboard-dispatch.md#thirty-six-comparisons). Recheck edited or localized programs separately. Preserve the existing save layout and warning script.

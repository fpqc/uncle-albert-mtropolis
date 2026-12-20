# mTropolis implementation and API inventory

[Build](../README.md) / [Game policies](#game-policies) / [Hacks](#hacks) / [Quirks](#quirks) / [Phase 2 audit](phase-2-audit.md) / [Reproduction](#regeneration) / [Diary](dev-diary.md#following-a-photograph)

ScummVM `2bbefad4a420d18cb50a67e18749df05638f1c9e` with [patches/series](../patches/series). Verified 407 mapped entries in 27 files across 47 cases. Engine digest `8f1655cc92d687da98d32d4c558594ad608ef435dce0d2cc48f966f0b8049341`.

Every section gives the behavior, game requirement and a proposed regression. Use the [checklist](../CHECKLIST.md) for actual validation status. The tables count declarations and definitions separately. Fields, nested types, helpers and macro handlers are included. These are internal C++ contracts. The script interface is a smaller subset. Jump to [events](#events-and-numeric-attributes), [attributes](#script-attributes), [plug-ins](#plug-in-dispatch) or [integration](#c-integration-notes).

Paths start at engines/mtropolis/ in the patched tree. Line links open the first changed line in the corresponding patch. The source number is the declaration start. Scope omits MTropolis. Inside a namespace or class, combine Scope with the name in the signature. A previous signature is shown only when it differs. Removed rows use the original source line. A field rename appears as removal plus addition.

## Find a subsystem

| Cases | Entries |
| --- | ---: |
| [Boot and project policy](#boot-and-project-policy) | 16 |
| [Binding copied locals](#binding-copied-locals) | 4 |
| [Aliases and clone ownership](#aliases-and-clone-ownership) | 12 |
| [Command queue and frame order](#command-queue-and-frame-order) | 2 |
| [Tree insertion and layers](#tree-insertion-and-layers) | 6 |
| [Element identity and loop](#element-identity-and-loop) | 2 |
| [Behavior navigation](#behavior-navigation) | 3 |
| [World manager and cursor](#world-manager-and-cursor) | 10 |
| [Scene stack and return](#scene-stack-and-return) | 7 |
| [Visibility and mouse routing](#visibility-and-mouse-routing) | 10 |
| [Geometry and dragging](#geometry-and-dragging) | 12 |
| [Contacts and boundaries](#contacts-and-boundaries) | 8 |
| [Vectors and point writes](#vectors-and-point-writes) | 10 |
| [Reference comparison](#reference-comparison) | 2 |
| [Notebook capacity](#notebook-capacity) | 2 |
| [Script sends and destination](#script-sends-and-destination) | 6 |
| [Object reference variables](#object-reference-variables) | 8 |
| [List insertion and types](#list-insertion-and-types) | 7 |
| [Notebook position order](#notebook-position-order) | 6 |
| [Startup file selection](#startup-file-selection) | 6 |
| [Native records and notebook data](#native-records-and-notebook-data) | 11 |
| [Motion and path endpoints](#motion-and-path-endpoints) | 11 |
| [Timer fairness](#timer-fairness) | 9 |
| [Cabin photograph weight](#cabin-photograph-weight) | 2 |
| [Empty object references](#empty-object-references) | 2 |
| [Margin photograph weight](#margin-photograph-weight) | 3 |
| [Manny kit state](#manny-kit-state) | 2 |
| [Photo path lookup](#photo-path-lookup) | 4 |
| [Bitmap variable and storage](#bitmap-variable-and-storage) | 17 |
| [Bitmap capture and compositing](#bitmap-capture-and-compositing) | 14 |
| [Bitmap files](#bitmap-files) | 22 |
| [Bitmap display and removal](#bitmap-display-and-removal) | 18 |
| [Bitmap scaling](#bitmap-scaling) | 10 |
| [Rotator fields and geometry](#rotator-fields-and-geometry) | 41 |
| [Tracker input](#tracker-input) | 8 |
| [Movie commands and ranges](#movie-commands-and-ranges) | 6 |
| [Movie colors](#movie-colors) | 3 |
| [Asset writes and preloading](#asset-writes-and-preloading) | 18 |
| [Image clipping and conversion](#image-clipping-and-conversion) | 8 |
| [Rotated drawing and hit tests](#rotated-drawing-and-hit-tests) | 13 |
| [Media cue ranges](#media-cue-ranges) | 5 |
| [Resume and sound activation](#resume-and-sound-activation) | 3 |
| [Text focus and editing](#text-focus-and-editing) | 13 |
| [Calculated labels and fonts](#calculated-labels-and-fonts) | 6 |
| [Transitions and palettes](#transitions-and-palettes) | 13 |
| [World Broke registration](#world-broke-registration) | 2 |
| [Island legacy props](#island-legacy-props) | 4 |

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
| `kElementUpdatedCalculated` | 219 | [Text focus and editing](#text-focus-and-editing) |
| `kElementDisableEdit` | 220 | [Text focus and editing](#text-focus-and-editing) |
| `kClone` | 226 | [Command queue and frame order](#command-queue-and-frame-order) |
| `kKill` | 228 | [Command queue and frame order](#command-queue-and-frame-order) |
| `kMouseDown` | 301 | [Tracker input](#tracker-input) |
| `kMouseUp` | 302 | [Tracker input](#tracker-input) |
| `kMouseTracking` | 307 | [Tracker input](#tracker-input) |
| `kSharedSceneSceneChanged` | 402 | [Scene stack and return](#scene-stack-and-return) |
| `kSharedSceneNoNextScene` | 403 | [Scene stack and return](#scene-stack-and-return) |
| `kSharedSceneNoPrevScene` | 404 | [Scene stack and return](#scene-stack-and-return) |
| `kMotionStarted` | 501 | [Motion and path endpoints](#motion-and-path-endpoints) |
| `kMotionEnded` | 502 | [Motion and path endpoints](#motion-and-path-endpoints) |
| `kAtLastCel` | 805 | [World Broke registration](#world-broke-registration) |
| `kAuthorMessage` | 900 | [Boot and project policy](#boot-and-project-policy), [Script sends and destination](#script-sends-and-destination), [Tracker input](#tracker-input), [World Broke registration](#world-broke-registration) |
| `kParentEnabled` | 2001 | [Scene stack and return](#scene-stack-and-return) |

Additional context includes Show 222, Hide 223 and Parent Changed 227. Movie Stop 202 replaces Pause 801 in the modified notification. Attribute 57 is loop. Other existing attribute codes include width 2, height 3, range 5, text 7 and visible 58. Get 1300 and Set 1200 are events. Script name lookup also works independently of numeric IDs. For Author Message 900, World Broke info 488 selects the ambient repair and 113 can enqueue 340. At Last Cel 805 uses info zero for Manny. See the [exact predicates](phase-2-audit.md#the-day-the-world-broke).

## Script attributes

Literal attribute tests on added lines are indexed below. Also follow loop, visible, parent, range.start and range.end through their existing dispatch branches. Behavior children and calculated label names come from each project.

| Attribute | Implementation |
| --- | --- |
| `angle` | [Rotator fields and geometry](#rotator-fields-and-geometry) |
| `asset` | [Asset writes and preloading](#asset-writes-and-preloading), [Movie commands and ranges](#movie-commands-and-ranges) |
| `autosharedscene` | [World manager and cursor](#world-manager-and-cursor) |
| `axisoffset` | [Rotator fields and geometry](#rotator-fields-and-geometry) |
| `cursor` | [World manager and cursor](#world-manager-and-cursor) |
| `cursorelement` | [World manager and cursor](#world-manager-and-cursor) |
| `cursorhotspot` | [World manager and cursor](#world-manager-and-cursor) |
| `element` | [Behavior navigation](#behavior-navigation) |
| `globalposition` | [Geometry and dragging](#geometry-and-dragging) |
| `height` | [Bitmap variable and storage](#bitmap-variable-and-storage), [Rotator fields and geometry](#rotator-fields-and-geometry) |
| `ink` | [Rotator fields and geometry](#rotator-fields-and-geometry) |
| `insert` | [List insertion and types](#list-insertion-and-types) |
| `object` | [Bitmap variable and storage](#bitmap-variable-and-storage), [Photo path lookup](#photo-path-lookup), [Reference comparison](#reference-comparison) |
| `objectid` | [Element identity and loop](#element-identity-and-loop) |
| `preload` | [Asset writes and preloading](#asset-writes-and-preloading) |
| `size` | [Rotator fields and geometry](#rotator-fields-and-geometry) |
| `width` | [Bitmap variable and storage](#bitmap-variable-and-storage), [Rotator fields and geometry](#rotator-fields-and-geometry) |
| `x` | [Geometry and dragging](#geometry-and-dragging), [Rotator fields and geometry](#rotator-fields-and-geometry) |
| `y` | [Geometry and dragging](#geometry-and-dragging), [Rotator fields and geometry](#rotator-fields-and-geometry) |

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

For a photograph follow [Bitmap capture and compositing](#bitmap-capture-and-compositing) -> [Bitmap variable and storage](#bitmap-variable-and-storage) -> [Bitmap scaling](#bitmap-scaling) -> [Bitmap files](#bitmap-files) -> [Photo path lookup](#photo-path-lookup) -> [Bitmap display and removal](#bitmap-display-and-removal). Capture can be copied in the same dispatch before the renderer supplies the pixels. File import is the cold-start path.

**Album example.** In the [English Windows camera trace](album-camera.md#camera), album412.MPX offset 0x12022 binds event (900,93) to Bitmap 19e681. At dispatch the owner 1a47a3 reserves the surface. The page-turn script at 0x3412b can copy image.object before renderNormalElement fills the 130 by 75 image. The display record at 0x270a6 uses (900,94). Replacing the surface on scale preserves the earlier copy. On (900,655) script 19f3cc at 0x28f1a copies a string path. Treating that string as an object reference would change the value type. Album supplies these info numbers.

For a drag follow [Tracker input](#tracker-input) -> [Rotator fields and geometry](#rotator-fields-and-geometry) -> [Rotated drawing and hit tests](#rotated-drawing-and-hit-tests). See [field identification and rounding](phase-2-audit.md#rotator-field-identification).

## Boot and project policy

Install the edition suite at player startup. Inherit its pointer down linking scopes. Notebook defaults are shared, then specialized by project. World Broke can request RGB output while the game stays indexed. The root policy is checked again in runFrame. Expected notebook names are album41, voyage and ile_myst.

**Regression** - All four. Launch from separate cold directories, then try a mismatched project and verify no notebook remap.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [runtime.cpp:4110](../patches/engine/01-runtime.patch#L269) | - | `void ObjectLinkingScope::setParent(ObjectLinkingScope *parent)` |
| Added | [runtime.h:1312](../patches/engine/01-runtime.patch#L1490) | `ObjectLinkingScope` | `void setQuirks(const GameQuirks *quirks)` |
| Added | [runtime.h:1313](../patches/engine/01-runtime.patch#L1491) | `ObjectLinkingScope` | `const GameQuirks *getQuirks() const` |
| Added | [runtime.h:1326](../patches/engine/01-runtime.patch#L1502) | `ObjectLinkingScope` | `const GameQuirks *_quirks = nullptr` |
| Added | [hacks.cpp:131](../patches/engine/07-game-quirks.patch#L67) | `HackSuites` | `static void addNotebookQuirks(GameQuirks &q)` |
| Added | [hacks.cpp:180](../patches/engine/07-game-quirks.patch#L116) | `HackSuites` | `void addMagicalAlbumQuirks(const MTropolisGameDescription &desc, Hacks &hacks)` |
| Added | [hacks.cpp:207](../patches/engine/07-game-quirks.patch#L143) | `HackSuites` | `void addFabulousVoyageQuirks(const MTropolisGameDescription &desc, Hacks &hacks)` |
| Added | [hacks.cpp:256](../patches/engine/07-game-quirks.patch#L192) | `HackSuites` | `void addMysteriousIslandQuirks(const MTropolisGameDescription &desc, Hacks &hacks)` |
| Added | [hacks.h:51](../patches/engine/07-game-quirks.patch#L243) | - | `struct GameQuirks` |
| Added | [hacks.h:52](../patches/engine/07-game-quirks.patch#L244) | `GameQuirks` | `const char *expectedProject = nullptr` |
| Added | [hacks.h:53](../patches/engine/07-game-quirks.patch#L245) | `GameQuirks` | `bool nativeStartupFiles = false` |
| Added | [hacks.h:107](../patches/engine/07-game-quirks.patch#L281) | `Hacks` | `GameQuirks game` |
| Added | [hacks.h:124](../patches/engine/07-game-quirks.patch#L290) | `HackSuites` | `void addMagicalAlbumQuirks(const MTropolisGameDescription &desc, Hacks &hacks)` |
| Added | [hacks.h:125](../patches/engine/07-game-quirks.patch#L291) | `HackSuites` | `void addFabulousVoyageQuirks(const MTropolisGameDescription &desc, Hacks &hacks)` |
| Added | [hacks.h:126](../patches/engine/07-game-quirks.patch#L292) | `HackSuites` | `void addMysteriousIslandQuirks(const MTropolisGameDescription &desc, Hacks &hacks)` |
| Changed | [mtropolis.cpp:107](../patches/engine/08-player.patch#L8) | - | `Common::Error MTropolisEngine::run()` |

## Binding copied locals

For MiniScript locals, keep an ID match with the expected name. For a mismatched modifier, look up a named modifier from the nearest scope outwards, keeping the ID if no candidate exists. Preserve the existing fallback on missing IDs. Global references and structural matches keep their old path. The remaining Album cardass callback handles a structural child outside modifier lookup. See the [original player trace](player-binding.md).

**Regression** - Album ball expansion after restoring Frog, Voyage frog restart and World Broke garden. Repeat on a clone with a different sibling name and check the stale-ID repair stays off.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [runtime.cpp:4178](../patches/engine/01-runtime.patch#L277) | - | `Common::WeakPtr<RuntimeObject> ObjectLinkingScope::resolveLocal(uint32 guid, const Common::String &name) const` |
| Added | [runtime.h:1316](../patches/engine/01-runtime.patch#L1494) | `ObjectLinkingScope` | `Common::WeakPtr<RuntimeObject> resolveLocal(uint32 guid, const Common::String &name) const` |
| Changed | [miniscript.cpp:93](../patches/engine/02-script-and-data.patch#L50) | - | `void MiniscriptReferences::linkInternalReferences(ObjectLinkingScope *scope)` |
| Added | [hacks.h:69](../patches/engine/07-game-quirks.patch#L261) | `GameQuirks` | `void (*repairLocal)(const ObjectLinkingScope &, uint32, const Common::String &, Common::WeakPtr<RuntimeObject> &) = nullptr` |

## Aliases and clone ownership

Walk structural and modifier children during remapping. Visit the Messenger with-value rather than relying on a cached source. Register instantiated aliases under the authored ID. When instantiating a Windows alias, let nested string and list copies share storage only with a project variable matching the header key, one-based slot, kind and name. Copy the header fields with the variable. A missing or stale slot keeps the clone private.

**Regression** - World Broke terminal and Album copied tools. Change a shared terminal value, revisit and check that ordinary clone-local variables remain separate.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [runtime.cpp:238](../patches/engine/01-runtime.patch#L16) | - | `void ModifierChildCloner::visitChildModifierRef(Common::SharedPtr<Modifier> &modifier)` |
| Changed | [runtime.cpp:351](../patches/engine/01-runtime.patch#L34) | - | `void ObjectRefRemapper::visitChildStructuralRef(Common::SharedPtr<Structural> &structural)` |
| Changed | [runtime.cpp:356](../patches/engine/01-runtime.patch#L45) | - | `void ObjectRefRemapper::visitChildModifierRef(Common::SharedPtr<Modifier> &modifier)` |
| Changed | [runtime.cpp:2300](../patches/engine/01-runtime.patch#L84) | - | `void MessengerSendSpec::visitInternalReferences(IStructuralReferenceVisitor *visitor)` |
| Changed | [runtime.cpp:3832](../patches/engine/01-runtime.patch#L243) | - | `void Structural::materializeDescendents(Runtime *runtime, ObjectLinkingScope *outerScope)` |
| Removed | [runtime.h:1140](../patches/engine/01-runtime.patch#L1482) | `MessengerSendSpec` | `Common::WeakPtr<Modifier> _resolvedVarSource` |
| Added | [runtime.cpp:11089](../patches/engine/01-runtime.patch#L1448) | - | `void VariableModifier::linkSharedStorage(Project *project)` |
| Added | [runtime.h:3179](../patches/engine/01-runtime.patch#L1696) | `VariableModifier` | `void linkSharedStorage(Project *project)` |
| Added | [runtime.h:3207](../patches/engine/01-runtime.patch#L1706) | `VariableModifier` | `uint32 _aliasKey = 0` |
| Added | [runtime.h:3208](../patches/engine/01-runtime.patch#L1707) | `VariableModifier` | `uint16 _aliasSlot = 0` |
| Changed | [runtime.cpp:11068](../patches/engine/01-runtime.patch#L1439) | - | `VariableModifier::VariableModifier(const VariableModifier &other)` |
| Changed | [modifiers.cpp:3720](../patches/engine/03-modifiers-and-saves.patch#L277) | - | `bool StringVariableModifier::load(ModifierLoaderContext &context, const Data::StringVariableModifier &data)` |

## Command queue and frame order

Queue Clone and Kill for runtime handling. Before a move or clone, run eligible scheduled work. Deliver queued messages before a waiting move unless a low-level scene transition is pending. Drain moves in order, including moves enqueued by a move. Once cloning begins, further moves wait for the next poll. Default clone visibility waits for the move queue. Kill still follows clone processing. Also revoke notebook policy on platform or project mismatch and gate transition presentation and autoplay.

**Regression** - Album 00-depart. Enumerate tools at zero delay, reparent one, kill its old owner and verify one visible surviving copy. Compare the [native restore trace](scheduler.md#native-order). Verify Garden 9f8a8 sends 51, then 19e971 receives Parent Changed before Kill of 1a11a4.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [runtime.cpp:3885](../patches/engine/01-runtime.patch#L256) | - | `CORO_BEGIN_DEFINITION(Structural::StructuralConsumeCommandCoroutine)` |
| Changed | [runtime.cpp:4721](../patches/engine/01-runtime.patch#L347) | - | `bool Runtime::runFrame()` |

## Tree insertion and layers

Default addChild appends on load. A move prepends. A clone follows its source and queues visibility after initialization. Collect eligible scene layers before splicing, reserve a block for the copy and guard overflow.

**Regression** - Album scale. Check Previous and Next Element, successive copies, sparse layers 2 and 5 and overflow at 65534. Factory must open.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [runtime.cpp:3688](../patches/engine/01-runtime.patch#L225) | - | `void Structural::addChild(const Common::SharedPtr<Structural> &child, const Structural *after, bool prepend)`<br>Previously `void Structural::addChild(const Common::SharedPtr<Structural>& child)` |
| Changed | [runtime.cpp:5494](../patches/engine/01-runtime.patch#L610) | - | `void Runtime::executeChangeObjectParent(RuntimeObject *object, RuntimeObject *newParent)` |
| Added | [runtime.cpp:5566](../patches/engine/01-runtime.patch#L625) | - | `static void collectSceneLayers(Structural *parent, Common::Array<VisualElement *> &layers)` |
| Added | [runtime.cpp:5574](../patches/engine/01-runtime.patch#L633) | - | `static void insertCloneLayers(VisualElement *scene, Structural *copy)` |
| Changed | [runtime.cpp:5606](../patches/engine/01-runtime.patch#L673) | - | `void Runtime::executeCloneObject(RuntimeObject *object)` |
| Changed | [runtime.h:2232](../patches/engine/01-runtime.patch#L1598) | `Structural` | `void addChild(const Common::SharedPtr<Structural> &child, const Structural *after = nullptr, bool prepend = false)`<br>Previously `void addChild(const Common::SharedPtr<Structural> &child)` |

## Element identity and loop

Read objectid as the element runtime GUID so clones differ. Return the Boolean loop flag instead of the paused flag and register loop for Get/Set. Attribute lookup can hot-load a scene to resolve its contents.

**Regression** - Album libraries. Read two copies, verify distinct IDs and query a dormant page without starting its audio.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [runtime.cpp:3398](../patches/engine/01-runtime.patch#L189) | - | `bool Structural::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |
| Changed | [runtime.cpp:4654](../patches/engine/01-runtime.patch#L339) | - | `Runtime::Runtime(OSystem *system, Audio::Mixer *mixer, ISaveUIProvider *saveProvider, ILoadUIProvider *loadProvider, const Common::SharedPtr<SubtitleRenderer> &subRenderer)` |

## Behavior navigation

Resolve behavior children by case-insensitive name. A child variable yields its own write proxy. Distinguish assigning parent from a chained parent write and address the structural owner through element. Compound variables expose their child message container.

**Regression** - Album tools. Set a behavior child, change its parent, then send a cascading message to the compound and count deliveries.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [runtime.cpp:10780](../patches/engine/01-runtime.patch#L1392) | - | `bool Modifier::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |
| Changed | [runtime.cpp:10836](../patches/engine/01-runtime.patch#L1407) | - | `MiniscriptInstructionOutcome Modifier::writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &writeProxy, const Common::String &attrib)` |
| Added | [modifiers.h:1123](../patches/engine/03-modifiers-and-saves.patch#L310) | `CompoundVariableModifier` | `IModifierContainer *getMessagePropagationContainer() override` |

## World manager and cursor

Accept Boolean autosharedscene, point cursorhotspot and cursor or cursorelement writes. Subtract the hotspot from the cached pointer position. Log missing cursor graphics. Only World Broke ddbe0a treats encoded true as a request to clear the element.

**Regression** - World Broke cursor release and Album tools. Set a nonzero hotspot and verify the tip stays under the mouse through a scene change.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [runtime.cpp:3032](../patches/engine/01-runtime.patch#L137) | - | `MiniscriptInstructionOutcome WorldManagerInterface::writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &result, const Common::String &attrib)` |
| Added | [runtime.cpp:3126](../patches/engine/01-runtime.patch#L159) | - | `MiniscriptInstructionOutcome WorldManagerInterface::setAutoSharedScene(MiniscriptThread *thread, const DynamicValue &value)` |
| Changed | [runtime.cpp:3148](../patches/engine/01-runtime.patch#L174) | - | `MiniscriptInstructionOutcome WorldManagerInterface::setCursor(MiniscriptThread *thread, const DynamicValue &value)` |
| Changed | [runtime.cpp:6877](../patches/engine/01-runtime.patch#L806) | - | `void Runtime::updateMainWindowCursor()` |
| Changed | [runtime.cpp:7298](../patches/engine/01-runtime.patch#L844) | - | `void Runtime::updateCursorElementPosition()` |
| Added | [runtime.h:1676](../patches/engine/01-runtime.patch#L1540) | `Runtime` | `void setAutoSharedScene(bool enabled)` |
| Added | [runtime.h:2147](../patches/engine/01-runtime.patch#L1577) | `WorldManagerInterface` | `const Common::Point &getCursorHotspot() const` |
| Added | [runtime.h:2156](../patches/engine/01-runtime.patch#L1585) | `WorldManagerInterface` | `MiniscriptInstructionOutcome setAutoSharedScene(MiniscriptThread *thread, const DynamicValue &value)` |
| Added | [runtime.h:2160](../patches/engine/01-runtime.patch#L1589) | `WorldManagerInterface` | `Common::Point _cursorHotspot` |
| Added | [hacks.h:63](../patches/engine/07-game-quirks.patch#L255) | `GameQuirks` | `uint32 clearCursorScript = 0` |

## Scene stack and return

Preserve an additive caller while replacing its overlay. Allow no distinct shared scene when the first child is the destination. Queue shared lifecycle messages only for valid scenes, skip empty entries on enumeration and coalesce adjacent plain same-page requests only in Album.

**Regression** - Album laboratory and World Broke room return. Count starts, no-next and no-previous notifications. Return from a replaced overlay to the original caller.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [runtime.cpp:5733](../patches/engine/01-runtime.patch#L694) | - | `void Runtime::executeCompleteTransitionToScene(const Common::SharedPtr<Structural> &targetScene)` |
| Changed | [runtime.cpp:5864](../patches/engine/01-runtime.patch#L736) | - | `void Runtime::executeHighLevelSceneTransition(const HighLevelSceneTransition &transition)` |
| Changed | [runtime.cpp:6004](../patches/engine/01-runtime.patch#L760) | - | `void Runtime::executeSharedScenePostSceneChangeActions()` |
| Changed | [runtime.cpp:6927](../patches/engine/01-runtime.patch#L815) | - | `void Runtime::getScenesInRenderOrder(Common::Array<Structural*> &scenes) const` |
| Changed | [runtime.cpp:7682](../patches/engine/01-runtime.patch#L886) | - | `void Runtime::addSceneStateTransition(const HighLevelSceneTransition &transition)` |
| Changed | [runtime.cpp:7800](../patches/engine/01-runtime.patch#L905) | - | `void Runtime::getSceneStack(Common::Array<Common::SharedPtr<Structural> >& sceneStack) const` |
| Added | [hacks.h:56](../patches/engine/07-game-quirks.patch#L248) | `GameQuirks` | `bool mergePageRequests = false` |

## Visibility and mouse routing

Skip vacant scene slots for mouse state and motion. Runtime::applyDefaultVisibility marks its transition sends in MessageProperties. The flag defaults to false for existing callers. A transition Hide still changes current visibility and sends notifications, preserving the default for re-entry. An explicit Hide command clears default visibility even when already hidden. This preserves key selection and notebook warning hides across the initial visibility pass. Explicit Show remains available. Ignore duplicate Show or Hide commands and run scripted visible changes through the visibility task. In the three Albert projects the hideSiblingOnShow predicate selects only the frame and caption in the same photo when 1a3b9d shows its card. Script hides use the normal visibility task and cannot trigger a second Show. Expansion remains authored.

**Regression** - Return to Album Space Base via Workshop. Require a second Show on 1a2cb5 and check the telescope. World Broke PD03EE keys and all three Albert notebooks. Toggle twice, click the visible target and ensure the hidden alternate stays hidden. Store a new print with another on the page, retrieve it and check both captions.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [runtime.cpp:2974](../patches/engine/01-runtime.patch#L128) | - | `MessageProperties::MessageProperties(const Event &evt, const DynamicValue &value, const Common::WeakPtr<RuntimeObject> &source, bool isDefaultVisibility)`<br>Previously `MessageProperties::MessageProperties(const Event &evt, const DynamicValue &value, const Common::WeakPtr<RuntimeObject> &source)` |
| Changed | [runtime.cpp:6854](../patches/engine/01-runtime.patch#L798) | - | `VThreadState Runtime::applyDefaultVisibility(const ApplyDefaultVisibilityTaskData &data)` |
| Changed | [runtime.h:2115](../patches/engine/01-runtime.patch#L1557) | `MessageProperties` | `MessageProperties(const Event &evt, const DynamicValue &value, const Common::WeakPtr<RuntimeObject> &source, bool isDefaultVisibility = false)`<br>Previously `MessageProperties(const Event &evt, const DynamicValue &value, const Common::WeakPtr<RuntimeObject> &source)` |
| Added | [runtime.h:2125](../patches/engine/01-runtime.patch#L1569) | `MessageProperties` | `bool _isDefaultVisibility` |
| Added | [runtime.h:2122](../patches/engine/01-runtime.patch#L1566) | `MessageProperties` | `bool isDefaultVisibility() const` |
| Changed | [runtime.cpp:6659](../patches/engine/01-runtime.patch#L776) | - | `VThreadState Runtime::updateMouseStateTask(const UpdateMouseStateTaskData &data)` |
| Changed | [runtime.cpp:6733](../patches/engine/01-runtime.patch#L787) | - | `VThreadState Runtime::updateMousePositionTask(const UpdateMousePositionTaskData &data)` |
| Changed | [runtime.cpp:9685](../patches/engine/01-runtime.patch#L1225) | - | `CORO_BEGIN_DEFINITION(VisualElement::VisualElementConsumeCommandCoroutine)` |
| Changed | [runtime.cpp:10135](../patches/engine/01-runtime.patch#L1293) | - | `MiniscriptInstructionOutcome VisualElement::scriptSetVisibility(MiniscriptThread *thread, const DynamicValue &result)` |
| Added | [hacks.h:71](../patches/engine/07-game-quirks.patch#L263) | `GameQuirks` | `bool (*hideSiblingOnShow)(uint32 script, const Structural &shown, const Structural &sibling) = nullptr` |

## Geometry and dragging

Set globalposition from a point by subtracting the parent origin. Component writes preserve the other axis. Route drag targets through position hooks and translation. Clamp negative width and height to zero.

**Regression** - Album Factory gauge and Island props. Drag under a translated parent, write globalposition.x, then deliver the last parcel without invalid bounds.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [runtime.cpp:9925](../patches/engine/01-runtime.patch#L1254) | - | `MiniscriptInstructionOutcome VisualElement::writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &writeProxy, const Common::String &attrib)` |
| Changed | [runtime.cpp:10011](../patches/engine/01-runtime.patch#L1270) | - | `void VisualElement::handleDragMotion(Runtime *runtime, const Common::Point &initialPoint, const Common::Point &targetPointRef)` |
| Added | [runtime.cpp:10194](../patches/engine/01-runtime.patch#L1319) | - | `MiniscriptInstructionOutcome VisualElement::scriptSetGlobalPosition(MiniscriptThread *thread, const DynamicValue &value)` |
| Added | [runtime.cpp:10203](../patches/engine/01-runtime.patch#L1328) | - | `MiniscriptInstructionOutcome VisualElement::scriptSetGlobalPositionX(MiniscriptThread *thread, const DynamicValue &value)` |
| Added | [runtime.cpp:10213](../patches/engine/01-runtime.patch#L1338) | - | `MiniscriptInstructionOutcome VisualElement::scriptSetGlobalPositionY(MiniscriptThread *thread, const DynamicValue &value)` |
| Changed | [runtime.cpp:10341](../patches/engine/01-runtime.patch#L1355) | - | `MiniscriptInstructionOutcome VisualElement::scriptSetWidth(MiniscriptThread *thread, const DynamicValue &value)` |
| Changed | [runtime.cpp:10356](../patches/engine/01-runtime.patch#L1363) | - | `MiniscriptInstructionOutcome VisualElement::scriptSetHeight(MiniscriptThread *thread, const DynamicValue &value)` |
| Added | [runtime.cpp:10395](../patches/engine/01-runtime.patch#L1375) | - | `MiniscriptInstructionOutcome VisualElement::scriptWriteRefGlobalPositionAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &writeProxy, const Common::String &attrib)` |
| Added | [runtime.h:2953](../patches/engine/01-runtime.patch#L1660) | `VisualElement` | `MiniscriptInstructionOutcome scriptSetGlobalPosition(MiniscriptThread *thread, const DynamicValue &value)` |
| Added | [runtime.h:2955](../patches/engine/01-runtime.patch#L1662) | `VisualElement` | `MiniscriptInstructionOutcome scriptSetGlobalPositionX(MiniscriptThread *thread, const DynamicValue &dest)` |
| Added | [runtime.h:2957](../patches/engine/01-runtime.patch#L1664) | `VisualElement` | `MiniscriptInstructionOutcome scriptSetGlobalPositionY(MiniscriptThread *thread, const DynamicValue &dest)` |
| Added | [runtime.h:2968](../patches/engine/01-runtime.patch#L1672) | `VisualElement` | `MiniscriptInstructionOutcome scriptWriteRefGlobalPositionAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &writeProxy, const Common::String &attrib)` |

## Contacts and boundaries

Skip null scenes, maintain the old collision list, and include an exact edge for complete departure. Boundary bit 0x0080 selects newly detected edges. When clear, allow repeated reports. Clear history in clones. Suppress same-target recursive first contact at one play time, except explicit enable-equals-disable queries.

**Regression** - Voyage toucan, Nile and Album moving targets. Check one departure starts one timeout. Rearm while touching, try two targets in a tick and leave then re-enter. Compare the MTI one-shot case.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [runtime.cpp:7156](../patches/engine/01-runtime.patch#L825) | - | `void Runtime::checkCollisions(ICollider *optRestrictToCollider)` |
| Changed | [runtime.cpp:7380](../patches/engine/01-runtime.patch#L872) | - | `void Runtime::checkBoundaries()` |
| Changed | [modifiers.cpp:2122](../patches/engine/03-modifiers-and-saves.patch#L197) | - | `bool BoundaryDetectionMessengerModifier::load(ModifierLoaderContext &context, const Data::BoundaryDetectionMessengerModifier &data)` |
| Changed | [data.h:1540](../patches/engine/02-script-and-data.patch#L38) | `Data::BoundaryDetectionMessengerModifier` | `enum Flags { kDetectTopEdge = 0x1000, kDetectBottomEdge = 0x0800, kDetectLeftEdge = 0x0400, kDetectRightEdge = 0x0200, kDetectExiting = 0x0100, kOnFirstDetection = 0x0080, }`<br>Previously `enum Flags { kDetectTopEdge = 0x1000, kDetectBottomEdge = 0x0800, kDetectLeftEdge = 0x0400, kDetectRightEdge = 0x0200, kDetectExiting = 0x0100, kWhileDetected = 0x0080, }` |
| Changed | [modifiers.cpp:2310](../patches/engine/03-modifiers-and-saves.patch#L205) | - | `Common::SharedPtr<Modifier> CollisionDetectionMessengerModifier::shallowClone() const` |
| Changed | [modifiers.cpp:2329](../patches/engine/03-modifiers-and-saves.patch#L213) | - | `void CollisionDetectionMessengerModifier::triggerCollision(Runtime *runtime, Structural *collidingElement, bool wasInContact, bool isInContact, bool &shouldStop)` |
| Added | [modifiers.h:873](../patches/engine/03-modifiers-and-saves.patch#L301) | `CollisionDetectionMessengerModifier` | `uint64 _contactTime = 0` |
| Added | [modifiers.h:874](../patches/engine/03-modifiers-and-saves.patch#L302) | `CollisionDetectionMessengerModifier` | `Common::Array<Common::WeakPtr<Structural> > _firstContacts` |

## Vectors and point writes

Read internal tag 0x16 as an XPFloat vector. Convert stored radians to degrees. VectorCreate consumes numeric angle then magnitude and replaces two stack slots with a vector. Reject underflow and non-numbers. Use dereferenced points and delegate unknown attributes to the variable base instead of recursing.

**Regression** - Albert motion scripts. Compare a right angle constant with VectorCreate(90, 2), reject a string and write a point via another variable.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [runtime.cpp:1286](../patches/engine/01-runtime.patch#L54) | - | `bool DynamicValue::loadConstant(const Data::InternalTypeTaggedValue &data, const Common::String &varString)` |
| Changed | [runtime.cpp:2130](../patches/engine/01-runtime.patch#L69) | - | `MiniscriptInstructionOutcome DynamicValueWritePointHelper::write(MiniscriptThread *thread, const DynamicValue &value, void *objectRef, uintptr ptrOrOffset)` |
| Changed | [data.cpp:429](../patches/engine/02-script-and-data.patch#L7) | `Data` | `bool InternalTypeTaggedValue::load(DataReader &reader)` |
| Added | [data.h:432](../patches/engine/02-script-and-data.patch#L21) | `Data::InternalTypeTaggedValue::TypeCode` | `kVector = 0x16` |
| Added | [data.h:449](../patches/engine/02-script-and-data.patch#L29) | `Data::InternalTypeTaggedValue::ValueUnion` | `XPFloatVector asVector` |
| Added | [miniscript.cpp:1417](../patches/engine/02-script-and-data.patch#L134) | `MiniscriptInstructions` | `MiniscriptInstructionOutcome VectorCreate::execute(MiniscriptThread *thread) const` |
| Changed | [miniscript.h:304](../patches/engine/02-script-and-data.patch#L171) | `MiniscriptInstructions` | `class VectorCreate : public MiniscriptInstruction`<br>Previously `class VectorCreate : public UnimplementedInstruction` |
| Added | [miniscript.h:306](../patches/engine/02-script-and-data.patch#L173) | `MiniscriptInstructions::VectorCreate` | `MiniscriptInstructionOutcome execute(MiniscriptThread *thread) const override` |
| Changed | [modifiers.cpp:3454](../patches/engine/03-modifiers-and-saves.patch#L260) | - | `MiniscriptInstructionOutcome VectorVariableModifier::writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &result, const Common::String &attrib)` |
| Changed | [modifiers.cpp:3568](../patches/engine/03-modifiers-and-saves.patch#L269) | - | `MiniscriptInstructionOutcome PointVariableModifier::writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &writeProxy, const Common::String &attrib)` |

## Reference comparison

Before unordered comparison, try reading object on each variable operand. Normalize an expired object to null on both sides of equality and inequality, including an explicit .object result. Preserve the typed object for assignment. Leave other operands alone. See [the drag regression](generic-operations.md#empty-object-references).

**Regression** - Album tool selection. Compare two references to one owner, then clear one and compare with an empty reference.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [miniscript.cpp:801](../patches/engine/02-script-and-data.patch#L92) | `MiniscriptInstructions` | `static void resolveComparisonOperand(MiniscriptThread *thread, DynamicValue &value)` |
| Changed | [miniscript.cpp:816](../patches/engine/02-script-and-data.patch#L114) | `MiniscriptInstructions` | `MiniscriptInstructionOutcome UnorderedCompareInstruction::execute(MiniscriptThread *thread) const` |

## Notebook capacity

The notebook hook adjusts numeric operands after coercion. Search 105a87 uses an exclusive upper bound of 41. Guards 10b190 and 109ab1 accept slots through 40. Each shutter compares against actual availability in liste_photos.occupe so a gap permits reuse and a full roll takes the existing 884 warning branch. Other comparisons keep their original operands.

**Regression** - All three Alberts. Fill the last slot, refuse another picture, save, restart, delete one print and reuse the gap. Check that no bitmap changes on refusal.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [miniscript.cpp:1019](../patches/engine/02-script-and-data.patch#L124) | `MiniscriptInstructions` | `MiniscriptInstructionOutcome OrderedCompareInstruction::execute(MiniscriptThread *thread) const` |
| Added | [hacks.h:75](../patches/engine/07-game-quirks.patch#L267) | `GameQuirks` | `void (*adjustComparison)(MiniscriptThread *, double &, double &) = nullptr` |

## Script sends and destination

Use parent destination for one orphan waitasec timer. A script send may fix the payload or queue an extra author message based on sender, destination, scene and event. For immediate Messenger sends in Island Gallery D only, schedule the missing list replies 255 and 254 behind requests 65 and 58 on the virtual thread. The shared save still performs the writes.

**Regression** - World Broke CR01NN, PodRoom and BM03WWPush. Check one timer delivery, ambient playback and control recovery after return. In Island confirm both list completions, save and reopen D.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [runtime.cpp:2443](../patches/engine/01-runtime.patch#L106) | - | `void MessengerSendSpec::sendFromMessengerWithCustomData(Runtime *runtime, Modifier *sender, RuntimeObject *triggerSource, const DynamicValue &data, RuntimeObject *customDestination) const` |
| Changed | [runtime.cpp:2306](../patches/engine/01-runtime.patch#L92) | - | `void MessengerSendSpec::resolveDestination(Runtime *runtime, Modifier *sender, RuntimeObject *triggerSource, Common::WeakPtr<Structural> &outStructuralDest, Common::WeakPtr<Modifier> &outModifierDest, RuntimeObject *customDestination) const` |
| Changed | [miniscript.cpp:596](../patches/engine/02-script-and-data.patch#L63) | `MiniscriptInstructions` | `MiniscriptInstructionOutcome Send::execute(MiniscriptThread *thread) const` |
| Added | [hacks.h:70](../patches/engine/07-game-quirks.patch#L262) | `GameQuirks` | `bool (*useParentDestination)(uint32 sender, uint32 parent) = nullptr` |
| Added | [hacks.h:74](../patches/engine/07-game-quirks.patch#L266) | `GameQuirks` | `void (*fixMessage)(uint32 sender, uint32 target, const Event &, DynamicValue &) = nullptr` |
| Added | [hacks.h:76](../patches/engine/07-game-quirks.patch#L268) | `GameQuirks` | `uint32 (*extraMessage)(uint32 sender, uint32 target, const Event &, const Structural *) = nullptr` |

## Object reference variables

Recognize the serialized set-to-source-parent event. Store the sender parent when available. Set modifiers copy a reference value. A scalar write through object targets the referenced variable, while object or null assigns the reference itself.

**Regression** - Album notebook. Copy a reference, mutate its target, clear the copy and check the source still addresses the original.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [runtime.h:3173](../patches/engine/01-runtime.patch#L1690) | `VariableModifier` | `virtual bool isObjectReferenceVariable() const` |
| Added | [plugin/standard.cpp:508](../patches/engine/03-modifiers-and-saves.patch#L342) | `Standard` | `bool ObjectReferenceVariableModifier::respondsToEvent(const Event &evt) const` |
| Added | [plugin/standard.cpp:512](../patches/engine/03-modifiers-and-saves.patch#L346) | `Standard` | `VThreadState ObjectReferenceVariableModifier::consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| Changed | [plugin/standard.cpp:559](../patches/engine/03-modifiers-and-saves.patch#L376) | `Standard` | `bool ObjectReferenceVariableModifier::varSetValue(MiniscriptThread *thread, const DynamicValue &value)` |
| Changed | [plugin/standard.cpp:865](../patches/engine/03-modifiers-and-saves.patch#L412) | `Standard` | `MiniscriptInstructionOutcome ObjectReferenceVariableModifier::ObjectWriteInterface::write(MiniscriptThread *thread, const DynamicValue &value, void *objectRef, uintptr ptrOrOffset)` |
| Added | [plugin/standard.h:176](../patches/engine/03-modifiers-and-saves.patch#L533) | `Standard::ObjectReferenceVariableModifier` | `bool respondsToEvent(const Event &evt) const override` |
| Added | [plugin/standard.h:177](../patches/engine/03-modifiers-and-saves.patch#L534) | `Standard::ObjectReferenceVariableModifier` | `VThreadState consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg) override` |
| Added | [plugin/standard.h:180](../patches/engine/03-modifiers-and-saves.patch#L537) | `Standard::ObjectReferenceVariableModifier` | `bool isObjectReferenceVariable() const override` |

## List insertion and types

Expose preferred list type for native loading. Preserve it on empty list value assignment. Empty and nonpersistent object lists initialize without a warning. Populated object imports remain unsupported. Validate an indexed insert proxy, then append for normal conversion and shift to the requested position on assignment. A failed RHS must leave the list unchanged.

**Regression** - Album opening. Insert between two entries, append and try an invalid index and failed conversion. Verify order and length.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [plugin/standard.cpp:941](../patches/engine/03-modifiers-and-saves.patch#L432) | `Standard` | `bool ListVariableModifier::load(const PlugInModifierLoaderContext &context, const Data::Standard::ListVariableModifier &data)` |
| Changed | [plugin/standard.cpp:1018](../patches/engine/03-modifiers-and-saves.patch#L467) | `Standard` | `bool ListVariableModifier::varSetValue(MiniscriptThread *thread, const DynamicValue &value)` |
| Added | [plugin/standard.cpp:1014](../patches/engine/03-modifiers-and-saves.patch#L456) | `Standard` | `DynamicValueTypes::DynamicValueType ListVariableModifier::getPreferredContentType() const` |
| Added | [plugin/standard.cpp:1168](../patches/engine/03-modifiers-and-saves.patch#L491) | `Standard` | `struct ListInsert : DynamicValueWriteDiscardHelper` |
| Added | [plugin/standard.cpp:1169](../patches/engine/03-modifiers-and-saves.patch#L492) | `Standard::ListInsert` | `static MiniscriptInstructionOutcome write(MiniscriptThread *, const DynamicValue &value, void *objectRef, uintptr index)` |
| Changed | [plugin/standard.cpp:1187](../patches/engine/03-modifiers-and-saves.patch#L512) | `Standard` | `MiniscriptInstructionOutcome ListVariableModifier::writeRefAttributeIndexed(MiniscriptThread *thread, DynamicValueWriteProxy &writeProxy, const Common::String &attrib, const DynamicValue &index)` |
| Added | [plugin/standard.h:290](../patches/engine/03-modifiers-and-saves.patch#L553) | `Standard::ListVariableModifier` | `DynamicValueTypes::DynamicValueType getPreferredContentType() const` |

## Notebook position order

On compound restore transpose point values only in the selected saved position lists. Preserve ScummVM file encoding and other list types. This compensates for the authored reset scripts.

**Regression** - All three notebooks. Restore asymmetric coordinates twice, including Island shell and hatch, and compare a control point list.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [modifiers.cpp:54](../patches/engine/03-modifiers-and-saves.patch#L15) | - | `bool CompoundVarLoader::readSave(Common::ReadStream *stream, uint32 saveFileVersion)` |
| Added | [plugin/standard.cpp:1085](../patches/engine/03-modifiers-and-saves.patch#L477) | `Standard` | `void ListVariableModifier::transposePoints()` |
| Added | [plugin/standard.h:282](../patches/engine/03-modifiers-and-saves.patch#L545) | `Standard::ListVariableModifier` | `void transposePoints()` |
| Added | [hacks.cpp:79](../patches/engine/07-game-quirks.patch#L15) | - | `bool GameQuirks::isPositionList(uint32 guid) const` |
| Added | [hacks.h:55](../patches/engine/07-game-quirks.patch#L247) | `GameQuirks` | `bool transposeSavedPositions = false` |
| Added | [hacks.h:78](../patches/engine/07-game-quirks.patch#L270) | `GameQuirks` | `bool isPositionList(uint32 guid) const` |

## Startup file selection

Keep prompt operations separate. For recognized startup folder requests route page and lab data to native readers. Test for a target-specific named save before substituting factory sauve for compound 19fbbe.

**Regression** - Album. Compare a blank profile, a user save and a corrupt existing save. Do not silently reset the last two to factory state.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [modifiers.cpp:416](../patches/engine/03-modifiers-and-saves.patch#L37) | - | `VThreadState SaveAndRestoreModifier::consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| Added | [saveload.cpp:188](../patches/engine/03-modifiers-and-saves.patch#L565) | - | `bool MTropolisEngine::namedSaveExists(const Common::String &fileName)` |
| Added | [saveload.h:61](../patches/engine/03-modifiers-and-saves.patch#L576) | `ILoadUIProvider` | `virtual bool namedSaveExists(const Common::String &fileName) = 0` |
| Added | [mtropolis.h:70](../patches/engine/08-player.patch#L46) | `MTropolisEngine` | `bool namedSaveExists(const Common::String &fileName) override` |
| Added | [hacks.cpp:83](../patches/engine/07-game-quirks.patch#L19) | - | `bool GameQuirks::isFactorySave(uint32 guid) const` |
| Added | [hacks.h:79](../patches/engine/07-game-quirks.patch#L271) | `GameQuirks` | `bool isFactorySave(uint32 guid) const` |

## Native records and notebook data

Parse bounded tagged plug-in records and typed lists. Load page paths and names, with Voyage short-name fallback. For standalone ListMod exports match the destination type, not its name or GUID. Require the zero prefix, revision 1001, ListMod revision 3, valid tags and exact EOF before assignment. Only the notebooks' startup-folder textes_labo.dat uses this path. The archive owns the source and the caller owns the returned stream. Validate factory child identities and types before assigning integers, lists and explicitly empty object references.

**Regression** - Albert startup. Expect 20 Album factory variables. Truncate a private copy, reject a wrong child and check both Voyage aliases. Expect 400 laboratory strings in Album and 600 each in Voyage and Island.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [runtime.cpp:8089](../patches/engine/01-runtime.patch#L917) | - | `static bool readAlbumNativePlugin(Data::DataReader &reader, Data::PlugInModifier &header)` |
| Added | [runtime.cpp:8096](../patches/engine/01-runtime.patch#L924) | - | `static bool readAlbumNativeList(Data::DataReader &reader, int64 fileEnd, const Data::PlugInModifier &header, DynamicValueTypes::DynamicValueType expectedType, DynamicList &list)` |
| Added | [runtime.cpp:8221](../patches/engine/01-runtime.patch#L1049) | - | `bool Project::loadAlbumPageLists(Modifier &target)` |
| Added | [runtime.cpp:8210](../patches/engine/01-runtime.patch#L1038) | - | `Common::SeekableReadStream *Project::openStartupFile(const Common::String &name) const` |
| Added | [runtime.cpp:8268](../patches/engine/01-runtime.patch#L1096) | - | `bool Project::loadNativeList(const Common::String &name, Modifier &target)` |
| Added | [runtime.cpp:8294](../patches/engine/01-runtime.patch#L1122) | - | `bool Project::loadAlbumFactoryState(Modifier &target)` |
| Added | [runtime.h:2504](../patches/engine/01-runtime.patch#L1606) | `Project` | `bool loadAlbumPageLists(Modifier &target)` |
| Added | [runtime.h:2505](../patches/engine/01-runtime.patch#L1607) | `Project` | `bool loadAlbumFactoryState(Modifier &target)` |
| Added | [runtime.h:2547](../patches/engine/01-runtime.patch#L1616) | `Project` | `Common::SeekableReadStream *openStartupFile(const Common::String &name) const` |
| Added | [runtime.h:2506](../patches/engine/01-runtime.patch#L1608) | `Project` | `bool loadNativeList(const Common::String &name, Modifier &target)` |
| Added | [hacks.h:54](../patches/engine/07-game-quirks.patch#L246) | `GameQuirks` | `const char *(*startupFileAlias)(const Common::String &) = nullptr` |

## Motion and path endpoints

Reject a path index equal to point count. Save the layout during linking. Compute an offscreen endpoint for the direction. Interpolate translation from elapsed time using the stored delay divided by 4800 for milliseconds per step. Zero delay jumps to the last step. Send start and end notifications through runtime dispatch. The existing disable path cancels scheduled work.

**Regression** - Albert moving props. Run in both directions under an offset parent. Disable halfway and check no late completion. Exercise a final path point.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [modifiers.cpp:1105](../patches/engine/03-modifiers-and-saves.patch#L69) | - | `VThreadState PathMotionModifier::advanceFrameTask(const AdvanceFrameTaskData &taskData)` |
| Changed | [modifiers.cpp:1248](../patches/engine/03-modifiers-and-saves.patch#L77) | - | `VThreadState SimpleMotionModifier::consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| Added | [modifiers.cpp:1278](../patches/engine/03-modifiers-and-saves.patch#L89) | - | `void SimpleMotionModifier::linkInternalReferences(ObjectLinkingScope *scope)` |
| Added | [modifiers.cpp:1286](../patches/engine/03-modifiers-and-saves.patch#L97) | - | `void SimpleMotionModifier::notifyMotion(Runtime *runtime, uint32 event)` |
| Added | [modifiers.cpp:1292](../patches/engine/03-modifiers-and-saves.patch#L103) | - | `void SimpleMotionModifier::startSlide(Runtime *runtime)` |
| Added | [modifiers.cpp:1319](../patches/engine/03-modifiers-and-saves.patch#L130) | - | `void SimpleMotionModifier::advanceSlide(Runtime *runtime)` |
| Added | [modifiers.h:512](../patches/engine/03-modifiers-and-saves.patch#L289) | `SimpleMotionModifier` | `void linkInternalReferences(ObjectLinkingScope *scope) override` |
| Added | [modifiers.h:513](../patches/engine/03-modifiers-and-saves.patch#L290) | `SimpleMotionModifier` | `void startSlide(Runtime *runtime)` |
| Added | [modifiers.h:514](../patches/engine/03-modifiers-and-saves.patch#L291) | `SimpleMotionModifier` | `void advanceSlide(Runtime *runtime)` |
| Added | [modifiers.h:515](../patches/engine/03-modifiers-and-saves.patch#L292) | `SimpleMotionModifier` | `void notifyMotion(Runtime *runtime, uint32 event)` |
| Added | [modifiers.h:516](../patches/engine/03-modifiers-and-saves.patch#L293) | `SimpleMotionModifier` | `Common::Point _layout, _from, _to` |

## Timer fairness

A due looping timer survives a peer Execute. Schedule positive delays from play time. For zero delay, scheduleMethod with nextPoll true parks the event until beginPoll inserts it in deadline order. Re-arm before sending so cancellation reaches the replacement. removeEvent searches both queues. Destruction detaches outstanding handles. Runtime::runFrame permits up to 16 passes before yielding for rendering and input. This is a fairness bound. The native player has no known limit of 16.

**Regression** - Island attic. Repeat slow and ordinary notebook restores and verify reset_pos_plat finishes before the page deletes positions. Also test two equal-period timers.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [modifiers.cpp:2041](../patches/engine/03-modifiers-and-saves.patch#L159) | - | `VThreadState TimerMessengerModifier::consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| Changed | [modifiers.cpp:2099](../patches/engine/03-modifiers-and-saves.patch#L187) | - | `void TimerMessengerModifier::trigger(Runtime *runtime)` |
| Changed | [runtime.h:1465](../patches/engine/01-runtime.patch#L1511) | `Scheduler` | `template<class T, void (T::*TMethodPtr)(Runtime *)> Common::SharedPtr<ScheduledEvent> scheduleMethod(uint64 scheduledTime, T* obj, bool nextPoll = false)`<br>Previously `template<class T, void (T::*TMethodPtr)(Runtime *)> Common::SharedPtr<ScheduledEvent> scheduleMethod(uint64 scheduledTime, T* obj)` |
| Added | [runtime.h:1478](../patches/engine/01-runtime.patch#L1524) | `Scheduler` | `void beginPoll()` |
| Added | [runtime.h:1477](../patches/engine/01-runtime.patch#L1523) | `Scheduler` | `bool hasPendingPoll() const` |
| Added | [runtime.h:1490](../patches/engine/01-runtime.patch#L1532) | `Scheduler` | `Common::Array<Common::SharedPtr<ScheduledEvent>> _nextPoll` |
| Added | [runtime.cpp:4363](../patches/engine/01-runtime.patch#L308) | - | `void Scheduler::beginPoll()` |
| Changed | [runtime.cpp:4400](../patches/engine/01-runtime.patch#L324) | - | `void Scheduler::removeEvent(const ScheduledEvent *evt)` |
| Changed | [runtime.cpp:4369](../patches/engine/01-runtime.patch#L315) | - | `Scheduler::~Scheduler()` |

## Cabin photograph weight

Project::loadModifierObject uses the integer factory for the configured zero point only. Keep the original header and normal hook dispatch. Island registers 1658b3, the Poids field of the temporary photo record. Other points retain their authored type.

**Regression** - Island cabin. Take two photos, turn away and return. Script 16762e should assign the weight, finish the record and redisplay both prints. Check cold reload separately.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [runtime.cpp:9004](../patches/engine/01-runtime.patch#L1205) | - | `Common::SharedPtr<Modifier> Project::loadModifierObject(ModifierLoaderContext &loaderContext, const Data::DataObject &dataObject)` |
| Added | [hacks.h:64](../patches/engine/07-game-quirks.patch#L256) | `GameQuirks` | `uint32 integerPointVariable = 0` |

## Empty object references

Read .object as a typed object even if resolution fails. A typed empty object assigned to ObjRefP succeeds without changing its target. Explicit null clears the target and path. See [Windows dispatch and the clone reply](generic-operations.md#empty-object-references).

**Regression** - Album. Save on the frog page with the blue ball in a margin. On cold load, check 12b030 sends 900/55 to 1a4a04, then 1a2f35 sends 900/51. Confirm the ball can be moved and saved again.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [plugin/standard.cpp:525](../patches/engine/03-modifiers-and-saves.patch#L367) | `Standard` | `bool ObjectReferenceVariableModifier::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |
| Changed | [plugin/standard.cpp:623](../patches/engine/03-modifiers-and-saves.patch#L400) | `Standard` | `MiniscriptInstructionOutcome ObjectReferenceVariableModifier::scriptSetObject(MiniscriptThread *thread, const DynamicValue &value)` |

## Margin photograph weight

After ordinary child lookup misses, the optional readMissingField hook can supply a value. Island resolves poids only on the margin record 1a4875. It dereferences indice and reads that entry from the shared photo list. Absent records and invalid indices retain normal lookup failure.

**Regression** - Island cabin. Restore a margin print and a page print with different saved weights. Return the thumbnail to the page, save and compare by photo index. Check that missing unrelated fields still fail.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [modifiers.cpp:2963](../patches/engine/03-modifiers-and-saves.patch#L235) | - | `bool CompoundVariableModifier::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |
| Added | [hacks.h:66](../patches/engine/07-game-quirks.patch#L258) | `GameQuirks` | `bool (*readMissingField)(MiniscriptThread *, Modifier &, const Common::String &, DynamicValue &) = nullptr` |
| Added | [hacks.cpp:240](../patches/engine/07-game-quirks.patch#L176) | `HackSuites` | `static bool readIslandPhotoWeight(MiniscriptThread *thread, Modifier &record, const Common::String &name, DynamicValue &result)` |

## Manny kit state

Filter a Boolean true write by script, variable and triggering event. MN15 script 10c09d clears 12e8b7 on At Last Cel with info zero. Leave the shared-scene assignment intact.

**Regression** - World Broke original data. Verify the kit before and after MN15 on both branches at normal speed.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [modifiers.cpp:3156](../patches/engine/03-modifiers-and-saves.patch#L245) | - | `bool BooleanVariableModifier::varSetValue(MiniscriptThread *thread, const DynamicValue &value)` |
| Added | [hacks.h:67](../patches/engine/07-game-quirks.patch#L259) | `GameQuirks` | `bool (*clearBoolean)(uint32 sender, uint32 variable, const Event &evt) = nullptr` |

## Photo path lookup

On the notebook variable v_self 1a2677 only, reading object returns the stored project path as a string. This getter does not resolve the target. Keep ordinary string variables unchanged.

**Regression** - Album and Voyage placer_photo0. Place a print and try the same path in an unrelated string.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [runtime.cpp:11108](../patches/engine/01-runtime.patch#L1468) | - | `bool VariableModifier::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |
| Added | [hacks.cpp:87](../patches/engine/07-game-quirks.patch#L23) | - | `bool GameQuirks::isPhotoPath(const Modifier &variable) const` |
| Added | [hacks.h:58](../patches/engine/07-game-quirks.patch#L250) | `GameQuirks` | `bool photoPathVariable = false` |
| Added | [hacks.h:80](../patches/engine/07-game-quirks.patch#L272) | `GameQuirks` | `bool isPhotoPath(const Modifier &variable) const` |

## Bitmap variable and storage

Make the Bitmap modifier a variable backed by a slot. A clone gets a distinct slot initially sharing pixels. Assign a bitmap object to share its surface or null to clear it. Return self for a populated slot and null otherwise. Width and height read zero without pixels. No inline image save handler.

**Regression** - Album dragon. Copy a pending photo, clear one variable and check the other. Cold load requires the companion print.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [runtime.h:2854](../patches/engine/01-runtime.patch#L1638) | - | `struct BitmapSlot` |
| Added | [runtime.h:2855](../patches/engine/01-runtime.patch#L1639) | `BitmapSlot` | `Common::SharedPtr<Graphics::ManagedSurface> pixels` |
| Added | [runtime.h:3090](../patches/engine/01-runtime.patch#L1682) | `Modifier` | `virtual Common::SharedPtr<BitmapSlot> getBitmapSlot() const` |
| Added | [plugin/hoologic.cpp:35](../patches/engine/04-hoologic.patch#L18) | `Hoologic` | `class BitmapStorage : public VariableStorage` |
| Added | [plugin/hoologic.cpp:37](../patches/engine/04-hoologic.patch#L20) | `Hoologic::BitmapStorage` | `Common::SharedPtr<BitmapSlot> slot{new BitmapSlot()}` |
| Added | [plugin/hoologic.cpp:39](../patches/engine/04-hoologic.patch#L22) | `Hoologic::BitmapStorage` | `Common::SharedPtr<ModifierSaveLoad> getSaveLoad(Runtime *runtime) override` |
| Added | [plugin/hoologic.cpp:43](../patches/engine/04-hoologic.patch#L26) | `Hoologic::BitmapStorage` | `Common::SharedPtr<VariableStorage> clone() const override` |
| Changed | [plugin/hoologic.cpp:50](../patches/engine/04-hoologic.patch#L33) | `Hoologic` | `BitmapVariableModifier::BitmapVariableModifier()` |
| Added | [plugin/hoologic.cpp:53](../patches/engine/04-hoologic.patch#L36) | `Hoologic` | `Common::SharedPtr<BitmapSlot> BitmapVariableModifier::getBitmapSlot() const` |
| Added | [plugin/hoologic.cpp:57](../patches/engine/04-hoologic.patch#L40) | `Hoologic` | `bool BitmapVariableModifier::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |
| Added | [plugin/hoologic.cpp:70](../patches/engine/04-hoologic.patch#L53) | `Hoologic` | `bool BitmapVariableModifier::varSetValue(MiniscriptThread *thread, const DynamicValue &value)` |
| Added | [plugin/hoologic.cpp:87](../patches/engine/04-hoologic.patch#L70) | `Hoologic` | `void BitmapVariableModifier::varGetValue(DynamicValue &dest) const` |
| Changed | [plugin/hoologic.h:34](../patches/engine/04-hoologic.patch#L417) | `Hoologic` | `class BitmapVariableModifier : public VariableModifier`<br>Previously `class BitmapVariableModifier : public Modifier` |
| Added | [plugin/hoologic.h:39](../patches/engine/04-hoologic.patch#L422) | `Hoologic::BitmapVariableModifier` | `bool readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib) override` |
| Added | [plugin/hoologic.h:40](../patches/engine/04-hoologic.patch#L423) | `Hoologic::BitmapVariableModifier` | `bool varSetValue(MiniscriptThread *thread, const DynamicValue &value) override` |
| Added | [plugin/hoologic.h:41](../patches/engine/04-hoologic.patch#L424) | `Hoologic::BitmapVariableModifier` | `void varGetValue(DynamicValue &dest) const override` |
| Added | [plugin/hoologic.h:55](../patches/engine/04-hoologic.patch#L434) | `Hoologic::BitmapVariableModifier` | `Common::SharedPtr<BitmapSlot> getBitmapSlot() const override` |

## Bitmap capture and compositing

Resolve the visual owner and allocate a shared result immediately. Queue a weak capture for drawing. Include pending owners even when hidden. After normal compositing copy the clipped bounds for a non-direct owner. Disable cancels pending work. The renderer also follows display replacements and draws overrides.

**Regression** - Album camera. Capture near a screen edge, copy in the same message chain and verify both see the completed pixels on redraw.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [runtime.h:2900](../patches/engine/01-runtime.patch#L1649) | `VisualElement` | `Common::WeakPtr<BitmapSlot> pendingCapture` |
| Added | [plugin/hoologic.cpp:94](../patches/engine/04-hoologic.patch#L77) | `Hoologic` | `static VisualElement *getVisualOwner(Modifier *modifier)` |
| Changed | [plugin/hoologic.cpp:139](../patches/engine/04-hoologic.patch#L90) | `Hoologic` | `bool CaptureBitmapModifier::load(const PlugInModifierLoaderContext &context, const Data::Hoologic::CaptureBitmapModifier &data)` |
| Added | [plugin/hoologic.cpp:149](../patches/engine/04-hoologic.patch#L99) | `Hoologic` | `void CaptureBitmapModifier::linkInternalReferences(ObjectLinkingScope *scope)` |
| Added | [plugin/hoologic.cpp:153](../patches/engine/04-hoologic.patch#L103) | `Hoologic` | `void CaptureBitmapModifier::visitInternalReferences(IStructuralReferenceVisitor *visitor)` |
| Changed | [plugin/hoologic.cpp:157](../patches/engine/04-hoologic.patch#L109) | `Hoologic` | `bool CaptureBitmapModifier::respondsToEvent(const Event &evt) const` |
| Changed | [plugin/hoologic.cpp:161](../patches/engine/04-hoologic.patch#L113) | `Hoologic` | `VThreadState CaptureBitmapModifier::consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| Changed | [plugin/hoologic.cpp:175](../patches/engine/04-hoologic.patch#L127) | `Hoologic` | `void CaptureBitmapModifier::disable(Runtime *runtime)` |
| Added | [plugin/hoologic.h:79](../patches/engine/04-hoologic.patch#L443) | `Hoologic::CaptureBitmapModifier` | `void linkInternalReferences(ObjectLinkingScope *scope) override` |
| Added | [plugin/hoologic.h:80](../patches/engine/04-hoologic.patch#L444) | `Hoologic::CaptureBitmapModifier` | `void visitInternalReferences(IStructuralReferenceVisitor *visitor) override` |
| Added | [plugin/hoologic.h:83](../patches/engine/04-hoologic.patch#L447) | `Hoologic::CaptureBitmapModifier` | `VarReference _bitmap` |
| Added | [plugin/hoologic.h:84](../patches/engine/04-hoologic.patch#L448) | `Hoologic::CaptureBitmapModifier` | `Event _applyWhen` |
| Changed | [render.cpp:223](../patches/engine/06-elements-and-rendering.patch#L1082) | `Render` | `static void recursiveCollectDrawElementsAndUpdateOrigins(const Common::Point &parentOrigin, Structural *structural, size_t sceneStackDepth, Common::Array<RenderItem> &normalBucket, Common::Array<RenderItem> &directBucket)` |
| Changed | [render.cpp:264](../patches/engine/06-elements-and-rendering.patch#L1092) | `Render` | `static void renderNormalElement(const RenderItem &item, Window *mainWindow)` |

## Bitmap files

Resolve the path and bitmap references. Lowercase a logical `<player>/` path of at most 120 characters. Allow alphanumerics, underscore and slash after the prefix. Flatten slashes to hyphens in `<target>.bitmap-<name>.bmp`. Write BMP with the active palette. Import only bounded uncompressed 8 or 24 bit BMPs up to 4096 per axis and convert to render format. Missing or malformed input returns without replacing pixels.

**Regression** - Albert print albums. Save, restart and import. Check an absent print, oversized dimensions and two profiles with the same logical name.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [plugin/hoologic.cpp:200](../patches/engine/04-hoologic.patch#L136) | `Hoologic` | `static Common::String bitmapFileName(const VarReference &path)` |
| Added | [plugin/hoologic.cpp:224](../patches/engine/04-hoologic.patch#L160) | `Hoologic` | `static void importBitmap(Runtime *runtime, const Common::String &name, BitmapSlot &slot)` |
| Added | [plugin/hoologic.cpp:246](../patches/engine/04-hoologic.patch#L182) | `Hoologic` | `void ImportBitmapModifier::linkInternalReferences(ObjectLinkingScope *scope)` |
| Added | [plugin/hoologic.cpp:251](../patches/engine/04-hoologic.patch#L187) | `Hoologic` | `void ImportBitmapModifier::visitInternalReferences(IStructuralReferenceVisitor *visitor)` |
| Changed | [plugin/hoologic.cpp:256](../patches/engine/04-hoologic.patch#L193) | `Hoologic` | `bool ImportBitmapModifier::load(const PlugInModifierLoaderContext &context, const Data::Hoologic::ImportBitmapModifier &data)` |
| Changed | [plugin/hoologic.cpp:268](../patches/engine/04-hoologic.patch#L206) | `Hoologic` | `bool ImportBitmapModifier::respondsToEvent(const Event &evt) const` |
| Changed | [plugin/hoologic.cpp:272](../patches/engine/04-hoologic.patch#L210) | `Hoologic` | `VThreadState ImportBitmapModifier::consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| Added | [plugin/hoologic.cpp:481](../patches/engine/04-hoologic.patch#L367) | `Hoologic` | `void SaveBitmapModifier::linkInternalReferences(ObjectLinkingScope *scope)` |
| Added | [plugin/hoologic.cpp:486](../patches/engine/04-hoologic.patch#L372) | `Hoologic` | `void SaveBitmapModifier::visitInternalReferences(IStructuralReferenceVisitor *visitor)` |
| Changed | [plugin/hoologic.cpp:491](../patches/engine/04-hoologic.patch#L378) | `Hoologic` | `bool SaveBitmapModifier::load(const PlugInModifierLoaderContext &context, const Data::Hoologic::SaveBitmapModifier &data)` |
| Changed | [plugin/hoologic.cpp:503](../patches/engine/04-hoologic.patch#L391) | `Hoologic` | `bool SaveBitmapModifier::respondsToEvent(const Event &evt) const` |
| Changed | [plugin/hoologic.cpp:507](../patches/engine/04-hoologic.patch#L395) | `Hoologic` | `VThreadState SaveBitmapModifier::consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| Added | [plugin/hoologic.h:107](../patches/engine/04-hoologic.patch#L458) | `Hoologic::ImportBitmapModifier` | `void linkInternalReferences(ObjectLinkingScope *scope) override` |
| Added | [plugin/hoologic.h:108](../patches/engine/04-hoologic.patch#L459) | `Hoologic::ImportBitmapModifier` | `void visitInternalReferences(IStructuralReferenceVisitor *visitor) override` |
| Added | [plugin/hoologic.h:111](../patches/engine/04-hoologic.patch#L462) | `Hoologic::ImportBitmapModifier` | `VarReference _bitmap` |
| Added | [plugin/hoologic.h:112](../patches/engine/04-hoologic.patch#L463) | `Hoologic::ImportBitmapModifier` | `Event _applyWhen` |
| Added | [plugin/hoologic.h:114](../patches/engine/04-hoologic.patch#L465) | `Hoologic::ImportBitmapModifier` | `VarReference _path` |
| Added | [plugin/hoologic.h:196](../patches/engine/04-hoologic.patch#L508) | `Hoologic::SaveBitmapModifier` | `void linkInternalReferences(ObjectLinkingScope *scope) override` |
| Added | [plugin/hoologic.h:197](../patches/engine/04-hoologic.patch#L509) | `Hoologic::SaveBitmapModifier` | `void visitInternalReferences(IStructuralReferenceVisitor *visitor) override` |
| Added | [plugin/hoologic.h:200](../patches/engine/04-hoologic.patch#L512) | `Hoologic::SaveBitmapModifier` | `VarReference _bitmap` |
| Added | [plugin/hoologic.h:201](../patches/engine/04-hoologic.patch#L513) | `Hoologic::SaveBitmapModifier` | `Event _applyWhen` |
| Added | [plugin/hoologic.h:203](../patches/engine/04-hoologic.patch#L515) | `Hoologic::SaveBitmapModifier` | `VarReference _path` |

## Bitmap display and removal

Interpret the second tagged field as a removal event. On apply remember original dimensions once, bind the displayed slot and resize to its pixels. Removal or disable clears the override, restores size and dirties the scene.

**Regression** - Voyage photo pages. Apply twice, replace the pixels and remove once. Verify the host returns to its initial size.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [runtime.h:2901](../patches/engine/01-runtime.patch#L1650) | `VisualElement` | `Common::WeakPtr<BitmapSlot> displayedBitmap` |
| Added | [runtime.h:2902](../patches/engine/01-runtime.patch#L1651) | `VisualElement` | `Common::SharedPtr<Graphics::ManagedSurface> bitmapOverride` |
| Changed | [plugin/hoologic.cpp:305](../patches/engine/04-hoologic.patch#L224) | `Hoologic` | `bool DisplayBitmapModifier::load(const PlugInModifierLoaderContext &context, const Data::Hoologic::DisplayBitmapModifier &data)` |
| Added | [plugin/hoologic.cpp:317](../patches/engine/04-hoologic.patch#L235) | `Hoologic` | `void DisplayBitmapModifier::linkInternalReferences(ObjectLinkingScope *scope)` |
| Added | [plugin/hoologic.cpp:321](../patches/engine/04-hoologic.patch#L239) | `Hoologic` | `void DisplayBitmapModifier::visitInternalReferences(IStructuralReferenceVisitor *visitor)` |
| Changed | [plugin/hoologic.cpp:325](../patches/engine/04-hoologic.patch#L245) | `Hoologic` | `bool DisplayBitmapModifier::respondsToEvent(const Event &evt) const` |
| Changed | [plugin/hoologic.cpp:329](../patches/engine/04-hoologic.patch#L249) | `Hoologic` | `VThreadState DisplayBitmapModifier::consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| Changed | [plugin/hoologic.cpp:355](../patches/engine/04-hoologic.patch#L275) | `Hoologic` | `void DisplayBitmapModifier::disable(Runtime *runtime)` |
| Added | [plugin/hoologic.h:136](../patches/engine/04-hoologic.patch#L474) | `Hoologic::DisplayBitmapModifier` | `void linkInternalReferences(ObjectLinkingScope *scope) override` |
| Added | [plugin/hoologic.h:137](../patches/engine/04-hoologic.patch#L475) | `Hoologic::DisplayBitmapModifier` | `void visitInternalReferences(IStructuralReferenceVisitor *visitor) override` |
| Added | [plugin/hoologic.h:140](../patches/engine/04-hoologic.patch#L478) | `Hoologic::DisplayBitmapModifier` | `VarReference _bitmap` |
| Added | [plugin/hoologic.h:141](../patches/engine/04-hoologic.patch#L479) | `Hoologic::DisplayBitmapModifier` | `Event _applyWhen` |
| Added | [plugin/hoologic.h:142](../patches/engine/04-hoologic.patch#L480) | `Hoologic::DisplayBitmapModifier` | `Event _removeWhen` |
| Added | [plugin/hoologic.h:143](../patches/engine/04-hoologic.patch#L481) | `Hoologic::DisplayBitmapModifier` | `Common::Point _originalSize` |
| Added | [plugin/hoologic.h:144](../patches/engine/04-hoologic.patch#L482) | `Hoologic::DisplayBitmapModifier` | `bool _applied = false` |
| Changed | [plugin/hoologic_data.cpp:59](../patches/engine/04-hoologic.patch#L526) | `Data::Hoologic` | `DataReadErrorCode DisplayBitmapModifier::load(PlugIn &plugIn, const PlugInModifier &prefix, DataReader &reader)` |
| Removed | [plugin/hoologic_data.h:77](../patches/engine/04-hoologic.patch#L536) | `Data::Hoologic::DisplayBitmapModifier` | `PlugInTypeTaggedValue unknown2VarRef` |
| Added | [plugin/hoologic_data.h:77](../patches/engine/04-hoologic.patch#L537) | `Data::Hoologic::DisplayBitmapModifier` | `PlugInTypeTaggedValue removeWhen` |

## Bitmap scaling

Resolve one variable reference in the incoming message at execution time. Ignore expired and non-variable objects. Accept a point or rounded scalar for both axes. Mode 1 is absolute, other modes calculate integer percentages constrained to 0 through 10000. Clamp output to at least one pixel and reject output above 4096 or unchanged. Replace the slot surface and request redraw.

**Regression** - Album and Voyage thumbnails. Check Voyage 1a3e07 reads echelle 1a2d70 through nine steps ending at 40 by 23. Try a nonsquare target, a half-scale copy and oversized output. Check an already displayed slot updates.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [plugin/hoologic.cpp:390](../patches/engine/04-hoologic.patch#L295) | `Hoologic` | `bool ScaleBitmapModifier::load(const PlugInModifierLoaderContext &context, const Data::Hoologic::ScaleBitmapModifier &data)` |
| Added | [plugin/hoologic.cpp:403](../patches/engine/04-hoologic.patch#L307) | `Hoologic` | `void ScaleBitmapModifier::linkInternalReferences(ObjectLinkingScope *scope)` |
| Added | [plugin/hoologic.cpp:407](../patches/engine/04-hoologic.patch#L311) | `Hoologic` | `void ScaleBitmapModifier::visitInternalReferences(IStructuralReferenceVisitor *visitor)` |
| Changed | [plugin/hoologic.cpp:411](../patches/engine/04-hoologic.patch#L317) | `Hoologic` | `bool ScaleBitmapModifier::respondsToEvent(const Event &evt) const` |
| Changed | [plugin/hoologic.cpp:415](../patches/engine/04-hoologic.patch#L321) | `Hoologic` | `VThreadState ScaleBitmapModifier::consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| Added | [plugin/hoologic.h:167](../patches/engine/04-hoologic.patch#L492) | `Hoologic::ScaleBitmapModifier` | `void linkInternalReferences(ObjectLinkingScope *scope) override` |
| Added | [plugin/hoologic.h:168](../patches/engine/04-hoologic.patch#L493) | `Hoologic::ScaleBitmapModifier` | `void visitInternalReferences(IStructuralReferenceVisitor *visitor) override` |
| Added | [plugin/hoologic.h:171](../patches/engine/04-hoologic.patch#L496) | `Hoologic::ScaleBitmapModifier` | `VarReference _bitmap` |
| Added | [plugin/hoologic.h:172](../patches/engine/04-hoologic.patch#L497) | `Hoologic::ScaleBitmapModifier` | `Event _applyWhen` |
| Added | [plugin/hoologic.h:174](../patches/engine/04-hoologic.patch#L499) | `Hoologic::ScaleBitmapModifier` | `int32 _mode = 0` |

## Rotator fields and geometry

Read degrees from field 4. Decode field 7 axisoffset, 8 ink, 15 sprite size, 16 canvas inset, 17 reference size and 18 fit. Expose ink as an integer. Round the input, accept 0 for copy or 1 for keyed, fail otherwise. Dirty the scene on change. Expose angle in degrees, signed axisoffset, size, width and height. Component x and y writes share validation. A wrong type fails. Whole sizes below two or rounded scalar dimensions outside 2 through 32767 are ignored with Continue. Axis scalars accept -32768 through 32767. Refit about the saved reference point after size or axis changes. See the [audit](phase-2-audit.md#rotator-field-identification) for integer rounding.

**Regression** - Voyage rings and Island Triceratops. At 83 square with horizontal offset 20 expect fitted side 148. Reverse the resize and check the origin.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [runtime.h:3088](../patches/engine/01-runtime.patch#L1680) | `Modifier` | `virtual bool setRotationAngle(double degrees)` |
| Added | [runtime.h:3089](../patches/engine/01-runtime.patch#L1681) | `Modifier` | `virtual bool getRotation(double &degrees, Common::Point &size, Common::Point &pivot, bool &keyed) const` |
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
| Changed | [elements.cpp:546](../patches/engine/06-elements-and-rendering.patch#L21) | - | `bool MovieElement::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |
| Changed | [elements.cpp:567](../patches/engine/06-elements-and-rendering.patch#L32) | - | `MiniscriptInstructionOutcome MovieElement::writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &result, const Common::String &attrib)` |
| Changed | [elements.cpp:588](../patches/engine/06-elements-and-rendering.patch#L44) | - | `CORO_BEGIN_DEFINITION(MovieElement::MovieElementConsumeCommandCoroutine)` |
| Added | [elements.cpp:1065](../patches/engine/06-elements-and-rendering.patch#L93) | - | `MiniscriptInstructionOutcome MovieElement::scriptSetAsset(MiniscriptThread *thread, const DynamicValue &value)` |
| Changed | [elements.cpp:1169](../patches/engine/06-elements-and-rendering.patch#L138) | - | `MiniscriptInstructionOutcome MovieElement::scriptRangeWriteRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &result, const Common::String &attrib)` |
| Added | [elements.h:145](../patches/engine/06-elements-and-rendering.patch#L988) | `MovieElement` | `MiniscriptInstructionOutcome scriptSetAsset(MiniscriptThread *thread, const DynamicValue &value)` |

## Movie colors

Request QuickTime dithering to the indexed project palette when necessary. For World Broke d165 remap swapped palette endpoints only if the middle 254 colors match.

**Regression** - World Broke. Compare black and white in d165, then play a movie with a different palette.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [elements.cpp:649](../patches/engine/06-elements-and-rendering.patch#L52) | - | `void MovieElement::activate()` |
| Changed | [elements.cpp:789](../patches/engine/06-elements-and-rendering.patch#L63) | - | `void MovieElement::render(Window *window)` |
| Added | [hacks.h:62](../patches/engine/07-game-quirks.patch#L254) | `GameQuirks` | `uint32 swapMovieEndpoints = 0` |

## Asset writes and preloading

Read image and mToon asset names. The asset proxy supports direct replacement and chained Boolean asset.preload on cached media. True optimizes the cache. Rebind images or reset animation state on replacement. Image assignment retains the current top left and adopts the new media dimensions. Mark geometry dirty if they differ. World Broke Mask visibility stays separate. See [the setter](generic-operations.md#image-replacement).

**Regression** - World Broke BLUE and Mask, Album page graphics. Replace an asset, preload it and reject an unknown name without losing the current graphic.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [elements.cpp:1290](../patches/engine/06-elements-and-rendering.patch#L167) | - | `bool ImageElement::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |
| Added | [elements.cpp:1307](../patches/engine/06-elements-and-rendering.patch#L180) | - | `template<class T> struct AssetPreloadWriteProxy : DynamicValueWriteDiscardHelper` |
| Added | [elements.cpp:1309](../patches/engine/06-elements-and-rendering.patch#L182) | `AssetPreloadWriteProxy` | `static MiniscriptInstructionOutcome write(MiniscriptThread *thread, const DynamicValue &value, void *objectRef, uintptr)` |
| Added | [elements.cpp:1313](../patches/engine/06-elements-and-rendering.patch#L186) | `AssetPreloadWriteProxy` | `static MiniscriptInstructionOutcome refAttrib(MiniscriptThread *, DynamicValueWriteProxy &proxy, void *objectRef, uintptr, const Common::String &attrib)` |
| Added | [elements.cpp:1322](../patches/engine/06-elements-and-rendering.patch#L195) | - | `MiniscriptInstructionOutcome ImageElement::scriptSetPreload(MiniscriptThread *thread, const DynamicValue &value)` |
| Added | [elements.cpp:1331](../patches/engine/06-elements-and-rendering.patch#L204) | - | `MiniscriptInstructionOutcome ImageElement::scriptSetAsset(MiniscriptThread *thread, const DynamicValue &value)` |
| Changed | [elements.cpp:1368](../patches/engine/06-elements-and-rendering.patch#L242) | - | `MiniscriptInstructionOutcome ImageElement::writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &writeProxy, const Common::String &attrib)` |
| Changed | [elements.cpp:1712](../patches/engine/06-elements-and-rendering.patch#L493) | - | `bool MToonElement::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |
| Added | [elements.cpp:1743](../patches/engine/06-elements-and-rendering.patch#L504) | - | `MiniscriptInstructionOutcome MToonElement::scriptSetPreload(MiniscriptThread *thread, const DynamicValue &value)` |
| Added | [elements.cpp:1752](../patches/engine/06-elements-and-rendering.patch#L513) | - | `MiniscriptInstructionOutcome MToonElement::scriptSetAsset(MiniscriptThread *thread, const DynamicValue &value)` |
| Changed | [elements.cpp:1786](../patches/engine/06-elements-and-rendering.patch#L548) | - | `MiniscriptInstructionOutcome MToonElement::writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &result, const Common::String &attrib)` |
| Added | [elements.h:199](../patches/engine/06-elements-and-rendering.patch#L996) | `ImageElement` | `MiniscriptInstructionOutcome scriptSetAsset(MiniscriptThread *thread, const DynamicValue &value)` |
| Added | [elements.h:222](../patches/engine/06-elements-and-rendering.patch#L1012) | `ImageElement` | `template<class T> friend struct AssetPreloadWriteProxy` |
| Added | [elements.h:223](../patches/engine/06-elements-and-rendering.patch#L1013) | `ImageElement` | `MiniscriptInstructionOutcome scriptSetPreload(MiniscriptThread *thread, const DynamicValue &value)` |
| Added | [elements.h:299](../patches/engine/06-elements-and-rendering.patch#L1040) | `MToonElement` | `template<class T> friend struct AssetPreloadWriteProxy` |
| Added | [elements.h:300](../patches/engine/06-elements-and-rendering.patch#L1041) | `MToonElement` | `MiniscriptInstructionOutcome scriptSetPreload(MiniscriptThread *thread, const DynamicValue &value)` |
| Added | [elements.h:302](../patches/engine/06-elements-and-rendering.patch#L1043) | `MToonElement` | `MiniscriptInstructionOutcome scriptSetAsset(MiniscriptThread *thread, const DynamicValue &value)` |
| Added | [hacks.h:73](../patches/engine/07-game-quirks.patch#L265) | `GameQuirks` | `bool (*showOnAssetChange)(const Structural &, const Structural *) = nullptr` |

## Image clipping and conversion

Keep the full origin for child and script coordinates. Check the far edges in 32 bits before constructing the signed 16-bit destination. Skip an empty, inverted or unrepresentable image destination without changing the script object. Apply a local image clip to rendering and mouse tests. Cache indexed conversions by asset and palette to avoid copying packed RGB into an indexed window.

**Regression** - Island notebook and telescope. Click on either side of a strip boundary and change palette without replacing the image. Also check an image moving beyond the positive coordinate range and ordinary partial clipping. See the [3x observation](scheduler.md#image-destination-assertion).

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [elements.cpp:1272](../patches/engine/06-elements-and-rendering.patch#L152) | - | `bool ImageElement::load(ElementLoaderContext &context, const Data::ImageElement &data)` |
| Added | [elements.cpp:1488](../patches/engine/06-elements-and-rendering.patch#L329) | - | `bool ImageElement::isMouseCollisionAtPoint(int32 relativeX, int32 relativeY) const` |
| Changed | [elements.cpp:1492](../patches/engine/06-elements-and-rendering.patch#L340) | - | `void ImageElement::render(Window *window)` |
| Added | [elements.h:210](../patches/engine/06-elements-and-rendering.patch#L1004) | `ImageElement` | `bool isMouseCollisionAtPoint(int32 relativeX, int32 relativeY) const override` |
| Added | [elements.h:227](../patches/engine/06-elements-and-rendering.patch#L1017) | `ImageElement` | `Common::Rect _imageClip` |
| Added | [elements.h:232](../patches/engine/06-elements-and-rendering.patch#L1022) | `ImageElement` | `Common::SharedPtr<Graphics::ManagedSurface> _indexedImage` |
| Added | [elements.h:233](../patches/engine/06-elements-and-rendering.patch#L1023) | `ImageElement` | `uint32 _indexedAssetID = 0` |
| Added | [elements.h:234](../patches/engine/06-elements-and-rendering.patch#L1024) | `ImageElement` | `byte _indexedPalette[256 * 3] = {}` |

## Rotated drawing and hit tests

Find active rotation, inverse-map destination coordinates through angle and pivot, and scale frame bounds. For default ink in indexed output, copy spans for Rotator ink 0 and skip index 255 for ink 1. Background transparent and matte use the explicit background color. See [the kit](generic-operations.md#rotator-ink). Exclude unused canvas from rotated default-ink hits while retaining white interior pixels. Adjust relative collision bounds for scaled animation.

**Regression** - Voyage rings and Island inventory. Click inside the rotated sprite and then in an empty canvas corner. Try keyed and default ink.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [elements.cpp:1415](../patches/engine/06-elements-and-rendering.patch#L256) | - | `static bool findRotation(const IModifierContainer &container, double &angle, Common::Point &size, Common::Point &pivot, bool &keyed)` |
| Added | [elements.cpp:1426](../patches/engine/06-elements-and-rendering.patch#L267) | - | `struct RotatedCelTransform` |
| Added | [elements.cpp:1427](../patches/engine/06-elements-and-rendering.patch#L268) | `RotatedCelTransform` | `RotatedCelTransform(double angle, Common::Point size, Common::Point pivot)` |
| Added | [elements.cpp:1433](../patches/engine/06-elements-and-rendering.patch#L274) | `RotatedCelTransform` | `bool map(double dx, double dy, double &u, double &v) const` |
| Added | [elements.cpp:1441](../patches/engine/06-elements-and-rendering.patch#L282) | `RotatedCelTransform` | `Common::Point _size, _pivot` |
| Added | [elements.cpp:1442](../patches/engine/06-elements-and-rendering.patch#L283) | `RotatedCelTransform` | `double _c, _s` |
| Added | [elements.cpp:1447](../patches/engine/06-elements-and-rendering.patch#L288) | - | `static bool renderRotatedCel(VisualElement *element, Graphics::ManagedSurface &dest, const Graphics::ManagedSurface &src, const Common::Rect &rect, const Palette &palette, const ColorRGB8 *key = nullptr)` |
| Added | [elements.cpp:1483](../patches/engine/06-elements-and-rendering.patch#L324) | - | `static bool isRotatedKeyedInk(VisualElementRenderProperties::InkMode ink)` |
| Added | [elements.cpp:1908](../patches/engine/06-elements-and-rendering.patch#L561) | - | `static Common::Rect scaleMToonFrame(const Common::Rect &frame, const Common::Rect &asset, const Common::Rect &element)` |
| Added | [elements.cpp:1917](../patches/engine/06-elements-and-rendering.patch#L570) | - | `static uint32 mToonColorKey(const Palette &palette, const ColorRGB8 &color, bool *warned)` |
| Changed | [elements.cpp:1937](../patches/engine/06-elements-and-rendering.patch#L598) | - | `void MToonElement::render(Window *window)` |
| Changed | [elements.cpp:2019](../patches/engine/06-elements-and-rendering.patch#L643) | - | `bool MToonElement::isMouseCollisionAtPoint(int32 relativeX, int32 relativeY) const` |
| Changed | [elements.cpp:2072](../patches/engine/06-elements-and-rendering.patch#L679) | - | `Common::Rect MToonElement::getRelativeCollisionRect() const` |

## Media cue ranges

Allow a single marker to supply both endpoints. Resolve an mToon label case-insensitively against frame range names, convert zero-based bounds to one-based cels and check cues at playback boundaries.

**Regression** - World Broke animation sequences. Check a one-cel marker and a named range at entry, exit and loop.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [runtime.h:2733](../patches/engine/01-runtime.patch#L1625) | `Element` | `virtual bool resolveMediaMarkerRange(const Label &label, int32 &first, int32 &last) const` |
| Changed | [plugin/standard.cpp:376](../patches/engine/03-modifiers-and-saves.patch#L334) | `Standard` | `VThreadState MediaCueMessengerModifier::consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| Added | [elements.cpp:2152](../patches/engine/06-elements-and-rendering.patch#L688) | - | `bool MToonElement::resolveMediaMarkerRange(const Label &label, int32 &first, int32 &last) const` |
| Changed | [elements.cpp:2167](../patches/engine/06-elements-and-rendering.patch#L709) | - | `void MToonElement::playMedia(Runtime *runtime, Project *project)` |
| Added | [elements.h:243](../patches/engine/06-elements-and-rendering.patch#L1032) | `MToonElement` | `bool resolveMediaMarkerRange(const Label &label, int32 &first, int32 &last) const override` |

## Resume and sound activation

Reveal the selected preloaded red door on resume. Avoid starting unpaused sounds just because a lookup loaded their scene. Active autoplay remains responsible for Play.

**Regression** - World Broke steel door and Album dormant pages. Verify the last cel drives the door and hot lookup adds no audio.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [elements.cpp:2419](../patches/engine/06-elements-and-rendering.patch#L727) | - | `void MToonElement::onPauseStateChanged()` |
| Changed | [elements.cpp:3023](../patches/engine/06-elements-and-rendering.patch#L975) | - | `bool SoundElement::load(ElementLoaderContext &context, const Data::SoundElement &data)` |
| Added | [hacks.h:72](../patches/engine/07-game-quirks.patch#L264) | `GameQuirks` | `bool (*showOnResume)(const Structural &) = nullptr` |

## Text focus and editing

Subscribe the label to keyboard events on Enable Edit. Select arms replacement and Deselect cancels replacement. Handle printable ASCII and Backspace on keydown. Disable and deactivation release the listener. Direct text and line writes invalidate calculated display.

**Regression** - Album first notebook and World Broke terminal. Type a, b, Backspace, c and expect ac. Disable editing and confirm subsequent keystrokes do nothing.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Changed | [elements.cpp:2451](../patches/engine/06-elements-and-rendering.patch#L739) | - | `TextLabelElement::TextLabelElement(const TextLabelElement &other)` |
| Changed | [elements.cpp:2462](../patches/engine/06-elements-and-rendering.patch#L747) | - | `TextLabelElement::~TextLabelElement()` |
| Changed | [elements.cpp:2537](../patches/engine/06-elements-and-rendering.patch#L755) | - | `void TextLabelElement::activate()` |
| Added | [elements.cpp:2616](../patches/engine/06-elements-and-rendering.patch#L817) | - | `VThreadState TextLabelElement::asyncConsumeCommand(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| Added | [elements.cpp:2643](../patches/engine/06-elements-and-rendering.patch#L844) | - | `void TextLabelElement::onKeyboardEvent(Runtime *runtime, const KeyboardInputEvent &event)` |
| Changed | [elements.cpp:2664](../patches/engine/06-elements-and-rendering.patch#L866) | - | `void TextLabelElement::deactivate()` |
| Changed | [elements.cpp:2909](../patches/engine/06-elements-and-rendering.patch#L959) | - | `MiniscriptInstructionOutcome TextLabelElement::scriptSetText(MiniscriptThread *thread, const DynamicValue &value)` |
| Changed | [elements.cpp:2926](../patches/engine/06-elements-and-rendering.patch#L967) | - | `MiniscriptInstructionOutcome TextLabelElement::scriptSetLine(MiniscriptThread *thread, size_t lineIndex, const DynamicValue &value)` |
| Changed | [elements.h:348](../patches/engine/06-elements-and-rendering.patch#L1052) | - | `class TextLabelElement : public VisualElement, public IKeyboardEventReceiver`<br>Previously `class TextLabelElement : public VisualElement` |
| Added | [elements.h:353](../patches/engine/06-elements-and-rendering.patch#L1057) | `TextLabelElement` | `VThreadState asyncConsumeCommand(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg) override` |
| Added | [elements.h:354](../patches/engine/06-elements-and-rendering.patch#L1058) | `TextLabelElement` | `void onKeyboardEvent(Runtime *runtime, const KeyboardInputEvent &evt) override` |
| Added | [elements.h:402](../patches/engine/06-elements-and-rendering.patch#L1066) | `TextLabelElement` | `Common::SharedPtr<KeyboardEventSignaller> _editSignaller` |
| Added | [elements.h:403](../patches/engine/06-elements-and-rendering.patch#L1067) | `TextLabelElement` | `bool _replaceOnType = false` |

## Calculated labels and fonts

Expand angle-bracket variable names from scope into cached display text for string and integer values. Refresh on activation or Update Calculated. Skip bitmap text and formatted Mac spans. Use optional mono strikes for notebook fallback when the requested font is unavailable.

**Regression** - Albert counters and names. Change a variable, request recalculation and check wrapping with and without the fallback font.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [elements.cpp:2567](../patches/engine/06-elements-and-rendering.patch#L768) | - | `void TextLabelElement::updateCalculatedFields()` |
| Changed | [elements.cpp:2672](../patches/engine/06-elements-and-rendering.patch#L878) | - | `void TextLabelElement::render(Window *window)` |
| Added | [elements.h:404](../patches/engine/06-elements-and-rendering.patch#L1068) | `TextLabelElement` | `bool _hasCalculatedText = false` |
| Added | [elements.h:405](../patches/engine/06-elements-and-rendering.patch#L1069) | `TextLabelElement` | `Common::String _calculatedText` |
| Added | [elements.h:407](../patches/engine/06-elements-and-rendering.patch#L1071) | `TextLabelElement` | `void updateCalculatedFields()` |
| Added | [hacks.h:57](../patches/engine/07-game-quirks.patch#L249) | `GameQuirks` | `bool useMonoStrikes = false` |

## Transitions and palettes

Keep indexed pixels and the outgoing palette. Convert for optional RGB presentation using transfer tables for blending. Only program the host palette in indexed output. Fade the outgoing frame to black then bring up the incoming frame. The World Broke eight-step 2000 ms pattern uses 450 ms.

**Regression** - World Broke intro. Compare default and worldbroke_linear with a palette change and check both endpoints and the fade midpoint.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [runtime.cpp:5167](../patches/engine/01-runtime.patch#L485) | - | `struct WorldBrokeTransfer` |
| Added | [runtime.cpp:5168](../patches/engine/01-runtime.patch#L486) | `WorldBrokeTransfer` | `uint16 decode[256]` |
| Added | [runtime.cpp:5169](../patches/engine/01-runtime.patch#L487) | `WorldBrokeTransfer` | `byte encode[65536]` |
| Added | [runtime.cpp:5171](../patches/engine/01-runtime.patch#L489) | `WorldBrokeTransfer` | `WorldBrokeTransfer()` |
| Added | [runtime.cpp:5182](../patches/engine/01-runtime.patch#L500) | `WorldBrokeTransfer` | `byte mix(byte a, byte b, uint weight) const` |
| Added | [runtime.cpp:5187](../patches/engine/01-runtime.patch#L505) | - | `static void presentIndexed(OSystem *system, const Graphics::ManagedSurface &surface, const Common::Rect &src, int left, int top, const byte *palette, const Graphics::ManagedSurface *old, const byte *oldPalette, uint weight)` |
| Changed | [runtime.cpp:5222](../patches/engine/01-runtime.patch#L541) | - | `void Runtime::drawFrame()` |
| Changed | [runtime.cpp:7360](../patches/engine/01-runtime.patch#L860) | - | `void Runtime::setGlobalPalette(const Palette &palette)` |
| Added | [runtime.h:2032](../patches/engine/01-runtime.patch#L1548) | `Runtime` | `Palette _outgoingPalette` |
| Added | [render.cpp:465](../patches/engine/06-elements-and-rendering.patch#L1133) | `Render` | `template<typename Pixel> static void fadeFrame(Graphics::ManagedSurface &dst, const Graphics::ManagedSurface &src, uint32 gain)` |
| Changed | [render.cpp:487](../patches/engine/06-elements-and-rendering.patch#L1159) | `Render` | `void renderSceneTransition(Runtime *runtime, Window *mainWindow, const SceneTransitionEffect &effect, uint32 startTime, uint32 endTime, uint32 currentTime, const Graphics::ManagedSurface &oldFrame, const Graphics::ManagedSurface &newFrame)` |
| Added | [hacks.h:60](../patches/engine/07-game-quirks.patch#L252) | `GameQuirks` | `bool linearPresentation = false` |
| Added | [hacks.h:61](../patches/engine/07-game-quirks.patch#L253) | `GameQuirks` | `uint32 patternDissolveMS = 0` |

## World Broke registration

Register presentation, terminal, timer, door, palette, cursor, Boolean, asset and message callbacks for the English Windows boot ID. The [exception register](phase-2-audit.md#the-day-the-world-broke) lists each nested lambda predicate and its control.

**Regression** - World Broke original MPX. Run the 3x route, then Manny separately at normal speed. Verify notebook policies stay off.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [hacks.cpp:93](../patches/engine/07-game-quirks.patch#L29) | `HackSuites` | `void addWorldBrokeQuirks(const MTropolisGameDescription &desc, Hacks &hacks)` |
| Added | [hacks.h:123](../patches/engine/07-game-quirks.patch#L289) | `HackSuites` | `void addWorldBrokeQuirks(const MTropolisGameDescription &desc, Hacks &hacks)` |

## Island legacy props

Store an expected point for each fixed prop and repair just its reversed pair while notebook policy is active. The registration covers Shell B, the note and the left hatch.

**Regression** - Island. Compare new and legacy saves twice. Move an unrelated object through a reversed point and verify it stays there.

| Change | Source | Scope | Signature or declaration |
| --- | --- | --- | --- |
| Added | [hacks.cpp:224](../patches/engine/07-game-quirks.patch#L160) | `HackSuites` | `class IslandFixedPropHooks : public StructuralHooks` |
| Added | [hacks.cpp:226](../patches/engine/07-game-quirks.patch#L162) | `HackSuites::IslandFixedPropHooks` | `IslandFixedPropHooks(int16 x, int16 y)` |
| Added | [hacks.cpp:228](../patches/engine/07-game-quirks.patch#L164) | `HackSuites::IslandFixedPropHooks` | `void onSetPosition(Runtime *runtime, Structural *, const Common::Point &, Common::Point &pt) override` |
| Added | [hacks.cpp:235](../patches/engine/07-game-quirks.patch#L171) | `HackSuites::IslandFixedPropHooks` | `const Common::Point _position` |

## Regression evidence

Compare the cases above with [World Broke playback](quirks.md#synchronized-3x-replay-on-original-media), [Album factory state](album-windows-factory-state.md), [camera](album-camera.md), [Voyage rings](voyage.md#istanbul-rings-and-frog), [Nile](voyage.md#from-the-archives-to-the-nile), [Island telescope](sequel-launch.md#tracking-the-telescope) and [restore race](sequel-launch.md#restore-race-reproduced). These traces span different builds. Use the [four-title checklist](../CHECKLIST.md) to plan a new run.

## C++ integration notes

* ILoadUIProvider::namedSaveExists is pure virtual. Update test doubles and other providers alongside MTropolisEngine. A negative answer enables a factory fallback only on a matching startup request.
* Structural::addChild keeps one-argument calls valid via defaults. Its function type changed. Rebuild code that stores a pointer to that member.
* Modifier defaults decline rotation, return an empty bitmap slot and report no object-reference capability. Check the Boolean or pointer before using an output. Element marker range lookup defaults to one resolved marker at both ends.
* Read methods return success separately from the DynamicValue output. A successful writeRefAttribute prepares a proxy. The actual value can still fail validation on assignment. A returned VThread state describes dispatch progress, so verify the target state separately.

## Developer detection

The [four independent overrides](../patches/dev/) edit English Windows rows in detection_tables.h for albert1, albert2, albert3 and worldbroke. They clear the warning text and replace ADGF_UNSUPPORTED with ADGF_NO_FLAGS for preview testing. They introduce no engine function and are excluded from the digest. Check each directory with the [one-player smoke test](../memories.md#one-player-four-directories).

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
| World Broke | 0 | 2 | 5 | 2 | 1 | 10 |
| Album | 2 | 0 | 4 | 1 | 1 | 8 |
| Voyage | 3 | 0 | 2 | 1 | 1 | 7 |
| Island | 3 | 0 | 4 | 1 | 2 | 10 |

Six rules apply to each Albert title. Across all four games there are 23 distinct policies. [Terminal variable sharing](inline-aliases.md), [image sizing, rotation and clone assignment](generic-operations.md), [scheduling](scheduler.md) and [startup visibility](player-binding.md) now live in shared code.

### Registration and shared notebook policies

[Boot and project policy](#boot-and-project-policy) installs Hacks::game by boot ID. [`expectedProject`](#boot-and-project-policy) is a guard. After loadFromDescription, Runtime::runFrame clears the policy unless the platform is Windows and the selected Albert project matches album41, voyage or ile_myst respectively. This check happens after loading. A negative test should inspect load-time decisions as well as the final flags. World Broke relies on MTBOOT_WORLDBROKE_EN. The [developer detection overrides](#developer-detection) only affect launch eligibility.

### File, font and save compatibility

ScummVM already opens files through its archive and save interfaces. The engine still needs the game's names, record layout and fallback order. For example, Voyage tries two known CD spellings. It never generates DOS filenames. The font row selects glyphs from a substitute font. The Island hook preserves playability of earlier saves.

| Scope | Policy | Evidence and effect | Control or limit |
| --- | --- | --- | --- |
| Trilogy | [`nativeStartupFiles`](#boot-and-project-policy) and [`isFactorySave`](#startup-file-selection) | Startup-folder liste_pages supplies native page lists. All three laboratories use [standalone typed lists](native-lists.md). The factory sauve compound 19fbbe seeds the [first notebook](album-windows-factory-state.md). An empty user profile lacks both. | Replace the readers when native records load by type. Check blank, existing and corrupt named saves. Only absence permits factory fallback. Keep the prompt path separate. |
| Trilogy | [`useMonoStrikes`](#calculated-labels-and-fonts) | Missing requested fonts change notebook glyph advances. The fallback can select monochrome strikes. This is separate from distributing a substitute font. | Compare [font coverage](phase-4-gameplay.md#font-coverage-in-the-previews), caret, wrap and a present-font control before selecting by font capability. |
| Voyage | [`startupFileAlias`](#native-records-and-notebook-data) | Media can expose LISTE_PA.GES for liste_pages and TEXTESLA.DAT for textes_labo.dat. Try the short spelling only after the long lookup misses. | Supply both names with different contents, then only the short one. Prefer archive-level resolution if it respects precedence. |
| Island | [IslandFixedPropHooks](#island-legacy-props) | [Older notebooks](sequel-launch.md#three-reversed-points) can retain reversed points. On position writes with policy active, correct only the reverse of Shell B 118997 (114,308), Volcano note 5f8cf (343,48) and left hatch 11178d (96,157). | The hook sees every position write, without a save-version check. Compare an old and a clean notebook twice and move a different prop. Fixing future timer order cannot repair already persisted pairs. |

### Presentation settings

| Scope | Policy | Evidence and effect | Control or limit |
| --- | --- | --- | --- |
| World Broke | [`linearPresentation`](#transitions-and-palettes) | Indexed frames cannot directly represent every blended color. worldbroke_linear can request true-color output for an indexed project. The game keeps its indexed pixels. | Compare default and enabled fades with palette changes. Consider an independent renderer option. |
| World Broke | [`patternDissolveMS`](#transitions-and-palettes) | The retirement photo motivated a 450 ms estimate. It affects every eight-step 2000 ms pattern dissolve in this game. No corrupt duration is established. | Measure multiple transitions in the original player including another preset. Review independently of palette correctness. |

### Unresolved cases

The symptoms are reproducible. An original-player control could still change the diagnosis. In particular, the [pause setter](inline-aliases.md#visibility) does not prove that resuming a hidden animation should show it.

| Scope | Policy | Evidence and effect | Control or limit |
| --- | --- | --- | --- |
| Trilogy | [`photoPathVariable`](#photo-path-lookup) and [`isPhotoPath`](#photo-path-lookup) | Album and Voyage placer_photo0 read .object on v_self 1a2677 holding an absolute path. VariableModifier returns the string itself. The [camera trace](album-camera.md#camera) needs the value to survive copying. | Compare .object on two differently named strings, a non-path string and ObjRefP. Record the returned type before any later path resolution. |
| Trilogy | [`hideSiblingOnShow`](#visibility-and-mouse-routing) | On storage, script 1a3b9d shows card 19ed3a under 1a2424. The [full print](phase-4-gameplay.md#retiring-the-full-print) keeps its large frame 1a1c7b and caption 19f57e. Expansion explicitly shows both. Hide only those siblings of this card. | Compare the original Hide events, parent and clipping on accepted and refused drops, then expand. ScummVM checks passed in all three. The missing visual transition alone cannot distinguish an omitted send from inherited visibility. |
| Album | [`mergePageRequests`](#scene-stack-and-return) | Rapid clicks during a fade can queue two adjacent plain requests for the same page and repeat entry work. Coalesce only matching plain transitions. This applies throughout Album. | Count starts in a project requesting one page twice. Include a return-list entry, a destination addition and an intervening request. |
| Album | [`repairLocal`](#binding-copied-locals) | [Ball expansion](phase-4-gameplay.md#which-card-did-the-ball-hide) uses cardass 128b4c but reaches behavior adc13. Walk out of modifiers to the enclosing structural owner and select its direct cardass child so the card hides. | Test Frog in both directions and a second owner with the same child name. The stale reference is observable. Retail fallback precedence is open. |
| Island | [`integerPointVariable`](#cabin-photograph-weight) | [Cabin photo_a_afficher.Poids](phase-4-gameplay.md#the-weight-of-a-cabin-photograph) 1658b3 is declared as point (0,0) but receives a scalar weight. Construct an integer zero only for that declaration. | Compare retail assignment and readback into a zero and a nonzero point. Check two different weights after a page turn. |
| Island | [`readMissingField`](#margin-photograph-weight) | [Margin record](phase-4-gameplay.md#recovering-the-shared-photo-weight) 1a4875 lacks poids. On a miss read indice and fetch the corresponding poids from shared 1a18f4, as the page loader does. | Test unequal weights, a present field and an absent index. A type conversion cannot supply a missing field. |
| World Broke | [`useParentDestination`](#script-sends-and-destination) | CR01NN waitasec 53e8c5 lacks an element ancestor. If destination resolution fails, use structural parent dc3eaf. | Count exactly one delivery. Compare another orphan timer and a timer inside an element. |
| World Broke | [`clearCursorScript`](#world-manager-and-cursor) | ddbe0a requests cursor removal but supplies Boolean true. Clear the cursor element only for that combination. | Export None, true and false assignments separately and compare encoded types and live results. A shared encoding would point to a decoder issue. |
| World Broke | [`showOnResume`](#resume-and-sound-activation) | Hidden 11f59 reddoor(t)_mToon remains invisible on resume. Show when unpaused. | Pause and resume twice alongside an intentionally hidden animation. Trace whether retail sends Show or changes draw state only. |
| World Broke | [`fixMessage`](#script-sends-and-destination) | VPVC01 sends the placeholder ambient to PodRoom. On 10cbc9 to d84434, author 488, replace that exact string with Pod Room Amb Final.aiff so lookup succeeds. | Listen at entry and revisit. Compare another ambient request and check for an authored alias before assuming a typo. |
| World Broke | [`extraMessage`](#script-sends-and-destination) | BM03WWPush returns with controls disabled. In dbd7d6, dbf01a sending author 113 to eebdf also queues 340. | [The shipped send is immediate](#control-bar-message-order). Disable only this reply and trace the control bar on two returns. Check a different scene using the same script. |

#### Control bar message order

English Windows TDTWB1.MPL, SHA-256 `f68ac3bd4662f5ef98f014224e95523d06a1077a578be38b4a6d9812b106b2bd`. In the bootStream starting at 0x9d4a, the GUID at absolute 0x8150d is dbf01a. Decode the instruction at 0x81612 as three little-endian 16-bit words and two 32-bit words. Opcode 0x898, flags zero, size 14, event 900/113. The Send loader in miniscript.cpp treats clear bit 0x04 as immediate. The next eight sends carry 171, 173, 172, 50, 5, 7, 6 and 526.

In the [3x replay](phase-5-regressions.md#full-replay) at 05:05:11, Back Behavior de054b consumed 113. Scene dbd7d6 then received Scene Started. Only afterwards did 3cde50 and 3cef25 consume 340 to enable and show the bar. Send::execute queues the extra before dispatching the original, but the immediate send runs on the virtual thread ahead of the FIFO queue. A queued original would reverse the order. Gallery D instead schedules its replies under the immediate Messenger dispatch. Sharing the callback does not give the two sites identical timing. This trace verifies order with the repair enabled. It leaves open whether an earlier scene should have restored the bar.

### Shared engine tests

Run each probe against the original Windows player and the patched engine with just the relevant predicate disabled. Use small independently authored scenes where possible. Capture the first differing event, target, value type and visible state. Promote a rule only when it explains the positive cases and preserves the controls. These are proposed experiments.

1. **Activation order.** Check PD03EE and the three startup warnings with the common Hide rule. Verify a redundant Hide produces no duplicate event, a visible peer appears, and a later Show works. The print sibling hides occur during a later drag and remain independent.
2. **Local resolution.** Run [binding controls](player-binding.md) on duplicate names, missing names and aliases. The remaining Album repair crosses from a behavior to a structural child. The [terminal variables](inline-aliases.md) now use the serialized project slots.
3. **Scheduler and initialization.** See [native order and remaining differences](scheduler.md), [frame order](#command-queue-and-frame-order) and [timer fairness](#timer-fairness). Still compare removing one active timer during another callback, a mixed queue of moves with Kill and the separate null ObjRefP assignment in Album.
4. **Visual lifecycle.** Check Mask visibility and door resume against original hidden and paused controls. Asset geometry and Rotator ink now use the [shared implementations](generic-operations.md).
5. **Native serialization and value types.** Startup readers already share typed list decoding. Compare the bytes and script-visible values of a point list and an ordinary scalar list in native and ScummVM restores. Inspect .object return type and point assignment in separate probes. Neither the absent margin field nor the legacy fixed positions follow from a generic coercion rule.

**Keep content corrections separate.** A missing pair of Gallery D listeners and a disabled kit have different causes even though both involve messages. Do not auto-complete unanswered broadcasts, force-enable controls on scene return or change numerical comparisons globally. Check the [provisional contact rearm rule](phase-2-audit.md#what-belongs-in-the-engine) as well. It lives outside GameQuirks and can affect every title. Test two real contacts in one clock tick against recursive rearming before treating it as general player behavior.

### Hacks

A hack is a narrow substitute for an engine operation that is still incomplete. The [player investigation](inline-aliases.md) shows why we restrict the restart and point-order rules. The movie workaround substitutes a palette check for general indexed color remapping. These are the first candidates for shared implementation.

| Scope | Policy | Evidence and effect | Control or limit |
| --- | --- | --- | --- |
| Trilogy | [`transposeSavedPositions`](#notebook-position-order) and [`isPositionList`](#notebook-position-order) | The reset scripts expect the opposite coordinate order after load. CompoundVarLoader swaps points in child lists 19ecbe, 19e118 and 1a14f5 after commit. The ScummVM file stays unchanged. | Compare unequal x and y on disk, immediately after read and after script reset over two saves, including an unrelated list. A global swap could invert working saves. |
| World Broke | [`showOnAssetChange`](#asset-writes-and-preloading) | Mask stays hidden after replacement in scene/object pairs 3c429/3993f and 3507a/39b88. Show that named image. | Replay both mask routes. Compare a pre-hidden image receiving the same asset and one receiving a new asset. |
| World Broke | [`swapMovieEndpoints`](#movie-colors) | On indexed output movie d165 can exchange black and white. Correct indices 0 and 255 only when the endpoints are reversed and the other 254 entries agree. | Compare exact, reversed and one-middle-entry-different palettes. Check whether normal palette remapping could cover this case. |

### Quirks

A quirk corrects a specific mistake in the shipped game. The controls below distinguish direct evidence from a matching script in another edition.

#### Island

| Scope | Policy | Evidence and effect | Control or limit |
| --- | --- | --- | --- |
| Island | [`extraMessage`](#script-sends-and-destination) | [Retail C saves and D silently fails](phase-4-gameplay.md#retail-gallery-c-to-d). D lacks C's two loop completions. For active scene and target a4653, supply 255 for 165dd4 sending 65 and 254 for 15fc7c sending 58. The immediate Messenger path runs the original first. | [254 alone failed](phase-4-gameplay.md#gallery-d-test). Require 2103 and 2102 on 19f692 and writer 1a15d4 receiving 8 once. Check C unchanged. [Mid-D reload](phase-5-regressions.md#gallery-routes) resets stones. Saving after the win retains the fragment. |

#### World Broke

| Scope | Policy | Evidence and effect | Control or limit |
| --- | --- | --- | --- |
| World Broke | [`clearBoolean`](#manny-kit-state) | MN15 10c09d explicitly sets EkitDisabled 12e8b7 true at PC 56/57. On At Last Cel 805/0 clear that write so Manny's kit opens. Preserve PC 61's shared-scene assignment. | [Original MPX before and after](quirks.md#world-broke-on-original-data). Run shop and natural-busy at normal speed. The full route skips MN15. |

#### Forty photo slots

[`adjustComparison`](#notebook-capacity) protects all three notebooks with a comparison hook. The notebooks save 40 occupancy flags. [Retail Voyage](phase-4-gameplay.md#the-fortieth-photograph-in-retail-voyage) overwrote photo40 on shot 41 from an empty notebook. [Retail Album](phase-4-gameplay.md#retail-album-and-slot-51) wrote photo51 twice with occupancy forced full. Island shares the script pattern and has [ScummVM boundary tests](phase-4-gameplay.md#photo-test). Keep the evidence for the three games distinct.

| Site in OrderedCompareInstruction::execute | Why change that comparison |
| --- | --- |
| 105a87 | The search stops before the bound. Use 41 so it tests and marks slot 40. |
| 10b190 and 109ab1 | Limit the guards to 40. Album's nominal 51 exceeds the persisted flags. |
| Shutters 2c5de, 106ae, cd28e, 132061, 18b7d5, 1bb184, 5264d, 18417, a0a62, 15f16, 888536 | The name list can have holes. Read shared 1a18f4.occupe from 1 through 40. At the first free flag use left operand zero. If all are true use right plus one to select the game's warning 884. A failed read before a decision leaves operands alone. |

**Narrow this first.** The hook sees converted operands and a script ID. All three titles accept the union of IDs and any ordered comparison there with right operand 40 or 51. The hook receives neither the operator nor an instruction offset. Trace each edition's operator and program counter, then constrain matching to verified sites. Test another comparison with the same literal, a missing flag, a hole, slot 40, refusal after restart and deletion followed by reuse. Preserve the existing save layout and warning script.

# Project and scene lifecycle

[API index](../implementation-api.md) · [Events](lookup.md#events-and-numeric-attributes) · [Attributes](lookup.md#script-attributes) · [Hacks](../implementation-api.md#hacks) · [Quirks](../implementation-api.md#quirks)

Loading, scene changes, parent changes, cloning and teardown.

- [Boot and project policy](#boot-and-project-policy)
- [Standalone Windows projects](#standalone-windows-projects)
- [Windows 2.0 records](#windows-20-records)
- [Embedded Windows palettes](#embedded-windows-palettes)
- [Overlapping scene assets](#overlapping-scene-assets)
- [Scene stack and return](#scene-stack-and-return)
- [World Manager return history](#world-manager-return-history)
- [Nested returns](#nested-returns)
- [Tree insertion and layers](#tree-insertion-and-layers)
- [Aliases and clone ownership](#aliases-and-clone-ownership)
- [Element identity and loop](#element-identity-and-loop)
- [Visibility across a parent change](#visibility-across-a-parent-change)
- [Shared scene during teardown](#shared-scene-during-teardown)
- [Project close notification](#project-close-notification)

## Boot and project policy

Install the edition suite at player startup. Before project events, Windows 1.x and 2.0 indexed projects select boot asset 1 if it is a color table. Later color table messages still override it. Notebook defaults are shared, then specialized by project. World Broke can request RGB output while the game stays indexed. The root policy is checked again in runFrame. Expected notebook names are album41, voyage and ile_myst.

**Regression** - All four. Launch from separate cold directories, then try a mismatched project and verify no notebook remap.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [hacks.cpp:125](../../patches/engine/07-game-quirks.patch#L61) | Added | `HackSuites`<br>`static void addNotebookQuirks(GameQuirks &q)` |
| [hacks.cpp:186](../../patches/engine/07-game-quirks.patch#L122) | Added | `HackSuites`<br>`void addMagicalAlbumQuirks(const MTropolisGameDescription &desc, Hacks &hacks)` |
| [hacks.cpp:201](../../patches/engine/07-game-quirks.patch#L137) | Added | `HackSuites`<br>`void addFabulousVoyageQuirks(const MTropolisGameDescription &desc, Hacks &hacks)` |
| [hacks.cpp:250](../../patches/engine/07-game-quirks.patch#L186) | Added | `HackSuites`<br>`void addMysteriousIslandQuirks(const MTropolisGameDescription &desc, Hacks &hacks)` |
| [hacks.h:51](../../patches/engine/07-game-quirks.patch#L237) | Added | `struct GameQuirks` |
| [hacks.h:52](../../patches/engine/07-game-quirks.patch#L238) | Added | `GameQuirks`<br>`const char *expectedProject = nullptr` |
| [hacks.h:53](../../patches/engine/07-game-quirks.patch#L239) | Added | `GameQuirks`<br>`bool nativeStartupFiles = false` |
| [hacks.h:96](../../patches/engine/07-game-quirks.patch#L264) | Added | `Hacks`<br>`GameQuirks game` |
| [hacks.h:114](../../patches/engine/07-game-quirks.patch#L274) | Added | `HackSuites`<br>`void addMagicalAlbumQuirks(const MTropolisGameDescription &desc, Hacks &hacks)` |
| [hacks.h:115](../../patches/engine/07-game-quirks.patch#L275) | Added | `HackSuites`<br>`void addFabulousVoyageQuirks(const MTropolisGameDescription &desc, Hacks &hacks)` |
| [hacks.h:116](../../patches/engine/07-game-quirks.patch#L276) | Added | `HackSuites`<br>`void addMysteriousIslandQuirks(const MTropolisGameDescription &desc, Hacks &hacks)` |
| [mtropolis.cpp:107](../../patches/engine/08-player.patch#L8) | Changed | `Common::Error MTropolisEngine::run()` |

## Standalone Windows projects

An explicit main segment in a Windows boot script can run with no player EXE. In that case skip player and plug-in cursor resource discovery. Continue to load the named engine plug-ins. If executables exist, keep the original validation and selection rules.

**Regression** - Open each [cel control](../authoring-fixtures.md) with the generic Windows target. Check that a missing startup file still fails and a normal game still loads its cursors.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [boot.cpp:3123](../../patches/engine/10-opal.patch#L118) | Changed | `BootConfiguration bootProject(const MTropolisGameDescription &gameDesc)` |
| [boot.cpp:2552](../../patches/engine/10-opal.patch#L99) | Changed | `Boot`<br>`void findWindowsPlayer(Common::Archive &fs, Common::Path &resolvedPath, PlayerType &resolvedPlayerType, bool allowMissing)`<br>Previously `void findWindowsPlayer(Common::Archive &fs, Common::Path &resolvedPath, PlayerType &resolvedPlayerType)` |

## Windows 2.0 records

Read extended headers and counted strings, the extra compound field and the kit revision repeated in nonempty payloads. Accept ObjRefP 3 and ListMod 5. Reject conflicting revisions.

**Regression** - King of Dragon Pass. Load project variables and check the initial clan name.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [data.cpp:1907](../../patches/engine/02-script-and-data.patch#L82) | Changed | `Data`<br>`DataReadErrorCode CompoundVariableModifier::load(DataReader &reader)` |
| [data.cpp:1566](../../patches/engine/02-script-and-data.patch#L55) | Changed | `Data`<br>`DataReadErrorCode DragMotionModifier::load(DataReader &reader)` |
| [data.cpp:1643](../../patches/engine/02-script-and-data.patch#L64) | Changed | `Data`<br>`DataReadErrorCode ElementTransitionModifier::load(DataReader &reader)` |
| [data.cpp:1989](../../patches/engine/02-script-and-data.patch#L106) | Changed | `Data`<br>`DataReadErrorCode FloatingPointVariableModifier::load(DataReader &reader)` |
| [data.cpp:2038](../../patches/engine/02-script-and-data.patch#L133) | Changed | `Data`<br>`DataReadErrorCode PlugInModifier::load(DataReader &reader)` |
| [data.cpp:1976](../../patches/engine/02-script-and-data.patch#L97) | Changed | `Data`<br>`DataReadErrorCode PointVariableModifier::load(DataReader &reader)` |
| [data.cpp:2002](../../patches/engine/02-script-and-data.patch#L118) | Changed | `Data`<br>`DataReadErrorCode StringVariableModifier::load(DataReader &reader)` |
| [plugin/standard_data.cpp:85](../../patches/engine/03-modifiers-and-saves.patch#L1083) | Changed | `Data::Standard`<br>`DataReadErrorCode ObjectReferenceVariableModifier::load(PlugIn &plugIn, const PlugInModifier &prefix, DataReader &reader)` |

## Embedded Windows palettes

Mask the Windows RLE format flag while retaining depth checks. Read 256 BGRx entries supplied with indexed frames or trailing image data. Apply on activation and mToon changes.

**Regression** - King of Dragon Pass. Inspect title buttons and questionnaire art.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [assets.cpp:374](../../patches/engine/10-opal.patch#L7) | Changed | `void CachedMToon::loadRLEFrames(const Common::Array<uint8> &data)` |
| [assets.cpp:1004](../../patches/engine/10-opal.patch#L34) | Changed | `const Common::SharedPtr<CachedImage> &ImageAsset::loadAndCacheImage(Runtime *runtime)` |
| [assets.cpp:878](../../patches/engine/10-opal.patch#L19) | Added | `Common::SharedPtr<Palette> readWindowsAssetPalette(const byte *data)` |
| [assets.h:253](../../patches/engine/10-opal.patch#L59) | Added | `CachedImage`<br>`Common::SharedPtr<Palette> embeddedPalette` |
| [assets.h:247](../../patches/engine/10-opal.patch#L53) | Added | `Common::SharedPtr<Palette> readWindowsAssetPalette(const byte *data)` |
| [elements.cpp:1435](../../patches/engine/06-elements-and-rendering.patch#L327) | Changed | `void ImageElement::activate()` |
| [elements.cpp:2064](../../patches/engine/06-elements-and-rendering.patch#L838) | Changed | `void MToonElement::activate()` |
| [elements.cpp:2054](../../patches/engine/06-elements-and-rendering.patch#L821) | Added | `void MToonElement::applyEmbeddedPalette()` |
| [elements.h:277](../../patches/engine/06-elements-and-rendering.patch#L2038) | Added | `MToonElement`<br>`void applyEmbeddedPalette()` |

## Overlapping scene assets

Project::getAssetNameByID returns an empty name for a deleted or out-of-bounds slot. This lets scene loading continue to normal missing-media handling. Project::assignAssets registers each instance weakly in catalog order of arrival, discards expired registrations on the next load and applies asset hooks once per newly loaded instance. Project::getAssetByID returns the oldest live registration or an empty weak pointer. Streams keep independent payload offsets and caches. Scene teardown can expose the next copy without pinning the prior one. Supersedes the palette-only reuse in [the earlier test](../player-controls.md#shared-palettes).

**Regression** - Check the [Hall of Records sound and IronWorks palettes](../idle-and-owners.md#the-sound-in-the-second-scene). Run check-asset-owners.py for overlapping loads, both teardown orders, a retained owner, ID errors and repeated reentry.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [runtime.cpp:9639](../../patches/engine/01-runtime.patch#L2501) | Changed | `void Project::assignAssets(const Common::Array<Common::SharedPtr<Asset> >& assets, const Hacks &hacks)` |
| [runtime.cpp:9111](../../patches/engine/01-runtime.patch#L2397) | Changed | `Common::String Project::getAssetNameByID(uint32 assetID) const` |
| [runtime.cpp:9118](../../patches/engine/01-runtime.patch#L2406) | Changed | `Common::WeakPtr<Asset> Project::getAssetByID(uint32 assetID) const` |
| [runtime.h:2658](../../patches/engine/01-runtime.patch#L3464) | Changed | `Project`<br>`struct AssetDesc { AssetDesc(); uint32 typeCode; uint32 streamID; uint32 filePosition; size_t id; Common::String name; Common::Array<Common::WeakPtr<Asset> > instances; }`<br>Previously `struct AssetDesc { AssetDesc(); uint32 typeCode; uint32 streamID; uint32 filePosition; size_t id; Common::String name; Common::WeakPtr<Asset> asset; }` |

## Scene stack and return

Preserve an additive caller while replacing its overlay. Allow no distinct shared scene when the first child is the destination. Queue shared lifecycle messages only for valid scenes, skip empty entries on enumeration and [use the last pending Windows 1.x main-scene request](../six-cases.md#one-pending-destination). Replace the destination and both list flags together if the queue tail is another main-scene change. Other transition types remain barriers. An already dispatched request can still be followed by a fresh visit to the same page.

**Regression** - Album laboratory and World Broke room return. Count starts, no-next and no-previous notifications. Return from a replaced overlay to the original caller. Run [the isolated queue test](../../tools/check-pending-scene.py) on the patched source.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [runtime.cpp:6088](../../patches/engine/01-runtime.patch#L1587) | Changed | `void Runtime::executeCompleteTransitionToScene(const Common::SharedPtr<Structural> &targetScene)` |
| [runtime.cpp:6226](../../patches/engine/01-runtime.patch#L1657) | Changed | `void Runtime::executeHighLevelSceneTransition(const HighLevelSceneTransition &transition)` |
| [runtime.cpp:6368](../../patches/engine/01-runtime.patch#L1702) | Changed | `void Runtime::executeSharedScenePostSceneChangeActions()` |
| [runtime.cpp:7301](../../patches/engine/01-runtime.patch#L1815) | Changed | `void Runtime::getScenesInRenderOrder(Common::Array<Structural*> &scenes) const` |
| [runtime.cpp:8112](../../patches/engine/01-runtime.patch#L1986) | Changed | `void Runtime::addSceneStateTransition(const HighLevelSceneTransition &transition)` |
| [runtime.cpp:8241](../../patches/engine/01-runtime.patch#L2025) | Changed | `void Runtime::getSceneStack(Common::Array<Common::SharedPtr<Structural> >& sceneStack) const` |

## World Manager return history

A true clearReturnList write empties the scene return list without changing the current scene or pending transitions. False is inert. Ignore the platform audio buffer requests because ScummVM manages its buffers.

**Regression** - Dragon Pass. Proceed from the stockade to Sacred Time and check ac84f8.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [runtime.cpp:8126](../../patches/engine/01-runtime.patch#L1999) | Added | `void Runtime::clearSceneReturnList()` |
| [runtime.cpp:3427](../../patches/engine/01-runtime.patch#L750) | Added | `MiniscriptInstructionOutcome WorldManagerInterface::setClearReturnList(MiniscriptThread *thread, const DynamicValue &value)` |
| [runtime.h:1628](../../patches/engine/01-runtime.patch#L3262) | Added | `Runtime`<br>`void clearSceneReturnList()` |
| [runtime.h:2203](../../patches/engine/01-runtime.patch#L3362) | Added | `WorldManagerInterface`<br>`MiniscriptInstructionOutcome setClearReturnList(MiniscriptThread *thread, const DynamicValue &value)` |

## Nested returns

After copying the latest return destination, consume it in Windows 1.x and all v2 projects. The next return must reach the preceding caller. The [Windows 1.x control](../scene-operands.md#two-returns) uses the real player’s ten-byte history entries.

**Regression** - King of Dragon Pass. Choose an escort leader, close the story and verify Food accepts another action.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [runtime.cpp:6180](../../patches/engine/01-runtime.patch#L1633) | Changed | `void Runtime::executeHighLevelSceneReturn()` |

## Tree insertion and layers

Default addChild appends on load. A move prepends and can [reset visibility across scenes](#visibility-across-a-parent-change). A clone follows its source and queues visibility after initialization. Collect eligible scene layers before splicing, reserve a block for the copy and guard overflow.

**Regression** - Album scale. Check Previous and Next Element, successive copies, sparse layers 2 and 5 and overflow at 65534. Factory must open.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [runtime.cpp:3990](../../patches/engine/01-runtime.patch#L917) | Changed | `void Structural::addChild(const Common::SharedPtr<Structural> &child, const Structural *after, bool prepend)`<br>Previously `void Structural::addChild(const Common::SharedPtr<Structural>& child)` |
| [runtime.cpp:5839](../../patches/engine/01-runtime.patch#L1491) | Changed | `void Runtime::executeChangeObjectParent(RuntimeObject *object, RuntimeObject *newParent)` |
| [runtime.cpp:5921](../../patches/engine/01-runtime.patch#L1518) | Added | `static void collectSceneLayers(Structural *parent, Common::Array<VisualElement *> &layers)` |
| [runtime.cpp:5929](../../patches/engine/01-runtime.patch#L1526) | Added | `static void insertCloneLayers(VisualElement *scene, Structural *copy)` |
| [runtime.cpp:5961](../../patches/engine/01-runtime.patch#L1566) | Changed | `void Runtime::executeCloneObject(RuntimeObject *object)` |
| [runtime.h:2281](../../patches/engine/01-runtime.patch#L3377) | Changed | `Structural`<br>`void addChild(const Common::SharedPtr<Structural> &child, const Structural *after = nullptr, bool prepend = false)`<br>Previously `void addChild(const Common::SharedPtr<Structural> &child)` |

## Aliases and clone ownership

Walk structural and modifier children during remapping. Visit the Messenger with-value rather than relying on a cached source. Register instantiated aliases under the authored ID. When instantiating a Windows alias, let nested string and list copies share storage only with a project variable matching the header key, one-based slot, kind and name. Copy the header fields with the variable. A missing or stale slot keeps the clone private.

**Regression** - World Broke terminal and Album copied tools. Change a shared terminal value, revisit and check that ordinary clone-local variables remain separate.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [runtime.cpp:254](../../patches/engine/01-runtime.patch#L44) | Changed | `void ModifierChildCloner::visitChildModifierRef(Common::SharedPtr<Modifier> &modifier)` |
| [runtime.cpp:360](../../patches/engine/01-runtime.patch#L65) | Changed | `class ObjectRefRemapper : public MessengerBindingReset`<br>Previously `class ObjectRefRemapper : public IStructuralReferenceVisitor` |
| [runtime.cpp:335](../../patches/engine/01-runtime.patch#L69) | Removed | `ObjectRefRemapper`<br>`void visitChildStructuralRef(Common::SharedPtr<Structural> &structural) override` |
| [runtime.cpp:336](../../patches/engine/01-runtime.patch#L70) | Removed | `ObjectRefRemapper`<br>`void visitChildModifierRef(Common::SharedPtr<Modifier> &modifier) override` |
| [runtime.cpp:347](../../patches/engine/01-runtime.patch#L78) | Removed | `void ObjectRefRemapper::visitChildStructuralRef(Common::SharedPtr<Structural> &structural)` |
| [runtime.cpp:356](../../patches/engine/01-runtime.patch#L87) | Removed | `void ObjectRefRemapper::visitChildModifierRef(Common::SharedPtr<Modifier> &modifier)` |
| [runtime.cpp:2364](../../patches/engine/01-runtime.patch#L304) | Changed | `void MessengerSendSpec::visitInternalReferences(IStructuralReferenceVisitor *visitor)` |
| [runtime.cpp:4134](../../patches/engine/01-runtime.patch#L935) | Changed | `void Structural::materializeDescendents(Runtime *runtime, ObjectLinkingScope *outerScope)` |
| [runtime.h:1140](../../patches/engine/01-runtime.patch#L3164) | Removed | `MessengerSendSpec`<br>`Common::WeakPtr<Modifier> _resolvedVarSource` |
| [runtime.cpp:11777](../../patches/engine/01-runtime.patch#L3043) | Added | `void VariableModifier::linkSharedStorage(Project *project)` |
| [runtime.h:3277](../../patches/engine/01-runtime.patch#L3627) | Added | `VariableModifier`<br>`void linkSharedStorage(Project *project)` |
| [runtime.h:3305](../../patches/engine/01-runtime.patch#L3637) | Added | `VariableModifier`<br>`uint32 _aliasKey = 0` |
| [runtime.h:3306](../../patches/engine/01-runtime.patch#L3638) | Added | `VariableModifier`<br>`uint16 _aliasSlot = 0` |
| [runtime.cpp:11756](../../patches/engine/01-runtime.patch#L3032) | Changed | `VariableModifier::VariableModifier(const VariableModifier &other)` |
| [modifiers.cpp:3806](../../patches/engine/03-modifiers-and-saves.patch#L636) | Changed | `bool StringVariableModifier::load(ModifierLoaderContext &context, const Data::StringVariableModifier &data)` |

## Element identity and loop

Read objectid as the element runtime GUID so clones differ. Return the Boolean loop flag instead of the paused flag and register loop for Get/Set. Attribute lookup can hot-load a scene to resolve its contents.

**Regression** - Album libraries. Read two copies, verify distinct IDs and query a dormant page without starting its audio.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [runtime.cpp:3692](../../patches/engine/01-runtime.patch#L831) | Changed | `bool Structural::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |
| [runtime.cpp:4956](../../patches/engine/01-runtime.patch#L1097) | Changed | `Runtime::Runtime(OSystem *system, Audio::Mixer *mixer, ISaveUIProvider *saveProvider, ILoadUIProvider *loadProvider, const Common::SharedPtr<SubtitleRenderer> &subRenderer)` |

## Visibility across a parent change

Keep the original hidden and paused bits separate from live state and copy both when cloning. After moving a subtree between the active main and shared scenes on Windows, restore the default and current visibility and live pause bit before Parent Changed. Update the playback clock on a changed pause bit. No extra Pause or Hide messages. A move within one scene or involving an inactive scene leaves the live flags alone. See [native move controls and limits](../media-lifecycle.md#moving-a-group).

**Regression** - Check Album’s dragon delivery, Voyage and Island thumbnails, the return to full size and the Frog ball after cold reload.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [runtime.cpp:10190](../../patches/engine/01-runtime.patch#L2567) | Changed | `VisualElement::VisualElement()` |
| [runtime.cpp:10195](../../patches/engine/01-runtime.patch#L2574) | Changed | `VisualElement::VisualElement(const VisualElement &other)` |
| [runtime.cpp:10829](../../patches/engine/01-runtime.patch#L2824) | Changed | `bool VisualElement::loadCommon(const Common::String &name, uint32 guid, const Data::Rect &rect, uint32 elementFlags, uint16 layer, uint32 streamLocator, uint16 sectionID)` |
| [runtime.cpp:5832](../../patches/engine/01-runtime.patch#L1477) | Added | `static void resetReparentedState(Runtime *runtime, Structural *root)` |
| [runtime.cpp:10219](../../patches/engine/01-runtime.patch#L2585) | Added | `void VisualElement::resetStateOnSceneChange(Runtime *runtime)` |
| [runtime.h:3094](../../patches/engine/01-runtime.patch#L3582) | Added | `VisualElement`<br>`bool _initiallyVisible` |
| [runtime.h:3095](../../patches/engine/01-runtime.patch#L3583) | Added | `VisualElement`<br>`bool _initiallyPaused` |
| [runtime.h:2951](../../patches/engine/01-runtime.patch#L3528) | Added | `VisualElement`<br>`void resetStateOnSceneChange(Runtime *runtime)` |

## Shared scene during teardown

In mTropolis 2.0, retain the outgoing shared scene for script lookup while the planner schedules its replacement. Release that reference at the old scene’s unload action or on project close. The transition planner continues to use the target. Earlier runtimes keep their previous lookup order.

**Regression** - Maisy's Playhouse. See [the outgoing registry](../maisy.md#the-outgoing-registry). Check the receiver of unRegister Debug when leaving the foyer. The old registry must release its own entries.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [runtime.cpp:5775](../../patches/engine/01-runtime.patch#L1465) | Changed | `void Runtime::executeLowLevelSceneStateTransition(const LowLevelSceneStateTransitionAction &action)` |
| [runtime.cpp:8237](../../patches/engine/01-runtime.patch#L2018) | Changed | `const Common::SharedPtr<Structural> &Runtime::getActiveSharedScene() const` |
| [runtime.cpp:8229](../../patches/engine/01-runtime.patch#L2008) | Added | `void Runtime::setTransitionSharedScene(const Common::SharedPtr<Structural> &scene)` |
| [runtime.cpp:8040](../../patches/engine/01-runtime.patch#L1956) | Changed | `void Runtime::unloadProject()` |
| [runtime.h:1961](../../patches/engine/01-runtime.patch#L3295) | Added | `Runtime`<br>`Common::SharedPtr<Structural> _outgoingSharedScene` |
| [runtime.h:1962](../../patches/engine/01-runtime.patch#L3296) | Added | `Runtime`<br>`void setTransitionSharedScene(const Common::SharedPtr<Structural> &scene)` |

## Project close notification

On the first close command queue Project Ended on the root and drain messages before quitting.

**Regression** - Quit through the game. Check 36140 saves the journal and a cold process restores both pages.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [runtime.cpp:8073](../../patches/engine/01-runtime.patch#L1969) | Changed | `void Runtime::closeProject()` |

[API index](../implementation-api.md) · [Events](lookup.md#events-and-numeric-attributes) · [Attributes](lookup.md#script-attributes) · [Hacks](../implementation-api.md#hacks) · [Quirks](../implementation-api.md#quirks)

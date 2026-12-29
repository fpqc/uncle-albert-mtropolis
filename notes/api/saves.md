# Saves and game integration

[API index](../implementation-api.md) · [Events](lookup.md#events-and-numeric-attributes) · [Attributes](lookup.md#script-attributes) · [Hacks](../implementation-api.md#hacks) · [Quirks](../implementation-api.md#quirks)

Files, notebook order, capacity and title-specific callbacks.

- [Startup file selection](#startup-file-selection)
- [Native records and notebook data](#native-records-and-notebook-data)
- [Shared save errors](#shared-save-errors)
- [Notebook position order](#notebook-position-order)
- [Notebook capacity](#notebook-capacity)
- [Cabin photograph weight](#cabin-photograph-weight)
- [Margin photograph weight](#margin-photograph-weight)
- [Manny kit state](#manny-kit-state)
- [World Broke registration](#world-broke-registration)
- [Island legacy props](#island-legacy-props)

## Startup file selection

Keep prompt operations separate. For recognized startup folder requests route page and lab data to native readers. Test for a target-specific named save before substituting factory sauve for compound 19fbbe.

**Regression** - Album. Compare a blank profile, a user save and a corrupt existing save. Do not silently reset the last two to factory state.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [modifiers.cpp:419](../../patches/engine/03-modifiers-and-saves.patch#L47) | Changed | `VThreadState SaveAndRestoreModifier::consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| [saveload.cpp:193](../../patches/engine/03-modifiers-and-saves.patch#L1187) | Added | `bool MTropolisEngine::namedSaveExists(const Common::String &fileName)` |
| [saveload.h:61](../../patches/engine/03-modifiers-and-saves.patch#L1198) | Added | `ILoadUIProvider`<br>`virtual bool namedSaveExists(const Common::String &fileName) = 0` |
| [mtropolis.h:70](../../patches/engine/08-player.patch#L48) | Added | `MTropolisEngine`<br>`bool namedSaveExists(const Common::String &fileName) override` |
| [hacks.cpp:79](../../patches/engine/07-game-quirks.patch#L15) | Added | `bool GameQuirks::isFactorySave(uint32 guid) const` |
| [hacks.h:69](../../patches/engine/07-game-quirks.patch#L255) | Added | `GameQuirks`<br>`bool isFactorySave(uint32 guid) const` |

## Native records and notebook data

Parse bounded tagged plug-in records and typed lists. Load page paths and names, with Voyage short-name fallback. For standalone ListMod exports match the destination type, not its name or GUID. Require the zero prefix, revision 1001, ListMod revision 3, valid tags and exact EOF before assignment. Only the notebooks' startup-folder textes_labo.dat uses this path. The archive owns the source and the caller owns the returned stream. Validate factory child identities and types before assigning integers, lists and explicitly empty object references.

**Regression** - Albert startup. Expect 20 Album factory variables. Truncate a private copy, reject a wrong child and check both Voyage aliases. Expect 400 laboratory strings in Album and 600 each in Voyage and Island.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [runtime.cpp:8577](../../patches/engine/01-runtime.patch#L2090) | Added | `static bool readAlbumNativePlugin(Data::DataReader &reader, Data::PlugInModifier &header)` |
| [runtime.cpp:8584](../../patches/engine/01-runtime.patch#L2097) | Added | `static bool readAlbumNativeList(Data::DataReader &reader, int64 fileEnd, const Data::PlugInModifier &header, DynamicValueTypes::DynamicValueType expectedType, DynamicList &list)` |
| [runtime.cpp:8713](../../patches/engine/01-runtime.patch#L2226) | Added | `bool Project::loadAlbumPageLists(Modifier &target)` |
| [runtime.cpp:8702](../../patches/engine/01-runtime.patch#L2215) | Added | `Common::SeekableReadStream *Project::openStartupFile(const Common::String &name) const` |
| [runtime.cpp:8760](../../patches/engine/01-runtime.patch#L2273) | Added | `bool Project::loadNativeList(const Common::String &name, Modifier &target)` |
| [runtime.cpp:8786](../../patches/engine/01-runtime.patch#L2299) | Added | `bool Project::loadAlbumFactoryState(Modifier &target)` |
| [runtime.h:2562](../../patches/engine/01-runtime.patch#L3407) | Added | `Project`<br>`bool loadAlbumPageLists(Modifier &target)` |
| [runtime.h:2563](../../patches/engine/01-runtime.patch#L3408) | Added | `Project`<br>`bool loadAlbumFactoryState(Modifier &target)` |
| [runtime.h:2608](../../patches/engine/01-runtime.patch#L3438) | Added | `Project`<br>`Common::SeekableReadStream *openStartupFile(const Common::String &name) const` |
| [runtime.h:2564](../../patches/engine/01-runtime.patch#L3409) | Added | `Project`<br>`bool loadNativeList(const Common::String &name, Modifier &target)` |
| [hacks.h:54](../../patches/engine/07-game-quirks.patch#L240) | Added | `GameQuirks`<br>`const char *(*startupFileAlias)(const Common::String &) = nullptr` |

## Shared save errors

Check file creation and the serializer result. Finalize the output before testing for a write error. Report failure to the caller. This does not provide atomic replacement.

**Regression** - King of Dragon Pass. [Return the save result to the script](../king-of-dragon-pass.md#campaign-checkpoints).

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [saveload.cpp:94](../../patches/engine/03-modifiers-and-saves.patch#L1159) | Changed | `bool MTropolisEngine::save(ISaveWriter *writer, const Graphics::Surface *screenshotOverride, const Common::String &saveFileName, const Common::String &desc)` |

## Notebook position order

After a Windows 1.x compound restore, reverse the two components of each point in direct child ListMod variables. This reproduces the [typed stream round trip](../windows-streams.md#point-order) while keeping the ScummVM file encoding, standalone imports and non-point lists unchanged.

**Regression** - All three notebooks. Restore asymmetric coordinates twice, including Island shell and hatch, and compare a control point list.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [modifiers.cpp:54](../../patches/engine/03-modifiers-and-saves.patch#L15) | Changed | `bool CompoundVarLoader::readSave(Common::ReadStream *stream, uint32 saveFileVersion)` |
| [plugin/standard.cpp:1089](../../patches/engine/03-modifiers-and-saves.patch#L893) | Added | `Standard`<br>`void ListVariableModifier::transposePoints()` |
| [plugin/standard.h:282](../../patches/engine/03-modifiers-and-saves.patch#L1047) | Added | `Standard::ListVariableModifier`<br>`void transposePoints()` |

## Notebook capacity

The notebook hook receives the current instruction and adjusts numeric operands after coercion. Match its address against the compiled program at the verified zero-based index. Require the script GUID and an upper bound of 40 or 51. Shutters also require the project-specific site list. See [36 comparisons](../keyboard-dispatch.md#thirty-six-comparisons). Search 105a87 uses an exclusive upper bound of 41. Guards 10b190 and 109ab1 accept slots through 40. Each shutter compares against actual availability in liste_photos.occupe so a gap permits reuse and a full roll takes the existing 884 warning branch. Other comparisons keep their original operands.

**Regression** - All three Alberts. Fill the last slot, refuse another picture, save, restart, delete one print and reuse the gap. Check that no bitmap changes on refusal.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [miniscript.cpp:1363](../../patches/engine/02-script-and-data.patch#L779) | Changed | `MiniscriptInstructions`<br>`MiniscriptInstructionOutcome OrderedCompareInstruction::execute(MiniscriptThread *thread) const` |
| [hacks.h:66](../../patches/engine/07-game-quirks.patch#L252) | Added | `GameQuirks`<br>`void (*adjustComparison)(MiniscriptThread *, const MiniscriptInstruction *, double &, double &) = nullptr` |

## Cabin photograph weight

Project::loadModifierObject uses the integer factory for the configured zero point only. Keep the original header and normal hook dispatch. Island registers 1658b3, the Poids field of the temporary photo record. Other points retain their authored type.

**Regression** - Island cabin. Take two photos, turn away and return. Script 16762e should assign the weight, finish the record and redisplay both prints. Check cold reload separately.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [runtime.cpp:9515](../../patches/engine/01-runtime.patch#L2461) | Changed | `Common::SharedPtr<Modifier> Project::loadModifierObject(ModifierLoaderContext &loaderContext, const Data::DataObject &dataObject)` |
| [hacks.h:59](../../patches/engine/07-game-quirks.patch#L245) | Added | `GameQuirks`<br>`uint32 integerPointVariable = 0` |

## Margin photograph weight

After ordinary child lookup misses, the optional readMissingField hook can supply a value. Island resolves poids only on the margin record 1a4875. It dereferences indice and reads that entry from the shared photo list. Absent records and invalid indices retain normal lookup failure.

**Regression** - Island cabin. Restore a margin print and a page print with different saved weights. Return the thumbnail to the page, save and compare by photo index. Check that missing unrelated fields still fail.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [modifiers.cpp:3017](../../patches/engine/03-modifiers-and-saves.patch#L519) | Changed | `bool CompoundVariableModifier::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |
| [hacks.h:62](../../patches/engine/07-game-quirks.patch#L248) | Added | `GameQuirks`<br>`bool (*readMissingField)(MiniscriptThread *, Modifier &, const Common::String &, DynamicValue &) = nullptr` |
| [hacks.cpp:234](../../patches/engine/07-game-quirks.patch#L170) | Added | `HackSuites`<br>`static bool readIslandPhotoWeight(MiniscriptThread *thread, Modifier &record, const Common::String &name, DynamicValue &result)` |

## Manny kit state

Filter a Boolean true write by script, variable and triggering event. MN15 script 10c09d clears 12e8b7 on At Last Cel with info zero. Leave the shared-scene assignment intact.

**Regression** - World Broke original data. Verify the kit before and after MN15 on both branches at normal speed.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [modifiers.cpp:3241](../../patches/engine/03-modifiers-and-saves.patch#L571) | Changed | `bool BooleanVariableModifier::varSetValue(MiniscriptThread *thread, const DynamicValue &value)` |
| [hacks.h:63](../../patches/engine/07-game-quirks.patch#L249) | Added | `GameQuirks`<br>`bool (*clearBoolean)(uint32 sender, uint32 variable, const Event &evt) = nullptr` |

## World Broke registration

Register presentation, Boolean and message callbacks for the English Windows boot ID. The [exception register](../phase-2-audit.md#the-day-the-world-broke) lists each nested lambda predicate and its control.

**Regression** - World Broke original MPX. Run the 3x route, then Manny separately at normal speed. Verify notebook policies stay off.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [hacks.cpp:102](../../patches/engine/07-game-quirks.patch#L38) | Added | `HackSuites`<br>`void addWorldBrokeQuirks(const MTropolisGameDescription &desc, Hacks &hacks)` |
| [hacks.h:113](../../patches/engine/07-game-quirks.patch#L273) | Added | `HackSuites`<br>`void addWorldBrokeQuirks(const MTropolisGameDescription &desc, Hacks &hacks)` |

## Island legacy props

Store an expected point for each fixed prop and repair just its reversed pair while notebook policy is active. The registration covers Shell B, the note and the left hatch.

**Regression** - Island. Compare new and legacy saves twice. Move an unrelated object through a reversed point and verify it stays there.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [hacks.cpp:218](../../patches/engine/07-game-quirks.patch#L154) | Added | `HackSuites`<br>`class IslandFixedPropHooks : public StructuralHooks` |
| [hacks.cpp:220](../../patches/engine/07-game-quirks.patch#L156) | Added | `HackSuites::IslandFixedPropHooks`<br>`IslandFixedPropHooks(int16 x, int16 y)` |
| [hacks.cpp:222](../../patches/engine/07-game-quirks.patch#L158) | Added | `HackSuites::IslandFixedPropHooks`<br>`void onSetPosition(Runtime *runtime, Structural *, const Common::Point &, Common::Point &pt) override` |
| [hacks.cpp:229](../../patches/engine/07-game-quirks.patch#L165) | Added | `HackSuites::IslandFixedPropHooks`<br>`const Common::Point _position` |

[API index](../implementation-api.md) · [Events](lookup.md#events-and-numeric-attributes) · [Attributes](lookup.md#script-attributes) · [Hacks](../implementation-api.md#hacks) · [Quirks](../implementation-api.md#quirks)

# Standard

[API index](../implementation-api.md) · [Events](lookup.md#events-and-numeric-attributes) · [Attributes](lookup.md#script-attributes) · [Hacks](../implementation-api.md#hacks) · [Quirks](../implementation-api.md#quirks)

Lists, object references and Windows 2.0 records.

- [Object reference variables](#object-reference-variables)
- [Empty object references](#empty-object-references)
- [List insertion and types](#list-insertion-and-types)
- [List iteration](#list-iteration)
- [Windows 2.0 cue, system and printing records](#windows-20-cue-system-and-printing-records)

## Object reference variables

Recognize the serialized set-to-source-parent event. Store the sender parent when available. Set modifiers copy a reference value. A scalar write through object targets the referenced variable, while object or null assigns the reference itself.

**Regression** - Album notebook. Copy a reference, mutate its target, clear the copy and check the source still addresses the original.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [runtime.h:3271](../../patches/engine/01-runtime.patch#L3606) | Added | `VariableModifier`<br>`virtual bool isObjectReferenceVariable() const` |
| [plugin/standard.cpp:509](../../patches/engine/03-modifiers-and-saves.patch#L750) | Added | `Standard`<br>`bool ObjectReferenceVariableModifier::respondsToEvent(const Event &evt) const` |
| [plugin/standard.cpp:513](../../patches/engine/03-modifiers-and-saves.patch#L754) | Added | `Standard`<br>`VThreadState ObjectReferenceVariableModifier::consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| [plugin/standard.cpp:560](../../patches/engine/03-modifiers-and-saves.patch#L784) | Changed | `Standard`<br>`bool ObjectReferenceVariableModifier::varSetValue(MiniscriptThread *thread, const DynamicValue &value)` |
| [plugin/standard.cpp:866](../../patches/engine/03-modifiers-and-saves.patch#L820) | Changed | `Standard`<br>`MiniscriptInstructionOutcome ObjectReferenceVariableModifier::ObjectWriteInterface::write(MiniscriptThread *thread, const DynamicValue &value, void *objectRef, uintptr ptrOrOffset)` |
| [plugin/standard.h:176](../../patches/engine/03-modifiers-and-saves.patch#L1035) | Added | `Standard::ObjectReferenceVariableModifier`<br>`bool respondsToEvent(const Event &evt) const override` |
| [plugin/standard.h:177](../../patches/engine/03-modifiers-and-saves.patch#L1036) | Added | `Standard::ObjectReferenceVariableModifier`<br>`VThreadState consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg) override` |
| [plugin/standard.h:180](../../patches/engine/03-modifiers-and-saves.patch#L1039) | Added | `Standard::ObjectReferenceVariableModifier`<br>`bool isObjectReferenceVariable() const override` |

## Empty object references

Read .object as a typed object even if resolution fails. A typed empty object assigned to ObjRefP succeeds without changing its target. Explicit null clears the target and path. See [Windows dispatch and the clone reply](../generic-operations.md#empty-object-references).

**Regression** - Album. Save on the frog page with the blue ball in a margin. On cold load, check 12b030 sends 900/55 to 1a4a04, then 1a2f35 sends 900/51. Confirm the ball can be moved and saved again.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/standard.cpp:526](../../patches/engine/03-modifiers-and-saves.patch#L775) | Changed | `Standard`<br>`bool ObjectReferenceVariableModifier::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |
| [plugin/standard.cpp:624](../../patches/engine/03-modifiers-and-saves.patch#L808) | Changed | `Standard`<br>`MiniscriptInstructionOutcome ObjectReferenceVariableModifier::scriptSetObject(MiniscriptThread *thread, const DynamicValue &value)` |

## List insertion and types

Expose preferred list type for native loading. Preserve it on empty list value assignment. Empty and nonpersistent object lists initialize without a warning. A persistent Windows 1001 object list in revision 3 uses nine untagged 32-bit words per row. Require exactly count times 36 remaining bytes. Read each row, set hasObjectSlots and expand the typed list with empty references. Native EXTRAS appends from an unrelated buffer. See [the original controls and format](../timer-poll.md#the-wrong-buffer). Other populated object imports remain unsupported. Validate an indexed insert proxy, then append for normal conversion and shift to the requested position on assignment. A failed RHS must leave the list unchanged.

**Regression** - Check World Broke’s 18 lists, 732 initial slots and Diode after startup. Album opening. Insert between two entries, append and try an invalid index and failed conversion. Verify order and length.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/standard_data.cpp:119](../../patches/engine/03-modifiers-and-saves.patch#L1092) | Changed | `Data::Standard`<br>`DataReadErrorCode ListVariableModifier::load(PlugIn &plugIn, const PlugInModifier &prefix, DataReader &reader)` |
| [plugin/standard_data.h:123](../../patches/engine/03-modifiers-and-saves.patch#L1149) | Added | `Data::Standard::ListVariableModifier`<br>`bool hasObjectSlots = false` |
| [plugin/standard.cpp:942](../../patches/engine/03-modifiers-and-saves.patch#L840) | Changed | `Standard`<br>`bool ListVariableModifier::load(const PlugInModifierLoaderContext &context, const Data::Standard::ListVariableModifier &data)` |
| [plugin/standard.cpp:1022](../../patches/engine/03-modifiers-and-saves.patch#L885) | Changed | `Standard`<br>`bool ListVariableModifier::varSetValue(MiniscriptThread *thread, const DynamicValue &value)` |
| [plugin/standard.cpp:1018](../../patches/engine/03-modifiers-and-saves.patch#L874) | Added | `Standard`<br>`DynamicValueTypes::DynamicValueType ListVariableModifier::getPreferredContentType() const` |
| [plugin/standard.cpp:1241](../../patches/engine/03-modifiers-and-saves.patch#L993) | Added | `Standard`<br>`struct ListInsert : DynamicValueWriteDiscardHelper` |
| [plugin/standard.cpp:1242](../../patches/engine/03-modifiers-and-saves.patch#L994) | Added | `Standard::ListInsert`<br>`static MiniscriptInstructionOutcome write(MiniscriptThread *, const DynamicValue &value, void *objectRef, uintptr index)` |
| [plugin/standard.cpp:1260](../../patches/engine/03-modifiers-and-saves.patch#L1014) | Changed | `Standard`<br>`MiniscriptInstructionOutcome ListVariableModifier::writeRefAttributeIndexed(MiniscriptThread *thread, DynamicValueWriteProxy &writeProxy, const Common::String &attrib, const DynamicValue &index)` |
| [plugin/standard.h:290](../../patches/engine/03-modifiers-and-saves.patch#L1055) | Added | `Standard::ListVariableModifier`<br>`DynamicValueTypes::DynamicValueType getPreferredContentType() const` |

## List iteration

Assign a receiver to forAllDo. Capture the initial count and dispatch Do (505,0) with each item as incoming data and the list as source. Resume on the virtual thread after each delivery. Read the next item from current storage, stop on a missing entry or expired receiver. Reading sortAscend or sortDescend sorts an integer list in a private copy and returns its count. Other element types remain unverified.

**Regression** - Maisy's Playhouse. See [the Windows startup trace](../maisy.md#the-front-door).

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/standard.cpp:1101](../../patches/engine/03-modifiers-and-saves.patch#L908) | Changed | `Standard`<br>`bool ListVariableModifier::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |
| [plugin/standard.cpp:1177](../../patches/engine/03-modifiers-and-saves.patch#L930) | Added | `Standard`<br>`struct ListIteration` |
| [plugin/standard.cpp:1182](../../patches/engine/03-modifiers-and-saves.patch#L935) | Added | `Standard::ListIteration`<br>`size_t count` |
| [plugin/standard.cpp:1181](../../patches/engine/03-modifiers-and-saves.patch#L934) | Added | `Standard::ListIteration`<br>`size_t index` |
| [plugin/standard.cpp:1178](../../patches/engine/03-modifiers-and-saves.patch#L931) | Added | `Standard::ListIteration`<br>`Runtime *runtime` |
| [plugin/standard.cpp:1179](../../patches/engine/03-modifiers-and-saves.patch#L932) | Added | `Standard::ListIteration`<br>`Common::WeakPtr<RuntimeObject> source` |
| [plugin/standard.cpp:1184](../../patches/engine/03-modifiers-and-saves.patch#L937) | Added | `Standard::ListIteration`<br>`static VThreadState step(const ListIteration &state)` |
| [plugin/standard.cpp:1180](../../patches/engine/03-modifiers-and-saves.patch#L933) | Added | `Standard::ListIteration`<br>`Common::WeakPtr<RuntimeObject> target` |
| [plugin/standard.cpp:1215](../../patches/engine/03-modifiers-and-saves.patch#L968) | Added | `Standard`<br>`MiniscriptInstructionOutcome ListVariableModifier::scriptForAllDo(MiniscriptThread *thread, const DynamicValue &target)` |
| [plugin/standard.cpp:1227](../../patches/engine/03-modifiers-and-saves.patch#L981) | Changed | `Standard`<br>`MiniscriptInstructionOutcome ListVariableModifier::writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &writeProxy, const Common::String &attrib)` |
| [plugin/standard.h:304](../../patches/engine/03-modifiers-and-saves.patch#L1063) | Added | `Standard::ListVariableModifier`<br>`MiniscriptInstructionOutcome scriptForAllDo(MiniscriptThread *thread, const DynamicValue &target)` |
| [runtime.cpp:6573](../../patches/engine/01-runtime.patch#L1731) | Changed | `void Runtime::sendMessageOnVThread(const Common::SharedPtr<MessageDispatch> &dispatch)` |
| [runtime.h:269](../../patches/engine/01-runtime.patch#L3058) | Added | `EventIDs::EventID`<br>`kDo = 505` |

## Windows 2.0 cue, system and printing records

The Maisy row in `Boot::Games::games` now selects `bootMaisyWin` in place of `bootGeneric`. Boot Maisy with Standard and Hoo Logic under automatic version detection. The shared reader checks the repeated revision when a payload exists. Revision 2001 records may use MediaCue 2, empty SysInfo 1 and revision 1 of Bitmap Variable, Capture and Print. The loaders retain the existing typed fields. These checks cover decoding. For actual dispatch and PDF checks see [the full disc](../maisy.md#full-disc).

**Regression** - Maisy's Playhouse. See [loader replay and negative controls](../maisy.md#loader-replay).

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [boot.cpp:1683](../../patches/engine/10-opal.patch#L77) | Added | `Boot`<br>`void BootScriptContext::bootMaisyWin()` |
| [boot.cpp:1161](../../patches/engine/10-opal.patch#L69) | Added | `Boot::BootScriptContext`<br>`void bootMaisyWin()` |
| [boot.cpp:1941](../../patches/engine/10-opal.patch#L90) | Changed | `Boot::Games`<br>`const Game games[]` |
| [plugin/hoologic_data.cpp:30](../../patches/engine/04-hoologic.patch#L933) | Changed | `Data::Hoologic`<br>`DataReadErrorCode BitmapVariableModifier::load(PlugIn &plugIn, const PlugInModifier &prefix, DataReader &reader)` |
| [plugin/hoologic_data.cpp:39](../../patches/engine/04-hoologic.patch#L942) | Changed | `Data::Hoologic`<br>`DataReadErrorCode CaptureBitmapModifier::load(PlugIn &plugIn, const PlugInModifier &prefix, DataReader &reader)` |
| [plugin/hoologic_data.cpp:89](../../patches/engine/04-hoologic.patch#L960) | Changed | `Data::Hoologic`<br>`DataReadErrorCode PrintBitmapModifier::load(PlugIn &plugIn, const PlugInModifier &prefix, DataReader &reader)` |
| [plugin/standard_data.cpp:72](../../patches/engine/03-modifiers-and-saves.patch#L1074) | Changed | `Data::Standard`<br>`DataReadErrorCode MediaCueMessengerModifier::load(PlugIn &plugIn, const PlugInModifier &prefix, DataReader &reader)` |
| [plugin/standard_data.cpp:202](../../patches/engine/03-modifiers-and-saves.patch#L1139) | Changed | `Data::Standard`<br>`DataReadErrorCode SysInfoModifier::load(PlugIn &plugIn, const PlugInModifier &prefix, DataReader &reader)` |

[API index](../implementation-api.md) · [Events](lookup.md#events-and-numeric-attributes) · [Attributes](lookup.md#script-attributes) · [Hacks](../implementation-api.md#hacks) · [Quirks](../implementation-api.md#quirks)

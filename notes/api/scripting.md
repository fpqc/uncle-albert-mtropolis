# MiniScript and object access

[API index](../implementation-api.md) · [Events](lookup.md#events-and-numeric-attributes) · [Attributes](lookup.md#script-attributes) · [Hacks](../implementation-api.md#hacks) · [Quirks](../implementation-api.md#quirks)

Functions, arithmetic, comparisons, child lookup, world manager and geometry.

- [Named MiniScript functions](#named-miniscript-functions)
- [Windows 2.0 integer arithmetic](#windows-20-integer-arithmetic)
- [Reference comparison](#reference-comparison)
- [Indexed children](#indexed-children)
- [Behavior navigation](#behavior-navigation)
- [Names and display properties](#names-and-display-properties)
- [World manager operands](#world-manager-operands)
- [Rectangle values and spatial literals](#rectangle-values-and-spatial-literals)
- [World manager spatial queries](#world-manager-spatial-queries)
- [Vectors and point writes](#vectors-and-point-writes)
- [Point fields](#point-fields)

## Named MiniScript functions

Opcode 312 separates arguments. Opcode 1002 resolves a name and consumes counted arguments to return one value. StringLength counts bytes, DeleteString removes an inclusive position or range and FindStringRange returns one-based bounds or 0 to 0. See [examples](../king-of-dragon-pass.md). For [Maisy](../maisy.md#sets-and-lists), Word and Paragraph accept a one-based position or inclusive range then text. Negative positions count from the end. WordCount and ParagraphCount take the text alone. EqualStrings compares two strings with optional case sensitivity. Lowercase folds case. CharToAscii reads the first byte or zero. InsertString takes inserted text, destination text and a position before which to insert.

**Regression** - King of Dragon Pass. Backspace and type a new name, then click Play.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [miniscript.cpp:223](../../patches/engine/02-script-and-data.patch#L275) | Added | `class ArgumentSeparator : public MiniscriptInstruction` |
| [miniscript.cpp:226](../../patches/engine/02-script-and-data.patch#L278) | Added | `ArgumentSeparator`<br>`MiniscriptInstructionOutcome execute(MiniscriptThread *) const override` |
| [miniscript.cpp:250](../../patches/engine/02-script-and-data.patch#L302) | Added | `template<> bool MiniscriptInstructionLoader<NamedFunction>::loadInstruction(void *dest, uint32 instrFlags, Data::DataReader &reader, IMiniscriptInstructionParserFeedback &feedback)` |
| [miniscript.cpp:711](../../patches/engine/02-script-and-data.patch#L529) | Changed | `SIMiniscriptInstructionFactory *MiniscriptParser::resolveOpcode(uint16 opcode)` |
| [miniscript.cpp:540](../../patches/engine/02-script-and-data.patch#L356) | Added | `static bool readTextUnit(const Common::String &text, bool word, const DynamicValue *index, DynamicValue &result)` |
| [miniscript.cpp:240](../../patches/engine/02-script-and-data.patch#L292) | Added | `class NamedFunction : public MiniscriptInstruction` |
| [miniscript.cpp:242](../../patches/engine/02-script-and-data.patch#L294) | Added | `NamedFunction`<br>`NamedFunction(uint32 name, uint32 count)` |
| [miniscript.cpp:247](../../patches/engine/02-script-and-data.patch#L299) | Added | `NamedFunction`<br>`uint32 _count` |
| [miniscript.cpp:246](../../patches/engine/02-script-and-data.patch#L298) | Added | `NamedFunction`<br>`uint32 _name` |
| [miniscript.cpp:602](../../patches/engine/02-script-and-data.patch#L418) | Added | `MiniscriptInstructionOutcome NamedFunction::execute(MiniscriptThread *thread) const` |
| [miniscript.cpp:243](../../patches/engine/02-script-and-data.patch#L295) | Added | `NamedFunction`<br>`MiniscriptInstructionOutcome execute(MiniscriptThread *thread) const override` |

## Windows 2.0 integer arithmetic

For two integers in Windows 2.0, preserve the 32-bit result of addition, subtraction and multiplication. Integer division truncates toward zero and the integer remainder has the dividend's sign. Widen before signed division and use unsigned intermediates for wraparound. DivInt::roundsOperands requests floor(x + 0.5) on scalar operands before integer division. Reject invalid conversions and send a rounded zero divisor to the normal error path. Mixed or floating mod floors the floating quotient before subtracting the product. Ordinary division keeps a floating result.

**Regression** - [Div20 and the native arithmetic callback](../reading-set.md#floating-operands-in-div-and-mod) and [Ints20](../labels-and-numbers.md#integer-and-floating-results). Compare Maisy Train and Dragon Pass Food and Slaughter.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [miniscript.h:145](../../patches/engine/02-script-and-data.patch#L1027) | Added | `MiniscriptInstructions::BinaryArithInstruction`<br>`virtual bool roundsOperands() const` |
| [miniscript.h:180](../../patches/engine/02-script-and-data.patch#L1054) | Added | `MiniscriptInstructions::DivInt`<br>`bool roundsOperands() const override` |
| [miniscript.cpp:1110](../../patches/engine/02-script-and-data.patch#L726) | Changed | `MiniscriptInstructions`<br>`MiniscriptInstructionOutcome Modulo::arithExecute(MiniscriptThread *thread, double &result, double left, double right) const` |
| [miniscript.cpp:1039](../../patches/engine/02-script-and-data.patch#L671) | Added | `MiniscriptInstructions`<br>`bool Add::tryIntegerOp(int32 &result, int32 left, int32 right) const` |
| [miniscript.cpp:937](../../patches/engine/02-script-and-data.patch#L640) | Changed | `MiniscriptInstructions`<br>`MiniscriptInstructionOutcome BinaryArithInstruction::execute(MiniscriptThread *thread) const` |
| [miniscript.cpp:1087](../../patches/engine/02-script-and-data.patch#L701) | Added | `MiniscriptInstructions`<br>`bool DivInt::tryIntegerOp(int32 &result, int32 left, int32 right) const` |
| [miniscript.cpp:1103](../../patches/engine/02-script-and-data.patch#L715) | Added | `MiniscriptInstructions`<br>`bool Modulo::tryIntegerOp(int32 &result, int32 left, int32 right) const` |
| [miniscript.cpp:1059](../../patches/engine/02-script-and-data.patch#L691) | Added | `MiniscriptInstructions`<br>`bool Mul::tryIntegerOp(int32 &result, int32 left, int32 right) const` |
| [miniscript.cpp:1049](../../patches/engine/02-script-and-data.patch#L681) | Added | `MiniscriptInstructions`<br>`bool Sub::tryIntegerOp(int32 &result, int32 left, int32 right) const` |
| [miniscript.h:152](../../patches/engine/02-script-and-data.patch#L1034) | Added | `MiniscriptInstructions::Add`<br>`bool tryIntegerOp(int32 &result, int32 left, int32 right) const override` |
| [miniscript.h:146](../../patches/engine/02-script-and-data.patch#L1028) | Added | `MiniscriptInstructions::BinaryArithInstruction`<br>`virtual bool tryIntegerOp(int32 &result, int32 left, int32 right) const` |
| [miniscript.h:181](../../patches/engine/02-script-and-data.patch#L1055) | Added | `MiniscriptInstructions::DivInt`<br>`bool tryIntegerOp(int32 &result, int32 left, int32 right) const override` |
| [miniscript.h:187](../../patches/engine/02-script-and-data.patch#L1061) | Added | `MiniscriptInstructions::Modulo`<br>`bool tryIntegerOp(int32 &result, int32 left, int32 right) const override` |
| [miniscript.h:164](../../patches/engine/02-script-and-data.patch#L1046) | Added | `MiniscriptInstructions::Mul`<br>`bool tryIntegerOp(int32 &result, int32 left, int32 right) const override` |
| [miniscript.h:158](../../patches/engine/02-script-and-data.patch#L1040) | Added | `MiniscriptInstructions::Sub`<br>`bool tryIntegerOp(int32 &result, int32 left, int32 right) const override` |

## Reference comparison

Before unordered comparison, try reading object on each variable operand. Normalize an expired object to null on both sides of equality and inequality, including an explicit .object result. Preserve the typed object for assignment. Leave other operands alone. See [the drag regression](../generic-operations.md#empty-object-references).

**Regression** - Album tool selection. Compare two references to one owner, then clear one and compare with an empty reference.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [miniscript.cpp:1145](../../patches/engine/02-script-and-data.patch#L747) | Added | `MiniscriptInstructions`<br>`static void resolveComparisonOperand(MiniscriptThread *thread, DynamicValue &value)` |
| [miniscript.cpp:1160](../../patches/engine/02-script-and-data.patch#L769) | Changed | `MiniscriptInstructions`<br>`MiniscriptInstructionOutcome UnorderedCompareInstruction::execute(MiniscriptThread *thread) const` |

## Indexed children

Read childElem and childMod in separate one-based structural and modifier lists. The unindexed form selects the first. childIndex gives the sibling ordinal or zero when detached. Missing modifier slots yield null. Resolve a named list on a scene or behavior for indexed reads and writes. Compound variables expose childObjectCount and one-based childObject references. Writes preserve the child variable or object as the target of subsequent access. See [the level selector](../maisy.md#seven-doors-on-one-easel).

**Regression** - Maisy's Playhouse. See [the Windows startup trace](../maisy.md#the-front-door).

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [modifiers.cpp:3030](../../patches/engine/03-modifiers-and-saves.patch#L525) | Added | `Modifier *CompoundVariableModifier::findChildByIndex(const DynamicValue &index) const` |
| [modifiers.cpp:3040](../../patches/engine/03-modifiers-and-saves.patch#L536) | Changed | `bool CompoundVariableModifier::readAttributeIndexed(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib, const DynamicValue &index)` |
| [modifiers.cpp:3072](../../patches/engine/03-modifiers-and-saves.patch#L552) | Changed | `MiniscriptInstructionOutcome CompoundVariableModifier::writeRefAttributeIndexed(MiniscriptThread *thread, DynamicValueWriteProxy &writeProxy, const Common::String &attrib, const DynamicValue &index)` |
| [modifiers.h:1171](../../patches/engine/03-modifiers-and-saves.patch#L711) | Added | `CompoundVariableModifier`<br>`Modifier *findChildByIndex(const DynamicValue &index) const` |
| [runtime.cpp:3956](../../patches/engine/01-runtime.patch#L916) | Changed | `bool Structural::readAttributeIndexed(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib, const DynamicValue &index)` |
| [runtime.cpp:3007](../../patches/engine/01-runtime.patch#L462) | Changed | `bool RuntimeObject::readAttributeIndexed(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib, const DynamicValue &index)` |
| [runtime.cpp:3061](../../patches/engine/01-runtime.patch#L477) | Changed | `MiniscriptInstructionOutcome RuntimeObject::writeRefAttributeIndexed(MiniscriptThread *thread, DynamicValueWriteProxy &writeProxy, const Common::String &attrib, const DynamicValue &index)` |
| [runtime.cpp:2992](../../patches/engine/01-runtime.patch#L446) | Added | `static Modifier *findIndexedVariable(RuntimeObject *owner, const Common::String &attrib)` |
| [runtime.cpp:2970](../../patches/engine/01-runtime.patch#L424) | Added | `static bool readChildModifier(IModifierContainer *container, DynamicValue &result, const DynamicValue *index)` |

## Behavior navigation

Resolve behavior children by case-insensitive name. A child variable yields its own write proxy. Distinguish assigning parent from a chained parent write and address the structural owner through element. Compound variables expose their child message container.

**Regression** - Album tools. Set a behavior child, change its parent, then send a cascading message to the compound and count deliveries.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [runtime.cpp:11524](../../patches/engine/01-runtime.patch#L3124) | Changed | `bool Modifier::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |
| [runtime.cpp:11606](../../patches/engine/01-runtime.patch#L3172) | Changed | `MiniscriptInstructionOutcome Modifier::writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &writeProxy, const Common::String &attrib)` |
| [modifiers.h:1126](../../patches/engine/03-modifiers-and-saves.patch#L702) | Added | `CompoundVariableModifier`<br>`IModifierContainer *getMessagePropagationContainer() override` |

## Names and display properties

Revision 4 aliases inherit the template name so copied local references can bind. Element classid returns the player class string. In 2.0, a graphic without backing media reports a null asset. system.playerType identifies the player. Measure textheight at the field width using the drawing path without a target surface. Omit the empty line after a final carriage return.

**Regression** - Maisy's Playhouse. See [the Windows startup trace](../maisy.md#the-front-door).

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [elements.cpp:66](../../patches/engine/06-elements-and-rendering.patch#L22) | Changed | `bool GraphicElement::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |
| [elements.cpp:3049](../../patches/engine/06-elements-and-rendering.patch#L1509) | Added | `int TextLabelElement::layoutText(Graphics::ManagedSurface *surface)` |
| [elements.h:407](../../patches/engine/06-elements-and-rendering.patch#L2126) | Added | `TextLabelElement`<br>`int layoutText(Graphics::ManagedSurface *surface)` |
| [modifiers.cpp:671](../../patches/engine/03-modifiers-and-saves.patch#L219) | Changed | `bool AliasModifier::load(ModifierLoaderContext &context, const Data::AliasModifier &data)` |
| [modifiers.h:289](../../patches/engine/03-modifiers-and-saves.patch#L664) | Added | `AliasModifier`<br>`bool _inheritsTemplateName = false` |
| [modifiers.h:273](../../patches/engine/03-modifiers-and-saves.patch#L656) | Added | `AliasModifier`<br>`bool inheritsTemplateName() const` |
| [runtime.cpp:7384](../../patches/engine/01-runtime.patch#L1969) | Changed | `void Runtime::instantiateIfAlias(Common::SharedPtr<Modifier> &modifier, const Common::WeakPtr<RuntimeObject> &relinkParent)` |
| [runtime.cpp:3465](../../patches/engine/01-runtime.patch#L816) | Changed | `bool SystemInterface::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |

## World manager operands

Read opInt and opPoint from the world manager. Point assignments and coordinate writes use the standard proxy. In Windows projects, writes to opInt accept integers and truncate in-range floating values toward zero. Keep the previous value on failure. All three operands, including opRect, reset on project unload. On Windows wm.gameMode and system.gameMode share a false getter. In 1.x either Boolean write stops the script. In 2.0 the same write succeeds. See [the game mode controls](../labels-and-numbers.md#game-mode). A valid currentScene assignment samples the mode without clearing it. Mode 7 retains the caller on the scene stack. Values at most 3 and mode 7 request a return entry. Other values request neither flag. A missing parent fails scene validation. See [native calls and limits](../scene-operands.md).

**Regression** - Use [the isolated scene test](../../tools/check-scene-returns.py) and the [pending queue test](../../tools/check-pending-scene.py). Set a mode once, change scene twice and check the saved callers. Verify point coordinates independently. Other platforms retain their former integer writer and one-shot bit tests.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [runtime.cpp:3196](../../patches/engine/01-runtime.patch#L561) | Changed | `WorldManagerInterface::WorldManagerInterface()` |
| [runtime.cpp:3207](../../patches/engine/01-runtime.patch#L577) | Changed | `bool WorldManagerInterface::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |
| [runtime.cpp:3514](../../patches/engine/01-runtime.patch#L830) | Changed | `MiniscriptInstructionOutcome SystemInterface::writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &result, const Common::String &attrib)` |
| [runtime.cpp:3199](../../patches/engine/01-runtime.patch#L564) | Added | `void WorldManagerInterface::resetOperands()` |
| [runtime.cpp:3358](../../patches/engine/01-runtime.patch#L714) | Changed | `MiniscriptInstructionOutcome WorldManagerInterface::setCurrentScene(MiniscriptThread *thread, const DynamicValue &value)` |
| [runtime.cpp:3343](../../patches/engine/01-runtime.patch#L693) | Added | `MiniscriptInstructionOutcome WorldManagerInterface::setOpInt(MiniscriptThread *thread, const DynamicValue &value)` |
| [runtime.h:2207](../../patches/engine/01-runtime.patch#L3555) | Added | `WorldManagerInterface`<br>`Common::Point _opPoint` |
| [runtime.h:2185](../../patches/engine/01-runtime.patch#L3533) | Added | `WorldManagerInterface`<br>`void resetOperands()` |
| [runtime.h:2197](../../patches/engine/01-runtime.patch#L3545) | Added | `WorldManagerInterface`<br>`MiniscriptInstructionOutcome setOpInt(MiniscriptThread *thread, const DynamicValue &value)` |

## Rectangle values and spatial literals

Decode internal tag 0x13 as four signed 16-bit coordinates. For local variables see [binding copied locals](messages.md#binding-copied-locals). PushValue accepts points (0x10) and rectangles (0x13) via the existing platform readers. Retain inverted corners. DynamicValue appends a distinct rectangle kind with value equality, copying, destruction and homogeneous list storage. This is an in-memory kind, with no new saved-list tag. See [native conversion and limits](../player-controls.md#spatial-queries).

**Regression** - Run a two-instruction script with a negative top and left. Read back the cached operand and copy it through a list. No direct game use found in the eight-project scan.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [data.h:432](../../patches/engine/02-script-and-data.patch#L195) | Added | `Data::InternalTypeTaggedValue::TypeCode`<br>`kRect = 0x13` |
| [data.h:457](../../patches/engine/02-script-and-data.patch#L211) | Added | `Data::InternalTypeTaggedValue::ValueUnion`<br>`Rect asRect` |
| [miniscript.cpp:298](../../patches/engine/02-script-and-data.patch#L332) | Changed | `template<> bool MiniscriptInstructionLoader<MiniscriptInstructions::PushValue>::loadInstruction(void *dest, uint32 instrFlags, Data::DataReader &instrDataReader, IMiniscriptInstructionParserFeedback &feedback)` |
| [miniscript.cpp:2078](../../patches/engine/02-script-and-data.patch#L881) | Changed | `MiniscriptInstructions`<br>`PushValue::PushValue(DataType dataType, const void *value, bool isLValue)` |
| [miniscript.cpp:2177](../../patches/engine/02-script-and-data.patch#L894) | Changed | `MiniscriptInstructions`<br>`MiniscriptInstructionOutcome PushValue::execute(MiniscriptThread *thread) const` |
| [miniscript.h:346](../../patches/engine/02-script-and-data.patch#L1080) | Added | `MiniscriptInstructions::PushValue::DataType`<br>`kDataTypePoint` |
| [miniscript.h:347](../../patches/engine/02-script-and-data.patch#L1081) | Added | `MiniscriptInstructions::PushValue::DataType`<br>`kDataTypeRect` |
| [miniscript.h:372](../../patches/engine/02-script-and-data.patch#L1089) | Added | `MiniscriptInstructions::PushValue::ValueUnion`<br>`Common::Point point` |
| [miniscript.h:373](../../patches/engine/02-script-and-data.patch#L1090) | Added | `MiniscriptInstructions::PushValue::ValueUnion`<br>`Common::Rect rect` |
| [runtime.cpp:1133](../../patches/engine/01-runtime.patch#L161) | Changed | `bool DynamicList::createContainerAndSetType(DynamicValueTypes::DynamicValueType type)` |
| [runtime.cpp:664](../../patches/engine/01-runtime.patch#L125) | Added | `void DynamicListDefaultSetter::defaultSet(Common::Rect &value)` |
| [runtime.cpp:798](../../patches/engine/01-runtime.patch#L152) | Added | `void DynamicListValueExporter::exportValue(DynamicValue &dynValue, const Common::Rect &value)` |
| [runtime.cpp:722](../../patches/engine/01-runtime.patch#L136) | Added | `bool DynamicListValueImporter::importValue(const DynamicValue &dynValue, const Common::Rect *&outPtr)` |
| [runtime.cpp:1781](../../patches/engine/01-runtime.patch#L249) | Changed | `void DynamicValue::clear()` |
| [runtime.cpp:1462](../../patches/engine/01-runtime.patch#L211) | Added | `const Common::Rect &DynamicValue::getRect() const` |
| [runtime.cpp:1739](../../patches/engine/01-runtime.patch#L240) | Changed | `bool DynamicValue::operator==(const DynamicValue &other) const` |
| [runtime.cpp:1920](../../patches/engine/01-runtime.patch#L259) | Changed | `void DynamicValue::setFromOther(const DynamicValue &other)` |
| [runtime.cpp:1542](../../patches/engine/01-runtime.patch#L226) | Added | `void DynamicValue::setRect(const Common::Rect &value)` |
| [runtime.h:594](../../patches/engine/01-runtime.patch#L3288) | Added | `DynamicListDefaultSetter`<br>`static void defaultSet(Common::Rect &value)` |
| [runtime.h:631](../../patches/engine/01-runtime.patch#L3304) | Added | `DynamicListValueExporter`<br>`static void exportValue(DynamicValue &dynValue, const Common::Rect &value)` |
| [runtime.h:616](../../patches/engine/01-runtime.patch#L3296) | Added | `DynamicListValueImporter`<br>`static bool importValue(const DynamicValue &dynValue, const Common::Rect *&outPtr)` |
| [runtime.h:901](../../patches/engine/01-runtime.patch#L3328) | Added | `DynamicValue::ValueUnion`<br>`Common::Rect asRect` |
| [runtime.h:848](../../patches/engine/01-runtime.patch#L3312) | Added | `DynamicValue`<br>`const Common::Rect &getRect() const` |
| [runtime.h:864](../../patches/engine/01-runtime.patch#L3320) | Added | `DynamicValue`<br>`void setRect(const Common::Rect &value)` |
| [runtime.h:192](../../patches/engine/01-runtime.patch#L3237) | Added | `DynamicValueTypes`<br>`enum DynamicValueType { kInvalid = 0, kNull = 1, kInteger = 2, kFloat = 3, kPoint = 4, kIntegerRange = 5, kBoolean = 6, kVector = 7, kLabel = 8, kEvent = 9, kString = 12, kList = 13, kObject = 14, kWriteProxy = 15, kUnspecified = 16, kRect = 17, }` |

## World manager spatial queries

wm.opRect accepts a rectangle. wm.elementAtPoint and wm.elementInRect read stored operands. A matching index replaces the operand before the search. Other types leave it intact. Search visible elements from front to back, direct bucket first. A point needs a nonzero visual layer, drawable area and mask hit in parent coordinates. A rectangle needs strict overlap in project coordinates, including layer zero. A miss returns an empty object reference.

**Regression** - Run [the isolated controls](../../tools/check-player-controls.py) on the patched tree. Check a hidden capture, a transparent pixel, a translated parent, a layer-zero element, a touching edge and an inverted query.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [render.cpp:311](../../patches/engine/06-elements-and-rendering.patch#L2224) | Added | `Render`<br>`static void collectRenderItems(Runtime *runtime, Common::Array<RenderItem> &normalBucket, Common::Array<RenderItem> &directBucket)` |
| [render.cpp:352](../../patches/engine/06-elements-and-rendering.patch#L2266) | Added | `Render`<br>`VisualElement *findElement(Runtime *runtime, const Common::Point *point, const Common::Rect *rect)` |
| [render.cpp:325](../../patches/engine/06-elements-and-rendering.patch#L2239) | Added | `Render`<br>`static VisualElement *findInBucket(const Common::Array<RenderItem> &bucket, const Common::Point *point, const Common::Rect *rect)` |
| [render.h:147](../../patches/engine/06-elements-and-rendering.patch#L2427) | Added | `Render`<br>`VisualElement *findElement(Runtime *runtime, const Common::Point *point, const Common::Rect *rect)` |
| [runtime.cpp:3254](../../patches/engine/01-runtime.patch#L608) | Added | `bool WorldManagerInterface::readAttributeIndexed(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib, const DynamicValue &index)` |
| [runtime.cpp:3336](../../patches/engine/01-runtime.patch#L686) | Added | `MiniscriptInstructionOutcome WorldManagerInterface::setOpRect(MiniscriptThread *thread, const DynamicValue &value)` |
| [runtime.h:2208](../../patches/engine/01-runtime.patch#L3556) | Added | `WorldManagerInterface`<br>`Common::Rect _opRect` |
| [runtime.h:2192](../../patches/engine/01-runtime.patch#L3540) | Added | `WorldManagerInterface`<br>`bool readAttributeIndexed(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib, const DynamicValue &index) override` |
| [runtime.h:2196](../../patches/engine/01-runtime.patch#L3544) | Added | `WorldManagerInterface`<br>`MiniscriptInstructionOutcome setOpRect(MiniscriptThread *thread, const DynamicValue &value)` |

## Vectors and point writes

Read internal tag 0x16 as an XPFloat vector. Convert stored radians to degrees. VectorCreate consumes numeric angle then magnitude and replaces two stack slots with a vector. Reject underflow and non-numbers. Use dereferenced points and delegate unknown attributes to the variable base instead of recursing.

**Regression** - Albert motion scripts. Compare a right angle constant with VectorCreate(90, 2), reject a string and write a point via another variable.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [runtime.cpp:1328](../../patches/engine/01-runtime.patch#L184) | Changed | `bool DynamicValue::loadConstant(const Data::InternalTypeTaggedValue &data, const Common::String &varString)` |
| [runtime.cpp:2201](../../patches/engine/01-runtime.patch#L270) | Changed | `MiniscriptInstructionOutcome DynamicValueWritePointHelper::write(MiniscriptThread *thread, const DynamicValue &value, void *objectRef, uintptr ptrOrOffset)` |
| [data.cpp:429](../../patches/engine/02-script-and-data.patch#L7) | Changed | `Data`<br>`bool InternalTypeTaggedValue::load(DataReader &reader)` |
| [data.h:434](../../patches/engine/02-script-and-data.patch#L197) | Added | `Data::InternalTypeTaggedValue::TypeCode`<br>`kVector = 0x16` |
| [data.h:451](../../patches/engine/02-script-and-data.patch#L205) | Added | `Data::InternalTypeTaggedValue::ValueUnion`<br>`XPFloatVector asVector` |
| [miniscript.cpp:1761](../../patches/engine/02-script-and-data.patch#L789) | Added | `MiniscriptInstructions`<br>`MiniscriptInstructionOutcome VectorCreate::execute(MiniscriptThread *thread) const` |
| [miniscript.h:312](../../patches/engine/02-script-and-data.patch#L1070) | Changed | `MiniscriptInstructions`<br>`class VectorCreate : public MiniscriptInstruction`<br>Previously `class VectorCreate : public UnimplementedInstruction` |
| [miniscript.h:314](../../patches/engine/02-script-and-data.patch#L1072) | Added | `MiniscriptInstructions::VectorCreate`<br>`MiniscriptInstructionOutcome execute(MiniscriptThread *thread) const override` |
| [modifiers.cpp:3539](../../patches/engine/03-modifiers-and-saves.patch#L586) | Changed | `MiniscriptInstructionOutcome VectorVariableModifier::writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &result, const Common::String &attrib)` |

## Point fields

Read a point or a point variable with x or h for horizontal and y or v for vertical. Compare each single letter case-insensitively. Select the same signed coordinate proxy on point variables and list elements. Position, global position, center and size still run the existing element setters. See [the player and tests](../script-warnings.md#point-fields). The Album hook handles one malformed restore program before normal variable fallback.

**Regression** - Read (-21,14) through all eight spellings, write each field to 63 and preserve its neighbor. Reject blank and horizontal outside the Album repair. Check both Factory directions after cold restore.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [hacks.h:60](../../patches/engine/07-game-quirks.patch#L246) | Added | `GameQuirks`<br>`bool (*restoreMissingPointX)(MiniscriptThread *) = nullptr` |
| [modifiers.cpp:3638](../../patches/engine/03-modifiers-and-saves.patch#L595) | Changed | `bool PointVariableModifier::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |
| [modifiers.cpp:3653](../../patches/engine/03-modifiers-and-saves.patch#L618) | Changed | `MiniscriptInstructionOutcome PointVariableModifier::writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &writeProxy, const Common::String &attrib)` |
| [runtime.cpp:2214](../../patches/engine/01-runtime.patch#L293) | Changed | `MiniscriptInstructionOutcome DynamicValueWritePointHelper::refAttrib(MiniscriptThread *thread, DynamicValueWriteProxy &proxy, void *objectRef, uintptr ptrOrOffset, const Common::String &attrib)` |
| [runtime.cpp:11160](../../patches/engine/01-runtime.patch#L3086) | Changed | `MiniscriptInstructionOutcome VisualElement::scriptWriteRefCenterPositionAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &writeProxy, const Common::String &attrib)` |
| [runtime.cpp:11148](../../patches/engine/01-runtime.patch#L3073) | Changed | `MiniscriptInstructionOutcome VisualElement::scriptWriteRefPositionAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &writeProxy, const Common::String &attrib)` |
| [runtime.cpp:11172](../../patches/engine/01-runtime.patch#L3099) | Changed | `MiniscriptInstructionOutcome VisualElement::scriptWriteRefSizeAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &writeProxy, const Common::String &attrib)` |
| [runtime.cpp:554](../../patches/engine/01-runtime.patch#L112) | Changed | `MiniscriptInstructionOutcome pointWriteRefAttrib(Common::Point &point, MiniscriptThread *thread, DynamicValueWriteProxy &proxy, const Common::String &attrib)` |
| [runtime.h:330](../../patches/engine/01-runtime.patch#L3254) | Added | `inline bool isPointXAttribute(const Common::String &name)` |
| [runtime.h:334](../../patches/engine/01-runtime.patch#L3258) | Added | `inline bool isPointYAttribute(const Common::String &name)` |

[API index](../implementation-api.md) · [Events](lookup.md#events-and-numeric-attributes) · [Attributes](lookup.md#script-attributes) · [Hacks](../implementation-api.md#hacks) · [Quirks](../implementation-api.md#quirks)

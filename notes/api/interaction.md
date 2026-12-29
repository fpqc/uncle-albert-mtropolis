# Input, motion and text

[API index](../implementation-api.md) · [Events](lookup.md#events-and-numeric-attributes) · [Attributes](lookup.md#script-attributes) · [Hacks](../implementation-api.md#hacks) · [Quirks](../implementation-api.md#quirks)

Mouse routing, cursors, collisions, focus, text editing and fonts.

- [Visibility and mouse routing](#visibility-and-mouse-routing)
- [World manager and cursor](#world-manager-and-cursor)
- [Cursor hit testing and visual state](#cursor-hit-testing-and-visual-state)
- [Geometry and dragging](#geometry-and-dragging)
- [Contacts and boundaries](#contacts-and-boundaries)
- [Motion and path endpoints](#motion-and-path-endpoints)
- [Text focus and editing](#text-focus-and-editing)
- [Keyboard control characters](#keyboard-control-characters)
- [Text replacement and append](#text-replacement-and-append)
- [Calculated labels and fonts](#calculated-labels-and-fonts)
- [Named font fallback](#named-font-fallback)
- [Journal line access](#journal-line-access)

## Visibility and mouse routing

Skip vacant scene slots for mouse state and motion. Runtime::applyDefaultVisibility marks its transition sends in MessageProperties. The flag defaults to false for existing callers. A transition Hide still changes current visibility and sends notifications, preserving the default for re-entry. An explicit Hide command clears default visibility even when already hidden. This preserves key selection and notebook warning hides across the initial visibility pass. Explicit Show remains available. Ignore duplicate Show or Hide commands and run scripted visible changes through the visibility task. Windows visuals receiving command 219 through the shared coroutine mark their drawing dirty without changing visibility. Text labels still handle calculated fields directly. See [the image test](../timer-poll.md#updating-a-picture).

**Regression** - Check World Broke’s two Lugnuts images and the name-entry label. Return to Album Space Base via Workshop. Require a second Show on 1a2cb5 and check the telescope. World Broke PD03EE keys and all three Albert notebooks. Toggle twice, click the visible target and ensure the hidden alternate stays hidden. Store a new print with another on the page, retrieve it and check both captions.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [runtime.cpp:3139](../../patches/engine/01-runtime.patch#L501) | Changed | `MessageProperties::MessageProperties(const Event &evt, const DynamicValue &value, const Common::WeakPtr<RuntimeObject> &source, bool isDefaultVisibility)`<br>Previously `MessageProperties::MessageProperties(const Event &evt, const DynamicValue &value, const Common::WeakPtr<RuntimeObject> &source)` |
| [runtime.cpp:7226](../../patches/engine/01-runtime.patch#L1789) | Changed | `VThreadState Runtime::applyDefaultVisibility(const ApplyDefaultVisibilityTaskData &data)` |
| [runtime.h:2148](../../patches/engine/01-runtime.patch#L3313) | Changed | `MessageProperties`<br>`MessageProperties(const Event &evt, const DynamicValue &value, const Common::WeakPtr<RuntimeObject> &source, bool isDefaultVisibility = false)`<br>Previously `MessageProperties(const Event &evt, const DynamicValue &value, const Common::WeakPtr<RuntimeObject> &source)` |
| [runtime.h:2162](../../patches/engine/01-runtime.patch#L3329) | Added | `MessageProperties`<br>`bool _isDefaultVisibility` |
| [runtime.h:2155](../../patches/engine/01-runtime.patch#L3322) | Added | `MessageProperties`<br>`bool isDefaultVisibility() const` |
| [runtime.cpp:7031](../../patches/engine/01-runtime.patch#L1767) | Changed | `VThreadState Runtime::updateMouseStateTask(const UpdateMouseStateTaskData &data)` |
| [runtime.cpp:7105](../../patches/engine/01-runtime.patch#L1778) | Changed | `VThreadState Runtime::updateMousePositionTask(const UpdateMousePositionTaskData &data)` |
| [runtime.cpp:10258](../../patches/engine/01-runtime.patch#L2601) | Changed | `CORO_BEGIN_DEFINITION(VisualElement::VisualElementConsumeCommandCoroutine)` |
| [runtime.cpp:10807](../../patches/engine/01-runtime.patch#L2811) | Changed | `MiniscriptInstructionOutcome VisualElement::scriptSetVisibility(MiniscriptThread *thread, const DynamicValue &result)` |

## World manager and cursor

Accept Boolean autosharedscene, point cursorhotspot and cursor or cursorelement writes. Subtract the hotspot from the cached pointer position. Log missing cursor graphics. The Windows setter in [1.x](../owner-and-cursor.md#cursor-element) and [2.0](../maisy.md#who-catches-the-click) releases the tracked element on failed conversion, empty references and unsuitable targets. A visual element still attaches. Other platforms still require null to clear.

**Regression** - World Broke cursor release and Album tools. Set a nonzero hotspot and verify the tip stays under the mouse through a scene change.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [runtime.cpp:3272](../../patches/engine/01-runtime.patch#L625) | Changed | `MiniscriptInstructionOutcome WorldManagerInterface::writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &result, const Common::String &attrib)` |
| [runtime.cpp:3410](../../patches/engine/01-runtime.patch#L735) | Added | `MiniscriptInstructionOutcome WorldManagerInterface::setAutoSharedScene(MiniscriptThread *thread, const DynamicValue &value)` |
| [runtime.cpp:3440](../../patches/engine/01-runtime.patch#L768) | Changed | `MiniscriptInstructionOutcome WorldManagerInterface::setCursor(MiniscriptThread *thread, const DynamicValue &value)` |
| [runtime.cpp:7249](../../patches/engine/01-runtime.patch#L1797) | Changed | `void Runtime::updateMainWindowCursor()` |
| [runtime.cpp:7720](../../patches/engine/01-runtime.patch#L1914) | Changed | `void Runtime::updateCursorElementPosition()` |
| [runtime.h:1706](../../patches/engine/01-runtime.patch#L3270) | Added | `Runtime`<br>`void setAutoSharedScene(bool enabled)` |
| [runtime.h:2190](../../patches/engine/01-runtime.patch#L3349) | Added | `WorldManagerInterface`<br>`const Common::Point &getCursorHotspot() const` |
| [runtime.h:2202](../../patches/engine/01-runtime.patch#L3361) | Added | `WorldManagerInterface`<br>`MiniscriptInstructionOutcome setAutoSharedScene(MiniscriptThread *thread, const DynamicValue &value)` |
| [runtime.h:2207](../../patches/engine/01-runtime.patch#L3366) | Added | `WorldManagerInterface`<br>`Common::Point _cursorHotspot` |

## Cursor hit testing and visual state

Pass the active cursor visual through the click and hover walks. Exclude that visual from selection but keep testing its children. globalOffset uses the globalPosition point accessors. Store and read redraw as a Boolean. The compositor still redraws the frame.

**Regression** - Maisy's Playhouse. Try [dropping a piece on and off target](../maisy.md#who-catches-the-click).

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [runtime.cpp:6487](../../patches/engine/01-runtime.patch#L1718) | Changed | `void Runtime::recursiveFindMouseCollision(Structural *&bestResult, int32 &bestLayer, int32 &bestStackHeight, bool &bestDirect, Structural *candidate, int32 stackHeight, int32 relativeX, int32 relativeY, MouseInteractivityTestType testType, const VisualElement *cursor)`<br>Previously `void Runtime::recursiveFindMouseCollision(Structural *&bestResult, int32 &bestLayer, int32 &bestStackHeight, bool &bestDirect, Structural *candidate, int32 stackHeight, int32 relativeX, int32 relativeY, MouseInteractivityTestType testType)` |
| [runtime.h:1895](../../patches/engine/01-runtime.patch#L3287) | Changed | `Runtime`<br>`static void recursiveFindMouseCollision(Structural *&bestResult, int32 &bestLayer, int32 &bestStackHeight, bool &bestDirect, Structural *candidate, int32 stackHeight, int32 relativeX, int32 relativeY, MouseInteractivityTestType testType, const VisualElement *cursor)`<br>Previously `static void recursiveFindMouseCollision(Structural *&bestResult, int32 &bestLayer, int32 &bestStackHeight, bool &bestDirect, Structural *candidate, int32 stackHeight, int32 relativeX, int32 relativeY, MouseInteractivityTestType testType)` |
| [runtime.h:3091](../../patches/engine/01-runtime.patch#L3579) | Added | `VisualElement`<br>`bool _redraw = true` |

## Geometry and dragging

Set globalposition from a point by subtracting the parent origin. Component writes preserve the other axis. Route drag targets through position hooks and translation. Clamp negative width and height to zero.

**Regression** - Album Factory gauge and Island props. Drag under a translated parent, write globalposition.x, then deliver the last parcel without invalid bounds.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [runtime.cpp:10538](../../patches/engine/01-runtime.patch#L2707) | Changed | `MiniscriptInstructionOutcome VisualElement::writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &writeProxy, const Common::String &attrib)` |
| [runtime.cpp:10634](../../patches/engine/01-runtime.patch#L2738) | Changed | `void VisualElement::handleDragMotion(Runtime *runtime, const Common::Point &initialPoint, const Common::Point &targetPointRef)` |
| [runtime.cpp:10853](../../patches/engine/01-runtime.patch#L2835) | Added | `MiniscriptInstructionOutcome VisualElement::scriptSetGlobalPosition(MiniscriptThread *thread, const DynamicValue &value)` |
| [runtime.cpp:10862](../../patches/engine/01-runtime.patch#L2844) | Added | `MiniscriptInstructionOutcome VisualElement::scriptSetGlobalPositionX(MiniscriptThread *thread, const DynamicValue &value)` |
| [runtime.cpp:10872](../../patches/engine/01-runtime.patch#L2854) | Added | `MiniscriptInstructionOutcome VisualElement::scriptSetGlobalPositionY(MiniscriptThread *thread, const DynamicValue &value)` |
| [runtime.cpp:11000](../../patches/engine/01-runtime.patch#L2869) | Changed | `MiniscriptInstructionOutcome VisualElement::scriptSetWidth(MiniscriptThread *thread, const DynamicValue &value)` |
| [runtime.cpp:11015](../../patches/engine/01-runtime.patch#L2877) | Changed | `MiniscriptInstructionOutcome VisualElement::scriptSetHeight(MiniscriptThread *thread, const DynamicValue &value)` |
| [runtime.cpp:11054](../../patches/engine/01-runtime.patch#L2887) | Added | `MiniscriptInstructionOutcome VisualElement::scriptWriteRefGlobalPositionAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &writeProxy, const Common::String &attrib)` |
| [runtime.h:3031](../../patches/engine/01-runtime.patch#L3550) | Added | `VisualElement`<br>`MiniscriptInstructionOutcome scriptSetGlobalPosition(MiniscriptThread *thread, const DynamicValue &value)` |
| [runtime.h:3033](../../patches/engine/01-runtime.patch#L3552) | Added | `VisualElement`<br>`MiniscriptInstructionOutcome scriptSetGlobalPositionX(MiniscriptThread *thread, const DynamicValue &dest)` |
| [runtime.h:3035](../../patches/engine/01-runtime.patch#L3554) | Added | `VisualElement`<br>`MiniscriptInstructionOutcome scriptSetGlobalPositionY(MiniscriptThread *thread, const DynamicValue &dest)` |
| [runtime.h:3052](../../patches/engine/01-runtime.patch#L3571) | Added | `VisualElement`<br>`MiniscriptInstructionOutcome scriptWriteRefGlobalPositionAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &writeProxy, const Common::String &attrib)` |

## Contacts and boundaries

After the bounds test reject pairs of polygons separated along an edge normal of either outline. This is exact for convex shapes and conservative for concave ones. Skip null scenes, maintain the old collision list, and include an exact edge for complete departure. Boundary bit 0x0080 selects newly detected edges. When clear, allow repeated reports. Clear history in clones. Suppress same-target recursive first contact at one play time, except explicit enable-equals-disable queries.

**Regression** - Voyage toucan, Nile and Album moving targets. Check one departure starts one timeout. Rearm while touching, try two targets in a tick and leave then re-enter. Compare the MTI one-shot case. In the [Darkroom](../find-the-word.md#darkroom-trays), check idle and occupied trays.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [runtime.cpp:7537](../../patches/engine/01-runtime.patch#L1840) | Added | `static bool hasSeparatingEdge(const Common::Array<Common::Point> &a, const Common::Rect &aRect, const Common::Array<Common::Point> &b, const Common::Rect &bRect)` |
| [runtime.cpp:7569](../../patches/engine/01-runtime.patch#L1879) | Changed | `void Runtime::checkCollisions(ICollider *optRestrictToCollider)` |
| [runtime.cpp:7802](../../patches/engine/01-runtime.patch#L1942) | Changed | `void Runtime::checkBoundaries()` |
| [modifiers.cpp:2169](../../patches/engine/03-modifiers-and-saves.patch#L441) | Changed | `bool BoundaryDetectionMessengerModifier::load(ModifierLoaderContext &context, const Data::BoundaryDetectionMessengerModifier &data)` |
| [data.h:1546](../../patches/engine/02-script-and-data.patch#L230) | Changed | `Data::BoundaryDetectionMessengerModifier`<br>`enum Flags { kDetectTopEdge = 0x1000, kDetectBottomEdge = 0x0800, kDetectLeftEdge = 0x0400, kDetectRightEdge = 0x0200, kDetectExiting = 0x0100, kOnFirstDetection = 0x0080, }`<br>Previously `enum Flags { kDetectTopEdge = 0x1000, kDetectBottomEdge = 0x0800, kDetectLeftEdge = 0x0400, kDetectRightEdge = 0x0200, kDetectExiting = 0x0100, kWhileDetected = 0x0080, }` |
| [modifiers.cpp:2357](../../patches/engine/03-modifiers-and-saves.patch#L449) | Changed | `Common::SharedPtr<Modifier> CollisionDetectionMessengerModifier::shallowClone() const` |
| [modifiers.cpp:2376](../../patches/engine/03-modifiers-and-saves.patch#L457) | Changed | `void CollisionDetectionMessengerModifier::triggerCollision(Runtime *runtime, Structural *collidingElement, bool wasInContact, bool isInContact, bool &shouldStop)` |
| [modifiers.h:876](../../patches/engine/03-modifiers-and-saves.patch#L693) | Added | `CollisionDetectionMessengerModifier`<br>`uint64 _contactTime = 0` |
| [modifiers.h:877](../../patches/engine/03-modifiers-and-saves.patch#L694) | Added | `CollisionDetectionMessengerModifier`<br>`Common::Array<Common::WeakPtr<Structural> > _firstContacts` |

## Motion and path endpoints

Reject a path index equal to point count. Save the layout during linking. Compute an offscreen endpoint for the direction. Interpolate translation from elapsed time using the stored delay divided by 4800 for milliseconds per step. Zero delay jumps to the last step. Send start and end notifications through runtime dispatch. The existing disable path cancels scheduled work.

**Regression** - Albert moving props. Run in both directions under an offset parent. Disable halfway and check no late completion. Exercise a final path point.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [modifiers.cpp:1147](../../patches/engine/03-modifiers-and-saves.patch#L228) | Changed | `VThreadState PathMotionModifier::advanceFrameTask(const AdvanceFrameTaskData &taskData)` |
| [modifiers.cpp:1290](../../patches/engine/03-modifiers-and-saves.patch#L236) | Changed | `VThreadState SimpleMotionModifier::consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| [modifiers.cpp:1320](../../patches/engine/03-modifiers-and-saves.patch#L248) | Added | `void SimpleMotionModifier::linkInternalReferences(ObjectLinkingScope *scope)` |
| [modifiers.cpp:1328](../../patches/engine/03-modifiers-and-saves.patch#L256) | Added | `void SimpleMotionModifier::notifyMotion(Runtime *runtime, uint32 event)` |
| [modifiers.cpp:1334](../../patches/engine/03-modifiers-and-saves.patch#L262) | Added | `void SimpleMotionModifier::startSlide(Runtime *runtime)` |
| [modifiers.cpp:1361](../../patches/engine/03-modifiers-and-saves.patch#L289) | Added | `void SimpleMotionModifier::advanceSlide(Runtime *runtime)` |
| [modifiers.h:515](../../patches/engine/03-modifiers-and-saves.patch#L672) | Added | `SimpleMotionModifier`<br>`void linkInternalReferences(ObjectLinkingScope *scope) override` |
| [modifiers.h:516](../../patches/engine/03-modifiers-and-saves.patch#L673) | Added | `SimpleMotionModifier`<br>`void startSlide(Runtime *runtime)` |
| [modifiers.h:517](../../patches/engine/03-modifiers-and-saves.patch#L674) | Added | `SimpleMotionModifier`<br>`void advanceSlide(Runtime *runtime)` |
| [modifiers.h:518](../../patches/engine/03-modifiers-and-saves.patch#L675) | Added | `SimpleMotionModifier`<br>`void notifyMotion(Runtime *runtime, uint32 event)` |
| [modifiers.h:519](../../patches/engine/03-modifiers-and-saves.patch#L676) | Added | `SimpleMotionModifier`<br>`Common::Point _layout, _from, _to` |

## Text focus and editing

Subscribe the label to keyboard events on Enable Edit. Select arms replacement and Deselect cancels replacement. Handle printable ASCII and Backspace on keydown. Disable and deactivation release the listener. Only active text subscribers report text input. While editing, the translated character belongs to the editor. A Return key reaches the project keyboard messengers once. Direct text and line writes invalidate calculated display. On Windows 2.0, text uses the same scalar conversion as named animation ranges. See [the numeric controls](../labels-and-numbers.md).

**Regression** - Album first notebook and World Broke terminal. Type a, b, Backspace, c and expect ac. Disable editing and confirm subsequent keystrokes do nothing.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [elements.cpp:2797](../../patches/engine/06-elements-and-rendering.patch#L1330) | Changed | `TextLabelElement::TextLabelElement(const TextLabelElement &other)` |
| [elements.cpp:2808](../../patches/engine/06-elements-and-rendering.patch#L1338) | Changed | `TextLabelElement::~TextLabelElement()` |
| [elements.cpp:2914](../../patches/engine/06-elements-and-rendering.patch#L1391) | Changed | `void TextLabelElement::activate()` |
| [elements.cpp:2993](../../patches/engine/06-elements-and-rendering.patch#L1453) | Added | `VThreadState TextLabelElement::asyncConsumeCommand(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| [runtime.h:2475](../../patches/engine/01-runtime.patch#L3385) | Added | `IKeyboardEventReceiver`<br>`virtual bool isTextInput() const` |
| [runtime.h:2484](../../patches/engine/01-runtime.patch#L3394) | Added | `KeyboardEventSignaller`<br>`bool hasTextInput() const` |
| [runtime.cpp:8413](../../patches/engine/01-runtime.patch#L2036) | Added | `bool KeyboardEventSignaller::hasTextInput() const` |
| [runtime.h:2585](../../patches/engine/01-runtime.patch#L3432) | Added | `Project`<br>`bool hasTextInput() const` |
| [elements.h:361](../../patches/engine/06-elements-and-rendering.patch#L2096) | Added | `TextLabelElement`<br>`bool isTextInput() const override` |
| [elements.cpp:3020](../../patches/engine/06-elements-and-rendering.patch#L1480) | Added | `void TextLabelElement::onKeyboardEvent(Runtime *runtime, const KeyboardInputEvent &event)` |
| [elements.cpp:3041](../../patches/engine/06-elements-and-rendering.patch#L1502) | Changed | `void TextLabelElement::deactivate()` |
| [elements.cpp:3360](../../patches/engine/06-elements-and-rendering.patch#L1892) | Changed | `MiniscriptInstructionOutcome TextLabelElement::scriptSetLine(MiniscriptThread *thread, size_t lineIndex, const DynamicValue &value)` |
| [elements.h:355](../../patches/engine/06-elements-and-rendering.patch#L2090) | Changed | `class TextLabelElement : public VisualElement, public IKeyboardEventReceiver`<br>Previously `class TextLabelElement : public VisualElement` |
| [elements.h:360](../../patches/engine/06-elements-and-rendering.patch#L2095) | Added | `TextLabelElement`<br>`VThreadState asyncConsumeCommand(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg) override` |
| [elements.h:362](../../patches/engine/06-elements-and-rendering.patch#L2097) | Added | `TextLabelElement`<br>`void onKeyboardEvent(Runtime *runtime, const KeyboardInputEvent &evt) override` |
| [elements.h:413](../../patches/engine/06-elements-and-rendering.patch#L2117) | Added | `TextLabelElement`<br>`Common::SharedPtr<KeyboardEventSignaller> _editSignaller` |
| [elements.h:414](../../patches/engine/06-elements-and-rendering.patch#L2118) | Added | `TextLabelElement`<br>`bool _replaceOnType = false` |

## Keyboard control characters

Encode printable keys as Windows-1252 in Windows projects and Mac Roman otherwise. Supply Backspace, Return and Escape as bytes 8, 13 and 27, and Windows keypad Enter as 3. On Windows runtime 1.1.2, queue a [second keyboard messenger traversal](../keyboard-dispatch.md) for Backspace, Return and keypad Enter down or repeat without Ctrl or Alt when no text editor owns input. Each pass discovers listeners anew. Runtime::runFrame forwards only the physical event to raw subscribers. Key up stays single.

**Regression** - Fairy Tale journal. Type abc, Backspace, d, Return, ef. Check abd and ef on separate lines after reopening. On Maisy 2.0 require one Return at 3069. Check raw editable fields delete once.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [runtime.cpp:137](../../patches/engine/01-runtime.patch#L21) | Changed | `void MainWindow::onKeyboardEvent(const Common::EventType evtType, bool repeat, const Common::KeyState &keyEvt)` |
| [runtime.h:1520](../../patches/engine/01-runtime.patch#L3246) | Added | `enum OSEventType { kOSEventTypeMouseDown, kOSEventTypeMouseUp, kOSEventTypeMouseMove, kOSEventTypeKeyboard, kOSEventTypeKeyboardChar, kOSEventTypeAction, }` |
| [modifiers.cpp:2507](../../patches/engine/03-modifiers-and-saves.patch#L479) | Changed | `bool KeyboardMessengerModifier::checkKeyEventTrigger(Runtime *runtime, Common::EventType evtType, bool repeat, const Common::KeyState &keyEvt, Common::String &outCharStr) const` |

## Text replacement and append

The 2.0 append attribute is a write target. Windows 2.0 shares conversion with animation marker lookup. Keep a decimal point on integral floats and spell Booleans true or false. Convert the value as for text assignment and add it to the current source string without a separator. Keep existing formatting on append and clear spans on replacement. Invalidate calculated text and redraw. Preserve the absence of this target in 1.x.

**Regression** - Run [CelOnce and CelLog](../authoring-fixtures.md). Expect LogFL once and repeated FL respectively. Check that Log11 still uses text assignment in the earlier version.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [elements.cpp:3314](../../patches/engine/06-elements-and-rendering.patch#L1843) | Changed | `MiniscriptInstructionOutcome TextLabelElement::scriptSetText(MiniscriptThread *thread, const DynamicValue &value)` |
| [elements.cpp:2584](../../patches/engine/06-elements-and-rendering.patch#L1179) | Added | `static bool formatWindowsScalar(const DynamicValue &value, Common::String &text)` |
| [elements.cpp:3318](../../patches/engine/06-elements-and-rendering.patch#L1846) | Added | `MiniscriptInstructionOutcome TextLabelElement::scriptAppend(MiniscriptThread *thread, const DynamicValue &value)` |
| [elements.h:401](../../patches/engine/06-elements-and-rendering.patch#L2105) | Added | `TextLabelElement`<br>`MiniscriptInstructionOutcome scriptAppend(MiniscriptThread *thread, const DynamicValue &value)` |
| [elements.cpp:3322](../../patches/engine/06-elements-and-rendering.patch#L1850) | Added | `MiniscriptInstructionOutcome TextLabelElement::scriptWriteText(MiniscriptThread *thread, const DynamicValue &value, bool append)` |
| [elements.h:402](../../patches/engine/06-elements-and-rendering.patch#L2106) | Added | `TextLabelElement`<br>`MiniscriptInstructionOutcome scriptWriteText(MiniscriptThread *thread, const DynamicValue &value, bool append)` |

## Calculated labels and fonts

Expand angle-bracket variable names from scope into cached display text for string and integer values. Refresh on activation or Update Calculated. Skip bitmap text and formatted Mac spans. Use optional mono strikes for notebook fallback when the requested font is unavailable. On indexed windows without a local palette, map the glyph mask to the closest global ink color, testing transparency before remapping. Keep bitmap text on its original path. Plain Windows text with default ink paints the field background before its glyphs.

**Regression** - Albert counters and names. Change a variable, request recalculation and check wrapping with and without the fallback font.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [elements.cpp:2944](../../patches/engine/06-elements-and-rendering.patch#L1404) | Added | `void TextLabelElement::updateCalculatedFields()` |
| [elements.cpp:3194](../../patches/engine/06-elements-and-rendering.patch#L1779) | Changed | `void TextLabelElement::render(Window *window)` |
| [elements.h:416](../../patches/engine/06-elements-and-rendering.patch#L2120) | Added | `TextLabelElement`<br>`bool _hasCalculatedText = false` |
| [elements.h:417](../../patches/engine/06-elements-and-rendering.patch#L2121) | Added | `TextLabelElement`<br>`Common::String _calculatedText` |
| [elements.h:419](../../patches/engine/06-elements-and-rendering.patch#L2123) | Added | `TextLabelElement`<br>`void updateCalculatedFields()` |
| [hacks.h:55](../../patches/engine/07-game-quirks.patch#L241) | Added | `GameQuirks`<br>`bool useMonoStrikes = false` |

## Named font fallback

After registered fonts and available strikes, getDefaultUsageForNamedFont chooses ScummVM’s built-in big GUI font for bold 12-point Arial as well as 14-point Arial. Rendering and line height share the selection. Other sizes keep their former defaults.

**Regression** - [Empty20](../set-and-masks.md#bold-text) gains a bold face without distributing a Windows font. Compare ink height, width and the baseline.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [elements.cpp:3291](../../patches/engine/06-elements-and-rendering.patch#L1833) | Changed | `Graphics::FontManager::FontUsage TextLabelElement::getDefaultUsageForNamedFont(const Common::String &fontFamilyName, uint size)` |

## Journal line access

Store editable and expose linecount. Advance past each carriage return before reading or replacing the next one-based line. The flag alone does not implement native editing.

**Regression** - Write two lines in Diary. Replace only line two and read both back.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [elements.cpp:3390](../../patches/engine/06-elements-and-rendering.patch#L1920) | Changed | `bool TextLabelElement::findLineRange(size_t lineIndex, uint32 &outStartPos, uint32 &outEndPos) const` |
| [elements.cpp:2826](../../patches/engine/06-elements-and-rendering.patch#L1346) | Changed | `bool TextLabelElement::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |
| [elements.cpp:2880](../../patches/engine/06-elements-and-rendering.patch#L1376) | Changed | `MiniscriptInstructionOutcome TextLabelElement::writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &writeProxy, const Common::String &attrib)` |
| [elements.h:415](../../patches/engine/06-elements-and-rendering.patch#L2119) | Added | `TextLabelElement`<br>`bool _editable = false` |

[API index](../implementation-api.md) · [Events](lookup.md#events-and-numeric-attributes) · [Attributes](lookup.md#script-attributes) · [Hacks](../implementation-api.md#hacks) · [Quirks](../implementation-api.md#quirks)

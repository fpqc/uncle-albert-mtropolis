# Thereware

[API index](../implementation-api.md) · [Events](lookup.md#events-and-numeric-attributes) · [Attributes](lookup.md#script-attributes) · [Hacks](../implementation-api.md#hacks) · [Quirks](../implementation-api.md#quirks)

Rotator, Tracker, drawing and hit tests.

- [Rotator fields and geometry](#rotator-fields-and-geometry)
- [Tracker input](#tracker-input)
- [Rotated drawing and hit tests](#rotated-drawing-and-hit-tests)

## Rotator fields and geometry

Read degrees from field 4. Decode field 7 axisoffset, 8 ink, 15 sprite size, 16 canvas inset, 17 reference size and 18 fit. Expose ink as an integer. Round the input, accept 0 for copy or 1 for keyed, fail otherwise. Dirty the scene on change. Expose angle in degrees, signed axisoffset, size, width and height. Component x and y writes share validation. A wrong type fails. Whole sizes below two or rounded scalar dimensions outside 2 through 32767 are ignored with Continue. Axis scalars accept -32768 through 32767. Refit about the saved reference point after size or axis changes. See the [audit](../phase-2-audit.md#rotator-field-identification) for integer rounding.

**Regression** - Voyage rings and Island Triceratops. At 83 square with horizontal offset 20 expect fitted side 148. Reverse the resize and check the origin.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [runtime.h:3186](../../patches/engine/01-runtime.patch#L3611) | Added | `Modifier`<br>`virtual bool setRotationAngle(double degrees)` |
| [runtime.h:3187](../../patches/engine/01-runtime.patch#L3612) | Added | `Modifier`<br>`virtual bool getRotation(double &degrees, Common::Point &size, Common::Point &pivot, bool &keyed) const` |
| [plugin/thereware.cpp:30](../../patches/engine/05-thereware.patch#L14) | Changed | `Thereware`<br>`RotatorModifier::RotatorModifier()` |
| [plugin/thereware.cpp:36](../../patches/engine/05-thereware.patch#L22) | Changed | `Thereware`<br>`bool RotatorModifier::load(const PlugInModifierLoaderContext &context, const Data::Thereware::RotatorModifier &data)` |
| [plugin/thereware.cpp:185](../../patches/engine/05-thereware.patch#L170) | Added | `Thereware`<br>`MiniscriptInstructionOutcome RotatorModifier::scriptSetInk(MiniscriptThread *thread, const DynamicValue &value)` |
| [plugin/thereware.h:109](../../patches/engine/05-thereware.patch#L320) | Added | `Thereware::RotatorModifier`<br>`MiniscriptInstructionOutcome scriptSetInk(MiniscriptThread *thread, const DynamicValue &value)` |
| [plugin/thereware.h:108](../../patches/engine/05-thereware.patch#L319) | Added | `Thereware::RotatorModifier`<br>`bool _keyed = true` |
| [plugin/thereware_data.h:113](../../patches/engine/05-thereware.patch#L368) | Removed | `Data::Thereware::RotatorModifier`<br>`PlugInTypeTaggedValue unknown8Int` |
| [plugin/thereware_data.h:113](../../patches/engine/05-thereware.patch#L370) | Added | `Data::Thereware::RotatorModifier`<br>`PlugInTypeTaggedValue ink` |
| [plugin/thereware.cpp:70](../../patches/engine/05-thereware.patch#L55) | Added | `Thereware`<br>`bool RotatorModifier::getRotation(double &degrees, Common::Point &size, Common::Point &pivot, bool &keyed) const` |
| [plugin/thereware.cpp:78](../../patches/engine/05-thereware.patch#L63) | Added | `Thereware`<br>`bool RotatorModifier::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |
| [plugin/thereware.cpp:112](../../patches/engine/05-thereware.patch#L97) | Added | `Thereware`<br>`void RotatorModifier::resizeCanvas()` |
| [plugin/thereware.cpp:140](../../patches/engine/05-thereware.patch#L125) | Added | `Thereware`<br>`struct RotatorPointWriter : DynamicValueWritePointHelper` |
| [plugin/thereware.cpp:141](../../patches/engine/05-thereware.patch#L126) | Added | `Thereware::RotatorPointWriter`<br>`enum Dimension { kSize, kWidth, kHeight, kAxis, kAxisX, kAxisY }` |
| [plugin/thereware.cpp:143](../../patches/engine/05-thereware.patch#L128) | Added | `Thereware::RotatorPointWriter`<br>`static MiniscriptInstructionOutcome write(MiniscriptThread *thread, const DynamicValue &value, void *object, uintptr dim)` |
| [plugin/thereware.cpp:174](../../patches/engine/05-thereware.patch#L159) | Added | `Thereware::RotatorPointWriter`<br>`static MiniscriptInstructionOutcome refAttrib(MiniscriptThread *, DynamicValueWriteProxy &proxy, void *object, uintptr dim, const Common::String &attrib)` |
| [plugin/thereware.cpp:196](../../patches/engine/05-thereware.patch#L181) | Added | `Thereware`<br>`MiniscriptInstructionOutcome RotatorModifier::writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &result, const Common::String &attrib)` |
| [plugin/thereware.h:82](../../patches/engine/05-thereware.patch#L300) | Added | `Thereware::RotatorModifier`<br>`bool setRotationAngle(double degrees) override` |
| [plugin/thereware.h:83](../../patches/engine/05-thereware.patch#L301) | Added | `Thereware::RotatorModifier`<br>`bool getRotation(double &degrees, Common::Point &size, Common::Point &pivot, bool &keyed) const override` |
| [plugin/thereware.h:85](../../patches/engine/05-thereware.patch#L303) | Added | `Thereware::RotatorModifier`<br>`bool readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib) override` |
| [plugin/thereware.h:86](../../patches/engine/05-thereware.patch#L304) | Added | `Thereware::RotatorModifier`<br>`MiniscriptInstructionOutcome writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &result, const Common::String &attrib) override` |
| [plugin/thereware.h:101](../../patches/engine/05-thereware.patch#L312) | Added | `Thereware::RotatorModifier`<br>`double _angle` |
| [plugin/thereware.h:102](../../patches/engine/05-thereware.patch#L313) | Added | `Thereware::RotatorModifier`<br>`Common::Point _size` |
| [plugin/thereware.h:103](../../patches/engine/05-thereware.patch#L314) | Added | `Thereware::RotatorModifier`<br>`Common::Point _pivot` |
| [plugin/thereware.h:104](../../patches/engine/05-thereware.patch#L315) | Added | `Thereware::RotatorModifier`<br>`Common::Point _canvasInset` |
| [plugin/thereware.h:105](../../patches/engine/05-thereware.patch#L316) | Added | `Thereware::RotatorModifier`<br>`Common::Point _referenceSize` |
| [plugin/thereware.h:106](../../patches/engine/05-thereware.patch#L317) | Added | `Thereware::RotatorModifier`<br>`bool _hasSize` |
| [plugin/thereware.h:107](../../patches/engine/05-thereware.patch#L318) | Added | `Thereware::RotatorModifier`<br>`bool _sizeToFit = false` |
| [plugin/thereware.h:111](../../patches/engine/05-thereware.patch#L322) | Added | `Thereware::RotatorModifier`<br>`friend struct RotatorPointWriter` |
| [plugin/thereware.h:112](../../patches/engine/05-thereware.patch#L323) | Added | `Thereware::RotatorModifier`<br>`void resizeCanvas()` |
| [plugin/thereware_data.cpp:30](../../patches/engine/05-thereware.patch#L351) | Changed | `Data::Thereware`<br>`DataReadErrorCode RotatorModifier::load(PlugIn &plugIn, const PlugInModifier &prefix, DataReader &reader)` |
| [plugin/thereware_data.h:112](../../patches/engine/05-thereware.patch#L369) | Added | `Data::Thereware::RotatorModifier`<br>`PlugInTypeTaggedValue axisOffset` |
| [plugin/thereware_data.h:120](../../patches/engine/05-thereware.patch#L381) | Added | `Data::Thereware::RotatorModifier`<br>`PlugInTypeTaggedValue spriteSize` |
| [plugin/thereware_data.h:121](../../patches/engine/05-thereware.patch#L382) | Added | `Data::Thereware::RotatorModifier`<br>`PlugInTypeTaggedValue canvasInset` |
| [plugin/thereware_data.h:122](../../patches/engine/05-thereware.patch#L383) | Added | `Data::Thereware::RotatorModifier`<br>`PlugInTypeTaggedValue referenceSize` |
| [plugin/thereware_data.h:123](../../patches/engine/05-thereware.patch#L384) | Added | `Data::Thereware::RotatorModifier`<br>`PlugInTypeTaggedValue sizeToFit` |
| [plugin/thereware_data.h:112](../../patches/engine/05-thereware.patch#L367) | Removed | `Data::Thereware::RotatorModifier`<br>`PlugInTypeTaggedValue unknown7Point` |
| [plugin/thereware_data.h:120](../../patches/engine/05-thereware.patch#L377) | Removed | `Data::Thereware::RotatorModifier`<br>`PlugInTypeTaggedValue unknown15Point` |
| [plugin/thereware_data.h:121](../../patches/engine/05-thereware.patch#L378) | Removed | `Data::Thereware::RotatorModifier`<br>`PlugInTypeTaggedValue unknown16Point` |
| [plugin/thereware_data.h:122](../../patches/engine/05-thereware.patch#L379) | Removed | `Data::Thereware::RotatorModifier`<br>`PlugInTypeTaggedValue unknown17Point` |
| [plugin/thereware_data.h:123](../../patches/engine/05-thereware.patch#L380) | Removed | `Data::Thereware::RotatorModifier`<br>`PlugInTypeTaggedValue unknown18Bool` |

## Tracker input

Support the observed mouse-down/up or distinct author-message pair with label group 6 and mode zero. Track point payloads relative to the owner center. Use atan2 with inverted y and normalize degrees to rotate the named sibling. A stop can supply the last sample. Disable and cloning clear tracking.

**Regression** - Island telescope. Drag through four quadrants, release and move away. Verify only the matching Rotator in this instance changes.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/thereware.cpp:256](../../patches/engine/05-thereware.patch#L215) | Changed | `Thereware`<br>`bool TrackerModifier::load(const PlugInModifierLoaderContext &context, const Data::Thereware::TrackerModifier &data)` |
| [plugin/thereware.cpp:274](../../patches/engine/05-thereware.patch#L234) | Changed | `Thereware`<br>`bool TrackerModifier::respondsToEvent(const Event &evt) const` |
| [plugin/thereware.cpp:279](../../patches/engine/05-thereware.patch#L239) | Changed | `Thereware`<br>`VThreadState TrackerModifier::consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| [plugin/thereware.cpp:319](../../patches/engine/05-thereware.patch#L279) | Changed | `Thereware`<br>`void TrackerModifier::disable(Runtime *runtime)` |
| [plugin/thereware.cpp:329](../../patches/engine/05-thereware.patch#L288) | Changed | `Thereware`<br>`Common::SharedPtr<Modifier> TrackerModifier::shallowClone() const` |
| [plugin/thereware.h:135](../../patches/engine/05-thereware.patch#L331) | Added | `Thereware::TrackerModifier`<br>`Event _start, _stop` |
| [plugin/thereware.h:136](../../patches/engine/05-thereware.patch#L332) | Added | `Thereware::TrackerModifier`<br>`uint32 _rotatorID = 0` |
| [plugin/thereware.h:137](../../patches/engine/05-thereware.patch#L333) | Added | `Thereware::TrackerModifier`<br>`bool _tracking = false` |

## Rotated drawing and hit tests

Find active rotation, inverse-map destination coordinates through angle and pivot, and scale frame bounds. For default ink in indexed output, copy spans for Rotator ink 0 and skip index 255 for ink 1. Background transparent and matte use the explicit background color. See [the kit](../generic-operations.md#rotator-ink). Exclude unused canvas from rotated default-ink hits while retaining white interior pixels. Adjust relative collision bounds for scaled animation.

**Regression** - Voyage rings and Island inventory. Click inside the rotated sprite and then in an empty canvas corner. Try keyed and default ink.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [elements.cpp:1466](../../patches/engine/06-elements-and-rendering.patch#L339) | Added | `static bool findRotation(const IModifierContainer &container, double &angle, Common::Point &size, Common::Point &pivot, bool &keyed)` |
| [elements.cpp:1477](../../patches/engine/06-elements-and-rendering.patch#L350) | Added | `struct RotatedCelTransform` |
| [elements.cpp:1478](../../patches/engine/06-elements-and-rendering.patch#L351) | Added | `RotatedCelTransform`<br>`RotatedCelTransform(double angle, Common::Point size, Common::Point pivot)` |
| [elements.cpp:1484](../../patches/engine/06-elements-and-rendering.patch#L357) | Added | `RotatedCelTransform`<br>`bool map(double dx, double dy, double &u, double &v) const` |
| [elements.cpp:1492](../../patches/engine/06-elements-and-rendering.patch#L365) | Added | `RotatedCelTransform`<br>`Common::Point _size, _pivot` |
| [elements.cpp:1493](../../patches/engine/06-elements-and-rendering.patch#L366) | Added | `RotatedCelTransform`<br>`double _c, _s` |
| [elements.cpp:1498](../../patches/engine/06-elements-and-rendering.patch#L371) | Added | `static bool renderRotatedCel(VisualElement *element, Graphics::ManagedSurface &dest, const Graphics::ManagedSurface &src, const Common::Rect &rect, const Palette &palette, const ColorRGB8 *key = nullptr)` |
| [elements.cpp:1534](../../patches/engine/06-elements-and-rendering.patch#L407) | Added | `static bool isRotatedKeyedInk(VisualElementRenderProperties::InkMode ink)` |
| [elements.cpp:2117](../../patches/engine/06-elements-and-rendering.patch#L855) | Added | `static Common::Rect scaleMToonFrame(const Common::Rect &frame, const Common::Rect &asset, const Common::Rect &element)` |
| [elements.cpp:2135](../../patches/engine/06-elements-and-rendering.patch#L878) | Changed | `void MToonElement::render(Window *window)` |
| [elements.cpp:2244](../../patches/engine/06-elements-and-rendering.patch#L970) | Changed | `bool MToonElement::isMouseCollisionAtPoint(int32 relativeX, int32 relativeY) const` |
| [elements.cpp:2304](../../patches/engine/06-elements-and-rendering.patch#L1017) | Changed | `Common::Rect MToonElement::getRelativeCollisionRect() const` |

[API index](../implementation-api.md) · [Events](lookup.md#events-and-numeric-attributes) · [Attributes](lookup.md#script-attributes) · [Hacks](../implementation-api.md#hacks) · [Quirks](../implementation-api.md#quirks)

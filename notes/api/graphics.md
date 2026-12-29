# Rendering and scrolling

[API index](../implementation-api.md) · [Events](lookup.md#events-and-numeric-attributes) · [Attributes](lookup.md#script-attributes) · [Hacks](../implementation-api.md#hacks) · [Quirks](../implementation-api.md#quirks)

Frame updates, transitions, image conversion, viewports and effects.

- [Project redraw timing](#project-redraw-timing)
- [Loops and display updates](#loops-and-display-updates)
- [Transitions and palettes](#transitions-and-palettes)
- [Image clipping and conversion](#image-clipping-and-conversion)
- [Indexed transparent color](#indexed-transparent-color)
- [Opaque color conversion](#opaque-color-conversion)
- [Scrolled media and viewport geometry](#scrolled-media-and-viewport-geometry)
- [Cropped scrolling images](#cropped-scrolling-images)
- [Element Zoom and Iris](#element-zoom-and-iris)
- [Windows 2.0 effects and save destinations](#windows-20-effects-and-save-destinations)

## Project redraw timing

Hold the current project frame and preserve dirty state while wm.postponeRedraws is true. Keep servicing the screen and media. Clear the hold on a different main scene or project unload. With wm.combineRedraws false, a visible non-direct move outside transitions presents after updating child origins. That extra presentation does not tick media. Explicit capture and transition rendering retain separate paths.

**Regression** - In [Fairy Tale and Maisy](../player-controls.md#redraws), compare finished boards. Separately hold two frames, release, and compare combined and immediate moves. Include a transition and a missing window.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [runtime.cpp:5550](../../patches/engine/01-runtime.patch#L1367) | Added | `void Runtime::presentFrame()` |
| [runtime.cpp:5543](../../patches/engine/01-runtime.patch#L1360) | Added | `void Runtime::redrawAfterMove()` |
| [runtime.cpp:11095](../../patches/engine/01-runtime.patch#L2925) | Changed | `void VisualElement::offsetTranslate(int32 xDelta, int32 yDelta, bool cachedOriginOnly)` |
| [runtime.h:1877](../../patches/engine/01-runtime.patch#L3263) | Added | `Runtime`<br>`void presentFrame()` |
| [runtime.h:1619](../../patches/engine/01-runtime.patch#L3239) | Added | `Runtime`<br>`void redrawAfterMove()` |
| [runtime.h:2188](../../patches/engine/01-runtime.patch#L3332) | Added | `WorldManagerInterface`<br>`bool combinesRedraws() const` |
| [runtime.h:2187](../../patches/engine/01-runtime.patch#L3331) | Added | `WorldManagerInterface`<br>`bool postponesRedraws() const` |
| [runtime.h:2189](../../patches/engine/01-runtime.patch#L3333) | Added | `WorldManagerInterface`<br>`void resumeRedraws()` |

## Loops and display updates

Interpret the instruction delta as signed and relative to the jump. Permit a target just after the last instruction. Fail zero and out-of-bounds jumps. The guard allows one million taken back edges per invocation. Opcode 0x908 presents a frame inside the loop without moving the program clock.

**Regression** - Maisy's Playhouse. See [the Windows startup trace](../maisy.md#the-front-door).

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [miniscript.cpp:280](../../patches/engine/02-script-and-data.patch#L321) | Changed | `template<> bool MiniscriptInstructionLoader<MiniscriptInstructions::Jump>::loadInstruction(void *dest, uint32 instrFlags, Data::DataReader &instrDataReader, IMiniscriptInstructionParserFeedback &feedback)` |
| [miniscript.cpp:2334](../../patches/engine/02-script-and-data.patch#L943) | Changed | `MiniscriptInstructions`<br>`Jump::Jump(int32 instrOffset, bool isConditional)`<br>Previously `Jump::Jump(uint32 instrOffset, bool isConditional)` |
| [miniscript.cpp:2446](../../patches/engine/02-script-and-data.patch#L953) | Changed | `void MiniscriptThread::jumpOffset(int32 offset)`<br>Previously `void MiniscriptThread::jumpOffset(size_t offset)` |
| [miniscript.cpp:232](../../patches/engine/02-script-and-data.patch#L284) | Added | `class Redraw : public MiniscriptInstruction` |
| [miniscript.cpp:234](../../patches/engine/02-script-and-data.patch#L286) | Added | `Redraw`<br>`MiniscriptInstructionOutcome execute(MiniscriptThread *thread) const override` |
| [miniscript.h:420](../../patches/engine/02-script-and-data.patch#L1104) | Changed | `MiniscriptInstructions::Jump`<br>`Jump(int32 instrOffset, bool isConditional)`<br>Previously `Jump(uint32 instrOffset, bool isConditional)` |
| [miniscript.h:425](../../patches/engine/02-script-and-data.patch#L1109) | Changed | `MiniscriptInstructions::Jump`<br>`int32 _instrOffset`<br>Previously `uint32 _instrOffset` |
| [miniscript.h:423](../../patches/engine/02-script-and-data.patch#L1107) | Changed | `MiniscriptInstructions::Jump`<br>`MiniscriptInstructionOutcome execute(MiniscriptThread *thread) const override` |
| [miniscript.h:488](../../patches/engine/02-script-and-data.patch#L1126) | Added | `MiniscriptThread`<br>`uint32 _backwardJumps = 0` |
| [miniscript.h:453](../../patches/engine/02-script-and-data.patch#L1118) | Changed | `MiniscriptThread`<br>`void jumpOffset(int32 offset)`<br>Previously `void jumpOffset(size_t offset)` |

## Transitions and palettes

Keep indexed pixels and the outgoing palette. Convert for optional RGB presentation using transfer tables for blending. Only program the host palette in indexed output. Fade the outgoing frame to black then bring up the incoming frame. The [Windows 1.1.2 pattern dissolve](../keyboard-dispatch.md#the-retirement-photo) draws a transposed 8×8 ordered dither, starting with one group. Divide 64 by the step count, treating zero or over 64 as 64. Wait floor(rate / 100000) ticks at 60 Hz after each complete group. Round total time up to milliseconds. Finish any partial group at the end. The optional RGB blend uses the same duration.

**Regression** - World Broke intro. Compare default and worldbroke_linear with a palette change and check both endpoints and the fade midpoint.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [runtime.cpp:5482](../../patches/engine/01-runtime.patch#L1299) | Added | `struct WorldBrokeTransfer` |
| [runtime.cpp:5483](../../patches/engine/01-runtime.patch#L1300) | Added | `WorldBrokeTransfer`<br>`uint16 decode[256]` |
| [runtime.cpp:5484](../../patches/engine/01-runtime.patch#L1301) | Added | `WorldBrokeTransfer`<br>`byte encode[65536]` |
| [runtime.cpp:5486](../../patches/engine/01-runtime.patch#L1303) | Added | `WorldBrokeTransfer`<br>`WorldBrokeTransfer()` |
| [runtime.cpp:5497](../../patches/engine/01-runtime.patch#L1314) | Added | `WorldBrokeTransfer`<br>`byte mix(byte a, byte b, uint weight) const` |
| [runtime.cpp:5502](../../patches/engine/01-runtime.patch#L1319) | Added | `static void presentIndexed(OSystem *system, const Graphics::ManagedSurface &surface, const Common::Rect &src, int left, int top, const byte *palette, const Graphics::ManagedSurface *old, const byte *oldPalette, uint weight)` |
| [runtime.cpp:5537](../../patches/engine/01-runtime.patch#L1355) | Changed | `void Runtime::drawFrame()` |
| [runtime.cpp:7775](../../patches/engine/01-runtime.patch#L1915) | Changed | `void Runtime::setGlobalPalette(const Palette &palette)` |
| [runtime.h:2065](../../patches/engine/01-runtime.patch#L3289) | Added | `Runtime`<br>`Palette _outgoingPalette` |
| [render.cpp:529](../../patches/engine/06-elements-and-rendering.patch#L2304) | Added | `Render`<br>`template<typename Pixel> static void fadeFrame(Graphics::ManagedSurface &dst, const Graphics::ManagedSurface &src, uint32 gain)` |
| [render.cpp:551](../../patches/engine/06-elements-and-rendering.patch#L2327) | Changed | `Render`<br>`void renderSceneTransition(Runtime *runtime, Window *mainWindow, const SceneTransitionEffect &effect, uint32 startTime, uint32 endTime, uint32 currentTime, const Graphics::ManagedSurface &oldFrame, const Graphics::ManagedSurface &newFrame)` |
| [hacks.h:57](../../patches/engine/07-game-quirks.patch#L243) | Added | `GameQuirks`<br>`bool linearPresentation = false` |
| [modifiers.cpp:1685](../../patches/engine/03-modifiers-and-saves.patch#L328) | Changed | `VThreadState SceneTransitionModifier::consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| [runtime.h:1405](../../patches/engine/01-runtime.patch#L3174) | Changed | `SceneTransitionEffect`<br>`uint32 _duration` |
| [runtime.h:1407](../../patches/engine/01-runtime.patch#L3176) | Added | `SceneTransitionEffect`<br>`uint8 _patternGroupSize = 0` |
| [render.cpp:409](../../patches/engine/06-elements-and-rendering.patch#L2282) | Added | `Render`<br>`class WindowsDissolvePattern` |
| [render.cpp:411](../../patches/engine/06-elements-and-rendering.patch#L2284) | Added | `Render::WindowsDissolvePattern`<br>`WindowsDissolvePattern()` |
| [render.cpp:415](../../patches/engine/06-elements-and-rendering.patch#L2288) | Added | `Render::WindowsDissolvePattern`<br>`uint8 getNext()` |
| [render.cpp:416](../../patches/engine/06-elements-and-rendering.patch#L2289) | Added | `Render::WindowsDissolvePattern`<br>`void nextLine()` |
| [render.cpp:419](../../patches/engine/06-elements-and-rendering.patch#L2292) | Added | `Render::WindowsDissolvePattern`<br>`uint8 _pattern[8][8]` |
| [render.cpp:420](../../patches/engine/06-elements-and-rendering.patch#L2293) | Added | `Render::WindowsDissolvePattern`<br>`uint16 _x = 0` |
| [render.cpp:421](../../patches/engine/06-elements-and-rendering.patch#L2294) | Added | `Render::WindowsDissolvePattern`<br>`uint16 _y = 0` |

## Image clipping and conversion

Keep the full origin for child and script coordinates. Check the far edges in 32 bits before constructing the signed 16-bit destination. Skip an empty, inverted or unrepresentable image destination without changing the script object. Apply a local image clip to rendering and mouse tests. For matte ink map the pointer back to the source. Windows indexed images ignore only the selected index. Retain the duplicate RGB remap on other static image paths. Transparent ink remains interactive. Cache indexed conversions by asset and palette to avoid copying packed RGB into an indexed window.

**Regression** - Island notebook and telescope. Click on either side of a strip boundary and change palette without replacing the image. Also check an image moving beyond the positive coordinate range and ordinary partial clipping. See the [3x observation](../scheduler.md#image-destination-assertion). Click the overlapping [Houdini locks](../find-the-word.md#houdinis-locks).

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [elements.cpp:1312](../../patches/engine/06-elements-and-rendering.patch#L215) | Changed | `bool ImageElement::load(ElementLoaderContext &context, const Data::ImageElement &data)` |
| [elements.cpp:1601](../../patches/engine/06-elements-and-rendering.patch#L474) | Added | `static uint32 imageColorKey(const Graphics::PixelFormat &format, const Palette &palette, bool monochrome, const ColorRGB8 &color, const Project *project, byte *map, bool &remap)` |
| [elements.cpp:1628](../../patches/engine/06-elements-and-rendering.patch#L501) | Added | `bool ImageElement::isMouseCollisionAtPoint(int32 relativeX, int32 relativeY) const` |
| [elements.cpp:1656](../../patches/engine/06-elements-and-rendering.patch#L534) | Changed | `void ImageElement::render(Window *window)` |
| [elements.h:210](../../patches/engine/06-elements-and-rendering.patch#L2000) | Added | `ImageElement`<br>`bool isMouseCollisionAtPoint(int32 relativeX, int32 relativeY) const override` |
| [elements.h:227](../../patches/engine/06-elements-and-rendering.patch#L2013) | Added | `ImageElement`<br>`Common::Rect _imageClip` |
| [elements.h:232](../../patches/engine/06-elements-and-rendering.patch#L2018) | Added | `ImageElement`<br>`Common::SharedPtr<Graphics::ManagedSurface> _indexedImage` |
| [elements.h:233](../../patches/engine/06-elements-and-rendering.patch#L2019) | Added | `ImageElement`<br>`uint32 _indexedAssetID = 0` |
| [elements.h:234](../../patches/engine/06-elements-and-rendering.patch#L2020) | Added | `ImageElement`<br>`byte _indexedPalette[256 * 3] = {}` |

## Indexed transparent color

indexedColorKey returns one exact RGB match. On Windows try slots 0 and 255 before intermediate indices in ascending order. Otherwise start at 0 and scan in order. A miss returns 0 except on Windows 2.0. There choose the closest palette entry to the center of the 4-bit-per-channel cell by squared RGB distance, breaking ties toward the lowest index. This replaces the duplicate warning and per-element warning flag. Share the result between mToon blitting and matte mouse tests, and with indexed Windows static images. Monochrome stills, packed pixels and rotation have separate rules.

**Regression** - [Fairy Tale Painting](../set-and-masks.md#palette). The arrows use slot 255, even though slot 10 also holds white. Verify both key priority and hit bits with check-element-geometry.py.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [elements.cpp:1562](../../patches/engine/06-elements-and-rendering.patch#L435) | Added | `static byte indexedColorKey(const Palette &palette, const ColorRGB8 &color, const Project *project)` |
| [elements.h:331](../../patches/engine/06-elements-and-rendering.patch#L2084) | Removed | `MToonElement`<br>`bool _hasIssuedRenderWarning` |

## Opaque color conversion

Set the destination alpha bit for opaque 32-bit image data when reducing to a 16-bit format with alpha. Preserve RGB conversion for destinations without alpha.

**Regression** - King of Dragon Pass. [T23](../king-of-dragon-pass.md#a-successful-return) now covers the Magic screen during the meeting.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [render.cpp:669](../../patches/engine/06-elements-and-rendering.patch#L2367) | Changed | `Render`<br>`void convert32To16(Graphics::ManagedSurface &destSurface, const Graphics::ManagedSurface &srcSurface)` |

## Scrolled media and viewport geometry

Keep scrolloffset separate from position. Apply directional commands with a default distance of 20. Intersect the shifted media with its authored viewport and the visible area. A large cel can supply several tiles.

**Regression** - Hold the forest edge to reach the house. In Jigsaw check six distinct cropped tiles and drag them to completion.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [elements.cpp:1823](../../patches/engine/06-elements-and-rendering.patch#L671) | Changed | `MToonElement::MToonElement()` |
| [elements.cpp:1828](../../patches/engine/06-elements-and-rendering.patch#L680) | Changed | `MToonElement::MToonElement(const MToonElement &other)` |
| [elements.cpp:1842](../../patches/engine/06-elements-and-rendering.patch#L690) | Changed | `bool MToonElement::load(ElementLoaderContext &context, const Data::MToonElement &data)` |
| [elements.cpp:1541](../../patches/engine/06-elements-and-rendering.patch#L414) | Added | `static bool clipScrolledMedia(Common::Rect &src, Common::Rect &dst, Common::Point offset, Common::Rect clip, const Common::Rect &canvas, Common::Point origin)` |
| [elements.h:346](../../patches/engine/06-elements-and-rendering.patch#L2076) | Added | `MToonElement`<br>`Common::Rect _mediaSize` |
| [runtime.cpp:10308](../../patches/engine/01-runtime.patch#L2628) | Changed | `VThreadState VisualElement::asyncConsumeCommand(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| [runtime.cpp:10487](../../patches/engine/01-runtime.patch#L2665) | Changed | `bool VisualElement::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |
| [runtime.h:3098](../../patches/engine/01-runtime.patch#L3571) | Added | `VisualElement`<br>`Common::Point _scrollOffset` |

## Cropped scrolling images

Expose cropSize as a writable point separate from size and scrollOffset. A positive size limits the local display rectangle to the element extent. Use it for image rendering, image hit testing and the graphic drawing callback. Unset crop size preserves the existing clip.

**Regression** - King of Dragon Pass. Compare the [two synchronized map layers](../king-of-dragon-pass.md#putting-trade-on-the-map) after changing partners.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [runtime.h:3099](../../patches/engine/01-runtime.patch#L3572) | Added | `VisualElement`<br>`Common::Point _cropSize` |
| [runtime.h:3101](../../patches/engine/01-runtime.patch#L3574) | Added | `VisualElement`<br>`Common::Rect cropBounds(const Common::Rect &fallback) const` |

## Element Zoom and Iris

Pass Runtime through activation, tick and completion to select the Windows implementation. Clamp the current step and reverse conceal progress. Scale each edge about the integer midpoint of the destination, truncating distances separately. Image and mToon rendering use the resulting rectangle without moving the element. For rectangular Iris, scale the source and map the cropped edges into the full destination. Windows BASIC 1.x uses this same path for Oval Iris. Zero total steps selects the identity. Operate on local rectangles before scroll clipping. See [the mask controls](../timer-poll.md#the-mask).

**Regression** - Architecture. In buttons on, check Credits at 8/20 covers [79,365,146,393) and at 20/20 covers [28,344,197,415). Check Help and Quit reach full size too. World Broke. Wear both masks, check the 4/8 crop, Hide and completion.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [modifiers.cpp:1783](../../patches/engine/03-modifiers-and-saves.patch#L351) | Changed | `VThreadState ElementTransitionModifier::consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| [modifiers.cpp:1850](../../patches/engine/03-modifiers-and-saves.patch#L360) | Changed | `void ElementTransitionModifier::continueTransition(Runtime *runtime)` |
| [modifiers.cpp:1872](../../patches/engine/03-modifiers-and-saves.patch#L369) | Changed | `void ElementTransitionModifier::completeTransition(Runtime *runtime)` |
| [modifiers.h:661](../../patches/engine/03-modifiers-and-saves.patch#L685) | Changed | `ElementTransitionModifier`<br>`void setTransitionProgress(Runtime *runtime, uint32 step, uint32 maxSteps)`<br>Previously `void setTransitionProgress(uint32 steps, uint32 maxSteps)` |
| [modifiers.cpp:1890](../../patches/engine/03-modifiers-and-saves.patch#L374) | Changed | `void ElementTransitionModifier::setTransitionProgress(Runtime *runtime, uint32 step, uint32 maxSteps)`<br>Previously `void ElementTransitionModifier::setTransitionProgress(uint32 step, uint32 maxSteps)` |
| [runtime.cpp:10030](../../patches/engine/01-runtime.patch#L2510) | Added | `void VisualElementTransitionProperties::applyGeometry(Common::Rect &source, Common::Rect &dest) const` |
| [runtime.cpp:10023](../../patches/engine/01-runtime.patch#L2503) | Added | `void VisualElementTransitionProperties::setGeometry(uint32 step, uint32 steps, bool iris)` |
| [runtime.h:2836](../../patches/engine/01-runtime.patch#L3491) | Added | `VisualElementTransitionProperties`<br>`bool _iris = false` |
| [runtime.h:2834](../../patches/engine/01-runtime.patch#L3489) | Added | `VisualElementTransitionProperties`<br>`uint32 _geometryStep = 1` |
| [runtime.h:2835](../../patches/engine/01-runtime.patch#L3490) | Added | `VisualElementTransitionProperties`<br>`uint32 _geometrySteps = 1` |
| [runtime.h:2828](../../patches/engine/01-runtime.patch#L3483) | Added | `VisualElementTransitionProperties`<br>`void applyGeometry(Common::Rect &source, Common::Rect &dest) const` |
| [runtime.h:2827](../../patches/engine/01-runtime.patch#L3482) | Added | `VisualElementTransitionProperties`<br>`void setGeometry(uint32 step, uint32 steps, bool iris)` |

## Windows 2.0 effects and save destinations

Read Image Effect revision 2000 and map 0x4e2 revision 2000 to the existing save modifier. Bind the second source with the same scope and clone visitor as the value. At dispatch resolve a startup folder filename through the target-specific provider. Reject nested paths. Only the variable destination mode is verified.

**Regression** - Maisy's Playhouse. See [the Windows startup trace](../maisy.md#the-front-door).

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [data.cpp:1852](../../patches/engine/02-script-and-data.patch#L73) | Changed | `Data`<br>`DataReadErrorCode ImageEffectModifier::load(DataReader &reader)` |
| [data.cpp:1325](../../patches/engine/02-script-and-data.patch#L33) | Changed | `Data`<br>`DataReadErrorCode SaveAndRestoreModifier::load(DataReader &reader)` |
| [data.cpp:2535](../../patches/engine/02-script-and-data.patch#L168) | Changed | `Data`<br>`DataReadErrorCode loadDataObject(const PlugInModifierRegistry &registry, DataReader &reader, Common::SharedPtr<DataObject> &outObject)` |
| [data.h:218](../../patches/engine/02-script-and-data.patch#L187) | Added | `Data::DataObjectTypes::DataObjectType`<br>`kSaveAndRestoreModifierV2 = 0x4e2` |
| [data.h:1144](../../patches/engine/02-script-and-data.patch#L220) | Added | `Data::SaveAndRestoreModifier`<br>`Common::String pathName` |
| [data.h:1143](../../patches/engine/02-script-and-data.patch#L219) | Added | `Data::SaveAndRestoreModifier`<br>`InternalTypeTaggedValue pathSource` |
| [data.h:1145](../../patches/engine/02-script-and-data.patch#L221) | Added | `Data::SaveAndRestoreModifier`<br>`Common::String pathString` |
| [modifiers.cpp:515](../../patches/engine/03-modifiers-and-saves.patch#L111) | Changed | `void SaveAndRestoreModifier::linkInternalReferences(ObjectLinkingScope *scope)` |
| [modifiers.cpp:359](../../patches/engine/03-modifiers-and-saves.patch#L37) | Changed | `bool SaveAndRestoreModifier::load(ModifierLoaderContext &context, const Data::SaveAndRestoreModifier &data)` |
| [modifiers.cpp:522](../../patches/engine/03-modifiers-and-saves.patch#L118) | Changed | `void SaveAndRestoreModifier::visitInternalReferences(IStructuralReferenceVisitor *visitor)` |
| [modifiers.h:210](../../patches/engine/03-modifiers-and-saves.patch#L648) | Added | `SaveAndRestoreModifier`<br>`DynamicValueSource _pathSource` |

[API index](../implementation-api.md) · [Events](lookup.md#events-and-numeric-attributes) · [Attributes](lookup.md#script-attributes) · [Hacks](../implementation-api.md#hacks) · [Quirks](../implementation-api.md#quirks)

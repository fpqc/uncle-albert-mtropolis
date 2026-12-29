# Hoo Logic Bitmap

[API index](../implementation-api.md) · [Events](lookup.md#events-and-numeric-attributes) · [Attributes](lookup.md#script-attributes) · [Hacks](../implementation-api.md#hacks) · [Quirks](../implementation-api.md#quirks)

Capture, copy, scale, save and display a photograph.

- [Bitmap variable and storage](#bitmap-variable-and-storage)
- [Bitmap capture and compositing](#bitmap-capture-and-compositing)
- [Bitmap scaling](#bitmap-scaling)
- [Bitmap files](#bitmap-files)
- [Bitmap display and removal](#bitmap-display-and-removal)

## Bitmap variable and storage

Make the Bitmap modifier a variable backed by a slot. A clone gets a distinct slot initially sharing pixels. Assign a bitmap object to share its surface or null to clear it. Return self for a populated slot and null otherwise. Width and height read zero without pixels. No inline image save handler. Keep named saves on an outstanding capture until the compositor has pixels. On a self-referencing save path, accept a unique sibling variable with the same ID. See the [Darkroom trace](../find-the-word.md#darkroom-trays).

**Regression** - Album dragon. Copy a pending photo, clear one variable and check the other. Cold load requires the companion print.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [runtime.h:2925](../../patches/engine/01-runtime.patch#L3499) | Added | `struct BitmapSlot` |
| [runtime.h:2926](../../patches/engine/01-runtime.patch#L3500) | Added | `BitmapSlot`<br>`Common::SharedPtr<Graphics::ManagedSurface> pixels` |
| [runtime.h:2927](../../patches/engine/01-runtime.patch#L3501) | Added | `BitmapSlot`<br>`Common::Array<Common::String> captureSaves` |
| [runtime.h:2929](../../patches/engine/01-runtime.patch#L3503) | Added | `BitmapSlot`<br>`void saveBMP(Runtime *runtime, const Common::String &name) const` |
| [plugin/hoologic.cpp:38](../../patches/engine/04-hoologic.patch#L22) | Added | `void BitmapSlot::saveBMP(Runtime *runtime, const Common::String &name) const` |
| [runtime.h:3188](../../patches/engine/01-runtime.patch#L3598) | Added | `Modifier`<br>`virtual Common::SharedPtr<BitmapSlot> getBitmapSlot() const` |
| [plugin/hoologic.cpp:54](../../patches/engine/04-hoologic.patch#L39) | Added | `Hoologic`<br>`class BitmapStorage : public VariableStorage` |
| [plugin/hoologic.cpp:56](../../patches/engine/04-hoologic.patch#L41) | Added | `Hoologic::BitmapStorage`<br>`Common::SharedPtr<BitmapSlot> slot{new BitmapSlot()}` |
| [plugin/hoologic.cpp:58](../../patches/engine/04-hoologic.patch#L43) | Added | `Hoologic::BitmapStorage`<br>`Common::SharedPtr<ModifierSaveLoad> getSaveLoad(Runtime *runtime) override` |
| [plugin/hoologic.cpp:62](../../patches/engine/04-hoologic.patch#L47) | Added | `Hoologic::BitmapStorage`<br>`Common::SharedPtr<VariableStorage> clone() const override` |
| [plugin/hoologic.cpp:69](../../patches/engine/04-hoologic.patch#L54) | Changed | `Hoologic`<br>`BitmapVariableModifier::BitmapVariableModifier()` |
| [plugin/hoologic.cpp:72](../../patches/engine/04-hoologic.patch#L57) | Added | `Hoologic`<br>`Common::SharedPtr<BitmapSlot> BitmapVariableModifier::getBitmapSlot() const` |
| [plugin/hoologic.cpp:76](../../patches/engine/04-hoologic.patch#L61) | Added | `Hoologic`<br>`bool BitmapVariableModifier::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |
| [plugin/hoologic.cpp:89](../../patches/engine/04-hoologic.patch#L74) | Added | `Hoologic`<br>`bool BitmapVariableModifier::varSetValue(MiniscriptThread *thread, const DynamicValue &value)` |
| [plugin/hoologic.cpp:106](../../patches/engine/04-hoologic.patch#L91) | Added | `Hoologic`<br>`void BitmapVariableModifier::varGetValue(DynamicValue &dest) const` |
| [plugin/hoologic.h:34](../../patches/engine/04-hoologic.patch#L774) | Changed | `Hoologic`<br>`class BitmapVariableModifier : public VariableModifier`<br>Previously `class BitmapVariableModifier : public Modifier` |
| [plugin/hoologic.h:39](../../patches/engine/04-hoologic.patch#L779) | Added | `Hoologic::BitmapVariableModifier`<br>`bool readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib) override` |
| [plugin/hoologic.h:40](../../patches/engine/04-hoologic.patch#L780) | Added | `Hoologic::BitmapVariableModifier`<br>`bool varSetValue(MiniscriptThread *thread, const DynamicValue &value) override` |
| [plugin/hoologic.h:41](../../patches/engine/04-hoologic.patch#L781) | Added | `Hoologic::BitmapVariableModifier`<br>`void varGetValue(DynamicValue &dest) const override` |
| [plugin/hoologic.h:55](../../patches/engine/04-hoologic.patch#L791) | Added | `Hoologic::BitmapVariableModifier`<br>`Common::SharedPtr<BitmapSlot> getBitmapSlot() const override` |

## Bitmap capture and compositing

Resolve the visual owner and allocate a shared result immediately. Queue a weak capture for drawing. Pass the runtime through the drawing helpers so a pending one-shot export sees the active palette after capture. Include pending owners even when hidden. After normal compositing copy the clipped bounds for a non-direct owner. Disable cancels pending work. The renderer also follows display replacements and draws overrides. An active empty display suppresses the owner's normal draw and lets input reach the controls underneath.

**Regression** - Album camera. Capture near a screen edge, copy in the same message chain and verify both see the completed pixels on redraw.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [runtime.cpp:10354](../../patches/engine/01-runtime.patch#L2653) | Changed | `bool VisualElement::isMouseInsideDrawableArea(int32 relativeX, int32 relativeY) const` |
| [runtime.h:2978](../../patches/engine/01-runtime.patch#L3524) | Added | `VisualElement`<br>`Common::WeakPtr<BitmapSlot> pendingCapture` |
| [plugin/hoologic.cpp:113](../../patches/engine/04-hoologic.patch#L98) | Added | `Hoologic`<br>`static VisualElement *getVisualOwner(Modifier *modifier)` |
| [plugin/hoologic.cpp:158](../../patches/engine/04-hoologic.patch#L111) | Changed | `Hoologic`<br>`bool CaptureBitmapModifier::load(const PlugInModifierLoaderContext &context, const Data::Hoologic::CaptureBitmapModifier &data)` |
| [plugin/hoologic.cpp:168](../../patches/engine/04-hoologic.patch#L120) | Added | `Hoologic`<br>`void CaptureBitmapModifier::linkInternalReferences(ObjectLinkingScope *scope)` |
| [plugin/hoologic.cpp:172](../../patches/engine/04-hoologic.patch#L124) | Added | `Hoologic`<br>`void CaptureBitmapModifier::visitInternalReferences(IStructuralReferenceVisitor *visitor)` |
| [plugin/hoologic.cpp:176](../../patches/engine/04-hoologic.patch#L130) | Changed | `Hoologic`<br>`bool CaptureBitmapModifier::respondsToEvent(const Event &evt) const` |
| [plugin/hoologic.cpp:180](../../patches/engine/04-hoologic.patch#L134) | Changed | `Hoologic`<br>`VThreadState CaptureBitmapModifier::consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| [plugin/hoologic.cpp:197](../../patches/engine/04-hoologic.patch#L151) | Changed | `Hoologic`<br>`void CaptureBitmapModifier::disable(Runtime *runtime)` |
| [plugin/hoologic.h:79](../../patches/engine/04-hoologic.patch#L800) | Added | `Hoologic::CaptureBitmapModifier`<br>`void linkInternalReferences(ObjectLinkingScope *scope) override` |
| [plugin/hoologic.h:80](../../patches/engine/04-hoologic.patch#L801) | Added | `Hoologic::CaptureBitmapModifier`<br>`void visitInternalReferences(IStructuralReferenceVisitor *visitor) override` |
| [plugin/hoologic.h:83](../../patches/engine/04-hoologic.patch#L804) | Added | `Hoologic::CaptureBitmapModifier`<br>`VarReference _bitmap` |
| [plugin/hoologic.h:84](../../patches/engine/04-hoologic.patch#L805) | Added | `Hoologic::CaptureBitmapModifier`<br>`Event _applyWhen` |
| [render.cpp:223](../../patches/engine/06-elements-and-rendering.patch#L2134) | Changed | `Render`<br>`static void recursiveCollectDrawElementsAndUpdateOrigins(const Common::Point &parentOrigin, Structural *structural, size_t sceneStackDepth, Common::Array<RenderItem> &normalBucket, Common::Array<RenderItem> &directBucket)` |
| [render.cpp:264](../../patches/engine/06-elements-and-rendering.patch#L2154) | Changed | `Render`<br>`static void renderNormalElement(Runtime *runtime, const RenderItem &item, Window *mainWindow)`<br>Previously `static void renderNormalElement(const RenderItem &item, Window *mainWindow)` |
| [render.cpp:307](../../patches/engine/06-elements-and-rendering.patch#L2197) | Changed | `Render`<br>`static void renderDirectElement(Runtime *runtime, const RenderItem &item, Window *mainWindow)`<br>Previously `static void renderDirectElement(const RenderItem &item, Window *mainWindow)` |
| [render.cpp:364](../../patches/engine/06-elements-and-rendering.patch#L2255) | Changed | `Render`<br>`void renderProject(Runtime *runtime, Window *mainWindow, bool *outSkipped)` |

## Bitmap scaling

Resolve one variable reference in the incoming message at execution time. Ignore expired and non-variable objects. Accept a point or rounded scalar for both axes. Mode 1 is absolute, other modes calculate integer percentages constrained to 0 through 10000. Clamp output to at least one pixel and reject output above 4096 or unchanged. Replace the slot surface and request redraw.

**Regression** - Album and Voyage thumbnails. Check Voyage 1a3e07 reads echelle 1a2d70 through nine steps ending at 40 by 23. Try a nonsquare target, a half-scale copy and oversized output. Check an already displayed slot updates.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/hoologic.cpp:450](../../patches/engine/04-hoologic.patch#L357) | Changed | `Hoologic`<br>`bool ScaleBitmapModifier::load(const PlugInModifierLoaderContext &context, const Data::Hoologic::ScaleBitmapModifier &data)` |
| [plugin/hoologic.cpp:463](../../patches/engine/04-hoologic.patch#L369) | Added | `Hoologic`<br>`void ScaleBitmapModifier::linkInternalReferences(ObjectLinkingScope *scope)` |
| [plugin/hoologic.cpp:467](../../patches/engine/04-hoologic.patch#L373) | Added | `Hoologic`<br>`void ScaleBitmapModifier::visitInternalReferences(IStructuralReferenceVisitor *visitor)` |
| [plugin/hoologic.cpp:471](../../patches/engine/04-hoologic.patch#L379) | Changed | `Hoologic`<br>`bool ScaleBitmapModifier::respondsToEvent(const Event &evt) const` |
| [plugin/hoologic.cpp:475](../../patches/engine/04-hoologic.patch#L383) | Changed | `Hoologic`<br>`VThreadState ScaleBitmapModifier::consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| [plugin/hoologic.h:167](../../patches/engine/04-hoologic.patch#L849) | Added | `Hoologic::ScaleBitmapModifier`<br>`void linkInternalReferences(ObjectLinkingScope *scope) override` |
| [plugin/hoologic.h:168](../../patches/engine/04-hoologic.patch#L850) | Added | `Hoologic::ScaleBitmapModifier`<br>`void visitInternalReferences(IStructuralReferenceVisitor *visitor) override` |
| [plugin/hoologic.h:171](../../patches/engine/04-hoologic.patch#L853) | Added | `Hoologic::ScaleBitmapModifier`<br>`VarReference _bitmap` |
| [plugin/hoologic.h:172](../../patches/engine/04-hoologic.patch#L854) | Added | `Hoologic::ScaleBitmapModifier`<br>`Event _applyWhen` |
| [plugin/hoologic.h:174](../../patches/engine/04-hoologic.patch#L856) | Added | `Hoologic::ScaleBitmapModifier`<br>`int32 _mode = 0` |

## Bitmap files

Resolve the path and bitmap references. Lowercase a logical `<player>/` path of at most 120 characters. Allow alphanumerics, underscore and slash after the prefix. Reject empty path components. Read from the target save first. Only when absent, look up the original relative path in the read-only project archive. An empty or damaged local file still overrides the packaged file. Flatten slashes to hyphens in `<target>.bitmap-<name>.bmp`. Write BMP with the active palette. Import only bounded uncompressed 8 or 24 bit BMPs up to 4096 per axis and convert to render format. For 24-bit images in an indexed window, read each packed pixel and look up its nearest project color. For a valid named import, missing or malformed input clears the path string and preserves the bitmap. Scripts can test the path to hide an empty pocket. Invalid logical names never reach the save manager.

**Regression** - Albert print albums. Save, restart and import. Check an absent print, oversized dimensions and two profiles with the same logical name. Test [Fairy Tale journal pockets](../find-the-word.md#empty-journal-pockets) with distinct colors.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [runtime.h:2598](../../patches/engine/01-runtime.patch#L3430) | Added | `Project`<br>`Common::SeekableReadStream *openProjectFile(const Common::Path &relativePath) const` |
| [runtime.cpp:8698](../../patches/engine/01-runtime.patch#L2211) | Added | `Common::SeekableReadStream *Project::openProjectFile(const Common::Path &relativePath) const` |
| [plugin/hoologic.cpp:225](../../patches/engine/04-hoologic.patch#L163) | Added | `Hoologic`<br>`static Common::String bitmapFileName(const VarReference &path, Common::Path *projectPath = nullptr)` |
| [plugin/hoologic.cpp:254](../../patches/engine/04-hoologic.patch#L192) | Added | `Hoologic`<br>`static bool importBitmap(Runtime *runtime, const Common::String &name, const Common::Path &projectPath, BitmapSlot &slot)` |
| [plugin/hoologic.cpp:296](../../patches/engine/04-hoologic.patch#L234) | Added | `Hoologic`<br>`void ImportBitmapModifier::linkInternalReferences(ObjectLinkingScope *scope)` |
| [plugin/hoologic.cpp:301](../../patches/engine/04-hoologic.patch#L239) | Added | `Hoologic`<br>`void ImportBitmapModifier::visitInternalReferences(IStructuralReferenceVisitor *visitor)` |
| [plugin/hoologic.cpp:306](../../patches/engine/04-hoologic.patch#L245) | Changed | `Hoologic`<br>`bool ImportBitmapModifier::load(const PlugInModifierLoaderContext &context, const Data::Hoologic::ImportBitmapModifier &data)` |
| [plugin/hoologic.cpp:318](../../patches/engine/04-hoologic.patch#L258) | Changed | `Hoologic`<br>`bool ImportBitmapModifier::respondsToEvent(const Event &evt) const` |
| [plugin/hoologic.cpp:322](../../patches/engine/04-hoologic.patch#L262) | Changed | `Hoologic`<br>`VThreadState ImportBitmapModifier::consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| [plugin/hoologic.cpp:541](../../patches/engine/04-hoologic.patch#L429) | Added | `Hoologic`<br>`void SaveBitmapModifier::linkInternalReferences(ObjectLinkingScope *scope)` |
| [plugin/hoologic.cpp:564](../../patches/engine/04-hoologic.patch#L452) | Added | `Hoologic`<br>`void SaveBitmapModifier::visitInternalReferences(IStructuralReferenceVisitor *visitor)` |
| [plugin/hoologic.cpp:569](../../patches/engine/04-hoologic.patch#L458) | Changed | `Hoologic`<br>`bool SaveBitmapModifier::load(const PlugInModifierLoaderContext &context, const Data::Hoologic::SaveBitmapModifier &data)` |
| [plugin/hoologic.cpp:589](../../patches/engine/04-hoologic.patch#L479) | Changed | `Hoologic`<br>`bool SaveBitmapModifier::respondsToEvent(const Event &evt) const` |
| [plugin/hoologic.cpp:688](../../patches/engine/04-hoologic.patch#L578) | Changed | `Hoologic`<br>`VThreadState SaveBitmapModifier::consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| [plugin/hoologic.h:107](../../patches/engine/04-hoologic.patch#L815) | Added | `Hoologic::ImportBitmapModifier`<br>`void linkInternalReferences(ObjectLinkingScope *scope) override` |
| [plugin/hoologic.h:108](../../patches/engine/04-hoologic.patch#L816) | Added | `Hoologic::ImportBitmapModifier`<br>`void visitInternalReferences(IStructuralReferenceVisitor *visitor) override` |
| [plugin/hoologic.h:111](../../patches/engine/04-hoologic.patch#L819) | Added | `Hoologic::ImportBitmapModifier`<br>`VarReference _bitmap` |
| [plugin/hoologic.h:112](../../patches/engine/04-hoologic.patch#L820) | Added | `Hoologic::ImportBitmapModifier`<br>`Event _applyWhen` |
| [plugin/hoologic.h:114](../../patches/engine/04-hoologic.patch#L822) | Added | `Hoologic::ImportBitmapModifier`<br>`VarReference _path` |
| [plugin/hoologic.h:196](../../patches/engine/04-hoologic.patch#L865) | Added | `Hoologic::SaveBitmapModifier`<br>`void linkInternalReferences(ObjectLinkingScope *scope) override` |
| [plugin/hoologic.h:197](../../patches/engine/04-hoologic.patch#L866) | Added | `Hoologic::SaveBitmapModifier`<br>`void visitInternalReferences(IStructuralReferenceVisitor *visitor) override` |
| [plugin/hoologic.h:200](../../patches/engine/04-hoologic.patch#L869) | Added | `Hoologic::SaveBitmapModifier`<br>`VarReference _bitmap` |
| [plugin/hoologic.h:201](../../patches/engine/04-hoologic.patch#L870) | Added | `Hoologic::SaveBitmapModifier`<br>`Event _applyWhen` |
| [plugin/hoologic.h:204](../../patches/engine/04-hoologic.patch#L873) | Added | `Hoologic::SaveBitmapModifier`<br>`VarReference _path` |

## Bitmap display and removal

Interpret the second tagged field as a removal event. On apply remember original dimensions once, bind the displayed slot and resize to its pixels. Removal or disable clears the override, restores size and dirties the scene.

**Regression** - Voyage photo pages. Apply twice, replace the pixels and remove once. Verify the host returns to its initial size.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [runtime.h:2979](../../patches/engine/01-runtime.patch#L3525) | Added | `VisualElement`<br>`Common::WeakPtr<BitmapSlot> displayedBitmap` |
| [runtime.h:2980](../../patches/engine/01-runtime.patch#L3526) | Added | `VisualElement`<br>`Common::SharedPtr<Graphics::ManagedSurface> bitmapOverride` |
| [plugin/hoologic.cpp:365](../../patches/engine/04-hoologic.patch#L286) | Changed | `Hoologic`<br>`bool DisplayBitmapModifier::load(const PlugInModifierLoaderContext &context, const Data::Hoologic::DisplayBitmapModifier &data)` |
| [plugin/hoologic.cpp:377](../../patches/engine/04-hoologic.patch#L297) | Added | `Hoologic`<br>`void DisplayBitmapModifier::linkInternalReferences(ObjectLinkingScope *scope)` |
| [plugin/hoologic.cpp:381](../../patches/engine/04-hoologic.patch#L301) | Added | `Hoologic`<br>`void DisplayBitmapModifier::visitInternalReferences(IStructuralReferenceVisitor *visitor)` |
| [plugin/hoologic.cpp:385](../../patches/engine/04-hoologic.patch#L307) | Changed | `Hoologic`<br>`bool DisplayBitmapModifier::respondsToEvent(const Event &evt) const` |
| [plugin/hoologic.cpp:389](../../patches/engine/04-hoologic.patch#L311) | Changed | `Hoologic`<br>`VThreadState DisplayBitmapModifier::consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| [plugin/hoologic.cpp:415](../../patches/engine/04-hoologic.patch#L337) | Changed | `Hoologic`<br>`void DisplayBitmapModifier::disable(Runtime *runtime)` |
| [plugin/hoologic.h:136](../../patches/engine/04-hoologic.patch#L831) | Added | `Hoologic::DisplayBitmapModifier`<br>`void linkInternalReferences(ObjectLinkingScope *scope) override` |
| [plugin/hoologic.h:137](../../patches/engine/04-hoologic.patch#L832) | Added | `Hoologic::DisplayBitmapModifier`<br>`void visitInternalReferences(IStructuralReferenceVisitor *visitor) override` |
| [plugin/hoologic.h:140](../../patches/engine/04-hoologic.patch#L835) | Added | `Hoologic::DisplayBitmapModifier`<br>`VarReference _bitmap` |
| [plugin/hoologic.h:141](../../patches/engine/04-hoologic.patch#L836) | Added | `Hoologic::DisplayBitmapModifier`<br>`Event _applyWhen` |
| [plugin/hoologic.h:142](../../patches/engine/04-hoologic.patch#L837) | Added | `Hoologic::DisplayBitmapModifier`<br>`Event _removeWhen` |
| [plugin/hoologic.h:143](../../patches/engine/04-hoologic.patch#L838) | Added | `Hoologic::DisplayBitmapModifier`<br>`Common::Point _originalSize` |
| [plugin/hoologic.h:144](../../patches/engine/04-hoologic.patch#L839) | Added | `Hoologic::DisplayBitmapModifier`<br>`bool _applied = false` |
| [plugin/hoologic_data.cpp:59](../../patches/engine/04-hoologic.patch#L951) | Changed | `Data::Hoologic`<br>`DataReadErrorCode DisplayBitmapModifier::load(PlugIn &plugIn, const PlugInModifier &prefix, DataReader &reader)` |
| [plugin/hoologic_data.h:77](../../patches/engine/04-hoologic.patch#L1004) | Removed | `Data::Hoologic::DisplayBitmapModifier`<br>`PlugInTypeTaggedValue unknown2VarRef` |
| [plugin/hoologic_data.h:77](../../patches/engine/04-hoologic.patch#L1005) | Added | `Data::Hoologic::DisplayBitmapModifier`<br>`PlugInTypeTaggedValue removeWhen` |

[API index](../implementation-api.md) · [Events](lookup.md#events-and-numeric-attributes) · [Attributes](lookup.md#script-attributes) · [Hacks](../implementation-api.md#hacks) · [Quirks](../implementation-api.md#quirks)

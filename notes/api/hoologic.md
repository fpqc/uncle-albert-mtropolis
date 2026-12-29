# Hoo Logic tools

[API index](../implementation-api.md) · [Events](lookup.md#events-and-numeric-attributes) · [Attributes](lookup.md#script-attributes) · [Hacks](../implementation-api.md#hacks) · [Quirks](../implementation-api.md#quirks)

Painting, key state, picture export and printing.

- [Painter and writable cels](#painter-and-writable-cels)
- [Hoo Logic modifier keys](#hoo-logic-modifier-keys)
- [Hoo Logic picture export](#hoo-logic-picture-export)
- [Printable bitmap pages](#printable-bitmap-pages)

## Painter and writable cels

Read the Windows revision 1 brush table. Select paintbrush by name or index and sourcepane by one-based number. During a drag copy masked pixels from a horizontal color pane into the element’s private canvas. A write to paintEntirePane queues a one-based source pane for the next rendered cel. Copy the complete viewport without changing the brush or the selected paint color. Ignore out-of-range panes.

**Regression** - Choose red in Painting and drag over the portrait. Look for shaded red under the brush and intact source pixels.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [runtime.h:2978](../../patches/engine/01-runtime.patch#L3754) | Added | `VisualElement`<br>`virtual void queuePaintPane(int32 pane)` |
| [elements.h:243](../../patches/engine/06-elements-and-rendering.patch#L2043) | Added | `MToonElement`<br>`void queuePaintPane(int32 pane) override` |
| [elements.h:344](../../patches/engine/06-elements-and-rendering.patch#L2089) | Added | `MToonElement`<br>`int32 _pendingPaintPane = 0` |
| [plugin/hoologic.cpp:820](../../patches/engine/04-hoologic.patch#L672) | Added | `Hoologic`<br>`MiniscriptInstructionOutcome PainterModifier::paintEntirePane(MiniscriptThread *thread, const DynamicValue &value)` |
| [plugin/hoologic.h:245](../../patches/engine/04-hoologic.patch#L900) | Added | `Hoologic::PainterModifier`<br>`MiniscriptInstructionOutcome paintEntirePane(MiniscriptThread *thread, const DynamicValue &value)` |
| [elements.cpp:2124](../../patches/engine/06-elements-and-rendering.patch#L862) | Added | `Graphics::ManagedSurface *MToonElement::getPaintCanvas(const Graphics::ManagedSurface *&source)` |
| [elements.h:345](../../patches/engine/06-elements-and-rendering.patch#L2090) | Added | `MToonElement`<br>`Common::SharedPtr<Graphics::ManagedSurface> _paintCanvas` |
| [elements.h:244](../../patches/engine/06-elements-and-rendering.patch#L2044) | Added | `MToonElement`<br>`Graphics::ManagedSurface *getPaintCanvas(const Graphics::ManagedSurface *&source) override` |
| [plugin/hoologic.cpp:851](../../patches/engine/04-hoologic.patch#L705) | Changed | `Hoologic`<br>`VThreadState PainterModifier::consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| [plugin/hoologic.cpp:886](../../patches/engine/04-hoologic.patch#L740) | Changed | `Hoologic`<br>`void PainterModifier::disable(Runtime *runtime)` |
| [plugin/hoologic.cpp:798](../../patches/engine/04-hoologic.patch#L651) | Changed | `Hoologic`<br>`bool PainterModifier::load(const PlugInModifierLoaderContext &context, const Data::Hoologic::PainterModifier &data)` |
| [plugin/hoologic.cpp:847](../../patches/engine/04-hoologic.patch#L701) | Changed | `Hoologic`<br>`bool PainterModifier::respondsToEvent(const Event &evt) const` |
| [plugin/hoologic.cpp:833](../../patches/engine/04-hoologic.patch#L685) | Added | `Hoologic`<br>`MiniscriptInstructionOutcome PainterModifier::setBrush(MiniscriptThread *thread, const DynamicValue &value)` |
| [plugin/hoologic.cpp:808](../../patches/engine/04-hoologic.patch#L660) | Added | `Hoologic`<br>`MiniscriptInstructionOutcome PainterModifier::writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &result, const Common::String &attrib)` |
| [plugin/hoologic.h:263](../../patches/engine/04-hoologic.patch#L911) | Added | `Hoologic::PainterModifier`<br>`int32 _brush = 1, _pane = 1` |
| [plugin/hoologic.h:261](../../patches/engine/04-hoologic.patch#L909) | Added | `Hoologic::PainterModifier`<br>`Common::Array<Data::Hoologic::PainterModifier::Brush> _brushes` |
| [plugin/hoologic.h:265](../../patches/engine/04-hoologic.patch#L913) | Added | `Hoologic::PainterModifier`<br>`Common::Point _last` |
| [plugin/hoologic.h:264](../../patches/engine/04-hoologic.patch#L912) | Added | `Hoologic::PainterModifier`<br>`bool _painting = false` |
| [plugin/hoologic.h:262](../../patches/engine/04-hoologic.patch#L910) | Added | `Hoologic::PainterModifier`<br>`Event _start, _stop` |
| [plugin/hoologic.h:246](../../patches/engine/04-hoologic.patch#L901) | Added | `Hoologic::PainterModifier`<br>`MiniscriptInstructionOutcome setBrush(MiniscriptThread *thread, const DynamicValue &value)` |
| [plugin/hoologic.h:244](../../patches/engine/04-hoologic.patch#L899) | Added | `Hoologic::PainterModifier`<br>`MiniscriptInstructionOutcome writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &result, const Common::String &attrib) override` |
| [plugin/hoologic_data.cpp:102](../../patches/engine/04-hoologic.patch#L969) | Changed | `Data::Hoologic`<br>`DataReadErrorCode PainterModifier::load(PlugIn &plugIn, const PlugInModifier &prefix, DataReader &reader)` |
| [plugin/hoologic_data.h:116](../../patches/engine/04-hoologic.patch#L1013) | Added | `Data::Hoologic::PainterModifier`<br>`struct Brush { uint16 id, y, x; uint16 rows[16]; Common::String name; }` |
| [plugin/hoologic_data.h:122](../../patches/engine/04-hoologic.patch#L1019) | Added | `Data::Hoologic::PainterModifier`<br>`Common::Array<Brush> brushes` |
| [plugin/hoologic_data.h:121](../../patches/engine/04-hoologic.patch#L1018) | Added | `Data::Hoologic::PainterModifier`<br>`PlugInTypeTaggedValue start, stop, tool, pane, skip, drawFirst, color, enabled` |
| [runtime.h:2979](../../patches/engine/01-runtime.patch#L3755) | Added | `VisualElement`<br>`virtual Graphics::ManagedSurface *getPaintCanvas(const Graphics::ManagedSurface *&source)` |

## Hoo Logic modifier keys

The stateless revision-zero KeyState modifier reads current input flags on demand. Its Windows aliases are shift, option or alt, and control or command. Return a Boolean and delegate unrelated names to Modifier. Macintosh key mappings are unverified.

**Regression** - Architecture. Place a tile, drag it again and verify setOffVars gets past keys.option and leaves the original in the new location. Check held Alt duplication separately.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/hoologic.cpp:910](../../patches/engine/04-hoologic.patch#L748) | Changed | `Hoologic`<br>`bool KeyStateModifier::load(const PlugInModifierLoaderContext &context, const Data::Hoologic::KeyStateModifier &data)` |
| [plugin/hoologic.cpp:914](../../patches/engine/04-hoologic.patch#L751) | Added | `Hoologic`<br>`bool KeyStateModifier::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |
| [plugin/hoologic.h:277](../../patches/engine/04-hoologic.patch#L922) | Added | `Hoologic::KeyStateModifier`<br>`bool readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib) override` |

## Hoo Logic picture export

Export a prompted picture with no destination or a self-reference to an unused target-image-NNNN.bmp. Print uses target-print-NNNN.pdf. If pixels are pending, composite the scene before the script can move its temporary page. Both paths use SaveFileManager, stop at 9999 and report failure. Named notebook paths retain their existing behavior.

**Regression** - Architecture. Choose the camera, disk and OK twice with a changed design. Decode both BMPs, check the first remains intact and verify no tool palette is included. Cancel must create no file.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/hoologic.cpp:648](../../patches/engine/04-hoologic.patch#L537) | Added | `Hoologic`<br>`static void exportBitmap(Runtime *runtime, BitmapSlot &slot, bool print, int orientation = 0, bool fit = false)` |
| [plugin/hoologic.h:203](../../patches/engine/04-hoologic.patch#L872) | Added | `Hoologic::SaveBitmapModifier`<br>`bool _exportImage = false` |

## Printable bitmap pages

Link and visit the source variable, match the authored event and honor the extra confirmation. Write a one-page RGB PDF using the runtime palette for indexed images. Support centered pages with automatic, portrait or landscape orientation and optional fit. Letter size and 96 dpi are portable defaults. No host printer is accessed.

**Regression** - Architecture and Fairy Tale. Confirm Print, decode the resulting page and compare its image with the separate BMP. Test a painted frame as well as a stage. Cancel must leave existing files untouched.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/hoologic.cpp:761](../../patches/engine/04-hoologic.patch#L633) | Changed | `Hoologic`<br>`VThreadState PrintBitmapModifier::consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| [plugin/hoologic.cpp:733](../../patches/engine/04-hoologic.patch#L603) | Added | `Hoologic`<br>`void PrintBitmapModifier::linkInternalReferences(ObjectLinkingScope *scope)` |
| [plugin/hoologic.cpp:741](../../patches/engine/04-hoologic.patch#L612) | Changed | `Hoologic`<br>`bool PrintBitmapModifier::load(const PlugInModifierLoaderContext &context, const Data::Hoologic::PrintBitmapModifier &data)` |
| [plugin/hoologic.cpp:757](../../patches/engine/04-hoologic.patch#L629) | Changed | `Hoologic`<br>`bool PrintBitmapModifier::respondsToEvent(const Event &evt) const` |
| [plugin/hoologic.cpp:737](../../patches/engine/04-hoologic.patch#L607) | Added | `Hoologic`<br>`void PrintBitmapModifier::visitInternalReferences(IStructuralReferenceVisitor *visitor)` |
| [plugin/hoologic.cpp:595](../../patches/engine/04-hoologic.patch#L484) | Added | `Hoologic`<br>`static bool writePrintPage(Common::WriteStream &out, const Graphics::ManagedSurface &image, const byte *palette, int orientation, bool fit)` |
| [plugin/hoologic.h:230](../../patches/engine/04-hoologic.patch#L886) | Added | `Hoologic::PrintBitmapModifier`<br>`Event _applyWhen` |
| [plugin/hoologic.h:231](../../patches/engine/04-hoologic.patch#L887) | Added | `Hoologic::PrintBitmapModifier`<br>`VarReference _bitmap` |
| [plugin/hoologic.h:233](../../patches/engine/04-hoologic.patch#L889) | Added | `Hoologic::PrintBitmapModifier`<br>`bool _fit = false` |
| [plugin/hoologic.h:234](../../patches/engine/04-hoologic.patch#L890) | Added | `Hoologic::PrintBitmapModifier`<br>`int32 _orientation = 0` |
| [plugin/hoologic.h:232](../../patches/engine/04-hoologic.patch#L888) | Added | `Hoologic::PrintBitmapModifier`<br>`bool _prompt = false` |
| [plugin/hoologic.h:226](../../patches/engine/04-hoologic.patch#L882) | Added | `Hoologic::PrintBitmapModifier`<br>`void linkInternalReferences(ObjectLinkingScope *scope) override` |
| [plugin/hoologic.h:227](../../patches/engine/04-hoologic.patch#L883) | Added | `Hoologic::PrintBitmapModifier`<br>`void visitInternalReferences(IStructuralReferenceVisitor *visitor) override` |

[API index](../implementation-api.md) · [Events](lookup.md#events-and-numeric-attributes) · [Attributes](lookup.md#script-attributes) · [Hacks](../implementation-api.md#hacks) · [Quirks](../implementation-api.md#quirks)

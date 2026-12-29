# Fairy Tale

[API index](../implementation-api.md) · [Events](lookup.md#events-and-numeric-attributes) · [Attributes](lookup.md#script-attributes) · [Hacks](../implementation-api.md#hacks) · [Quirks](../implementation-api.md#quirks)

Motion, Sparkle, AlienWriter and selection.

- [Motion destination and completion](#motion-destination-and-completion)
- [Sparkle and image masks](#sparkle-and-image-masks)
- [AlienWriter and ACod](#alienwriter-and-acod)
- [Rubber band selection](#rubber-band-selection)

## Motion destination and completion

Load a point destination, steps, rate, frequency, mode and completion message. Start schedules movement of the owning visual. Each tick advances by a fraction of the remaining steps or by rate divided by frequency. Stop cancels pending work. Arrival sends the linked notification.

**Regression** - Watch the butterfly chain in Beck and check that changing dest succeeds. Compare interrupted motion against retail.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/ftts.cpp:538](../../patches/engine/09-fairy-tale.patch#L523) | Changed | `FTTS`<br>`VThreadState MotionModifier::consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| [plugin/ftts.cpp:590](../../patches/engine/09-fairy-tale.patch#L575) | Changed | `FTTS`<br>`void MotionModifier::disable(Runtime *runtime)` |
| [plugin/ftts.cpp:609](../../patches/engine/09-fairy-tale.patch#L594) | Changed | `FTTS`<br>`const char *MotionModifier::getDefaultName() const` |
| [plugin/ftts.cpp:527](../../patches/engine/09-fairy-tale.patch#L510) | Added | `FTTS`<br>`VisualElement *MotionModifier::getVisual()` |
| [plugin/ftts.cpp:487](../../patches/engine/09-fairy-tale.patch#L470) | Added | `FTTS`<br>`void MotionModifier::linkInternalReferences(ObjectLinkingScope *scope)` |
| [plugin/ftts.cpp:468](../../patches/engine/09-fairy-tale.patch#L452) | Changed | `FTTS`<br>`bool MotionModifier::load(const PlugInModifierLoaderContext &context, const Data::FTTS::MotionModifier &data)` |
| [plugin/ftts.cpp:495](../../patches/engine/09-fairy-tale.patch#L478) | Added | `FTTS`<br>`bool MotionModifier::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |
| [plugin/ftts.cpp:534](../../patches/engine/09-fairy-tale.patch#L519) | Changed | `FTTS`<br>`bool MotionModifier::respondsToEvent(const Event &evt) const` |
| [plugin/ftts.cpp:603](../../patches/engine/09-fairy-tale.patch#L587) | Changed | `FTTS`<br>`Common::SharedPtr<Modifier> MotionModifier::shallowClone() const` |
| [plugin/ftts.cpp:548](../../patches/engine/09-fairy-tale.patch#L532) | Added | `FTTS`<br>`void MotionModifier::tick(Runtime *runtime)` |
| [plugin/ftts.cpp:491](../../patches/engine/09-fairy-tale.patch#L474) | Added | `FTTS`<br>`void MotionModifier::visitInternalReferences(IStructuralReferenceVisitor *visitor)` |
| [plugin/ftts.cpp:511](../../patches/engine/09-fairy-tale.patch#L494) | Added | `FTTS`<br>`MiniscriptInstructionOutcome MotionModifier::writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &result, const Common::String &attrib)` |
| [plugin/ftts.cpp:464](../../patches/engine/09-fairy-tale.patch#L448) | Changed | `FTTS`<br>`MotionModifier::~MotionModifier()` |
| [plugin/ftts.h:98](../../patches/engine/09-fairy-tale.patch#L862) | Added | `FTTS::MotionModifier`<br>`bool _bySteps = false` |
| [plugin/ftts.h:96](../../patches/engine/09-fairy-tale.patch#L860) | Added | `FTTS::MotionModifier`<br>`MessengerSendSpec _completion` |
| [plugin/ftts.h:97](../../patches/engine/09-fairy-tale.patch#L861) | Added | `FTTS::MotionModifier`<br>`Common::Point _dest` |
| [plugin/ftts.h:102](../../patches/engine/09-fairy-tale.patch#L866) | Added | `FTTS::MotionModifier`<br>`Common::Point _last` |
| [plugin/ftts.h:105](../../patches/engine/09-fairy-tale.patch#L869) | Added | `FTTS::MotionModifier`<br>`uint64 _next = 0` |
| [plugin/ftts.h:100](../../patches/engine/09-fairy-tale.patch#L864) | Added | `FTTS::MotionModifier`<br>`double _rate = 0` |
| [plugin/ftts.h:104](../../patches/engine/09-fairy-tale.patch#L868) | Added | `FTTS::MotionModifier`<br>`int32 _remaining = 0` |
| [plugin/ftts.h:99](../../patches/engine/09-fairy-tale.patch#L863) | Added | `FTTS::MotionModifier`<br>`int32 _steps = 0, _frequency = 0` |
| [plugin/ftts.h:95](../../patches/engine/09-fairy-tale.patch#L859) | Added | `FTTS::MotionModifier`<br>`Event _start, _stop` |
| [plugin/ftts.h:101](../../patches/engine/09-fairy-tale.patch#L865) | Added | `FTTS::MotionModifier`<br>`Common::SharedPtr<ScheduledEvent> _timer` |
| [plugin/ftts.h:103](../../patches/engine/09-fairy-tale.patch#L867) | Added | `FTTS::MotionModifier`<br>`double _x = 0, _y = 0` |
| [plugin/ftts.h:94](../../patches/engine/09-fairy-tale.patch#L858) | Added | `FTTS::MotionModifier`<br>`VisualElement *getVisual()` |
| [plugin/ftts.h:84](../../patches/engine/09-fairy-tale.patch#L848) | Added | `FTTS::MotionModifier`<br>`void linkInternalReferences(ObjectLinkingScope *scope) override` |
| [plugin/ftts.h:82](../../patches/engine/09-fairy-tale.patch#L846) | Added | `FTTS::MotionModifier`<br>`bool readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib) override` |
| [plugin/ftts.h:93](../../patches/engine/09-fairy-tale.patch#L857) | Added | `FTTS::MotionModifier`<br>`void tick(Runtime *runtime)` |
| [plugin/ftts.h:85](../../patches/engine/09-fairy-tale.patch#L849) | Added | `FTTS::MotionModifier`<br>`void visitInternalReferences(IStructuralReferenceVisitor *visitor) override` |
| [plugin/ftts.h:83](../../patches/engine/09-fairy-tale.patch#L847) | Added | `FTTS::MotionModifier`<br>`MiniscriptInstructionOutcome writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &result, const Common::String &attrib) override` |
| [plugin/ftts_data.cpp:55](../../patches/engine/09-fairy-tale.patch#L955) | Changed | `Data::FTTS`<br>`DataReadErrorCode MotionModifier::load(PlugIn &plugIn, const PlugInModifier &prefix, DataReader &reader)` |
| [plugin/ftts_data.h:61](../../patches/engine/09-fairy-tale.patch#L1023) | Added | `Data::FTTS::MotionModifier`<br>`PlugInTypeTaggedValue arrived` |
| [plugin/ftts_data.h:56](../../patches/engine/09-fairy-tale.patch#L1018) | Added | `Data::FTTS::MotionModifier`<br>`PlugInTypeTaggedValue bySteps` |
| [plugin/ftts_data.h:55](../../patches/engine/09-fairy-tale.patch#L1017) | Added | `Data::FTTS::MotionModifier`<br>`PlugInTypeTaggedValue dest` |
| [plugin/ftts_data.h:64](../../patches/engine/09-fairy-tale.patch#L1026) | Added | `Data::FTTS::MotionModifier`<br>`PlugInTypeTaggedValue flags` |
| [plugin/ftts_data.h:60](../../patches/engine/09-fairy-tale.patch#L1022) | Added | `Data::FTTS::MotionModifier`<br>`PlugInTypeTaggedValue frequency` |
| [plugin/ftts_data.h:63](../../patches/engine/09-fairy-tale.patch#L1025) | Added | `Data::FTTS::MotionModifier`<br>`PlugInTypeTaggedValue payload` |
| [plugin/ftts_data.h:59](../../patches/engine/09-fairy-tale.patch#L1021) | Added | `Data::FTTS::MotionModifier`<br>`PlugInTypeTaggedValue rate` |
| [plugin/ftts_data.h:62](../../patches/engine/09-fairy-tale.patch#L1024) | Added | `Data::FTTS::MotionModifier`<br>`PlugInTypeTaggedValue receiver` |
| [plugin/ftts_data.h:57](../../patches/engine/09-fairy-tale.patch#L1019) | Added | `Data::FTTS::MotionModifier`<br>`PlugInTypeTaggedValue savedDelta` |
| [plugin/ftts_data.h:53](../../patches/engine/09-fairy-tale.patch#L1015) | Added | `Data::FTTS::MotionModifier`<br>`PlugInTypeTaggedValue start` |
| [plugin/ftts_data.h:58](../../patches/engine/09-fairy-tale.patch#L1020) | Added | `Data::FTTS::MotionModifier`<br>`PlugInTypeTaggedValue steps` |
| [plugin/ftts_data.h:54](../../patches/engine/09-fairy-tale.patch#L1016) | Added | `Data::FTTS::MotionModifier`<br>`PlugInTypeTaggedValue stop` |
| [plugin/ftts_data.h:48](../../patches/engine/09-fairy-tale.patch#L1012) | Removed | `Data::FTTS::MotionModifier`<br>`PlugInTypeTaggedValue unknown10Label` |
| [plugin/ftts_data.h:49](../../patches/engine/09-fairy-tale.patch#L1013) | Removed | `Data::FTTS::MotionModifier`<br>`PlugInTypeTaggedValue unknown11Null` |
| [plugin/ftts_data.h:50](../../patches/engine/09-fairy-tale.patch#L1014) | Removed | `Data::FTTS::MotionModifier`<br>`PlugInTypeTaggedValue unknown12Int` |
| [plugin/ftts_data.h:39](../../patches/engine/09-fairy-tale.patch#L1003) | Removed | `Data::FTTS::MotionModifier`<br>`PlugInTypeTaggedValue unknown1Event` |
| [plugin/ftts_data.h:40](../../patches/engine/09-fairy-tale.patch#L1004) | Removed | `Data::FTTS::MotionModifier`<br>`PlugInTypeTaggedValue unknown2Event` |
| [plugin/ftts_data.h:41](../../patches/engine/09-fairy-tale.patch#L1005) | Removed | `Data::FTTS::MotionModifier`<br>`PlugInTypeTaggedValue unknown3Point` |
| [plugin/ftts_data.h:42](../../patches/engine/09-fairy-tale.patch#L1006) | Removed | `Data::FTTS::MotionModifier`<br>`PlugInTypeTaggedValue unknown4Bool` |
| [plugin/ftts_data.h:43](../../patches/engine/09-fairy-tale.patch#L1007) | Removed | `Data::FTTS::MotionModifier`<br>`PlugInTypeTaggedValue unknown5Point` |
| [plugin/ftts_data.h:44](../../patches/engine/09-fairy-tale.patch#L1008) | Removed | `Data::FTTS::MotionModifier`<br>`PlugInTypeTaggedValue unknown6Int` |
| [plugin/ftts_data.h:45](../../patches/engine/09-fairy-tale.patch#L1009) | Removed | `Data::FTTS::MotionModifier`<br>`PlugInTypeTaggedValue unknown7Float` |
| [plugin/ftts_data.h:46](../../patches/engine/09-fairy-tale.patch#L1010) | Removed | `Data::FTTS::MotionModifier`<br>`PlugInTypeTaggedValue unknown8Int` |
| [plugin/ftts_data.h:47](../../patches/engine/09-fairy-tale.patch#L1011) | Removed | `Data::FTTS::MotionModifier`<br>`PlugInTypeTaggedValue unknown9Event` |

## Sparkle and image masks

The activation event installs an effect. Read or set rate, radiusmin, radiusmax, lifemin and lifemax. Sample the rectangle or eligible white mask points and animate up to five glints. Disable releases the effect. Shape and sampling are approximate.

**Regression** - Open Trivia. The silhouette should leave glints over the background without an opaque rectangle.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/ftts.cpp:687](../../patches/engine/09-fairy-tale.patch#L673) | Changed | `FTTS`<br>`VThreadState SparkleModifier::consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| [plugin/ftts.cpp:698](../../patches/engine/09-fairy-tale.patch#L684) | Changed | `FTTS`<br>`void SparkleModifier::disable(Runtime *runtime)` |
| [plugin/ftts.cpp:790](../../patches/engine/09-fairy-tale.patch#L776) | Changed | `FTTS`<br>`const char *SparkleModifier::getDefaultName() const` |
| [plugin/ftts.cpp:621](../../patches/engine/09-fairy-tale.patch#L606) | Changed | `FTTS`<br>`bool SparkleModifier::load(const PlugInModifierLoaderContext &context, const Data::FTTS::SparkleModifier &data)` |
| [plugin/ftts.cpp:636](../../patches/engine/09-fairy-tale.patch#L620) | Added | `FTTS`<br>`int32 *SparkleModifier::property(const Common::String &attrib)` |
| [plugin/ftts.cpp:650](../../patches/engine/09-fairy-tale.patch#L634) | Added | `FTTS`<br>`bool SparkleModifier::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |
| [plugin/ftts.cpp:748](../../patches/engine/09-fairy-tale.patch#L733) | Added | `FTTS`<br>`void SparkleModifier::renderPostEffect(Graphics::ManagedSurface &surface) const` |
| [plugin/ftts.cpp:683](../../patches/engine/09-fairy-tale.patch#L669) | Changed | `FTTS`<br>`bool SparkleModifier::respondsToEvent(const Event &evt) const` |
| [plugin/ftts.cpp:779](../../patches/engine/09-fairy-tale.patch#L764) | Changed | `FTTS`<br>`Common::SharedPtr<Modifier> SparkleModifier::shallowClone() const` |
| [plugin/ftts.cpp:714](../../patches/engine/09-fairy-tale.patch#L699) | Added | `FTTS`<br>`void SparkleModifier::tick(Runtime *runtime)` |
| [plugin/ftts.cpp:666](../../patches/engine/09-fairy-tale.patch#L650) | Added | `FTTS`<br>`bool SparkleModifier::useImageMask(const VisualElement *element, const Graphics::ManagedSurface &mask)` |
| [plugin/ftts.cpp:658](../../patches/engine/09-fairy-tale.patch#L642) | Added | `FTTS`<br>`MiniscriptInstructionOutcome SparkleModifier::writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &result, const Common::String &attrib)` |
| [plugin/ftts.cpp:616](../../patches/engine/09-fairy-tale.patch#L601) | Changed | `FTTS`<br>`SparkleModifier::~SparkleModifier()` |
| [plugin/ftts.h:111](../../patches/engine/09-fairy-tale.patch#L876) | Changed | `FTTS`<br>`class SparkleModifier : public Modifier, public IPostEffect`<br>Previously `class SparkleModifier : public Modifier` |
| [plugin/ftts.h:138](../../patches/engine/09-fairy-tale.patch#L894) | Added | `FTTS::SparkleModifier`<br>`struct Particle { Common::Point point; int age = 0, radius = 0, hold = 0; }` |
| [plugin/ftts.h:145](../../patches/engine/09-fairy-tale.patch#L901) | Added | `FTTS::SparkleModifier`<br>`Common::Array<Common::Point> _maskPoints` |
| [plugin/ftts.h:146](../../patches/engine/09-fairy-tale.patch#L902) | Added | `FTTS::SparkleModifier`<br>`bool _maskReady = false` |
| [plugin/ftts.h:144](../../patches/engine/09-fairy-tale.patch#L900) | Added | `FTTS::SparkleModifier`<br>`int32 _mode = 0` |
| [plugin/ftts.h:143](../../patches/engine/09-fairy-tale.patch#L899) | Added | `FTTS::SparkleModifier`<br>`Particle _particles[5]` |
| [plugin/ftts.h:148](../../patches/engine/09-fairy-tale.patch#L904) | Added | `FTTS::SparkleModifier`<br>`int32 _rate = 0, _radiusMin = 0, _radiusMax = 0, _lifeMin = 0, _lifeMax = 0` |
| [plugin/ftts.h:149](../../patches/engine/09-fairy-tale.patch#L905) | Added | `FTTS::SparkleModifier`<br>`Runtime *_runtime = nullptr` |
| [plugin/ftts.h:147](../../patches/engine/09-fairy-tale.patch#L903) | Added | `FTTS::SparkleModifier`<br>`Event _start, _stop` |
| [plugin/ftts.h:150](../../patches/engine/09-fairy-tale.patch#L906) | Added | `FTTS::SparkleModifier`<br>`Common::SharedPtr<ScheduledEvent> _timer` |
| [plugin/ftts.h:142](../../patches/engine/09-fairy-tale.patch#L898) | Added | `FTTS::SparkleModifier`<br>`int32 *property(const Common::String &attrib)` |
| [plugin/ftts.h:117](../../patches/engine/09-fairy-tale.patch#L882) | Added | `FTTS::SparkleModifier`<br>`bool readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib) override` |
| [plugin/ftts.h:119](../../patches/engine/09-fairy-tale.patch#L884) | Added | `FTTS::SparkleModifier`<br>`void renderPostEffect(Graphics::ManagedSurface &surface) const override` |
| [plugin/ftts.h:136](../../patches/engine/09-fairy-tale.patch#L892) | Added | `FTTS::SparkleModifier`<br>`void tick(Runtime *runtime)` |
| [plugin/ftts.h:116](../../patches/engine/09-fairy-tale.patch#L881) | Added | `FTTS::SparkleModifier`<br>`bool useImageMask(const VisualElement *element, const Graphics::ManagedSurface &mask) override` |
| [plugin/ftts.h:118](../../patches/engine/09-fairy-tale.patch#L883) | Added | `FTTS::SparkleModifier`<br>`MiniscriptInstructionOutcome writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &result, const Common::String &attrib) override` |
| [plugin/ftts_data.cpp:71](../../patches/engine/09-fairy-tale.patch#L972) | Changed | `Data::FTTS`<br>`DataReadErrorCode SparkleModifier::load(PlugIn &plugIn, const PlugInModifier &prefix, DataReader &reader)` |
| [plugin/ftts_data.h:77](../../patches/engine/09-fairy-tale.patch#L1047) | Added | `Data::FTTS::SparkleModifier`<br>`PlugInTypeTaggedValue lifeMax` |
| [plugin/ftts_data.h:76](../../patches/engine/09-fairy-tale.patch#L1046) | Added | `Data::FTTS::SparkleModifier`<br>`PlugInTypeTaggedValue lifeMin` |
| [plugin/ftts_data.h:72](../../patches/engine/09-fairy-tale.patch#L1042) | Added | `Data::FTTS::SparkleModifier`<br>`PlugInTypeTaggedValue mode` |
| [plugin/ftts_data.h:75](../../patches/engine/09-fairy-tale.patch#L1045) | Added | `Data::FTTS::SparkleModifier`<br>`PlugInTypeTaggedValue radiusMax` |
| [plugin/ftts_data.h:74](../../patches/engine/09-fairy-tale.patch#L1044) | Added | `Data::FTTS::SparkleModifier`<br>`PlugInTypeTaggedValue radiusMin` |
| [plugin/ftts_data.h:73](../../patches/engine/09-fairy-tale.patch#L1043) | Added | `Data::FTTS::SparkleModifier`<br>`PlugInTypeTaggedValue rate` |
| [plugin/ftts_data.h:70](../../patches/engine/09-fairy-tale.patch#L1040) | Added | `Data::FTTS::SparkleModifier`<br>`PlugInTypeTaggedValue start` |
| [plugin/ftts_data.h:71](../../patches/engine/09-fairy-tale.patch#L1041) | Added | `Data::FTTS::SparkleModifier`<br>`PlugInTypeTaggedValue stop` |
| [plugin/ftts_data.h:56](../../patches/engine/09-fairy-tale.patch#L1032) | Removed | `Data::FTTS::SparkleModifier`<br>`PlugInTypeTaggedValue unknown1Event` |
| [plugin/ftts_data.h:57](../../patches/engine/09-fairy-tale.patch#L1033) | Removed | `Data::FTTS::SparkleModifier`<br>`PlugInTypeTaggedValue unknown2Event` |
| [plugin/ftts_data.h:58](../../patches/engine/09-fairy-tale.patch#L1034) | Removed | `Data::FTTS::SparkleModifier`<br>`PlugInTypeTaggedValue unknown3Int` |
| [plugin/ftts_data.h:59](../../patches/engine/09-fairy-tale.patch#L1035) | Removed | `Data::FTTS::SparkleModifier`<br>`PlugInTypeTaggedValue unknown4Int` |
| [plugin/ftts_data.h:60](../../patches/engine/09-fairy-tale.patch#L1036) | Removed | `Data::FTTS::SparkleModifier`<br>`PlugInTypeTaggedValue unknown5Int` |
| [plugin/ftts_data.h:61](../../patches/engine/09-fairy-tale.patch#L1037) | Removed | `Data::FTTS::SparkleModifier`<br>`PlugInTypeTaggedValue unknown6Int` |
| [plugin/ftts_data.h:62](../../patches/engine/09-fairy-tale.patch#L1038) | Removed | `Data::FTTS::SparkleModifier`<br>`PlugInTypeTaggedValue unknown7Int` |
| [plugin/ftts_data.h:63](../../patches/engine/09-fairy-tale.patch#L1039) | Removed | `Data::FTTS::SparkleModifier`<br>`PlugInTypeTaggedValue unknown8Int` |
| [runtime.h:2516](../../patches/engine/01-runtime.patch#L3620) | Added | `IPostEffect`<br>`virtual bool useImageMask(const VisualElement *element, const Graphics::ManagedSurface &mask)` |

## AlienWriter and ACod

Decode the Windows revision-one envelope. Interpret ACod with bounded operands, local storage, an instruction limit and signed branches. Support assignment, AND, point fields, integer division, rounding and authored message flags for [Find the Word](../find-the-word.md). Dispatch by descriptor name to engine objects, variable and indexed access, strings and author messages. The stop tag is parsed but synchronous execution leaves no pending task. See [AlienWriter](../alienwriter.md).

**Regression** - Open the journal, type, wrap a word, deactivate, change spreads and return. Confirm two saved entries survive a cold launch.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/ftts.cpp:113](../../patches/engine/09-fairy-tale.patch#L96) | Added | `FTTS`<br>`class AlienExecution` |
| [plugin/ftts.cpp:115](../../patches/engine/09-fairy-tale.patch#L98) | Added | `FTTS::AlienExecution`<br>`AlienExecution(Runtime *runtime, Modifier *owner, const Common::SharedPtr<MessageProperties> &msg)` |
| [plugin/ftts.cpp:121](../../patches/engine/09-fairy-tale.patch#L104) | Added | `FTTS::AlienExecution`<br>`struct Argument { int slot = -1; DynamicValue literal; }` |
| [plugin/ftts.cpp:130](../../patches/engine/09-fairy-tale.patch#L113) | Added | `FTTS::AlienExecution`<br>`Common::Array<Argument> _args` |
| [plugin/ftts.cpp:129](../../patches/engine/09-fairy-tale.patch#L112) | Added | `FTTS::AlienExecution`<br>`Common::Array<DynamicValue> _locals` |
| [plugin/ftts.cpp:127](../../patches/engine/09-fairy-tale.patch#L110) | Added | `FTTS::AlienExecution`<br>`Modifier *_owner` |
| [plugin/ftts.cpp:126](../../patches/engine/09-fairy-tale.patch#L109) | Added | `FTTS::AlienExecution`<br>`Runtime *_runtime` |
| [plugin/ftts.cpp:128](../../patches/engine/09-fairy-tale.patch#L111) | Added | `FTTS::AlienExecution`<br>`MiniscriptThread _thread` |
| [plugin/ftts.cpp:256](../../patches/engine/09-fairy-tale.patch#L239) | Added | `FTTS`<br>`bool AlienExecution::access(RuntimeObject *object, Common::String attr, const DynamicValue &index, DynamicValue &value, bool writing)` |
| [plugin/ftts.cpp:133](../../patches/engine/09-fairy-tale.patch#L116) | Added | `FTTS::AlienExecution`<br>`bool access(RuntimeObject *object, Common::String attr, const DynamicValue &index, DynamicValue &value, bool writing)` |
| [plugin/ftts.cpp:274](../../patches/engine/09-fairy-tale.patch#L257) | Added | `FTTS`<br>`bool AlienExecution::invoke(const Common::String &name, uint count)` |
| [plugin/ftts.cpp:132](../../patches/engine/09-fairy-tale.patch#L115) | Added | `FTTS::AlienExecution`<br>`bool invoke(const Common::String &name, uint count)` |
| [plugin/ftts.cpp:136](../../patches/engine/09-fairy-tale.patch#L119) | Added | `FTTS`<br>`bool AlienExecution::run(const Common::Array<byte> &code)` |
| [plugin/ftts.cpp:118](../../patches/engine/09-fairy-tale.patch#L101) | Added | `FTTS::AlienExecution`<br>`bool run(const Common::Array<byte> &code)` |
| [plugin/ftts.cpp:454](../../patches/engine/09-fairy-tale.patch#L437) | Added | `FTTS`<br>`VThreadState AlienWriterModifier::consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| [plugin/ftts.cpp:98](../../patches/engine/09-fairy-tale.patch#L81) | Added | `FTTS`<br>`bool AlienWriterModifier::load(const PlugInModifierLoaderContext &context, const Data::FTTS::AlienWriterModifier &data)` |
| [plugin/ftts.cpp:103](../../patches/engine/09-fairy-tale.patch#L86) | Added | `FTTS`<br>`bool AlienWriterModifier::respondsToEvent(const Event &evt) const` |
| [plugin/ftts.cpp:107](../../patches/engine/09-fairy-tale.patch#L90) | Added | `FTTS`<br>`Common::SharedPtr<Modifier> AlienWriterModifier::shallowClone() const` |
| [plugin/ftts.cpp:794](../../patches/engine/09-fairy-tale.patch#L781) | Changed | `FTTS`<br>`FTTSPlugIn::FTTSPlugIn()` |
| [plugin/ftts.cpp:804](../../patches/engine/09-fairy-tale.patch#L791) | Changed | `FTTS`<br>`void FTTSPlugIn::registerModifiers(IPlugInModifierRegistrar *registrar) const` |
| [plugin/ftts.h:54](../../patches/engine/09-fairy-tale.patch#L822) | Added | `FTTS`<br>`class AlienWriterModifier : public Modifier` |
| [plugin/ftts.h:65](../../patches/engine/09-fairy-tale.patch#L833) | Added | `FTTS::AlienWriterModifier`<br>`Event _execute` |
| [plugin/ftts.h:66](../../patches/engine/09-fairy-tale.patch#L834) | Added | `FTTS::AlienWriterModifier`<br>`Common::Array<byte> _program` |
| [plugin/ftts.h:58](../../patches/engine/09-fairy-tale.patch#L826) | Added | `FTTS::AlienWriterModifier`<br>`VThreadState consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg) override` |
| [plugin/ftts.h:61](../../patches/engine/09-fairy-tale.patch#L829) | Added | `FTTS::AlienWriterModifier`<br>`const char *debugGetTypeName() const override` |
| [plugin/ftts.h:62](../../patches/engine/09-fairy-tale.patch#L830) | Added | `FTTS::AlienWriterModifier`<br>`void debugInspect(IDebugInspectionReport *report) const override` |
| [plugin/ftts.h:59](../../patches/engine/09-fairy-tale.patch#L827) | Added | `FTTS::AlienWriterModifier`<br>`void disable(Runtime *runtime) override` |
| [plugin/ftts.h:68](../../patches/engine/09-fairy-tale.patch#L836) | Added | `FTTS::AlienWriterModifier`<br>`const char *getDefaultName() const override` |
| [plugin/ftts.h:56](../../patches/engine/09-fairy-tale.patch#L824) | Added | `FTTS::AlienWriterModifier`<br>`bool load(const PlugInModifierLoaderContext &context, const Data::FTTS::AlienWriterModifier &data)` |
| [plugin/ftts.h:57](../../patches/engine/09-fairy-tale.patch#L825) | Added | `FTTS::AlienWriterModifier`<br>`bool respondsToEvent(const Event &evt) const override` |
| [plugin/ftts.h:67](../../patches/engine/09-fairy-tale.patch#L835) | Added | `FTTS::AlienWriterModifier`<br>`Common::SharedPtr<Modifier> shallowClone() const override` |
| [plugin/ftts.h:162](../../patches/engine/09-fairy-tale.patch#L915) | Added | `FTTS::FTTSPlugIn`<br>`PlugInModifierFactory<AlienWriterModifier, Data::FTTS::AlienWriterModifier> _alienWriterFactory` |
| [plugin/ftts_data.cpp:36](../../patches/engine/09-fairy-tale.patch#L931) | Added | `Data::FTTS`<br>`DataReadErrorCode AlienWriterModifier::load(PlugIn &plugIn, const PlugInModifier &prefix, DataReader &reader)` |
| [plugin/ftts_data.h:44](../../patches/engine/09-fairy-tale.patch#L994) | Added | `Data::FTTS`<br>`struct AlienWriterModifier : public PlugInModifierData` |
| [plugin/ftts_data.h:48](../../patches/engine/09-fairy-tale.patch#L998) | Added | `Data::FTTS::AlienWriterModifier`<br>`DataReadErrorCode load(PlugIn &plugIn, const PlugInModifier &prefix, DataReader &reader) override` |
| [plugin/ftts_data.h:46](../../patches/engine/09-fairy-tale.patch#L996) | Added | `Data::FTTS::AlienWriterModifier`<br>`Common::Array<byte> program` |
| [plugin/ftts_data.h:45](../../patches/engine/09-fairy-tale.patch#L995) | Added | `Data::FTTS::AlienWriterModifier`<br>`PlugInTypeTaggedValue execute, stop` |
| [runtime.cpp:9387](../../patches/engine/01-runtime.patch#L2630) | Added | `bool Project::findAuthorMessage(const Common::String &name, Event &event) const` |
| [runtime.h:2592](../../patches/engine/01-runtime.patch#L3654) | Added | `Project`<br>`bool findAuthorMessage(const Common::String &name, Event &event) const` |

## Rubber band selection

Read the empty revision-zero modifier. Parent enable registers a post-effect and disable removes it. A type write selects a rectangle or one of two diagonals inside the visible owner on an indexed surface.

**Regression** - Hold a horizontal drag and a diagonal drag in [Find the Word](../find-the-word.md). Check that release clears the outline and only a new match changes the tiles.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/ftts.cpp:47](../../patches/engine/09-fairy-tale.patch#L30) | Added | `FTTS`<br>`VThreadState RubberBandModifier::consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| [plugin/ftts.cpp:57](../../patches/engine/09-fairy-tale.patch#L40) | Added | `FTTS`<br>`void RubberBandModifier::disable(Runtime *runtime)` |
| [plugin/ftts.cpp:75](../../patches/engine/09-fairy-tale.patch#L58) | Added | `FTTS`<br>`void RubberBandModifier::renderPostEffect(Graphics::ManagedSurface &surface) const` |
| [plugin/ftts.cpp:43](../../patches/engine/09-fairy-tale.patch#L26) | Added | `FTTS`<br>`bool RubberBandModifier::respondsToEvent(const Event &evt) const` |
| [plugin/ftts.cpp:37](../../patches/engine/09-fairy-tale.patch#L20) | Added | `FTTS`<br>`Common::SharedPtr<Modifier> RubberBandModifier::shallowClone() const` |
| [plugin/ftts.cpp:65](../../patches/engine/09-fairy-tale.patch#L48) | Added | `FTTS`<br>`MiniscriptInstructionOutcome RubberBandModifier::writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &result, const Common::String &attrib)` |
| [plugin/ftts.cpp:33](../../patches/engine/09-fairy-tale.patch#L16) | Added | `FTTS`<br>`RubberBandModifier::~RubberBandModifier()` |
| [plugin/ftts.h:161](../../patches/engine/09-fairy-tale.patch#L914) | Added | `FTTS::FTTSPlugIn`<br>`PlugInModifierFactory<RubberBandModifier, Data::FTTS::RubberBandModifier> _rubberBandFactory` |
| [plugin/ftts.h:34](../../patches/engine/09-fairy-tale.patch#L802) | Added | `FTTS`<br>`class RubberBandModifier : public Modifier, public IPostEffect` |
| [plugin/ftts.h:48](../../patches/engine/09-fairy-tale.patch#L816) | Added | `FTTS::RubberBandModifier`<br>`Runtime *_runtime = nullptr` |
| [plugin/ftts.h:49](../../patches/engine/09-fairy-tale.patch#L817) | Added | `FTTS::RubberBandModifier`<br>`int32 _type = 0` |
| [plugin/ftts.h:39](../../patches/engine/09-fairy-tale.patch#L807) | Added | `FTTS::RubberBandModifier`<br>`VThreadState consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg) override` |
| [plugin/ftts.h:44](../../patches/engine/09-fairy-tale.patch#L812) | Added | `FTTS::RubberBandModifier`<br>`const char *debugGetTypeName() const override` |
| [plugin/ftts.h:45](../../patches/engine/09-fairy-tale.patch#L813) | Added | `FTTS::RubberBandModifier`<br>`void debugInspect(IDebugInspectionReport *report) const override` |
| [plugin/ftts.h:40](../../patches/engine/09-fairy-tale.patch#L808) | Added | `FTTS::RubberBandModifier`<br>`void disable(Runtime *runtime) override` |
| [plugin/ftts.h:51](../../patches/engine/09-fairy-tale.patch#L819) | Added | `FTTS::RubberBandModifier`<br>`const char *getDefaultName() const override` |
| [plugin/ftts.h:37](../../patches/engine/09-fairy-tale.patch#L805) | Added | `FTTS::RubberBandModifier`<br>`bool load(const PlugInModifierLoaderContext &context, const Data::FTTS::RubberBandModifier &data)` |
| [plugin/ftts.h:41](../../patches/engine/09-fairy-tale.patch#L809) | Added | `FTTS::RubberBandModifier`<br>`void renderPostEffect(Graphics::ManagedSurface &surface) const override` |
| [plugin/ftts.h:38](../../patches/engine/09-fairy-tale.patch#L806) | Added | `FTTS::RubberBandModifier`<br>`bool respondsToEvent(const Event &evt) const override` |
| [plugin/ftts.h:50](../../patches/engine/09-fairy-tale.patch#L818) | Added | `FTTS::RubberBandModifier`<br>`Common::SharedPtr<Modifier> shallowClone() const override` |
| [plugin/ftts.h:42](../../patches/engine/09-fairy-tale.patch#L810) | Added | `FTTS::RubberBandModifier`<br>`MiniscriptInstructionOutcome writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &result, const Common::String &attrib) override` |
| [plugin/ftts.h:36](../../patches/engine/09-fairy-tale.patch#L804) | Added | `FTTS::RubberBandModifier`<br>`~RubberBandModifier()` |
| [plugin/ftts_data.cpp:30](../../patches/engine/09-fairy-tale.patch#L925) | Added | `Data::FTTS`<br>`DataReadErrorCode RubberBandModifier::load(PlugIn &plugIn, const PlugInModifier &prefix, DataReader &reader)` |
| [plugin/ftts_data.h:39](../../patches/engine/09-fairy-tale.patch#L989) | Added | `Data::FTTS`<br>`struct RubberBandModifier : public PlugInModifierData` |
| [plugin/ftts_data.h:41](../../patches/engine/09-fairy-tale.patch#L991) | Added | `Data::FTTS::RubberBandModifier`<br>`DataReadErrorCode load(PlugIn &plugIn, const PlugInModifier &prefix, DataReader &reader) override` |

[API index](../implementation-api.md) · [Events](lookup.md#events-and-numeric-attributes) · [Attributes](lookup.md#script-attributes) · [Hacks](../implementation-api.md#hacks) · [Quirks](../implementation-api.md#quirks)

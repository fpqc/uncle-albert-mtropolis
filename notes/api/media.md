# Animation, video and sound

[API index](../implementation-api.md) · [Events](lookup.md#events-and-numeric-attributes) · [Attributes](lookup.md#script-attributes) · [Hacks](../implementation-api.md#hacks) · [Quirks](../implementation-api.md#quirks)

Media loading, ranges, movie commands, cues and audio.

- [Asset writes and preloading](#asset-writes-and-preloading)
- [Animation range assignments](#animation-range-assignments)
- [Missing host animation range](#missing-host-animation-range)
- [Movie commands and ranges](#movie-commands-and-ranges)
- [Movie colors](#movie-colors)
- [Media cue ranges](#media-cue-ranges)
- [Sound activation](#sound-activation)
- [On-demand sound selection](#on-demand-sound-selection)

## Asset writes and preloading

Read image and mToon asset names. In v2 read mediasize from the cached image dimensions so the news layout can center its panel. The asset proxy supports direct replacement and chained Boolean asset.preload on cached media. True optimizes the cache. Rebind images or reset animation state on replacement. Image assignment retains the current top left and adopts the new media dimensions. Mark geometry dirty when dimensions change. [Restart attached Windows media](../media-lifecycle.md#assigning-the-same-media) on a successful repeat binding. Keep the logical mToon cel and restore the full range. Skip an unavailable frame. At the next forward step past the media, wrap a loop or pause without manufacturing a Last Cel. An explicitly stopped, unpaused mToon stays stopped. A paused restart keeps pause. On 1.x show even a previously visible element. On 2.0 signal the temporary visibility changes and restore the previous hidden state. Deliver First Cel after Show for animations even when the retained cel is above one. First bindings and inactive elements do not run this restart sequence.

**Regression** - World Broke BLUE and Mask, Album page graphics. Replace an asset, preload it and reject an unknown name without losing the current graphic.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [elements.cpp:1330](../../patches/engine/06-elements-and-rendering.patch#L230) | Changed | `bool ImageElement::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |
| [elements.cpp:1358](../../patches/engine/06-elements-and-rendering.patch#L254) | Added | `template<class T> struct AssetPreloadWriteProxy : DynamicValueWriteDiscardHelper` |
| [elements.cpp:1360](../../patches/engine/06-elements-and-rendering.patch#L256) | Added | `AssetPreloadWriteProxy`<br>`static MiniscriptInstructionOutcome write(MiniscriptThread *thread, const DynamicValue &value, void *objectRef, uintptr)` |
| [elements.cpp:1364](../../patches/engine/06-elements-and-rendering.patch#L260) | Added | `AssetPreloadWriteProxy`<br>`static MiniscriptInstructionOutcome refAttrib(MiniscriptThread *, DynamicValueWriteProxy &proxy, void *objectRef, uintptr, const Common::String &attrib)` |
| [elements.cpp:1373](../../patches/engine/06-elements-and-rendering.patch#L269) | Added | `MiniscriptInstructionOutcome ImageElement::scriptSetPreload(MiniscriptThread *thread, const DynamicValue &value)` |
| [elements.cpp:1955](../../patches/engine/06-elements-and-rendering.patch#L784) | Added | `MiniscriptInstructionOutcome MToonElement::finishAssetAssignment(MiniscriptThread *thread)` |
| [elements.h:305](../../patches/engine/06-elements-and-rendering.patch#L2049) | Added | `MToonElement`<br>`MiniscriptInstructionOutcome finishAssetAssignment(MiniscriptThread *thread)` |
| [runtime.cpp:10821](../../patches/engine/01-runtime.patch#L2860) | Added | `CORO_BEGIN_DEFINITION(VisualElement::RestartAssignedAssetCoroutine)` |
| [runtime.cpp:10803](../../patches/engine/01-runtime.patch#L2842) | Added | `bool VisualElement::canRestartAssignedAsset() const` |
| [runtime.cpp:10815](../../patches/engine/01-runtime.patch#L2854) | Added | `MiniscriptInstructionOutcome VisualElement::restartAssignedAsset(MiniscriptThread *thread, bool firstCel)` |
| [runtime.h:3041](../../patches/engine/01-runtime.patch#L3668) | Added | `VisualElement`<br>`struct RestartAssignedAssetCoroutine { CORO_DEFINE_RETURN_TYPE(void); CORO_DEFINE_PARAMS_3(VisualElement *, self, Runtime *, runtime, bool, firstCel); }` |
| [runtime.h:3039](../../patches/engine/01-runtime.patch#L3666) | Added | `VisualElement`<br>`bool canRestartAssignedAsset() const` |
| [runtime.h:3040](../../patches/engine/01-runtime.patch#L3667) | Added | `VisualElement`<br>`MiniscriptInstructionOutcome restartAssignedAsset(MiniscriptThread *thread, bool firstCel)` |
| [elements.cpp:1382](../../patches/engine/06-elements-and-rendering.patch#L278) | Added | `MiniscriptInstructionOutcome ImageElement::scriptSetAsset(MiniscriptThread *thread, const DynamicValue &value)` |
| [elements.cpp:1417](../../patches/engine/06-elements-and-rendering.patch#L314) | Changed | `MiniscriptInstructionOutcome ImageElement::writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &writeProxy, const Common::String &attrib)` |
| [elements.cpp:1865](../../patches/engine/06-elements-and-rendering.patch#L706) | Changed | `bool MToonElement::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |
| [elements.cpp:1902](../../patches/engine/06-elements-and-rendering.patch#L731) | Added | `MiniscriptInstructionOutcome MToonElement::scriptSetPreload(MiniscriptThread *thread, const DynamicValue &value)` |
| [elements.cpp:1911](../../patches/engine/06-elements-and-rendering.patch#L740) | Added | `MiniscriptInstructionOutcome MToonElement::scriptSetAsset(MiniscriptThread *thread, const DynamicValue &value)` |
| [elements.cpp:1978](../../patches/engine/06-elements-and-rendering.patch#L808) | Changed | `MiniscriptInstructionOutcome MToonElement::writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &result, const Common::String &attrib)` |
| [elements.h:199](../../patches/engine/06-elements-and-rendering.patch#L1992) | Added | `ImageElement`<br>`MiniscriptInstructionOutcome scriptSetAsset(MiniscriptThread *thread, const DynamicValue &value)` |
| [elements.h:222](../../patches/engine/06-elements-and-rendering.patch#L2008) | Added | `ImageElement`<br>`template<class T> friend struct AssetPreloadWriteProxy` |
| [elements.h:223](../../patches/engine/06-elements-and-rendering.patch#L2009) | Added | `ImageElement`<br>`MiniscriptInstructionOutcome scriptSetPreload(MiniscriptThread *thread, const DynamicValue &value)` |
| [elements.h:302](../../patches/engine/06-elements-and-rendering.patch#L2046) | Added | `MToonElement`<br>`template<class T> friend struct AssetPreloadWriteProxy` |
| [elements.h:303](../../patches/engine/06-elements-and-rendering.patch#L2047) | Added | `MToonElement`<br>`MiniscriptInstructionOutcome scriptSetPreload(MiniscriptThread *thread, const DynamicValue &value)` |
| [elements.h:306](../../patches/engine/06-elements-and-rendering.patch#L2050) | Added | `MToonElement`<br>`MiniscriptInstructionOutcome scriptSetAsset(MiniscriptThread *thread, const DynamicValue &value)` |

## Animation range assignments

Windows range writes order and clip the endpoints, move to the first cel in the authored direction and request a redraw, including repeated assignments. Windows 2.0 tries scalar values as marker names after the normal range, point and label forms. An unmatched scalar leaves playback alone and permits the next instruction. A numeric 1.0 is a different marker from integer 1. The lookup shares the case-insensitive, one-based endpoint conversion with cues.

**Regression** - [Bedroom buttons and Bathroom towel](../idle-and-owners.md#the-bedroom-buttons). Test a missing scalar, a matching string, a repeated interval, reversed endpoints and the independent Fairy Tale fallback.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [elements.cpp:2605](../../patches/engine/06-elements-and-rendering.patch#L1205) | Changed | `MiniscriptInstructionOutcome MToonElement::scriptSetRange(MiniscriptThread *thread, const DynamicValue &value)` |
| [elements.cpp:2674](../../patches/engine/06-elements-and-rendering.patch#L1231) | Changed | `MiniscriptInstructionOutcome MToonElement::scriptSetRangeTyped(MiniscriptThread *thread, const IntRange &intRangeRef)` |
| [elements.cpp:2395](../../patches/engine/06-elements-and-rendering.patch#L1037) | Added | `bool MToonElement::findFrameRange(const Common::String &name, int32 &first, int32 &last) const` |
| [elements.h:315](../../patches/engine/06-elements-and-rendering.patch#L2058) | Added | `MToonElement`<br>`bool findFrameRange(const Common::String &name, int32 &first, int32 &last) const` |
| [elements.h:245](../../patches/engine/06-elements-and-rendering.patch#L2030) | Added | `MToonElement`<br>`bool resolveMediaMarkerRange(const Label &label, int32 &first, int32 &last) const override` |

## Missing host animation range

Install the Windows Fairy Tale range lookup on that boot ID only. Prefer real labels. On a miss, consult the scoped alias. Windows accepts a known group-3 label with no matching marker without moving the animation. Unknown project labels and absent metadata still fail. See [the ID lookup](../labels-and-numbers.md#a-real-label-with-no-marker).

**Regression** - Open Set Builder and check the host requests chesttap. Leave unrelated unknown ranges unresolved.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [elements.cpp:2733](../../patches/engine/06-elements-and-rendering.patch#L1293) | Changed | `MiniscriptInstructionOutcome MToonElement::scriptSetRangeTyped(MiniscriptThread *thread, const Label &label)` |
| [hacks.cpp:85](../../patches/engine/07-game-quirks.patch#L21) | Added | `HackSuites`<br>`void addFairyTaleQuirks(const MTropolisGameDescription &desc, Hacks &hacks)` |
| [hacks.h:58](../../patches/engine/07-game-quirks.patch#L244) | Added | `GameQuirks`<br>`const char *(*rangeAlias)(uint32, const Common::String &) = nullptr` |
| [hacks.h:112](../../patches/engine/07-game-quirks.patch#L272) | Added | `HackSuites`<br>`void addFairyTaleQuirks(const MTropolisGameDescription &desc, Hacks &hacks)` |

## Movie commands and ranges

Expose asset by name. Resolve the new movie, reset playback and reactivate when needed. Route range.start and range.end to their respective setters and return Continue. Notify Stop on the stop path.

**Regression** - World Broke movie transitions. Swap the clip, change range.end and check that a Stop listener fires.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [elements.cpp:564](../../patches/engine/06-elements-and-rendering.patch#L55) | Changed | `bool MovieElement::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |
| [elements.cpp:589](../../patches/engine/06-elements-and-rendering.patch#L70) | Changed | `MiniscriptInstructionOutcome MovieElement::writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &result, const Common::String &attrib)` |
| [elements.cpp:610](../../patches/engine/06-elements-and-rendering.patch#L82) | Changed | `CORO_BEGIN_DEFINITION(MovieElement::MovieElementConsumeCommandCoroutine)` |
| [elements.cpp:1105](../../patches/engine/06-elements-and-rendering.patch#L156) | Added | `MiniscriptInstructionOutcome MovieElement::scriptSetAsset(MiniscriptThread *thread, const DynamicValue &value)` |
| [elements.cpp:1209](../../patches/engine/06-elements-and-rendering.patch#L201) | Changed | `MiniscriptInstructionOutcome MovieElement::scriptRangeWriteRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &result, const Common::String &attrib)` |
| [elements.h:145](../../patches/engine/06-elements-and-rendering.patch#L1984) | Added | `MovieElement`<br>`MiniscriptInstructionOutcome scriptSetAsset(MiniscriptThread *thread, const DynamicValue &value)` |

## Movie colors

Request QuickTime dithering to the indexed project palette when necessary. On indexed output [match movie colors](../windows-streams.md#movie-colors) by RGB. Return false for missing, identical or incompatible tables. A true result supplies a complete index permutation for a scratch frame. Preserve decoder references.

**Regression** - World Broke. Compare black and white in d165, then play a movie with a different palette.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [elements.cpp:671](../../patches/engine/06-elements-and-rendering.patch#L90) | Changed | `void MovieElement::activate()` |
| [elements.cpp:836](../../patches/engine/06-elements-and-rendering.patch#L133) | Changed | `void MovieElement::render(Window *window)` |
| [elements.cpp:813](../../patches/engine/06-elements-and-rendering.patch#L105) | Added | `static bool buildMoviePaletteMap(const byte *src, const byte *dst, byte *map)` |

## Media cue ranges

Allow a single marker to supply both endpoints. Resolve an mToon label case-insensitively against frame range names, convert zero-based bounds to one-based cels and check cues at playback boundaries. In Windows reverse playback, count down from an out-of-bounds logical cel after switching media. Suppress First Cel on simple reentry. Windows 1.x sends First Cel on Play and skips clock advancement for equal endpoints. In Windows 2.0 a multi-cel range sends First Cel when leaving its initial cel, before Last Cel on a two-cel step. For a one-cel loop the first due poll sends Last Cel. Later polls send First then Last without advancing the deadline. A nonlooping one-cel range sends Last then Pause. See [the tick controls](../media-lifecycle.md#counting-backwards) and [the outer loop](../idle-and-owners.md#the-idle-loop).

**Regression** - World Broke animation sequences. Check a one-cel marker and a named range at entry, exit and loop. Run check-media-restart.py with reverse, loop, deadline and non-Windows controls.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [runtime.h:2797](../../patches/engine/01-runtime.patch#L3591) | Added | `Element`<br>`virtual bool resolveMediaMarkerRange(const Label &label, int32 &first, int32 &last) const` |
| [plugin/standard.cpp:377](../../patches/engine/03-modifiers-and-saves.patch#L742) | Changed | `Standard`<br>`VThreadState MediaCueMessengerModifier::consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg)` |
| [elements.cpp:2387](../../patches/engine/06-elements-and-rendering.patch#L1029) | Added | `bool MToonElement::resolveMediaMarkerRange(const Label &label, int32 &first, int32 &last) const` |
| [elements.cpp:2408](../../patches/engine/06-elements-and-rendering.patch#L1056) | Changed | `void MToonElement::playMedia(Runtime *runtime, Project *project)` |
| [elements.h:328](../../patches/engine/06-elements-and-rendering.patch#L2066) | Added | `MToonElement`<br>`bool _singleCelLoopStarted` |
| [elements.cpp:2768](../../patches/engine/06-elements-and-rendering.patch#L1314) | Changed | `void MToonElement::onPauseStateChanged()` |
| [elements.cpp:2773](../../patches/engine/06-elements-and-rendering.patch#L1322) | Changed | `MiniscriptInstructionOutcome MToonElement::scriptSetRate(MiniscriptThread *thread, const DynamicValue &value)` |
| [elements.cpp:2548](../../patches/engine/06-elements-and-rendering.patch#L1156) | Changed | `MiniscriptInstructionOutcome MToonElement::scriptSetCel(MiniscriptThread *thread, const DynamicValue &value)` |

## Sound activation

Avoid starting unpaused sounds just because a lookup loaded their scene. Active autoplay remains responsible for Play.

**Regression** - Album dormant pages. Verify a hot lookup adds no audio.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [elements.cpp:3447](../../patches/engine/06-elements-and-rendering.patch#L1937) | Changed | `bool SoundElement::load(ElementLoaderContext &context, const Data::SoundElement &data)` |

## On-demand sound selection

Resolve a catalogued sound on assignment even if its stream has yet to load. Reject a missing or mistyped asset.

**Regression** - Start Trivia and verify the question sound loads before the answers.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [elements.cpp:3737](../../patches/engine/06-elements-and-rendering.patch#L1972) | Changed | `MiniscriptInstructionOutcome SoundElement::scriptSetAsset(MiniscriptThread *thread, const DynamicValue &value)` |
| [runtime.cpp:9179](../../patches/engine/01-runtime.patch#L2506) | Changed | `void Project::forceLoadAsset(uint32 assetID, Common::Array<Common::SharedPtr<Asset> > &outHoldAssets)` |

[API index](../implementation-api.md) · [Events](lookup.md#events-and-numeric-attributes) · [Attributes](lookup.md#script-attributes) · [Hacks](../implementation-api.md#hacks) · [Quirks](../implementation-api.md#quirks)

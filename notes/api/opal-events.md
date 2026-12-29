# Opal · Encounters and news

[API index](../implementation-api.md) · [Events](lookup.md#events-and-numeric-attributes) · [Attributes](lookup.md#script-attributes) · [Hacks](../implementation-api.md#hacks) · [Quirks](../implementation-api.md#quirks)

Event panels, scripting, outcomes, delayed news and the Saga.

- [Opal encounter preview](#opal-encounter-preview)
- [Opal encounter panels](#opal-encounter-panels)
- [Opal encounter setup](#opal-encounter-setup)
- [Opal encounter effects](#opal-encounter-effects)
- [Opal nested encounters](#opal-nested-encounters)
- [Opal partial random events and referrals](#opal-partial-random-events-and-referrals)
- [Opal triggers and news](#opal-triggers-and-news)
- [Opal fractional news effects](#opal-fractional-news-effects)
- [Opal interactive news](#opal-interactive-news)
- [Opal script variables](#opal-script-variables)
- [Opal set iteration](#opal-set-iteration)
- [Opal in-memory Saga](#opal-in-memory-saga)
- [Graphic overlays and Mercury timers](#graphic-overlays-and-mercury-timers)

## Opal encounter preview

Read one counted OSL program from a random proposal or boot_param. Run bounded setup and selected answer paths on a copy. Handle static text, layout, active choices, partial advice, integer morale tests, two demographic increments and queued triggers. Commit supported changes and queue the original author messages. Sound elements expose catalog names to v2. An [unassigned sound](../maisy.md#the-silent-reveal) returns null. Text labels expose fallback line height. See [supported paths](../king-of-dragon-pass.md#encounter-playtest).

**Regression** - King of Dragon Pass. Request 646, compare both adoption outcomes, ask a question then decline. Unsupported responses must leave population unchanged.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [elements.cpp:3465](../../patches/engine/06-elements-and-rendering.patch#L1948) | Changed | `bool SoundElement::readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib)` |
| [plugin/opal.cpp:2935](../../patches/engine/10-opal.patch#L3112) | Added | `Opal::Campaign`<br>`Encounter encounter` |
| [plugin/opal.cpp:2937](../../patches/engine/10-opal.patch#L3114) | Added | `Opal::Campaign`<br>`bool pending = false` |
| [plugin/opal.cpp:2938](../../patches/engine/10-opal.patch#L3115) | Added | `Opal::Campaign`<br>`int preview = 0` |
| [plugin/opal.cpp:6453](../../patches/engine/10-opal.patch#L6630) | Added | `Opal::Component`<br>`MiniscriptInstructionOutcome respond(MiniscriptThread *thread, const DynamicValue &value)` |
| [plugin/opal.cpp:307](../../patches/engine/10-opal.patch#L484) | Added | `Opal`<br>`struct Encounter` |
| [plugin/opal.cpp:637](../../patches/engine/10-opal.patch#L814) | Added | `Opal::Encounter`<br>`struct Advice { uint32 mask; uint level; uint type; uint ref; uint recommended; }` |
| [plugin/opal.cpp:374](../../patches/engine/10-opal.patch#L551) | Added | `Opal::Encounter`<br>`struct Choice { uint16 target; uint number; Common::String label; }` |
| [plugin/opal.cpp:644](../../patches/engine/10-opal.patch#L821) | Added | `Opal::Encounter`<br>`Common::Array<Advice> advice` |
| [plugin/opal.cpp:648](../../patches/engine/10-opal.patch#L825) | Added | `Opal::Encounter`<br>`void assignAdvice(const Council &ringCouncil)` |
| [plugin/opal.cpp:624](../../patches/engine/10-opal.patch#L801) | Added | `Opal::Encounter`<br>`int childDelta = 0` |
| [plugin/opal.cpp:625](../../patches/engine/10-opal.patch#L802) | Added | `Opal::Encounter`<br>`int farmerDelta = 0` |
| [plugin/opal.cpp:2820](../../patches/engine/10-opal.patch#L2997) | Added | `Opal::Encounter`<br>`static int height(const Common::String &text, int width)` |
| [plugin/opal.cpp:381](../../patches/engine/10-opal.patch#L558) | Added | `Opal::Encounter`<br>`Common::String picture, music, caption, history` |
| [plugin/opal.cpp:382](../../patches/engine/10-opal.patch#L559) | Added | `Opal::Encounter`<br>`int id = 0` |
| [plugin/opal.cpp:1170](../../patches/engine/10-opal.patch#L1347) | Added | `Opal::Encounter`<br>`bool load(int number)` |
| [plugin/opal.cpp:623](../../patches/engine/10-opal.patch#L800) | Added | `Opal::Encounter`<br>`int morale[3] = {}` |
| [plugin/opal.cpp:622](../../patches/engine/10-opal.patch#L799) | Added | `Opal::Encounter`<br>`Common::String outcome` |
| [plugin/opal.cpp:2827](../../patches/engine/10-opal.patch#L3004) | Added | `Opal::Encounter`<br>`bool read(DynamicValue &result, const Common::String &attrib, int index) const` |
| [plugin/opal.cpp:1195](../../patches/engine/10-opal.patch#L1372) | Added | `Opal::Encounter`<br>`bool readText(uint ref, Common::String &out)` |
| [plugin/opal.cpp:646](../../patches/engine/10-opal.patch#L823) | Added | `Opal::Encounter`<br>`uint recommendations[7] = {}` |
| [plugin/opal.cpp:609](../../patches/engine/10-opal.patch#L786) | Added | `Opal::Encounter`<br>`int response = 0` |
| [plugin/opal.cpp:610](../../patches/engine/10-opal.patch#L787) | Added | `Opal::Encounter`<br>`int resultCode = 0` |
| [plugin/opal.cpp:1720](../../patches/engine/10-opal.patch#L1897) | Added | `Opal::Encounter`<br>`bool run(uint pc, Common::RandomSource *random = nullptr)` |
| [plugin/opal.cpp:645](../../patches/engine/10-opal.patch#L822) | Added | `Opal::Encounter`<br>`Common::String speech[7]` |
| [plugin/opal.cpp:383](../../patches/engine/10-opal.patch#L560) | Added | `Opal::Encounter`<br>`int variant = 0` |
| [plugin/opal.cpp:379](../../patches/engine/10-opal.patch#L556) | Added | `Opal::Encounter`<br>`Common::Array<uint16> words` |

## Opal encounter panels

Pause an assignment and retain the original response state and clan selection. Resume with a bounded number, an owned treasure ID or the sum of cattle and goods. Charge a sacrifice once and let the script deduct gifts. Remove a treasure only on explicit loss. Discard failed response changes before offering another choice.

**Regression** - King of Dragon Pass. Compare [lending a treasure and offering cattle](../king-of-dragon-pass.md#repeating-the-visits).

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:2936](../../patches/engine/10-opal.patch#L3113) | Added | `Opal::Campaign`<br>`Common::SharedPtr<Encounter> beforePicker` |
| [plugin/opal.cpp:698](../../patches/engine/10-opal.patch#L875) | Added | `Opal::Encounter`<br>`int lostTreasure = 0` |
| [plugin/opal.cpp:416](../../patches/engine/10-opal.patch#L593) | Added | `Opal::Encounter`<br>`int minimum = 1` |
| [plugin/opal.cpp:697](../../patches/engine/10-opal.patch#L874) | Added | `Opal::Encounter`<br>`Common::Array<int> owned` |
| [plugin/opal.cpp:419](../../patches/engine/10-opal.patch#L596) | Added | `Opal::Encounter`<br>`uint pickerTarget = 0, personTarget = 0` |
| [plugin/opal.cpp:418](../../patches/engine/10-opal.patch#L595) | Added | `Opal::Encounter`<br>`int savedSelection = 0` |

## Opal encounter setup

Resolve the home population, third offering stock and temple mask. Use the clan tag for attitude reads and writes, including factions outside the trading list. Skip a recognized unsupported advice test only when its optional arm consists of a single advice record.

**Regression** - King of Dragon Pass. [The three hunter encounters](../king-of-dragon-pass.md#three-visits-from-the-hunters) each open with five choices.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:2991](../../patches/engine/10-opal.patch#L3168) | Added | `Opal::Campaign`<br>`int offerings = 0` |
| [plugin/opal.cpp:726](../../patches/engine/10-opal.patch#L903) | Added | `Opal::Encounter`<br>`int *attitudeFor(uint token)` |
| [plugin/opal.cpp:722](../../patches/engine/10-opal.patch#L899) | Added | `Opal::Encounter`<br>`int offerings = 0` |
| [plugin/opal.cpp:1679](../../patches/engine/10-opal.patch#L1856) | Added | `Opal::Encounter`<br>`bool omitAdvice(uint &pc) const` |
| [plugin/opal.cpp:724](../../patches/engine/10-opal.patch#L901) | Added | `Opal::Encounter`<br>`Common::HashMap<int, int> otherAttitudes` |
| [plugin/opal.cpp:417](../../patches/engine/10-opal.patch#L594) | Added | `Opal::Encounter`<br>`int population = 0` |
| [plugin/opal.cpp:699](../../patches/engine/10-opal.patch#L876) | Added | `Opal::Encounter`<br>`uint32 temples = 0` |

## Opal encounter effects

Select available worshippers, score the council for Custom and leadership and stage changes to the sick population until the response completes.

**Regression** - King of Dragon Pass. [The haunting and the well](../king-of-dragon-pass.md#four-more-encounters-and-two-timers).

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:340](../../patches/engine/10-opal.patch#L517) | Added | `Opal::Encounter`<br>`int devotee(uint32 mask, Common::RandomSource &random) const` |
| [plugin/opal.cpp:314](../../patches/engine/10-opal.patch#L491) | Added | `Opal::Encounter`<br>`int illness = 0` |
| [plugin/opal.cpp:452](../../patches/engine/10-opal.patch#L629) | Added | `Opal::Encounter`<br>`int leadershipBonus = 0` |
| [plugin/opal.cpp:354](../../patches/engine/10-opal.patch#L531) | Added | `Opal::Encounter`<br>`int ringCustom(int *leader = nullptr) const` |

## Opal nested encounters

Keep subject gender and caller positions inside a scene. Rebuild response lists in place. Resolve a deferred choice-free result on Continue, or commit a terminal reward on initialize. Dispatch the next quest through the shipped result messages.

**Regression** - King of Dragon Pass. Compare [two kinds of Proceed](../king-of-dragon-pass.md#two-kinds-of-proceed) and repeat the poem submenu.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:6558](../../patches/engine/10-opal.patch#L6735) | Added | `Opal::Component`<br>`MiniscriptInstructionOutcome finishResponse(MiniscriptThread *thread, Encounter &trial, bool supported, bool resume, const Common::RandomSource &probe)` |
| [plugin/opal.cpp:6431](../../patches/engine/10-opal.patch#L6608) | Added | `Opal::Component`<br>`MiniscriptInstructionOutcome startScene(MiniscriptThread *, const DynamicValue &value)` |
| [plugin/opal.cpp:616](../../patches/engine/10-opal.patch#L793) | Added | `Opal::Encounter`<br>`bool autoAdvance = false` |
| [plugin/opal.cpp:613](../../patches/engine/10-opal.patch#L790) | Added | `Opal::Encounter`<br>`int lastGender = 0` |
| [plugin/opal.cpp:612](../../patches/engine/10-opal.patch#L789) | Added | `Opal::Encounter`<br>`Common::String parentPrompt` |
| [plugin/opal.cpp:611](../../patches/engine/10-opal.patch#L788) | Added | `Opal::Encounter`<br>`bool rebuilt = false` |
| [plugin/opal.cpp:701](../../patches/engine/10-opal.patch#L878) | Added | `Opal::Encounter`<br>`Common::Array<uint> returnPCs` |
| [plugin/opal.cpp:615](../../patches/engine/10-opal.patch#L792) | Added | `Opal::Encounter`<br>`bool terminal = false` |

## Opal partial random events and referrals

Compare integer operands for equality, inequality, greater, less, at least or at most (830–835). A response may [roll against a computed threshold](../king-of-dragon-pass.md#the-kittens-and-the-plow). Resolve DC00 in a news speaker expression with the same estimated war leader as in an assignment. Evaluate supported directory conditions, reject repeats and cooldowns, and require a working exit before opening an event. Suspend the clan prompt and resume with the selected ID for the name and opinion. Commit goods only on success. See [the tested subset](../king-of-dragon-pass.md#random-encounters).

**Regression** - King of Dragon Pass. Run seeds 93 and 839 without boot_param. Check Greenwing in Saga and goods falling from 140 to 138.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:2968](../../patches/engine/10-opal.patch#L3145) | Added | `Opal::Campaign`<br>`int chooseRandom(Encounter &state)` |
| [plugin/opal.cpp:2943](../../patches/engine/10-opal.patch#L3120) | Added | `Opal::Campaign`<br>`Common::Array<uint16> conditions` |
| [plugin/opal.cpp:2944](../../patches/engine/10-opal.patch#L3121) | Added | `Opal::Campaign`<br>`Common::Array<uint16> cooldowns` |
| [plugin/opal.cpp:2939](../../patches/engine/10-opal.patch#L3116) | Added | `Opal::Campaign`<br>`int lastRandom = 0` |
| [plugin/opal.cpp:2947](../../patches/engine/10-opal.patch#L3124) | Added | `Opal::Campaign`<br>`void loadDirectory()` |
| [plugin/opal.cpp:2940](../../patches/engine/10-opal.patch#L3117) | Added | `Opal::Campaign`<br>`int requestedAt = -1` |
| [plugin/opal.cpp:2941](../../patches/engine/10-opal.patch#L3118) | Added | `Opal::Campaign`<br>`Common::RandomSource sceneRandom{"opal-scenes"}` |
| [plugin/opal.cpp:2945](../../patches/engine/10-opal.patch#L3122) | Added | `Opal::Campaign`<br>`Common::Array<uint16> visits` |
| [plugin/opal.cpp:384](../../patches/engine/10-opal.patch#L561) | Added | `Opal::Encounter`<br>`struct Neighbor { int id; int attitude; int tradePenalty; int tribute; int favors; bool allied; bool feuding; bool trading; bool marked; int type, kind, strength; int traits[4] = {}; int herd = 0, allocation = 0, population = 0; Common::String name, plural, chief; int chiefGender = 0; }` |
| [plugin/opal.cpp:695](../../patches/engine/10-opal.patch#L872) | Added | `Opal::Encounter`<br>`int cattle = 0` |
| [plugin/opal.cpp:941](../../patches/engine/10-opal.patch#L1118) | Added | `Opal::Encounter`<br>`static bool compareNumbers(uint op, int a, int b)` |
| [plugin/opal.cpp:954](../../patches/engine/10-opal.patch#L1131) | Added | `Opal::Encounter`<br>`bool condition(const Common::Array<uint16> &code, uint &pc, bool &pass, uint depth = 0)` |
| [plugin/opal.cpp:696](../../patches/engine/10-opal.patch#L873) | Added | `Opal::Encounter`<br>`int cooldown = 0x7fff` |
| [plugin/opal.cpp:693](../../patches/engine/10-opal.patch#L870) | Added | `Opal::Encounter`<br>`int goods = 0` |
| [plugin/opal.cpp:1135](../../patches/engine/10-opal.patch#L1312) | Added | `Opal::Encounter`<br>`bool hasExit(const Common::RandomSource &random) const` |
| [plugin/opal.cpp:400](../../patches/engine/10-opal.patch#L577) | Added | `Opal::Encounter`<br>`Common::Array<Neighbor> neighbors` |
| [plugin/opal.cpp:401](../../patches/engine/10-opal.patch#L578) | Added | `Opal::Encounter`<br>`Common::String prompt` |
| [plugin/opal.cpp:402](../../patches/engine/10-opal.patch#L579) | Added | `Opal::Encounter`<br>`uint resumePC = 0` |
| [plugin/opal.cpp:793](../../patches/engine/10-opal.patch#L970) | Added | `Opal::Encounter`<br>`bool scalar(uint token, int &number)` |
| [plugin/opal.cpp:431](../../patches/engine/10-opal.patch#L608) | Added | `Opal::Encounter`<br>`int32 selected = 0` |
| [plugin/opal.cpp:433](../../patches/engine/10-opal.patch#L610) | Added | `Opal::Encounter`<br>`Neighbor *selectedClan()` |
| [plugin/opal.cpp:694](../../patches/engine/10-opal.patch#L871) | Added | `Opal::Encounter`<br>`int thanes = 0` |
| [plugin/opal.cpp:789](../../patches/engine/10-opal.patch#L966) | Added | `Opal::Encounter`<br>`const int32 *variables = nullptr` |

## Opal triggers and news

Stage variable writes, rewards and departures. Queue signed delays by deadline, oldest due first. On news initialization apply supported arithmetic, magic and companion loss once. A terminal quest can also [remove a fallen participant](../king-of-dragon-pass.md#the-last-roll) on initialization. Keep the ID, release the seat, clear wounds and mark status 17. Royal succession remains separate. See [travelers](../king-of-dragon-pass.md#travelers-and-news).

**Regression** - King of Dragon Pass. Preview 476 answer five for immediate 477. Advance the test clock to the escort deadline and check four magic gained for seven warriors.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:3062](../../patches/engine/10-opal.patch#L3239) | Added | `Opal::Campaign`<br>`int due(int when)` |
| [plugin/opal.cpp:3045](../../patches/engine/10-opal.patch#L3222) | Added | `Opal::Campaign`<br>`void schedule(const Encounter::Trigger &request)` |
| [plugin/opal.cpp:2989](../../patches/engine/10-opal.patch#L3166) | Added | `Opal::Campaign`<br>`Common::Array<Encounter::Trigger> scheduled` |
| [plugin/opal.cpp:6597](../../patches/engine/10-opal.patch#L6774) | Added | `Opal::Component`<br>`void commitResponse(Encounter &trial)` |
| [plugin/opal.cpp:626](../../patches/engine/10-opal.patch#L803) | Added | `Opal::Encounter`<br>`struct Trigger { int id; int delay; uint sequence; bool raw; Trigger(int scene = 0, int when = 0, uint order = 0, bool rawTicks = false) : id(scene), delay(when), sequence(order), raw(rawTicks) {} }` |
| [plugin/opal.cpp:411](../../patches/engine/10-opal.patch#L588) | Added | `Opal::Encounter`<br>`int casualty = 0` |
| [plugin/opal.cpp:413](../../patches/engine/10-opal.patch#L590) | Added | `Opal::Encounter`<br>`bool news = false` |
| [plugin/opal.cpp:1387](../../patches/engine/10-opal.patch#L1564) | Added | `Opal::Encounter`<br>`bool number(uint &pc, int &v, uint depth = 0, Common::RandomSource *dice = nullptr)` |
| [plugin/opal.cpp:412](../../patches/engine/10-opal.patch#L589) | Added | `Opal::Encounter`<br>`int speaker = 0` |
| [plugin/opal.cpp:634](../../patches/engine/10-opal.patch#L811) | Added | `Opal::Encounter`<br>`Common::Array<Trigger> triggers` |
| [plugin/opal.cpp:636](../../patches/engine/10-opal.patch#L813) | Added | `Opal::Encounter`<br>`Common::HashMap<uint, int> writes` |

## Opal fractional news effects

Keep a fractional word alongside the floored campaign variable. Stage a fractional subtraction with borrow in the news evaluation and commit the remainder with its whole part. The kingship field accepts only the floored result.

**Regression** - King of Dragon Pass. Check the [starvation report](../king-of-dragon-pass.md#when-the-grain-runs-out) and the stockpile after dismissal.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:3181](../../patches/engine/10-opal.patch#L3358) | Added | `Opal::Campaign`<br>`uint16 fractions[1411] = {}` |
| [plugin/opal.cpp:790](../../patches/engine/10-opal.patch#L967) | Added | `Opal::Encounter`<br>`const uint16 *fractions = nullptr` |
| [plugin/opal.cpp:427](../../patches/engine/10-opal.patch#L604) | Added | `Opal::Encounter`<br>`int kingship = 0` |
| [plugin/opal.cpp:791](../../patches/engine/10-opal.patch#L968) | Added | `Opal::Encounter`<br>`Common::HashMap<uint, uint16> remainders` |

## Opal interactive news

Preserve an intercepted order while the trader bargains, fights, protects the load or abandons it. Charge losses against the escort without replacement. Settle only the lost cargo or toll with the raider. Requeue surviving cargo once, bypassing a second interception. Continue after a final result finishes the scene. Measure newsResponseH at width 244.

**Regression** - King of Dragon Pass. [Protect the goods](../king-of-dragon-pass.md#the-interrupted-order) and compare the receipt with the original load.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:3520](../../patches/engine/10-opal.patch#L3697) | Added | `Opal::Campaign`<br>`void escortLoss(Encounter &r, int count, bool wound)` |
| [plugin/opal.cpp:3433](../../patches/engine/10-opal.patch#L3610) | Added | `Opal::Campaign`<br>`Caravan interrupted = {}` |
| [plugin/opal.cpp:3487](../../patches/engine/10-opal.patch#L3664) | Added | `Opal::Campaign`<br>`void prepareAmbush(const Caravan &c, Encounter &r, int attacker)` |
| [plugin/opal.cpp:3546](../../patches/engine/10-opal.patch#L3723) | Added | `Opal::Campaign`<br>`void resolveAmbush(Encounter &r, int action)` |
| [plugin/opal.cpp:1150](../../patches/engine/10-opal.patch#L1327) | Added | `Opal::Encounter`<br>`int opposition = 0` |

## Opal script variables

Convert the incoming value to an integer, tag slots 33, 99 and 100 as clan references, clear the fractional remainder and store in the checked campaign slot. The open escort picker keeps its pending guard counts until confirmation.

**Regression** - King of Dragon Pass. [Mission setup](../king-of-dragon-pass.md#the-mission-button) writes through SceneServer.oslVariable. Negative six submits a [barter order](../king-of-dragon-pass.md#a-caravan-comes-home).

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:5521](../../patches/engine/10-opal.patch#L5698) | Added | `Opal`<br>`struct VariableWrite : DynamicValueWriteIntegerHelper<int32>` |
| [plugin/opal.cpp:5522](../../patches/engine/10-opal.patch#L5699) | Added | `Opal::VariableWrite`<br>`static MiniscriptInstructionOutcome write(MiniscriptThread *thread, const DynamicValue &value, void *objectRef, uintptr slot)` |

## Opal set iteration

Snapshot a group when entering a loop. Assign its next one-based member to the iterator before each call and unwind to the same caller after the final member.

**Regression** - King of Dragon Pass. [Counting clans](../king-of-dragon-pass.md#hunting-with-greenwing) after each agreement.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:702](../../patches/engine/10-opal.patch#L879) | Added | `Opal::Encounter`<br>`struct Loop { uint depth, resume, target, key; uint64 members; int tag; }` |
| [plugin/opal.cpp:710](../../patches/engine/10-opal.patch#L887) | Added | `Opal::Encounter`<br>`Common::Array<Loop> loops` |
| [plugin/opal.cpp:711](../../patches/engine/10-opal.patch#L888) | Added | `Opal::Encounter`<br>`uint nextMember()` |

## Opal in-memory Saga

Load Ancient Lore and 1329 from default.Opal.txt. Append successful encounter history by year. Expose a carriage-return year index, page text and estimated page height. No file writes.

**Regression** - King of Dragon Pass. Compare the referral and adoption entries for 1330. Select Lore.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:4177](../../patches/engine/10-opal.patch#L4354) | Added | `Opal::Campaign`<br>`void appendHistory(int year, const Common::String &paragraph)` |
| [plugin/opal.cpp:4174](../../patches/engine/10-opal.patch#L4351) | Added | `Opal::Campaign`<br>`static const int kFirstYear = 1328` |
| [plugin/opal.cpp:4175](../../patches/engine/10-opal.patch#L4352) | Added | `Opal::Campaign`<br>`Common::Array<Common::String> saga` |

## Graphic overlays and Mercury timers

Let a modifier paint inside an empty graphic or over a scrolled image after the blit. TransMod clips and scrolls rows. Repeater schedules the serialized messenger with an initial delay, interval and cancellation event. See [the arrows](../king-of-dragon-pass.md#from-a-word-in-the-file-to-a-name-on-screen).

**Regression** - King of Dragon Pass. Scroll six rows, release and verify Greenwing stays in row two and matches the selected details.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [elements.cpp:95](../../patches/engine/06-elements-and-rendering.patch#L40) | Changed | `void GraphicElement::render(Window *window)` |
| [plugin/opal.cpp:6956](../../patches/engine/10-opal.patch#L7133) | Added | `Opal::Component`<br>`int32 _color = 0` |
| [plugin/opal.cpp:6952](../../patches/engine/10-opal.patch#L7129) | Added | `Opal::Component`<br>`uint _delay = 0, _interval = 0` |
| [plugin/opal.cpp:6953](../../patches/engine/10-opal.patch#L7130) | Added | `Opal::Component`<br>`bool _initial = false` |
| [plugin/opal.cpp:6957](../../patches/engine/10-opal.patch#L7134) | Added | `Opal::Component`<br>`int _scroll = 0` |
| [plugin/opal.cpp:6950](../../patches/engine/10-opal.patch#L7127) | Added | `Opal::Component`<br>`MessengerSendSpec _send` |
| [plugin/opal.cpp:6949](../../patches/engine/10-opal.patch#L7126) | Added | `Opal::Component`<br>`Event _start, _stop` |
| [plugin/opal.cpp:6954](../../patches/engine/10-opal.patch#L7131) | Added | `Opal::Component`<br>`Common::String _text` |
| [plugin/opal.cpp:6951](../../patches/engine/10-opal.patch#L7128) | Added | `Opal::Component`<br>`Common::SharedPtr<ScheduledEvent> _timer` |
| [plugin/opal.cpp:6958](../../patches/engine/10-opal.patch#L7135) | Added | `Opal::Component`<br>`bool _wrap = true` |
| [plugin/opal.cpp:5644](../../patches/engine/10-opal.patch#L5821) | Added | `Opal::Component`<br>`bool drawGraphic(Window *window, const Common::Rect &bounds, const Common::Point &offset) const override` |
| [plugin/opal.cpp:5565](../../patches/engine/10-opal.patch#L5742) | Added | `Opal::Component`<br>`void linkInternalReferences(ObjectLinkingScope *scope) override` |
| [plugin/opal.cpp:6697](../../patches/engine/10-opal.patch#L6874) | Added | `Opal::Component`<br>`void prepareEncounter(int next)` |
| [plugin/opal.cpp:5602](../../patches/engine/10-opal.patch#L5779) | Added | `Opal::Component`<br>`void repeat(Runtime *runtime)` |
| [plugin/opal.cpp:5570](../../patches/engine/10-opal.patch#L5747) | Added | `Opal::Component`<br>`void visitInternalReferences(IStructuralReferenceVisitor *visitor) override` |
| [plugin/opal.cpp:5575](../../patches/engine/10-opal.patch#L5752) | Added | `Opal::Component`<br>`~Component() override` |
| [plugin/opal.cpp:5426](../../patches/engine/10-opal.patch#L5603) | Added | `Opal::ComponentData`<br>`Data::PlugInTypeTaggedValue delay, interval, send, destination, initial` |
| [runtime.h:3175](../../patches/engine/01-runtime.patch#L3602) | Added | `Modifier`<br>`virtual bool drawGraphic(Window *, const Common::Rect &, const Common::Point &) const` |

[API index](../implementation-api.md) · [Events](lookup.md#events-and-numeric-attributes) · [Attributes](lookup.md#script-attributes) · [Hacks](../implementation-api.md#hacks) · [Quirks](../implementation-api.md#quirks)

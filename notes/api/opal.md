# Opal · Clan and seasons

[API index](../implementation-api.md) · [Events](lookup.md#events-and-numeric-attributes) · [Attributes](lookup.md#script-attributes) · [Hacks](../implementation-api.md#hacks) · [Quirks](../implementation-api.md#quirks)

Startup, founding a clan, population, food and annual decisions.

- [Opal startup](#opal-startup)
- [Opal founding snapshot and turns](#opal-founding-snapshot-and-turns)
- [Opal names](#opal-names)
- [Opal clan selection](#opal-clan-selection)
- [Opal council generation and advice](#opal-council-generation-and-advice)
- [Opal land and herd projections](#opal-land-and-herd-projections)
- [Opal hunting and clan state](#opal-hunting-and-clan-state)
- [Opal age cohorts and births](#opal-age-cohorts-and-births)
- [Opal markets and craft production](#opal-markets-and-craft-production)
- [Opal farming and rations](#opal-farming-and-rations)
- [Opal health changes](#opal-health-changes)
- [Opal temples](#opal-temples)
- [Opal Sacred Time comparison](#opal-sacred-time-comparison)
- [Opal Sacred Time allocations](#opal-sacred-time-allocations)
- [Opal annual duties](#opal-annual-duties)

## Opal startup

Register for the Windows boot ID. Check server events and Mercury record sizes. Expose the platform, session preferences, writable name and indexed letter codes. Read a shared campaign per kit. HotText revision 4 validates tagged data, fonts, colors, runs, links and trailer. Links and styled text are inactive.

**Regression** - King of Dragon Pass. Compare edited name to stockade label, then open and close the spiral controls.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:5537](../../patches/engine/10-opal.patch#L5714) | Added | `Opal`<br>`class Component : public Modifier` |
| [plugin/opal.cpp:6948](../../patches/engine/10-opal.patch#L7125) | Added | `Opal::Component`<br>`Common::String _type` |
| [plugin/opal.cpp:5583](../../patches/engine/10-opal.patch#L5760) | Added | `Opal::Component`<br>`VThreadState consumeMessage(Runtime *runtime, const Common::SharedPtr<MessageProperties> &msg) override` |
| [plugin/opal.cpp:6939](../../patches/engine/10-opal.patch#L7116) | Added | `Opal::Component`<br>`const char *debugGetTypeName() const override` |
| [plugin/opal.cpp:5607](../../patches/engine/10-opal.patch#L5784) | Added | `Opal::Component`<br>`void disable(Runtime *) override` |
| [plugin/opal.cpp:6947](../../patches/engine/10-opal.patch#L7124) | Added | `Opal::Component`<br>`const char *getDefaultName() const override` |
| [plugin/opal.cpp:5539](../../patches/engine/10-opal.patch#L5716) | Added | `Opal::Component`<br>`bool load(const PlugInModifierLoaderContext &context, const ComponentData &data)` |
| [plugin/opal.cpp:5801](../../patches/engine/10-opal.patch#L5978) | Added | `Opal::Component`<br>`bool readAttribute(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib) override` |
| [plugin/opal.cpp:6023](../../patches/engine/10-opal.patch#L6200) | Added | `Opal::Component`<br>`bool readAttributeIndexed(MiniscriptThread *thread, DynamicValue &result, const Common::String &attrib, const DynamicValue &index) override` |
| [plugin/opal.cpp:5577](../../patches/engine/10-opal.patch#L5754) | Added | `Opal::Component`<br>`bool respondsToEvent(const Event &evt) const override` |
| [plugin/opal.cpp:6942](../../patches/engine/10-opal.patch#L7119) | Added | `Opal::Component`<br>`Common::SharedPtr<Modifier> shallowClone() const override` |
| [plugin/opal.cpp:6798](../../patches/engine/10-opal.patch#L6975) | Added | `Opal::Component`<br>`MiniscriptInstructionOutcome writeRefAttribute(MiniscriptThread *thread, DynamicValueWriteProxy &result, const Common::String &attrib) override` |
| [plugin/opal.cpp:6906](../../patches/engine/10-opal.patch#L7083) | Added | `Opal::Component`<br>`MiniscriptInstructionOutcome writeRefAttributeIndexed(MiniscriptThread *thread, DynamicValueWriteProxy &result, const Common::String &attrib, const DynamicValue &index) override` |
| [plugin/opal.cpp:5423](../../patches/engine/10-opal.patch#L5600) | Added | `Opal`<br>`struct ComponentData : public Data::PlugInModifierData` |
| [plugin/opal.cpp:5425](../../patches/engine/10-opal.patch#L5602) | Added | `Opal::ComponentData`<br>`Data::PlugInTypeTaggedValue enableWhen, disableWhen` |
| [plugin/opal.cpp:5469](../../patches/engine/10-opal.patch#L5646) | Added | `Opal::ComponentData`<br>`Data::DataReadErrorCode load(PlugIn &, const Data::PlugInModifier &prefix, Data::DataReader &reader) override` |
| [plugin/opal.cpp:5424](../../patches/engine/10-opal.patch#L5601) | Added | `Opal::ComponentData`<br>`Common::String type` |
| [plugin/opal.cpp:6968](../../patches/engine/10-opal.patch#L7145) | Added | `Opal`<br>`class OpalPlugIn : public PlugIn` |
| [plugin/opal.cpp:6971](../../patches/engine/10-opal.patch#L7148) | Added | `Opal::OpalPlugIn`<br>`OpalPlugIn()` |
| [plugin/opal.cpp:6983](../../patches/engine/10-opal.patch#L7160) | Added | `Opal::OpalPlugIn`<br>`PlugInModifierFactory<Component, ComponentData> _factory` |
| [plugin/opal.cpp:6976](../../patches/engine/10-opal.patch#L7153) | Added | `Opal::OpalPlugIn`<br>`void registerModifiers(IPlugInModifierRegistrar *registrar) const override` |
| [plugin/opal.cpp:6994](../../patches/engine/10-opal.patch#L7171) | Added | `PlugIns`<br>`Common::SharedPtr<PlugIn> createOpal()` |
| [plugins.h:43](../../patches/engine/10-opal.patch#L7183) | Added | `PlugIns`<br>`Common::SharedPtr<PlugIn> createOpal()` |

## Opal founding snapshot and turns

Read the matched original default.Opal and plug-in tables. One kit owns the starting clan, ring slots, household counts, settlement cells, numeric OSL values and the eleven ticks per year. Apply part of the questionnaire on initialize. Advancing may prepare a random encounter but leaves future orders queued. AdvanceTurn runs the economy and commits the tick before evaluating any newly due program. See [the annual assessment](../king-of-dragon-pass.md#two-bills-in-one-winter). See [limitations](../king-of-dragon-pass.md#first-season).

**Regression** - King of Dragon Pass. Start with 773 people and allocate two points. Confirm a five point reserve in 1330 and two actions to Fire.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:2926](../../patches/engine/10-opal.patch#L3103) | Added | `Opal`<br>`struct Campaign` |
| [plugin/opal.cpp:3173](../../patches/engine/10-opal.patch#L3350) | Added | `Opal::Campaign`<br>`byte active[100] = {}` |
| [plugin/opal.cpp:3202](../../patches/engine/10-opal.patch#L3379) | Added | `Opal::Campaign`<br>`int32 allocated[12] = {}` |
| [plugin/opal.cpp:3211](../../patches/engine/10-opal.patch#L3388) | Added | `Opal::Campaign`<br>`int32 answers[10] = {}` |
| [plugin/opal.cpp:3172](../../patches/engine/10-opal.patch#L3349) | Added | `Opal::Campaign`<br>`byte blessings[100] = {}` |
| [plugin/opal.cpp:3212](../../patches/engine/10-opal.patch#L3389) | Added | `Opal::Campaign`<br>`byte buildings[21][21] = {}` |
| [plugin/opal.cpp:3176](../../patches/engine/10-opal.patch#L3353) | Added | `Opal::Campaign`<br>`int children = 0` |
| [plugin/opal.cpp:3203](../../patches/engine/10-opal.patch#L3380) | Added | `Opal::Campaign`<br>`int clanType = 0` |
| [plugin/opal.cpp:3209](../../patches/engine/10-opal.patch#L3386) | Added | `Opal::Campaign`<br>`int craftsmen = 0` |
| [plugin/opal.cpp:3208](../../patches/engine/10-opal.patch#L3385) | Added | `Opal::Campaign`<br>`int farmers = 0` |
| [plugin/opal.cpp:3193](../../patches/engine/10-opal.patch#L3370) | Added | `Opal::Campaign`<br>`Common::String forecast` |
| [plugin/opal.cpp:3205](../../patches/engine/10-opal.patch#L3382) | Added | `Opal::Campaign`<br>`int fort = 0` |
| [plugin/opal.cpp:3199](../../patches/engine/10-opal.patch#L3376) | Added | `Opal::Campaign`<br>`int goods = 0` |
| [plugin/opal.cpp:3177](../../patches/engine/10-opal.patch#L3354) | Added | `Opal::Campaign`<br>`int households[6][4] = {}` |
| [plugin/opal.cpp:3210](../../patches/engine/10-opal.patch#L3387) | Added | `Opal::Campaign`<br>`int hunters = 0` |
| [plugin/opal.cpp:3188](../../patches/engine/10-opal.patch#L3365) | Added | `Opal::Campaign`<br>`int32 innerPatrol = 0` |
| [plugin/opal.cpp:3204](../../patches/engine/10-opal.patch#L3381) | Added | `Opal::Campaign`<br>`int kingship = 0` |
| [plugin/opal.cpp:3070](../../patches/engine/10-opal.patch#L3247) | Added | `Opal::Campaign`<br>`byte known[100] = {}` |
| [plugin/opal.cpp:4227](../../patches/engine/10-opal.patch#L4404) | Added | `Opal::Campaign`<br>`bool load()` |
| [plugin/opal.cpp:4885](../../patches/engine/10-opal.patch#L5062) | Added | `Opal::Campaign`<br>`bool loadSettlement()` |
| [plugin/opal.cpp:3201](../../patches/engine/10-opal.patch#L3378) | Added | `Opal::Campaign`<br>`int32 magic = 0` |
| [plugin/opal.cpp:3195](../../patches/engine/10-opal.patch#L3372) | Added | `Opal::Campaign`<br>`Common::String mood` |
| [plugin/opal.cpp:3196](../../patches/engine/10-opal.patch#L3373) | Added | `Opal::Campaign`<br>`Common::String morale` |
| [plugin/opal.cpp:3213](../../patches/engine/10-opal.patch#L3390) | Added | `Opal::Campaign`<br>`Common::String name` |
| [plugin/opal.cpp:3207](../../patches/engine/10-opal.patch#L3384) | Added | `Opal::Campaign`<br>`int nobles = 0` |
| [plugin/opal.cpp:3189](../../patches/engine/10-opal.patch#L3366) | Added | `Opal::Campaign`<br>`int32 outerPatrol = 0` |
| [plugin/opal.cpp:3175](../../patches/engine/10-opal.patch#L3352) | Added | `Opal::Campaign`<br>`int population = 0` |
| [plugin/opal.cpp:2933](../../patches/engine/10-opal.patch#L3110) | Added | `Opal::Campaign`<br>`int32 prefs[2] = {0, 3}` |
| [plugin/opal.cpp:4225](../../patches/engine/10-opal.patch#L4402) | Added | `Opal::Campaign`<br>`bool ready = false` |
| [plugin/opal.cpp:3214](../../patches/engine/10-opal.patch#L3391) | Added | `Opal::Campaign`<br>`Common::String recap` |
| [plugin/opal.cpp:3178](../../patches/engine/10-opal.patch#L3355) | Added | `Opal::Campaign`<br>`int sick = 0` |
| [plugin/opal.cpp:3071](../../patches/engine/10-opal.patch#L3248) | Added | `Opal::Campaign`<br>`byte spellMap[100] = {}` |
| [plugin/opal.cpp:3073](../../patches/engine/10-opal.patch#L3250) | Added | `Opal::Campaign`<br>`uint32 templeMask = 0` |
| [plugin/opal.cpp:2930](../../patches/engine/10-opal.patch#L3107) | Added | `Opal::Campaign`<br>`int tick = 0` |
| [plugin/opal.cpp:3174](../../patches/engine/10-opal.patch#L3351) | Added | `Opal::Campaign`<br>`Common::String typeNames[3]` |
| [plugin/opal.cpp:3194](../../patches/engine/10-opal.patch#L3371) | Added | `Opal::Campaign`<br>`Common::String typeText` |
| [plugin/opal.cpp:3197](../../patches/engine/10-opal.patch#L3374) | Added | `Opal::Campaign`<br>`bool valid = false` |
| [plugin/opal.cpp:3180](../../patches/engine/10-opal.patch#L3357) | Added | `Opal::Campaign`<br>`int32 variables[1411] = {}` |
| [plugin/opal.cpp:3206](../../patches/engine/10-opal.patch#L3383) | Added | `Opal::Campaign`<br>`int warriors = 0` |
| [plugin/opal.cpp:3179](../../patches/engine/10-opal.patch#L3356) | Added | `Opal::Campaign`<br>`int wounded = 0` |
| [plugin/opal.cpp:6963](../../patches/engine/10-opal.patch#L7140) | Added | `Opal::Component`<br>`Common::SharedPtr<Campaign> _game` |
| [plugin/opal.cpp:6964](../../patches/engine/10-opal.patch#L7141) | Added | `Opal::Component`<br>`int32 _temple = 0` |
| [plugin/opal.cpp:6772](../../patches/engine/10-opal.patch#L6949) | Added | `Opal::Component`<br>`MiniscriptInstructionOutcome advanceTurn(MiniscriptThread *thread, const DynamicValue &value)` |
| [plugin/opal.cpp:6755](../../patches/engine/10-opal.patch#L6932) | Added | `Opal::Component`<br>`MiniscriptInstructionOutcome advancing(MiniscriptThread *thread, const DynamicValue &value)` |
| [plugin/opal.cpp:6309](../../patches/engine/10-opal.patch#L6486) | Added | `Opal::Component`<br>`MiniscriptInstructionOutcome initialize(MiniscriptThread *thread, const DynamicValue &value)` |
| [plugin/opal.cpp:5760](../../patches/engine/10-opal.patch#L5937) | Added | `Opal::Component`<br>`bool readGroup(DynamicValue &result, const Common::String &attrib, int32 index)` |
| [plugin/opal.cpp:5430](../../patches/engine/10-opal.patch#L5607) | Added | `Opal::ComponentData`<br>`Data::DataReadErrorCode loadHotText(Data::DataReader &reader, uint32 size)` |
| [plugin/opal.cpp:6970](../../patches/engine/10-opal.patch#L7147) | Added | `Opal::OpalPlugIn`<br>`Common::SharedPtr<Campaign> game` |
| [plugin/opal.cpp:6986](../../patches/engine/10-opal.patch#L7163) | Added | `Opal`<br>`static Common::SharedPtr<Campaign> getCampaign(PlugIn *kit)` |
| [plugin/opal.cpp:5419](../../patches/engine/10-opal.patch#L5596) | Added | `Opal`<br>`static Common::SharedPtr<Campaign> getCampaign(PlugIn *kit)` |

## Opal names

Draw by sex from the shipped lists. Track expiry by year or reserve a name until release. Generate a missing foreign chief once per clan and keep the name and sex across encounters.

**Regression** - King of Dragon Pass. [A chief for the Vostang](../king-of-dragon-pass.md#a-chief-for-the-vostang) and a named returning warrior.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:2928](../../patches/engine/10-opal.patch#L3105) | Added | `Opal::Campaign`<br>`NamePool names` |
| [plugin/opal.cpp:85](../../patches/engine/10-opal.patch#L262) | Added | `Opal::Council`<br>`Common::Array<Common::String> names[2]` |
| [plugin/opal.cpp:317](../../patches/engine/10-opal.patch#L494) | Added | `Opal::Encounter`<br>`bool chooseName(uint target, uint op, Common::RandomSource &random)` |
| [plugin/opal.cpp:578](../../patches/engine/10-opal.patch#L755) | Added | `Opal::Encounter`<br>`bool ensureChief(Neighbor &clan)` |
| [plugin/opal.cpp:596](../../patches/engine/10-opal.patch#L773) | Added | `Opal::Encounter`<br>`int nameGender(uint slot)` |
| [plugin/opal.cpp:308](../../patches/engine/10-opal.patch#L485) | Added | `Opal::Encounter`<br>`NamePool names` |
| [plugin/opal.cpp:309](../../patches/engine/10-opal.patch#L486) | Added | `Opal::Encounter`<br>`int year = 0` |
| [plugin/opal.cpp:302](../../patches/engine/10-opal.patch#L479) | Added | `Opal`<br>`struct NamePool` |
| [plugin/opal.cpp:303](../../patches/engine/10-opal.patch#L480) | Added | `Opal::NamePool`<br>`Common::HashMap<Common::String, int> until` |
| [plugin/opal.cpp:304](../../patches/engine/10-opal.patch#L481) | Added | `Opal::NamePool`<br>`Common::HashMap<uint, Common::String> values` |

## Opal clan selection

Evaluate nested candidate lists, filter by contact, type, alliances, feuds or estimated strength and choose from the remaining clans. Allow exclusions and read the founding tribe field. 6A2 retains the first candidate of minimum strength. The [wedding route](../king-of-dragon-pass.md#the-kittens-and-the-plow) uses it before selecting the best available ring member for a combined skill test. Strength remains approximate.

**Regression** - King of Dragon Pass. [The two traders](../king-of-dragon-pass.md#the-two-traders) must come from distinct clans.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:2929](../../patches/engine/10-opal.patch#L3106) | Added | `Opal::Campaign`<br>`Common::HashMap<int, int> contacts` |
| [plugin/opal.cpp:2931](../../patches/engine/10-opal.patch#L3108) | Added | `Opal::Campaign`<br>`int tribe = 0` |
| [plugin/opal.cpp:541](../../patches/engine/10-opal.patch#L718) | Added | `Opal::Encounter`<br>`bool chooseClan(uint &pc, int &value, Common::RandomSource &random)` |
| [plugin/opal.cpp:457](../../patches/engine/10-opal.patch#L634) | Added | `Opal::Encounter`<br>`Neighbor *clanFor(uint token)` |
| [plugin/opal.cpp:469](../../patches/engine/10-opal.patch#L646) | Added | `Opal::Encounter`<br>`bool clanSet(uint &pc, Common::Array<int> &ids, uint depth)` |
| [plugin/opal.cpp:313](../../patches/engine/10-opal.patch#L490) | Added | `Opal::Encounter`<br>`int clanType = 0` |
| [plugin/opal.cpp:315](../../patches/engine/10-opal.patch#L492) | Added | `Opal::Encounter`<br>`Common::HashMap<int, int> contacts` |
| [plugin/opal.cpp:451](../../patches/engine/10-opal.patch#L628) | Added | `Opal::Encounter`<br>`int homeStrength = 0` |
| [plugin/opal.cpp:447](../../patches/engine/10-opal.patch#L624) | Added | `Opal::Encounter`<br>`static int strength(int type, int adults, int guards)` |
| [plugin/opal.cpp:455](../../patches/engine/10-opal.patch#L632) | Added | `Opal::Encounter`<br>`int tribe = 0` |

## Opal council generation and advice

Generate regular candidates from the matched Windows plug-in tables. Track one-based seat and person IDs, paired deities, age, portrait names and seven skills in hundredths. Select a provisional ring, count deity bonuses once and prepare limited advice per topic. The v2 asset.name lookup resolves a registered asset name. See [evidence and approximations](../king-of-dragon-pass.md#council-and-advice).

**Regression** - King of Dragon Pass. Start twice, compare all seven faces, inspect the magic limits and click through the seats before and after Proceed. Verify the same people remain through Fire.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:2934](../../patches/engine/10-opal.patch#L3111) | Added | `Opal::Campaign`<br>`Council council` |
| [plugin/opal.cpp:6301](../../patches/engine/10-opal.patch#L6478) | Added | `Opal::Component`<br>`MiniscriptInstructionOutcome selectAdvice(MiniscriptThread *thread, const DynamicValue &value)` |
| [plugin/opal.cpp:84](../../patches/engine/10-opal.patch#L261) | Added | `Opal`<br>`struct Council` |
| [plugin/opal.cpp:87](../../patches/engine/10-opal.patch#L264) | Added | `Opal::Council`<br>`Common::String advice[7]` |
| [plugin/opal.cpp:280](../../patches/engine/10-opal.patch#L457) | Added | `Opal::Council`<br>`void advise(int scene, Common::RandomSource &random, int population, int cattle, int magic)` |
| [plugin/opal.cpp:98](../../patches/engine/10-opal.patch#L275) | Added | `Opal::Council`<br>`Common::String fallback[5], health, morale, shortage[2], reserve, lowMagic` |
| [plugin/opal.cpp:120](../../patches/engine/10-opal.patch#L297) | Added | `Opal::Council`<br>`void generate(Common::File &file, Common::RandomSource &random, int difficulty, int patron)` |
| [plugin/opal.cpp:101](../../patches/engine/10-opal.patch#L278) | Added | `Opal::Council`<br>`int magicBonus(int category) const` |
| [plugin/opal.cpp:86](../../patches/engine/10-opal.patch#L263) | Added | `Opal::Council`<br>`Common::Array<Person> members` |
| [plugin/opal.cpp:99](../../patches/engine/10-opal.patch#L276) | Added | `Opal::Council`<br>`int ring[7] = {}` |
| [plugin/opal.cpp:45](../../patches/engine/10-opal.patch#L222) | Added | `Opal`<br>`struct Person` |
| [plugin/opal.cpp:71](../../patches/engine/10-opal.patch#L248) | Added | `Opal::Person`<br>`int age = 0` |
| [plugin/opal.cpp:76](../../patches/engine/10-opal.patch#L253) | Added | `Opal::Person`<br>`int best = 0` |
| [plugin/opal.cpp:75](../../patches/engine/10-opal.patch#L252) | Added | `Opal::Person`<br>`uint32 deities = 0` |
| [plugin/opal.cpp:72](../../patches/engine/10-opal.patch#L249) | Added | `Opal::Person`<br>`int gender = 0` |
| [plugin/opal.cpp:74](../../patches/engine/10-opal.patch#L251) | Added | `Opal::Person`<br>`int god = 0` |
| [plugin/opal.cpp:79](../../patches/engine/10-opal.patch#L256) | Added | `Opal::Person`<br>`Common::String picture(char size) const` |
| [plugin/opal.cpp:73](../../patches/engine/10-opal.patch#L250) | Added | `Opal::Person`<br>`int position = 0` |
| [plugin/opal.cpp:77](../../patches/engine/10-opal.patch#L254) | Added | `Opal::Person`<br>`int skills[7] = {}` |

## Opal land and herd projections

Expose writable resource fields to the shipped scripts. Harvest weights the three crop fractions with labor, blessings and magic. Herd income uses cattle, pigs and sheep. Hunting uses available hunters and wilderness. Only starting conditions are covered.

**Regression** - King of Dragon Pass. Drag wheat and cropland sliders. Check estimates change and an animal transaction credits food once.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:3185](../../patches/engine/10-opal.patch#L3362) | Added | `Opal::Campaign`<br>`int32 barley = 0` |
| [plugin/opal.cpp:3198](../../patches/engine/10-opal.patch#L3375) | Added | `Opal::Campaign`<br>`int32 cattle = 0` |
| [plugin/opal.cpp:3182](../../patches/engine/10-opal.patch#L3359) | Added | `Opal::Campaign`<br>`int32 cropland = 0` |
| [plugin/opal.cpp:4537](../../patches/engine/10-opal.patch#L4714) | Added | `Opal::Campaign`<br>`int expectedHarvest() const` |
| [plugin/opal.cpp:4542](../../patches/engine/10-opal.patch#L4719) | Added | `Opal::Campaign`<br>`int expectedHerds() const` |
| [plugin/opal.cpp:4549](../../patches/engine/10-opal.patch#L4726) | Added | `Opal::Campaign`<br>`int expectedHunting() const` |
| [plugin/opal.cpp:3200](../../patches/engine/10-opal.patch#L3377) | Added | `Opal::Campaign`<br>`int32 food = 0` |
| [plugin/opal.cpp:4523](../../patches/engine/10-opal.patch#L4700) | Added | `Opal::Campaign`<br>`bool hasBlessing(int god, int spell, int benefit) const` |
| [plugin/opal.cpp:3192](../../patches/engine/10-opal.patch#L3369) | Added | `Opal::Campaign`<br>`int32 horses = 0` |
| [plugin/opal.cpp:3183](../../patches/engine/10-opal.patch#L3360) | Added | `Opal::Campaign`<br>`int32 pastures = 0` |
| [plugin/opal.cpp:3191](../../patches/engine/10-opal.patch#L3368) | Added | `Opal::Campaign`<br>`int32 pigs = 0` |
| [plugin/opal.cpp:3187](../../patches/engine/10-opal.patch#L3364) | Added | `Opal::Campaign`<br>`int32 rye = 0` |
| [plugin/opal.cpp:3190](../../patches/engine/10-opal.patch#L3367) | Added | `Opal::Campaign`<br>`int32 sheep = 0` |
| [plugin/opal.cpp:3186](../../patches/engine/10-opal.patch#L3363) | Added | `Opal::Campaign`<br>`int32 wheat = 0` |
| [plugin/opal.cpp:3184](../../patches/engine/10-opal.patch#L3361) | Added | `Opal::Campaign`<br>`int32 wildland = 0` |
| [plugin/opal.cpp:3072](../../patches/engine/10-opal.patch#L3249) | Added | `Opal::Campaign`<br>`int wildlandFloor = 0` |
| [plugin/opal.cpp:5694](../../patches/engine/10-opal.patch#L5871) | Added | `Opal::Component`<br>`int32 *resource(const Common::String &attrib)` |

## Opal hunting and clan state

Read current resources again at response time. Derive the best ring hunt score, resolve an ordinary opposed test, commit its margin and transfer injuries separately from population loss. See [tested limits](../king-of-dragon-pass.md#hunting-and-injuries).

**Regression** - King of Dragon Pass. Compare seeds 839 and 5719 after hunting. Verify eight plus two versus ten plus zero. Preview 476 after slaughter and check that asking for myths preserves cattle and food.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:4506](../../patches/engine/10-opal.patch#L4683) | Added | `Opal::Campaign`<br>`int huntScore() const` |
| [plugin/opal.cpp:2932](../../patches/engine/10-opal.patch#L3109) | Added | `Opal::Campaign`<br>`bool lateStart = false` |
| [plugin/opal.cpp:6341](../../patches/engine/10-opal.patch#L6518) | Added | `Opal::Component`<br>`void readClanState(Encounter &trial) const` |
| [plugin/opal.cpp:1323](../../patches/engine/10-opal.patch#L1500) | Added | `Opal::Encounter`<br>`bool contest(Common::RandomSource &random, int score, int difficulty)` |
| [plugin/opal.cpp:687](../../patches/engine/10-opal.patch#L864) | Added | `Opal::Encounter`<br>`int food = 0` |
| [plugin/opal.cpp:689](../../patches/engine/10-opal.patch#L866) | Added | `Opal::Encounter`<br>`int hunt = 0` |
| [plugin/opal.cpp:691](../../patches/engine/10-opal.patch#L868) | Added | `Opal::Encounter`<br>`int injured = 0` |
| [plugin/opal.cpp:692](../../patches/engine/10-opal.patch#L869) | Added | `Opal::Encounter`<br>`bool lateCampaign = false` |
| [plugin/opal.cpp:688](../../patches/engine/10-opal.patch#L865) | Added | `Opal::Encounter`<br>`int magic = 0` |
| [plugin/opal.cpp:690](../../patches/engine/10-opal.patch#L867) | Added | `Opal::Encounter`<br>`int margin = 0` |

## Opal age cohorts and births

Count independent trials against a scaled probability. Fed adults can add newborns to the youngest of fifteen cohorts. At Sacred Time shift the cohorts and assign the oldest to households using recruitment limits sampled before the first assignment. Initiation leaves the total unchanged.

**Regression** - King of Dragon Pass. Check the [children and household totals](../king-of-dragon-pass.md#feeding-the-clan) across Sacred Time.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:4566](../../patches/engine/10-opal.patch#L4743) | Added | `Opal::Campaign`<br>`void addBirths(int count)` |
| [plugin/opal.cpp:4123](../../patches/engine/10-opal.patch#L4300) | Added | `Opal::Campaign`<br>`int ages[15] = {}` |
| [plugin/opal.cpp:4124](../../patches/engine/10-opal.patch#L4301) | Added | `Opal::Campaign`<br>`int births = 0` |
| [plugin/opal.cpp:4574](../../patches/engine/10-opal.patch#L4751) | Added | `Opal::Campaign`<br>`void initiate()` |
| [plugin/opal.cpp:4125](../../patches/engine/10-opal.patch#L4302) | Added | `Opal::Campaign`<br>`int initiations = 0` |
| [plugin/opal.cpp:4557](../../patches/engine/10-opal.patch#L4734) | Added | `Opal::Campaign`<br>`int successes(int count, double rate)` |

## Opal markets and craft production

Read starting trade relations and industries. Sort partners by name and resolve their one-based selection to a clan. Build the short tribute and feud or alliance summary. Partner count sets the market schedule and craft capacity. Record gross craft output and market profit separately from changes in stock.

**Regression** - King of Dragon Pass. Open Trade and select Jenestni. Compare annual market income with the [year-end report](../king-of-dragon-pass.md#feeding-the-clan).

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:4118](../../patches/engine/10-opal.patch#L4295) | Added | `Opal::Campaign`<br>`int crafted = 0` |
| [plugin/opal.cpp:4805](../../patches/engine/10-opal.patch#L4982) | Added | `Opal::Campaign`<br>`void holdMarket(int season)` |
| [plugin/opal.cpp:4120](../../patches/engine/10-opal.patch#L4297) | Added | `Opal::Campaign`<br>`int8 industries[7] = {}` |
| [plugin/opal.cpp:4780](../../patches/engine/10-opal.patch#L4957) | Added | `Opal::Campaign`<br>`void makeGoods()` |
| [plugin/opal.cpp:3216](../../patches/engine/10-opal.patch#L3393) | Added | `Opal::Campaign`<br>`Common::String marketNames[3]` |
| [plugin/opal.cpp:4774](../../patches/engine/10-opal.patch#L4951) | Added | `Opal::Campaign`<br>`int marketSize() const` |
| [plugin/opal.cpp:4116](../../patches/engine/10-opal.patch#L4293) | Added | `Opal::Campaign`<br>`Common::Array<Encounter::Neighbor> partners` |
| [plugin/opal.cpp:4119](../../patches/engine/10-opal.patch#L4296) | Added | `Opal::Campaign`<br>`int profit = 0` |
| [plugin/opal.cpp:4115](../../patches/engine/10-opal.patch#L4292) | Added | `Opal::Campaign`<br>`Common::String relationPhrases[6]` |

## Opal farming and rations

Reset annual counters on departure from the first Sea turn and simulate the arriving turn. Accumulate workers and draft teams, apply weather and labor to the two Earth harvests, add hunting and herd food, charge available rations and spoil remaining stores. Breed livestock in Sea and Storm. Roll the next forecast in Dark. Seasonal draws use a separate random stream.

**Regression** - King of Dragon Pass. Follow the [two-year route](../king-of-dragon-pass.md#feeding-the-clan). Slaughter changes stores directly and never increments production.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:4836](../../patches/engine/10-opal.patch#L5013) | Added | `Opal::Campaign`<br>`void advanceEconomy()` |
| [plugin/opal.cpp:4820](../../patches/engine/10-opal.patch#L4997) | Added | `Opal::Campaign`<br>`void breedHerds()` |
| [plugin/opal.cpp:4621](../../patches/engine/10-opal.patch#L4798) | Added | `Opal::Campaign`<br>`void eatFood(int amount)` |
| [plugin/opal.cpp:4127](../../patches/engine/10-opal.patch#L4304) | Added | `Opal::Campaign`<br>`int eaten = 0` |
| [plugin/opal.cpp:4738](../../patches/engine/10-opal.patch#L4915) | Added | `Opal::Campaign`<br>`void feedClan()` |
| [plugin/opal.cpp:4594](../../patches/engine/10-opal.patch#L4771) | Added | `Opal::Campaign`<br>`int fieldWorkers() const` |
| [plugin/opal.cpp:4529](../../patches/engine/10-opal.patch#L4706) | Added | `Opal::Campaign`<br>`double grainYield(double labor) const` |
| [plugin/opal.cpp:4615](../../patches/engine/10-opal.patch#L4792) | Added | `Opal::Campaign`<br>`void harvestFood(int amount)` |
| [plugin/opal.cpp:4605](../../patches/engine/10-opal.patch#L4782) | Added | `Opal::Campaign`<br>`int harvestShare() const` |
| [plugin/opal.cpp:4121](../../patches/engine/10-opal.patch#L4298) | Added | `Opal::Campaign`<br>`Common::String outlook[4]` |
| [plugin/opal.cpp:4129](../../patches/engine/10-opal.patch#L4306) | Added | `Opal::Campaign`<br>`int oxen = 0` |
| [plugin/opal.cpp:4128](../../patches/engine/10-opal.patch#L4305) | Added | `Opal::Campaign`<br>`int planting = 0` |
| [plugin/opal.cpp:4126](../../patches/engine/10-opal.patch#L4303) | Added | `Opal::Campaign`<br>`int produced = 0` |
| [plugin/opal.cpp:4130](../../patches/engine/10-opal.patch#L4307) | Added | `Opal::Campaign`<br>`int quality = 0` |
| [plugin/opal.cpp:4122](../../patches/engine/10-opal.patch#L4299) | Added | `Opal::Campaign`<br>`Common::RandomSource seasonRandom{"opal-seasons"}` |
| [plugin/opal.cpp:4761](../../patches/engine/10-opal.patch#L4938) | Added | `Opal::Campaign`<br>`void spoilFood()` |
| [plugin/opal.cpp:4117](../../patches/engine/10-opal.patch#L4294) | Added | `Opal::Campaign`<br>`int spoiled = 0` |

## Opal health changes

Apply recovery before feeding. On a short main ration distribute deaths across age cohorts, sick adults, wounded adults and finally healthy households. Transfer survivors affected by shortage to sickness, trim patrols and request news. Count all four temple sources for production and three for healing.

**Regression** - King of Dragon Pass. Compare the [four controlled meals](../king-of-dragon-pass.md#controlled-replay), including the singular report and recovery.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:4627](../../patches/engine/10-opal.patch#L4804) | Added | `Opal::Campaign`<br>`void adjustPatrols()` |
| [plugin/opal.cpp:4639](../../patches/engine/10-opal.patch#L4816) | Added | `Opal::Campaign`<br>`int changeHealth(int count, int from, int to)` |
| [plugin/opal.cpp:3171](../../patches/engine/10-opal.patch#L3348) | Added | `Opal::Campaign`<br>`uint32 productionMask = 0` |
| [plugin/opal.cpp:4691](../../patches/engine/10-opal.patch#L4868) | Added | `Opal::Campaign`<br>`void recoverHealth()` |
| [plugin/opal.cpp:4711](../../patches/engine/10-opal.patch#L4888) | Added | `Opal::Campaign`<br>`void shortRation(int shortage)` |

## Opal temples

Translate visible rows using the known deity mask. Read the patron, active spells, effect names and knowledge, temple levels and upgrade constraints for an independent clan. Evaluate the ancestor protection predicate. Tribe allowances are outstanding.

**Regression** - King of Dragon Pass. [Magic and Death Week](../king-of-dragon-pass.md#from-a-god-to-a-quest) use the same clan data.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:3096](../../patches/engine/10-opal.patch#L3273) | Added | `Opal::Campaign`<br>`int canImprove(int god) const` |
| [plugin/opal.cpp:3079](../../patches/engine/10-opal.patch#L3256) | Added | `Opal::Campaign`<br>`Common::String gods[21], deityText[21], myths[16], questNames[10], questDetails[11]` |
| [plugin/opal.cpp:3130](../../patches/engine/10-opal.patch#L3307) | Added | `Opal::Campaign`<br>`int knownGod(int row) const` |
| [plugin/opal.cpp:3074](../../patches/engine/10-opal.patch#L3251) | Added | `Opal::Campaign`<br>`uint32 knownGods = 0` |
| [plugin/opal.cpp:3078](../../patches/engine/10-opal.patch#L3255) | Added | `Opal::Campaign`<br>`Common::String magicNames[100], magicDescriptions[100]` |
| [plugin/opal.cpp:3077](../../patches/engine/10-opal.patch#L3254) | Added | `Opal::Campaign`<br>`uint16 maxTemple[21] = {}` |
| [plugin/opal.cpp:3082](../../patches/engine/10-opal.patch#L3259) | Added | `Opal::Campaign`<br>`uint32 patron[10] = {}` |
| [plugin/opal.cpp:3076](../../patches/engine/10-opal.patch#L3253) | Added | `Opal::Campaign`<br>`byte sacrificed[20] = {}` |
| [plugin/opal.cpp:3089](../../patches/engine/10-opal.patch#L3266) | Added | `Opal::Campaign`<br>`int spellKnowledge(int slot) const` |
| [plugin/opal.cpp:3084](../../patches/engine/10-opal.patch#L3261) | Added | `Opal::Campaign`<br>`int templeLevel(int god) const` |
| [plugin/opal.cpp:3080](../../patches/engine/10-opal.patch#L3257) | Added | `Opal::Campaign`<br>`uint32 templeLevels[4] = {}` |
| [plugin/opal.cpp:6414](../../patches/engine/10-opal.patch#L6591) | Added | `Opal::Component`<br>`MiniscriptInstructionOutcome selectTemple(MiniscriptThread *, const DynamicValue &value)` |
| [plugin/opal.cpp:423](../../patches/engine/10-opal.patch#L600) | Added | `Opal::Encounter`<br>`bool protection = false` |

## Opal Sacred Time comparison

Record the four household and livestock totals at founding and on departure from the first Sea turn. On entry to Sacred Time, replace the founding text with signed changes from that baseline, using the matched plug-in strings. Append births, initiations, food and goods from separate counters.

**Regression** - King of Dragon Pass. Complete ten actions, compare the report with the actual losses and proceed into Sea 1331.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:4132](../../patches/engine/10-opal.patch#L4309) | Added | `Opal::Campaign`<br>`int lastCattle = 0` |
| [plugin/opal.cpp:4133](../../patches/engine/10-opal.patch#L4310) | Added | `Opal::Campaign`<br>`int lastHorses = 0` |
| [plugin/opal.cpp:4131](../../patches/engine/10-opal.patch#L4308) | Added | `Opal::Campaign`<br>`int lastPopulation = 0` |
| [plugin/opal.cpp:4134](../../patches/engine/10-opal.patch#L4311) | Added | `Opal::Campaign`<br>`int lastSheep = 0` |
| [plugin/opal.cpp:3215](../../patches/engine/10-opal.patch#L3392) | Added | `Opal::Campaign`<br>`Common::String recapWords[25]` |
| [plugin/opal.cpp:4136](../../patches/engine/10-opal.patch#L4313) | Added | `Opal::Campaign`<br>`void recordHoldings()` |
| [plugin/opal.cpp:4144](../../patches/engine/10-opal.patch#L4321) | Added | `Opal::Campaign`<br>`void summarizeHoldings()` |

## Opal Sacred Time allocations

Write the indexed ClanServer.stMagic amount as a signed byte. Slot 8 also sets script variable E3 and slot 11 sets 28E, clearing the fractional part. A quest can spend E3 independently of the allocation. Campaign::advanceEconomy clears the separate repeat penalty 157 when leaving Sacred Time.

**Regression** - King of Dragon Pass. [Compare the two winters](../king-of-dragon-pass.md#two-different-penalties) before attempting Orlanth and Aroka.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:5503](../../patches/engine/10-opal.patch#L5680) | Added | `Opal`<br>`struct MagicWrite : DynamicValueWriteIntegerHelper<int8>` |
| [plugin/opal.cpp:5504](../../patches/engine/10-opal.patch#L5681) | Added | `Opal::MagicWrite`<br>`static MiniscriptInstructionOutcome write(MiniscriptThread *thread, const DynamicValue &value, void *objectRef, uintptr slot)` |

## Opal annual duties

Supply the next year boundary in ticks and a cult mask for rites that cannot run because the selected effect is unknown. Defer unsupported sacrifices instead of fabricating their effects.

**Regression** - King of Dragon Pass. [The price of a promise](../king-of-dragon-pass.md#the-price-of-a-promise).

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:312](../../patches/engine/10-opal.patch#L489) | Added | `Opal::Encounter`<br>`uint32 unavailableRites = 0` |
| [plugin/opal.cpp:311](../../patches/engine/10-opal.patch#L488) | Added | `Opal::Encounter`<br>`int yearEnd = 0` |

[API index](../implementation-api.md) · [Events](lookup.md#events-and-numeric-attributes) · [Attributes](lookup.md#script-attributes) · [Hacks](../implementation-api.md#hacks) · [Quirks](../implementation-api.md#quirks)

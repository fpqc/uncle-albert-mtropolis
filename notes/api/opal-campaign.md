# Opal · Skills and campaign

[API index](../implementation-api.md) · [Events](lookup.md#events-and-numeric-attributes) · [Attributes](lookup.md#script-attributes) · [Hacks](../implementation-api.md#hacks) · [Quirks](../implementation-api.md#quirks)

Tests, injuries, quests, checkpoints and endings.

- [Opal divination](#opal-divination)
- [Opal personal injuries](#opal-personal-injuries)
- [Opal skill changes](#opal-skill-changes)
- [Opal skill descriptions](#opal-skill-descriptions)
- [Opal opposed tests](#opal-opposed-tests)
- [Opal skill amounts](#opal-skill-amounts)
- [Opal heroquests](#opal-heroquests)
- [Opal prophecy](#opal-prophecy)
- [Opal nominees](#opal-nominees)
- [Opal campaign tests](#opal-campaign-tests)
- [Opal campaign checkpoints](#opal-campaign-checkpoints)
- [Opal ending](#opal-ending)

## Opal divination

Select a ring specialist or rank candidates by Custom for the law god. For a deity mask and skill, search active worshippers on the ring before the rest of the ring. Spend available magic in tiers, evaluate the opposed roll with addition binding before the score modifier and stage myth knowledge with other response effects. Resolve subject and possessive pronouns from a named person.

**Regression** - King of Dragon Pass. Preview 476, answer five and try [all four rituals](../king-of-dragon-pass.md#divination). Check the name, magic after closing and jewelry in Trade.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:2992](../../patches/engine/10-opal.patch#L3169) | Added | `Opal::Campaign`<br>`int lore[16] = {}` |
| [plugin/opal.cpp:422](../../patches/engine/10-opal.patch#L599) | Added | `Opal::Encounter`<br>`bool inspired = false` |
| [plugin/opal.cpp:1516](../../patches/engine/10-opal.patch#L1693) | Added | `Opal::Encounter`<br>`int lawSpeaker(Common::RandomSource &random) const` |
| [plugin/opal.cpp:424](../../patches/engine/10-opal.patch#L601) | Added | `Opal::Encounter`<br>`int lore[16] = {}` |
| [plugin/opal.cpp:1559](../../patches/engine/10-opal.patch#L1736) | Added | `Opal::Encounter`<br>`int ringExpert(uint32 mask, int skill) const` |
| [plugin/opal.cpp:421](../../patches/engine/10-opal.patch#L598) | Added | `Opal::Encounter`<br>`int ritualBonus = 0` |
| [plugin/opal.cpp:1593](../../patches/engine/10-opal.patch#L1770) | Added | `Opal::Encounter`<br>`bool ritualTest(uint &pc, Common::RandomSource &random)` |

## Opal personal injuries

Track remaining healing steps separately from absence. Require a healthy person at home for mission selection. A failed attack can add two or four steps. Each campaign tick removes one, or two with the bonus.

**Regression** - King of Dragon Pass. [A wounded trader at home](../king-of-dragon-pass.md#a-wounded-trader-at-home) temporarily loses the default assignment.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:70](../../patches/engine/10-opal.patch#L247) | Added | `Opal::Person`<br>`bool available() const` |
| [plugin/opal.cpp:48](../../patches/engine/10-opal.patch#L225) | Added | `Opal::Person`<br>`int woundTicks = 0` |

## Opal skill changes

Stage adjustments in a private copy of a person during the script. Use the revised scores for later tests and transfer the seven skills to the council only when the trial commits. Persist the scores and both sides of [tribal arbitration](../king-of-dragon-pass.md#who-testified).

**Regression** - King of Dragon Pass. [A wound and a lost skill](../king-of-dragon-pass.md#a-wound-and-a-lost-skill).

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:404](../../patches/engine/10-opal.patch#L581) | Added | `Opal::Encounter`<br>`Common::HashMap<uint, Person> changedSkills` |
| [plugin/opal.cpp:406](../../patches/engine/10-opal.patch#L583) | Added | `Opal::Encounter`<br>`const Person &member(uint index) const` |

## Opal skill descriptions

Append rank labels from the current scores to the biography or the person's name when the script requests a description. The quest list uses the existing sorter on eligible people only.

**Regression** - King of Dragon Pass. [A shorter list of heroes](../king-of-dragon-pass.md#a-shorter-list-of-heroes).

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:90](../../patches/engine/10-opal.patch#L267) | Added | `Opal::Council`<br>`Common::String describe(const Person &person, bool detailed) const` |
| [plugin/opal.cpp:88](../../patches/engine/10-opal.patch#L265) | Added | `Opal::Council`<br>`Common::String skillLabels[7], ranks[6]` |
| [plugin/opal.cpp:46](../../patches/engine/10-opal.patch#L223) | Added | `Opal::Person`<br>`Common::String name, portrait, deityName, biography` |

## Opal opposed tests

Return the modifier shared by ring and named tests. For 65E add EB and one for owning treasure 91. For 65F add EB, 223 and the leadership blessing. Other tests get zero from this helper. The caller handles skills and the script modifier.

**Regression** - King of Dragon Pass. [The last roll](../king-of-dragon-pass.md#the-last-roll) also exercises the second response to the Dark Woman.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:1579](../../patches/engine/10-opal.patch#L1756) | Added | `Opal::Encounter`<br>`int testBonus(uint test) const` |

## Opal skill amounts

Read a signed scalar, nonnegative fixed literal, grouped value, inclusive roll, minimum, maximum or quotient by a positive scalar. Advance the word cursor on success. Retain hundredths during the calculation, cap nesting and reject unknown operands. The skill setter applies the sign and the minimum of one.

**Regression** - King of Dragon Pass. [A fraction of Combat](../king-of-dragon-pass.md#a-fraction-of-combat) tests an injury from Daga and a margin-based loss fighting beside Storm Bull.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:1346](../../patches/engine/10-opal.patch#L1523) | Added | `Opal::Encounter`<br>`bool skillAmount(uint &pc, int &amount, Common::RandomSource *dice, uint depth = 0)` |

## Opal heroquests

Gate entry on myth knowledge. Select a worshipper, score the named quester and track helper settings, patrols, wounds and completed quests. Store ten performed flags in the optional save extension.

**Regression** - King of Dragon Pass. [The Making of the Storm Tribe](../king-of-dragon-pass.md#the-making-of-the-storm-tribe) and the kinstrife route through Orlanth and Aroka.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:3075](../../patches/engine/10-opal.patch#L3252) | Added | `Opal::Campaign`<br>`byte performed[10] = {}` |
| [plugin/opal.cpp:3140](../../patches/engine/10-opal.patch#L3317) | Added | `Opal::Campaign`<br>`int questLeader(int quest, Common::Array<int> &eligible) const` |
| [plugin/opal.cpp:3081](../../patches/engine/10-opal.patch#L3258) | Added | `Opal::Campaign`<br>`int questLore[10] = {}, questScenes[10] = {}` |
| [plugin/opal.cpp:6965](../../patches/engine/10-opal.patch#L7142) | Added | `Opal::Component`<br>`Common::Array<int> _questLeaders` |
| [plugin/opal.cpp:6422](../../patches/engine/10-opal.patch#L6599) | Added | `Opal::Component`<br>`MiniscriptInstructionOutcome chooseQuester(MiniscriptThread *, const DynamicValue &value)` |
| [plugin/opal.cpp:5995](../../patches/engine/10-opal.patch#L6172) | Added | `Opal::Component`<br>`bool readQuest(DynamicValue &result, const Common::String &attrib, int i)` |
| [plugin/opal.cpp:700](../../patches/engine/10-opal.patch#L877) | Added | `Opal::Encounter`<br>`int innerPatrol = 0, outerPatrol = 0` |
| [plugin/opal.cpp:617](../../patches/engine/10-opal.patch#L794) | Added | `Opal::Encounter`<br>`int questRecord = -1` |
| [plugin/opal.cpp:614](../../patches/engine/10-opal.patch#L791) | Added | `Opal::Encounter`<br>`int woundTarget = 0, woundDuration = 0` |
| [plugin/opal.cpp:50](../../patches/engine/10-opal.patch#L227) | Added | `Opal::Person`<br>`int skillScore(uint op) const` |

## Opal prophecy

Check eligibility on advancing, before selecting a random proposal. Queue a scene with a raw tick delay and a stable sequence number. The prophecy checks the year, tribe, score, history, flags and quest record.

**Regression** - King of Dragon Pass. [Einarth arrives](../king-of-dragon-pass.md#einarth-arrives) after the reputation reward.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:3032](../../patches/engine/10-opal.patch#L3209) | Added | `Opal::Campaign`<br>`void checkProphecy()` |
| [plugin/opal.cpp:3023](../../patches/engine/10-opal.patch#L3200) | Added | `Opal::Campaign`<br>`void scheduleTicks(int scene, int delay)` |

## Opal nominees

Build a set of eligible people, rank candidates, add officeholders and filter a snapshot by cult. Prefer a ring member for the war leader. Special skill and war leader scoring are approximate.

**Regression** - King of Dragon Pass. [Orlev stands for election](../king-of-dragon-pass.md#orlev-stands-for-election).

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:709](../../patches/engine/10-opal.patch#L886) | Added | `Opal::Encounter`<br>`Common::HashMap<uint, uint64> nobleLists` |
| [plugin/opal.cpp:1493](../../patches/engine/10-opal.patch#L1670) | Added | `Opal::Encounter`<br>`int warLeader() const` |

## Opal campaign tests

Keep the cropland count and a ten-bit quest record during evaluation. Compare the herd against population and plowing demand. Query one quest or count all completed quests after the most recent reset.

**Regression** - King of Dragon Pass. [The ten-year ring](../king-of-dragon-pass.md#the-ten-year-ring).

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:619](../../patches/engine/10-opal.patch#L796) | Added | `Opal::Encounter`<br>`int fields = 0` |
| [plugin/opal.cpp:618](../../patches/engine/10-opal.patch#L795) | Added | `Opal::Encounter`<br>`uint16 questBits = 0` |

## Opal campaign checkpoints

Use the shared slot chooser. Bound and checksum the OPA1 record, regenerate founding data from its seed, then restore campaign state, outstanding reports, orders and random streams. Load into temporary state before replacing the live clan.

**Regression** - King of Dragon Pass. [Cold restore](../king-of-dragon-pass.md#campaign-checkpoints) during two overlapping missions or between an encounter and its follow-up.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:2927](../../patches/engine/10-opal.patch#L3104) | Added | `Opal::Campaign`<br>`uint32 foundingSeed = 0` |
| [plugin/opal.cpp:5032](../../patches/engine/10-opal.patch#L5209) | Added | `Opal`<br>`class CampaignSave : public ISaveReader, public ISaveWriter` |
| [plugin/opal.cpp:5034](../../patches/engine/10-opal.patch#L5211) | Added | `Opal::CampaignSave`<br>`CampaignSave(Campaign &game, Common::RandomSource &random)` |
| [plugin/opal.cpp:5201](../../patches/engine/10-opal.patch#L5378) | Added | `Opal::CampaignSave`<br>`Campaign &_game` |
| [plugin/opal.cpp:5202](../../patches/engine/10-opal.patch#L5379) | Added | `Opal::CampaignSave`<br>`Common::RandomSource &_random` |
| [plugin/opal.cpp:5204](../../patches/engine/10-opal.patch#L5381) | Added | `Opal::CampaignSave`<br>`static bool count(Common::Serializer &s, uint &size, uint limit)` |
| [plugin/opal.cpp:5209](../../patches/engine/10-opal.patch#L5386) | Added | `Opal::CampaignSave`<br>`static bool items(Common::Serializer &s, Common::Array<int> &ids)` |
| [plugin/opal.cpp:5200](../../patches/engine/10-opal.patch#L5377) | Added | `Opal::CampaignSave`<br>`static const uint32 kLimit = 4 * 1024 * 1024` |
| [plugin/opal.cpp:5087](../../patches/engine/10-opal.patch#L5264) | Added | `Opal::CampaignSave`<br>`bool readSave(Common::ReadStream *stream, uint32 version) override` |
| [plugin/opal.cpp:5036](../../patches/engine/10-opal.patch#L5213) | Added | `Opal::CampaignSave`<br>`int result = 0` |
| [plugin/opal.cpp:5222](../../patches/engine/10-opal.patch#L5399) | Added | `Opal::CampaignSave`<br>`static bool sync(Common::Serializer &s, Campaign &g, uint32 &seed)` |
| [plugin/opal.cpp:5038](../../patches/engine/10-opal.patch#L5215) | Added | `Opal::CampaignSave`<br>`bool writeSave(Common::WriteStream *stream) override` |

## Opal ending

Resolve the player's name in text and expose a signed scene result through winlose. Commit a choice-free ending once on initialization so the final saga can be saved.

**Regression** - King of Dragon Pass. [Testing the judgment](../king-of-dragon-pass.md#testing-the-judgment) with isolated inputs.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:621](../../patches/engine/10-opal.patch#L798) | Added | `Opal::Encounter`<br>`Common::String clanName` |
| [plugin/opal.cpp:620](../../patches/engine/10-opal.patch#L797) | Added | `Opal::Encounter`<br>`int ending = 0` |

[API index](../implementation-api.md) · [Events](lookup.md#events-and-numeric-attributes) · [Attributes](lookup.md#script-attributes) · [Hacks](../implementation-api.md#hacks) · [Quirks](../implementation-api.md#quirks)

# Opal · Missions and trade

[API index](../implementation-api.md) · [Events](lookup.md#events-and-numeric-attributes) · [Attributes](lookup.md#script-attributes) · [Hacks](../implementation-api.md#hacks) · [Quirks](../implementation-api.md#quirks)

Barter, caravans, diplomacy, treasure and competing orders.

- [Opal map and mission controls](#opal-map-and-mission-controls)
- [Opal clan names on the map](#opal-clan-names-on-the-map)
- [Opal emissaries and trade orders](#opal-emissaries-and-trade-orders)
- [Opal barter](#opal-barter)
- [Opal caravan dispatch and return](#opal-caravan-dispatch-and-return)
- [Opal treasure inventory](#opal-treasure-inventory)
- [Opal treasure transactions](#opal-treasure-transactions)
- [Opal disputed treasure](#opal-disputed-treasure)
- [Opal escort choices and leaders](#opal-escort-choices-and-leaders)
- [Opal mission contests](#opal-mission-contests)
- [Opal mission dialogue](#opal-mission-dialogue)
- [Opal interception on the map](#opal-interception-on-the-map)
- [Opal mission priority](#opal-mission-priority)
- [Opal scheduled reports and missions](#opal-scheduled-reports-and-missions)
- [Opal relations](#opal-relations)
- [Opal negotiation context](#opal-negotiation-context)
- [Opal diplomacy and membership](#opal-diplomacy-and-membership)

## Opal map and mission controls

Average local region anchors translated to map coordinates by owner. Read clanCenter with optional clan ID. Draw enabled trade lines from home to partner centers with the scrolled image. Store tribe label visibility pending text rendering. Sort contacted clans by name for one-based mission selection. Report an empty queue or format the active destinations.

**Regression** - King of Dragon Pass. [Switch partners, toggle Routes and open Mission](../king-of-dragon-pass.md#putting-trade-on-the-map).

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:4185](../../patches/engine/10-opal.patch#L4362) | Added | `Opal::Campaign`<br>`Common::Point centers[45]` |
| [plugin/opal.cpp:4184](../../patches/engine/10-opal.patch#L4361) | Added | `Opal::Campaign`<br>`Common::Array<Encounter::Neighbor> knownClans` |
| [plugin/opal.cpp:4189](../../patches/engine/10-opal.patch#L4366) | Added | `Opal::Campaign`<br>`void loadCenters(Common::File &kit)` |
| [plugin/opal.cpp:6961](../../patches/engine/10-opal.patch#L7138) | Added | `Opal::Component`<br>`bool _trade = false` |
| [plugin/opal.cpp:6962](../../patches/engine/10-opal.patch#L7139) | Added | `Opal::Component`<br>`bool _tribeNames = false` |

## Opal clan names on the map

Writing clanCenter stores a local pick point. Reading it still computes the requested clan center. With a surface, draw the names about their centers when clanNames is enabled. Without one, test the saved point against the same widths and return the first hit, home last, or −1.

**Regression** - King of Dragon Pass. [Click Jenestni and empty terrain](../king-of-dragon-pass.md#clicking-a-name-on-the-trade-map).

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:6960](../../patches/engine/10-opal.patch#L7137) | Added | `Opal::Component`<br>`bool _clanNames = true` |
| [plugin/opal.cpp:6959](../../patches/engine/10-opal.patch#L7136) | Added | `Opal::Component`<br>`Common::Point _mapClick` |
| [plugin/opal.cpp:5614](../../patches/engine/10-opal.patch#L5791) | Added | `Opal::Component`<br>`int mapLabels(Graphics::ManagedSurface *surface, Common::Point origin) const` |

## Opal emissaries and trade orders

Read the tagged destination and one-based leader, validate the party and resources, and queue a mission. A size of zero denotes an emissary and one through three a caravan. Use distinct status text. On arrival calculate the gift value, apply the opposed test and interpret the shipped scene. Credit only retained cargo. Resolve returned resources once and share bounded variable writes with other scenes.

**Regression** - King of Dragon Pass. [The first alliance](../king-of-dragon-pass.md#the-first-alliance) and a refused gift. Send a non-treasure gift or propose an alliance. Other emissary goals and interception remain open.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:3917](../../patches/engine/10-opal.patch#L4094) | Added | `Opal::Campaign`<br>`void applyWrites(Encounter &trial)` |
| [plugin/opal.cpp:3931](../../patches/engine/10-opal.patch#L4108) | Added | `Opal::Campaign`<br>`bool deliverGifts(const Caravan &c, Encounter &r)` |
| [plugin/opal.cpp:3217](../../patches/engine/10-opal.patch#L3394) | Added | `Opal::Campaign`<br>`Common::String noCaravans, noEmissaries, sentEmissaries, joinEmissaries` |
| [plugin/opal.cpp:3239](../../patches/engine/10-opal.patch#L3416) | Added | `Opal::Campaign`<br>`Common::String missionStatus(bool emissaries) const` |
| [plugin/opal.cpp:3269](../../patches/engine/10-opal.patch#L3446) | Added | `Opal::Campaign`<br>`bool sendMission(bool emissary)` |
| [plugin/opal.cpp:453](../../patches/engine/10-opal.patch#L630) | Added | `Opal::Encounter`<br>`int emissaryMagic = 0` |
| [plugin/opal.cpp:454](../../patches/engine/10-opal.patch#L631) | Added | `Opal::Encounter`<br>`int returned[4] = {}` |

## Opal barter

Read local surpluses from the founding records. Score the returning leader against the destination. Apply the contest margin, buy in rounds and restore unspent cargo. Update the destination balance and format the receipt from the installed kit.

**Regression** - King of Dragon Pass. Repeat the [Anzarni order](../king-of-dragon-pass.md#player-checks) to exhaust available cattle and verify the full refund.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:3218](../../patches/engine/10-opal.patch#L3395) | Added | `Opal::Campaign`<br>`struct Market { Common::String plural; int surplus[4] = {}; Common::Array<int> items; }` |
| [plugin/opal.cpp:3374](../../patches/engine/10-opal.patch#L3551) | Added | `Opal::Campaign`<br>`Common::String barter(Caravan c)` |
| [plugin/opal.cpp:3350](../../patches/engine/10-opal.patch#L3527) | Added | `Opal::Campaign`<br>`Common::String describeCargo(const int *amount) const` |
| [plugin/opal.cpp:3223](../../patches/engine/10-opal.patch#L3400) | Added | `Opal::Campaign`<br>`Market markets[33]` |

## Opal caravan dispatch and return

Validate the signed −6 order and reserve the leader, guards, mounts and cargo. Name the destinations in departure order. A due mission restores the party and prepares news once. Load the scene words separately for the ordinary receipt and interpret a snowbound return with a tagged speaker and random text choice. Keep history separate from settlement.

**Regression** - King of Dragon Pass. [Check the Jenestni receipt and the Dark Season avalanche](../king-of-dragon-pass.md#a-caravan-comes-home).

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:3224](../../patches/engine/10-opal.patch#L3401) | Added | `Opal::Campaign`<br>`struct Caravan { int leader, target, goal, size, mounted, foot, due; bool isEmissary() const { return size == 0; } uint sequence = 0; bool snowbound = false; bool passed = false; int item = 0; int raider = 0; int cargo[4] = {}; }` |
| [plugin/opal.cpp:3236](../../patches/engine/10-opal.patch#L3413) | Added | `Opal::Campaign`<br>`Common::Array<Caravan> caravans` |
| [plugin/opal.cpp:3258](../../patches/engine/10-opal.patch#L3435) | Added | `Opal::Campaign`<br>`void moveEscort(const Caravan &c, int direction)` |
| [plugin/opal.cpp:3237](../../patches/engine/10-opal.patch#L3414) | Added | `Opal::Campaign`<br>`Common::String outbound[2], tradeWords[13]` |
| [plugin/opal.cpp:3977](../../patches/engine/10-opal.patch#L4154) | Added | `Opal::Campaign`<br>`void returnCaravan()` |
| [plugin/opal.cpp:1168](../../patches/engine/10-opal.patch#L1345) | Added | `Opal::Encounter`<br>`Common::String destination` |
| [plugin/opal.cpp:1174](../../patches/engine/10-opal.patch#L1351) | Added | `Opal::Encounter`<br>`bool loadWords(int number)` |

## Opal treasure inventory

Load counts and strings by ID, stage two supported grants, enumerate distinct owned items in ID order and map a one-based row to detail.

**Regression** - King of Dragon Pass. Preview 476, give gifts, inspect Ralian Jewelry in Trade and check the ten goods cost.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:2990](../../patches/engine/10-opal.patch#L3167) | Added | `Opal::Campaign`<br>`int treasure[121] = {}` |
| [plugin/opal.cpp:2995](../../patches/engine/10-opal.patch#L3172) | Added | `Opal::Campaign`<br>`Common::String treasureList(int &count, int row = 0) const` |
| [plugin/opal.cpp:2993](../../patches/engine/10-opal.patch#L3170) | Added | `Opal::Campaign`<br>`Common::String treasureName[121], treasureDescription[121]` |
| [plugin/opal.cpp:635](../../patches/engine/10-opal.patch#L812) | Added | `Opal::Encounter`<br>`Common::Array<int> grants` |

## Opal treasure transactions

Resolve a one-based owned row to a treasure ID. Draw from the shared founding pool for partner stock. Resume a bid with the saved clan, preserving both currencies until agreement. Apply exchanges and accepted or renegotiated sales to both inventories. Foreign chiefs are generated on demand. Exceptional redirects remain incomplete.

**Regression** - King of Dragon Pass. Compare [buy, swap and sell](../king-of-dragon-pass.md#treasure-orders) after returning to Trade.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:3661](../../patches/engine/10-opal.patch#L3838) | Added | `Opal::Campaign`<br>`void nameTreasure(Encounter &r, int id, uint key, uint article)` |
| [plugin/opal.cpp:3674](../../patches/engine/10-opal.patch#L3851) | Added | `Opal::Campaign`<br>`void prepareTreasure(const Caravan &c, Encounter &r)` |
| [plugin/opal.cpp:3735](../../patches/engine/10-opal.patch#L3912) | Added | `Opal::Campaign`<br>`void resolveTreasure(Encounter &r, int action, bool resume)` |
| [plugin/opal.cpp:3434](../../patches/engine/10-opal.patch#L3611) | Added | `Opal::Campaign`<br>`Common::Array<int> treasurePool` |
| [plugin/opal.cpp:3652](../../patches/engine/10-opal.patch#L3829) | Added | `Opal::Campaign`<br>`static int treasureValue(int id)` |
| [plugin/opal.cpp:1151](../../patches/engine/10-opal.patch#L1328) | Added | `Opal::Encounter`<br>`int offered = 0, price = 0` |

## Opal disputed treasure

Return a one-based claim selector for the four marked items when the destination is their recorded owner. Return zero otherwise. Scene 910 removes the item from the order and clears the claim. Duck clans refuse ordinary treasure deals through scene 101.

**Regression** - King of Dragon Pass. Check the [two exceptional reports](../king-of-dragon-pass.md#exceptional-treasure-reports) against normal negotiation.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:3897](../../patches/engine/10-opal.patch#L4074) | Added | `Opal::Campaign`<br>`int treasureClaim(const Caravan &c) const` |

## Opal escort choices and leaders

Suspend an answer for troop counts, confirmation and optional leader selection. Sort eligible people by skill, show partial biographies and record the departing person.

**Regression** - King of Dragon Pass. Preview 476 and send three mounted and four on foot. Test both confirmation branches and check Saga or news.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:6955](../../patches/engine/10-opal.patch#L7132) | Added | `Opal::Component`<br>`int32 _sortOrder = 3` |
| [plugin/opal.cpp:403](../../patches/engine/10-opal.patch#L580) | Added | `Opal::Encounter`<br>`const Council *council = nullptr` |
| [plugin/opal.cpp:410](../../patches/engine/10-opal.patch#L587) | Added | `Opal::Encounter`<br>`int departed = 0` |
| [plugin/opal.cpp:420](../../patches/engine/10-opal.patch#L597) | Added | `Opal::Encounter`<br>`int escortBonus = 0` |
| [plugin/opal.cpp:429](../../patches/engine/10-opal.patch#L606) | Added | `Opal::Encounter`<br>`int farmers = 0` |
| [plugin/opal.cpp:425](../../patches/engine/10-opal.patch#L602) | Added | `Opal::Encounter`<br>`int32 foot = 0` |
| [plugin/opal.cpp:430](../../patches/engine/10-opal.patch#L607) | Added | `Opal::Encounter`<br>`int horses = 0` |
| [plugin/opal.cpp:415](../../patches/engine/10-opal.patch#L592) | Added | `Opal::Encounter`<br>`int limit = 0` |
| [plugin/opal.cpp:426](../../patches/engine/10-opal.patch#L603) | Added | `Opal::Encounter`<br>`int32 mounted = 0` |
| [plugin/opal.cpp:409](../../patches/engine/10-opal.patch#L586) | Added | `Opal::Encounter`<br>`Common::Array<int> people` |
| [plugin/opal.cpp:414](../../patches/engine/10-opal.patch#L591) | Added | `Opal::Encounter`<br>`int picker = 1` |
| [plugin/opal.cpp:47](../../patches/engine/10-opal.patch#L224) | Added | `Opal::Person`<br>`int status = 0` |

## Opal mission contests

Choose the leader skill or skill pair. Include favors and applicable campaign adjustments in the opposed roll. A successful route proposal sets the relationship and inserts a single sorted partner. A failed one can still pay out.

**Regression** - King of Dragon Pass. [A fourth trading partner](../king-of-dragon-pass.md#permanent-routes) changes the market tier.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:3436](../../patches/engine/10-opal.patch#L3613) | Added | `Opal::Campaign`<br>`int missionSkill(const Caravan &c, int op) const` |
| [plugin/opal.cpp:3443](../../patches/engine/10-opal.patch#L3620) | Added | `Opal::Campaign`<br>`bool negotiate(const Caravan &c, Encounter &report, int difficulty, int bonus, bool route)` |
| [plugin/opal.cpp:3464](../../patches/engine/10-opal.patch#L3641) | Added | `Opal::Campaign`<br>`void negotiateRoute(const Caravan &c, Encounter &report)` |

## Opal mission dialogue

Read lines and response labels from the scene word table. Keep action numbers when optional responses are absent. Resolve named substitutions and pronouns, selecting slash-delimited variants with a separate random stream.

**Regression** - King of Dragon Pass. Compare [interactive news and negotiations](../king-of-dragon-pass.md#the-road-to-market).

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:2942](../../patches/engine/10-opal.patch#L3119) | Added | `Opal::Campaign`<br>`Common::RandomSource wordingRandom{"opal-wording"}` |
| [plugin/opal.cpp:1153](../../patches/engine/10-opal.patch#L1330) | Added | `Opal::Encounter`<br>`void addLine(uint ref, Common::String &text)` |
| [plugin/opal.cpp:1149](../../patches/engine/10-opal.patch#L1326) | Added | `Opal::Encounter`<br>`Common::HashMap<uint, Common::String> labels` |
| [plugin/opal.cpp:1162](../../patches/engine/10-opal.patch#L1339) | Added | `Opal::Encounter`<br>`void offerChoice(uint action, uint ref)` |
| [plugin/opal.cpp:1148](../../patches/engine/10-opal.patch#L1325) | Added | `Opal::Encounter`<br>`Common::RandomSource *phrasing = nullptr` |

## Opal interception on the map

Retain region anchors and owner IDs. Given the destination and contacted neighbors, rank the clans along the trail after the feud roll. Zero means independent raiders.

**Regression** - King of Dragon Pass. [Picking an attacker](../king-of-dragon-pass.md#picking-an-attacker) changes the ambush and receiving inventory by destination.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:3827](../../patches/engine/10-opal.patch#L4004) | Added | `Opal::Campaign`<br>`struct TrailZone { Common::Point anchor; uint owner; }` |
| [plugin/opal.cpp:3836](../../patches/engine/10-opal.patch#L4013) | Added | `Opal::Campaign`<br>`int trailAttacker(int target, const Common::Array<Encounter::Neighbor> &neighbors)` |
| [plugin/opal.cpp:3831](../../patches/engine/10-opal.patch#L4008) | Added | `Opal::Campaign`<br>`Common::Array<TrailZone> trailZones` |

## Opal mission priority

For a nonempty list, return the index of the earliest due caravan, preserving send order for ties. GameServer.priorityScene peeks for negative remaining time. GameServer.nextScene can deliver an eligible order at zero or earlier when no report is pending. A resumed order has delay −50.

**Regression** - King of Dragon Pass. [Protect Blacktail with a second mission underway](../king-of-dragon-pass.md#one-bull-and-two-caravans). Proceed should open bargaining before the turn changes.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:3887](../../patches/engine/10-opal.patch#L4064) | Added | `Opal::Campaign`<br>`uint firstCaravan() const` |

## Opal scheduled reports and missions

Assign sequence numbers across both collections. A scheduled search returns the array size on a miss. Compare eligible entries by time then sequence and prepare the winner only when the previous report is finished.

**Regression** - King of Dragon Pass. [Reverse the order of a same-turn receipt and news](../king-of-dragon-pass.md#a-receipt-and-a-scheduled-report) and verify both appear exactly once.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:3054](../../patches/engine/10-opal.patch#L3231) | Added | `Opal::Campaign`<br>`uint firstScheduled(int when) const` |
| [plugin/opal.cpp:3906](../../patches/engine/10-opal.patch#L4083) | Added | `Opal::Campaign`<br>`bool nextIsMission(int when) const` |
| [plugin/opal.cpp:2988](../../patches/engine/10-opal.patch#L3165) | Added | `Opal::Campaign`<br>`uint nextSequence = 0` |
| [plugin/opal.cpp:6688](../../patches/engine/10-opal.patch#L6865) | Added | `Opal::Component`<br>`void prepareDue()` |

## Opal relations

Use the same alphabetical rows to draw and select allies, enemies and the two directions of favors. Resolve by ID against the current relationship, including newly signed alliances.

**Regression** - King of Dragon Pass. [Relations](../king-of-dragon-pass.md#the-first-alliance) lists the Anzarni under Favors Due and later under Alliances.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:5728](../../patches/engine/10-opal.patch#L5905) | Added | `Opal::Component`<br>`bool relationList(DynamicValue &result, const Common::String &attrib, int row = -1)` |
| [plugin/opal.cpp:437](../../patches/engine/10-opal.patch#L614) | Added | `Opal::Encounter`<br>`Neighbor *neighbor(int clanID)` |

## Opal negotiation context

Preserve original response numbers when hiding or showing a choice. Supply the patron bit mask and season number to the encounter interpreter. The current patron mapping is approximate.

**Regression** - King of Dragon Pass. [The changing moot choices](../king-of-dragon-pass.md#the-orlevi-moot).

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:380](../../patches/engine/10-opal.patch#L557) | Added | `Opal::Encounter`<br>`Common::Array<Choice> choices, hidden` |
| [plugin/opal.cpp:428](../../patches/engine/10-opal.patch#L605) | Added | `Opal::Encounter`<br>`int patronMask = 0` |
| [plugin/opal.cpp:310](../../patches/engine/10-opal.patch#L487) | Added | `Opal::Encounter`<br>`int season = 0` |

## Opal diplomacy and membership

Decode a slot as empty, one clan or a set. Use the initial groups as a fallback. Stash changed memberships by slot and collapse to a scalar when one remains. Carry affiliations, obligations, the tribe name, membership and royal clan across responses and campaign saves. Resolve a foreign ruler through the royal clan and resume a nested question after its answer returns. Count a stored clan set in a condition. Carry the signed player-clan value CB00 through property arithmetic and DIP7 saves. See [Storm Tribe after the election](../king-of-dragon-pass.md#storm-tribe-after-the-election).

**Regression** - King of Dragon Pass. [The Orlevi moot](../king-of-dragon-pass.md#the-orlevi-moot) and [election](../king-of-dragon-pass.md#the-first-king) test membership and kingship on both sides of a restart.

| Source | Change | Signature or declaration |
| --- | --- | --- |
| [plugin/opal.cpp:3018](../../patches/engine/10-opal.patch#L3195) | Added | `Opal::Campaign`<br>`Encounter::Diplomacy diplomacy` |
| [plugin/opal.cpp:3019](../../patches/engine/10-opal.patch#L3196) | Added | `Opal::Campaign`<br>`Common::HashMap<uint, uint32> initialGroups` |
| [plugin/opal.cpp:738](../../patches/engine/10-opal.patch#L915) | Added | `Opal::Encounter`<br>`struct Diplomacy { int affiliations[33] = {}; int obligations[33] = {}; int created = 0; int royalClan = 0; int royalDisfavor = 0; int ruler = 0; int contributions[33] = {}; bool related[33] = {}; int herds[33] = {}; int goods[33] = {}; int food[33] = {}; int guards[33] = {}; uint32 members = 0; Common::String name; Common::HashMap<uint, uint32> groups; }` |
| [plugin/opal.cpp:758](../../patches/engine/10-opal.patch#L935) | Added | `Opal::Encounter`<br>`bool clanBits(uint key, uint32 &mask)` |
| [plugin/opal.cpp:755](../../patches/engine/10-opal.patch#L932) | Added | `Opal::Encounter`<br>`Diplomacy diplomacy` |
| [plugin/opal.cpp:756](../../patches/engine/10-opal.patch#L933) | Added | `Opal::Encounter`<br>`const Common::HashMap<uint, uint32> *initialGroups = nullptr` |
| [plugin/opal.cpp:775](../../patches/engine/10-opal.patch#L952) | Added | `Opal::Encounter`<br>`void storeClans(uint key, uint32 mask)` |

[API index](../implementation-api.md) · [Events](lookup.md#events-and-numeric-attributes) · [Attributes](lookup.md#script-attributes) · [Hacks](../implementation-api.md#hacks) · [Quirks](../implementation-api.md#quirks)

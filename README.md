# ScummVM mTropolis compatibility

This experimental patch set lets one Windows x64 build of ScummVM run six English Windows titles and play part of the first season in a seventh. You’ll need your own game files.

**[Build the player](memories.md#build-the-windows-x64-player) · [Launch a game](memories.md#one-player-four-directories) · [Development diary](notes/dev-diary.md) · [Engine coverage](notes/authoring-coverage.md)**

## Games and setup

| Game | Setup | Progress |
| --- | --- | --- |
| The Day the World Broke | [Original files](memories.md#the-day-the-world-broke) | [World Works animation comparison](notes/owner-and-cursor.md#world-works-engineers-on-windows-95). [Door routes](notes/visibility-lifecycle.md#reassigning-a-door) and [control-bar recovery](notes/retail-binding.md#the-bar) passed. Retail loses the bar after the keypad. [Logo, terminal and mask checks](notes/windows-streams.md#regression-results) passed. [Full 3× replay and 12 branch checks](notes/fresh-notebooks.md#world-broke-control) passed. |
| Uncle Albert’s Magical Album | [Album](memories.md#stage-magical-album) | [Frog idle crash](notes/retail-binding.md#frog-on-windows-95) reproduced in retail on modern Windows only so far. [Ball expansion](notes/retail-binding.md#the-ball) now uses shared scene activation. [Thumbnail checks](notes/visibility-lifecycle.md#moving-a-print) passed across the trilogy. [New notebook through treasure and cold reload](notes/fresh-notebooks.md#seven-deliveries-from-the-same-notebook), assisted. |
| Uncle Albert’s Fabulous Voyage | [Voyage](memories.md#build-and-stage-fabulous-voyage) | [Fresh notebook through reel five](notes/fresh-notebooks.md#one-drop-of-oil), assisted with the known chest code. |
| Uncle Albert’s Mysterious Island | [Island](memories.md#build-and-stage-mysterious-island) | [Fresh notebook through credits and automatic exit](notes/fresh-notebooks.md#the-last-specimen), assisted. |
| Fairy Tale · A True Story Activity Center | [Windows v1.0c](notes/fairy-tale.md#build-and-play) | Assisted wins on all ten [word boards](notes/find-the-word.md), [both Jigsaws and 190 Trivia questions](notes/fairy-tale.md#painting-keyboard-and-activity-checks), three matching levels and both [Houdini acts](notes/find-the-word.md#houdinis-locks). [Photo filing](notes/find-the-word.md#photographs-on-windows-95), [journal restore](notes/alienwriter.md#last-spread-and-extended-input), painting, Set Builder and PDF export tested. |
| Fun with Architecture | [Windows 95 player](notes/architecture.md#build-and-play) | All 66 pages reached. All 45 shapes restored. [Slot chooser and print dialogs](notes/architecture.md#real-save-and-print-dialogs), [Zoom and export](notes/zoom-print.md) tested. |
| King of Dragon Pass | [GOG original](notes/king-of-dragon-pass.md#build-and-play) | [Council](notes/king-of-dragon-pass.md#council-and-advice), [travelers](notes/king-of-dragon-pass.md#divination), [two years of clan management](notes/king-of-dragon-pass.md#feeding-the-clan), [trade and ambushes](notes/king-of-dragon-pass.md#trade-replay), [overlapping missions](notes/king-of-dragon-pass.md#one-bull-and-two-caravans), [seasonal encounters](notes/king-of-dragon-pass.md#four-more-encounters-and-two-timers), [the first alliance](notes/king-of-dragon-pass.md#the-first-alliance), [two heroquests](notes/king-of-dragon-pass.md#the-making-of-the-storm-tribe), [tribe formation](notes/king-of-dragon-pass.md#the-orlevi-moot), [winning the election](notes/king-of-dragon-pass.md#orlev-stands-for-election), [the ten-year ring](notes/king-of-dragon-pass.md#the-ten-year-ring), [tribal arbitration](notes/king-of-dragon-pass.md#who-testified), [both post-ring quests](notes/king-of-dragon-pass.md#storm-tribe-after-the-election), [annual payments](notes/king-of-dragon-pass.md#two-bills-in-one-winter) and [short victory with a saved saga](notes/king-of-dragon-pass.md#judgment-in-earth-1343) in an assisted campaign. **Partial simulation. Experimental saves.** |

[One Windows build launches all four games](notes/windows-streams.md#regression-results). The engine now handles [point lists, image restarts and movie palettes](notes/windows-streams.md) without game IDs. The [laboratory monitors](notes/native-lists.md) now read the shipped text in all three Albert games. [Retail timing traces](notes/scheduler.md#native-order) let us replace both scheduling workarounds. [Earlier playthroughs](notes/phase-5-regressions.md) used automation and some puzzle assistance. All three Albert stories reached their endings from fresh notebooks. Album switched builds at the Cave. [Validation continues](CHECKLIST.md).

The [notebook fixes](notes/phase-4-gameplay.md#forty-usable-photo-slots-and-a-gallery-d-save) protect all 40 photo slots and let Island save in Gallery D. Back up older notebooks. Previously overwritten photos cannot be recovered.

## Help test

[Read the playtest guide](notes/human-playtest.md) and [download 15 checkpoints with photos](https://github.com/fpqc/uncle-albert-mtropolis/raw/refs/heads/main/playtesting/albert-checkpoints.zip). We’re especially interested in how Album’s timed puzzles feel at normal speed.

[Maisy's Playhouse](notes/maisy.md) is our eighth target. The loader reads all eight declared plug-in classes in a 691-record test. Full launch remains unverified and the detector still marks it unsupported.

[Project checklist](CHECKLIST.md) · [Engine API](notes/implementation-api.md) · [Hacks](notes/implementation-api.md#hacks) · [Quirks](notes/implementation-api.md#quirks) · [Build guide, research and playthrough notes](memories.md)

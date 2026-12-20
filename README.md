# Four games on ScummVM’s mTropolis engine

This experimental patch set lets one Windows x64 build of ScummVM run four English Windows games. You’ll need your own game files.

**[Build the player](memories.md#build-the-windows-x64-player) · [Launch a game](memories.md#one-player-four-directories) · [Development diary](notes/dev-diary.md)**

## Games and setup

| Game | Setup | Progress |
| --- | --- | --- |
| The Day the World Broke | [Original files](memories.md#the-day-the-world-broke) | Reached credits on an earlier build. The combined build passed 12 targeted checks. |
| Uncle Albert’s Magical Album | [Album](memories.md#stage-magical-album) | Found the treasure and reopened the ending save. |
| Uncle Albert’s Fabulous Voyage | [Voyage](memories.md#build-and-stage-fabulous-voyage) | Reached the ending. |
| Uncle Albert’s Mysterious Island | [Island](memories.md#build-and-stage-mysterious-island) | Reached both ending movies. |

All four games [launched on the same build](notes/phase-4-gameplay.md#windows-verification-after-the-print-fix). The Albert playthroughs used automation and some puzzle assistance. Validation is ongoing.

**Protect your saves.** Back up Albert notebooks [before photo 40](notes/phase-4-gameplay.md#the-fortieth-photograph-in-retail-voyage). In Island, [Gallery D doesn’t save](notes/phase-4-gameplay.md#saving-across-the-last-gallery). Save in C, then start a fresh save on the stele page after collecting the fragment.

## Help test

[Read the playtest guide](notes/human-playtest.md) and [download 15 checkpoints with photos](https://github.com/fpqc/uncle-albert-mtropolis/raw/refs/heads/main/playtesting/albert-checkpoints.zip). We’re especially interested in how Album’s timed puzzles feel at normal speed.

[Project checklist](CHECKLIST.md) · [Engine API](notes/implementation-api.md) · [Build guide, research and playthrough notes](memories.md)

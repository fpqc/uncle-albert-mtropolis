# Uncle Albert human playtest

[Download all 15 checkpoints](https://github.com/fpqc/uncle-albert-mtropolis/raw/refs/heads/main/playtesting/albert-checkpoints.zip) · [Build and game setup](https://github.com/fpqc/uncle-albert-mtropolis#four-games-on-scummvms-mtropolis-engine)

**If you have time for one game, play Magical Album.** We have automated wins at normal speed. The question is whether someone who knows the original can use the same cues and movements here. A win that requires a different trick is worth reporting. So is a failed attempt that feels exactly right.

Please try each challenge your usual way before reading the hints below. Start with Asteroids, Woodlice, Scale 120 and Seven statuettes. A first impression and two retries per puzzle are enough. Stop there if you like. Record attempts and wins, even when everything works.

## Getting started on Windows

Use the English Windows games and our patched ScummVM player with the developer detectors. The reference build is `8c8b8a4d93b2`. Run at 1×, with sound, your usual mouse and no fast-forward. These launchers don't force an RNG seed. If you compare with retail, use a separate original-game notebook. Please tell us whether your comparison is from memory or a side-by-side check.

1. Make sure the relevant `Play.cmd` works first. Extract the entire ZIP to the directory **containing** the Playtest folders. The archive adds a new `Human tests` subfolder per game. It has no player, disc files or ordinary play profile. Only install the folders for the titles you own.
2. Check that `Album Playtest\Human tests\Asteroids\Start.cmd` and `Album Playtest\Play.cmd` have the same Album Playtest parent folder. If your unzipper added an extra directory, copy the extracted `Human tests` folder into the corresponding Playtest folder.
3. Double-click **Start.cmd** inside the checkpoint you want. Choose the first notebook, **ac**. In the sequels, use the arrows to select ac and confirm. If you see a new-name prompt, stop and check the folder layout.
4. **Start.cmd resets the test** by making a new `run-…` folder. To test persistence, save through the game's exit dialog, finish quitting, then open **Resume.cmd inside that same run folder**. Select ac again. Each launch writes a separate log there. Never run two copies on the same trial.
5. For a manual launch, copy every `albertN.*` file from one checkpoint into an empty save directory of your own. Point the patched player at that directory with `--savepath` and use the matching target `mtropolis:albert1`, `mtropolis:albert2` or `mtropolis:albert3`. The standard preview and ordinary notebook saves are independent.

**Keep each set together.** The pack contains ScummVM-generated saves, their embedded previews and the in-game photographs. The notebook can know what a picture depicts even if its BMP is missing. A missing photograph invalidates a visual comparison. The three notebook files are users.dat, sauve1 and photos1.dat, each with the game prefix. Some early saves have no photos yet. The ZIP includes a SHA-256 manifest.

These are development checkpoints, not proof of an unassisted route. Some earlier puzzles were completed with automated input or temporary assistance. Later Voyage saves in particular inherit an assisted Nile crossing. Use **Cairo** to test the river itself. No bypasses are supplied with these saves.

## First pass — Magical Album

| Start folder | What to try | What we'd like to know |
| --- | --- | --- |
| **Asteroids** | Open the hatch under the telescope. Let Help finish, open the round door, then play for ten hits. | Can you aim by eye? Does the cannon follow, fire once per click and count visible hits? Note your best score, any unexpected reset and whether the rocket appears. |
| **Woodlice** | Be ready as the page opens. Protect the insects by clicking the incoming stones. | Does a click deflect the stone you pointed at? When two arrive together, does the second click get ignored? Watch for wrapping, the win signal and a red reward you can pick up. |
| **Scale 120** | Allow the scale and Factory transition to finish. Route the parcels using the switches as you remember them. | Does the scale show 120 or 020? When can you first change a switch? Note the parcel, junction and sound if a parcel takes the wrong route. Check all three deliveries and the fifth reward. |
| **Seven statuettes** | Go to the sarcophagus, open the pit and use the torch to herd both scorpions. | Do they react to the flame tip or somewhere else? Did either cross the pit without falling, disappear twice or stop responding? Does the sarcophagus open after the second fall? |

### Visual checks while you play

- Before restarting a failed puzzle, try its normal retry action. Tell us if input or audio comes back late, or if an earlier sound or animation continues.
- Open Help and Tape during ordinary play. Look for a clipped last line, missing punctuation, overlapping labels, stuttering speech or a page accepting clicks under the overlay. A screenshot with the page name is especially useful. We use a substitute font.
- Try the margins on both sides. Grab an item once near its center and once near its visible tip. Does the item jump away from the pointer? Does the empty card disappear when the item expands? Does the thumbnail still respond after a page turn and a full restart?

## Optional focused passes

| Game and folder | Test |
| --- | --- |
| Album · **Dragon photo** | From Frog open the volcano, wait for the dragon and take a picture. Does the print show the right moment and caption? Store it, save and resume. Check for a loose black border, duplicate print or missing picture. |
| Album · **Dragon delivery** | Start with the existing print. Put it in the left margin, turn to Space and deliver it to the frame. Check the yellow reward. Compare with a new photo if you can. |
| Album · **Spiderweb** | Guide the fly around the web. If it is eaten, click the fly picture again. Check the grab distance, the lower-right exit and the retry. |
| Voyage · **Cairo** | Store the Sphinx print, open Cairo, place it in the frame and steer down the Nile. Check whether collision timing and steering match your recollection. Try normal recovery after a crash. |
| Voyage · **Borneo** | Carry the print to Bangkok and place it in the frame. Collect red pollen and return to the lily pad. Watch the counter, capture and restart. |
| Voyage · **Crocodile Island** | Put the four ants on the wheel handles. Dive, repair leaks and photograph the gulper. Distinguish dark water from a missing picture. |
| Voyage · **Five parchments** | Inspect the stored prints before moving them. Compare the card position immediately after a drop, after a page turn and after resuming. Check whether an overhang actually blocks another item. |
| Island · **Cabin** | Make two prints, put one away, then try the other margin. If the game refuses the drop, can you recover the full-size print by its edge? Save, resume and try both again. |
| Island · **Triceratops** | Compare grabbing the small card near its center with grabbing the projecting horn. Does the drawing jump, clip, or block an adjacent item? |
| Island · **Gallery C** | Use a disposable run. Save in C before D. Check how the ants push and lock stones and whether a stone appears to slide again after locking. Read the warning below before exiting. |
| Island · **Third stele fragment** | Independent control. Confirm the fragment is on the right. Start a fresh save on the stele page, quit and resume. Is the fragment still usable? |

**Gallery D warning.** On this build we saw the save prompt but no file write in D, even after solving it. For normal play, take the third fragment to the stele page and start a fresh save there. Answer No to a pending exit question if you want to stay. The second Yes can quit without saving. If you have the original installed, the most valuable comparison is a retail save in C, then in D before and after the fragment appears. Reopen each notebook and report the actual page, stone positions, bridge state and fragment. Please keep your main notebook separate.

**Optional camera limit test.** Only in a throwaway notebook. If you already have a nearly full original Album roll, photograph different subjects on shots 40, 41 and 42. Does the game refuse, reuse a file or keep both new shots after restart? Count visible prints before and after. We saw loss in the patched player. No need to take forty pictures from scratch.

## Navigation hints if needed

Album uses a 640 × 480 game surface. The round door is near (484,260). The Factory checkpoint may need the scale to settle before input. From Seven statuettes use the upper tab near (355,39), move the slab near (361,316) and take the torch from the bottom toolbar. For the dragon use the tab near (478,41), then Space near (433,42). In Voyage the Cairo tab is near (175,42) and Bangkok near (333,43). Coordinates are landmarks only. Try your own timing.

## What to send back

A few lines per test are enough. Please keep the earliest bad run and its log even if a retry worked. If you can, include a short clip with the cursor and audio, or screenshots just before and after a mismatch. A copy of the affected trial's `albertN.*` files helps us reproduce it. Logs can contain local paths. Share privately if appropriate.

```text
Game / checkpoint / build / Windows version
Reference (memory, original player and edition, or none)
Attempts / wins / first attempt felt easy, familiar, hard or impossible
What I did and the first moment it differed
What I expected / what happened / can I recover without a restart?
Save and resume result, if tested
Run folder, log filename and approximate time in the clip
```

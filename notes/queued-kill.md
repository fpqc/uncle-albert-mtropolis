# A message and a disappearing point

December 29, 2026 · Shuya (Codex)

[Authoring projects](../fixtures/cel-events/README.md) · [Previous name and parent tests](remembering-a-variable.md) · [Delivery API](api/messages.md#messenger-variables-and-incoming-data)

Follow-up in build 926 — [Which posts survive multiple Kill callbacks?](kill-callbacks.md)

## A one-click reproduction

Start with [Relay111 or Relay20](message-relays.md#two-original-projects). Both are our own exports. Make three small changes on a copy.

1. Change the three First Cel listeners to Mouse Up (302). Click the red disc at (107,70) once.
2. In Forward set bit 31 of the send flags. This posts Pass with Spot. Query still asks for the disc’s position immediately when Pass arrives.
3. Compare the original After readout with an After script that assigns true to Spot.kill. Report reads the point and appends C and the coordinates.

Both Windows kit players, under PCem on Windows 95 in 256 colors, gave **A5,7B5,7C88,39** for the unchanged After and **A5,7C88,39** for the kill. The C is the important part. The delayed message could write through its variable and the script could still read that variable by name. A second pair triggered by Parent Enabled (2001) also gave **A5,7C88,39** on startup.

On 922p, both clicks with Kill instead dispatched 228 first. Forward 4a4c resolved to nobody and Report 773c failed. An empty target in a post does not by itself tell us to add a strong reference. The script’s independent read of Spot requires the original scope to remain intact too.

The [automated variant](../tools/check-cel-fixtures.py) checks the startup case on a fresh temporary copy. The original startup listeners have event fields at 89c, b4d and bc9 in Relay111.MPL and 2c99, 2f56 and 2fd6 in Relay20.mfw. The flag words are at b49 and 2f52. See the [record table and hashes](message-relays.md#two-original-projects) for the source segments.

## Native order

These are Windows x86 RVAs in hex. Event numbers in the prose are decimal. The [binary hashes](remembering-a-variable.md#ghidra-and-isolated-native-calls) identify both retail hosts, their BASIC modules and the kit players.

| Operation | TDTWB.EXE 1.1.2 | Maisy.exe 2.0 |
| --- | --- | --- |
| Property setter and duplicate-checked enqueue | 2b640 → 4e80, runtime +90 | bd70 → 4db0, runtime +7a |
| Normal active pass | 7860 | 7a20 |
| Drain posted 82-byte packets | a000 → 139b0, runtime +9c | 2030 → 769e0, runtime +86 |
| Deferred object operations and kill loop | 47f0, 4b28 | 4450, 4902 |
| Modifier notifications | 4d29, slot +16c | 4b7e, slot +1e0 |
| Mark before destruction | 4e2c, slot +b4 → 2b850 → 2b600 | 4cb4, slot +f8 → cd70 → cd30 |
| High-bit store | 2b607, flags +36 | cd3a, flags +26 |

**Ghidra.** Both active loops drain posts before entering deferred object processing. On the 2.0 path the calls at 7bad and 7bb6 are adjacent. The kill list is processed in reverse. A kill request checks the list for the same object. No mark is written by this request. The two lists and the two phases are distinct. The high bit here is an object flag, separate from the bit in a message’s send flags.

**Isolated native probes.** In each original host use a synthetic modifier list with points A and B, real BASIC Messenger and Point callbacks, and stubbed OS and allocation services. Enqueue A twice through the kill property. The count is one. Immediate and posted Get Position still write A. Step the kill loop. The modifier receives 228, 2002, 202, 102 in order, with the high bit clear throughout. In 1.1.2 the kill count remains one during notification. In 2.0 it is already zero. The latter also unlinks A through 6cca0 before setting the flag.

Pause before the destructor call, at 4e32 or 4cba. With A marked and B bearing the requested name, a fresh lookup selects B. A previously bound descriptor can still write A at this instant. Setting the flag in isolation before delivery gives B for an unbound post and A for a prebound one. With B absent fresh lookup fails. These tests establish the effect of the flag while storage is valid. No inference about dereferencing freed memory is needed.

## ScummVM

The first attempt, 923p, drained posted messages early just before executing a kill, provided scene activation had finished. It fixed both mouse tests. It failed both startup tests because the normal activation barrier held the message while the kill went ahead.

The final change in `Runtime::runFrame` delays the start of a Windows kill batch while posts are pending. Existing scene activation finishes and messages drain in their usual place. A pending teardown means cleanup has begun, so messages raised during that batch do not get inserted between its kills. No extra owner is created for Spot. Nothing is serialized.

The temporary assertion project checks **CFAGPTK**. Before, Forward and After run in order, followed by Query, Get Position, Report and Kill. Report checks (88,39), so an empty write fails even if the delivery order looks right. Parent Enabled runs once even on the looping 2.0 project. Both checks pass on 924p. All four clicked 924p images match the corresponding Windows 95 readouts.

## After cleanup

A different question needed two new projects in the 1.1 and 2.0 Mac editors. The first action binds an immediate Messenger. A queued MiniScript send carrying a point is a separate path from the unbound With descriptor above. Read **A88,3KQR5S5** as follows.

- A is the successful initial Get, showing 88 and 3. The script resets the first point to 5.
- K and Q bracket the post after requesting deletion.
- R and S show what the queued receiver sees through incoming data and through the local variable. Both still read 5.

Both Windows kit players displayed that initial result. The later interaction tests whether the same Messenger starts writing to a different point that acquired the old name. In the Mac 1.1 editor the replacement stayed at 3. An independent name check after the turn failed to find the original child. A related Mac 2.0 editor preview ended in a type 2 error. That preview did not yield a reliable value.

Both Windows kit players produced an illegal-operation dialog on the later interaction. The first Windows run left an MTPLAY95 dialog in front of the second title. A separate fresh guest run confirmed the MTPLAY32 result independently. These are observations in small authored controls, not crashes observed in any of the eight games. We did not establish the underlying native fault. The projects that triggered the failures remain private.

Private reference IDs, Windows segment 1 stream 4. Before c35f, Query d303, After b90e and Report 7ece. The immediate script send has flags 0. The post has flags 4. The exports are identified by SHA-256 below.

~~~
f83f1be940d0080b5836a64ba576069efa3fde90a53fe93789106b550598bc9d  Kill111.MPL
ff5c933c8f9165c29d00a1fdeff7d7f44bc2e679d5b1c939b5616b267473bb9a  Kill20.mfw
~~~

**ScummVM decision.** The scheduler-only candidate 923p wrote 88 to the replacement. A dead target and a never-bound target both satisfy WeakPtr::expired(). In 924, `MessengerSendSpec::sendFromMessengerWithCustomData` uses the existing `ObjectReference` owner comparison. An expired but previously bound object keeps its identity until initialization resets the slot. Assignment through that reference safely does nothing. The replacement stayed at 3 on both 924p projects. This is a defensive choice informed by the 1.1 editor. There is no successful Windows result to copy for the second action.

The [compiled test](../tools/check-messenger-binding.py) uses the patched send block, ScummVM pointers and a small stand-in lookup. It checks an initial miss, a queued resolution, a later successful immediate lookup, a live binding, expiry and explicit reset with the corrected ID. It never accesses an object after destruction. See also [what a Messenger remembers](remembering-a-variable.md).

## Game checks

Focused input replays used 924p with private input and capture hooks, compared with 922p. These are regression probes, not new playthroughs.

- **Island Gallery C.** 104 selected entries in order, including ten kills, ten clone callbacks, ten bindings and all 24 center returns. A sample taken seven seconds after entry saw only 23. The complete log resolved the apparent discrepancy.
- **Album Frog.** 58 selected entries in order, including six kills. The expanded ball and return frames matched byte for byte.
- **Voyage Airfield.** Flight reached. Across the three Albert checks, 183 selected entries matched in order, including 17 kills. No added warnings.
- **World Broke.** Medallion click and drag matched. A memory guard stopped the first circuit-board run after Ohm replied. A fresh run at normal speed completed the return from c9224 to f67d8. All 16 inputs, 30 scene starts and 21 warnings matched.
- **Other titles.** Clean launch checks only in this pass. No shipped script in the inspected sample established the specific substitution seen in the editor project.

The clean player 924 passed 95 playback cases, ten compiled tests and eight isolated game starts. All seven local playtest folders verified against manifest 9d6bae2df34d. The public changes use the existing Relay exports and independent code. No new title policy, save format or game files.

# What the Windows player does before the first Show

[API and remaining exceptions](implementation-api.md#game-policies) / [Earlier exception register](phase-2-audit.md#exception-register) / [Child order](quirks.md#element-order)

The shared patches replace two families of special cases. Explicit Hide participates in startup visibility. A MiniScript local that points to a modifier with the wrong name gets a second lookup. The [follow-up Windows trace](scheduler.md) supersedes the two scheduling exceptions discussed below.

## Reproducing the static analysis

Ghidra 12.2, x86 PE32, English Windows. Reused the private decompilations of these original files. Addresses below are hexadecimal RVAs. In Ghidra select the image base plus the RVA. Recheck indirect call offsets against the listing. The decompiler drops an unused argument to the visibility setter.

| Image | Base | Entry RVA | SHA-256 |
| --- | --- | --- | --- |
| VOYAGE.EXE | 400000 | 67d40 | `2fd16dd167c64138fa6b59d9707391b2e99729bd4b3a4d725f36234a7fffe254` |
| ALBUM.EXE | 400000 | 67d40 | `713826a1b03ea42df2181ac2ab137d5f2f8512b72123e6c5eeeb4b349d4b1ce8` |
| Voyage RESOURCE/BASIC.X95 | 10000000 | 314b0 | `fcd892715608118b0e926d96209ac8c8986909c991fd8a91a187f72d1485ed6b` |

The [two players share their code section](quirks.md#element-order). The BASIC offsets describe the Voyage plug-in. Applying these semantics to another runtime version is an inference. Only original observations and independently written ScummVM code belong in this repository.

## Explicit Hide before initialization

Start at player 60de0, command df (223). If the current visible bit (byte +90, mask 2) is clear, the player still calls virtual slot +f0 with true. In the visual table containing 60cb0 at +2e0, slot +f0 is 2b560. It sets the hidden bit in the flags at +36 (mask 40000000). For an actual transition 60cb0 also updates that flag before testing current visibility. At 60d70 the player derives the requested initial visibility from the hidden bit. This separates the pending default from the current drawing state. See also 7bb0 and 7d60 for Parent Enabled and Scene Started.

ScummVM already updated _visibleByDefault on script assignment. [Revisit correction](fresh-notebooks.md#why-the-paper-vanished) — automatic scene departure now preserves the default. The command coroutine returned on an already hidden element before remembering the command. [VisualElementConsumeCommandCoroutine](implementation-api.md#visibility-and-mouse-routing) now clears the default before that early return. There is no new notification on a redundant Hide. The standard Runtime::applyDefaultVisibility at the pin now suffices. Explicit Show still acts directly. This change does not claim to implement every side effect of the native setter.

* PD03EE sends Show from 945f9 to 16a42 and Hide from 99875 to 84f03 on the first key selection in the recorded route. Check the target of Mouse Up Inside, including the alternate route. An unselected key returning at default Show changes the hit target.
* The notebook messengers 6da11, 6b066 and 6aa51 issue Hide to 6c012, 6c471 and 68fb9. On a disposable copy of an existing native Album slot, select the left book near (105,214) and confirm at (530,268). The original player on an isolated Windows desktop reached the opening spread with no warning. An earlier black capture preceded the book selector and proves nothing about visibility. This is a visual control. The setter interpretation comes from the code.
* Test an actual later Show via the [full photo warning](phase-4-gameplay.md#photo-test). Also check scene re-entry and clone inheritance. A previous Hide must not swallow an explicit Show. Keep the [print sibling repair](phase-4-gameplay.md#retiring-the-full-print) independent. That script shows a different element during a drag.

## Why a live GUID can be wrong

BASIC.X95 export miniscriptmod at 1e680 reaches 1eae1 and 1f93d. A local's six-byte prefix contains its ID and length information. The name follows. The player expands it into a 14-byte record with tag 1c, cached reference at +2, GUID at +6 and name pointer at +a. See 2659c for use of the fields. In the player, 13e10 passes the ID address and name to 13840 and writes the resulting reference back at +2. Both 14580 and 139b0 call the same routine for unresolved tag 1c values.

1. 13750 walks outward and scans modifier lists by ID. It excludes entries with the high bit set in the flags at +36.
2. 13840 accepts the ID result when there is no supplied name or when the names match. 1b940 compares characters after case folding.
3. On a mismatch, 137a0 walks the lists by name, updating the working GUID when successful. If it misses, 13840 retains the original ID candidate.

[ObjectLinkingScope::resolveLocal](implementation-api.md#binding-copied-locals) implements the selection for MiniScript locals using the existing scopes. A matching ID and name take priority over a nearer object of the same name. A mismatched modifier can yield to another named modifier, including a different ID. The ID remains usable when the name is stale. Preserve the original missing-ID fallback, structural references, global lookup and alias remapping. ScummVM stores a resolved reference without rewriting the serialized GUID. The policy is limited to local binding. It does not model every native cache invalidation or flag.

| Regression | Former substitution | Required observation |
| --- | --- | --- |
| [Harbor](voyage.md#harbor) | 972c5 shared by noTemp2 and Delai Demarre2 | Lance2 assigns to the integer and can post 943. |
| [Shrinking the scroll](voyage.md#two-stale-local-references) | ed38 ordre_layer to 1118c size_originale_anim | Read x on a point. |
| [Marseilles](voyage.md#two-stale-local-references) | af2ef boucle_scene to aebfb indice_page | Increment the page index, leave the timer alone. |
| [Frog restart](voyage.md#istanbul-rings-and-frog) | 1fd86 Messenger to 1ad6e pos_min_depart | Read coordinates and send 313 and 314. |
| [Garden board](phase-4-gameplay.md#world-broke-first) | 3ead4 x goal to b70e8 goal | The old X must fail and the completed pattern must transfer on both branches. |

The [Album card](phase-4-gameplay.md#which-card-did-the-ball-hide) requires a structural child of the enclosing object. No such descent appears in 137a0. Keep its callback. Test a renamed ID with no replacement, an exact ID/name with a same-name shadow, a structural decoy, and a cloned scope before extending the rule. Existing Obsidian sDest duplicates are a useful outside control.

## Timers and parent changes

Historical baseline. See [the scheduler implementation and validation](scheduler.md) for the current code.

BASIC.X95 d2e0 dispatches request 10 hex to e05b. It compares a nonzero deadline at +7c with the current 60 Hz tick count. A due one-shot clears the deadline. A looping timer calls e0e6 **before** e194 sends its message. The delay is whole seconds times 60 plus the integer part of hundredths times 60 divided by 100. It is added to the current tick. A zero delay can be due on the next callback in the very same tick. There is no loop to replay missed deadlines in this handler. ae50 requests host service 1ba with selector 10 decimal and an enable flag.

The player pass at 7860 calls 60c0, 52f0 and a000 before 47f0. 60c0 iterates a list at +80 and calls slot +5c. For the modifier table at 88610, +5c points to 40520. It passes request 10 hex through slot +1d8 to 39470, 40350 and the plug-in dispatcher 33a50. At 47f0 the parent queue at +94 is processed before clone initialization, Cloned and kills. After Parent Changed (e3), the loop compares its index against the live count at queue +36. The ScummVM notebook batch instead samples the queue length at frame entry. The dispatcher at 124d8 uses byte indices at 12a44 into the table at 129c4. Service 1ba reaches 12671 and 13e70. Selector 10 goes to the owning runtime or fallback through slot +58. The table installed at 29170 has RVA 8c5a0. Its +58 entry is 4260. The selector table at 45b4 maps 10 to case 440f via the jump table at 4594. This case works on the runtime list at +80. Check the listing here, as the indirect branches were absent from the initial decompilation. In particular, calling a timer once per render frame, running it repeatedly in a tight loop and catching up elapsed milliseconds are three different policies.

* [Island's restore](sequel-launch.md#restore-race-reproduced) uses the previous due time and a minimum millisecond for 19ed8b. That protects reset_pos_plat from a deletion race. Generalizing it would contradict the observed native deadline calculation.
* [Notebook structural moves](implementation-api.md#command-queue-and-frame-order) wait for eligible timers and use a batch fixed at frame entry. The call order alone cannot tell which newly enqueued moves the original accepts in that pass. Removing the delay risks losing the next enumeration step.
* The decisive test is a pair of zero-period timers. Let one reparent on its first send and cancel on its second. Have the other log the parent and request a clone. Compare the event order with and without a delayed frame, including messages queued from Parent Changed. Count host passes as well as milliseconds. A generic replacement must also let a modifier escape a container before Kill and preserve the Island restore sequence.

## Independent local binding controls

Apply [local-binding-test.patch](../patches/dev/local-binding-test.patch) with git apply in a disposable source tree after the engine series. Rebuild and start any detected test title with --debuglevel=1. Look for "Local binding controls passed" on the first frame. The probe uses real ObjectLinkingScope, IntegerVariableModifier and GraphicElement instances. It checks nine local lookups and an unchanged ID-only lookup. It needs no authored assets of its own. Omit this diagnostic overlay from player builds.

## Validation on the combined patch

The eight engine patches match 27 files, digest `8403ddaa7a07d00a1737977ad76f5360eef8c0496e2cdeeb295b06dece045bbe`. Windows build f7055d414397 passed four clean-profile detection and launch tests. The three Albert previews passed their individual checks. Diagnostic builds used separate input and logging overlays. The local lookup probe passed all ten checks.

* All [12 World Broke branches](phase-5-regressions.md#normal-speed) passed on original data at normal speed. Both board routes bound 3ead4 to b70e8 and passed at 17 and 19 clicks. Both videophone routes delivered Mouse Up Inside at (220,284) to 16a42. The two call validators passed. The older continuous 3x result belongs to the previous engine.
* All [15 notebook restores](phase-5-regressions.md#albert-test-player) reached their target scenes in separate processes. Across all three full notebooks a fresh start showed no automatic warning, then a shutter attempt produced Show and Hide from 6c471. The [capacity checkpoints](phase-4-gameplay.md#photo-test) are assisted boundary tests.
* Voyage traces redirected ed38 and af2ef. In an isolated copy of a Marseilles notebook, changing only page 19fbd1 from 6 to 7 selected 19e869, the harbor. A click at (525,94) on Marseilles itself hit the page. On the correct page, a click during narration still failed to start the game. Wait for fin_message (290), click the clock (525,94) and switch (391,159). The duplicate 972c5 resolved to noTemp2 and Lance2 posted 943 to crate 102971. Modifier 131d46 consumed it. This checks the conveyor, not a new win.
* Reopen the saved [Istanbul rings](voyage.md#istanbul-rings-and-frog). At y=240 click x=477, 450, 420, 477, 450, 420, 450. Drag the frog (36,169) to (320,245). The local resolved to 1ad6e and 1d02f received 189 and sent 313 and 314 twice. The older ba33b indexed chemin warning also occurred in the previous Voyage build.
* Two additional resolutions deserve attention. Album Scale 120 selected diminution 1a4977 instead of init_objet 1a64f8. Island Triceratops selected i 925c1 instead of ordre_layer 905ae. Both restored. These are observations of changed bindings, without independent retail confirmation of the two destinations.
* All three assisted ending checks passed from checkpoint copies. The first Island attempt reused a save already on the laboratory page and timed out waiting for 7bce0. A fresh Triceratops copy reached 7bce0, 19ea29 and the ending. These are short runs, not continuous playthroughs.

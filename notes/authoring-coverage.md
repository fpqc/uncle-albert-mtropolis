# What can the player do?

The original editor lets an author attach instructions to objects by picking tools from a palette. Counting those tools gives a useful measure of breadth. A single tool can have dozens of settings. This measure gives no extra credit for those settings, and no guarantee of perfect playback.

Counted against the supplied mTropolis 1.1 Quick Reference p. 2 and 2.0 Quick Reference p. 1, with the matching Reference Guides chapter 12 for identification. The manuals stay private. This is a source audit of the whole patched ScummVM player at 9ca02c508481, including inherited work. Count one per labeled palette button with an identifiable runtime action, including partial behavior in at least one version. Exclude loaders alone, empty handlers, third-party kits and editor-only tools.

| Palette | Version 1.1 | Version 2.0 |
| --- | ---: | ---: |
| Logic | 21/21 | 21/21 |
| Effects | 11/12 | 11/12 |
| Extras | 4/11 | 5/17 |
| Network | absent | 0/6 |
| Total | 36/44 | 37/56 |

**The common core is 32/33.** The two manuals show the same core. This does not establish that every 2.0 binary variant loads. The 2.0 count includes an image viewer substitute for Print File. Excluding it gives 36/56.

## How to reproduce the count

Read the patched tree under engines/mtropolis. Follow the event handler through to its action or the variable through to its value. Debug status labels can lag code changes.

- Logic in modifiers.cpp includes Behavior and MiniScript, six messengers, eight variable types and five scene, assignment and persistence tools. ReturnModifier calls addSceneReturn even though its debug label says None.
- Effects in modifiers.cpp cover two transitions, four motion tools, sound effect, text style, graphic, color table and image effect. SimpleMotionModifier starts bounce and slide actions. ImageEffectModifier::applyTask sets shading for bevels. These count even with incomplete options. Gradient has an ID in data.h but no matching implementation.
- Extras in plugin/standard.cpp include media cues, cursor, list and object reference. The old CursorModifierV1 path in modifiers.cpp still warns. A working standard kit path earns one count only. Panning, Fade, Navigate and OpenTitle get no credit for registration. No working panorama messenger, panorama navigation or track control identified.
- Version 2.0 adds MIDI, Point Motion, Open Application, Print File, Window Prefs and File. PrintModifier opens an image viewer for the external bitmap. It is separate from the construction canvas PDF export. OpenApp has an empty action. No equivalent implementation identified for the other four or the six network buttons. A similarly named independent plug-in does not count.
- Separately, the 1.1 Quick Reference pp. 6–7 lists **20 MiniScript functions** counting spelling aliases once. All 20 have dispatch and execution code in miniscript.cpp, BuiltinFunc::executeFunction. Sixteen handle numeric operations, two convert coordinates and two convert numbers and strings. The 2.0 Quick Reference pp. 15–16 expands that list to 44. The same 20 match by operation. I found no matching built-in dispatch for the four new character and case conversions, eleven string extraction and counting functions, three edits, two searches, two comparisons or CanGet and CanSet. This counts names and operations, without assuming a compiled 2.0 project can run. It leaves object properties, commands and error cases unscored.

For example, the Caracas toucan tests whether leaving the screen repeatedly restarts a timer. Both the boundary detector and timer counted as present even before that interaction worked. See [the timing test](phase-4-gameplay.md#the-toucan-and-the-boundary-flag), [implementation inventory](implementation-api.md) and [gameplay checklist](../CHECKLIST.md).

# Fairy Tale journal and AlienWriter

## Windows evidence

Use the [v1.0c layout](fairy-tale.md#build-and-play). FT_2.MPX SHA-256 e7aa2d5a59d6a0404136f1056a23a859b46c6479cb5fe4eadffd406c96a7aa87. RESOURCE/ALIEN.R95 is x86 PE, entry RVA be20, SHA-256 dd03685af012cac212bb1e33031a378bd44172e1d29654d625a486a157a06a5e. See the [first failure and four program offsets](zoom-print.md#journal-is-a-separate-loader-failure). The local tests below used the patched engine and scripted input. The retail findings are static Ghidra analysis.

The plug-in exports AlienWriter (1000), XCodeLibraryStnd (358e) and CodeExecuterACod (7888). The last registers 7fbe, which calls the instruction dispatcher 8827. Calls go through 8ebc. The descriptor includes an argument count at +3a and an extra output argument when bit zero at +3b is set. Operand resolution at 9515 distinguishes the frame register from the PC. A branch at 96fe adds its displacement to the instruction address. Compare at 97a2, conditional branch at 99a3 and condition materialization at a8a9 explain two stages of a script condition. Testing a comparison result and testing the resulting Boolean are distinct instructions.

All ten revision-one records have a little-endian 2 after the name, two tagged events, 26 bytes of settings, a little-endian length and a program followed by 55 bytes including the language, compiler and executor names. The length plus 107 matches the loader's subobject size. Within the program the offsets are **big-endian**. The code starts at 24 and ends at the offset in +12. Instructions 16 d6 and 16 d8 push a local reference or PC-relative string. 04 d8 references a library descriptor. Address operands are offsets into the program or the emulated frame. No imported code runs.

## What the four programs do

* Journal scene 43284, Diary 4308d. Keyboard messenger 4697f sends Jrn_AddChar 900/147. MiniScript 4065c runs first, AlienWriter 452d7 reads bActive, iCurrLine and the line containing the caret, and MiniScript 46031 applies the edited values. The project supplies the underscore, the 25-character limit and the 19-line limit. The engine provides string operations, comparisons, variable access and actual line indexing.
* On Jrn_DeactivateText 900/145, 4353a removes the caret from the current line buffer. MiniScript 42a37 runs before 44e64 writes the page to GS / Jrn / lsEntries. The journal's list is one-based. Jrn_FlipPage 900/91 invokes 42ed4 to store the old text and retrieve the new entry. Long entries use a second index 36 higher. Check the two different split paths separately. The deactivate program contains a different start argument for its second GetChars call.
* The existing line finder searched from the same offset repeatedly. It now advances past each carriage return. The editable property stores the authored flag. Input here comes from keyboard messengers. This result does not establish native selection or direct editing for arbitrary text fields.

## Keyboard and persistence

On Windows the journal takes the bPC branch. A single Backspace sets bDel. The next ordinary letter updates the temporary buffer but never reaches the text on screen. Return and bRet behave similarly. A second delivery of the control code clears the flag and performs the edit. The workaround pairs only these two payloads on messenger 4697f. The keyboard messenger also supplies actual character codes 8, 13 and 27. Compare one key press and release under the original Windows player, counting messages at 4697f before considering any broader rule. The optional [Cousine strikes](../fonts/README.md) supply ua-mono-10.bdf when Courier New is unavailable.

FT_1.MPL SHA-256 5c04f6b896d6274eea209720e7d0b23d98a307af18e7e0cd4cc778eb130b5e98 contains Save on PEnd at 5ad0d (36140, trigger 1803) and Restore on PE at 88e0e (3fb92, trigger 2001). Both address GS and user.dat in the startup segment folder. Previously Close Project 1601 set the quit flag and the process ended without a file. Runtime::closeProject now queues Project Ended once at the project root with the same relay and cascade settings as Project Started. The event loop drains that message before leaving. This covers the authored Close Project command. Operating system window close, forced termination and nested project return are outside this check.

## Reproduction and results

1. Start with a writable empty save folder. From Beck pan right, enter the house (458,108), then click (344,77). The scene log calls the room GirlsRoom 3b27e. Pan right to the brown book on the stool, then back left until the book clears the edge. Click the book near Y 345. Skip the introduction with Space or wait for the mouse shield to clear.
2. Click (425,100). Type abc, Backspace, d, Return, ef. Click outside the text at (76,85) to finish. The two lines read abd and ef without the underscore. The numbered folder arrows change picture selections. The **bottom corners** (593,434) and (38,439) turn journal spreads. A phrase longer than 25 columns moved the whole word golden to the next line.
3. Use the printer at (320,245). Choose Print (220,355), confirm, repeat with Save (350,355). The PDF decoded to one landscape page with a 640 × 480 image identical to the separate BMP after RGB conversion.
4. In a separate run type hello, Return, again on the first spread and second on the next. Deactivate after each. Exit the journal (320,372), use Quit (17,462) and Yes (120,234). Wait through the closing presentation. A 41,124-byte ftts.user.dat appeared. A fresh process with only this save returned to GirlsRoom after Intro and reopened the second spread. Turning back showed hello and again on distinct lines. This is a ScummVM named save. Original player interchange was not tested.
5. On the same restored notebook a third entry accepted edits. On a fourth spread type eleven repetitions of “one two red blue green ” including the trailing space, then “tail”. Deactivate, turn forward and back. The last word remained visible. Normal game quit wrote a 41,411-byte save. With a new process and a copy of just that save, the 256 × 297 text region matched exactly before and after another page turn. Further typing beyond 19 lines caused 452d7 to send GEN_FAIL (900/33) to hostjournal.mToon 43486 and Jrn_DeactivateText (900/145) to Diary. The script itself calls both named messages.

The private test player automated mouse and key events and accepted the PDF confirmation. No project variables or events were forced. The normal executable passed startup on the six Windows targets. No long playthrough regression is claimed.

## Remaining scope

The [word puzzle and List Builder](find-the-word.md) account for the other six programs. All ten records now have execution evidence, including four through diagnostic navigation. The interpreter handles bounded backward loops. It does not implement general ACod scheduling or external code loading. Compare full-page overflow, line joins, extended characters and the 36th entry with the original runtime. The following tests cover ScummVM.

## Last spread and extended input

From the first spread turn left (38,439) to entry 36, pages 71–72. On a blank text page enter ab, Return, c, Backspace twice and d. Deactivate, turn right to 1 and left again. The field reads abd. Quit via the game and restart. The same entry and text returned. Testing on a blank spread avoids 44bb1 (FT_2.MPX 0x3f2743f) sending the player to Mush when both a picture and text are present.

Windows KeyboardMessengerModifier::checkKeyEventTrigger had encoded printable input as Mac Roman. A diagnostic driver delivering Unicode key values 233 and 241 reproduced incorrect glyphs in the Windows field. Windows now uses Windows-1252 for the message byte and comparison. Mac Roman remains the default on the other path. The diagnostic driver supplies key events directly, so this does not exercise physical keyboard layouts. The check covers Western Windows text, not other Windows code pages.

Type café ñ, deactivate, turn forward and back, quit and cold load again. The field rendered both accents and the local named save contained 63 61 66 e9 20 f1 at decimal offset 876. That offset is for this notebook only. No save conversion was needed.

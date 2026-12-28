# Zoom and printable pictures

## Using the player

Use the Windows releases in the [Architecture](architecture.md) and [Fairy Tale](fairy-tale.md) build guides. Make the ScummVM save folder writable. **Print** offers to save a printable PDF. Open it in a PDF viewer to choose paper or send it to a printer. **Save** in the picture dialog writes a BMP. The numbered files use the active target name and separate sequences from 0001 to 9999. Editable construction saves and Albert notebooks have their own formats.

| Activity | Route at 640 × 480 | Confirmed result |
| --- | --- | --- |
| Architecture construction | Drag (250,411) to (300,198), choose scenery (63,274), (229,220). Camera (65,354), printer (395,166), right helmet (413,292), Save in the confirmation. Repeat with disk (242,171). | Portrait page, 640 × 392 scene without tools. |
| Fairy Tale Painting | Hold right from Beck into view of the house. Click (458,108), then (332,164) in House. Hold left in Joseph's Room. Open (110,155), select red (214,264), drag (400,140) to (500,280). Printer (44,253), Print (220,355). Repeat with Save (350,354). | Landscape, 640 × 480 framed portrait with the red stroke and space for writing. |
| Fairy Tale Set Builder | Hold left from Beck, enter Theater (203,76), hold left, enter (176,308). Click (515,419) then (274,419) for purple curtains. Printer (329,442), same Print and Save positions. | Landscape, 640 × 404 stage with the new curtains. |

The Windows diagnostic player drove pointer and key events, including Return in ScummVM's confirmation. PDFium rendered each PDF as one page. Decoding its embedded RGB image and comparing it to the BMP converted to RGB gave zero differing pixels on all three routes. Painting's own Cancel (482,356) sent no export. A second Print produced a second identical page. SHA-256 prefixes of the PDFs in table order were 3717a95a6049e3b4, e8f742c003ff4b9f and 5c1bd1136151a8c3. The standard build has no input driver. Its checks were six launches, including Architecture MainMenu and Fairy Tale Intro. A person should check native mouse operation of the confirmation, including its Cancel, and physical output from a viewer.

## Zoom

Addresses below are hexadecimal file offsets or x86 PE RVAs. Both Windows RESOURCE/BASIC.X95 files have SHA-256 fcd892715608118b0e926d96209ac8c8986909c991fd8a91a187f72d1485ed6b, entry 314b0. Ghidra shows 2ef0 selecting transition 1100 decimal (044c), 11eec computing the rectangle and 18210 drawing with the source and optional mask. Progress at +3e uses total +24, reversed for conceal at +1c. For each axis take the integer midpoint, multiply **each distance** to an edge by progress, divide by the total and truncate before restoring the sign.

[Architecture's FWA1041.MPL](architecture.md#source-fingerprints), scene 57952 (buttons on), has three 20-step reveals at 50 Hz. No matching Zoom records were identified in the supplied FT_1.MPL or FT_2.MPX.

| Offset | Modifier | Target | Center | Observed rectangle at 8/20, exclusive right and bottom |
| --- | --- | --- | --- | --- |
| 1e512a | 11dd0b | 11870a Credits | 112,379 | 79,365 to 146,393 |
| 1e5212 | 11ece1 | 11dd71 Help | 320,418 | 301,398 to 340,439 |
| 1e52fa | 123ea4 | 117859 Quit | 535,373 | 509,366 to 561,381 |

Credits spans 28,344 to 197,415 at full size. Its left and right distances are 84 and 85. Halving a scaled width loses that asymmetry. In engines/mtropolis, ElementTransitionModifier::setTransitionProgress now feeds VisualElementTransitionProperties::setGeometry. ImageElement and MToonElement call applyGeometry on the local rectangles before scroll clipping. See the [shared Zoom and Iris test](timer-poll.md#the-mask). Empty steps draw nothing. Completion restores the identity transform. The diagnostic trace sampled 0, 2, 4 and 8 steps and showed the growing buttons, then reached MainMenu without the unsupported Zoom warning. Conceal and scrolled mToon combinations still need independent fixtures. Retail frame timing was not measured.

## How a picture gets to the page

The two RESOURCE/BITMAP.R95 copies match SHA-256 16295d3c8ac51c93cf9555b434f6f9f96cb370e3bf82904fcd9a5953a2278132, entry 9c20. Ghidra shows hlPrintBitmap at 1000 and the Windows path at 209f using PrintDlgA, ResetDC, GetDeviceCaps, StartDoc, StartPage and StretchBlt. The records select confirmation (+36), no fit (+3a), orientation (+3e) and centered placement (+44). In plugin/hoologic.cpp PrintBitmapModifier links the variable, matches the trigger and asks for confirmation. writePrintPage maps palette indexes or truecolor to RGB. Letter paper, quarter-inch margins and 96 dpi are implementation choices in place of printer capabilities. Auto uses portrait for the observed Architecture width. Fairy Tale forces landscape (2). Fit, custom offsets, printer selection, copies and device-specific margins lack retail comparisons. Only centered output is wired up.

* Architecture sends DoImgPrint 900/111 to photoFrame aabb4. Capture 1053ba at b4f6e8 and Print de27f at b4f74a share dd77a.
* Fairy Tale FT_2.MPX (SHA-256 e7aa2d5a59d6a0404136f1056a23a859b46c6479cb5fe4eadffd406c96a7aa87) sends BM_PrintBitmap 900/107. Set Builder captures 4203e at 583f8aa on 900/169 and prints 40f2a at 583fb3a using 470c3.
* Painting captures 35725 via 37d3c at 1655914 into 3a7bb. On 900/104, 3b4c3 at 165a03d requests display (900/106), capture (900/60) and print. Big Capture 3c55c starts at X = −1000. The probe saw it at (0,0) for the composite. Capture 3badf at 1659d09 feeds 36766, used by Print 394db at 165a8be and Save 3ab28 at 165a4f5. Save also refers to 36766 in the destination field. A prompted self-reference cannot supply a filename, so this case follows the same numbered export path as an unset destination.

Waiting for the next redraw worked in Architecture but Painting moved the page away first. The initial trial printed nothing despite confirmation. Compositing at every capture worked. A narrower trial calling Render::renderProject only for a still-empty export produced the same PDF bytes. The shared exportBitmap now does this without presenting the temporary page. This removes the old completion callback. Existing named bitmap saves retain their path.

## Journal is a separate loader failure

**Follow-up.** The [AlienWriter investigation](alienwriter.md) resolved this failure. The observations below describe the earlier player.

From House enter Attic (344,77). Pan right until the brown book appears, then back left until it is clear of the edge hot zone. A click at (194,345) targeted 36616. Loading Journal stopped at AlienWriter before its snapshot 423b9 at 3f3405b (900/148) or Print 4053e at 3f342ef could use 41bb8.

RESOURCE/ALIEN.R95 x86, entry be20, SHA-256 dd03685af012cac212bb1e33031a378bd44172e1d29654d625a486a157a06a5e. Ghidra shows AlienWriter 1000 registering initialization 13af and serialization routines 20ca and 25c3. XCodeLibraryStnd is exported at 358e. FT_2 has ten AlienWriter records. The first four have revision 1, a 02 00 prefix after the name, two tagged events and references to operations including ResolveSelf and GetAttribute.

| FT_2 offset | GUID | First event | Procedure |
| --- | --- | --- | --- |
| 3f285ad | 42ed4 | 900/91 | Jrn_FlipPage |
| 3f2a210 | 452d7 | 900/147 | Jrn_AddChar |
| 3f2e905 | 4353a | 900/145 | Jrn_DeactivateText |
| 3f2f62f | 44e64 | 900/145 | Jrn_DeactivateText |

Next decode the length and reference tables, starting with the shorter deactivate procedures. Trace the XCode calls into the original player and compare a typed character, page turn, reopen and print. Treat the embedded program as data. Skipping these records would hide missing journal edits. No stub or game data modification was used.

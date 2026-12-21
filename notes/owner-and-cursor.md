# Who owns a timer, and what clears a cursor?

20 December · English Windows. See the [API register](implementation-api.md#game-policies). I compared the Ghidra 12.2 exports for [TDTWB.EXE](inline-aliases.md) and [VOYAGE.EXE](generic-operations.md) using the linked SHA-256 identities. Both are x86 PE32, base 400000, entry RVA 67d40. Addresses below are hexadecimal RVAs unless marked as file offsets. The decompiled functions at 9550, 586a0, 1dbb0 and 1d900 match across the two players. This is static evidence plus ScummVM replay. I did not run new retail guest experiments.

## Cursor element

World Broke, TDTWB2.MPX, absolute offsets (stream number unverified). GUID ddbe0a at 627b0a names a script at 627b1e, `PE->set wm.cursorelement to none`. Yet at 627b85 the bytes are `91 01 00 00 36 00 1a 00 01`. The push instruction 0191 in miniscript.cpp reads tag 1a and Boolean true. Changing the literal would hide the question of why this works.

* The world setter at 9550 recognizes `cursorelement` (9d4f4). Converter 586a0 extracts pointers from tags 69 and 73 at offsets +a and +2 respectively. Other tags including Boolean fail with status 8.
* Failed conversion, null pointer and a target without mask 04 at +22 take the release path. The player clears +13e and flag 02 at global +d4, calls 2bbf0 with 27, then 2ba0 and 3dd30(null), resetting two words to ffff. The setter reports success. A suitable target installs the pointer and flag and calls 2bc0.

In engines/mtropolis/runtime.cpp, `WorldManagerInterface::setCursor` keeps visual assignment and clears the tracked element for any failed conversion or unsuitable target in Windows projects before version 2. This covers expired references too. ScummVM shares the setter with its existing cursor alias. Only cursorelement was verified here. Other platforms and versions still reject invalid values and allow null. Removed `clearCursorScript` from patch 07. No special Boolean meaning is needed.

## Element destination

World Broke, TDTWB1.MPL boot stream starting at 9d4a. GUID 53e8c5 at absolute f8f41, name `waitasec->1,timer` at f8f55. After the terminated name and four flag bytes, the incoming event is 900/643, outgoing 900/178 (decimal). Look for little-endian `05 00 c9 00 00 00` in the destination fields. This is Element (201), even though the timer belongs to a subsection.

1. Dispatcher 1dbb0 passes sender (+8) and destination (+14) to 1d900. With modifier flag 10 at +22 the resolver uses +42. With structural flag 02 it uses the sender itself. Traversal in 2d9c0 also uses +42 to reach structural scopes.
2. For tag 100 decimal, class 5, case c9 returns this owner directly. Compare 6a, which follows +6e, and 6c, which can follow the modifier parent at +1a4.
3. In `MessengerSendSpec::resolveDestination`, Windows 1.x `kMessageDestElement` now uses `findStructuralOwner()`. Nearest structural owner is our interpretation of the cached pointer. Nested modifiers can reach a subsection without finding an Element. Keep other destinations and the previous element filter on other platforms and versions. Removed `useParentDestination`.

For a deeper control, put a timer inside a behavior on a subsection and another on a visual child. Record Element and Parent recipients separately in the original player. The shipped timer only proves the direct subsection case in replay.

## Notebook variables

The [later BASIC caller and Cabin comparison](variable-object.md) resolve the string question below and test the point assignment hypothesis.

* [Album camera](album-camera.md#camera), script 19f3cc at 28f1a, accesses string v_self (1a2677) around 29390–293c6. In Voyage, 595c0 tries virtual getter +80 before generic attributes. Its variable path (+22 mask 80) requests 17 from 11de0. It accepts value and otherwise tries 59c30, which handles point components, range endpoints and vector angle/magnitude. I found no string .object case there. Caller 14890 can record failure (+c becomes ffff) separately from the fetched value. Trace BASIC.X95 and the getter next. Compare .object and a misspelled property on a path string, plain text and ObjRefP. Capture status **and** result before later resolution.
* [Island cabin](phase-4-gameplay.md#the-weight-of-a-cabin-photograph) declares Poids 1658b3 as a point among 36 integer declarations. Voyage converter 56940 for destination 10 decimal dispatches to 56e60. It accepts tags 0a and 0b or forwarded objects 69 and 73. Integer 01 fails there and at 586e0. No basis yet for global scalar-to-point conversion. Compare retail assignment and readback for two weights on a zero and a nonzero point. Record whether the variable changes type or the write fails. Margin record 1a4875 lacks the field altogether and needs a separate lookup test.

## Regression results

* Clean eight-patch comparison at the pin, API inventory 401 entries in 27 files and 47 cases. All four games launched on Windows build d9b39acab20d, executable SHA-256 `99eedf2420a36369ed55392410082ce2447cd8a32ee22bef15f2856dac52efac`.
* Original World Broke data, assisted normal speed. Cursor checker passed forward, left, right, background, hand and repeated turns. Records checker passed M, Clear, A, AMP, OHM card, zoom and return.
* Assisted 3× replay from elevator.ini through the first 46 full journal inputs. Verify exactly one schedule (1000 ms), trigger and post by 53e8c5 to dc3eaf (CR01NN), consumption by sibling 53b074 and Scene Started for 4f351c (tuneupstart), in order. All passed. This bounded run stops short of a full replay.
* Assisted Album drag from the right margin onto the page and into the left slot, save, exit and cold reload. The ball stayed left. Voyage Istanbul registered three IncScore messages (900/1079) and opened the center. Island received startup coverage only this time.

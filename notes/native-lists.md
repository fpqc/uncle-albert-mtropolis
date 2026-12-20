# The three laboratory monitors

English Windows, 20 December. A [fresh Island ending](fresh-notebooks.md#movies-and-credits) left four failed save reads for albert3.textes_labo.dat. Voyage had two for albert2.textes_labo.dat. Those warnings cost the player a page of information even though the story continued.

## Disk evidence

Absolute filename offsets in the second project segment. Hashes are SHA-256 prefixes. Each standalone export begins with zero, plug-in type ffffffff, revision 1001, ListMod revision 3 and GUID d8c4c8. The count at byte 72 precedes tagged string records at byte 76. The two 600-entry exports have different contents.

| Game | MPX and hash | Filename offset | Media file and hash | Bytes | Strings |
| --- | --- | --- | --- | ---: | ---: |
| Album | album412.MPX f0c3f1033f432cef | 0x8dc850d | TEXTES_LABO.DAT 5aee2576f9d3a3f4 | 23892 | 400 |
| Voyage | VOYAGE2.MPX 442db6cf31e568c9 | 0xce04474 | TEXTESLA.DAT 59f99ce4f585d0d4 | 40799 | 600 |
| Island | ile_myst2.MPX 33c5e9d530ce67c8 | 0xe9e03bf | textes_labo.dat 65b8b92ee2751bda | 35298 | 600 |

## Engine boundary

In engines/mtropolis/modifiers.cpp, SaveAndRestoreModifier::consumeMessage recognizes the notebook startup-folder request for textes_labo.dat. Project::loadNativeList in runtime.cpp decodes into a temporary list of the destination's declared type using the existing typed reader. Standalone exports can have a different GUID from the recipient. See [Album's destination](album-laboratory.md). Invalid envelopes, inconsistent types, short reads and trailing data fail before assignment. The prompt, named user saves and factory compound checks stay separate.

Project::openStartupFile tries the project archive first. Only a missing stream invokes the Voyage filename mapping installed in hacks.cpp. It covers LISTE_PA.GES and TEXTESLA.DAT. No guessed 8.3 algorithm. A malformed long file must fail even with a readable short file. The Album-only laboratory flag and Voyage page-only flag are gone. The shared notebook selector still limits dispatch to known resources. This is partial Windows restore support, with no claim about arbitrary paths, other projects, Macintosh formats or writing native records.

## Replay

Normal speed with diagnostic mouse input, dummy sound and separate copies of existing notebooks. Scene Started (101,0) reached 54320 in Album and 23c29 in both sequels. The latter GUID occurs at 0xce043f3 in Voyage and 0xe9e033e in Island.

* Album, 16:12:03. Reopen in 19fd87. Confirm 400 entries loaded. The earlier [snail test](album-laboratory.md) covers the monitor interaction.
* Voyage, 16:12:57. Reopen 11-B1-laboratoire after mixing the flask. Confirm 600 entries from the short name. Drag the snail (391,279) to (318,337). After the scan click down 28444 at (363,256) twice, pausing between clicks. Expect the snail heading and then a paragraph.
* Island, 16:12:54. From [the dinosaur checkpoint](fresh-notebooks.md#the-last-specimen), select (531,441) and verify 600 entries in 11-C-laboratoire. Drop (582,155) on (346,336). Use the same two clicks. Verify the Triceratops heading and description.
* Negative control, 16:12:58. In a disposable Voyage copy only, add a long-name file containing all but the last byte of the short file. The reader rejected it. Same notebook and clicks. In the monitor rectangle [240,400) by [121,229), the two screens contained zero pixels with all RGB components above 190. With the original short file alone the counts were 120 and 2237.

The initial Voyage-only detector build was excluded. The four-game uninstrumented Windows build passed all four clean starts. Executable SHA-256 5c42b1a88e30721cdc17b08a3a4e3f59bdb889978c6f0c4706a232891d175f2a. The lab runs used its diagnostic counterpart. Story completions predate this change.

## Further consolidation

Keep the positional page-index binding separate from factory saves. The [factory child GUIDs match](album-windows-factory-state.md) while the exported page children differ. Sharing the record decoder is safe. Requiring identical IDs everywhere would reject valid data, and accepting every child by position would weaken the factory check.

The next candidate is object reference initialization. Check the unsupported authored object lists against the saved manager and incoming source at Album 12bc7c before changing clone replies. Neither an empty ObjRefP nor the string-list fix explains a missing sender. Keep the retail-confirmed photo-capacity and Gallery D repairs scoped to their scripts.

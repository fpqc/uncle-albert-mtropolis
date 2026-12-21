# UA Mono

These bitmap fonts are derived from [Cousine](https://github.com/google/fonts/tree/f8656d9819bfc7754f09a597410c58825a5efcfc/ofl/cousine), copyright 2026 The Cousine Project Authors. They remain under the [SIL Open Font License 1.1](OFL.txt). Keep the license with them. The family has been renamed for the bitmap conversion. No Microsoft font is included. [Upstream describes the metric relationship to Courier New](https://github.com/google/fonts/blob/f8656d9819bfc7754f09a597410c58825a5efcfc/ofl/cousine/DESCRIPTION.en_us.html).

The Albert games and Fairy Tale builds ship regular and bold BDF files for 7, 8, 9, 10, 11, 12, 14 and 16 points. The generator maps printable Windows-1252 bytes and uses 96 dpi with one-bit coverage. Both dpi and threshold are reconstruction choices. There is no italic synthesis. Stock ScummVM's BDF loader works without FreeType. Point ScummVM's extra path at this directory when using a manual build. The preview takes care of this.

To regenerate, place Cousine-Regular.ttf and Cousine-Bold.ttf from the linked revision in an ignored folder. Run the following from the checkout using Python and Pillow 10.4.0. The script verifies both input hashes. FreeType versions may change the rasterization.

```sh
python tools/make-albert-fonts.py .private/cousine
```

The game requests a family by name. In Windows album41, an existing registered font wins, then the matching UA Mono strike, then ScummVM's existing fallback. A bitmap remains alive for a label's render pass. The engine caches the rendered label. This does not replace all fonts globally or change the game data.

In the English project a length-prefixed Courier New occurs 11 times in album411.MPL (SHA-256 prefix fd4b9a00230fe5a3, first name offset 0xde7b) and ten times in album412.MPX (f0c3f1033f432cef, first at 0x4125f). Cross-check the size word 32 bytes before the name and flags byte 34 bytes before against TextStyleModifier::load and TextStyleFlags::load. The observed Album sizes span 9 through 16 points. The two sequel MPLs also contain 7 and 8. This evidence establishes a named request. It does not establish any upstream rejection of a font submission.

### Checking a build

Run `python tools/check-albert-fonts.py` from the repository root. Pass one or more unpacked build directories as additional arguments to compare their fonts and OFL.txt byte for byte. The source check covers all sixteen strikes, the 218 Windows-1252 codes, row sizes, fixed advances and nonempty glyphs apart from spaces and soft hyphen. It does not assess line breaks or glyph design.

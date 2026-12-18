# Uncle Albert mTropolis compatibility

Start with [HANDOFF.md](HANDOFF.md) and the latest gameplay trace. Consult the relevant sections of the [technical specification](Uncle%20Albert%20ScummVM%20Technical%20Specification.md) and [engine inventory at the pin](notes/scummvm-missing-surface.md) for the subsystem under investigation. Check historical assumptions against the current player.

## Baselines

- Pin ScummVM to `2bbefad4a420d18cb50a67e18749df05638f1c9e` for the first implementation and regression comparison. The optional sibling World Broke research repository is at revision `722e066`. Read that repository’s `AGENTS.md`, `STATUS.md`, `BUGS.md`, `BUILD.md` and `FORMAT.md` before using its fixtures or player.
- Treat the supplied source checkout, restoration, game discs, installed folders and original saves as read-only references. Build in a separate checkout. Keep a narrow Album developer detector override separate from the portable engine patch and from any tracing or replay hooks. Keep retail entries unsupported until the documented acceptance gate passes.
- Port shared World Broke fixes only when the observed Albert behavior or a cross-title reproduction requires them. Preserve the World Broke regression route. Reuse engine scoping, message dispatch, media codecs and compositor paths. Keep edition-specific data layout and behavior scoped to the edition that demonstrates it.

## Evidence

- Identify records by edition, platform, segment, stream, absolute byte offset and static GUID where available. Record the matching signature or hash with a binary claim. For Ghidra, record the binary hash, architecture, entry RVA and the matching runtime observation.
- Distinguish decoded disk fields, static call paths, inferred semantics and original-runtime observations. Document failed trials and open questions. Use tiny independently authored projects or test data to disambiguate options. Confirm progression with ordinary user input and isolated saves. Synthetic event injection can exercise an isolated component.
- Begin with the shipped Windows Bitmap kit for Windows behavior. Use a disposable classic PowerPC guest and the v1.1 Macintosh editor for export comparisons. Locate the matching authoring kit before relying on its palette. Read the archived Hoo Logic reference and cross-check the shipped binary when they differ.

## Repository hygiene

- Keep supplied files under ignored `uncle albert/`. Put original binaries, disc extracts, emulator media, Ghidra projects, screenshots, saves and traces under ignored `.private/` or another explicitly ignored private location. Keep authoring tools, SDK files and serials out of tracked paths and external uploads.
- The ignore rules allow specific project-authored files. Expand them deliberately when adding original tools, tests or patches. Stage explicit paths and review `git diff --cached --name-status` and `git diff --cached --check` before committing. Track only original code, original notes, minimal scalar observations and independently authored fixtures. Keep upstream source checkouts separate from this repository’s history.

## Windows playtest handoff

- At the end of a session that changes the Album player, rebuild and refresh the ignored `Album Playtest/` folder when possible. Use the [preview steps](HANDOFF.md#windows-playtest). Activate a build only after the clean-profile Windows smoke test passes. Keep the previous verified build active if the refresh is blocked and report why.
- Keep all build trees, temporary files, packages and smoke-test output inside this workspace. Reuse the installed compiler in place. The refresh must preserve game data, saves, player settings and screenshots.

## Public updates

Keep the [development diary](notes/dev-diary.md) current at gameplay or investigation checkpoints. Explain a concrete observation, what it changed and what was verified. Link the trace, distinguish assisted tests and keep private files out. Update the README progress table and handoff. The public repository uses a separate history. In the original research checkout, publish only reviewed snapshots descending from the local public branch to origin/main. Never push the private research history.

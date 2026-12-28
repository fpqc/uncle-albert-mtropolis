"""Inventory mTropolis patch declarations against a verified ScummVM git archive."""
import argparse
from collections import defaultdict
import hashlib
from pathlib import Path
import re
import runpy

from tree_sitter import Language, Parser
import tree_sitter_cpp

ROOT = Path(__file__).resolve().parents[1]
CHECK = runpy.run_path(str(ROOT / "tools/check-series.py"))
PARSER = Parser(Language(tree_sitter_cpp.language()))


def declarations(data):
    # Macro bodies are not C++ until expanded. Own the complete block and
    # preserve every byte offset for the surrounding syntax tree.
    macros = []

    def mask(match):
        macros.append((data.count(b"\n", 0, match.start()) + 1,
                       data.count(b"\n", 0, match.end()) + 1, "", match[1].decode()))
        return re.sub(rb"[^\n]", b" ", match[0])

    masked = re.sub(rb"^(CORO_BEGIN_DEFINITION\([^\n]+\)).*?^CORO_END_DEFINITION", mask, data, flags=re.M | re.S)

    def walk(node, prefix):
        for child in node.named_children:
            kind = child.type
            start = child.parent if node.type == "template_declaration" else child
            if kind in ("class_specifier", "struct_specifier", "namespace_definition"):
                name = child.child_by_field_name("name")
                body = child.child_by_field_name("body")
                if body:
                    scope = name.text.decode() if name else ""
                    if kind != "namespace_definition":
                        yield start.start_point.row + 1, body.start_point.row + 1, prefix, data[start.start_byte:body.start_byte]
                    yield from walk(body, prefix + (scope + "::" if scope and scope != "MTropolis" else ""))
            elif kind == "function_definition":
                body = child.child_by_field_name("body")
                if body:
                    signature = re.split(rb"\s+:\s*", data[start.start_byte:body.start_byte])[0]
                    yield start.start_point.row + 1, child.end_point.row + 1, prefix, signature
            elif kind in ("field_declaration", "declaration", "enum_specifier", "alias_declaration", "type_definition", "friend_declaration"):
                yield start.start_point.row + 1, child.end_point.row + 1, prefix, start.text
            elif kind.startswith("preproc_if") or kind in ("preproc_else", "template_declaration", "ERROR"):
                yield from walk(child, prefix)

    tree = PARSER.parse(masked)
    yield from macros
    for lo, hi, prefix, raw in walk(tree.root_node, ""):
        sig = " ".join(re.sub(rb"//[^\n]*", b"", raw).decode().split()).rstrip(";")
        yield lo, hi, prefix, sig


def changes(patch):
    hunks = {}
    for idx, line in enumerate(CHECK["normalized"](patch).decode().splitlines(), 1):
        if line.startswith("+++ b/"):
            old, new = hunks[line[6:]] = {}, {}
        elif line.startswith("@@"):
            left, right = map(int, re.match(r"@@ -(\d+).*? \+(\d+)", line).groups())
        elif line.startswith("--- "):
            continue
        elif line.startswith("+"):
            new[right] = idx
            right += 1
        elif line.startswith("-"):
            old[left] = idx
            left += 1
        else:
            left += 1
            right += 1
    return hunks


def collect(data, edits):
    remaining = dict(edits)
    result = []
    for lo, hi, prefix, sig in declarations(data):
        lines = [n for n in range(lo, hi + 1) if n in remaining]
        if lines:
            # Existing tagged unions and enums can gain several independent
            # members in one patch. Each needs its own signature and link.
            if sig.startswith(("enum TypeCode ", "union ValueUnion ")) or (
                    prefix.endswith("PushValue::") and sig.startswith("enum DataType ")):
                for n in lines:
                    result.append((n, n, prefix + sig.split()[1] + "::",
                                   data.splitlines()[n - 1].decode().strip().rstrip(",;"),
                                   remaining[n], [n]))
            else:
                result.append((lo, hi, prefix, sig, remaining[lines[0]], lines))
            for n in lines:
                del remaining[n]
    return sorted(result), remaining


def key(name, prefix, sig):
    # Match definitions by qualified name, keeping overload collisions fatal.
    # Ignore parentheses inside a pointer-to-member template parameter.
    sig = re.sub(r"^template\s*<[^<>]*>\s*", "", sig)
    if sig.startswith("CORO_BEGIN_DEFINITION"):
        ident = sig.split("(")[1].rstrip(")")
    elif "(*" in sig:
        ident = sig.split("(*")[1].split(")")[0]
    elif sig.startswith(("class ", "struct ", "enum ", "union ")):
        ident = sig.split()[1]
    else:
        ident = re.split(r"\(| = |\{| : |\[", sig)[0].split()[-1].lstrip("&*")
    # Distinguish default construction from copy construction in the register.
    if ident in ("VisualElement::VisualElement", "MToonElement::MToonElement",
                 "MToonElement::scriptSetRangeTyped"):
        ident += sig[sig.index("("):sig.index(")") + 1]
    return name + " " + prefix + ident


def inventory(archive):
    rows = {}
    ids = {}
    events = defaultdict(set)
    attributes = defaultdict(set)
    fingerprint = hashlib.sha256()
    with CHECK["applied"](archive) as (paths, original, base):
        header = (base / "engines/mtropolis/runtime.h").read_text(encoding="utf-8")
        constants = dict(re.findall(r"\b(k\w+)\s*=\s*(0x[\da-fA-F]+|\d+)", header))
        for path, patch in paths.items():
            name = path.removeprefix("engines/mtropolis/")
            a, b = original[path], CHECK["normalized"](base / path)
            fingerprint.update(path.encode() + b"\0" + hashlib.sha256(b).digest())
            if name == "module.mk":
                if b.replace(b"\tplugin/opal.o \\\n", b"") != a:
                    raise ValueError("Unexpected module registration")
                continue
            left, right = changes(patch)[path]
            baseline = {(p, s) for _, _, p, s in declarations(a)}
            before = {}
            for blob, edits, side in ((a, left, "old"), (b, right, "new")):
                lines = blob.decode().splitlines()
                found, missing = collect(blob, edits)
                if name == "plugin/opal.cpp" and blob.startswith(b"/* ScummVM"):
                    missing = [line for line in missing if line > lines.index(" */") + 1]
                for line in missing:
                    code = lines[line - 1].strip()
                    if code and not code.startswith(("//", "#include", "#ifdef MTROPOLIS_DEBUG_ENABLE", "#endif")) and not re.fullmatch(
                            r"};?|namespace \w+ \{|} // End of namespace \w+|(?:public|private|protected):|(?:class|struct) \w+;", code):
                        raise ValueError(f"Unaccounted {side} {name}:{line} {code}")
                for lo, hi, prefix, sig, link, changed in found:
                    text = "\n".join(lines[i - 1] for i in changed)
                    if not text.strip(" \t\n{};"):
                        continue
                    ident = key(name, prefix, sig)
                    # A private class can declare and define a method in one translation unit.
                    if name.endswith(".cpp") and "(" in sig and lines[hi - 1].strip().endswith((");", "const override;")) and "(*" not in sig:
                        ident += " (declaration)"
                    if side == "old":
                        if ident in before:
                            raise ValueError(ident)
                        before[ident] = (lo, prefix, sig, link)
                        continue
                    if ident in rows:
                        raise ValueError(ident)
                    prior = before.pop(ident, None)
                    if not prior and (prefix, sig) in baseline:
                        prior = (None, prefix, sig, None)
                    rows[ident] = (patch, lo, prefix, sig, link, prior)
                    for attr in re.findall(r'(?:attrib == |attrib != |readAttribute\(thread, target, )"([a-z]+)"', text):
                        attributes[attr].add(ident)
                    for event in re.findall(r"\b(?:EventIDs|AttributeIDs)::(k\w+)", text):
                        ids[event] = int(constants[event], 0)
                        events[event].add(ident)
            for ident, prior in before.items():
                rows[ident] = (patch, None, "", "", prior[3], prior)
    return rows, events, ids, attributes, fingerprint.hexdigest()


def coverage(rows, cases):
    sections = []
    owners = {}
    for block in cases.split("\n\n"):
        title, description, test, *members = block.splitlines()
        if not title.startswith("## ") or not description or not test or not members:
            raise ValueError(title)
        sections.append((title[3:], description, test, members))
        for member in members:
            if member in owners:
                raise ValueError(f"Duplicate case assignment: {member}")
            owners[member] = title[3:]
    if rows.keys() != owners.keys():
        raise ValueError(f"Undocumented: {sorted(rows.keys() - owners.keys())}\n"
                         f"Stale: {sorted(owners.keys() - rows.keys())}")

    return sections, owners


def section_anchor(title):
    # GitHub drops punctuation in these plain-text section titles.
    return re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")


def quirk_register(owners):
    # Keep signatures in their subsystem tables. Link each policy to its owner.
    prefix = "hacks.h GameQuirks::"
    policies = {k[len(prefix):]: v for k, v in owners.items() if k.startswith(prefix)}
    text = (ROOT / "tools/api-quirks.txt").read_text(encoding="utf-8").strip()
    mentioned = set(re.findall(r"@([A-Za-z_]\w*)", text))
    if mentioned != policies.keys():
        raise ValueError(f"Missing quirk rationale {sorted(policies.keys() - mentioned)}, "
                         f"unknown policy {sorted(mentioned - policies.keys())}")

    def reference(match):
        name = match[1]
        anchor = section_anchor(policies[name])
        return f"[`{name}`](#{anchor})"

    return re.sub(r"@([A-Za-z_]\w*)", reference, text).splitlines()


def render(archive):
    rows, events, ids, attributes, digest = inventory(archive)
    cases = (ROOT / "tools/api-cases.txt").read_text(encoding="utf-8").strip()
    sections, owners = coverage(rows, cases)

    titles = {title for title, _, _, _ in sections}
    if len({section_anchor(title) for title in titles}) != len(sections):
        raise ValueError("Ambiguous case heading")

    def link(title):
        if title not in titles:
            raise ValueError(f"Unknown case heading: {title}")
        return f"[{title}](#{section_anchor(title)})"

    def references(members):
        return ", ".join(link(t) for t in sorted({owners[m] for m in members}))

    def code(s):
        return chr(96) + s.replace("|", "&#124;") + chr(96)

    output = [
        "# mTropolis implementation and API inventory", "",
        "[Build](../README.md) / [Game policies](#game-policies) / [Hacks](#hacks) / [Quirks](#quirks) / [Phase 2 audit](phase-2-audit.md) / "
        "[Reproduction](#regeneration) / [Diary](dev-diary.md#following-a-photograph)", "",
        f"ScummVM {code(CHECK['PIN'])} with [patches/series](../patches/series). "
        f"Verified {len(rows)} mapped entries in {len({k.split()[0] for k in rows})} files "
        f"across {len(sections)} cases. Engine digest {code(digest)}.", "",
        "Every section gives the behavior, game requirement and a proposed regression. "
        "Use the [checklist](../CHECKLIST.md) for actual validation status. "
        "The tables count declarations and definitions separately. Fields, nested types, "
        "helpers and macro handlers are included. These are internal C++ contracts. "
        "The script interface is a smaller subset. Jump to [events](#events-and-numeric-attributes), "
        "[attributes](#script-attributes), [plug-ins](#plug-in-dispatch) or [integration](#c-integration-notes).", "",
        "Paths start at engines/mtropolis/ in the patched tree. Line links open the first "
        "changed line in the corresponding patch. The source number is the declaration start. "
        "Scope omits MTropolis. Inside a namespace or class, combine Scope with the name in "
        "the signature. A previous signature is shown only when it differs. Removed rows use "
        "the original source line. A field rename appears as removal plus addition.", "",
        "## Find a subsystem", "",
        "| Cases | Entries |", "| --- | ---: |",
        *(f"| {link(title)} | {len(members)} |" for title, _, _, members in sections), "",
        "## Events and numeric attributes", "",
        "Direct EventIDs and AttributeIDs references in added lines, resolved against runtime.h. "
        "These IDs already exist at the pin. An event type and its eventInfo are separate.", "",
        "| Constant | Decimal | Use |", "| --- | ---: | --- |",
    ]
    for event, value in sorted(ids.items(), key=lambda item: item[1]):
        output.append(f"| {code(event)} | {value} | {references(events[event])} |")
    output.extend([
        "", "Additional context includes Show 222, Hide 223 and Parent Changed 227. "
        "Movie Stop 202 replaces Pause 801 in the modified notification. Attribute 57 is loop. "
        "Other existing attribute codes include width 2, height 3, range 5, text 7 and visible 58. "
        "Get 1300 and Set 1200 are events. Script name lookup also works independently of numeric IDs. "
        "For Author Message 900, World Broke info 488 selects the ambient repair and 113 can "
        "enqueue 340. At Last Cel 805 uses info zero for Manny. See the "
        "[exact predicates](phase-2-audit.md#the-day-the-world-broke).", "",
        "## Script attributes", "",
        "Literal attribute tests on added lines are indexed below. Also follow loop, visible, "
        "parent, range.start and range.end through their existing dispatch branches. "
        "Behavior children and calculated label names come from each project.", "",
        "| Attribute | Implementation |", "| --- | --- |",
    ])
    for attr in sorted(attributes):
        output.append(f"| {code(attr)} | {references(attributes[attr])} |")
    output.extend([
        "", "## Plug-in dispatch", "",
        "For the Hoo Logic operations, load validates tagged fields and reads the trigger. "
        "linkInternalReferences resolves the variable in scope. visitInternalReferences exposes "
        "that binding for clone remapping. respondsToEvent matches the stored trigger and "
        "consumeMessage performs the operation. Display can also match removal. These triggers "
        "are serialized Event pairs, so there is no single universal capture message number. "
        "See [the Bitmap contract](../Uncle%20Albert%20ScummVM%20Technical%20Specification.md) "
        "and [kit observations](windows-kit-probe.md).", "",
        "| Modifier | Tagged fields in record order | Dispatch input or result |",
        "| --- | --- | --- |",
        "| Capture | 1 trigger, 2 bitmap reference | Visual owner bounds at draw time |",
        "| Display | 1 apply, 2 remove, 3 bitmap reference | Apply or restore the original dimensions |",
        "| Scale | 1 trigger, 2 bitmap reference, 4 mode | Current message value supplies the dimensions |",
        "| Import | 1 trigger, 4 path reference, 5 bitmap reference | Read a BMP into the destination slot |",
        "| Save | 1 trigger, 2 bitmap reference, 5 path reference | Write a nonempty slot to a BMP |", "",
        "Field numbers follow the loader names. Only consumed fields are listed. Import and Save "
        "can load with unbound references. Without a valid slot and path their messages have no effect.", "",
        "For a photograph follow " + " -> ".join(link(x) for x in (
            "Bitmap capture and compositing", "Bitmap variable and storage", "Bitmap scaling",
            "Bitmap files", "Bitmap display and removal")) + ". "
        "Capture can be copied in the same dispatch before the renderer supplies the pixels. "
        "File import is the cold-start path.", "",
        "**Album example.** In the [English Windows camera trace](album-camera.md#camera), "
        "album412.MPX offset 0x12022 binds event (900,93) to Bitmap 19e681. "
        "At dispatch the owner 1a47a3 reserves the surface. The page-turn script at 0x3412b "
        "can copy image.object before renderNormalElement fills the 130 by 75 image. "
        "The display record at 0x270a6 uses (900,94). Replacing the surface on scale preserves "
        "the earlier copy. On (900,655) script 19f3cc at 0x28f1a copies a string path. "
        "Treating that string as an object reference would change the value type. "
        "Album supplies these info numbers.", "",
        "For a drag follow " + " -> ".join(link(x) for x in (
            "Tracker input", "Rotator fields and geometry", "Rotated drawing and hit tests")) +
        ". See [field identification and rounding](phase-2-audit.md#rotator-field-identification).", "",
    ])
    for title, description, test, members in sections:
        output.extend([f"## {title}", "", description, "", "**Regression** - " + test, "",
                       "| Change | Source | Scope | Signature or declaration |",
                       "| --- | --- | --- | --- |"])
        for member in members:
            patch, line, prefix, sig, pos, prior = rows[member]
            kind = "Changed" if prior else "Added"
            if not line:
                kind = "Removed"
                line, prefix, sig, _ = prior
            display = code(sig)
            if kind == "Changed" and prior[2] != sig:
                display += "<br>Previously " + code(prior[2])
            scope = code(prefix[:-2]) if prefix else "-"
            filename = member.split()[0]
            target = "../" + patch.relative_to(ROOT).as_posix() + f"#L{pos}"
            output.append(f"| {kind} | [{filename}:{line}]({target}) | {scope} | {display} |")
        output.append("")
    output.extend([
        "## Regression evidence", "",
        "Compare the cases above with [World Broke playback](quirks.md#synchronized-3x-replay-on-original-media), "
        "[Album factory state](album-windows-factory-state.md), [camera](album-camera.md), "
        "[Voyage rings](voyage.md#istanbul-rings-and-frog), [Nile](voyage.md#from-the-archives-to-the-nile), "
        "[Island telescope](sequel-launch.md#tracking-the-telescope) and "
        "[restore race](sequel-launch.md#restore-race-reproduced). These traces span different builds. "
        "Use the [four-title checklist](../CHECKLIST.md) to plan a new run.", "",
        "## C++ integration notes", "",
        "* ILoadUIProvider::namedSaveExists is pure virtual. Update test doubles and other "
        "providers alongside MTropolisEngine. A negative answer enables a factory fallback "
        "only on a matching startup request.",
        "* Structural::addChild keeps one-argument calls valid via defaults. Its function type "
        "changed. Rebuild code that stores a pointer to that member.",
        "* Modifier defaults decline rotation, return an empty bitmap slot and report no "
        "object-reference capability. Check the Boolean or pointer before using an output. "
        "Element marker range lookup defaults to one resolved marker at both ends.",
        "* Read methods return success separately from the DynamicValue output. "
        "A successful writeRefAttribute prepares a proxy. The actual value can still fail "
        "validation on assignment. A returned VThread state describes dispatch progress, "
        "so verify the target state separately.", "",
        "## Developer detection", "",
        "The [developer overrides](../patches/dev/) edit English Windows rows in "
        "detection_tables.h for albert1, albert2, albert3 and worldbroke. They clear the warning "
        "text and replace ADGF_UNSUPPORTED with ADGF_NO_FLAGS for preview testing. "
        "Fairy Tale and King of Dragon Pass have separate patches. The latter adds a GOG row and preserves CD status. They introduce no engine function and are excluded from the digest. "
        "Check each directory with the [one-player smoke test](../memories.md#one-player-four-directories).", "",
        "## Regeneration", "",
        "Use the uncompressed git archive from the build instructions. From the repository "
        "root with Python 3.13 and Git, run the following in PowerShell. Only the inventory "
        "tool needs the Python packages.", "",
        "~~~powershell",
        "$env:TEMP = $env:TMP = (New-Item -Force -ItemType Directory .private/api-temp).FullName",
        "python -B -m pip install --no-cache-dir --no-compile --target .private/api-deps tree-sitter==0.27.0 tree-sitter-cpp==0.23.4",
        "$env:PYTHONPATH = (Resolve-Path .private/api-deps).Path",
        "python -B tools/api-inventory.py .private/source.tar --check",
        "~~~", "",
        "Edit [case assignments](../tools/api-cases.txt) in blocks of heading, behavior, "
        "regression and one file-qualified key per line. In the [quirk register](../tools/api-quirks.txt) "
        "use @member for each GameQuirks field and method. Generation checks the names and "
        "links them to the signature tables. Review individual callback branches manually. "
        "Omit --check to regenerate. "
        "[The generator](../tools/api-inventory.py) replays the manifest, parses both sides "
        "with Tree-sitter and checks changed lines against declarations. It rejects unknown "
        "edited code, duplicate assignments, missing keys and stale entries. It treats "
        "CORO_BEGIN_DEFINITION blocks as single handlers and nested lambdas as part of their "
        "owner. Signatures omit bodies, initializer lists and comments. The two data containers "
        "show their edited members. Includes, access labels, forward declarations and brace-only "
        "edits are excluded. This checks source coverage. ABI and gameplay tests remain separate.", "",
    ])
    output.extend([*quirk_register(owners), ""])
    return "\n".join(output)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    document = ROOT / "notes/implementation-api.md"
    content = render(args.archive)
    if args.check:
        if document.read_text(encoding="utf-8") != content:
            raise SystemExit("Stale API inventory")
    else:
        document.write_bytes(content.encode())
    print(content.splitlines()[4])

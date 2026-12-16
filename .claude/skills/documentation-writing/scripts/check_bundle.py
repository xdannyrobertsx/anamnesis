#!/usr/bin/env python3
"""Check a docs/ bundle against the documentation-writing contract.

Usage: check_bundle.py [bundle-root]   (default: ./docs)

Refuses (exit 2) a directory that is not a bundle: no index.md, or an
index.md without `okf_version`. Docs in another format are not checked.

Errors (exit 1):
  - a file with frontmatter but no non-empty `type`
  - a subdirectory index.md, or any log.md, with frontmatter
  - a [[wikilink]] outside code
  - a relative or bundle-absolute .md link, or a `superseded_by`, whose
    target does not exist
  - a footnote label that is not a `sources[].id`, defined twice, or used
    without a definition
Warnings (exit 0):
  - a .md file with no frontmatter (OKF consumers skip it: not a concept)
  - a concept file no index.md links to (a deprecated one may go unlisted)
  - a `resource` path, alone or before ` · symbol`, that does not exist
    where OKF v0.3 resolves it
Paths starting with `.` are not part of a bundle and are not read.
Stdlib only, so it runs anywhere python3 does.
"""

import re
import sys
from pathlib import Path

LINK = re.compile(r"\]\(([^)\s]+?)(?:\s+\"[^\"]*\")?\)")
WIKILINK = re.compile(r"\[\[[^\]]+\]\]")
FENCE = re.compile(r"^(```|~~~)")
INLINE_CODE = re.compile(r"`[^`]*`")
FOOTNOTE_DEF = re.compile(r"^\[\^([^\]\s]+)\]:")
FOOTNOTE_REF = re.compile(r"\[\^([^\]\s]+)\](?!:)")
SOURCE_ID = re.compile(r"""(?:^|[\s{,])id:\s*("[^"]*"|'[^']*'|[^\s,}#]+)""")
RESOURCE = re.compile(r"^\s*(?:-\s+)?resource:\s*(.+?)\s*$")
SCHEME = re.compile(r"^[a-z][a-z0-9+.-]*:", re.IGNORECASE)


def split_frontmatter(text):
    """Return (frontmatter_lines or None, body)."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, text
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            return lines[1:i], "\n".join(lines[i + 1 :])
    return None, text  # unterminated block counts as no frontmatter


def scalar(value):
    """A one-line YAML scalar without its quotes or trailing comment."""
    value = value.strip()
    if value[:1] in ("'", '"'):
        end = value.find(value[0], 1)
        return value[1:end] if end > 0 else value[1:]
    return re.sub(r"(^|\s)#.*$", "", value).strip()


def top_level_keys(fm_lines):
    keys = {}
    for line in fm_lines:
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if m:
            keys[m.group(1)] = scalar(m.group(2))
    return keys


def prose_lines(body):
    """Yield body lines outside fenced code, with inline code removed."""
    in_fence = False
    for line in body.splitlines():
        if FENCE.match(line.strip()):
            in_fence = not in_fence
            continue
        if not in_fence:
            yield INLINE_CODE.sub("", line)


def resolve(root, path, target):
    """Resolve an in-bundle path the way OKF v0.3 §6 does."""
    if target.startswith("/"):
        return (root / target.lstrip("/")).resolve()
    return (path.parent / target).resolve()


def main():
    root = Path(sys.argv[1] if len(sys.argv) > 1 else "docs").resolve()
    index = root / "index.md"
    if not index.is_file():
        print(f"not a bundle: {index} not found; nothing checked")
        return 2
    root_fm, _ = split_frontmatter(index.read_text(encoding="utf-8"))
    if root_fm is None or "okf_version" not in top_level_keys(root_fm):
        print(
            f"not a bundle: {index} carries no okf_version; nothing checked. "
            "The bundle contract does not apply to docs in another format."
        )
        return 2

    errors, warnings = [], []
    linked = set()
    concepts = []

    for path in sorted(root.rglob("*.md")):
        rel = path.relative_to(root)
        if any(part.startswith(".") for part in rel.parts):
            continue
        text = path.read_text(encoding="utf-8")
        if not text.strip():
            continue
        fm, body = split_frontmatter(text)
        is_concept = False
        source_ids = set()

        if path.name in ("index.md", "log.md"):
            if fm is not None and rel != Path("index.md"):
                errors.append(f"{rel}: {path.name} carries frontmatter")
        elif fm is None:
            warnings.append(f"{rel}: no frontmatter, so not a concept")
        else:
            is_concept = True
            keys = top_level_keys(fm)
            if keys.get("status") != "deprecated":
                concepts.append(path)  # a deprecated redirect needs no index entry
            if not keys.get("type"):
                errors.append(f"{rel}: frontmatter has no non-empty `type`")
            superseded = keys.get("superseded_by")
            if superseded and not SCHEME.match(superseded):
                if not resolve(root, path, superseded.split("#", 1)[0]).is_file():
                    errors.append(f"{rel}: superseded_by target missing -> {superseded}")
            for line in fm:
                for value in SOURCE_ID.findall(line):  # block or flow style
                    source_ids.add(value.strip("\"'"))
                m = RESOURCE.match(line)
                if m:
                    value = scalar(m.group(1))
                    if not re.search(r"\s", value):
                        cites = [value]
                    else:  # `path · symbol` citations, `;`-separated
                        cites = [
                            c.split(" · ", 1)[0].strip()
                            for c in value.split(";")
                            if " · " in c
                        ]
                    for cite in cites:
                        target = cite.split("#", 1)[0]
                        if not target or SCHEME.match(target) or re.search(r"\s", target):
                            continue  # URL or scope descriptor
                        if not resolve(root, path, target).exists():
                            warnings.append(
                                f"{rel}: resource {target} does not exist; a path "
                                "without a leading / resolves from this file's directory"
                            )

        defined, used = {}, set()
        for line in prose_lines(body):
            if WIKILINK.search(line):
                errors.append(f"{rel}: wikilink in body: {WIKILINK.search(line).group(0)}")
            m = FOOTNOTE_DEF.match(line)
            if m:
                defined[m.group(1)] = defined.get(m.group(1), 0) + 1
            used.update(FOOTNOTE_REF.findall(FOOTNOTE_DEF.sub("", line)))
            for target in LINK.findall(line):
                if SCHEME.match(target) or target.startswith("#"):
                    continue  # external URL or same-file anchor
                file_part = target.split("#", 1)[0]
                if not file_part.endswith(".md"):
                    continue
                dest = resolve(root, path, file_part)
                if not dest.is_file():
                    errors.append(f"{rel}: broken link -> {target}")
                elif path.name == "index.md":
                    linked.add(dest)

        if is_concept:
            for label, count in sorted(defined.items()):
                if count > 1:
                    errors.append(f"{rel}: footnote [^{label}] defined {count} times")
                if label not in source_ids:
                    errors.append(f"{rel}: footnote [^{label}] matches no sources[].id")
            for label in sorted(used - set(defined)):
                errors.append(f"{rel}: footnote [^{label}] used but not defined")

    for path in concepts:
        if path.resolve() not in linked:
            warnings.append(f"{path.relative_to(root)}: not linked from any index.md")

    for w in warnings:
        print(f"warning: {w}")
    for e in errors:
        print(f"error: {e}")
    print(f"{len(concepts)} current concept files, {len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())

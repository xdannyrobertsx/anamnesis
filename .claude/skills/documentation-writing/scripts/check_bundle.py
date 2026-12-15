#!/usr/bin/env python3
"""Check a docs/ bundle against the documentation-writing contract.

Usage: check_bundle.py [bundle-root]   (default: ./docs)

Refuses (exit 2) a directory that is not a bundle: no index.md, or an
index.md without `okf_version`. Docs in another format are not checked.

Errors (exit 1):
  - a concept file without frontmatter, or without a non-empty `type`
  - an index.md or log.md with frontmatter (bundle-root index.md may carry
    only `okf_version`)
  - a [[wikilink]] outside code
  - a relative or bundle-absolute .md link whose target does not exist
Warnings (exit 0):
  - a concept file no index.md links to
  - a concept file whose `sources` has no `last_modified`
Stdlib only, so it runs anywhere python3 does.
"""

import re
import sys
from pathlib import Path

LINK = re.compile(r"\]\(([^)\s]+?)(?:\s+\"[^\"]*\")?\)")
WIKILINK = re.compile(r"\[\[[^\]]+\]\]")
FENCE = re.compile(r"^(```|~~~)")
INLINE_CODE = re.compile(r"`[^`]*`")


def split_frontmatter(text):
    """Return (frontmatter_lines or None, body)."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, text
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            return lines[1:i], "\n".join(lines[i + 1 :])
    return None, text  # unterminated block counts as no frontmatter


def top_level_keys(fm_lines):
    keys = {}
    for line in fm_lines:
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if m:
            keys[m.group(1)] = m.group(2).strip().strip("\"'")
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
        text = path.read_text(encoding="utf-8")
        if not text.strip():
            continue
        fm, body = split_frontmatter(text)

        if path.name in ("index.md", "log.md"):
            if fm is not None:
                keys = set(top_level_keys(fm))
                if not (rel == Path("index.md") and keys <= {"okf_version"}):
                    errors.append(f"{rel}: {path.name} carries frontmatter")
        else:
            concepts.append(path)
            if fm is None:
                errors.append(f"{rel}: no frontmatter")
            else:
                keys = top_level_keys(fm)
                if not keys.get("type"):
                    errors.append(f"{rel}: frontmatter has no non-empty `type`")
                if "sources" in keys and not any(
                    "last_modified:" in l for l in fm
                ):
                    warnings.append(f"{rel}: sources without last_modified")

        for n, line in enumerate(prose_lines(body), 1):
            if WIKILINK.search(line):
                errors.append(f"{rel}: wikilink in body: {WIKILINK.search(line).group(0)}")
            for target in LINK.findall(line):
                if re.match(r"^[a-z][a-z0-9+.-]*:", target) or target.startswith("#"):
                    continue  # external URL or same-file anchor
                file_part = target.split("#", 1)[0]
                if not file_part.endswith(".md"):
                    continue
                dest = (
                    root / file_part.lstrip("/")
                    if file_part.startswith("/")
                    else path.parent / file_part
                ).resolve()
                if not dest.is_file():
                    errors.append(f"{rel}: broken link -> {target}")
                elif path.name == "index.md":
                    linked.add(dest)

    for path in concepts:
        if path.resolve() not in linked:
            warnings.append(f"{path.relative_to(root)}: not linked from any index.md")

    for w in warnings:
        print(f"warning: {w}")
    for e in errors:
        print(f"error: {e}")
    print(f"{len(concepts)} concept files, {len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())

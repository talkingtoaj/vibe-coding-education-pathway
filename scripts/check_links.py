#!/usr/bin/env python3
"""Check that links between course files point at real files.

Checks two kinds of reference in every .md file:
  1. Wikilinks like [[09-skills]] or [[UCA-teaching.md]] must name a file in the repo root.
     Links into the learner's second brain (anything with a "/", or a name in
     SECOND_BRAIN below) are skipped: those files live on the learner's machine.
  2. "lesson 9" / "stage 7b" must match a lesson file (09-*.md, 07b-*.md). If a title
     follows, as in "Stage 3 (Spec Writing)" or "Stage 3: Spec Writing", it must match
     that file's "# " heading.

Run: python3 scripts/check_links.py   (exit 1 on any broken reference)
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SECOND_BRAIN = {"progress", "context", "project-spec"}

WIKILINK = re.compile(r"\[\[([^\]|#]+)")
# Only the keyword ignores case: a title must start with a capital letter,
# so "lesson 9 (they install it)" is not read as a title.
LESSON_REF = re.compile(r"\b(?i:lesson|stage)\s+(\d+)([a-z]?)\b(?:\s*(?:\(|:)\s*([A-Z][^)\n.,\"]*))?")


def lesson_files():
    out = {}
    for f in ROOT.glob("*.md"):
        m = re.match(r"(\d+)([a-z]?)-", f.name)
        if m:
            out[(int(m.group(1)), m.group(2))] = f
    return out


def heading(f):
    for line in f.read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return ""


def words(s):
    return set(re.sub(r"[^a-z0-9]+", " ", s.lower()).split())


def title_matches(title, heading_text):
    """A short title is fine if every word of it is in the lesson's heading."""
    want = words(title)
    return bool(want) and want <= words(heading_text)


def main():
    lessons = lesson_files()
    errors = []
    for f in sorted(ROOT.glob("*.md")):
        for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            where = f"{f.name}:{n}"
            for target in WIKILINK.findall(line):
                t = target.strip()
                if "/" in t or t in SECOND_BRAIN:
                    continue
                if not ((ROOT / t).is_file() or (ROOT / f"{t}.md").is_file()):
                    errors.append(f"{where}: [[{t}]] points at no file")
            for num, letter, title in LESSON_REF.findall(line):
                key = (int(num), letter.lower())
                if key not in lessons:
                    errors.append(f"{where}: no lesson file for '{num}{letter}'")
                    continue
                if title and not title_matches(title, heading(lessons[key])):
                    errors.append(
                        f"{where}: '{num}{letter} {title.strip()}' but {lessons[key].name} is '{heading(lessons[key])}'"
                    )
    for e in errors:
        print(e)
    if errors:
        print(f"\n{len(errors)} broken reference(s).")
        return 1
    print("All course links OK.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

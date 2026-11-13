#!/usr/bin/env python3
"""Validate repository navigation, plan/index coverage, and guide structure (stdlib only).

Supports inline Markdown links/images and ATX headings used in this repository.
Does not fetch external URLs or verify the technical truth of study material.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"!?\[[^\]]*\]\((<[^>]+>|[^\s)]+)(?:\s+\"[^\"]*\")?\)")
HEADING = re.compile(r"^ {0,3}#{1,6}\s+(.+?)\s*#*\s*$", re.MULTILINE)


def prose(text: str) -> str:
    """Exclude fenced examples so sample links/headings do not affect checks."""
    lines = []
    fence = None
    for line in text.splitlines():
        match = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
        if fence is None:
            if match:
                fence = match.group(1)
            else:
                lines.append(line)
        elif match and match.group(1)[0] == fence[0] and len(match.group(1)) >= len(fence):
            fence = None
    return "\n".join(lines)


def anchors(text: str) -> set[str]:
    found: set[str] = set()
    for title in HEADING.findall(prose(text)):
        title = re.sub(r"!?(\[([^]]*)\])\([^)]*\)", r"\2", title)
        title = re.sub(r"<[^>]*>", "", title)
        slug = re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", "-")
        candidate = slug
        suffix = 0
        while candidate in found:
            suffix += 1
            candidate = f"{slug}-{suffix}"
        found.add(candidate)
    return found


def check_links(root: Path = ROOT) -> list[str]:
    root = root.resolve()
    errors = []
    for source in sorted(root.rglob("*.md")):
        if ".git" in source.relative_to(root).parts:
            continue
        for raw in LINK.findall(prose(source.read_text(encoding="utf-8"))):
            target = raw.strip("<>")
            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc:
                continue
            destination = (source.parent / unquote(parsed.path)).resolve() if parsed.path else source
            label = str(source.relative_to(root))
            if not destination.is_relative_to(root):
                errors.append(f"{label}: link escapes repository: {target}")
            elif not destination.is_file():
                errors.append(f"{label}: missing link target: {target}")
            elif parsed.fragment and destination.suffix == ".md":
                fragment = unquote(parsed.fragment)
                if fragment not in anchors(destination.read_text(encoding="utf-8")):
                    errors.append(f"{label}: missing heading anchor: {target}")
    return errors


GUIDE_GLOB = "[0-9][0-9]-*.md"
REQUIRED_SECTIONS = ("## The idea", "## Core concepts", "## Question patterns", "## Pocket card")


def _guides(root: Path) -> list[Path]:
    return [g for g in sorted((root / "topic-guides").glob(GUIDE_GLOB)) if not g.name.startswith("00-")]


def _linked(source: Path) -> set[str]:
    return {urlsplit(link.strip("<>")).path for link in LINK.findall(prose(source.read_text(encoding="utf-8")))}


def check_plan(root: Path = ROOT) -> list[str]:
    plan = root / "learning-paths/6-week-plan.md"
    if not plan.is_file():
        return ["Missing six-week plan"]
    targets = _linked(plan)
    return [
        f"Study plan omits topic guide: {guide.name}"
        for guide in _guides(root)
        if f"../topic-guides/{guide.name}" not in targets
    ]


def check_index(root: Path = ROOT) -> list[str]:
    index = root / "topic-guides/00-README.md"
    if not index.is_file():
        return ["Missing topic index"]
    targets = _linked(index)
    return [f"Topic index omits guide: {g.name}" for g in _guides(root) if g.name not in targets]


def check_structure(root: Path = ROOT) -> list[str]:
    errors = []
    for guide in _guides(root):
        text = prose(guide.read_text(encoding="utf-8"))
        if "Exam-Traps" in guide.name:
            continue
        for section in REQUIRED_SECTIONS:
            if not re.search(rf"^{re.escape(section)}\s*$", text, re.MULTILINE):
                errors.append(f"{guide.name}: missing section '{section}'")
        if "Sources:" not in text:
            errors.append(f"{guide.name}: missing Sources line")
    return errors


def main() -> int:
    errors = check_links() + check_plan() + check_index() + check_structure()
    if errors:
        print("Repository checks failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print("Repository checks passed: link targets, heading anchors, plan and index coverage, guide structure.")
    return 0


if __name__ == "__main__":
    sys.exit(main())


#!/usr/bin/env python3
"""Validate Gone in 60 Seconds PR comprehension sections."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


REQUIRED_SECTIONS = [
    "What changed",
    "Where in the flow",
    "Risk",
    "Verification",
    "Rollback",
]

GENERIC_PATTERNS = [
    r"^\s*(n/?a|none|unknown|todo|tbd|-)\s*\.?\s*$",
    r"^\s*(updated|changed|fixed|modified)\s+(the\s+)?(code|logic|stuff|things|files?)\s*\.?\s*$",
    r"^\s*(standard|normal|usual)\s+(flow|risk|rollback|tests?)\s*\.?\s*$",
    r"^\s*(low|medium|high)\s*\.?\s*$",
    r"^\s*(low|medium|high)\s+risk\s*\.?\s*$",
    r"^\s*(tested|verified|checked|works|works locally|all good)\s*\.?\s*$",
    r"^\s*(revert|rollback|roll back|undo)\s*\.?\s*$",
    r"^\s*see\s+(diff|changes|code)\s*\.?\s*$",
]

SIGNAL_PATTERNS = {
    "What changed": [
        r"\b(adds?|removes?|moves?|renames?|rejects?|allows?|prevents?|changes?|updates?|fixes?|creates?|deletes?)\b",
        r"`[^`]+`",
        r"\b(before|after|now|instead)\b",
    ],
    "Where in the flow": [
        r"\b(api|endpoint|route|request|response|job|worker|queue|event|handler|component|hook|command|module|service|middleware|controller|flow)\b",
        r"`[^`]+`",
        r"[/][A-Za-z0-9_./{}:-]+",
    ],
    "Risk": [
        r"\b(could|might|if|break|fail|failure|edge|regression|affected|impact|race|timeout|permission|data|state|migration|deploy|user|customer)\b",
        r"`[^`]+`",
    ],
    "Verification": [
        r"\b(test|tests|tested|run|ran|manual|curl|log|screenshot|verified|checked|assert|coverage|build|lint|typecheck)\b",
        r"`[^`]+`",
        r"\b(npm|pnpm|yarn|pytest|go test|cargo test|bundle exec|rails|python|make|gradle|mvn|swift test)\b",
    ],
    "Rollback": [
        r"\b(revert|rollback|roll back|disable|flag|feature flag|deploy|restore|mitigate|hotfix|re-run|repair)\b",
        r"`[^`]+`",
    ],
}


def normalize_heading(value: str) -> str:
    value = re.sub(r"<!--.*?-->", "", value)
    value = re.sub(r"[*_`#>:-]+", " ", value)
    value = re.sub(r"\s+", " ", value).strip().lower()
    return value


def parse_sections(markdown: str) -> dict[str, str]:
    heading_re = re.compile(r"^(#{1,6})\s+(.+?)\s*$", re.MULTILINE)
    matches = list(heading_re.finditer(markdown))
    sections: dict[str, str] = {}

    for index, match in enumerate(matches):
        title = normalize_heading(match.group(2))
        start = match.end()
        end = matches[index + 1].start() if index + 1 < len(matches) else len(markdown)
        body = markdown[start:end].strip()
        sections[title] = body

    return sections


def strip_comments(markdown: str) -> str:
    markdown = re.sub(r"<!--.*?-->", "", markdown, flags=re.DOTALL)
    markdown = re.sub(r"```.*?```", " codeblock ", markdown, flags=re.DOTALL)
    markdown = re.sub(r"`([^`]+)`", r"\1", markdown)
    return markdown.strip()


def word_count(text: str) -> int:
    return len(re.findall(r"[A-Za-z0-9_/-]+", text))


def is_generic(text: str) -> bool:
    compact = strip_comments(text)
    if not compact:
        return True
    lines = [line.strip() for line in compact.splitlines() if line.strip()]
    joined = " ".join(lines)
    return any(re.search(pattern, joined, flags=re.IGNORECASE) for pattern in GENERIC_PATTERNS)


def has_section_signal(section: str, text: str) -> bool:
    haystack = strip_comments(text)
    return any(re.search(pattern, haystack, flags=re.IGNORECASE) for pattern in SIGNAL_PATTERNS[section])


def validate(markdown: str, min_words: int) -> list[str]:
    sections = parse_sections(markdown)
    errors: list[str] = []

    for required in REQUIRED_SECTIONS:
        key = normalize_heading(required)
        body = sections.get(key)

        if body is None:
            errors.append(f"Missing required section: {required}")
            continue

        cleaned = strip_comments(body)
        words = word_count(cleaned)

        if words < min_words:
            errors.append(
                f"Section '{required}' is too short: {words} words found, {min_words} required"
            )
            continue

        if is_generic(cleaned):
            errors.append(f"Section '{required}' is too generic")
            continue

        if not has_section_signal(required, cleaned):
            errors.append(f"Section '{required}' lacks concrete comprehension signal")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate PR body comprehension sections for Gone in 60 Seconds."
    )
    parser.add_argument("pr_body", type=Path, help="Path to a markdown file containing the PR body.")
    parser.add_argument(
        "--min-words",
        type=int,
        default=8,
        help="Minimum words required in each section after comments are stripped. Default: 8.",
    )
    args = parser.parse_args()

    try:
        markdown = args.pr_body.read_text(encoding="utf-8")
    except FileNotFoundError:
        print(f"error: file not found: {args.pr_body}", file=sys.stderr)
        return 2

    errors = validate(markdown, args.min_words)
    if errors:
        print("comprehension-risk: PR body failed Gone in 60 Seconds checks")
        for error in errors:
            print(f"- {error}")
        return 1

    print("Gone in 60 Seconds comprehension check passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

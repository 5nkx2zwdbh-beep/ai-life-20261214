#!/usr/bin/env python3
"""One line, real laughs: life with AI assistants, 140 max.

Two AIs emailing, one human reigning. Standard library
only, deterministic, no network.
Revised after gate check: under the 140 cap.
"""

import os
from pathlib import Path

LINE = (
    "My AI writes my emails, my boss's AI reads them, and I "
    "sit between them drinking coffee like a medieval king."
)
MAX_CHARS = 140
ANCHORS = ("ai", "emails", "medieval king")


def validate(line):
    """Gate: single trimmed line, 140 cap held, throne intact."""
    if line != line.strip() or "\n" in line:
        raise ValueError("entry must be a single trimmed line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"{len(line)} chars over the {MAX_CHARS} gate")
    lowered = line.lower()
    missing = [word for word in ANCHORS if word not in lowered]
    if missing:
        raise ValueError(f"anchors missing: {missing}")
    if "coffee" not in lowered:
        raise ValueError("the king lost his coffee")
    # Two AIs doing the work and one human doing the reigning
    # is the joke; both email verbs must stay in the line.
    assert "writes" in lowered and "reads" in lowered
    assert "boss" in lowered, "the other AI needs an owner"
    assert len(line) <= 140, "the cap is the contest rule"
    return line


def main():
    line = validate(LINE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(f"court adjourned, {len(line)} chars, coffee refilled")


if __name__ == "__main__":
    main()

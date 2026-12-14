#!/usr/bin/env python3
"""Medieval king between AIs: life with assistants, 140 max."""
import os
from pathlib import Path

royal_line = ("My AI writes my emails, my boss's AI reads them, and I "
              "sit between them drinking coffee like a medieval king.")
assert len(royal_line) <= 140, "the contest cap is 140 characters"
assert "writes" in royal_line and "reads" in royal_line
assert "medieval king" in royal_line, "the throne is the punchline"
assert "coffee" in royal_line, "kings need their coffee"
assert royal_line.count("AI") == 2, "two AIs, one reigning human"
court_out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
court_out.mkdir(parents=True, exist_ok=True)
(court_out / "entry.txt").write_text(royal_line + "\n", encoding="utf-8")
# Revised compact: two AIs work, one king reigns, coffee flows.
print("court adjourned; both AIs dismissed, coffee refilled for the king")

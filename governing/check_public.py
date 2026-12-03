"""Border check for text that leaves the repository for the report draft or the customer.

Fails on internal keys the reader cannot follow: Jira numbers (SCRUM-nnn), repository file paths, and plan
labels (THR-n, ADV-n, ASM-n, LAND-n, RPT-n). Map each to its report section with governing/ids.md.
For a paste list, only the replacement text is checked (the last column of each table row).
Usage: python3 governing/check_public.py FILE [FILE ...]
"""
import re
import sys

PATTERNS = {
    "Jira number": r"\bSCRUM-\d+\b",
    "plan label": r"\b(THR|ADV|ASM|LAND|RPT)-\d+\b",
    "file path": r"`?\b[\w-]+/[\w./-]+\.(md|py|html|json)\b`?|\b[\w-]+\.(md|py)\b",
}


def public_text(path):
    lines = open(path).read().split("\n")
    if "paste list" not in "\n".join(lines[:5]).lower() and "paste-list" not in path:
        return list(enumerate(lines, 1))
    out = []
    for i, line in enumerate(lines, 1):
        if line.startswith("|") and not line.startswith("|---"):
            cells = [c.strip() for c in line.strip("|").split("|")]
            out.append((i, cells[-1]))
    return out


bad = 0
for path in sys.argv[1:]:
    for i, text in public_text(path):
        for name, pat in PATTERNS.items():
            for m in re.finditer(pat, text):
                bad += 1
                print(f"{path}:{i}: {name}: {m.group()}")
print(f"{bad} internal references" + ("" if bad else ": ready to leave the repository"))
sys.exit(1 if bad else 0)

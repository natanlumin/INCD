"""Completion check for scrum293.md. Re-run after any change to a cell or a threat.

Checks: Tables 2 and 3 hold every threat T1 to T21 once, Table 6 every vector E1 to E3, Table 4 a basis for
every threat; every cell is one of est, emg, ne, na (no blank); every EM id cited has a log row and every
row is cited; no em or en dashes.
Usage: python3 check293.py [scrum293.md]
"""
import re
import sys

path = sys.argv[1] if len(sys.argv) > 1 else "scrum293.md"
s = open(path).read()
errors = []
VALUES = {"est", "emg", "ne", "na"}


def table(caption, ncells):
    """Rows of the table under the caption: id -> list of value cells."""
    block = s[s.index(caption):]
    block = block[: block.index("\n\n", block.index("|---"))]
    rows = {}
    for line in block.split("\n"):
        m = re.match(r"^\| ([TE]\d+) [^|]+\|(.*)\|$", line)
        if m:
            rows[m.group(1)] = [c.strip() for c in m.group(2).split("|")][:ncells]
    return rows


threats = {f"T{i}" for i in range(1, 22)}
vectors = {"E1", "E2", "E3"}
for caption, n, want in [("**Table 2.", 5, threats), ("**Table 3.", 5, threats), ("**Table 6.", 10, vectors)]:
    rows = table(caption, n)
    if set(rows) != want:
        errors.append(f"{caption} rows: missing {sorted(want - set(rows))}, extra {sorted(set(rows) - want)}")
    for k, cells in rows.items():
        bad = [c for c in cells if c not in VALUES]
        if len(cells) != n or bad:
            errors.append(f"{caption} {k}: cells {cells}")
t4 = set(re.findall(r"^\| (T\d+) ", s[s.index("**Table 4."):s.index("## Part 5")], re.M))
if t4 != threats:
    errors.append(f"Table 4 basis missing for {sorted(threats - t4)}")

log = set(re.findall(r"^\| (EM-\d+) \|", s, re.M))
body = s[: s.index("## Source log")]
cited = set(re.findall(r"EM-\d+", body))
errors += [f"{c} cited, no log row" for c in sorted(cited - log)]
errors += [f"{c} in log, never cited" for c in sorted(log - cited)]
if re.search("[–—]", s):
    errors.append("em or en dash present")

cells = sum(len(v) for v in table("**Table 2.", 5).values()) + sum(len(v) for v in table("**Table 3.", 5).values())
print(f"{len(threats)} threats, {len(vectors)} vectors, {cells} threat cells; {len(log)} EM sources")
print("\n".join(errors) if errors else "all checks pass")
sys.exit(1 if errors else 0)

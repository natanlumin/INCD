"""Completion check for scrum295.md. Re-run after any change to the rubric or to a marker.

Checks: Table 3 and Table 4 agree on every level; every total, band and availability follows the
rubric (Part 2.2, 2.3); every CT id cited has a log row and every row is cited; no em or en dashes.
Usage: python3 check295.py [scrum295.md]
"""
import re
import sys

path = sys.argv[1] if len(sys.argv) > 1 else "scrum295.md"
s = open(path).read()
errors = []

t3 = {}
for m in re.finditer(r"^\| (K\d+) \| [^|]+ \| (\d):[^|]* \| (\d):[^|]* \| (\d):[^|]* \| (\d):[^|]* \| (\d):[^|]* \|$", s, re.M):
    t3[m.group(1)] = [int(m.group(i)) for i in range(2, 7)]
t4 = {}
for m in re.finditer(r"^\| (K\d+) \| [^|]+ \| (\d)-(\d)-(\d)-(\d)-(\d) = (\d+), (\w+) \| [^|]+ \| [^|]+ \| (\w+) \|", s, re.M):
    t4[m.group(1)] = ([int(m.group(i)) for i in range(2, 7)], int(m.group(7)), m.group(8), m.group(9))

if set(t3) != set(t4):
    errors.append(f"rows differ: Table 3 only {set(t3) - set(t4)}, Table 4 only {set(t4) - set(t3)}")
for k, (parts, total, band, avail) in t4.items():
    if t3.get(k) != parts:
        errors.append(f"{k}: Table 3 {t3.get(k)} vs Table 4 {parts}")
    if sum(parts) != total:
        errors.append(f"{k}: total {total} != {sum(parts)}")
    want_band = "high" if total >= 11 else "medium" if total >= 6 else "low"
    if band != want_band:
        errors.append(f"{k}: band {band}, rubric gives {want_band}")
    ta = parts[2]
    want_av = "existing" if ta >= 2 else "emerging" if ta == 1 else "missing"
    if avail != want_av:
        errors.append(f"{k}: availability {avail}, rubric gives {want_av}")

log = set(re.findall(r"^\| (CT-\d+) \|", s, re.M))
body = s[: s.index("## Source log")]
cited = set(re.findall(r"CT-\d+", body))
for c in sorted(cited - log):
    errors.append(f"{c} cited, no log row")
for c in sorted(log - cited):
    errors.append(f"{c} in log, never cited")
if re.search("[–—]", s):
    errors.append("em or en dash present")

print(f"{len(t4)} controls; {len(log)} CT sources")
print("\n".join(errors) if errors else "all checks pass")
sys.exit(1 if errors else 0)

"""Cross-reference check across the repository (governing/ids.md).

Checks:
  1. ids resolve: every T, C, K, M, P, D, F, Qn.k and en.k used exists in its owner table;
  2. short labels: "Tn <name>" never pairs a number with another threat's name or label; annex rows that
     quote a Qn.k or en.k text match the stage tables word for word;
  3. sources: every cited source id has a log row somewhere; log rows never cited are listed as info;
  4. symbol tables: each "Symbols from outside this document" row points to the owner named in ids.md.
Usage: python3 governing/check_refs.py [--info]
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKIP_DIRS = {"development", ".git", "report-draft-sync"}
SKIP_FILES = {"glossary-changes-2026-10-07.md", "glossary-changes-2026-10-12.md", "glossary-changes-2026-12-03.md",
              "land-1-dan-decision-sheet.md", "parked-section-2-material.md", "land-1-jira-draft.md",
              "land-1-subtasks.md", "rpt-style-guide-subtasks.md"}
# report-text sets the id rules apply to; the six-tests papers keep their own lay numbering
ID_SCOPE = ["process", "governing"]

HUB = "process/huggingface/hub-supply-chain-threats.md"
S288 = "process/scrum-288/scrum288.md"
S289 = "process/scrum-289/scrum289.md"
S284 = "process/scrum-284/stage-tables.md"
S295 = "process/scrum-295/scrum295.md"
S293 = "process/scrum-293/scrum293.md"


def files(dirs):
    for d in dirs:
        for p in sorted((ROOT / d).rglob("*.md")):
            if SKIP_DIRS & set(p.relative_to(ROOT).parts) or p.name in SKIP_FILES or p.name.startswith("subtask_"):
                continue
            yield p


def text(rel):
    return (ROOT / rel).read_text()


def owner_ids():
    """Read each id set from its owner table, as listed in ids.md."""
    o = {}
    hub, s288, s289, s284, s295 = text(HUB), text(S288), text(S289), text(S284), text(S295)
    t6 = hub[hub.index("**Table 6."):hub.index("**Table 7.")]
    o["T"] = {m.group(1): (m.group(2).strip(), m.group(3).strip())
              for m in re.finditer(r"^\| (T\d+) ([^|]+)\| T\d+ ([^|]+)\|", t6, re.M)}
    t3 = s288[s288.index("**Table 3. Register"):]
    for m in re.finditer(r"^\| (T\d+) ([^|]+)\|", t3, re.M):
        o["T"].setdefault(m.group(1), (m.group(2).strip(), m.group(2).strip()))
    c3 = hub[hub.index("**Table 3."):hub.index("**Table 4.")]
    o["C"] = set(re.findall(r"^\| (C\d+) \|", c3, re.M))
    o["P"] = set(re.findall(r"^\| (P\d+) [A-Za-z]", s289, re.M))
    o["D"] = set(re.findall(r"^\| (D\d+) [A-Za-z]", s289, re.M))
    o["Q"] = set(re.findall(r"^\| (Q\d\.\d+) \|", s284, re.M))
    o["e"] = set(re.findall(r"^\| (e\d\.\d+) \|", s284, re.M))
    o["F"] = set(re.findall(r"^\| (F\d) [a-z]", s284, re.M))
    o["K"] = set(re.findall(r"^\| (K\d+) \|", s295[s295.index("**Table 4."):s295.index("**Table 5.")], re.M))
    o["M"] = set(re.findall(r"^\| (M\d+) \|", s295[s295.index("**Table 5."):], re.M))
    s293 = text(S293)
    o["E"] = set(re.findall(r"^\| (E\d+) [A-Za-z]", s293[s293.index("**Table 6."):], re.M))
    return o


def expand(tok):
    """'T1 to T8' -> T1..T8; 'Q1.1 to Q4.4' is a span label, left to the owner check of its ends."""
    m = re.fullmatch(r"([A-Z])(\d+) to \1(\d+)", tok)
    if m:
        return [f"{m.group(1)}{i}" for i in range(int(m.group(2)), int(m.group(3)) + 1)]
    return [tok]


def main():
    info = "--info" in sys.argv
    errors, notes = [], []
    o = owner_ids()
    for k in "TCPDQeFKME":
        if not o[k]:
            errors.append(f"owner table for {k} not found (ids.md out of date?)")

    # 1 and 2: ids and labels
    pat = {"T": r"(?<![.\w])T(\d{1,2})\b", "C": r"\bC(\d+)\b", "K": r"\bK(\d+)\b", "M": r"\bM(\d+)\b",
           "P": r"\bP(\d+)\b", "D": r"\bD(\d+)\b", "F": r"\bF(\d)\b", "Q": r"\bQ(\d\.\d+)\b", "e": r"\be(\d\.\d+)\b",
           "E": r"\bE(\d+)\b"}
    # ids that are cited only where the set's owner is named nearby; elsewhere the letter means something else
    context = {"C": r"C1 to C18|C\d+ \(|Hub|control", "K": r"K\d+|control", "M": r"missing|M\d+ ",
               "P": r"propert|P1 to P6|SCRUM-289", "D": r"propert|D1 to D5|SCRUM-289|discoverable",
               "F": r"famil|F1 to F4", "E": r"vector|emerging|E1 to E3|agentic|MCP|derivative contamination"}
    names = {}
    for t, (full, short) in o["T"].items():
        for n in {full, short}:
            names[n.lower()] = t
    for p in files(ID_SCOPE):
        rel = p.relative_to(ROOT)
        for i, line in enumerate(p.read_text().split("\n"), 1):
            if re.match(r"^\| [A-Z]{2,4}-\d+", line):
                continue
            for k, rx in pat.items():
                for m in re.finditer(rx, line):
                    ident = f"{k}{m.group(1)}"
                    if ident in o[k]:
                        continue
                    if k in context and not re.search(context[k], line):
                        continue
                    errors.append(f"{rel}:{i}: {ident} not in its owner table")
            for m in re.finditer(r"\b(T\d+) ([a-z][a-z -]+)", line):
                said = m.group(2).lower()
                for n, t in names.items():
                    if said.startswith(n) and t != m.group(1) and not said.startswith(o["T"].get(m.group(1), ("~", "~"))[1].lower()):
                        errors.append(f"{rel}:{i}: {m.group(1)} labelled '{n}', which is {t}")

    # 2b: quoted question and evidence texts match the stage tables word for word
    st = text(S284)
    qtext = {m.group(1): m.group(2).strip() for m in re.finditer(r"^\| (Q\d\.\d+) \| ([^|]+)\|", st, re.M)}
    etext = {m.group(1): f"{m.group(2).strip()}: {m.group(3).strip()}"
             for m in re.finditer(r"^\| (e\d\.\d+) \| ([^|]+)\| ([^|]+)\|", st, re.M)}
    for p in files(["process"]):
        if p.name == "stage-tables.md":
            continue
        for i, line in enumerate(p.read_text().split("\n"), 1):
            m = re.match(r"^\| (Q\d\.\d+|e\d\.\d+) \| S\d [a-z ]+\| ([^|]+)\|", line)
            if not m:
                continue
            want = (qtext if m.group(1)[0] == "Q" else etext).get(m.group(1))
            if want and m.group(2).strip() != want:
                errors.append(f"{p.relative_to(ROOT)}:{i}: {m.group(1)} quoted as '{m.group(2).strip()[:60]}', "
                              f"stage tables say '{want[:60]}'")

    # 3: sources
    logs, cited = {}, {}
    for p in files(["process", "governing", "foundation", "landscape", "lay-package", "report-sections"]):
        rel = p.relative_to(ROOT)
        for i, line in enumerate(p.read_text().split("\n"), 1):
            m = re.match(r"^\| ([A-Z]{2,4}-\d+[a-z]?) \|", line)
            if m:
                logs.setdefault(m.group(1), rel)
                continue
            for c in re.findall(r"\b([A-Z]{2,3}-\d+)\b", line):
                cited.setdefault(c, f"{rel}:{i}")
    prefixes = {k.split("-")[0] for k in logs}
    for c, where in sorted(cited.items()):
        if c.split("-")[0] in prefixes and c not in logs and not c.startswith("SCRUM"):
            errors.append(f"{where}: source {c} cited, no log row")
    for c in sorted(set(logs) - set(cited)):
        notes.append(f"{logs[c]}: log row {c} never cited outside its log")

    # 4: symbol tables
    owner_word = {"T1": "SCRUM-288|supply-chain|hub-supply-chain|threats document", "T9": "SCRUM-288",
                  "P": "SCRUM-289", "D": "SCRUM-289", "S": "SCRUM-284", "Q": "SCRUM-284", "e": "SCRUM-284",
                  "F": "SCRUM-284", "E": "SCRUM-293", "K": "SCRUM-295", "M": "SCRUM-295", "C": "supply-chain|hub-supply-chain|Hub"}
    for p in files(["process"]):
        s = p.read_text()
        if "## Symbols from outside" not in s:
            continue
        block = s[s.index("## Symbols from outside"):]
        for line in block.split("\n"):
            m = re.match(r"^\| ([A-Za-z]\d[^|]*?) \|(.*)\|\s*$", line)
            if not m:
                continue
            first = m.group(1)
            key = first[0]
            if key == "T":
                key = "T9" if re.match(r"T(9|1\d|2\d)", first) else "T1"
            want = owner_word.get(key)
            if want and not re.search(want, m.group(2)):
                errors.append(f"{p.relative_to(ROOT)}: symbol row '{first}' does not name its owner ({want})")

    print("\n".join(errors) if errors else "")
    if info:
        print("\n".join(notes))
    print(f"{len(errors)} errors; {len(notes)} log rows cited only in their own log"
          + ("" if info else " (--info lists them)"))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())

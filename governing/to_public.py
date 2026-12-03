"""Convert a working draft's internal keys to report sections, for text leaving the repository.

Reads the mapping from governing/ids.md ("Internal items and their report sections"), so a change to the
table of contents is made there only. Rules, in order:
  1. glossary tags "(SCRUM-281)" after a term are dropped (Appendix D defines every term);
  2. "SCRUM-281, section 2.4" and similar keep only the section;
  3. a key followed by a threat, property or part picks the one section that holds it
     (SCRUM-288, T15 -> section 4.4; SCRUM-293, Part 5 -> section 4.7; SCRUM-289, D -> section 6.3);
  4. any other SCRUM key becomes its sections ("sections 5.1 and 5.2");
  5. plan labels (THR-4, ADV-2, THR-5) become their sections through the same mapping;
  6. paths to drafts become their sections (process/scrum-295/... -> sections 5.1 and 5.2).
What is left (file paths, unmapped keys) is reported by governing/check_public.py for a manual pass.
The drafts are never changed: output goes to OUT_DIR.
Usage: python3 governing/to_public.py OUT_DIR FILE [FILE ...]
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PLAN = {"THR-4": "SCRUM-293", "THR-5": "SCRUM-295", "ADV-2": "SCRUM-294"}
# files that are not a SCRUM item, mapped as ids.md maps them
PATHS = [(r"process/huggingface/hub-supply-chain-threats\.md", "section 4.2"),
         (r"governing/report-style-guide-and-glossary\.md", "Appendix D"),
         (r"(?:process/scrum-284/)?stage-tables\.md", "section 6.1"),
         (r"landscape/serving-and-compiled-artefacts\.md", "section 3.2")]


def mapping():
    ids = (ROOT / "governing" / "ids.md").read_text()
    m = {}
    for row in re.findall(r"^\| (SCRUM-\d+)[^|]*\| ([^|]+) \|", ids, re.M):
        m.setdefault(row[0], re.findall(r"(?:^|; )((?:\d\.\d|Appendix [A-Z]))", row[1]))
    m["SCRUM-281"] = ["2.4"]
    return m


def words(secs):
    secs = [s if s.startswith("Appendix") else f"section {s}" if len(secs) == 1 else s for s in secs]
    if len(secs) == 1:
        return secs[0]
    return "sections " + ", ".join(secs[:-1]) + " and " + secs[-1]


def convert(text, m):
    text = re.sub(r"\s*\(SCRUM-281\)", "", text)
    text = re.sub(r"\bSCRUM-\d+, (sections? \d)", r"\1", text)

    def threat(mo):
        n = int(mo.group(2))
        return f"section {'4.3' if n <= 14 else '4.4'}, T{n}"
    text = re.sub(r"\b(SCRUM-288),? T(\d+)", threat, text)
    text = re.sub(r"\bSCRUM-293, (Part 5|E\d)", r"section 4.7, \1", text)
    text = re.sub(r"\bSCRUM-289, (P\d|Part 2)", r"section 6.2, \1", text)
    text = re.sub(r"\bSCRUM-289, (D\d|Part 3)", r"section 6.3, \1", text)
    for label, key in PLAN.items():
        text = re.sub(rf"\b{label}\b(?: \({key}\))?", key, text)
        text = re.sub(rf"\b{key} \({label}\)", key, text)
    text = re.sub(r"\s*\(`?governing/ids\.md`?\)", "", text)
    for path, key in PATHS:
        text = re.sub(rf"`?\b{path}\b`?", key, text)
    text = re.sub(r"`?\bprocess/scrum-(\d+)/[\w./-]+\.(?:md|html)\b`?", r"SCRUM-\1", text)
    return re.sub(r"\bSCRUM-\d+\b", lambda mo: words(m[mo.group()]) if mo.group() in m else mo.group(), text)


def main():
    out = pathlib.Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    m = mapping()
    for f in sys.argv[2:]:
        p = pathlib.Path(f)
        (out / p.name).write_text(convert(p.read_text(), m))
        print(f"{p} -> {out / p.name}")


if __name__ == "__main__":
    main()

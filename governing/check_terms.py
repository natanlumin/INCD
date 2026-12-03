"""Glossary consistency check across the repository (style guide v1.4, section 1).

Flags the uses the glossary's "Avoid" columns rule out and that can be found by pattern. A hit is a
candidate, not a verdict: product names, quotations from sources and the glossary's own avoid column are
exempt by rule and listed in ALLOW. Usage: python3 governing/check_terms.py [--all]
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCOPE = ["governing", "foundation", "landscape", "lay-package", "report-sections", "process"]
SKIP_DIRS = {"development", ".git", "report-draft-sync"}  # report-draft-sync quotes the old draft wording it replaces
# research files dated at the cut-off keep their wording; they are sources, not report text
RESEARCH = {"landscape"}
# report text awaiting a decision: listed, not counted
PENDING = {}
SKIP_FILES = {"glossary-changes-2026-10-07.md", "glossary-changes-2026-10-12.md",
              "glossary-changes-2026-12-03.md", "land-1-dan-decision-sheet.md",
              "parked-section-2-material.md", "land-1-jira-draft.md", "land-1-subtasks.md", "rpt-style-guide-subtasks.md"}

RULES = {
    "guard alone (use guardrail or guard model)": r"\bguards?\b(?! model)",
    "vendor (use producer, redistributor or maintainer)": r"\bvendors?\b",
    "provider alone (use serving provider)": r"(?<![Ss]erving )(?<!inference )(?<!cloud )(?<!partner )\bproviders?\b",
    "multimodal as a type": r"\bmultimodal (model|row)s?\b",
    "modality qualifier (use input or output qualifier)": r"modality qualifier|qualifier: modality",
    "mirror (not established)": r"\bmirror(s|ed|ing)?\b",
    "guardrail layers (use guardrails)": r"[Gg]uardrail layers",
    "safeguard and guard (split in v1.4)": r"safeguard and guard\b",
    "control family (use control category)": r"\b(nine|ten|eight) families\b|by family\*\*",
    "marketplace": r"\bmarketplaces?\b",
    "GGML for current files": r"\bGGML\b",
    "open-weight or open model (use open-source model)": r"\bopen[- ]weights? models?\b|(?<![-/\w])[Oo]pen models?\b",
    "stripped fork (use abliterated model)": r"\bstripped[- ]forks?\b",
    "em or en dash": "[–—]",
}
# exempt: product names, quoted titles, URLs, source-log quotations, the "not applicable" table symbol
ALLOW = re.compile(
    r"Llama Guard|Prompt ?Guard|LLM Guard|NeMo Guard|Guardrails AI|GNU Privacy Guard|ShieldGemma|Granite Guardian|"
    r"https?://\S+|\[CHECKED\]|\"[^\"]*\"|“[^”]*”|`[^`]*`|\| – \||\| – |– \||Inference Providers|"
    r"providers? of a general-purpose|guaranteed metadata|\bAvoid\b|identity provider|guard-model|llm-guard|"
    r"([Ww]hat it|actually|[Gg]ating|visibility|controls) guards?\b|which it calls guards|"
    r"mirroring:?\s+(between the repositories is\s+)?not established|not established|no mirroring|no documented mirroring|mirrored Hugging Face instance|read from a mirror|mirror to S3|"
    r"Bedrock Marketplace|cloud marketplaces|GGML executors|successor of GGML|"
    r"the Jira's guardrail layers|calls guardrail layers|The modality qualifier\.\*\* Settled|"
    r"term open-weight model is used interchangeably|open-weight model means the same|open models on Baseten|"
    r"\*\*–, not applicable|C, P and – as defined|the safeguard and guard row split"
)

def main():
    show_all = "--all" in sys.argv
    total = 0
    pending_hits = {}
    for d in SCOPE:
        if d in RESEARCH:
            continue
        for p in sorted((ROOT / d).rglob("*.md")):
            if SKIP_DIRS & set(p.parts) or p.name in SKIP_FILES:
                continue
            pending = PENDING.get(p.name)
            all_lines = p.read_text(errors="ignore").split("\n")
            for i, line in enumerate(all_lines):
                n = i + 1
                if re.match(r"^\| [A-Z]{2,3}-\d+ \|", line):
                    continue  # source-log rows quote their sources
                if p.name in ("scrum281.md", "report-style-guide-and-glossary.md") and line.startswith("|"):
                    continue  # the glossary and its copy name what to avoid
                if p.name.startswith("subtask_"):
                    continue  # Jira text, verbatim
                prev = all_lines[i - 1] if i else ""
                nxt = all_lines[i + 1] if i + 1 < len(all_lines) else ""
                joined = prev + "\n" + line + "\n" + nxt
                lo, hi = len(prev) + 1, len(prev) + 1 + len(line)
                masked = ALLOW.sub(lambda m: re.sub(r"[^\n]", " ", m.group()), joined)
                for name, pat in RULES.items():
                    if name.startswith("guard alone") and re.search(r"(Picture|Think of|Analogy:) a guard|a guard who|security guard", joined.replace("\n", " ")):
                        continue
                    for m in re.finditer(pat, masked.replace("\n", " ")):
                        if not (lo <= m.start() < hi):
                            continue  # reported on its own line
                        if pending:
                            pending_hits[p.name] = pending_hits.get(p.name, 0) + 1
                            continue
                        total += 1
                        if show_all or total <= 200:
                            print(f"{p.relative_to(ROOT)}:{n}: [{name}] ...{line[max(0, m.start() - lo - 50):m.end() - lo + 40].strip()}")
    for name, c in pending_hits.items():
        print(f"pending: {name}, {c} hits ({PENDING[name]})")
    print(f"\n{total} candidate hits")
    return 1 if total else 0

if __name__ == "__main__":
    sys.exit(main())

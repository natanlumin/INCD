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
SKIP_DIRS = {"development", ".git"}
SKIP_FILES = {"glossary-changes-2026-10-07.md", "glossary-changes-2026-10-12.md",
              "glossary-changes-2026-12-03.md", "land-1-dan-decision-sheet.md",
              "parked-section-2-material.md", "land-1-jira-draft.md", "land-1-subtasks.md"}

RULES = {
    "guard alone (use guardrail or guard model)": r"\bguards?\b(?! model)",
    "vendor (use producer, redistributor or maintainer)": r"\bvendors?\b",
    "provider alone (use serving provider)": r"(?<!serving )(?<!inference )(?<!cloud )(?<!partner )\bproviders?\b",
    "multimodal as a type": r"\bmultimodal (model|row)s?\b",
    "modality qualifier (use input or output qualifier)": r"modality qualifier|qualifier: modality",
    "mirror (not established)": r"\bmirror(s|ed|ing)?\b",
    "guardrail layers (use guardrails)": r"[Gg]uardrail layers",
    "safeguard and guard (split in v1.4)": r"safeguard and guard\b",
    "control family (use control category)": r"\b(nine|ten|eight) families\b|by family\*\*",
    "marketplace": r"\bmarketplaces?\b",
    "GGML for current files": r"\bGGML\b",
    "em or en dash": "[–—]",
}
# exempt: product names, quoted titles, URLs, source-log quotations, the "not applicable" table symbol
ALLOW = re.compile(
    r"Llama Guard|Prompt ?Guard|LLM Guard|NeMo Guard|Guardrails AI|GNU Privacy Guard|ShieldGemma|Granite Guardian|"
    r"https?://\S+|\[CHECKED\]|\"[^\"]*\"|“[^”]*”|`[^`]*`|\| – \||\| – |– \||Inference Providers|"
    r"providers? of a general-purpose|guaranteed metadata|\bAvoid\b"
)

def lines(path):
    for n, line in enumerate(path.read_text(errors="ignore").split("\n"), 1):
        yield n, line

def main():
    show_all = "--all" in sys.argv
    total = 0
    for d in SCOPE:
        for p in sorted((ROOT / d).rglob("*.md")):
            if SKIP_DIRS & set(p.parts) or p.name in SKIP_FILES:
                continue
            for n, line in lines(p):
                if p.name == "report-style-guide-and-glossary.md" and line.startswith("|"):
                    continue  # the glossary's own rows name what to avoid
                masked = ALLOW.sub(" ", line)
                for name, pat in RULES.items():
                    if name.startswith("guard alone") and re.search(r"(Picture|Think of|Analogy:) a guard|a guard who|security guard", line):
                        continue
                    for m in re.finditer(pat, masked):
                        total += 1
                        if show_all or total <= 200:
                            a = max(0, m.start() - 50)
                            print(f"{p.relative_to(ROOT)}:{n}: [{name}] ...{masked[a:m.end()+40].strip()}")
    print(f"\n{total} candidate hits")
    return 1 if total else 0

if __name__ == "__main__":
    sys.exit(main())

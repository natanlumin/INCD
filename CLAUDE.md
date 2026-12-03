# INCD report repository: working rules for Claude

The repository builds one report, "Securing Open-Source AI Models", from Jira items (SCRUM-nnn). At the
end it is a single paper, so terms, identifiers and dates must be identical in every chapter. The README
holds the full rule list, the skeleton map and the open decisions; this file is the short version to
follow on every change.

## Workflow

- Commit and push each item to `main` as soon as it is done, renames included; one commit per item.
  Run `git fetch && git rebase origin/main` before every push. No need to ask first.
- Small to big: per-item papers are the source; the master and the foundation follow them.
- Item folders are `process/scrum-NNN/`: `README.md` is the strategy, `scrumNNN.md` the task, the HTML is
  built from the task only (python-markdown 3.7, `tables` and `sane_lists`, reusing the existing `<head>`).
- Dan's decisions, when he is not available, are applied and marked **proposed**, with the rows they touch.
- INCD work stays in this repository. Do not edit, branch or open PRs in luminai/sabre for it, even where
  an older copy of an INCD file lives there; `sabre/...` paths in INCD files are provenance only.
- Never name, cite or quote the IIA submission (or its customers or forecasts) in any deliverable.

## Checks that must pass before committing report text

- `python3 governing/check_terms.py` reports 0 candidate hits.
- `python3 governing/check_refs.py` reports 0 errors (ids, short labels, source logs, symbol tables).
- `python3 process/scrum-295/check295.py` passes after any change to the rubric or a score.
- No em or en dashes anywhere; ranges are written "1 to 5".
- Anything leaving the repo for the report draft or the customer (paste lists, shared pages) passes
  `python3 governing/check_public.py FILE`: no SCRUM numbers, plan labels or file paths; report sections
  by number and name instead, mapped in `governing/ids.md`. Working drafts keep SCRUM keys until assembly.

## Fixed decisions (3 December 2026)

- **Glossary v1.4** in `governing/report-style-guide-and-glossary.md` governs; define a term there first,
  then apply it. Change log: `process/scrum-281/glossary-changes-2026-12-03.md`.
- **open-source model** is the report's term. The glossary definition says *open-weight model* means the
  same; don't use "open-weight model" or "open model" elsewhere.
- **abliterated model** / abliteration; never "stripped fork".
- **guardrail** (the control layer), **guard model** (the classifier inside it), **safeguard** (the
  model's own refusal behaviour). **serving provider**, never "provider" alone; producer, redistributor
  or maintainer, never "vendor".
- **model type** is the input and output pair, rows by output (generative, classification, embedding);
  input and output modality are qualifiers.
- **Research cut-off 12 October 2026** (style guide §2.4): the as-of date of the evidence, one for the
  whole report. Sources read earlier keep their access dates (landscape: 6 October 2026).
- **Identifiers** are defined once, in the owner table listed in `governing/ids.md`; short labels too.
  THR-4 (SCRUM-293) is not written: T1 to T21 are re-keyed when it is.

## Pending

- A refresh to a December cut-off may be wanted, to raise around 6 to 7 December 2026: re-pull the index
  (`process/scrum-286/development/pull_*.py`), re-read the volatile landscape sources, carry the numbers
  through, then move the cut-off for the whole report at once. Not to be started unasked.
- This repository is the report's knowledge base. Claude does not update the Google Doc and does not produce
  paste lists for it unasked (`process/report-draft-sync/` keeps the earlier ones). Dan's reviews run in
  parallel and never block the next item.

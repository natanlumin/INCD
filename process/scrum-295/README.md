# SCRUM-295 (THR-5): inventory controls and score their maturity, strategy

Item folder for SCRUM-295, THR-5 in the plan (epic SCRUM-266). Per the item convention this README is the strategy and
`scrum295.md` is the task; the HTML is built from the task only. Natan applies the rubric (1.0d), Dan defines
it and reviews (0.5d). Skeleton sections: 5.1 control inventory, 5.2 control maturity. Wave 4; blocked by
THR-4 (SCRUM-293, drafted 3 December 2026 as a tentative chapter); blocks THR-6, THR-7, THR-8 (Jira numbers to be confirmed).

## What the Jira asks

Catalogue what defenders actually have, artefact scanning, format hardening, signing and attestation,
sandboxed loading, provenance verification, guardrails, runtime monitoring, behavioural testing, and name
explicitly what does not exist yet. Dan defines the maturity rubric (evidence base, deployment reality,
tooling availability, false-positive burden, operational cost); Natan applies it across the inventory.

## Definition of done (acceptance criteria), state on 3 December

| Criterion | Where in `scrum295.md` | State |
|---|---|---|
| Catalogue across the eight named categories | Part 1.2: the eight, plus internals analysis and access and use limits; Tables 3 and 4 grouped by control category | met (8 of 8, plus 2) |
| Name explicitly what does not exist | Part 5, Table 5: ten missing controls, each with its threats, the source showing nothing provides it, and its gap kind | met |
| Rubric on evidence base, deployment reality, tooling availability, false-positive burden, operational cost | Part 2, Table 2: the five criteria, four levels each, fixed by published markers | proposed, with decisions R1 to R4 below applied; Dan to define or confirm |
| Control inventory table: control, maturity score, lifecycle stage, threats addressed, availability | Part 4, Table 4: thirty-five controls, one column each, plus model type and access | met |
| The "missing" column is a required output | Table 4, "Missing" column, filled for every row; Part 5 for controls that do not exist | met |
| Scoring reproducible by a third party from the rubric alone | Part 2.4 rules; Table 3 gives the marker behind every level; Part 6 scores K6 step by step; `check295.py` recomputes every total, band and availability | met |
| Blocked by THR-4 | THR-4 drafted 3 December as a tentative chapter (SCRUM-293): T1 to T21 unchanged; the emerging vectors E1 to E3 added to Table 4 (K4, K16, K22, K27, K28, K30, K34) and Table 5 (M3, M4); re-aligned 3 December to THR-4's revision: K29 adds T15 evasion, M5 names T15 and T16, no score changed | met, tentative |
| Dan reviews (0.5d) | subtask 5; the decisions for him are listed below | pending |

Completion check run 3 Dec (`python3 check295.py`): Table 3 and Table 4 agree on all 35 rows; every total,
band and availability follows the rubric; every CT id cited has a log row and every row is cited; no em or en
dashes; HTML rebuilt from the task.

## Decisions for Dan (R1 to R7), applied as proposed (3 December, Dan absent)

Applied in the task so that the inventory stands complete; each can be reversed by changing the rubric line
and re-running `check295.py` after rescoring the rows named.

| # | Decision | What changed | Rows affected |
|---|---|---|---|
| R1 | A control whose effect follows from its specification (hash, signature, a format that cannot hold code) scores EB 2, not 3: no evaluation has tested it | Table 2, EB levels 3 and 2; Part 2.1 | K5, K9, K10, K11, K14, K15, K25, each 1 lower |
| R2 | FB 0 means "no rate published", not "a high rate"; the level is kept and its meaning stated | Part 2.1, FB note | none |
| R3 | A false-positive rate published only by the control's producer or maintainer caps FB at 1, as such evidence caps EB at 1 | Table 2, FB levels 2 and 1 | K20 and K22, each 1 lower |
| R4 | Bands stay at 11 and 6, stated as three equal spans of five points | Part 2.2 | none |
| R5 | Glossary v1.4: deployment reality added to the control row; "emerging control" convention; new row control category | `governing/`, `process/scrum-281/glossary-changes-2026-12-03.md` | terms throughout |
| R6 | A tenth category, access and use limits, so that the framework's Q3.4 and Q4.4 have controls; K32 to K34, and K35 under guardrails | Parts 1.2, 3, 4; CT-08 to CT-14 | new rows; Part 5 reading on T18 and T20 |
| R7 | Each missing control is named a mitigation gap (would prevent or limit) or an assessment gap (would detect or measure) | Part 5, Table 5 | M1 to M10 |

## Notation and content bound to the earlier items

| In `scrum295.md` | Taken from | Used for |
|---|---|---|
| control; existing, emerging, missing; control category; gap, mitigation gap, assessment gap; safeguard, guardrail, guard model | SCRUM-281, sections 1.3 and 1.4, version 1.4 | the definition of a control; availability; categories; gap kinds; guardrails as controls, guard models as their components |
| producer; serving provider; in possession; by proxy | SCRUM-281, section 1.1 | the source wording; the access column |
| generative, classification, embedding; pickle checkpoint, safetensors, GGUF, ONNX | SCRUM-281, section 1.2 | the model type column, for the control × model-type matrix of 5.3 |
| Official, Research; established, emerging | SCRUM-281, sections 2.2 and 2.3 | the EB criterion |
| S1 to S4; Qn.k; en.k; section M | SCRUM-284, stage tables | the lifecycle stage column; K25's category; the access column |
| enforced, advisory, optional; C1 to C18; Table 4; Table 8 | supply-chain document, Part 3 and Part 6 | the DR criterion; the Hub's controls; missing controls M1, M10 |
| T1 to T8 | supply-chain document | threats addressed |
| E1 to E3 | SCRUM-293 | threats addressed by K4, K16, K22, K27, K28, K30, K34; missing controls M3, M4 |
| T9 to T21; TH-nn | SCRUM-288 | threats addressed; evidence for K26 to K31, K34 |
| P1 to P6; D1 to D5 | SCRUM-289 | properties a control rests on or tests |
| maturity grades; Table 9; Table 10; TL-nn | SCRUM-290 | the TA criterion, and its scale for tools not in Table 9; missing controls M2, M4, M5, M6 |
| new ids CT-01 to CT-14 | this item | guardrail and guard-model evaluations and evasions, gVisor, CaMeL; OWASP mitigations, vLLM and Hugging Face endpoint access, Presidio, MCP, Envoy, LangGraph |

## Decisions

1. **THR-4 is an outside input.** Drafted 3 December 2026 as a tentative chapter; it keeps T1 to T21 and adds
   E1 to E3. The "threats addressed" column cites T1 to T21 as published in the supply-chain document and
   SCRUM-288, and E1 to E3 as published in THR-4; no re-key was needed, here or in the ADV-2 table
   (SCRUM-294). Only that column depends on THR-4.
2. **The rubric is proposed, not defined.** The Jira gives the rubric to Dan. The task applies a full
   proposal, with R1 to R4, so that the inventory and its scores exist for review; the task labels it as
   proposed.
3. **Controls, not tools.** A control is counted once; its TA level takes the grade of its best tool from
   SCRUM-290, Table 9, so the inventory does not repeat the tool comparison. A tool not in Table 9 (Envoy,
   LangGraph, Presidio) is graded on SCRUM-290's scale from its release record.
4. **Internals analysis and access and use limits as the ninth and tenth categories**: the first as in
   SCRUM-290, so that T10 has rows; the second because the framework asks Q3.4 and Q4.4.
5. **Scoring dates and the cut-off**: markers are those in force on 3 December 2026, the research cut-off;
   they were read on 19 November 2026 (K1 to K31) and 3 December 2026 (K32 to K35), and re-read on
   3 December 2026 in the December refresh, as stated in the rubric's rules, the Table 4 caption and the source
   log. The refresh moved CT-06, CT-11, CT-13 and CT-14 and SCRUM-290's tool versions forward; new evaluations
   of scanners and guardrails do not lift K1, K2 or K20 above the EB cap of 2; no level, total, band or
   availability changed (`check295.py`).
6. **Hand-off to THR-6 (5.3, threat-to-control coverage):** Table 4's "threats addressed" and "model type"
   columns and Table 5 are its inputs; no coverage matrix is drawn here.
7. **Hand-off to 5.4 (deployment reality):** DR records the documented fact only; 5.4 reads across it.

## Files

- `scrum295.md`: the task. `scrum295.html`: its readable build (python-markdown, tables extension).
- `check295.py`: the completion check.
- `subtask_1.md` to `subtask_5.md`: the Jira subtasks.
- `README.md`: this strategy.

# Glossary changes, 2026-12-03 (style guide v1.3 → v1.4, §1)

Decisions behind them: the taxonomy freeze (SCRUM-280, section 2.2), user decision of 3 December 2026, changes 4 to 6; and the control inventory (SCRUM-295, THR-5) scores maturity on the five criteria its
Jira names and groups controls in categories. Every later section on controls (5.3 coverage, 5.4 deployment
reality, 5.5 trust tiers, 9.1 mitigation gaps) will use both. A term used outside one item is added here
first, per the glossary's own rule. User decision of 3 December 2026; pending Dan's agreement, since the
rubric is his to define.

| # | Change | Justification |
|---|---|---|
| 1 | §1.4 "control": deployment reality added to the maturity criteria | the THR-5 Jira names five criteria; the row and skeleton 5.2 named four. Deployment reality in the rubric records the documented default or requirement only; what survives production is skeleton 5.4 |
| 2 | §1.4 "control", avoid clause: "emerging" alone for a control; write "emerging control" | "emerging" is both an availability state of a control (this row) and a confidence label (§2.3); the inventory uses both on the same page |
| 3 | §1.4 new row: control category, ten named categories | the draft called them "families", which already names the three threat families and the four test families |
| 4 | §1.2 axis A: a model type is the pair, input and output; rows defined by output alone; new row model type, with Hugging Face's `model_type` (architecture) and the statistical generative/discriminative sense on its avoid list | "model type" meant three things: Hugging Face's architecture field, the statistical sense, and ours. The generative row carried input inside its definition while modality qualified the same row, so image-and-text input looked like a fourth type (freeze question 3) |
| 5 | §1.2: generative model redefined as open-ended output in text, image, audio or video; classification as a label, score or region from a fixed set; the three tables' columns made uniform (definition, anchor, avoid) | the old generative row said "free text", so image, audio and video generators had no row; with rows by output they belong to it by definition |
| 6 | §1.2: modality split into input modality, qualifying every row, and output modality, qualifying the generative row; GGUF row says "image or audio input" for the two-file case | one qualifier covered both sides; the superseded decision sheet (`process/land-1-dan-decision-sheet.md`) had already argued the split from Hugging Face's input-to-output task names |
| 7 | §1.3 the row "safeguard and guard" split into three rows: safeguard, guardrail, guard model. Guardrail is the canonical term for the control layer around the model; guard model for the classifier a guardrail may use; "guard" alone avoided. §1.4 control category: "guards" becomes "guardrails" | in security usage a guardrail is the layer and a guard is the classifier model inside it (Llama Guard, Prompt Guard); the glossary had given "guard" the layer's meaning, against that usage, and the Jira items and skeleton 6.4 say "guardrails". The safeguard stays apart: never "guardrail" for the model's own refusal. User decision of 3 December 2026 |
| 8 | Header: version 1.4, change note | bookkeeping |
| 9 | §1.x open-source model: the definition states that open-weight model means the same and is interchangeable in sources; open-source model is used throughout; "open-weight model" and "open model" added to the avoid column | one term for the report's title concept; settles README open decision 4 (Natan, 3 December 2026) |
| 10 | abliterated model confirmed as the only term; "stripped fork" retired from the ecosystems document, the master and the lay package | abliteration is the term the sources use (Natan, 3 December 2026) |
| 11 | new §2.4 Research cut-off: 12 October 2026, the as-of date of the report's evidence; later sources only for facts that predate it; a refresh moves the cut-off for the whole report | one anchor for the report, matching the index pulls and the report draft (Natan, 3 December 2026) |

Applied to `governing/report-style-guide-and-glossary.md` and to `scrum281.md` here. The INCD governing copy is the
only one maintained by this work; copies in other repositories are outside it.

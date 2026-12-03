# INCD report

Working repository for the INCD engagement: **"Securing Open-Source AI Models: Threat Landscape,
Assessment Methodology and Acceptance Criteria."**

This repository holds the report and the process around it. It is deliberately separate from the
LuminAI product code: the code lives in the `luminai` repository and its pull requests, and nothing
here belongs there.

## What is in here

| Folder | Holds | State |
|---|---|---|
| `skeleton/` | the INCD table of contents, v0.2 of 12 September 2026. The target structure; the oracle for where everything goes | reference, not ours to edit |
| `governing/` | the style guide: glossary, citation policy and source-quality bar, figure and table style, the English QA passes | agreed; to be posted to the shared workspace |
| `foundation/` | the theory. The six-tests foundation paper, its two earlier editions, the content-organization master, the open-weight ecosystems document, and `demonstration-terms.md`, the six-tests and doors vocabulary moved out of the glossary on 2026-10-07 | content agreed |
| `landscape/` | the sourced landscape research: platform comparison, producers, taxonomy evidence, source log | research read 2026-10-06, re-read 2026-12-03, at the cut-off 2026-12-03 |
| `landscape/serving-and-compiled-artefacts.md` | the layer between the file and the answer: inference servers, build toolchains, compiled engines, and the reader-facing passage explaining them | research read 2026-10-06, before the cut-off 2026-12-03 |
| `report-sections/` | text meant to enter the report, named by its skeleton number; filled at assembly. Its README says where each drafted subsection currently lives | empty; 3.1 and 3.2 drafted in `process/scrum-280/scrum280.md` |
| `process/` | Jira item drafts and decision sheets, one folder per item, named by Jira number: `scrum-281/` (style guide and glossary), `scrum-280/` (platforms and taxonomy), `scrum-284/` (lifecycle assessment framework), `scrum-286/` (ecosystem quantification), `huggingface/` (4.2 supply-chain threats), `scrum-288/` (THR-3), `scrum-289/` (ASM-2), `scrum-290/` (ASM-3), `scrum-293/` (THR-4), `scrum-294/` (ADV-2), `scrum-295/` (THR-5); each with its subtask texts and its deliverable or working file; `scrum-280/development/` holds that item's superseded working files | see the map below |
| `lay-package/` | the customer-facing explainer, cards, map, concept notes and writing brief | done |

## Map to the skeleton

Where the material answers a section of the report, and where it does not yet.

| Skeleton section | Covered by | State |
|---|---|---|
| 2.1 Scope and definitions | `foundation/open-weight-ecosystems.md`, `governing/` glossary | have |
| 2.4 Evidence standards and research cut-off | `governing/` citation policy; cut-off 2026-12-03 (style guide §2.4) | have |
| 3.1 Repositories and hosting platforms | `process/scrum-280/scrum280.md` section 1 (Tables 1 to 3), `landscape/` | drafted |
| 3.2 Model types, tasks and artefact formats | `process/scrum-280/scrum280.md` section 2: Table 4 (rows and columns), Table 6 (evidence per cell), Table 7 (model types by input and output) | rows fixed by glossary v1.4; cell values pending Dan (freeze questions 1 and 2) |
| 3.3 Release trends and ecosystem growth | `process/scrum-286/scrum286.md` section 1 | drafted; pending Lior and Dan |
| 3.4 Licensing and provenance in practice | `process/scrum-286/scrum286.md` sections 1a and 2 | drafted; pending Lior and Dan |
| 3.5 Ecosystem outlook | `process/scrum-286/scrum286.md` section 3 | drafted; pending Lior and Dan |
| 4.2 Supply-chain and artefact-level threats | `process/huggingface/hub-supply-chain-threats.md`, T1 to T8 | drafted; pending Dan and Lior |
| 4.3 Model-integrity threats | `process/scrum-288/scrum288.md` (SCRUM-288, THR-3), Part 2, T9 to T14 | drafted, pending Dan's review |
| 4.4 Inference-time and runtime threats | `process/scrum-288/scrum288.md` Part 3, T15 to T21, and its boundary part; `landscape/serving-and-compiled-artefacts.md` for the serving layer | drafted, pending Dan's review |
| 4.5 Threat x model-type matrix; 4.7 Emerging and forecast threats | `process/scrum-293/scrum293.md` (SCRUM-293, THR-4), Parts 2 to 5 | drafted 3 Dec as a tentative chapter; scale and cells proposed for Dan |
| 5.1 Control inventory; 5.2 Control maturity | `process/scrum-295/scrum295.md` (SCRUM-295, THR-5) | drafted; rubric decisions R1 to R7 pending Dan |
| 5.3 Threat-to-control coverage | the model-type column of `scrum-295` Table 4, crossed with SCRUM-293 Table 2 | inputs drafted; not yet written |
| 6.1 Lifecycle assessment framework | `process/scrum-284/scrum284.md` (subsection, figure, summary tables, source log) with `stage-tables.md` (full stage tables, method-to-stage mapping) | drafted |
| 6.2 Publicly attestable properties | `process/scrum-289/scrum289.md` (SCRUM-289, ASM-2), Part 2, with `landscape/` controls and metadata columns | drafted, pending Dan's review |
| 6.3 Properties discoverable only by testing | `process/scrum-289/scrum289.md` Parts 3 to 5 | drafted, pending Dan's review |
| 6.4 Assessment tooling | `process/scrum-290/scrum290.md` (SCRUM-290, ASM-3) | drafted, pending Dan's review |
| 7.x Testing and acceptance | `foundation/` six-tests papers | have, unmapped to 7.x |
| Appendix A Threat disposition table | `process/scrum-294/` (SCRUM-294, ADV-2), T1 to T21 and E1 to E3 | drafted, 24 of 24 classified; Dan to settle T4, T9, T20 and sign |
| Appendix D Glossary | `governing/`, version 1.4 | have; v1.4 pending Dan's agreement |
| Appendix E Bibliography and source log | `landscape/` source log, about 120 entries | have, needs merging into one log |

## Rules this work runs under

- **Small to big.** The per-test papers are the source; the master and the foundation follow them.
  Never edit a paper to fit the master. Every change to a document carries its own justification.
- **Sources.** Every factual claim resolves to a dated source of a declared class. A claim with no
  source is marked *not established* and is never inferred from a neighbouring case.
- **Research cut-off 3 December 2026** (style guide §2.4): the as-of date of the report's evidence. A source
  read later is admitted only for a fact that predates it; a refresh moves the cut-off for the whole report at once.
- **Theory text carries no results, no numbers and no file references.** Results are quoted only from
  the latest runs, and only in technical sections.
- **Door 1 is indicated, never measured, by the six tests.**
- **Identifiers are defined once.** `governing/ids.md` names the owner table of every identifier set (S, Qn.k,
  en.k, F, T, C, P, D, K, M, source ids) and every short label; other documents quote them and point there.
  `python3 governing/check_refs.py` must report 0 errors: every id resolves to its owner table, no threat
  number carries another threat's name, every cited source has a log row, and symbol tables name the right owner.
- **Report sections, not Jira numbers, outside the repo.** Drafts refer to each other by SCRUM number; text that
  goes to the report draft or the customer names the report section instead (`governing/ids.md`), checked by
  `python3 governing/check_public.py`. Each chapter is converted once, when it is assembled.
- **Terms are checked, not remembered.** `python3 governing/check_terms.py` must report 0 candidate hits before
  report text is committed. Research files under `landscape/` keep their dated wording and are not checked.

## Open decisions

1. **The taxonomy freeze.** Four questions in `process/scrum-280/scrum280.md` section 2.2 (the decision
   sheet `process/land-1-dan-decision-sheet.md` v3 is superseded by it). Questions 3 and 4 settled on
   3 December 2026 by glossary v1.4: a model type is the pair, input and output, rows by output, so the rows
   are generative, classification and embedding, and input and output modality are qualifiers; the
   input-output pairs are listed in Table 7. Questions 1 and 2, the C and P rule and the pickle marker,
   change cell values only and remain for Dan. Blocks section 3.2 (cell values); 4.5 and 5.3 need only the
   rows.
2. **Four claims in the ecosystems document.** Settled 3 December 2026: the document is corrected
   against the sourced research of `landscape/` (read 2026-10-06), not frozen. ModelScope now hosts
   re-uploads with no documented mirroring; GitHub Models is marked retired on 30 July 2026; Kaggle's
   metadata is stated without file hashes; the producers table is refreshed (Cohere and Mistral split,
   Gemma 4 under Apache 2.0, NVIDIA's two licences, Qwen's own endpoint); the Hub's and NGC's controls,
   the renamed gardens and the bibliography's fetch record are brought up to date, and the document
   passes `check_terms.py`.
3. **Duplication.** Settled 3 December 2026: the ecosystems document is the canonical account; the
   foundation's section 2 keeps its framing (possession and proxy) and a summary of the parts, citing the
   ecosystems document by title. Every line removed from the foundation was checked to exist in the
   ecosystems document. The four claims of decision 2 lived in the ecosystems document only and are corrected there.
4. **One vocabulary, two words.** Settled 3 December 2026: *open-source model* is the report's term, defined
   as a model whose file is publicly downloadable; the glossary states that *open-weight model* means the
   same and is interchangeable in sources. The ecosystems document is retitled *Open-source model
   ecosystems* (file name unchanged). `check_terms.py` flags "open-weight model" and "open model".
5. **INCD's own scope question** - whether classification and embedding models are in scope - decides
   which taxonomy rows survive, and therefore 3.5.

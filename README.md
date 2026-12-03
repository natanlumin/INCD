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
| `landscape/` | the sourced landscape research: platform comparison, producers, taxonomy evidence, source log | research complete at cut-off 2026-10-06 |
| `landscape/serving-and-compiled-artefacts.md` | the layer between the file and the answer: inference servers, build toolchains, compiled engines, and the reader-facing passage explaining them | research complete at cut-off 2026-10-06 |
| `report-sections/` | text meant to enter the report, named by its skeleton number; filled at assembly. Its README says where each drafted subsection currently lives | empty; 3.1 and 3.2 drafted in `process/scrum-280/scrum280.md` |
| `process/` | Jira item drafts and decision sheets, one folder per item: `scrum-281/` (style guide), `scrum-280/` (platforms and taxonomy), `scrum-284/` (lifecycle assessment framework), `scrum-286/` (ecosystem quantification) `scrum-288/` (THR-3, model-integrity and inference-time threats; drafted, pending Dan's review) and `scrum-289/` (ASM-2, attestable versus testable properties; drafted, pending Dan's review), each with its subtask texts and its deliverable or working file; `scrum-280/development/` holds that item's superseded working files | SCRUM-281 and SCRUM-280 drafted; SCRUM-284 in progress; decision sheet needs v4 |
| `lay-package/` | the customer-facing explainer, cards, map, concept notes and writing brief | done |

## Map to the skeleton

Where the material answers a section of the report, and where it does not yet.

| Skeleton section | Covered by | State |
|---|---|---|
| 2.1 Scope and definitions | `foundation/open-weight-ecosystems.md`, `governing/` glossary | have |
| 2.4 Evidence standards and research cut-off | `governing/` citation policy; cut-off 2026-10-06 | have |
| 3.1 Repositories and hosting platforms | `process/scrum-280/scrum280.md` section 1 (Tables 1 to 3), `landscape/` | drafted |
| 3.2 Model types, tasks and artefact formats | `process/scrum-280/scrum280.md` section 2 (Table 4 with rule and evidence per cell) | drafted; awaiting the freeze |
| 3.3 Release trends and ecosystem growth | `process/scrum-286/` (subtask 2) | planned |
| 3.4 Licensing and provenance in practice | `process/scrum-286/` (subtask 3) | planned |
| 3.5 Ecosystem outlook | `process/scrum-286/` (subtask 4) | planned |
| 4.2 Supply-chain and artefact-level threats | `process/huggingface/hub-supply-chain-threats.md`, T1 to T8 | drafted, pending review |
| 4.3 Model-integrity threats | `process/scrum-288/scrum288.md` (SCRUM-288, THR-3), Part 2, T9 to T14 | drafted, pending Dan's review |
| 4.4 Inference-time and runtime threats | `process/scrum-288/scrum288.md` Part 3, T15 to T21, and its boundary part; `landscape/serving-and-compiled-artefacts.md` for the serving layer | drafted, pending Dan's review |
| 4.5 Threat x model-type matrix | the frozen taxonomy supplies both axes | blocked on the freeze |
| 5.3 Threat-to-control coverage | inherits the model-type axis from 4.5 | blocked |
| 6.1 Lifecycle assessment framework | `process/scrum-284/scrum284.md` (subsection, figure, summary tables, source log) with `stage-tables.md` (full stage tables, method-to-stage mapping) | drafted |
| 6.2 Publicly attestable properties | `process/scrum-289/scrum289.md` (SCRUM-289, ASM-2), Part 2, with `landscape/` controls and metadata columns | drafted, pending Dan's review |
| 6.3 Properties discoverable only by testing | `process/scrum-289/scrum289.md` Parts 3 to 5 | drafted, pending Dan's review |
| 7.x Testing and acceptance | `foundation/` six-tests papers | have, unmapped to 7.x |
| Appendix D Glossary | `governing/` | have |
| Appendix E Bibliography and source log | `landscape/` source log, about 120 entries | have, needs merging into one log |

## Rules this work runs under

- **Small to big.** The per-test papers are the source; the master and the foundation follow them.
  Never edit a paper to fit the master. Every change to a document carries its own justification.
- **Sources.** Every factual claim resolves to a dated source of a declared class. A claim with no
  source is marked *not established* and is never inferred from a neighbouring case.
- **Research cut-off 2026-10-06.** Sources after it are admitted only by an explicit addendum.
- **Theory text carries no results, no numbers and no file references.** Results are quoted only from
  the latest runs, and only in technical sections.
- **Door 1 is indicated, never measured, by the six tests.**

## Open decisions

1. **The taxonomy freeze.** Four questions in `process/scrum-280/scrum280.md` section 2.2 (the decision
   sheet `process/land-1-dan-decision-sheet.md` v3 is superseded by it). Questions 3 and 4 settled on
   3 December 2026 by glossary v1.4: a model type is the pair, input and output, rows by output, so the rows
   are generative, classification and embedding, and input and output modality are qualifiers; the
   input-output pairs are listed in Table 7. Questions 1 and 2, the C and P rule and the pickle marker,
   change cell values only and remain for Dan. Blocks section 3.2 (cell values); 4.5 and 5.3 need only the
   rows.
2. **Four claims in the ecosystems document** are contradicted by the sourced research: ModelScope
   described as a mirror, GitHub Models listed as live when it was retired on 30 July 2026, Kaggle
   credited with file hashes, and the producers table behind on Cohere and Gemma. Either the document
   is corrected or it stays frozen and `landscape/` carries the corrections.
3. **Duplication.** The foundation's section 2 and the ecosystems document are word for word the same,
   about 2,100 words, both tables included. Either the foundation keeps section 2 to stand alone as a
   paper and one of the two is declared canonical so edits flow one way, or the two example tables
   come out of the foundation, since those are the parts that go stale.
4. **One vocabulary, two words.** The ecosystems document says *open-weight model*; the style guide
   says *open-source model*. This may be deliberate rather than drift: the report INCD commissioned is
   titled "Securing Open-Source AI Models", while *open-weight* is the more precise term for a file
   whose parameters are public but whose licence, data and code may not be. The fix is probably to
   define both and state the relationship once, not to pick one.
5. **Five terms are missing from the governing glossary**: in possession, by proxy, producer,
   repository and redistributor. They are defined in the ecosystems document and used throughout the
   landscape material, but the style guide is the document that is supposed to fix vocabulary once.
6. **INCD's own scope question** - whether classification and embedding models are in scope - decides
   which taxonomy rows survive, and therefore 3.5.

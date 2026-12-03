# Identifiers and short labels: where each is defined

Governing index, next to the style guide and glossary. Every identifier set and every short label used in
the report is defined in exactly one place, its owner, and is quoted, never redefined, everywhere else. A
document that uses an identifier from outside itself lists it in its own "Symbols from outside this
document" table and points here or to the owner. A new set is added to this index before any chapter uses it. `check_refs.py`, beside this file, reads the
owner tables listed below; a new set needs a line there too.

## Internal items and their report sections

Working drafts refer to each other by Jira number, a stable key while the table of contents moves. Text that
goes to the report draft or the customer refers to the report section by number and name instead, never to a
SCRUM number or a file. This table is the only mapping; when the table of contents changes, only it changes.

| Internal item | Report section |
|---|---|
| SCRUM-281, glossary | Appendix D, Glossary |
| SCRUM-281, citation policy, confidence labels, cut-off | 2.4 Evidence standards and research cut-off |
| SCRUM-294 | 2.3 Threat classification and decision cycle; Appendix A, Threat disposition table |
| SCRUM-280 | 3.1 Repositories and hosting platforms; 3.2 Model types, tasks and artefact formats |
| SCRUM-286 | 3.3 Release trends and ecosystem growth; 3.4 Licensing and provenance in practice; 3.5 Ecosystem outlook |
| supply-chain document | 4.2 Supply-chain and artefact-level threats |
| SCRUM-288 | 4.3 Model-integrity threats (T9 to T14); 4.4 Inference-time and runtime threats (T15 to T21) |
| SCRUM-293 | 4.5 Threat × model-type matrix; 4.7 Emerging and forecast threats |
| SCRUM-295 | 5.1 Control inventory; 5.2 Control maturity |
| SCRUM-284 | 6.1 Lifecycle assessment framework |
| SCRUM-289 | 6.2 Publicly attestable properties; 6.3 Properties discoverable only by testing |
| SCRUM-290 | 6.4 Assessment tooling |
| every source log | Appendix E, Bibliography and source log |

Glossary tags such as "(SCRUM-281)" after a term are dropped, not converted: Appendix D defines every term.

## Identifier sets

| Set | What it names | Owner document | Where in it | Report section |
|---|---|---|---|---|
| S1 to S4 | lifecycle stages: selection, adjustment, deployment, runtime detection | SCRUM-284, stage tables (`process/scrum-284/stage-tables.md`) | sections S1 to S4 | 6.1 |
| Qn.k (Q1.1 to Q4.4) | lifecycle assessment questions, stage n, question k | SCRUM-284, stage tables | "The ... questions" under each stage | 6.1 |
| en.k (e1.1 to e4.n) | evidence items, stage n, item k, each with its evidence kind | SCRUM-284, stage tables | "En: the evidence that exists at ..." under each stage | 6.1 |
| F1 to F4 | test families: static, dynamic, behavioural, provenance | SCRUM-284, stage tables | section M, "Family to stage" | 7.1 |
| section M | methods to stages (family and tooling kind) | SCRUM-284, stage tables | section M | 6.5 |
| T1 to T8 | supply-chain and artefact-level threats | supply-chain document (`process/huggingface/hub-supply-chain-threats.md`) | Part 5, Table 6, with short labels | 4.2 |
| C1 to C18 | controls the Hugging Face Hub applies or offers | supply-chain document | Part 3, Table 3 | 4.2, 5.1 |
| T9 to T21 | model-integrity and inference-time threats | SCRUM-288 (`process/scrum-288/scrum288.md`) | Part 5, Table 3 | 4.3, 4.4 |
| P1 to P6 | attestable properties | SCRUM-289 (`process/scrum-289/scrum289.md`) | Part 2; Part 4, Table 3 | 6.2 |
| D1 to D5 | properties discoverable only by testing | SCRUM-289 | Part 3; Part 4, Table 3 | 6.3 |
| K1 to K35 | controls in the inventory | SCRUM-295 (`process/scrum-295/scrum295.md`) | Part 4, Table 4 (evidence in Table 3) | 5.1, 5.2 |
| E1 to E3 | emerging vectors: agentic supply chain, MCP and tool ecosystems, derivative contamination at scale | SCRUM-293 (`process/scrum-293/scrum293.md`) | Part 5, Tables 5 and 6 | 4.7 |
| est, emg, ne, na | applicability values of the threat matrix | SCRUM-293 | Part 1 | 4.5 |
| M1 to M10 | missing controls | SCRUM-295 | Part 5, Table 5 | 5.1, 9.1, 9.2 |
| Table 9 tools; maturity grades | assessment tools and their grades | SCRUM-290 (`process/scrum-290/scrum290.md`) | Table 9, Table 10 | 6.4 |
| source ids (EM-, HF-, SC-, SV-, TX-, LC-, KG-, MS-, GH-, CG-, PR-, TH-, TL-, CT-, EC-, LD-, SG-, RV- and others) | dated sources | the document that first cites the source | that document's source log; the report's Appendix E merges them | Appendix E |

## Short labels

A short label stands for its full name in tables and running text once the full name has been given. Labels
are lower case in running text and capitalised only at the start of a table cell or sentence.

| Id | Full name (owner) | Short label |
|---|---|---|
| T1 | name confusion and typosquatting | name confusion |
| T2 | account and name takeover | account takeover |
| T3 | malicious serialisation | malicious serialisation |
| T4 | format and parser exploits | parser exploits |
| T5 | code and templates shipped with the model | code and templates |
| T6 | malicious adapters | malicious adapters |
| T7 | revision drift | revision drift |
| T8 | software installed or executed during loading | software run during loading |

T9 to T21 have names short enough to be used in full; they have no separate short label. The T1 to T8
short labels are those of the report draft's Table 4.2 (orchestration complexity) and are defined in the
supply-chain document's Table 6.

## Reserved letters

D always means a SCRUM-289 property discoverable only by testing. Working-file decisions are numbered with R
(SCRUM-295's README: R1 to R7, the rubric decisions for Dan), never with D.

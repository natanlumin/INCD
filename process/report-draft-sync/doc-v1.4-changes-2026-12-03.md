# Report draft (Google Doc, TOC v0.2): changes to align with glossary v1.4

Paste list for the shared draft "Open-Source AI Models Report". Each item: section, find, replace. Source of
each change: governing glossary v1.4, style guide §2.4, `governing/ids.md`. Prepared 3 December 2026.

B14, B15 and B18 were open choices; settled 3 December 2026 as recommended (Natan: "fix what you can"). All items
below are therefore to be applied as written.

## A. Appendix D glossary (do first; the chapters follow it)

| # | Row | Replace the row's meaning with |
|---|---|---|
| A1 | Open-source model | A model whose file is publicly downloadable, whatever its licence. Open-weight model means the same and is interchangeable with it in sources and producers' pages; this report uses open-source model throughout |
| A2 | Redistributor | ...: cloud model gardens, package registries, packaged inference microservices, **serving providers** |
| A3 | By proxy | The organisation holds an API key to a **serving provider's** copy and never touches the file or the software that serves it |
| A4 | Model type | The pair, input and output, that says what a model does. Three rows, by output: generative, classification, embedding; input and output modality are qualifiers, not types |
| A5 | Safeguard and guard | **Delete this row and add three:** |
| | Safeguard | The model's own refusal behaviour, trained in by its publisher, inside the file. Abliteration removes it; fine-tuning, quantisation or merging can weaken it; it travels with the file |
| | Guardrail | A control layer placed around the model, in front of it or behind it, that checks inputs or outputs against a policy and blocks, rewrites or flags them. It may combine rules, allow-lists and guard models; it is set in the deployment's configuration and stays in place whatever happens to the file |
| | Guard model | A classification model used inside a guardrail to judge whether an input or an output is unsafe; a model in its own right, with its own false positives and its own evasions |
| A6 | Control | A protection a defender applies against a threat: existing, emerging or missing, and scored for maturity on evidence base, deployment reality, tooling availability, false-positive burden and operational cost |
| A7 | (new) Serving provider | The platform or redistributor that runs the copy of a model a key opens and returns its outputs to the organisation; it answers for the endpoint, which model and version it serves, how it is configured, who reaches it, never for the model itself |
| A8 | (new) Control category | A group of controls named by what they act on: artefact scanning, format hardening, signing and attestation, sandboxed loading, provenance verification, guardrails, runtime monitoring, behavioural testing, internals analysis, access and use limits |
| A9 | (new) Research cut-off | 12 October 2026: the as-of date of the report's evidence (2.4) |

## B. Chapters

| # | Section | Find | Replace |
|---|---|---|---|
| B1 | 2.1 | whatever its licence. A public file | whatever its licence. Many sources and producers say open-weight model for the same thing; the two are interchangeable, and this report uses open-source model throughout. A public file |
| B2 | 2.1 | holds an API key to a provider's copy | holds an API key to a serving provider's copy |
| B3 | 2.1 | with modality as a qualifier rather than a type | with input and output modality as qualifiers rather than types |
| B4 | 2.1 | Artifact formats are how | Artefact formats are how |
| B5 | 2.4 | The research cut-off is 12 October 2026, the date of the repository index pulls. | The research cut-off is 12 October 2026, the date of the repository index pulls. It is the as-of date of the report's evidence, not the date of writing: every statement of what is current holds on that date, and each source keeps its own access date, on or before it. |
| B6 | 3.1 | An open model is not bought from one vendor. | An open-source model is not bought from one supplier. |
| B7 | 3.1, Figure 3.1 | hosted providers (in the redistributor box); Hosted providers serve the model behind an API | serving providers; Serving providers serve the model behind an API |
| B8 | 3.1, Figure 3.1 | self-hosted, vendor-packaged, local or edge | self-hosted, redistributor-packaged, local or edge |
| B9 | 3.1, Figure 3.1 | Holds an API key to a provider's copy | Holds an API key to a serving provider's copy |
| B10 | 3.1 | and hosted inference providers that serve the model behind a pay-per-token API | and serving providers that run the model behind a pay-per-token API |
| B11 | 3.1 | The hosted providers examined do not say | The serving providers examined do not say |
| B12 | 3.2 | Modality qualifies a row and precision qualifies a column, so an image-and-text model | Input and output modality qualify a row and precision qualifies a column, so a model with image input |
| B13 | 3.2 | and a multimodal GGUF is two files | and a GGUF model with image or audio input is two files |
| B14 | 4.2, Table 4.1 | add a column "Short label" after "Threat" | T1 Name confusion; T2 Account takeover; T3 Malicious serialisation; T4 Parser exploits; T5 Code and templates; T6 Malicious adapters; T7 Revision drift; T8 Software run during loading. Caption: "...; short labels as used in Table 4.2 and later chapters" |
| B15 | 4.2, Table 4.1 and Figure 4.1, T8 | Software run during loading (as the full name) | Software installed or executed during loading (full name; the short label stays "Software run during loading") |
| B16 | 5.1, Table 5.1, Optional row | provider pinning | serving provider pinning |
| B17 | 5.1, last bullet | pin the provider and have it declare | pin the serving provider and have it declare |
| B18 | 5.2 placeholder | evidence base, tooling availability, operational cost and false-positive burden | evidence base, deployment reality, tooling availability, false-positive burden and operational cost |
| B19 | 6.1 | retrieval, tools, guards and serving settings | retrieval, tools, guardrails and serving settings |
| B20 | 6.1, key finding | a change the provider did not announce | a change the serving provider did not announce |
| B21 | 8 placeholder | model publishers, platforms, tooling vendors and enterprise adopters | producers, platforms, security-tool makers and enterprise adopters |

## C. Checked and left as they are

Abliterated model and "abliterated" throughout; the three confidence labels; the gap row (mitigation,
assessment and criteria gaps); lifecycle stages; test families; T1 to T8 names in Table 4.2; "derivative
publishers"; the 12 October dates of the index pulls.

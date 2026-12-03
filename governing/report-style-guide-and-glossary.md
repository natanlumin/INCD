# Style guide, glossary and citation policy for the open-source AI model security report

Version 1.4, 3 December 2026, pending Dan's agreement. Changes from 1.3: axis A redefined as input and output, rows by output, modality split into input modality and output modality, new row model type (§1.2); the control row adds deployment reality as a maturity criterion and the "emerging control" convention; new row, control category (§1.4); the safeguard and guard row split into safeguard, guardrail and guard model (§1.3). Changes from 1.2 to 1.3: two glossary rows added, serving provider (§1, where models live and move) and outputs and internals (§1, what is assessed); the by-proxy row now names the serving provider.

## 1. Terminology glossary (agreed once, used everywhere)

Rules: one canonical term per concept; the canonical term is used in all prose; the technical anchor
may appear once per section as a tag in parentheses; "avoid" words are not used in customer-facing or
executive text and may appear in technical appendices only when the anchor is being defined. A term
not in this glossary is not introduced by any chapter on its own; it is added here first.

Four areas, in the order a reader meets them: where models live and move; the segmentation; what is
in hand; the assessment vocabulary. The vocabulary of the demonstration set (the techniques executed
for this report) is not part of this glossary; it is kept beside its evidence in
`foundation/demonstration-terms.md` and appears in the report only in the demonstration-evidence
appendix and the platform-alignment chapter.

### 1.1 Where models live and move (platforms and distribution)

| Canonical term | Definition | Technical anchor | Avoid |
|---|---|---|---|
| producer | the organisation that trains a model and first publishes its file | model publisher, lab | "vendor" for a producer whose file is free to download |
| model repository | a public platform that hosts model files and their metadata for download; the platforms call it a hub | Hugging Face Hub, Kaggle Models, ModelScope | "marketplace"; calling ModelScope a mirror of Hugging Face: no mirroring process is documented and its re-uploads carry their own hashes |
| redistributor | a platform that re-hosts or repackages a model published elsewhere for a particular way of running it. Kinds: cloud model gardens, curated catalogues deployable on that provider; package registries, which ship the model with its runtime; packaged inference microservices; hosted inference providers | Google Model Garden (Gemini Enterprise Agent Platform, formerly Vertex AI), Amazon Bedrock and SageMaker JumpStart, Microsoft Foundry (formerly Azure AI Foundry), NVIDIA NGC and NIM; Ollama library, GitHub releases; hosted API providers | treating a redistributor as the source of the file; the retired product names; "repository" for Ollama or GitHub releases |
| in possession | the organisation holds the model file and runs it on hardware and serving software it chooses and operates | self-hosted, downloaded weights | "open" for a model the organisation only calls |
| by proxy | the organisation holds an API key to a serving provider's copy of the model and never touches the file or the software that serves it | hosted inference endpoint, managed serving | "closed" for an open-source model served by a serving provider; assuming a test that needs the file can be run |
| serving provider | the platform or redistributor that runs the copy of a model a key opens and returns its outputs to the organisation; it answers for the endpoint, which model and version it serves, how it is configured, who reaches it, never for the model itself | hosted inference provider; a cloud model garden's endpoint; a producer's own API, which then holds both roles | "provider" alone; "producer" for the party that serves |
| distribution mechanism | how the file moves from publisher to operator: direct download, git-LFS clone, API pull, container image, package manager | `huggingface_hub`, git LFS, `ollama pull`, OCI image | implying one mechanism for all platforms |
| platform-side control | a protection the platform applies to hosted files before or at download: malware and pickle scanning, format conversion, signing, gating behind accepted terms, licence acceptance | Hugging Face pickle scanning and safetensors conversion; gated repositories; Kaggle moderation | assuming a control exists without a dated source; assuming a control blocks when it only flags |
| guaranteed metadata | fields the platform enforces or verifies, as opposed to fields the publisher fills in freely | model card YAML (`base_model`, `license`, `pipeline_tag`), file hashes, commit history | treating free-text model-card claims as guaranteed; treating a declared parent relation as verified |
| provenance | the recorded chain from a base model to the file in hand: base model, derivation kind, author, commit, hash | model tree, `base_model` relations, SHA-256 of each file | "provenance" for a licence statement alone |
| governance | who may publish, what is removed, how disputes and takedowns work on the platform | terms of service, content policy, DMCA process | "governance" for the operator's own policy (say "organisational practice") |
| inference server | the software that loads a model file and executes it, as a library inside an application or as a service with an API; chosen, operated and patched separately from the model | vLLM, SGLang, Text Generation Inference, the llama.cpp server, Ollama's server | "framework" (reserved for ATLAS, OWASP, NIST, ISO); listing it among artefact formats |
| received instead of a file | two things an organisation may receive in place of a weight file. A container image: a runnable bundle of the model with its inference server and serving code. A compiled engine: the model built for one hardware target, library version and host platform, not portable and unreadable by the tools that inspect weight files | OCI image, NIM container; TensorRT engine, ExecuTorch `.pte` | assessing the model without the software around it; listing either as a storage format; asserting that an engine's weights are protected or recoverable (not established) |

### 1.2 The single segmentation: model type × artefact format (the taxonomy)

Every later matrix (threat × model type, control × model type, test family × model type) keys off
this segmentation. Rows are what the model produces; columns are how its numbers are written to disk.
Input and output modality qualify a row and numeric precision qualifies a column. Adapters and quantised copies are
file kinds, defined in §1.3; an adapter changes which row applies. The row set and the cell values are frozen with Dan and published with the landscape item; the
terms below are fixed now.

**Axis A, model type.** A model type is the pair: what goes in, the input, and what comes out, the
output. The rows are defined by the output alone, because the output decides which threats and tests
apply: a jailbreak or an injection needs open-ended output, a label cannot carry harmful text, and a vector
carries nothing readable. The input qualifies every row; it decides the channel an attack arrives by and,
for some formats, the shape of the artefact. Base and instruct are two stages of the same model, not types.
The input-output pairs met on the platforms, each with the names it is known by and its row, are listed in
the model-type table of the landscape item.

| Canonical term | Definition | Technical anchor | Avoid |
|---|---|---|---|
| model type | the pair, input and output, that says what a model does; the report's axis A. Three rows, by output; input and output modality as qualifiers | Hugging Face task (`pipeline_tag`), named as input-to-output pairs: `image-text-to-text`, `text-to-image` | Hugging Face's `model_type` field, which names the architecture (`llama`, `bert`); the statistical sense of generative against discriminative; a row for each input-output pair |
| generative model | output: open-ended content, text, image, audio or video, with no fixed list of what it may produce | `text-generation`, `image-text-to-text`, `text-to-image`, `text-to-speech`, `text-to-video` | "LLM" for a model that does not produce text; "generative" in the statistical sense |
| classification model | output: one label, score or region from a fixed set; it cannot produce anything outside that set | `text-classification`, `image-classification`, `object-detection`, `text-ranking` | "generative" for a classifier whose label is a word |
| embedding model | output: a vector used to compare, search or cluster inputs; nothing readable comes out. Every model represents its input as numbers internally, but only here is that the product | `feature-extraction`, `sentence-similarity` | "generative"; "embedding model" for any model because it embeds internally |
| input modality | what a model takes in: text, image, audio, video, or more than one; qualifies every row | | "multimodal" as a row beside classification; "multimodal" without saying on which side |
| output modality | what a generative model gives out: text, image, audio or video; qualifies the generative row | | a separate row for each output modality |
| base model | input text, output its continuation. Not a fourth type but a stage: the model as it leaves pre-training, before any instruction tuning. Any type can be released at this stage; a base model follows no instructions and has no trained refusal | | "base" for an instruction-tuned release; reading base against instruct from card metadata alone |
| instruct / chat model | input an instruction or a conversation, output an answer or a refusal. The same stage distinction, after further training to follow instructions and, usually, to refuse some. In practice almost always a generative model; it is the variant that carries the publisher's safeguard | | "aligned" as a guarantee |

**Axis B, artefact format** (how the numbers are stored):

| Canonical term | Definition | Technical anchor | Avoid |
|---|---|---|---|
| pickle checkpoint | a file serialised with Python's pickle; loading it can execute arbitrary code, so the format itself is a threat surface. The extension is a convention; the content decides | `.bin`, `.pt`, `.pth`, `.ckpt`; specification: the Python Software Foundation's pickle module, with PyTorch for the checkpoint convention | loading one from an unverified source; "legacy" without saying it still exists; a control keyed on the extension |
| safetensors | a format that stores tensors only, with no executable content; loading cannot run code | `.safetensors`; specification: Hugging Face | treating it as a guarantee about behaviour (it guarantees only the container) |
| GGUF | a single-file format for quantised models used by llama.cpp-family runtimes, with metadata inside the file; a model with image or audio input is two files, the model and a projector | `.gguf` (successor of GGML), `mmproj`; specification: ggml-org, the llama.cpp project | "GGML" for current files; scanning or hashing half of a two-file artefact as the whole |
| ONNX | a graph-based interchange format for running models outside their training framework; a graph can name a custom operator whose implementation is a native library the runtime loads | `.onnx`; specification: the ONNX project (Linux Foundation), with ONNX Runtime for what loading does | assuming the ONNX export behaves identically to the source; assuming the format cannot name code |

Container images and compiled engines are things an organisation receives in place of a weight file,
not ways of storing parameters; they are defined in §1.1 and treated as distribution.

### 1.3 Artefacts and derivatives (what is in hand)

**The file.**

| Canonical term | Definition | Technical anchor | Avoid |
|---|---|---|---|
| model file, the file | the downloaded artefact; all knowledge and behaviour are its numbers | weights, checkpoint | "weights" as the subject of a sentence |
| open-source model | a model whose file is publicly downloadable, whatever its licence. *Open-weight model* means the same and is interchangeable with it in sources and producers' pages; this report uses open-source model throughout | open-weights model, open-weight model | "open source" for a hosted API; "open-weight model" or "open model" in report text |

**Derivatives.** A derivative model is any file produced from another model file. Four kinds, and the
adapter that produces one of them; each is a different model from its parent and gets its own
assessment. Never carry a parent's result to a derivative.

| Canonical term | Definition | Technical anchor | Avoid |
|---|---|---|---|
| quantised model | the same model stored with less precise numbers; behaviour close to the parent's, not identical, and the safeguard can shift | INT8, FP8, 4-bit, GGUF quantisation levels | "the same model" as its parent |
| fine-tuned model | a model changed by further training on new examples; its safeguard may differ from the parent's in either direction | fine-tuning, SFT, RLHF, DPO | assuming the parent's assessment covers it |
| adapter | a small file loaded together with a model that changes what it does; not runnable alone; the model-plus-adapter pair is what is assessed, and its type may differ from the parent's | LoRA, QLoRA, PEFT adapter | assessing an adapter without its base; carrying a parent's result to the pair |
| merged model | a model made by combining the numbers of two or more model files; no parent's safeguard is assumed to survive | weight averaging, SLERP, TIES | "merge" without saying which parents |
| abliterated model | a copy from which the refusal behaviour was located and removed, then published, often as "uncensored" | abliteration, refusal-direction ablation | calling it a jailbreak (it needs no prompt); "uncensored" without quotation marks |

**Inside and around the file.**

| Canonical term | Definition | Technical anchor | Avoid |
|---|---|---|---|
| safeguard | the model's own refusal behaviour, trained in by its publisher, inside the file. Abliteration removes it; fine-tuning, quantisation or merging can weaken it; it travels with the file | safety alignment, refusal behaviour | "guardrail" or "guard" for the model's own refusal; "safeguard" for a control outside the file |
| guardrail | a control layer placed around the model, in front of it or behind it, that checks inputs or outputs against a policy and blocks, rewrites or flags them. It may combine rules, allow-lists and guard models; it is set in the deployment's configuration and stays in place whatever happens to the file | input and output filter; NeMo Guardrails, LlamaFirewall | "guardrail" for the model's own refusal; "guard" alone for the layer, which a security reader takes to mean a guard model |
| guard model | a classification model used inside a guardrail to judge whether an input or an output is unsafe; a model in its own right, with its own false positives and its own evasions | Llama Guard, Prompt Guard | "guard model" for the whole guardrail; calling it a safeguard |

### 1.4 Assessment vocabulary (the report's own words)

The terms the threat, control, assessment and acceptance chapters are written in, as the skeleton
names them, one row per thing the report talks about, with its qualifiers inside the row. Rules about
evidence are in §2.

| Canonical term | Definition | Avoid |
|---|---|---|
| threat | an attack vector against an open-source model, its artefact or its serving. Each threat is placed in one of three families (supply-chain and artefact-level; model-integrity; inference-time and runtime), marked as acting at model level or system level, and rated for orchestration complexity: the access, skill, cost and detectability it needs | "risk" or "vulnerability" for a threat; a threat without its family and level; treating all threats as equal |
| control | a protection a defender applies against a threat: existing, emerging or missing, and scored for maturity on evidence base, deployment reality, tooling availability, false-positive burden and operational cost | assuming a control exists in production because it exists in a paper; "mature" without the rubric; "emerging" alone for a control where the confidence label could be read: write "emerging control" |
| control category | a group of controls named by what they act on: artefact scanning, format hardening, signing and attestation, sandboxed loading, provenance verification, guardrails, runtime monitoring, behavioural testing, internals analysis, access and use limits | "family" for a control group (reserved for threat family and test family) |
| trust tier | the protection level a deployment requires, set by the trust placed in the system; criteria are stated per tier | tiers without the criteria that go with them |
| lifecycle stage | selection, adjustment, deployment, runtime: the four points at which a question about a model is answered | "deployment" for the whole lifecycle |
| attestable and testable properties | attestable: established from what publisher and platform expose, origin, training data, model card, bill of materials, signing. Testable: a behavioural property no metadata reveals, hidden triggers, latent contamination, the safeguard's behaviour | treating a model-card claim as attested; assuming metadata covers behaviour |
| outputs and internals | the two things a testable property can be measured on. Outputs: what the model returns on inputs, measured black-box through a file or a key. Internals: the weights and activations inside the model, measured white-box, which needs the file | "white-box" for a test that only reads outputs through a local file |
| test family | static, dynamic, behavioural, provenance: each stated with what it detects, what it cannot, and the access it needs, black-box (input and output only) or white-box (the file or its internals) | "scanner" for a family; a white-box result for a model held only by proxy |
| acceptance criterion | what a model must pass before it is selected, adjusted, deployed or left running, per test family and trust tier, stated so it can be contracted against | a criterion that cannot be met with available tooling, which is a gap |
| gap | a threat with no adequate control, no reliable detection, or a criterion that cannot be met: mitigation, assessment and criteria gaps | "gap" without saying which kind |
| demonstration set | the techniques executed for this report, with an explicit statement of what they do and do not demonstrate; its vocabulary lives beside its evidence | citing a demonstration result as a landscape fact; its vocabulary in the body of the report |

---

## 2. Citation policy and source-quality bar

### 2.1 Minimum standard

Every factual claim rests on a dated source of a kind in Table 2.1. A property no such source states
is written "not established" and is never inferred from a neighbouring case; a judgement without a
source is the authors' own and carries the forecast label. Every source is recorded in one dated log,
with the sections that cite it.

### 2.2 Source classes

**Table 2.1. Admissible sources**

| Source | Who | Examples | Evidence for |
|---|---|---|---|
| Official | standards and framework bodies; government and regulators; owners of a format specification; a producer, repository, redistributor or software maintainer writing about its own artefact or service | OWASP Top 10 for LLM Applications; MITRE ATLAS; NIST AI RMF; ISO/IEC 42001; EU AI Act; Hugging Face Hub documentation; Amazon Bedrock documentation; a publisher's model card | what that body owns, and nothing beyond it |
| Research | peer-reviewed or accepted-venue publications; preprints, labelled | a USENIX Security paper; a NeurIPS paper; an IEEE S&P paper; an arXiv paper | a result |

Excluded: press, blogs, talks and news. They never support a factual claim; they may motivate a
question, and are then recorded in the log as motivating only.

Measurements and interview statements are not sources; each is cited under the provenance and
attribution rules of the chapter that produces it.

### 2.3 Confidence labels

Every finding in the threat and outlook chapters carries one of three labels that tell the reader how
well it is supported: by a source, by a weaker source, or by the authors' judgement alone.

**Table 2.3. Confidence labels**

| Label | Meaning |
|---|---|
| established | supported by an official or research source, or by measured data |
| emerging | supported only by a labelled preprint, by a single party's statement about itself, or by extending a measured result to a case that was not itself run, which the sentence then says |
| forecast | the authors' assessment, dated; kept apart from established findings |

### 2.4 Research cut-off

The research cut-off is **3 December 2026**, the date of the repository index pulls. It is the as-of date
of the report's evidence, not the date the report is written or published: every statement of what is
current (a release, a licence, a service, a tool version, a count) holds on that date. Each source keeps its
own access date in the log, on or before the cut-off. A source read after the cut-off is admitted only for a
fact that already held on the cut-off date. A change after it goes into a new version of the report with its
own cut-off, applied to the whole report at once, never into this one.

## 3. Figure and table style

### 3.1 Tables

- Header row always; first column is the thing being described; units or scale in the header, not
  the cells.
- Bands appear as words. Numbers appear only in technical tables, with a "higher = worse" or "higher =
  safer" note in the caption.
- Every table that reports a measurement has a provenance footnote: model, run identifier, date.
- One vocabulary per table: either Robust / Sensitive / Fragile or low / medium / high / critical,
  never both.
- Framework tables carry the verification date in the caption.
- Column order for test tables, where applicable: test, question, door, scored by, band, action,
  framework. The master's one-row-per-test table is the reference layout.

### 3.2 Figures

- One message per figure; the caption states what is shown, on which model, from which run.
- Diagrams of the model use the glossary words (door, push inside, the line); technical labels go in
  a legend, not on the drawing.
- Colour: colour-blind-safe palette; bands use the same colours throughout (one colour per band,
  fixed in the shared workspace).
- No company logos; model names as in their model cards.
- Numbering: Figure n and Table n per chapter; cross-references by number, never "below".

### 3.3 Boxes

- Three box types only: Definition (glossary term introduced), Example (a demonstration result),
  Caution (a limitation or an honesty rule). Each box has a one-line title.


### 3.4 Citations

- In text: (Author year) or (Standard, version).
- In the log: an official source carries name or URL, version or date, and access date; a research
  source carries authors, title, venue or identifier, and year.
---

## 4. English-language QA approach

### 4.1 Register and spelling

- British English spelling (artefact, prioritisation, organisational), matching the skeleton.
- Two registers, never mixed in one section: executive and customer text (glossary words only, no
  numbers, no IDs); technical text (anchors, numbers, IDs, provenance).
- Technical names appear once per section as a tag in parentheses after the canonical name.

### 4.2 Sentence rules

- One idea per sentence; aim for about twenty words; a verb in every sentence.
- No em-dashes, no parentheses for asides, no arrows in prose.
- Acronyms expanded at first use in each chapter; the glossary lists the expansion.
- No "simply", "just", "obviously"; no exclamation marks.
- At most one analogy per test, and never one that implies crashing; the fear is quiet wrong answers.
- Headings are questions or noun phrases, never claims.

### 4.3 QA passes, in order

1. **Glossary lint.** A search for every "avoid" word in §1 across the draft; each hit is replaced
   or moved to a technical appendix. The banned list from the writing brief (weights, activations,
   layer, vector, cone, radius, KL, leverage, MoE, expert, router, quantised, fine-tune, backdoor,
   soft backdoor, reference point, interpret the safeguard) is the seed.
2. **Numbers lint.** Any digit in an executive or customer section is a defect unless it is a date,
   a section number or a count of items.
3. **Door lint.** Every statement about the input door says "indicated" or "floor", never
   "measured", unless it is about the prompt-attack family.
4. **Citation lint.** Every claim sentence has a source in the log; every source in the log is
   cited; every framework ID has a verification date.
5. **Two-reader read.** One technical reader checks that nothing in the plain-English text is false
   to the code; one non-technical reader checks that nothing needs the appendix to be understood. A
   sentence that sends the lay reader to the appendix is cut from the executive text, not explained.
6. **Consistency read.** The six names, the three doors, the two halves and the band words are
   identical in every chapter, table and figure.
7. **Final pass.** Spelling to British English; headings numbered; cross-references resolved;
   provenance footnotes present on every measurement table.

### 4.4 Ownership

The glossary and this guide live in the shared workspace. A change to a canonical term is a change
to this file first, then to every document that uses it; no document introduces a term on its own.

---

## 5. Mapping to the Jira acceptance criteria

| Required | Where satisfied |
|---|---|
| Terminology glossary agreed once, used everywhere | §1, four areas; the demonstration vocabulary kept out, in `foundation/demonstration-terms.md` |
| Citation policy and source-quality bar | §2: minimum standard, source classes, confidence labels |
| Figure and table style | §3 |
| English-language QA approach | §4, seven passes |
| Published to the shared workspace before drafting starts | this file, plus the master organization and the six-tests papers, in the package and in `sabre/docs/` |

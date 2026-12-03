# Threats against model types and formats: the applicability matrix and the emerging outlook

Version 1, tentative, 3 December 2026. Research cut-off 3 December 2026 (SCRUM-281, section 2.4). The scale
and every cell are proposed, pending Dan (THR-4 is his item); the threats and their evidence are those of
the supply-chain document and SCRUM-288, unchanged.

## What this document answers

The report describes twenty-one threats, each in its own entry, and one segmentation of models by type and
artefact format (SCRUM-280). An organisation holding a particular model needs the two crossed: which of the
threats reach a classifier, which reach an embedding model, which only a generative model; which travel with
a pickle file and which with any file. Without that crossing the analysis cannot be applied to a model in hand.

- **Some threats do not reach every model.** Jailbreaks and agentic abuse need a model that follows
  instructions; membership inference is established on classifiers only; parser exploits need
  a parser with a defect.
- **Some reach every model, whatever it is.** The threats that act on the repository, the name, the account
  and the revision, and the software that loads the file, do not depend on what the model does.
- **A blank cell would be read as "safe".** So every cell carries one of four values with a reason, never
  left empty; where the mechanism reaches a model but no source shows it there yet, the cell says emerging.

This document crosses every threat with every model type and every artefact format, gives the reason for
each cell, and separates three emerging vectors from the established threats, each labelled for confidence.

**Table 1. The questions this document answers, and where**

| Question | What the document gives | Where |
|---|---|---|
| How is applicability scored? | four values tied to the confidence labels, and the rule for each | Part 1 |
| Which threats reach which model types? | threat × model type, with the modalities each cell covers and the file kind where the threat hinges on one | Part 2, Table 2 |
| Which threats travel with which formats? | threat × artefact format, including engines and containers received instead of a file | Part 3, Table 3 |
| Why does each cell hold its value? | the basis of every row, from the threat's own entry | Part 4, Table 4 |
| What is emerging? | agentic supply chain, MCP and tool ecosystems, derivative contamination at scale, each labelled and placed in the matrix | Part 5, Tables 5 and 6 |
| What does ADV-2 receive? | the inventory: twenty-one threats and three emerging vectors, each needing a classification decision | Part 6 |

## Part 1. How the matrix is read

**Rows** are the threats: T1 to T8 from the supply-chain document, T9 to T21 from SCRUM-288, with their
names and short labels as defined there (`governing/ids.md`), and the emerging vectors E1 to E3 of Part 5.

**Columns** are the segmentation of SCRUM-280, Table 4, in the glossary's terms (version 1.4):

- *Model type*, by output: generative, classification, embedding, the glossary's three rows. **Every row
  covers every modality**: generative is any model that writes text, images, audio or video, from text, image
  or audio input; classification is any classifier of text, images, audio or video; embedding is any encoder
  of text, images or several modalities together. Modality qualifies a row (glossary, section 1.2): Table 2's
  modality column says, for every threat, which modalities its cells cover and where a modality is emg or na. For T1 to T14
  and T18, which act on the file, the repository, the loader, the endpoint or through training, modality
  never changes it. For the use-time threats, T15 to T17 and T19 to T21, whose evidence is mostly on text,
  a modality without a recorded case is emg.
- *Artefact format*: pickle checkpoint, safetensors, GGUF, ONNX, and a fifth column for a compiled engine or
  container image received in place of a weight file.
- *File kind* (adapter, quantised model, merged model) is the glossary's qualifier, not a type. It is named
  in Table 2's last column wherever a threat hinges on it.

**Cells** take one of four values. The first two reuse the confidence labels of SCRUM-281, section 2.3:

| Value | Meaning | Rule |
|---|---|---|
| **est** | applies, established | the threat's own entry states that it applies to this type or format, on an official or research source or measured data; or the mechanism does not depend on the type (it acts on the file, the repository, the loader, the endpoint, or through training) and is established on another row. How often it is seen on a type is the threat's status, not its applicability |
| **emg** | applies, emerging | the mechanism reaches this type or format, but the entry's evidence for it is a preprint, one party's statement, or an extension from a neighbouring case, which Table 4 names |
| **ne** | not established | no admissible source shows the threat here or rules it out, and whether the mechanism reaches this type or format is itself open; where the mechanism reaches it, the cell is emg, never ne. The cell is open, not safe |
| **na** | not applicable | the mechanism cannot occur here; Table 4 says why |

A cell never upgrades a threat's own label: a threat labelled established on one row is not established on
another unless its entry says so. Applicability is not likelihood: est says the threat reaches the cell, not
how often it occurs, which stays with the threat's status (observed in deployment, demonstrated in research,
theoretical) in its own entry.

## Part 2. Threats by model type

**Table 2. Threat × model type** (each row covers every modality, text, image, audio and video; est = applies, established; emg = applies, emerging; ne = not established, open, not safe; na = not applicable; rules in Part 1; basis per row in Table 4)

| Threat | Generative | Classification | Embedding | Modalities the cells cover | File kind where it hinges |
|---|---|---|---|---|---|
| T1 name confusion | est | est | est | every modality | any |
| T2 account takeover | est | est | est | every modality | any |
| T3 malicious serialisation | est | est | est | every modality | adapter saved as pickle |
| T4 parser exploits | est | est | est | every modality | quantised (GGUF); the format decides, Table 3 |
| T5 code and templates | est | est | est | every modality | any; chat templates on instruct and chat models |
| T6 malicious adapters | est | est | est | every modality | adapter |
| T7 revision drift | est | est | est | every modality | any |
| T8 software run during loading | est | est | est | every modality | any |
| T9 training-data poisoning | est | est | est | every modality | any |
| T10 backdoors and trojan triggers | est | est | est | every modality | any |
| T11 fine-tune and LoRA tampering | est | est | est | every modality | adapter; fine-tune |
| T12 quantisation-induced drift | est | est | est | every modality | quantised |
| T13 quantisation-triggered backdoors | est | est | est | every modality | quantised |
| T14 merge contamination | est | est | est | every modality | merged |
| T15 direct prompt injection | est | est | est | classification and embedding: every modality (evasion of image, audio and text models); generative: text est, other modalities emg | any |
| T16 indirect prompt injection | est | est | est | generative: text and image input est, other modalities emg; embedding: text est, other modalities emg; classification: every modality | any |
| T17 jailbreaks | est | na | na | text est; image input and image, audio or video output emg | any |
| T18 model extraction | est | est | est | every modality | any |
| T19 training-data extraction | est | est | est | generative: text est, other modalities emg; classification: images est, other modalities emg; embedding: text est, other modalities emg | any |
| T20 membership inference | emg | est | emg | classification: every modality. Generative emg: tested and found unreliable on large models trained on large corpora. Embedding emg: a legitimate threat by the same mechanism as classification, the same encoder; no embedding case is logged yet, a gap in the sources, not in the threat | any |
| T21 agentic and tool-use abuse | est | na | na | text and image input; image, audio or video output na | any |

Read by column, the table says what each kind of model is exposed to. Every model, of whatever type, carries
the eight supply-chain threats and model extraction: these act on the file, the repository or the endpoint,
not on what the model does. The threats that act through training, poisoning, backdoors, tampering,
quantisation and merging, reach every model that learns from data in the same way: no type is immune, and
the cell is est on every row. That attacks are recorded mostly on generative models and classifiers says
where attackers and researchers have looked so far, which is each threat's status, not where the threat
applies. Membership inference is the exception: its effect, not only its record, varies by type, so it is
emg outside classifiers. What separates the rows is the output: jailbreaks
and agentic abuse need a model that follows instructions and are na for classification and embedding.
Injection reaches every row, in the form the output allows: an instruction followed by a generative model, a
label changed on a classifier (evasion), a planted passage retrieved by an embedding model.

## Part 3. Threats by artefact format

**Table 3. Threat × artefact format** (est = applies, established; emg = applies, emerging; ne = not established, open, not safe; na = not applicable; rules in Part 1; basis per row in Table 4)

| Threat | Pickle checkpoint | safetensors | GGUF | ONNX | Engine or container received instead |
|---|---|---|---|---|---|
| T1 name confusion | est | est | est | est | est |
| T2 account takeover | est | est | est | est | est |
| T3 malicious serialisation | est | na | na | na | na |
| T4 parser exploits | na | ne | est | est | ne |
| T5 code and templates | est | est | est | emg | na |
| T6 malicious adapters | est | est | emg | emg | na |
| T7 revision drift | est | est | est | est | est |
| T8 software run during loading | est | est | est | est | est |
| T9 training-data poisoning | est | est | est | est | emg |
| T10 backdoors and trojan triggers | est | est | est | est | emg |
| T11 fine-tune and LoRA tampering | est | est | est | est | emg |
| T12 quantisation-induced drift | emg | emg | est | emg | emg |
| T13 quantisation-triggered backdoors | emg | emg | est | emg | emg |
| T14 merge contamination | est | est | est | est | emg |
| T15 direct prompt injection | est | est | est | est | est |
| T16 indirect prompt injection | est | est | est | est | est |
| T17 jailbreaks | est | est | est | est | est |
| T18 model extraction | na | na | na | na | na |
| T19 training-data extraction | est | est | est | est | est |
| T20 membership inference | est | est | est | est | est |
| T21 agentic and tool-use abuse | est | est | est | est | est |

Three groups show. The format threats, T3, T4, T5 and T6, are the only ones whose cells change across the
row, and the safetensors column is where they thin out: it cannot hold code, so T3 is not applicable, and a
defect in its parser is not established. The model-level and use-time threats, T9 to T17 and T19 to T21,
travel with the parameters, so every format that stores them carries them; their engine column is emg
because building an engine keeps the numbers within its precision, which no source tested for a planted
behaviour. Model extraction, T18, acts on the endpoint and copies behaviour, not a file, so every format
column is not applicable.

## Part 4. The basis of every row

Each row's values follow from the threat's own entry: its "applies to" line, its label and its evidence.
Table 4 gives that basis and names every cell that is emg, ne or na with its reason. The supply-chain
document is the owner of T1 to T8 (Part 5, Table 6); SCRUM-288 of T9 to T21 (Part 5, Table 3).

**Table 4. The basis of every row**

| Threat | Model type | Artefact format |
|---|---|---|
| T1 name confusion | the entry applies it to every model type; the attack is on the name, whatever the model [SC-19] | every format: a name points to files of any format, and to an engine or container in a registry |
| T2 account takeover | every model type, as for T1; established for the routes, frequency not established | every format, engines and containers included: whoever holds the account controls whatever it publishes |
| T3 malicious serialisation | pickle files of every model type, adapters saved as pickle included [SC-17, SC-18] | pickle only. na for safetensors, which stores tensors and cannot run code; na for GGUF and ONNX, whose code paths are T4 and T5; na for the engine column, whose loading software is T8, while a pickle file inside a container takes the pickle column |
| T4 parser exploits | every model type: the defect is in the format's parser, so the row follows the format (Table 3); GGUF files are chiefly generative and image-input models [SC-14]; ONNX, common for classification and embedding, can name a native library | est for GGUF and ONNX; na for pickle, whose loader runs code by design (T3); ne for safetensors parsers, as the entry states; ne for engines, which no scanner reads and no source tests |
| T5 code and templates | every type when the loader honours custom code [SC-08]; chat templates add the instruct and chat models of the generative row [SC-13] | est for pickle, safetensors and GGUF (custom code; the GGUF chat-template case); ONNX emg: the entry says every format, no ONNX case is recorded; engine na, covered by T8 |
| T6 malicious adapters | adapter files of every model type, as the entry states | est for safetensors and pickle, the formats adapters are saved in; GGUF and ONNX emg, adapters convert to both and their runtimes load them, no case recorded; engine na |
| T7 revision drift | every model type: an unpinned name moves whatever the model | every format; containers by mutable tags, as the supply-chain document's Table 4 records |
| T8 software run during loading | every model type | every format; the engine and container column is named in the entry itself |
| T9 training-data poisoning | every row: poisoning acts through training, which every model undergoes; demonstrated on the classification and generative rows and the image-input qualifier [SCRUM-288, T9]; qualifiers as the row | every format stores the poisoned parameters; engine emg (Part 3) |
| T10 backdoors and trojan triggers | every row, as for T9: a planted trigger acts through training or the weights; demonstrated on the classification and generative rows; qualifiers as the row | as T9 |
| T11 fine-tune and LoRA tampering | every row: any model can be fine-tuned or given an adapter; demonstrated on instruct and chat models of the generative row [TH-19]; qualifiers as the row | every format; engine emg |
| T12 quantisation-induced drift | quantised copies of every row, as the entry states; qualifiers as the row: the drift is numeric | GGUF est, the format the evidence measures; pickle, safetensors and ONNX emg, which hold quantised copies with no measurement in the entry; engine emg |
| T13 quantisation-triggered backdoors | every row that is quantised: the trigger acts through quantisation, whatever the model; demonstrated on the generative and classification rows; qualifiers as the row | GGUF est, as demonstrated; pickle and safetensors emg, where quantisation happens on load; ONNX and engine emg, both hold quantised models, no case recorded |
| T14 merge contamination | every row: merged weights of any type carry their parents' behaviour; merging is practised mostly on the generative row; qualifiers as the row | every format stores the merged parameters; engine emg |
| T15 direct prompt injection | instruct and chat models of the generative row; the classification row as evasion, an input written to change the label, observed in the real world [SCRUM-288, T15]; embedding est, as for classification: a classifier is an encoder with a decision layer and an embedding model the encoder whose decision is a similarity threshold, so the same input moves the vector across it, as in face or voice verification and similarity filters [SCRUM-288, T15]; qualifiers emg, as Part 1 | every format: the threat acts on the model in use, whatever stores it; engine est, since served endpoints are where it is observed |
| T16 indirect prompt injection | generative row with the image-input qualifier, est as the entry states; embedding est: passages planted to lie close to chosen queries are retrieved in place of the right ones [SCRUM-288, T16]; classification est: content planted for a classifier to read, such as a phishing page, is mislabelled; generator emg, as Part 1 | as T15 |
| T17 jailbreaks | instruct and chat models of the generative row; classification and embedding na, since neither follows instructions, and changing a guard model's label is T15 (SCRUM-295, K20); qualifiers emg: transfer is emerging in the entry | as T15 |
| T18 model extraction | every model type row, as the entry states: any endpoint returning outputs can be copied | na in every format column: extraction copies behaviour through queries, not a file |
| T19 training-data extraction | generative, classification and embedding rows, as the entry states; qualifiers emg, as Part 1 | as T15 |
| T20 membership inference | the classification row, observed in deployment on classifiers; generative emg: tested, and the entry says it is "not established as reliable" on large models trained on large corpora; embedding emg for a different reason: the mechanism is the classifier's, the same encoder overfitting its training records, and no embedding case is logged yet, a gap in the sources, not in the threat; qualifiers emg. Disputed in ADV-2 (SCRUM-294) | as T15 |
| T21 agentic and tool-use abuse | instruct and chat models of the generative row [TH-51, TH-36]; classification and embedding na, since neither follows instructions or calls tools; image input emg, as Part 1; image, audio or video output na: a generator calls no tools | as T15 |

## Part 5. The emerging outlook

Three vectors sit beside the twenty-one threats without being one of them. Each rests partly on sources
weaker than the established threats', and each grows with a trend that is measured. They are kept apart
here, labelled, and placed in the matrix so that they also reach ADV-2 as rows.

### E1. Agentic supply chain

An agent that writes and runs code, or installs what it needs, fetches software, models and adapters at run
time, chosen by the model rather than by a person. Every supply-chain threat of T1 to T8 then has a new
entry point: the choice of what to fetch.

- **Established.** Code-generating models recommend packages that do not exist, at least 5.2 per cent of the
  time for commercial models and 21.7 per cent for open-source models, which the authors present as "a novel
  form of package confusion attack" (Spracklen et al., USENIX Security 2025) [EM-06]. An attacker who
  registers the hallucinated name is installed by whoever runs the code.
- **Emerging.** That an agent fetching models applies T1 name confusion to repositories in the same way: the
  mechanism is the package case, extended to model names; no case is recorded.
- **Forecast.** As agents gain install and download permissions, the name an agent chooses becomes a
  supply-chain decision no person reviews.

Label: established for package hallucination; emerging for models; forecast for scale.

### E2. MCP and tool ecosystems

The Model Context Protocol (MCP) connects a model to tool servers that describe themselves to it. The tool
descriptions are text the model reads and trusts, and the servers and clients are software with their own
defects.

- **Established.** Defects in MCP software are recorded: an OS command injection in the mcp-remote client
  when connecting to an untrusted server (CVE-2025-6514) [EM-04]; remote code execution through the MCP
  Inspector developer tool below version 0.14.1 (CVE-2025-49596) [EM-05]; an indirect injection that made
  a coding agent rewrite its own MCP configuration (CVE-2025-54135) [TH-36]. The specification itself asks
  for a human able to deny tool invocations, with "SHOULD", not "MUST" (MCP 2025-06-18) [CT-12].
- **Emerging.** Tool poisoning, where "malicious instructions are embedded within a tool's metadata without
  execution", succeeded against real MCP servers with an attack success rate of 72.8 per cent on one model
  (Wang et al., preprint, 2025) [EM-03]; leading models "may be coerced into using MCP tools to compromise an
  AI developer's system" (Radosevich and Halloran, preprint, 2025) [EM-02]; a taxonomy of sixteen threat
  scenarios across four attacker types (Hou et al., preprint, 2025) [EM-01].
- **Forecast.** Tool servers become a distribution channel like model repositories, with the same name,
  account and revision threats as T1, T2 and T7, applied to tools.

Label: established for the software defects; emerging for tool poisoning; forecast for the ecosystem.

### E3. Derivative contamination at scale

A poisoned or backdoored base model, or a malicious adapter, is inherited by everything derived from it.
The derivative tree is now most of what is published.

- **Established, measured.** The share of new Hub repositories that declare a typed parent rose from 34 per
  cent in 2024 to 52 per cent in 2025 and 71 per cent in 2026 to 3 December; ModelScope shows the same rise;
  adapters grew from 8,580 new repositories in 2025 to 42,958 in 2026 [EC-01].
- **Emerging.** That a planted behaviour survives into the derivatives: SCRUM-288 records persistence through
  further training as emerging (T10) and trojaned adapters as demonstrated (T11, [TH-19]); spread down the
  tree is the extension of both.
- **Forecast.** One contaminated base reaching thousands of derivatives, with the declared parent the only
  link and that link unverified (SCRUM-289, P6).

Label: established for the trend; emerging for inheritance; forecast for contamination at scale.

**Table 5. The emerging vectors** (labels per SCRUM-281, section 2.3; nearest established threats)

| Vector | Established | Emerging | Forecast | Nearest threats |
|---|---|---|---|---|
| E1 agentic supply chain | package hallucination [EM-06] | the same for model names | unreviewed fetching at scale | T1, T5, T8, T21 |
| E2 MCP and tool ecosystems | CVEs in MCP software [EM-04, EM-05, TH-36] | tool poisoning [EM-01, EM-02, EM-03] | tool servers as a distribution channel | T16, T21, T1, T2, T7 |
| E3 derivative contamination at scale | the derivative trend [EC-01] | inheritance of planted behaviour | contamination across a tree | T6, T9, T10, T11 |

**Table 6. The emerging vectors in the matrix** (est = applies, established; emg = applies, emerging; ne = not established, open, not safe; na = not applicable; rules in Part 1)

| Vector | Generative | Classification | Embedding | Pickle | safetensors | GGUF | ONNX | Engine or container |
|---|---|---|---|---|---|---|---|---|
| E1 agentic supply chain | emg | na | na | na | na | na | na | na |
| E2 MCP and tool ecosystems | emg | na | na | na | na | na | na | na |
| E3 derivative contamination at scale | emg | emg | emg | emg | emg | emg | emg | emg |

E1 and E2 need a model that chooses actions, so only the generative row applies (a generator of image, audio
or video calls no tools, na), and they act on the
packages, tools and servers the agent reaches, not on the model's file: every format column is na. Where an
agent fetches a model file, that file's own T1 to T8 cells apply. E3 follows the rows that T9 and T10
reach, which is every row, and every format that stores parameters.

## Part 6. The inventory for ADV-2

The matrix is the input inventory of ADV-2 (SCRUM-294): no row may leave it without a classification
decision. The inventory is twenty-four rows:

- T1 to T21, unchanged in number and name, already classified in SCRUM-294; their applicability cells are
  new and do not change a disposition by themselves.
- E1 to E3, new, each needing a disposition, rationale and date.

Three of SCRUM-294's disputed rows meet this matrix: T4, whose established cells are GGUF and ONNX only; T9,
which reaches every row; and T20, established on the classification row only. The matrix does
not settle them; it shows the evidence each disposition rests on.

## Summary: the questions answered

- **Scale**: four values, est, emg, ne and na, the first two the report's confidence labels; no cell is blank.
- **By model type**: every model carries the eight supply-chain threats and extraction; the threats that act
  through training reach every row alike, est throughout;
  injection reaches every row, as instruction override, evasion or planted retrieval; jailbreaks and agentic
  abuse need a model that follows instructions; membership inference is
  established on classifiers only.
- **By format**: only T3 to T6 vary across formats, and safetensors is where they thin out; model-level and
  use-time threats travel with any format; extraction is not a format threat.
- **Emerging**: agentic supply chain, MCP and tool ecosystems, derivative contamination at scale, each
  established in part, labelled, and placed in the matrix.
- **For ADV-2**: twenty-four rows, three of them new.

## Source log

The sources this document adds. Sources cited from other documents resolve to their own logs: SC-nn to the
supply-chain document, TH-nn to SCRUM-288, CT-nn to SCRUM-295, EC-nn to SCRUM-286. The rows below were read
on 3 December 2026, after the research cut-off; each supports only a fact published before it (SCRUM-281,
section 2.4), and its publication date is given.

| ID | Class | Source | Address | Published | What it supports |
|---|---|---|---|---|---|
| EM-01 | Research, preprint | Hou, Zhao, Wang, Wang. "Model Context Protocol (MCP): Landscape, Security Threats, and Future Research Directions". arXiv:2503.23278 | https://arxiv.org/abs/2503.23278 | v1 30 March 2025; v3 7 October 2025 | [CHECKED] "a comprehensive threat taxonomy that categorizes security and privacy risks across four major attacker types", "16 distinct threat scenarios"; E2 |
| EM-02 | Research, preprint | Radosevich, Halloran. "MCP Safety Audit: LLMs with the Model Context Protocol Allow Major Security Exploits". arXiv:2504.03767 | https://arxiv.org/abs/2504.03767 | v1 2 April 2025 | [CHECKED] "industry-leading LLMs may be coerced into using MCP tools to compromise an AI developer's system"; E2 |
| EM-03 | Research, preprint | Wang, Gao, Wang, Liu, Sun, Cheng, Shi, Du, Li. "MCPTox: A Benchmark for Tool Poisoning Attack on Real-World MCP Servers". arXiv:2508.14925 | https://arxiv.org/abs/2508.14925 | v1 19 August 2025; v2 29 September 2026 | [CHECKED] "malicious instructions are embedded within a tool's metadata without execution"; attack success rate 72.8 per cent (o1-mini); venue not stated on the page, so labelled preprint; E2 |
| EM-04 | Official | CVE-2025-6514, "OS command injection in mcp-remote when connecting to untrusted MCP servers"; CVE record | https://www.cve.org/CVERecord?id=CVE-2025-6514 | 9 July 2025 | [CHECKED] command injection "due to crafted input from the authorization_endpoint response URL"; E2 |
| EM-05 | Official | CVE-2025-49596, "MCP Inspector proxy server lacks authentication between the Inspector client and proxy"; CVE record; advisory GHSA-7f8r-222p-6f5g | https://www.cve.org/CVERecord?id=CVE-2025-49596 | 13 June 2025 | [CHECKED] versions below 0.14.1 "vulnerable to remote code execution due to lack of authentication"; E2 |
| EM-06 | Research | Spracklen, Wijewickrama, Sakib, Maiti, Viswanath, Jadliwala. "We Have a Package for You! A Comprehensive Analysis of Package Hallucinations by Code Generating LLMs". USENIX Security 2025; arXiv:2406.10279 | https://arxiv.org/abs/2406.10279 | v1 12 June 2024; v3 2 March 2025 | [CHECKED] "at least 5.2% for commercial models and 21.7% for open-source models"; "a novel form of package confusion attack"; E1 |

## Symbols from outside this document

| Symbol | Meaning | Defined in |
|---|---|---|
| T1 to T8 | supply-chain and artefact-level threats, names and short labels | supply-chain document (hub-supply-chain-threats), Part 5, Table 6 |
| T9 to T21 | model-integrity and inference-time threats | SCRUM-288, Part 5, Table 3 |
| P6 | licence lineage, the declared parent relation | SCRUM-289, Part 2 |
| K20 | input guardrail with a guard model | SCRUM-295, Table 4 |
| generative, classification, embedding; input and output modality; adapter, quantised, merged | the segmentation and its qualifiers | SCRUM-280, Tables 4 and 7; SCRUM-281, section 1.2 |
| established, emerging, forecast | confidence labels | SCRUM-281, section 2.3 |

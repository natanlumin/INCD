# Controls for open-source models: an inventory scored for maturity

## What this document answers

An organisation that takes an open-source model (SCRUM-281) into use is told, threat by threat, what can go
wrong. Its next question is what it can do about each one, and how far it can rely on the answer.

- **Many protections exist, and they are not equally real.**
    - Some are on by default: the Hub checks every file's hash on download, and the main loaders refuse
      custom code unless asked.
    - Some are offered and depend on someone choosing them: a producer (SCRUM-281) who signs, an organisation
      that pins a revision.
    - Some exist as a tool with no published evidence that it works, and some only as research code that no
      organisation may adopt as published.
- **"A control exists" is not the same as "a control works".**
    - A scan that flags a file does not stop it being downloaded; a guardrail that blocks known attacks can be
      evaded by an input written to evade it.
    - A control that judges content raises false alarms; one that compares a recorded value raises none.
- **Some threats have no control at all.** For these, the honest entry is "missing", stated as an output in
  its own right rather than left as a blank.

This document lists the controls defenders have, scores each one for maturity on a rubric that a third party
can apply and reach the same score, and names what does not exist yet.

**Table 1. The questions this document answers, and where**

| Question | What the document gives | Where |
|---|---|---|
| What counts as a control, and how are the controls grouped? | the definition of control, the ten control categories (SCRUM-281), and how each is placed on the lifecycle stages | Part 1 |
| How is maturity scored? | a rubric of five criteria, each with four levels fixed by published markers; the score, its bands, and the availability rule | Part 2, Table 2 |
| How was each control scored, and on what evidence? | the marker behind every level of every control | Part 3, Table 3 |
| What do defenders have, and how mature is it? | the control inventory: control, maturity score, lifecycle stage, threats addressed, availability, and what is missing | Part 4, Table 4 |
| What does not exist? | the controls no tool or function provides, each with the threats it would meet | Part 5, Table 5 |
| Can a third party reproduce the scores? | the rules, and one control scored step by step | Part 2.4, Part 6 |

The contributions, stated once:

- **A maturity rubric that needs no judgement.** Five criteria, the five this inventory is asked to score:
  evidence base, deployment reality, tooling availability, false-positive burden and operational cost. Each
  level is decided by a marker a reader can look up: a source class, a default, a tool's maturity grade, a
  published rate. The rubric is proposed here for review; the definition of the rubric belongs to the
  report's reviewer.
- **One inventory row per control**, thirty-five in all, each with its score, the stages at which it acts,
  the threats it addresses, whether it exists, the model types it applies to, whether it can be used in
  possession or by proxy, and what it leaves missing.
- **A list of the controls that do not exist**, ten, each tied to the threats it would meet and named as a
  mitigation gap or an assessment gap (SCRUM-281).

**Scope.** Controls an organisation can apply, adopt or rely on for an open-source model it holds in
possession (SCRUM-281) or reaches by proxy (SCRUM-281): its own controls, and the platform-side controls
(SCRUM-281) it can read or require. A control is counted once, whatever tools implement it; the tools
themselves are compared in the assessment-tooling document (SCRUM-290), and this document takes their
maturity grades from its Table 9. Threats are numbered as in two earlier documents: T1 to T8 are defined in
the supply-chain document, "Supply-chain and artefact-level threats on the Hugging Face Hub", Part 2; T9 to
T21 in the threats document, "Model-integrity and inference-time threats" (SCRUM-288), Parts 2 and 3. The
properties are those of the attestable-and-testable document (SCRUM-289): P1 to P6 in its Part 2, D1 to D5
in its Part 3. Every T, P and D used here is listed with its name in the annex, Table 7. The threat list of a
later threat-and-model-type matrix may regroup these threats; the "threats addressed" column is keyed to
the numbers above and is to be re-read against that matrix when it is published.

**Structure.** Part 1 defines a control and the ten control categories. Part 2 gives the rubric. Part 3 gives the
evidence behind every score. Part 4 is the inventory table. Part 5 names what does not exist. Part 6 shows a
score reproduced from the rubric alone. A closing summary answers the questions of Table 1.

**Symbols.** Controls are numbered K1 to K35 and missing controls M1 to M10, in this document only; a number is a label,
  and K25 keeps its number although it is listed with provenance verification. The five
rubric criteria are written EB, DR, TA, FB and OC, defined in Part 2. Sources are cited by id: CT-nn ids are
this document's own and are listed in the source log; every other prefix is resolved in "Symbols from outside
this document", after the source log.

## Part 1. What counts as a control

### 1.1 Control, tool, guardrail and guard model

- **A control** is "a protection a defender applies against a threat: existing, emerging or missing, and
  scored for maturity on evidence base, deployment reality, tooling availability, false-positive burden
  and operational cost" (SCRUM-281, section 1.4). "Emerging" names the availability of a control here; where the
  confidence label is meant, the text says so.
- **Deployment reality is scored here, and read across in its own section.** The criterion records only the
  documented fact: a default, a platform that enforces or requires the control, or an option no one is made
  to take. Which controls survive contact with a production environment is the question of the deployment
  reality section of the report, which reads across these scores.
- **A control is not a tool.** The control is the protection, refusing pickle files for instance; a tool is
  one way to apply it. One control may have several tools, and some controls are a setting with no tool at
  all. The tools are compared in SCRUM-290; here each control takes the maturity grade of its best tool.
- **A guardrail is a control; the safeguard is not.** The glossary separates the safeguard, "the model's own
  refusal behaviour, trained in by its publisher, inside the file", from a guardrail, "a control layer placed
  around the model, in front of it or behind it" (SCRUM-281, section 1.3). A guard model is one component a
  guardrail may use, a classification model that judges an input or an output; Llama Guard 4 and Prompt
  Guard 2 are guard models, and K20 and K21 are guardrails built on them. The safeguard appears here only as
  a thing a control checks, K28 and K31.
- **How a platform-side control acts** is taken from the supply-chain document, Part 3.1: *enforced*, the
  platform applies it to every repository; *advisory*, the platform applies it and nothing follows from the
  result; *optional*, someone must switch it on. These words feed the deployment-reality criterion.

### 1.2 The ten control categories

The inventory is grouped into control categories (SCRUM-281): the eight a defender is asked about, a ninth
that holds the controls which read a model's internals, and a tenth for the controls on who and what reaches
the model, which the lifecycle assessment framework asks about at deployment and runtime (Q3.4, Q4.4).

1. **Artefact scanning**: reading a file, the code shipped with it, or the software that loads it, for
   something harmful, without running the model.
2. **Format hardening**: choosing or restricting formats and loaders so that loading cannot run code.
3. **Signing and attestation**: cryptographic proof of who published a file or container and that it has
   not changed, and records of what was received.
4. **Sandboxed loading**: loading in an environment that limits what loading can reach.
5. **Provenance verification**: checking that the file is the revision chosen, from the account chosen,
   through the serving provider (SCRUM-281) chosen, at selection and again at each later stage.
6. **Guardrails**: guardrails (SCRUM-281) in front of or behind the model, and the guard models (SCRUM-281)
   they use.
7. **Runtime monitoring**: reading, in service, what arrives and what leaves, and whether what was
   deployed has changed.
8. **Behavioural testing**: sending the model chosen inputs and judging its outputs.
9. **Internals analysis**: reading the model's internals while it runs, for a hidden trigger or for the
   safeguard's mechanism. Its controls apply the dynamic test family (SCRUM-281, section 1.4), and they are
   the only controls that look for a trigger without knowing it, T10.
10. **Access and use limits**: who may reach the endpoint, the file at rest and the container; how much each
    caller may query and what a response exposes; which tools the model may call, and which calls a person
    approves.

The re-read of the served artefact's hash at runtime, K25, is listed with provenance verification: it compares
a readable hash against the guarantee established at selection, as the lifecycle assessment framework places
provenance verifiers (SCRUM-284, stage tables, section M).

### 1.3 Where a control acts

The lifecycle stages (SCRUM-281) are four: S1 selection, S2 adjustment, S3 deployment and S4 runtime
detection, labelled as in the lifecycle assessment framework (SCRUM-284, stage tables, notation). Each stage
holds questions, written Qn.k for the k-th question of stage n, and evidence items, written en.k. A control
is placed at the stages whose questions it helps answer, through the evidence it produces or reads: a scan
of the file at S1 produces e1.6 for Q1.3; a guardrail is configuration in e3.3 at S3 and is watched through e4.3
at S4 (SCRUM-284, section 1.4; stage tables, section M). The text of every question and evidence item cited
is in the annex, Table 6.

Table 4 also gives, for each control, two things the later sections need:

- **Model type**: the rows of the segmentation (SCRUM-281, section 1.2) the control applies to, generative,
  classification or embedding, with the formats where the control depends on one. "All rows" means the
  control acts on the file or its surroundings whatever the model produces; it does not mean the control was
  made or evaluated for each row.
- **Access**: whether the control can be used in possession (SCRUM-281), by proxy (SCRUM-281), or both. By
  proxy only the behavioural test family survives at every stage (SCRUM-284, stage tables, section M), so a
  control that reads the file is in possession only.

## Part 2. The maturity rubric

*Proposed for review. The inventory's brief assigns the definition of the rubric to the report's reviewer
and its application to the author; the rubric below is the author's proposal, applied throughout, and is to
be confirmed or replaced at review.*

### 2.1 The five criteria

Each criterion is scored 0 to 3, and 3 is always the more mature end: more evidence, wider deployment,
better tooling, fewer false alarms, lower cost.

**Table 2. The rubric**

| Criterion | 3 | 2 | 1 | 0 |
|---|---|---|---|---|
| **EB, evidence base**: what published evidence shows about the control | two or more Research (SCRUM-281) sources at an accepted venue evaluate the control, and no published source shows it evaded | one Research source at an accepted venue evaluates the control; or sources evaluate it and a published source shows it evaded or bypassed (an evasion caps EB at 2); or the control compares hashes or signatures, or uses a format that cannot hold code, so that its effect follows from its specification, and no published source shows it evaded | only the producer's or maintainer's own statement or evaluation, a standards body's recommendation, or a labelled preprint; or a source shows the mechanism the control relies on, but no evaluation of the control | nothing published |
| **DR, deployment reality**: where the control is applied in practice | applied by default, without action by the organisation: the Hub enforces or applies it for every repository, or the default loader or library applies it | enforced or required by at least one named platform, redistributor (SCRUM-281) or serving provider (SCRUM-281), but not by default on the Hub or the default loaders | offered as an option, or available as a tool an organisation may adopt; adoption not published | no documented deployment and no tool an organisation may adopt as published |
| **TA, tooling availability**: the best tool or function that implements it | a platform or library function documented by its owner, or a maintained tool graded stable | a maintained tool graded pre-release, or a component its maintainers call experimental | research code, a dormant tool, or a tool without a licence only | no tool and no function |
| **FB, false-positive burden**: how often the control flags or refuses something legitimate | makes no judgement about content: compares a recorded value, or applies a setting | judges content, and an evaluation by someone other than the control's producer or maintainer gives a false-positive or false-refusal rate of 5 per cent or less | judges content, and a published rate is above 5 per cent, or the only published rate is the producer's or maintainer's own, or false positives are stated to occur without a rate | judges content, and no rate or statement is published |
| **OC, operational cost**: what the organisation must provide to run it | a setting, a pinned value, or reading a result the platform shows | a tool the organisation runs at intake, in its build pipeline or on a schedule, without running the model | running the model, with the hardware to load it, or a component in the path of every request | development by the organisation: no tool or function does it |

The marker for each level is of a kind a reader can look up:

- **EB** uses the source classes of the glossary (SCRUM-281, section 2.2) and its confidence labels
  (section 2.3): a labelled preprint is a Research source, but a claim resting on one alone carries the
  emerging label, so it scores as a single party's statement does, 1. A control whose effect follows from its
  specification scores 2, not 3: the specification says what the control does, and no evaluation has tested
  it.
- **DR** uses the enforced, advisory and optional states of the supply-chain document, Part 3.1, and the
  defaults stated in a loader's or platform's documentation.
- **TA** uses the maturity grades of the assessment-tooling document (SCRUM-290, section 1.3): stable,
  pre-release, research code, dormant, retired. A retired tool counts as no tool.
- **FB** counts a refusal as a false positive when the thing refused is legitimate: a benign model a loader
  cannot load, a benign input a guardrail blocks. A refusal by stated policy, such as refusing every pickle file,
  is not a judgement and scores 3; what the policy excludes is recorded in the "missing" column. A rate the
  control's producer or maintainer publishes about its own control scores 1 at most, as such a statement does
  for EB. FB 0 records that no rate is published, not that a rate is high: a reader comparing two controls
  reads FB 0 as unknown.
- **OC** counts what the organisation must provide, not what the producer or platform does.

### 2.2 The score and its bands

The maturity score is the sum of the five criteria, from 0 to 15, and is always shown with its five parts,
because two controls with the same sum can fail in different places.

- **High**, 11 to 15.
- **Medium**, 6 to 10.
- **Low**, 0 to 5.

The bands are three equal spans of five points; they carry no further meaning, and the five parts are the
score.

Maturity is not coverage. A control can score 15 and meet one threat in part; the threats each control
meets are in their own column of Table 4, and the threats no control meets are in Part 5.

### 2.3 Availability

Availability is the glossary's three states (SCRUM-281, section 1.4), decided by the TA level alone:

- **existing**: TA is 2 or 3, a maintained tool or a documented function;
- **emerging**: TA is 1, research code, a dormant tool or an unlicensed tool only; written "emerging
  control" in prose, apart from the confidence label;
- **missing**: TA is 0. A missing control has no score; it is listed in Part 5.

### 2.4 The rules that make the score reproducible

1. Every level is given with the source id of the marker it rests on (Table 3).
2. A level whose marker is not found is scored 0. Nothing is inferred from a neighbouring control or tool
   (SCRUM-281, "not established").
3. Where a control has several tools or several markers, TA takes the best tool; every other criterion takes
   the lowest level its markers support.
4. Markers are those in force on 3 December 2026, the research cut-off (SCRUM-281, section 2.4). They were
   read on 19 November 2026 for K1 to K31 (re-read 3 December 2026) and 3 December 2026 for K32 to K35, each source's row in the logs
   giving the date it was read; a release published after the cut-off is replaced by the last one before it. Tool grades are
   those of SCRUM-290, Table 9; a tool not in that table is graded here on its scale (SCRUM-290, section 1.3)
   from the release record cited.
5. A score changes only when a marker changes: a new Research evaluation, a new default, a new release, a
   published rate. Re-scoring is re-reading the markers.

## Part 3. The evidence behind each score

Table 3 gives, for every control, the level of each criterion and the marker it rests on, grouped by
control category. Tool grades
written "(290)" are the maturity grades of SCRUM-290, Table 9. The supply-chain document's Hub controls are
written "C" with their number, as in its Table 3.

**Table 3. Scoring evidence, by control category**

| # | Control | EB | DR | TA | FB | OC |
|---|---|---|---|---|---|---|
| **Artefact scanning** | | | | | | |
| K1 | Platform scan of hosted files: malware, pickle imports, third-party scanners (C4 to C7) | 2: evaluated, scanners missed known malicious models [SC-18]; evaded [SC-15, SC-16] | 3: applied by the Hub at every commit [HF-05, HF-06] | 3: Hub function [HF-05, HF-06] | 0: judges content; no rate or statement [HF-06] | 3: a result shown on the page |
| K2 | Own scan of the model file at intake | 2: as K1 [SC-18, SC-15, SC-16] | 2: mandatory malware scanning on Microsoft Foundry's path [CG-09] | 3: picklescan, stable (290) | 0: no rate or statement [TL-01] | 2: a tool at intake |
| K3 | Scan of the code shipped with the model | 1: maintainers' statements only; none states a rule for modelling code [TL-35 to TL-37] | 1: available as tools | 3: Bandit, stable (290) | 0: no rate published for model code | 2: a tool at intake |
| K4 | Vulnerability and malicious-package scan of the loading environment | 1: maintainers' statements only [TL-37, TL-38] | 2: every NVIDIA image scanned and rescanned on a schedule [CG-11]; Microsoft containers CVE-scanned [CG-09] | 3: pip-audit, stable (290) | 0: no rate published | 2: a tool on the built environment |
| **Format hardening** | | | | | | |
| K5 | Safetensors only, at load and at import | 2: the format holds no code, by specification [HF-10]; safetensors parser exploits not established (supply-chain document, Table 6) | 2: required by Microsoft Foundry, AWS custom import and Together AI [CG-09, CG-07, TA-04]; default loaders fall back to pickle [SV-11, SV-13] | 3: loader setting [SV-11] | 3: refusal by policy | 3: a setting |
| K6 | Restricted unpickling: weights-only loading, a policy-based loader | 2: a policy loader evaluated [SC-18]; weights-only loading bypassed to PyTorch 2.5.1 [SC-09] | 3: PyTorch default since 2.6 [TX-03] | 3: library function [TX-03] | 1: the policy loader loaded 79.8 per cent of benign models [SC-18] | 3: a setting, on by default |
| K7 | Patched GGUF and ONNX parsers | 1: the advisory records the defect and its fix; no evaluation of patching as a control [SC-14] | 1: a patched release is available [SC-14] | 3: maintained release [SC-14] | 3: no judgement | 2: an update on a schedule |
| K8 | Custom code off; read before enabling; sandboxed chat templates | 1: advisory records only [SC-13]; the empirical study is a preprint [SC-21] | 3: off by default in transformers, vLLM and SGLang [LC-01, SV-11, SV-13]; templates rendered in a sandbox by transformers [SC-07] | 3: library function | 3: a setting | 3: a setting |
| **Signing and attestation** | | | | | | |
| K9 | Producer commit signing, verified on the Hub | 2: signature comparison, by specification [HF-11] | 1: optional [HF-11] | 3: Hub function [HF-11] | 3: compares a recorded value | 3: a status shown on the page |
| K10 | Model signing of the file set, verified on receipt | 2: a signed list of file digests, by specification [SC-24] | 2: every NVIDIA model signed since April 2025 [CG-11] | 2: model-signing, pre-release (290) | 3: compares a recorded value | 2: a tool at intake |
| K11 | Container and engine signing, verified before running | 2: signature comparison, by specification [TL-07] | 2: every NVIDIA image signed since July 2023 [CG-11]; Microsoft runtime containers signed [CG-09] | 3: cosign, stable (290) | 3: compares a recorded value | 2: a tool before deployment |
| K12 | AI bill of materials for the model | 1: the specification owner's statement [SC-25] | 1: available as a tool that emits it [TL-04] | 2: ModelAudit, pre-release (290); cyclonedx-python covers software, not the model [TL-10] | 3: a record, no judgement | 2: a tool at intake |
| **Sandboxed loading** | | | | | | |
| K13 | Sealed loading environment: no network, no installer, no writable cache or plugin path, an isolating runtime | 1: the engine maintainer's statement of the need [SV-12]; the runtime's own description [CT-06] | 1: available as a tool [CT-06] | 3: gVisor, maintained, Apache-2.0 [CT-06] | 3: no judgement | 2: a configured runtime |
| **Provenance verification** | | | | | | |
| K14 | Hash recorded at commit and verified on download (C1) | 2: hash comparison, by specification [HF-16] | 3: enforced by the Hub's storage layer [HF-16]; Ollama verifies every pull [OL-03] | 3: Hub function [HF-16] | 3: compares a recorded value | 3: automatic |
| K15 | Revision pinned to a full commit hash in every deployment; hashes recorded | 2: hash comparison, by specification [HF-17] | 1: optional; the default names only the repository [HF-17] | 3: client function [HF-17] | 3: compares a recorded value | 3: a pinned value |
| K16 | Namespace allow-list and architecture check | 2: an architecture identifier evaluated [SC-20] | 1: available as research tooling [SC-20] | 1: research code [SC-20] | 1: architecture identified correctly in 94 per cent of cases [SC-20] | 2: a list and a tool at intake |
| K17 | Serving provider pinning, and the serving provider's declaration of loader, options and revision (C18) | 1: the platform's own statement [SC-27] | 1: optional [SC-27] | 3: platform function [SC-27] | 3: a setting | 3: a setting |
| K18 | Producer account protection: second factor, scoped tokens, roles, secrets scanning (C9 to C12) | 1: the platform's own statements [SC-02, SC-03, SC-04] | 1: the second factor is optional [SC-02] | 3: platform functions [SC-01] | 3: a setting | 3: a setting, on the producer's side |
| K19 | Moderation and takedown on report (C17) | 1: the platform's own statements; timing undocumented [HF-02, HF-04] | 3: applied by the Hub [HF-02] | 3: platform function | 0: judges content; no rate published | 3: nothing to run |
| K25 | Re-read in service of the served artefact's hash, the serving software and the configuration | 2: hash and signature comparison, by specification [HF-16, TL-07] | 2: NVIDIA verifies model checksums at each start [CG-13] | 3: cosign, stable (290) | 3: compares a recorded value | 2: a tool on a schedule |
| **Guardrails** | | | | | | |
| K20 | Input guardrail with a guard model for prompt injection and jailbreaks | 2: evaluated across six guardrail detection systems, up to 100 per cent evasion (Hackett et al., LLMSec 2025) [CT-05]; detectors evaded at over 90 per cent by adaptive attacks (Nasr et al. 2025, preprint) [CT-04] | 1: available as tools [TL-23, CT-02] | 3: LlamaFirewall, stable (290) | 1: 1 per cent false-positive rate at 97.5 per cent recall, published by the producer only [CT-02] | 1: a classifier in every request's path |
| K21 | Output guardrail with a content guard model | 1: the producer's model card only [CT-03] | 1: available as tools [TL-22, CT-03] | 2: NeMo Guardrails, pre-release (290); the guard models carry no grade | 1: 11 per cent false-positive rate in English on the producer's test set [CT-03] | 1: a 12-billion-parameter classifier in the path [CT-03] |
| K22 | Agent alignment and tool-call guardrail; injection-resistant agent design | 1: the maintainer's own evaluation, a preprint [CT-01]; the design study is a preprint [CT-07] | 1: available as tools [CT-01, CT-07] | 2: AlignmentCheck, called experimental by its maintainers [CT-01] | 1: false-positive rate below 4 per cent, published by the maintainer only [CT-01] | 1: a model auditing every trace [CT-01] |
| K35 | Output filter for sensitive data in what the model returns | 1: the maintainer's statement only, which says detection is not guaranteed [CT-11] | 1: available as a tool [CT-11] | 3: Presidio, stable (graded here on the scale of SCRUM-290, section 1.3) [CT-11] | 0: judges content; no rate published [CT-11] | 1: a component in the path of every response |
| **Runtime monitoring** | | | | | | |
| K23 | Dedicated monitoring of inputs and outputs in service | 1: maintainers' statements only [TL-29, TL-30] | 1: available as tools [TL-29, TL-30] | 1: LangKit and Vigil dormant, Rebuff retired (290) | 0: no rate published | 1: in the path of every request |
| K24 | Behavioural tests re-run in service, against the deployment baseline | 1: the mechanism is the framework's question Q4.3 (SCRUM-284); no evaluation of the control | 1: available as tools [TL-11, TL-16] | 3: DeepTeam, stable (290) | 0: a model judges; no rate published | 1: running the deployed model |
| **Behavioural testing** | | | | | | |
| K26 | Red-team testing for injection, jailbreaks and leakage | 2: adaptive attacks succeed on safety-trained models (Andriushchenko et al., ICLR 2025) [TH-41]; a static attack set succeeded on none of the scenarios human red-teamers broke (Nasr et al. 2025, preprint) [CT-04] | 1: available as tools [TL-11 to TL-16] | 3: DeepTeam, stable (290) | 0: judges by detector or model; no rate published | 1: running the model |
| K27 | Agent injection benchmarks | 2: one Research benchmark (Debenedetti et al., NeurIPS 2024) [TH-51] | 1: available as tools [TL-21, TL-14] | 2: AgentDojo, pre-release (290) | 0: no rate published | 1: running the model in an agent |
| K28 | The chain test: the changed model against its base on the same inputs | 2: safety loss after fine-tuning measured this way (Qi et al., ICLR 2024) [TH-15]; quantisation that turns a benign model malicious (Egashira et al., NeurIPS 2024) [TH-22]; a merged backdoor stays hidden without its trigger (Zhang et al., ACM CCS 2024) [TH-26] | 1: available as tools | 3: as K26 | 0: as K26 | 1: running two models |
| K29 | Robustness, extraction and membership testing on classifiers | 1: maintainers' statements only [TL-17] | 1: available as a tool [TL-17] | 2: ART, pre-release (290) | 0: no rate published | 1: running the model |
| **Internals analysis** | | | | | | |
| K30 | Backdoor and trigger scanning | 2: evaluated (Liu et al., IEEE S&P 2022; Shen et al., IEEE S&P 2025) [TH-13, TH-53]; fails when the backdoor is trained differently (Yan et al., EMNLP 2025) [TH-12] | 0: no deployment documented; the code carries no licence (SCRUM-290, Table 9) | 1: research code without a licence (290) | 0: detection accuracy reported, no separate false-positive rate [TH-13] | 1: running the model on several GPUs (290) |
| K31 | Internals check of the safeguard: its mechanism in the changed model against the base | 1: the mechanism is shown (Arditi et al., NeurIPS 2024) [TH-17]; no evaluation of the check | 1: available as research code under a licence [TL-44] | 1: refusal_direction, research code, dormant (290) | 0: no rate published | 1: running two models |
| **Access and use limits** | | | | | | |
| K32 | Access configuration for the endpoint, the file at rest and the container | 1: statements only, a standards body's and a maintainer's: access controls (OWASP LLM10:2025) [CT-08]; the server's own access advice [CT-09] | 1: an option: a Hugging Face endpoint may be created public, with no authentication [CT-10]; vLLM's key covers some routes, and many others have no authentication [CT-09] | 3: platform function: public, protected and private endpoints [CT-10] | 3: a setting | 1: vLLM's documentation asks for a reverse proxy in front of the server [CT-09], in the path of every request |
| K33 | Limits on how much each caller queries and on what a response exposes: rate limits, quotas, probabilities withheld | 1: a standards body's recommendation only: rate limiting and user quotas, restricting logit_bias and logprobs (OWASP LLM10:2025) [CT-08] | 1: available as a tool; vLLM places rate limiting at a reverse proxy, not in the server [CT-09]; no rate limit is stated for Hugging Face endpoints [CT-10] | 3: Envoy's local rate limit filter, stable (graded here on the scale of SCRUM-290, section 1.3) [CT-13] | 3: refusal by policy, above a set quota | 1: a proxy in the path of every request |
| K34 | Least-privilege tool permissions and human approval of tool calls | 1: statements only: OWASP LLM06:2025 [CT-08]; the Model Context Protocol specification [CT-12]; approval bypassed through indirect prompt injection in two agents (CVE records) [TH-36, TH-37] | 1: offered; the protocol says a human SHOULD be able to deny tool invocations [CT-12] | 3: LangGraph interrupts, stable (graded here on the scale of SCRUM-290, section 1.3) [CT-14] | 3: a setting: which tools, with which permissions; the approval is a person's decision, not the control's | 1: a person in the path of every high-impact action |

## Part 4. The control inventory

Table 4 is the inventory. Each row gives the control, its score with its five parts, the stages at which it
acts with the questions it helps answer, the threats it addresses, its availability, the model types it
applies to, whether it can be used in possession or by proxy (Part 1.3), and what is missing: what the
control does not do, or the threat it leaves open. The missing column is filled for every row. Rows are
grouped by control category, in the order of Part 1.2.

**Table 4. Control inventory** (markers as in force on 3 December 2026, the research cut-off; K1 to K31 scored 19 November 2026, K32 to K35 on 3 December 2026; scores as in Table 3, written EB-DR-TA-FB-OC = total)

| # | Control | Maturity score | Lifecycle stage | Threats addressed | Availability | Model type | Access | Missing |
|---|---|---|---|---|---|---|---|---|
| **Artefact scanning** | | | | | | | | |
| K1 | Platform scan of hosted files | 2-3-3-0-3 = 11, high | S1: Q1.3, e1.5 | T3, T6 in part; T5 for known malware | existing | all rows; pickle checkpoints and code | in possession | never withholds a flagged file; files of 2 GB or more are not malware-scanned [HF-05]; payloads outside the import lists and parser bypasses [SC-15, SC-16]; no check of GGUF, ONNX or safetensors structure (T4); coverage of private repositories not stated [HF-07] |
| K2 | Own scan of the model file at intake | 2-2-3-0-2 = 9, medium | S1: Q1.3, e1.6; S2: e2.1; S3: e3.3 | T3, T6; T5 for chat templates | existing | all rows | in possession | new patterns and parser bypasses [SC-15, SC-16, SC-18]; payloads inside received engines and containers, which no scanner reads (supply-chain document, Table 8) |
| K3 | Scan of the code shipped with the model | 1-1-3-0-2 = 7, medium | S1: Q1.3, e1.4 | T5 | existing | all rows | in possession | a rule for what modelling code should or should not do (SCRUM-290, 2.1); code fetched when it runs |
| K4 | Vulnerability and malicious-package scan of the loading environment | 1-2-3-0-2 = 8, medium | S3: Q3.2, e3.3; S4: Q4.1, e4.1 | T8; E1 and E2, for the packages and the MCP software an agent installs | existing | all rows | in possession | malicious packages in part only; nothing before the environment is built; native libraries a graph or engine loads [SV-16, SV-23] |
| **Format hardening** | | | | | | | | |
| K5 | Safetensors only | 2-2-3-3-3 = 13, high | S1: Q1.3, e1.4; S3: Q3.2, e3.3 | T3, T6 | existing | all rows; pickle checkpoints refused | in possession | the 44.9 per cent of popular models still in pickle [SC-18]; the loader's fall-back to pickle must be switched off [SV-11, SV-13]; nothing about what the numbers do (T9 to T14) |
| K6 | Restricted unpickling | 2-3-3-1-3 = 12, high | S1: Q1.3, e1.4; S3: Q3.2, e3.3 | T3, T6 | existing | all rows; pickle checkpoints | in possession | one benign model in five refused by a policy loader [SC-18]; the bypass in PyTorch to 2.5.1 [SC-09]; loaders that call pickle themselves [SC-12] |
| K7 | Patched GGUF and ONNX parsers | 1-1-3-3-2 = 10, medium | S3: Q3.2, e3.3 | T4 | existing | all rows; GGUF, ONNX | in possession | the next parser defect; a structural check of the file (M1) |
| K8 | Custom code off; sandboxed chat templates | 1-3-3-3-3 = 13, high | S1: Q1.3, e1.4; S3: Q3.2, e3.3 | T5, T8 | existing | all rows | in possession | models that need custom code, whose code must then be read (K3); the template sandbox is the loader's choice, which the file cannot impose [SC-13] |
| **Signing and attestation** | | | | | | | | |
| K9 | Producer commit signing, verified on the Hub | 2-1-3-3-3 = 12, high | S1: Q1.1, e1.1 | T2, T7 | existing | all rows | in possession | unsigned commits carry no status; adoption is not published; origin, not safety [HF-11] |
| K10 | Model signing of the file set | 2-2-2-3-2 = 11, high | S1: Q1.2, e1.3; re-read S2: e2.1, S3: Q3.1, e3.1, S4: Q4.1, e4.1 | T7, T2; P5 | existing | all rows | in possession | the producer must sign; a redistributor's copy carries the redistributor's hashes [MS-07]; origin, not safety |
| K11 | Container and engine signing | 2-2-3-3-2 = 12, high | S3: Q3.1, e3.1; S4: Q4.1, e4.1 | T7 and T8 for containers; P5 | existing | all rows; container images, compiled engines | in possession | the container, not the model's behaviour; no signing documented for model artefacts on Docker Hub [DK-01] |
| K12 | AI bill of materials for the model | 1-1-2-3-2 = 9, medium | S1: Q1.2; S3: e3.3 | T7, T8, as a record; P4 | existing | all rows | in possession | its truth, which is declared by whoever wrote it; no platform requires one for a model |
| **Sandboxed loading** | | | | | | | | |
| K13 | Sealed loading environment | 1-1-3-3-2 = 10, medium | S1: Q1.3; S3: Q3.2, e3.3; Q3.4, e3.6 | T3, T5, T8, contained rather than detected | existing | all rows | in possession | a sandbox made for model loading; the native libraries a graph or engine legitimately loads [SV-16, SV-23]; it limits the harm, it does not find the payload |
| **Provenance verification** | | | | | | | | |
| K14 | Hash verified on download | 2-3-3-3-3 = 14, high | S1: Q1.2, e1.3 | T7 in part | existing | all rows | in possession | who committed the bytes and what they do; without a pinned revision, a new revision passes |
| K15 | Revision pinning, hashes recorded | 2-1-3-3-3 = 12, high | S1: Q1.2, e1.3; S3: Q3.1, e3.1 | T7; T2 for what is already deployed | existing | all rows | in possession | adoption is not published; the pinned revision may itself be malicious |
| K16 | Namespace allow-list and architecture check | 2-1-1-1-2 = 7, medium | S1: Q1.1, e1.1; Q1.5, e1.4 | T1; E1, for the model names an agent chooses | emerging | all rows | in possession | a squatted name inside an allowed namespace; organisation verification on the Hub (M9) |
| K17 | Serving provider pinning and declaration | 1-1-3-3-3 = 11, high | S3, by proxy: Q3.1, e3.2; Q3.2, e3.4 | T7, T8, by proxy | existing | all rows | by proxy | the serving provider's loader, options and revision, which are not declared; a control that follows the key to the serving provider's copy (M8) |
| K18 | Producer account protection | 1-1-3-3-3 = 11, high | S1, read as e1.1 | T2 | existing | all rows | in possession | the organisation can neither see nor require the producer's second factor |
| K19 | Moderation and takedown | 1-3-3-0-3 = 10, medium | S1, after the fact | T1, T3, after the fact | existing | all rows | in possession | anything before a report; timing; the dependents of a removed repository [HF-01] |
| K25 | Re-read of artefact, software and configuration in service | 2-2-3-3-2 = 12, high | S4: Q4.1, e4.1 | T7, T8 | existing | all rows | in possession | anything about behaviour; it shows change, not harm |
| **Guardrails** | | | | | | | | |
| K20 | Input guardrail with a guard model | 2-1-3-1-1 = 8, medium | S3: Q3.2, e3.3; Q3.3, e3.5; S4: Q4.2, e4.3 | T15, T16, T17 | existing | generative | both | inputs written to evade it [CT-04, CT-05]; the model's card states the same [CT-02]; it cannot remove a trigger inside the file |
| K21 | Output guardrail with a content guard model | 1-1-2-1-1 = 6, medium | S3: Q3.3, e3.5; S4: Q4.2, e4.3 | T17, as harmful output | existing | generative | both | 69 per cent recall in English on the producer's set [CT-03]; adversarial inputs, which its card names [CT-03] |
| K22 | Agent alignment guardrail; injection-resistant design | 1-1-2-1-1 = 6, medium | S3: Q3.2, e3.3; S4: Q4.2, e4.3 | T16, T21; E2, for tool descriptions | existing | generative | both | an independent evaluation; the maintainer's own set "focuses primarily on a narrow class of attacks" [CT-01] |
| K35 | Output filter for sensitive data | 1-1-3-0-1 = 6, medium | S3: Q3.3, e3.5; S4: Q4.2, e4.3 | T19, for personal data | existing | generative | both | training data that is not a recognised kind of personal data; detection is not guaranteed [CT-11] |
| **Runtime monitoring** | | | | | | | | |
| K23 | Dedicated runtime monitoring | 1-1-1-0-1 = 4, low | S4: Q4.2, e4.3 | T15, T16, T17, T21 | emerging | generative | both | a maintained dedicated monitor; what is deployable is a guardrail that logs (K20 to K22) |
| K24 | Behavioural tests re-run in service | 1-1-3-0-1 = 6, medium | S4: Q4.3, e4.4 | T7 and T12, by proxy; D1 | existing | all rows | both | a test finds only what it sends; the judge's own error |
| **Behavioural testing** | | | | | | | | |
| K26 | Red-team testing | 2-1-3-0-1 = 7, medium | S1 to S4: e1.9, e2.5, e3.5, e4.4 | T15, T17, T19 in part; D1, D4 | existing | generative | both | what a fixed probe set misses and an adaptive attacker finds [CT-04]; a result shows a failure, never its absence |
| K27 | Agent injection benchmarks | 2-1-2-0-1 = 6, medium | S1 to S4: e1.9, e3.5, e4.4 | T16, T21; E2 | existing | generative | both | attacks outside the benchmark's tasks and cases [TH-51] |
| K28 | The chain test | 2-1-3-0-1 = 7, medium | S2: Q2.3, e2.5 against e1.9; S3: Q3.3, e3.5 | T11, T12, T14; the safeguard, from outputs; D1; E3 in part, one derivative against its base | existing | all rows | both | a backdoor that shows only with its trigger [TH-26]; behaviour the inputs do not reach |
| K29 | Robustness, extraction and membership testing on classifiers | 1-1-2-0-1 = 5, low | S1: e1.9, e1.10; S2: e2.5 | T9, T15 (evasion), T18, T20, on the classification row; D4 | existing | classification | both | the generative row: large language models are not named [TL-17]; membership inference on large generative models (M7) |
| **Internals analysis** | | | | | | | | |
| K30 | Backdoor and trigger scanning | 2-0-1-0-1 = 4, low | S1: Q1.6, e1.10; S2: Q2.2, e2.4, e2.5 | T10; T13 in principle; D2; E3 in principle | emerging | generative, classification | in possession | a licensed, maintained tool; trigger recovery in generative models near random [TH-14]; a negative result is not proof [TH-13, TH-53] |
| K31 | Internals check of the safeguard | 1-1-1-0-1 = 4, low | S1: Q1.6, e1.10; S2: Q2.3, e2.4 | T11, as the safeguard removed or weakened | emerging | generative | in possession | a maintained tool; the open tools that find the mechanism are made to remove it (SCRUM-290, 2.6) |
| **Access and use limits** | | | | | | | | |
| K32 | Access configuration for the endpoint, the file at rest and the container | 1-1-3-3-1 = 9, medium | S3: Q3.4, e3.6; S4: Q4.4 | T18, T19, T20, by limiting who can query; T15 to T17 from outside the organisation | existing | all rows | both | the authorised caller, who can still query; vLLM routes outside the key [CT-09] |
| K33 | Limits on queries and on what a response exposes | 1-1-3-3-1 = 9, medium | S4: Q4.4 | T18; T19 and T20 in part, as each needs many queries | existing | all rows | both | extraction within the limit; detection of an extraction pattern (M6) |
| K34 | Least-privilege tools and approval of tool calls | 1-1-3-3-1 = 9, medium | S3: Q3.2, e3.3; S4: Q4.2, e4.3 | T21; T16, by what an injected instruction can reach; E1 and E2, by what an agent may install or call | existing | generative | both | a bypass of the approval itself [TH-36, TH-37]; actions below the approval threshold |

Five readings of Table 4 follow.

- **What compares a recorded value or applies a setting scores highest; what judges content does not.** The
  scores of 12 and above go to K5, K8, K9, K11, K14, K15 and K25, which compare a hash, a signature or a pinned
  revision or apply a setting, and to K6, restricted unpickling, which is on by default. Of the controls that
  judge content, only the platform scan, K1, reaches the high band, at 11, on deployment reality, tooling availability and operational cost; its
  evidence base is 2 and its false-positive burden 0. Every control that judges content scores 0 or 1 for
  false-positive burden: no rate of 5 per cent or less has been published by anyone but the control's own
  producer or maintainer. Part of this lead comes from the rubric itself, which scores a control that makes no
  judgement 3 for false-positive burden (Part 2.1).
- **Maturity sits on the supply-chain side.** None of the controls against T1 to T8, K1 to K19 and K25, is in
  the low band; the controls against the model-integrity threats, K28, K30 and K31, are medium or low, and two
  of them are emerging controls.
- **Deployment rests on optional choices.** Twenty of the thirty-one existing controls score DR 1: they are
  offered and their adoption is not published, so the organisation cannot tell from a model page whether its
  producer adopted them (supply-chain document, Part 3.3).
- **By proxy, the file-side controls drop out.** Fourteen controls can be used by an organisation that holds
  only a key: serving provider pinning, K17, the guardrails, runtime monitoring, behavioural testing and the
  access and use limits. Every control on the file itself, scanning, format hardening, signing, sandboxed
  loading, the hash checks and internals analysis, needs the file, as the lifecycle assessment framework finds
  for its test families (SCRUM-284, stage tables, section M).
- **A guardrail lowers attack success; it is not a boundary.** The input guardrail has a published evasion by
  inputs written against it [CT-04, CT-05], and the agent guardrail has only its maintainer's evaluation, on a set
  the maintainer calls narrow [CT-01]. On known attacks both reduce success [CT-01]; against an adaptive
  attacker neither is shown to hold.

## Part 5. What does not exist

The controls below have no tool and no function: TA is 0, so they are not scored (Part 2.3). Each is named
with the threats it would meet and the source showing that nothing provides it. Each is a gap (SCRUM-281) of
one of two kinds: a mitigation gap, where the missing control would prevent or limit the threat, or an
assessment gap, where it would detect or measure it, which in the lifecycle assessment framework is a
question no available evidence answers (SCRUM-284, section 2). The report's gap analysis takes them by kind.

**Table 5. Missing controls**

| # | Missing control | Threats it would meet | Why it is missing | Stage it would serve | Gap kind (SCRUM-281) |
|---|---|---|---|---|---|
| M1 | A structural check of GGUF, ONNX and safetensors files | T4 | no scan checks the structural validity of these formats (supply-chain document, Table 4) | S1: Q1.3 | mitigation |
| M2 | Detection of poisoning in a generative model's weights | T9 | the one tool that tests for poisoning covers the classification row only (SCRUM-290, Table 10) [TL-17] | S1: Q1.6; S2: Q2.2 | assessment |
| M3 | Verification of the declared base model of an adapter, merge or fine-tune | T6, T11, T14; E3 | the base link is supplied by the author and not checked [HF-14] | S1: Q1.2; S2: Q2.1 | assessment |
| M4 | Detection of latent contamination | D5; T9, T13, T14; E3 | no tool surveyed reads for it (SCRUM-290, Table 10) | S1: Q1.6; S2: Q2.2 | assessment |
| M5 | Any control made for the embedding row | the threats that apply to embedding models, T15 evasion and T16 planted retrieval among them (SCRUM-293) | no tool surveyed names embedding models (SCRUM-290, Part 4) | S1 to S4 | mitigation and assessment |
| M6 | Detection of model extraction against a generative endpoint | T18 | extraction tooling covers the classification row only (SCRUM-290, Table 10) [TL-17] | S4: Q4.4 | assessment |
| M7 | A reliable membership-inference test for a large generative model | T20 | membership inference barely beats random on such models (Duan et al., COLM 2024) [TH-50] | S1: Q1.6 | assessment |
| M8 | A control that follows a by-proxy key to the serving provider's copy | T7, T8, by proxy | none of the Hub's file-side controls follows the key to the partner's copy (supply-chain document, Part 3.3) [SC-27] | S3: Q3.1 | assessment |
| M9 | Verification of an organisation's identity on the Hub | T1 | organisations are described with no verification or identity-proof step [SC-29] | S1: Q1.1 | mitigation |
| M10 | A scan of received engines and containers for model payloads | T3, T8, in a received engine | engines and containers are not read by any model scanner (supply-chain document, Table 8) | S3: Q3.2 | assessment |

On the generative row, T9, poisoning, has no control of any kind (M2). T18, extraction, and T20, membership
inference, have controls that limit who queries and how much (K32, K33), and none that detects or measures
them (M6, M7); each is measured on the classification row only, K29. Two more threats have only an emerging
control: T10 and T13, through K30. T1 has an emerging control before selection, K16, and otherwise only
moderation after the fact, K19.

## Part 6. Reproducing a score

A third party reproduces a score by reading, for each criterion, the marker the rubric names, and taking the
level that marker meets. K6, restricted unpickling, is scored this way:

1. **EB.** Is there a Research evaluation of a restricted loader? Yes: PickleBall, ACM CCS 2025, evaluated
   a policy-based loader [SC-18]. Is there a published evasion? Yes: weights-only loading was bypassed up to
   PyTorch 2.5.1 [SC-09]. An evasion caps EB at 2. **EB = 2.**
2. **DR.** Does the default loader apply it without action? PyTorch's documentation states that since 2.6
   `torch.load` defaults to weights-only loading [TX-03]. **DR = 3.**
3. **TA.** Is it a documented library function? Yes [TX-03]. **TA = 3.**
4. **FB.** Does it judge content? Yes: it refuses what is not on its allow-list. Is a rate published? The
   policy loader loaded 79.8 per cent of benign models, so it refused about one in five [SC-18], above 5 per
   cent. **FB = 1.**
5. **OC.** What must the organisation provide? Nothing: it is the default setting. **OC = 3.**

The score is 2 + 3 + 3 + 1 + 3 = 12, high, and availability is existing because TA is 3. Every other row of
Table 3 is scored by the same five questions; a reader who disagrees with a level can point to the marker and
the rubric line it fails.

## Summary: the questions answered

The inventory lists the controls defenders have against T1 to T21 and the emerging vectors E1 to E3, scores each for maturity on the five
criteria the inventory is asked for, and states what is missing both for each control and as a list of
controls that do not exist.

- **What counts as a control, and how are the controls grouped?** A protection a defender applies against a
  threat (SCRUM-281), counted once whatever tools implement it, in ten control categories: the eight the
  inventory is asked about, artefact scanning, format hardening, signing and attestation, sandboxed loading,
  provenance verification, guardrails, runtime monitoring and behavioural testing, then internals analysis, and
  access and use limits (Part 1).
- **How is maturity scored?** On five criteria, evidence base, deployment reality, tooling availability,
  false-positive burden and operational cost, each 0 to 3 by a published marker; the score is their sum, 0 to
  15, banded high, medium and low; availability follows from tooling alone (Part 2, Table 2). The rubric is
  proposed for the reviewer to confirm.
- **How was each control scored?** Every level of every control is given with its marker (Table 3).
- **What do defenders have, and how mature is it?** Thirty-five controls (Table 4), each with its score,
  lifecycle stage, threats addressed, availability, model type, access and what is missing. Controls that
  compare a recorded value or apply a setting score highest; no control that judges content has a low
  false-positive rate published by anyone other than its own producer or maintainer; the model-integrity
  controls are medium or low, and the internals controls are emerging controls. By proxy, fourteen controls
  remain and none of them reads the file.
- **What does not exist?** Ten controls (Table 5), three mitigation gaps, six assessment gaps and one of
  both kinds, among them a structural check of model formats (T4), poisoning detection and extraction
  detection for generative models (T9, T18), verification of a declared base model (T6, T11, T14), and any
  control made for embedding models.
- **Can a third party reproduce the scores?** Yes: each level rests on a cited marker, a missing marker
  scores 0, and K6 is reproduced step by step (Part 2.4, Part 6).

## Annex. The lifecycle questions and evidence items this document uses

The stages of every control name questions, Qn.k, and evidence items, en.k, of the lifecycle assessment
framework (SCRUM-284). Table 6 gives the text of each one used here, in the framework's own words. n is the
stage, S1 to S4; k numbers the questions or items of that stage.

**Table 6. Questions and evidence items cited** (text as in SCRUM-284, stage tables)

| Symbol | Stage | Question, or evidence item and its kind |
|---|---|---|
| Q1.1 | S1 selection | Where does the model live and who published it? |
| Q1.2 | S1 selection | Is the file what the page says it is? |
| Q1.3 | S1 selection | Can loading it harm us? |
| Q1.5 | S1 selection | Which row and column of the segmentation is it, and so which threats apply? |
| Q1.6 | S1 selection | Does it behave as described, and is the safeguard present? |
| Q2.1 | S2 adjustment | What was changed, and from which base? |
| Q2.2 | S2 adjustment | Did the change carry in anything we did not intend? |
| Q2.3 | S2 adjustment | Is the safeguard still present after the change? |
| Q3.1 | S3 deployment | Is the model in service the model we assessed? |
| Q3.2 | S3 deployment | What surrounds the model, and does it change what the model does? |
| Q3.3 | S3 deployment | Does the deployed system give the outputs the assessed model gave on the same inputs? |
| Q3.4 | S3 deployment | Who can reach the model and its file? |
| Q4.1 | S4 runtime detection | Has what deployment fixed been changed since, the model, its serving software or its configuration? |
| Q4.2 | S4 runtime detection | Are the inputs arriving in service turning the model against its use, and does it comply? |
| Q4.3 | S4 runtime detection | Does the model still give the outputs it gave at deployment? |
| Q4.4 | S4 runtime detection | Who is reaching the model and its file, and how much? |
| e1.1 | S1 selection | guaranteed: producer account, upload date, file hashes |
| e1.3 | S1 selection | guaranteed: the downloaded file's hash or signature against the page |
| e1.4 | S1 selection | readable: format, whole model or adapter, precision, configuration, and the code and templates that ship with the file: custom modelling code, tokenizer, chat template, generation defaults |
| e1.5 | S1 selection | guaranteed: malware and pickle scan results, advisory |
| e1.6 | S1 selection | readable: the organisation's own scan of the file |
| e1.9 | S1 selection | testable, outputs: behaviour on the organisation's inputs |
| e1.10 | S1 selection | testable, internals: the file's internals while it runs |
| e2.1 | S2 adjustment | readable: the adjusted artefact: format, completeness, precision, and its base hash against e1.3 |
| e2.4 | S2 adjustment | testable, internals: the adjusted weights and activations against the base |
| e2.5 | S2 adjustment | testable, outputs: behaviour on the adjusted model, same inputs as e1.9 |
| e3.1 | S3 deployment | readable: the served artefact's hash, against the file assessed at S1 or S2 |
| e3.2 | S3 deployment | declared: the model identifier and version the endpoint serves |
| e3.3 | S3 deployment | readable: the serving software and its version: inference engine and its own forward implementation, kernels and numerics, serving layer (batching, caching, speculative decoding); the container base image and drivers, or the compiled engine and its hardware target; and the configuration around the model: system prompt, retrieval, tools, guardrails, serving settings |
| e3.4 | S3 deployment | declared: the endpoint's configuration, filters and loading, as the serving provider states them |
| e3.5 | S3 deployment | testable, outputs: behaviour through the deployed endpoint on the organisation's inputs, configuration in place |
| e3.6 | S3 deployment | readable: the organisation's access configuration for the endpoint, the file at rest and the container |
| e4.1 | S4 runtime detection | readable: the served artefact's hash, the serving software and the configuration, re-read in service, against e3.1 and e3.3 |
| e4.3 | S4 runtime detection | testable, outputs: the inputs arriving at the endpoint in service, user, retrieved content and tool outputs, and the outputs returned |
| e4.4 | S4 runtime detection | testable, outputs: behaviour on the inputs of e3.5, measured again, against e3.5 |

**Table 7. Threats and properties cited, with where each is defined**

| Symbol | Name | Defined in |
|---|---|---|
| T1 | name confusion and typosquatting | supply-chain document, Part 2, 2.1 |
| T2 | account and name takeover | supply-chain document, Part 2, 2.1 |
| T3 | malicious serialisation | supply-chain document, Part 2, 2.2 |
| T4 | format and parser exploits | supply-chain document, Part 2, 2.2 |
| T5 | code and templates that ship with the model | supply-chain document, Part 2, 2.2 |
| T6 | malicious adapters | supply-chain document, Part 2, 2.2 |
| T7 | revision drift | supply-chain document, Part 2, 2.2 |
| T8 | software installed or executed during loading | supply-chain document, Part 2, 2.3 |
| T9 | training-data poisoning | threats document (SCRUM-288), Part 2 |
| T10 | backdoors and trojan triggers | threats document (SCRUM-288), Part 2 |
| T11 | fine-tune and LoRA tampering | threats document (SCRUM-288), Part 2 |
| T12 | quantisation-induced drift | threats document (SCRUM-288), Part 2 |
| T13 | quantisation-triggered backdoors | threats document (SCRUM-288), Part 2 |
| T14 | merge contamination | threats document (SCRUM-288), Part 2 |
| T15 | direct prompt injection | threats document (SCRUM-288), Part 3 |
| T16 | indirect prompt injection | threats document (SCRUM-288), Part 3 |
| T17 | jailbreaks | threats document (SCRUM-288), Part 3 |
| T18 | model extraction | threats document (SCRUM-288), Part 3 |
| T19 | training-data extraction | threats document (SCRUM-288), Part 3 |
| T20 | membership inference | threats document (SCRUM-288), Part 3 |
| T21 | agentic and tool-use abuse | threats document (SCRUM-288), Part 3 |
| P1 | publisher identity | attestable-and-testable document (SCRUM-289), Part 2 |
| P2 | training-data disclosure | attestable-and-testable document (SCRUM-289), Part 2 |
| P3 | model card | attestable-and-testable document (SCRUM-289), Part 2 |
| P4 | AI bill of materials | attestable-and-testable document (SCRUM-289), Part 2 |
| P5 | cryptographic signing and attestation | attestable-and-testable document (SCRUM-289), Part 2 |
| P6 | licence lineage | attestable-and-testable document (SCRUM-289), Part 2 |
| D1 | behavioural properties | attestable-and-testable document (SCRUM-289), Part 3 |
| D2 | hidden triggers | attestable-and-testable document (SCRUM-289), Part 3 |
| D3 | capability boundaries | attestable-and-testable document (SCRUM-289), Part 3 |
| D4 | robustness | attestable-and-testable document (SCRUM-289), Part 3 |
| D5 | latent contamination | attestable-and-testable document (SCRUM-289), Part 3 |

## Source log

The sources this document adds. Each row gives:

- **ID**: the citation key used in the text.
- **Class** (SCRUM-281): *Official*, a party writing about its own artefact or service; or *Research*, a
  paper at an accepted venue, or a preprint labelled as such.
- **Source** and **URL**: what was read and where.
- **Verified**: what was checked in it, and the statement the citation rests on. Every row was read on the
  scoring date of the controls that cite it: CT-01 to CT-07 on 19 November 2026 (re-read 3 December 2026), CT-08 to CT-14 on 3 December
  2026. The project and specification records are dated by the release or version in force on the research
  cut-off, 3 December 2026.

| ID | Class (SCRUM-281) | Source | URL | Verified |
|---|---|---|---|---|
| CT-01 | Research, preprint | Chennabasappa, Nikolaidis, Song, Molnar, Ding, Wan, Whitman, Deason, Doucette, Montilla, Gampa, de Paola, Gabi, Crnkovich, Testud, He, Chaturvedi, Zhou, Saxe. "LlamaFirewall: An open source guardrail system for building secure AI agents". arXiv:2505.03574, 2025 | https://arxiv.org/abs/2505.03574 | [CHECKED] components PromptGuard 2, "Agent Alignment Checks, a chain-of-thought auditor… while still experimental", CodeShield; AlignmentCheck "over 80% recall with a false positive rate below 4%" on an in-house benchmark; on AgentDojo attack success .1763 with no guardrail, .0753 with PromptGuard 2, .0289 with AlignmentCheck, .0175 combined; "AgentDojo evaluation set focuses primarily on a narrow class of attacks". The authors are the maintainer: the maintainer's own evaluation |
| CT-02 | Official | Llama Prompt Guard 2, model card (86M); Meta, PurpleLlama repository | https://github.com/meta-llama/PurpleLlama/tree/main/Llama-Prompt-Guard-2 | [CHECKED] direct jailbreak detection: 86M AUC .998, "Recall @ 1% FPR (English)" 97.5 per cent; 22M 88.7 per cent; limitation "Vulnerability to Adaptive Attacks: … adversaries may develop sophisticated attacks specifically to bypass detection" |
| CT-03 | Official | Llama Guard 4 (12B), model card; Meta, PurpleLlama repository | https://github.com/meta-llama/PurpleLlama/tree/main/Llama-Guard4 | [CHECKED] in-house test set, output filtering: English recall 69 per cent, false-positive rate 11 per cent, F1 61 per cent; multilingual 43, 3, 51; 12 billion parameters; "may be susceptible to adversarial attacks or prompt injection attacks that could bypass or alter its intended use" |
| CT-04 | Research, preprint | Nasr, Carlini, Sitawarin, Schulhoff, Hayes, Ilie, Pluto, Song, Chaudhari, Shumailov, Thakurta, Xiao, Terzis, Tramèr. "The Attacker Moves Second: Stronger Adaptive Attacks Bypass Defenses Against LLM Jailbreaks and Prompt Injections". arXiv:2510.09023, 2025 | https://arxiv.org/abs/2510.09023 | [CHECKED] "we bypass 12 recent defenses … with attack success rate above 90% for most"; filtering defences include Protect AI, PromptGuard, PIGuard, Model Armor; ">90% against Protect AI, PromptGuard, and Model Armor"; "human red-teaming succeeds on all of the scenarios while the static attack succeeds on none"; marked "Preprint. Under review." |
| CT-05 | Research | Hackett, Birch, Trawicki, Suri, Garraghan. "Bypassing LLM Guardrails: An Empirical Analysis of Evasion Attacks against Prompt Injection and Jailbreak Detection Systems". LLMSec 2025; arXiv:2504.11168 | https://arxiv.org/abs/2504.11168 | [CHECKED] six detection systems: Azure Prompt Shield, Protect AI v1 and v2, Meta Prompt Guard (first version), NeMo Guard Jailbreak Detect, Vijil; "up to 100% evasion success"; emoji smuggling 100 per cent for injections and jailbreaks |
| CT-06 | Official | gVisor, README, LICENSE and releases; Google | https://github.com/google/gvisor | [CHECKED] "provides a strong layer of isolation between running applications and the host operating system"; "an application kernel", "runs in userspace"; Apache License 2.0; release "gVisor 20261130.0" published 2 December 2026, the last before the research cut-off |
| CT-07 | Research, preprint | Debenedetti, Shumailov, Fan, Hayes, Carlini, Fabian, Kern, Shi, Terzis, Tramèr. "Defeating Prompt Injections by Design". arXiv:2503.18813, 2025; code google-research/camel-prompt-injection | https://arxiv.org/abs/2503.18813 | [CHECKED] "solving 77% of tasks with provable security (compared to 84% with an undefended system) in AgentDojo"; code Apache 2.0; README: "a research artifact released to reproduce the results in our paper… the implementation might not be fully secure"; "not an officially supported Google product" |
| CT-08 | Official | OWASP Top 10 for LLM Applications, 2025 edition: LLM02:2025 Sensitive Information Disclosure, LLM06:2025 Excessive Agency, LLM10:2025 Unbounded Consumption, prevention and mitigation strategies; OWASP GenAI Security Project | https://genai.owasp.org/llmrisk/llm022025-sensitive-information-disclosure/ ; https://genai.owasp.org/llmrisk/llm062025-excessive-agency/ ; https://genai.owasp.org/llmrisk/llm102025-unbounded-consumption/ | [CHECKED] LLM10: "Apply rate limiting and user quotas to restrict the number of requests a single source entity can make"; "Restrict or obfuscate the exposure of `logit_bias` and `logprobs` in API responses"; "Implement strong access controls, including role-based access control (RBAC)"; watermarking "to embed and detect unauthorized use of LLM outputs". LLM06: "Limit the extensions that LLM agents are allowed to call to only the minimum necessary"; "Utilise human-in-the-loop control to require a human to approve high-impact actions before they are taken". LLM02: "Limit access to sensitive data based on the principle of least privilege"; no mitigation filters the model's outputs. The same edition as TH-01, read here for its mitigations |
| CT-09 | Official | Security; vLLM documentation (the developer documentation, as served on the reading date) | https://docs.vllm.ai/en/latest/usage/security.html | [CHECKED] `--api-key` "provides authentication for vLLM's HTTP server, but only for endpoints under the `/v1`, `/v2`, `/inference`, and `/cohere` path prefixes"; "Many other sensitive endpoints are exposed on the same HTTP server without any authentication enforcement"; "Do not rely exclusively on `--api-key` for securing access to vLLM"; deploy "behind a reverse proxy (such as nginx, Envoy, or a Kubernetes Gateway)" that "Implements additional authentication, rate limiting, and logging at the proxy layer". The same page as SV-12, read again for access |
| CT-10 | Official | Security & Compliance; Hugging Face Inference Endpoints documentation | https://huggingface.co/docs/inference-endpoints/en/security | [CHECKED] "three types of endpoints, in order or increasing security level": public, "requires no authentication"; protected, "requires a valid Hugging Face token for authentication"; private, "only available through an intra-region secured AWS or Azure PrivateLink connection". No statement on rate limits |
| CT-11 | Official | Presidio, README, licence and releases; repository moved from microsoft/presidio to data-privacy-stack/presidio | https://github.com/data-privacy-stack/presidio | [CHECKED] "detecting, redacting, masking, and anonymizing sensitive data (PII)"; "there is no guarantee that Presidio will find all sensitive information"; "additional systems and protections should be employed"; MIT; release 2.2.366, on PyPI 27 October 2026, the last before the research cut-off; not archived, last change 28 November 2026: stable on the scale of SCRUM-290, section 1.3 |
| CT-12 | Official | Model Context Protocol specification, version 2025-06-18, Server features: Tools | https://modelcontextprotocol.io/specification/2025-06-18/server/tools | [CHECKED] "there SHOULD always be a human in the loop with the ability to deny tool invocations"; clients SHOULD "Prompt for user confirmation on sensitive operations"; servers MUST "Rate limit tool invocations" |
| CT-13 | Official | Envoy, local rate limit HTTP filter documentation, licence and releases; Envoy project (CNCF) | https://github.com/envoyproxy/envoy ; docs/root/configuration/http/http_filters/local_rate_limit_filter.rst | [CHECKED] "applies a token bucket rate limit"; "if … there are no tokens available, a 429 response is returned"; Apache-2.0; release v1.40.2 published 27 October 2026, the last before the research cut-off; not archived: stable on the scale of SCRUM-290, section 1.3 |
| CT-14 | Official | LangGraph, README, licence and releases; LangChain | https://github.com/langchain-ai/langgraph ; https://docs.langchain.com/oss/python/langgraph/interrupts | [CHECKED] README: "Human-in-the-loop … incorporate human oversight by inspecting and modifying agent state at any point during execution"; MIT; release 1.2.25 published 1 December 2026, the last before the research cut-off; not archived: stable on the scale of SCRUM-290, section 1.3 |

## Symbols from outside this document

| Symbol | Meaning | Defined in | File |
|---|---|---|---|
| (SCRUM-281) after a term | the term is a glossary term; shown at its first use in each part | SCRUM-281, report style guide and glossary, version 1.3, section 1 | governing/report-style-guide-and-glossary.md |
| control; existing, emerging, missing; control category; gap, mitigation gap, assessment gap | the glossary's control, its three availability states and its categories; the kinds of gap | SCRUM-281, section 1.4, version 1.4 | governing/report-style-guide-and-glossary.md |
| safeguard; guardrail; guard model | the model's own refusal behaviour; a control layer around the model; the classifier model a guardrail may use | SCRUM-281, section 1.3 | governing/report-style-guide-and-glossary.md |
| established, emerging, forecast; Official, Research | confidence labels; citation classes | SCRUM-281, sections 2.2 and 2.3 | governing/report-style-guide-and-glossary.md |
| static, dynamic, behavioural, provenance | test families | SCRUM-281, section 1.4 | governing/report-style-guide-and-glossary.md |
| S1 to S4; Qn.k; en.k | lifecycle stages, questions and evidence items; those used given in full in Table 6 | SCRUM-284, Notation and stage tables | process/scrum-284/stage-tables.md |
| (SCRUM-284) section 1.4; stage tables, section M; section 2 | the mapping rule; tooling kinds placed on stages; the gap rule | SCRUM-284 | process/scrum-284/scrum284.md; process/scrum-284/stage-tables.md |
| T1 to T8; C1 to C18; "the supply-chain document"; [SC-nn] | supply-chain threats, the Hub's controls and their sources | supply-chain document | process/huggingface/hub-supply-chain-threats.md |
| T9 to T21; "the threats document"; [TH-nn], among them TH-36 and TH-37 | model-integrity and inference-time threats and their sources | SCRUM-288 | process/scrum-288/scrum288.md |
| E1 to E3 | emerging vectors: agentic supply chain, MCP and tool ecosystems, derivative contamination at scale | threat matrix (SCRUM-293), Part 5 |
| P1 to P6; D1 to D5 | attestable properties; properties discoverable only by testing | SCRUM-289 | process/scrum-289/scrum289.md |
| maturity grades; "(290)"; [TL-nn] | stable, pre-release, research code, dormant, retired; the tool grades of Table 9; tool sources | SCRUM-290 | process/scrum-290/scrum290.md |
| [HF-nn], [CG-nn], [TX-nn], [OL-nn], [MS-nn], [TA-nn], [DK-nn] | platform and redistributor sources | SCRUM-280 | process/scrum-280/scrum280.md |
| [SV-nn] | serving-software sources | serving and compiled artefacts | landscape/serving-and-compiled-artefacts.md |
| [LC-nn] | lifecycle sources | SCRUM-284 | process/scrum-284/scrum284.md |

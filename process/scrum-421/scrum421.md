# LuminAI's competitors

Internal. Evaluation date 1 December 2026. Facts from each company's own site, documents and filings; [3P] marks a fact from press or databases.

| Company | Leading product | Owner and funding | Key people | Open source | Academic | What it reads | Model access | Lifecycle | Interpretability | Agents / MCP | ISO 42001 / EU AI Act | Air-gapped | Against LuminAI | They are stronger | LuminAI is stronger | Sources |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **LuminAI (reference)**, Israel | Advisor (pre-deployment model assessment); real-time verification engine (vLLM plugin); regulation assistant | n/a |  | n/a | n/a | Weights and activations, before deployment and at runtime | Weights needed: cannot protect closed, API-only models | Pre-deploy, red team, runtime, governance | Yes: probes on hidden states, attention, routing; weight perturbation | In adaptation | ISO 42001 | Yes |  |  |  | 1. LuminAI product description |
| **Starseer**, US (Knoxville), 2025 (Tier 1, reads internals) | Starseer platform: Scan, Oversee, Enforce. “Stop untrusted AI before it acts.” | Independent. $2M seed, Jul 2025 (Gula Tech Adventures) | Tim Schulz, CEO (ex-Sandia, MITRE; founded Verizon's AI red team). Carl Hurd, CTO (reverse engineering, zero-day research). Advisors: Rob Joyce (ex-NSA), Gary McGraw (BIML) | github.com/starseer-ai: one examples repo (agent attacks and defences). Hugging Face: deliberately backdoored Qwen 2.5 7B demo models, baseline datasets | Advisor Gary McGraw (PhD, Indiana University). Founders: none listed. Papers: none found | Weights and activations, before deployment and at runtime | Both: weights for Model Scan; any endpoint, closed included, at the gateway | Pre-deploy, runtime, governance | Yes: activation analysis and circuit tracing (method undocumented) | Yes | ISO 42001, EU AI Act | Yes | Direct: the closest on every axis | Agent runtime: baselines from the agent's decision-to-action chain, MCP tool calls, blocking at the AI Gateway before the call lands, and decision-level records on one timeline (“a case file, not just an alert”); SOC 2; air-gapped and federal positioning; MSSP packaging; named advisors | Attacks on the model (evasion, poisoning, extraction, MIA); weight perturbation; in-engine vLLM; documented per-rule decisions | 1. [Model Scan: weights, activations, circuit tracing, compliance](https://starseer.ai/ai-model-vulnerability-scan)<br>2. [Open-weight solution, backdoors, drift](https://starseer.ai/solutions/open-weight-models)<br>3. [Runtime from activations](https://starseer.ai/ai-runtime-monitoring)<br>4. [Gateway, deployment, air-gapped](https://starseer.ai/gateway)<br>5. [People, advisors, HQ, founded](https://starseer.ai/about-us)<br>6. [Seed $2M (syndicated release)](https://theaiinsider.tech/2025/07/28/starseer-secures-2m-seed-round-led-by-gula-tech-adventures-to-revolutionize-ai-security-and-transparency/) [3P]<br>7. [GitHub org](https://github.com/starseer-ai)<br>8. [Hugging Face org: backdoored demo models](https://huggingface.co/Starseer)<br>9. [McGraw PhD](https://berryvilleiml.com/team/)<br>10. [Agents: blocking at the AI Gateway](https://starseer.ai/solutions/agent-mcp-management) |
| **Realm Labs**, US (Sunnyvale), 2023 [3P] (Tier 1, reads internals) | RealmGuard, a guardrail for agents, on Deep Neural Inspection. “Stop agents from going rogue.” | Independent. About $5M seed, early 2026 (Crosspoint) [3P]. RSAC 2026 Sandbox finalist | Saurabh Shintre, CEO (AI security lead at Symantec and Splunk; PhD CMU). Akash Mukherjee, Head of Engineering (SLSA at Google, PCC at Apple). Piotr Mardziel, Head of AI (interpretability; ex-TruEra). Backers include Jason Clinton, Paul Kocher, Hugh Thompson | github.com/realmlabs-ai: small repos (LiteLLM guardrail plug-in, attribution dataset). Hugging Face: sparse autoencoders for Qwen 7B | Saurabh Shintre (PhD, Carnegie Mellon); Piotr Mardziel (PhD, Maryland). Papers predate the company (adversarial samples, 2017; BERT interpretability, 2020) | Internal signals at inference (claimed) | Weights, for internal reading (not stated otherwise) | Runtime | Yes in research (neuron attribution and steering on Qwen); product mechanism unpublished | Partial | EU AI Act | Self-hosted | Direct: on the real-time engine | Packaged guardrail model benchmarked against Llama Guard 4 and others; span-level explanations; public playground | Everything before deployment; ISO 42001; vLLM plugin; a documented mechanism | 1. [Deep Neural Inspection](https://realmlabs.ai/technology)<br>2. [RealmGuard, deployment, compliance](https://realmlabs.ai/realmguard)<br>3. [People and backers](https://realmlabs.ai/company)<br>4. [Neuron attribution and steering research](https://realmlabs.ai/resources/chinese-censorship-neurons)<br>5. [HQ, founded, funding (RSAC profile)](https://zeltser.com/media/rsac-2026-sandbox/realm-labs) [3P]<br>6. [GitHub org](https://github.com/realmlabs-ai)<br>7. [Hugging Face: Qwen 7B SAEs](https://huggingface.co/realmlabs-ai)<br>8. [Shintre paper, arXiv 1703.00410](https://arxiv.org/abs/1703.00410) |
| **Goodfire**, US (San Francisco), 2024 (Tier 1, reads internals) | Ember interpretability platform; Beacon runtime monitors with Baseten (Oct 2026) | Independent. About $207M [3P]; $150M Series B at $1.25B, Feb 2026 (B Capital) | Eric Ho, CEO (founded RippleMatch). Tom McGrath, Chief Scientist (founded DeepMind's interpretability team). Dan Balsam, CTO | github.com/goodfire-ai: param-decomp, r1-interpretability (MIT), causalab; SDK archived. Hugging Face: SAEs for Llama 3.3 70B, Llama 3.1 8B, DeepSeek-R1 | Tom McGrath (PhD, Imperial College London); “professors on leave” on the team, unnamed. Papers: Stochastic Parameter Decomposition (2025); Adversarial Examples Are Superposition (2025); about 49 research write-ups | Activations, with probes, at runtime | Weights needed (open models on Baseten) | Runtime (plus model debugging) | Yes: probes, sparse autoencoders, steering; the only one with published latency and recall | Partial | - | No: Baseten only | Direct: on the real-time engine | Research depth; funding; ships through an inference provider; published numbers (under 2% added latency, about 93% recall); also sells beyond language models (life sciences) | Everything before deployment; self-hosted vLLM; runs air-gapped (Goodfire is Baseten only); fully judge-free (Goodfire escalates to an LLM judge); compliance | 1. [Beacon monitors with Baseten](https://www.goodfire.com/blog/goodfire-baseten-partnership)<br>2. [Probe monitors explained](https://www.goodfire.com/blog/probe-monitors-101)<br>3. [Series B $150M at $1.25B](https://www.goodfire.com/blog/our-series-b)<br>4. [Series A, Ember, founders](https://www.goodfire.com/blog/announcing-our-50m-series-a)<br>5. [Latency and recall figures](https://techcrunch.com/?p=3175658) [3P]<br>6. [GitHub org](https://github.com/goodfire-ai)<br>7. [Hugging Face: SAEs](https://huggingface.co/Goodfire)<br>8. [Paper: Stochastic Parameter Decomposition](https://arxiv.org/abs/2506.20790)<br>9. [Research list](https://www.goodfire.com/research)<br>10. [Homepage: LLMs and Life Sciences](https://www.goodfire.com) |
| **HiddenLayer**, US (Austin), 2022 (Tier 2, reads the model file) | HiddenLayer AI Security Platform. “The most comprehensive security platform for AI.” | Independent. About $156M; $100M Series B, Sep 2026 (Delta-v) | Chris “Tito” Sestito, CEO (ex-Cylance threat research). Tanner Burns, Chief Scientist (ex-Cylance). Jim Ballard, COO. Malcolm Harkins, Chief Security & Trust Officer | github.com/hiddenlayerai: mostly SDKs and integrations; ape-taxonomy (prompt-attack taxonomy, CC-BY-ND-4.0); HiddenPickle (pickle disassembler) | None found. Research is published as blog posts, a taxonomy and CVEs; no papers found | Weights, layers and graph before deployment; text at runtime | Both: files for the scanner; runtime model-agnostic | Pre-deploy, red team, runtime, governance | Partial: weight and graph analysis, not activations | Yes | - (ATLAS, OWASP) | Not confirmed | Direct on the Advisor scan; indirect at runtime | Scale; Azure model-catalogue scanner; 10 formats; AIBOM and lineage; disclosed CVEs; coding agents | Reads internals at runtime; weight perturbation; poisoning and MIA attacks; ISO 42001 | 1. [Supply-chain scanner: weights, backdoors](https://hiddenlayer.com/platform/ai-supply-chain-security/)<br>2. [Platform; runtime without weights](https://hiddenlayer.com/platform/)<br>3. [Formats list](https://www.hiddenlayer.com/insight/ai-model-scanner-accelerates-adoption)<br>4. [People](https://hiddenlayer.com/about-us)<br>5. [Series B $100M](https://hiddenlayer.com/news/hiddenlayer-100m-series-b-ai-security)<br>6. [Azure model-catalogue scanning](https://www.hiddenlayer.com/news/hiddenlayer-collaborates-with-microsoft-azure-ai-to-enhance-model-security)<br>7. [GitHub org](https://github.com/hiddenlayerai) |
| **Palo Alto Networks: Prisma AIRS (ex-Protect AI)**, US; Protect AI bought Jul 2025 (Tier 2, reads the model file) | Prisma AIRS 3.0 (Mar 2026): model security, red teaming, runtime, agents | Palo Alto Networks. Protect AI had raised $108.5M [3P]; price not disclosed (press $500M to $700M) | Ian Swanson, Protect AI CEO, now VP Product, Prisma AIRS (ex-AWS, Oracle). Daryan Dehghanpisheh, co-founder, now AI security go-to-market [3P]. Anand Oswal, EVP AI & Network Security | github.com/protectai: modelscan (Apache-2.0, active); llm-guard and rebuff archived; vulnhuntr (AGPL-3.0). Hugging Face: DeBERTa prompt-injection classifiers | None found | Model files and graph before deployment; text at runtime | Both: files for scanning; endpoint at runtime, closed included | Pre-deploy, red team, runtime, governance | Partial: architectural backdoor check (a parallel path in the graph) | Yes | - | Not established | Direct on the Advisor scan; indirect at runtime | About 50 formats; Guardian scans the Hugging Face Hub (4.47M model versions); huntr; firewall channel; 500+ attacks | Trojans from weights and activations; weight perturbation; model attacks; in-engine runtime; ISO 42001 | 1. [Acquisition closed; Swanson's role](https://www.paloaltonetworks.com/company/press/2025/palo-alto-networks-completes-acquisition-of-protect-ai)<br>2. [Model security rules, architectural backdoor](https://docs.paloaltonetworks.com/ai-runtime-security/ai-model-security/ai-supply-chain-security/model-security-to-secure-your-ai-models/understanding-ai-model-security-rules)<br>3. [Supported formats](https://docs.paloaltonetworks.com/ai-runtime-security/ai-model-security/model-security-to-secure-your-ai-models/supported-model-formats)<br>4. [Guardian on the Hugging Face Hub](https://huggingface.co/docs/hub/security-protectai)<br>5. [Prisma AIRS 2.0: agents, 500+ attacks](https://www.paloaltonetworks.com/company/press/2025/palo-alto-networks-secures-the-ai-agent-revolution-with-the-launch-of-prisma-airs-2-0)<br>6. [Price estimates](https://www.securityweek.com/palo-alto-networks-to-acquire-ai-security-firm-protect-ai/) [3P]<br>7. [Founders' roles at Palo Alto](https://www.geekwire.com/2025/tech-moves-protect-ai-founders-get-roles-at-palo-alto-f5-board-chair-to-retire-new-chairguard-hires/) [3P]<br>8. [GitHub org (Protect AI)](https://github.com/protectai)<br>9. [Hugging Face: prompt-injection models](https://huggingface.co/protectai) |
| **Cisco AI Defense (ex-Robust Intelligence)**, US; Robust Intelligence bought Sep 2024 (Tier 2, reads the model file) | Cisco AI Defense; open source from Foundation AI (Model Provenance Kit, Cerberus) | Cisco. Robust Intelligence had raised about $44M [3P]; price not disclosed | Yaron Singer, RI CEO (ex-Harvard professor), now VP AI and security, Foundation AI [3P]. Kojin Oshiba, RI co-founder. Tom Gillis, SVP & GM Infrastructure and Security | The most open of all. github.com/cisco-ai-defense: mcp-scanner, skill-scanner, model-provenance-kit, pickle-fuzzer, a2a-scanner, aibom (Apache-2.0, active). TAP jailbreak code. Hugging Face: Foundation-Sec-8B models | Amin Karbasi, Chief AI Scientist (adjunct professor, Stanford; formerly Yale). Yaron Singer (formerly tenured professor, Harvard). Papers: Tree of Attacks (NeurIPS 2024); Foundation-Sec-8B report (2025) | Model files; weights for provenance only; text at runtime | Both: files or Hugging Face repo for scanning; endpoint otherwise | Pre-deploy, red team, runtime, governance | Partial: weight fingerprints for lineage, not threats | Yes | - (NIST, ATLAS, OWASP) | On-prem; air-gapped not established | Direct on the Advisor scan; indirect at runtime | Network-level enforcement; scans all of Hugging Face; 200+ attacks; distribution | Activation-level analysis; weight perturbation; in-engine runtime; ISO 42001 and EU AI Act | 1. [Data sheet: runtime, scanning, frameworks](https://cisco.com/c/en/us/products/collateral/security/ai-defense/ai-defense-ds.html)<br>2. [Supply-chain scanning, backdoors](https://www.cisco.com/site/us/en/products/security/ai-defense/ai-supply-chain-risk-management/index.html)<br>3. [Model Provenance Kit (weights)](https://blogs.cisco.com/ai/model-provenance-kit)<br>4. [Acquisition of Robust Intelligence](https://blogs.cisco.com/news/fortifying-the-future-of-security-for-ai-cisco-announces-intent-to-acquire-robust-intelligence)<br>5. [Singer's role at Foundation AI](https://siliconangle.com/2026/01/29/cisco-foundation-ai-debuts-agentic-security-tools-protect-autonomous-ai-systems/) [3P]<br>6. [Robust Intelligence funding](https://techcrunch.com/2021/12/09/robust-intelligence-raises-30m-series-b-to-stress-test-ai-models/amp/) [3P]<br>7. [GitHub org: AI Defense](https://github.com/cisco-ai-defense)<br>8. [Hugging Face: Foundation-Sec-8B](https://huggingface.co/fdtn-ai)<br>9. [Karbasi](https://aminkarbasi.github.io/)<br>10. [Paper: Tree of Attacks, NeurIPS 2024](https://arxiv.org/abs/2312.02119) |
| **DeepKeep**, Israel (Tel Aviv), 2021 (Tier 2, reads the model file) | DeepKeep AI Security Platform; leads with AI Firewall. “The AI Security Platform That Builds Trust.” | Independent. $10M seed, May 2024 (Awz) plus EUR 2.5M EIC grant | Rony Ohayon, CEO (founded DriveU). Yossi Altevet, CTO. Ofer Rotberg, VP Product | github.com/deepkeepai: firewall integrations only (MIT). Hugging Face: BenchOverflow dataset | No academic post verified. Papers: BenchOverflow (TMLR 2026); XAI-based deepfake-attack detection (TMLR 2024) | Prompts, responses, tool calls; model files for supply-chain checks | Both: files for scanning; model-agnostic otherwise | Pre-deploy, red team, runtime, governance | Partial: research papers only | Yes | EU AI Act | Yes | Indirect; direct only on file scanning | Breadth; vision models; ISO 27001 and SOC 2; cloud marketplaces; analyst recognition | Activation-level runtime; trojan detection; model attacks; vLLM | 1. [Model scanning](https://www.deepkeep.ai/capabilities/model-scanning)<br>2. [AI Firewall: prompts, responses, tool calls](https://www.deepkeep.ai/capabilities/ai-firewall)<br>3. [People](https://www.deepkeep.ai/about)<br>4. [Seed $10M, founded 2021](https://deepkeep.ai/press/deepkeep-comes-out-of-stealth-to-safeguard-genai-with-ai-native-security-and-trustworthiness)<br>5. [EIC grant](https://deepkeep.ai/press/deepkeep-selected-as-eic-accelerator-winner-europe-bets-on-ai-security)<br>6. [Research papers](https://www.deepkeep.ai/resources/research)<br>7. [GitHub org](https://github.com/deepkeepai)<br>8. [Paper: BenchOverflow, TMLR 2026](https://arxiv.org/abs/2601.08490) |
| **Noma Security**, Israel (Tel Aviv), 2023 [3P] (Tier 2, reads the model file) | Noma Platform; leads with AI-SPM. “Secure AI. Control your agents.” | Independent. $132M [3P]; $100M Series B, Jul 2025 (Evolution Equity) | Niv Braun, CEO (Unit 8200; Verint). Alon Tron, CTO (Unit 8200). Diana Kelley, CISO | github.com/Noma-Security: minor repos, no security tooling | None found | Agent actions; models passing its Hugging Face proxy | Both: files via its proxy; endpoint at runtime | Pre-deploy (proxy), red team, runtime, governance | No | Yes | ISO 42001, EU AI Act | Not established | Indirect; direct on compliance mapping | Agent, MCP and identity breadth; claims over 10% of the Fortune 100 | Catches a poisoned or tampered model that no prompt filter sees (Noma's proxy scans files, not weights); a risk score per request with its evidence (rule, value against threshold, severity, position in the answer) | 1. [AI-DR runtime](https://noma.security/products/ai-dr)<br>2. [Hugging Face proxy scanning](https://noma.security/solutions/ai-supply-chain-security)<br>3. [Compliance mapping](https://noma.security/solutions/ai-compliance)<br>4. [People](https://noma.security/about)<br>5. [Series B $100M, founded](https://www.securityweek.com/noma-security-raises-100-million-for-ai-security-platform/) [3P]<br>6. [GitHub org](https://github.com/Noma-Security) |
| **Lakera (Check Point)**, Switzerland and US, 2021 (Tier 3, text and agents) | Check Point AI Agent Security and AI Red Teaming, in the AI Defense Plane | Check Point, closed Q4 2025, about $190M net cash. Lakera had raised about $30M | David Haber, co-founder and CEO; Mateo Rojas-Carulla and Matthias Kraft, co-founders (roles at Check Point not published). Nadav Zafrir, CEO of Check Point | github.com/lakeraai: all repos archived. Hugging Face: Gandalf and Mosscap prompt-injection datasets; b3 agent-security benchmark | Niklas Pfister, Senior Research Scientist (formerly associate professor, Copenhagen; PhD ETH). Papers: Gandalf the Red (2025); b3 agent benchmark with UK AISI (2025) | Prompts, outputs, tool calls | Endpoint only, closed models included | Red team, runtime, governance | No | Yes | - (OWASP) | Yes | Indirect | Published runtime metrics; closed models; also covers RAG data and agent configuration (posture); Gandalf attack data; Check Point distribution | Catches a poisoned or tampered model that no prompt filter sees; stability under weight perturbation and quantisation-triggered behaviour; many rules from one extraction, no judge model; ISO 42001 | 1. [What is screened; OWASP mapping](https://docs.lakera.ai/docs/agent-security)<br>2. [Self-hosting, air-gapped](https://docs.lakera.ai/docs/selfhosting)<br>3. [Acquisition, founders](https://www.checkpoint.com/press-releases/check-point-acquires-lakera-to-deliver-end-to-end-ai-security-for-enterprises/)<br>4. [Closed, about $190M](https://www.checkpoint.com/press-releases/check-point-software-reports-fourth-quarter-and-2025-full-year-results/)<br>5. [AI Defense Plane](https://www.checkpoint.com/press-releases/check-point-launches-ai-defense-plane-to-secure-the-agentic-enterprise-at-scale/)<br>6. [Series A](https://www.lakera.ai/news/lakera-raises-20m-series-a-to-deliver-real-time-genai-security)<br>7. [Hugging Face: Gandalf and b3 datasets](https://huggingface.co/Lakera)<br>8. [Pfister](https://niklaspfister.github.io)<br>9. [Paper: Gandalf the Red](https://arxiv.org/abs/2501.07927) |
| **Prompt Security (SentinelOne)**, Israel, 2023 [3P] (Tier 3, text and agents) | Prompt Security from SentinelOne: workforce AI, home-grown apps, MCP gateway | SentinelOne, closed Sep 2025: $133.6M cash plus shares (fair value $160.2M). Had raised about $23M | Itamar Golan, co-founder and CEO; GM of Prompt at SentinelOne [3P]. Lior Drihem [3P], co-founder and CTO | github.com/prompt-security: ps-fuzz (prompt fuzzer, MIT, active); clawsec; RAG poisoning proof of concept (AGPL-3.0) | None found | Prompts, responses, MCP traffic | Endpoint only, closed models included | Runtime, governance | No | Yes | - | No: SaaS only, as published | Indirect | Shadow AI; employee use; data-leak prevention; agent permissions (what each agent may access and do); MCP breadth; SentinelOne distribution | Catches a poisoned or tampered model that no prompt filter sees; a risk score per request with its evidence (rule, value against threshold, severity, position in the answer); pre-deployment assessment; air-gapped; compliance | 1. [SentinelOne 10-Q: close and price](https://www.sec.gov/Archives/edgar/data/0001583708/000158370826000055/s-20260731.htm)<br>2. [Product site](https://www.prompt.security/)<br>3. [MCP gateway (search excerpt)](https://www.sentinelone.com/platform/prompt-security-agentic-ai-security/)<br>4. [Founder's post on joining SentinelOne](https://prompt.security/blog/prompt-security-sentinelone-a-new-chapter-begins)<br>5. [Series A](https://prompt.security/press/prompt-security-raises-18m-series-a-to-accelerate-its-mission-to-secure-genai-in-enterprises)<br>6. [GitHub org](https://github.com/prompt-security) |
| **Lasso Security**, Israel (Tel Aviv), 2023 [3P] (Tier 3, text and agents) | Lasso AI Security Platform with Intent Deputy. “Secure AI Agents at Enterprise Scale.” | Independent. Over $37M [3P]; $30M, Sep 2026 (ClearSky) | Elad Schulman, CEO. Ophir Dror, CPO. Lior Ziv, CTO. Yuval Abadi, COO. Board and advisors: Naftali Bennett, Dean Sysman (Axonius) | github.com/lasso-security: mcp-gateway, claude-hooks (MIT) | None found | Prompts, responses, agent behaviour | Endpoint only, closed models included | Red team, runtime, governance | No: “intent” means agent behaviour | Yes | - (NIST, OWASP, MITRE) | Not established | Indirect | Agent intent baselines; CPU-only guardrail | Catches a poisoned or tampered model that no prompt filter sees; a risk score per request with its evidence (rule, value against threshold, severity, position in the answer); ISO 42001 and EU AI Act | 1. [Platform, frameworks](https://www.lasso.security/)<br>2. [Team, board and advisors](https://lasso.security/the-team)<br>3. [$30M round, LEAP](https://siliconangle.com/2026/09/02/lasso-security-launches-cpu-only-ai-guardrail-raises-30m/) [3P]<br>4. [Intent Deputy](https://www.helpnetsecurity.com/2026/02/18/lasso-security-intent-deputy/) [3P]<br>5. [GitHub org](https://github.com/lasso-security) |
| **CalypsoAI (F5)**, US and Ireland, 2018 (Tier 3, text and agents) | F5 AI Guardrails and F5 AI Red Team | F5, closed Sep 2025, $180M. Had raised about $38M | Neil Serebryany, founder (CEO to Aug 2024). Donnchadh Casey, CEO at acquisition. François Locoh-Donou, CEO of F5 | None found (no GitHub organisation) | None found | Prompts, outputs, agent actions | Endpoint only, closed models included | Red team, runtime, governance | No | Yes | EU AI Act | Yes | Indirect; the closest text-layer company on compliance | F5 distribution; regulated-industry templates; 10,000 attacks added a month (claim); closed models | Catches a poisoned or tampered model that no prompt filter sees; a risk score per request with its evidence (rule, value against threshold, severity, position in the answer); ISO 42001 | 1. [Acquisition, $180M, founded 2018](https://www.f5.com/company/news/press-releases/f5-to-acquire-calypsoai-to-bring-advanced-ai-guardrails-to-large-enterprises)<br>2. [Acquisition completed](https://www.f5.com/company/blog/what-are-ai-guardrails)<br>3. [AI Guardrails: scope, air-gapped, compliance](https://www.f5.com/products/ai-guardrails)<br>4. [AI Red Team](https://www.f5.com/products/ai-red-team)<br>5. [CEO appointment](https://www.businesswire.com/news/home/20240806383735/en/CalypsoAI-Appoints-Donnchadh-Casey-as-CEO) [3P] |
| **Mindgard**, UK and US, 2022 (Tier 3, text and agents) | Mindgard platform, red teaming at its core. “Attack-Led Security for AI Systems & Agents.” | Independent. About $42M [3P]; $30M Series A, Aug 2026 (Album VC) | James Brear, CEO (ex-CEO of Swimlane). Peter Garraghan, founder and Chief Science Officer (Lancaster University professor). Aaron Portnoy, CPO | github.com/Mindgard: Burp extension, prompt-injection-studio (AGPL-3.0). CLI on PyPI (MIT), source not public. Hugging Face: evaded prompt-injection dataset | Peter Garraghan, founder (professor, Lancaster); Neeraj Suri, co-founder (distinguished professor, Lancaster). Papers: Bypassing LLM Guardrails (LLMSec 2025); Model Leeching (2023); kNNGuard, an activation-based guardrail (2026) | Behaviour through endpoints (black box) | Endpoint only, closed models included | Red team, governance | Partial: research only (kNNGuard, a guardrail from hidden activations, 2026); the product is black box | Yes | ISO 42001, EU AI Act | Not established | Indirect; direct on compliance evidence | App, agent and MCP attack surface; closed models; services arm | Everything that needs weights or activations | 1. [Black box, no weights; compliance](https://mindgard.ai/ai-red-teaming-pentesting)<br>2. [People](https://mindgard.ai/about)<br>3. [New CEO](https://mindgard.ai/blog/mindgard-appoints-james-brear-as-ceo)<br>4. [Series A $30M](https://www.406ventures.com/news/mindgard-raises-30m-series-a/)<br>5. [GitHub org](https://github.com/Mindgard)<br>6. [Garraghan, Lancaster](https://www.lancaster.ac.uk/security-lancaster/about/people/peter-garraghan)<br>7. [Suri, Lancaster](https://www.lancaster.ac.uk/scc/about-us/people/neeraj-suri)<br>8. [Paper: kNNGuard (hidden activations)](https://arxiv.org/abs/2607.02072) |
| **Pillar Security**, Israel (Miami per one source [3P]), 2023 (Tier 3, text and agents) | Pillar platform. “Securing the Agentic Workforce.” | Vanta agreed to buy it, 9 Nov 2026 (not closed; price not disclosed). $9M seed, Apr 2025 | Dor Sarig and Ziv Karliner, co-founders (its own site gives conflicting CEO titles) | None found (GitHub organisation exists but is empty) | None found | Prompts, responses, tool calls; LLM-based detectors | Endpoint only, closed models included | Red team, runtime, governance | No | Yes | ISO 42001, EU AI Act | Yes | Indirect; direct on compliance | Deployment flexibility; gateway ecosystem; ISO 42001 reports; Vanta distribution after closing | Catches a poisoned or tampered model that no prompt filter sees; a risk score per request with its evidence (rule, value against threshold, severity, position in the answer); judge-free detection (Pillar's detectors are LLMs) | 1. [Deployment; LLM detectors](https://www.pillar.security/platform/deployment)<br>2. [Runtime guardrails](https://www.pillar.security/platform/runtime-guardrails)<br>3. [ISO 42001, EU AI Act reports](https://www.pillar.security/platform/governance-compliance)<br>4. [People](https://www.pillar.security/about)<br>5. [Seed $9M](https://www.pillar.security/blog/pillar-security-raises-9m-to-help-companies-build-and-run-secure-ai-software)<br>6. [Vanta agreement](https://www.vanta.com/resources/vanta-acquires-pillar) |
| **Zenity**, Israel (Tel Aviv), 2021 [3P] (Tier 3, text and agents) | Zenity platform: Surface, Enforce, Protect. “Secure AI Agents Everywhere.” | Independent. $180M to $185M [3P]; $125M Series C, Aug 2026 (Norwest) | Ben Kliger, CEO (ex-Microsoft; Unit 8200). Michael Bargury, CTO (ex-Microsoft; Unit 8200). Tomer Teller, VP Product | github.com/zenitysec: small repos (safe-harbor). powerpwn lives on the CTO's personal account (MIT) | None found | The agent's execution path | Endpoint only: agent platforms, closed models included | Runtime, governance | No | Yes (core) | - (NIST, OWASP, ATLAS) | No: SaaS only, as published | Indirect | Funding; Microsoft, Salesforce and ServiceNow agent integrations; Gartner recognition | Catches a poisoned or tampered model that no prompt filter sees; a risk score per request with its evidence (rule, value against threshold, severity, position in the answer); air-gapped; ISO 42001 and EU AI Act | 1. [What it reads; frameworks](https://zenity.io)<br>2. [Platform modules](https://zenity.io/platform)<br>3. [Compliance](https://www.zenity.io/use-cases/business-needs/compliance/)<br>4. [People, funding timeline](https://www.zenity.io/company)<br>5. [Series C $125M](https://www.securityweek.com/zenity-raises-125-million-in-series-c-funding/) [3P]<br>6. [GitHub org](https://github.com/zenitysec)<br>7. [powerpwn](https://github.com/mbrg/power-pwn) |
| **Planet Nine**, Israel (Tel Aviv), 2021 [3P] (checked, not a competitor) | ORION (malicious and phishing domains); SIRIUS (disinformation campaigns) | Independent. No funding disclosed (“Pre-Funding” [3P]) | Rami Ben Efraim, founder and CEO | None found | None found | Web, DNS and social-media data; software binaries. Not AI models | n/a: does not secure AI models | Not on the AI-model lifecycle | No: “AI introspection” appears once, with no technique | - | - | n/a | Not a competitor: one homepage line on securing AI models, no product behind it | Government and national-security relationships; OSINT and WEBINT | All AI-model security | 1. [Homepage: products, the one AI-model line](https://www.planet-nine.io/)<br>2. [Products and services](https://www.planet-nine.io/products-services/)<br>3. [Founder and CEO](https://www.planet-nine.io/about/)<br>4. [Founded, HQ, funding stage](https://startupim.com/company/planet-nine/raw) [3P]<br>5. [Profile](https://www.startuphub.ai/startups/planet-nine) [3P] |

## Links

**Starseer**
- Official: https://starseer.ai
- Official: https://starseer.ai/about-us
- Product: https://starseer.ai/ai-model-vulnerability-scan
- Product: https://starseer.ai/ai-runtime-monitoring
- Product: https://starseer.ai/gateway
- Product: https://starseer.ai/solutions/open-weight-models
- Product: https://starseer.ai/solutions/agent-mcp-management
- Funding: https://www.businesswire.com/news/home/20250723702068/en
- Third party: https://app.dealroom.co/companies/starseer [3P]

**Realm Labs**
- Official: https://realmlabs.ai
- Official: https://realmlabs.ai/company
- Product: https://realmlabs.ai/realmguard
- Product: https://realmlabs.ai/technology
- Technical: https://realmlabs.ai/resources/chinese-censorship-neurons
- Technical: https://realmlabs.ai/resources/securing-ais-mind
- Technical: https://www.realmlabs.ai/resources/llm-observability
- Third party: https://zeltser.com/media/rsac-2026-sandbox/realm-labs [3P]
- Third party: https://nsfocusglobal.com/rsac-innovation-sandbox-2026-realm-labs/ [3P]
- Third party: https://pitchbook.com/profiles/company/706681-36 [3P]

**Goodfire**
- Official: https://www.goodfire.com
- Product: https://www.goodfire.com/blog/goodfire-baseten-partnership
- Technical: https://www.goodfire.com/blog/probe-monitors-101
- Technical: https://www.goodfire.ai/blog/sae-open-source-announcement
- Technical: https://www.goodfire.ai/papers/understanding-and-steering-llama-3/
- Funding: https://www.goodfire.com/blog/our-series-b
- Funding: https://www.goodfire.com/blog/announcing-our-50m-series-a
- Third party: https://techcrunch.com/?p=3175658 [3P]
- Third party: https://siliconangle.com/2026/02/05/goodfire-raises-150m-funding-enhance-ai-interpretability-platform/ [3P]

**HiddenLayer**
- Official: https://hiddenlayer.com
- Official: https://hiddenlayer.com/company/
- Product: https://hiddenlayer.com/platform/
- Product: https://hiddenlayer.com/platform/ai-supply-chain-security/
- Product: https://hiddenlayer.com/platform/ai-runtime-security/
- Product: https://hiddenlayer.com/platform/ai-attack-simulation/
- Technical: https://www.hiddenlayer.com/insight/ai-model-scanner-accelerates-adoption
- Technical: https://hiddenlayer.com/innovation-hub/shadowgenes-uncovering-model-genealogy/
- Technical: https://arxiv.org/abs/2501.11830
- Funding: https://hiddenlayer.com/company/newsroom/hiddenlayer-raises-series-a-to-safeguard-ai/
- Funding: https://hiddenlayer.com/news/hiddenlayer-100m-series-b-ai-security
- Funding: https://www.hiddenlayer.com/news/hiddenlayer-collaborates-with-microsoft-azure-ai-to-enhance-model-security
- Third party: https://techcrunch.com/2026/09/02/hiddenlayer-nabs-100m-as-enterprises-rush-to-secure-their-ai-deployments/ [3P]
- Third party: https://www.securityweek.com/hiddenlayer-raises-100-million-for-ai-runtime-security/ [3P]
- Third party: https://techcommunity.microsoft.com/t5/ai-ai-platform-blog/hiddenlayer-model-scanner-helps-developers-assess-the-security/ba-p/4140576 [3P]

**Palo Alto Networks, Prisma AIRS (ex-Protect AI)**
- Official: https://www.paloaltonetworks.com/prisma/prisma-ai-runtime-security
- Official: https://protectai.com
- Product: https://www.paloaltonetworks.com/prisma/ai-model-security
- Product: https://www.paloaltonetworks.com/company/press/2025/palo-alto-networks-secures-the-ai-agent-revolution-with-the-launch-of-prisma-airs-2-0
- Technical: https://docs.paloaltonetworks.com/ai-runtime-security/ai-model-security/ai-supply-chain-security/model-security-to-secure-your-ai-models/understanding-ai-model-security-rules
- Technical: https://docs.paloaltonetworks.com/ai-runtime-security/ai-model-security/model-security-to-secure-your-ai-models/supported-model-formats
- Technical: https://github.com/protectai/modelscan
- Technical: https://huggingface.co/docs/hub/security-protectai
- Technical: https://huggingface.co/blog/pai-6-month
- Corporate: https://www.paloaltonetworks.com/company/press/2025/palo-alto-networks-completes-acquisition-of-protect-ai
- Corporate: https://www.sec.gov/Archives/edgar/data/1327567/000132756725000027/panw-20250731.htm
- Corporate: https://www.businesswire.com/news/home/20240801066345/en
- Third party: https://www.securityweek.com/palo-alto-networks-to-acquire-ai-security-firm-protect-ai/ [3P]

**Cisco AI Defense**
- Official: https://www.cisco.com/site/us/en/products/security/ai-defense/index.html
- Product: https://cisco.com/c/en/us/products/collateral/security/ai-defense/ai-defense-ds.html
- Product: https://www.cisco.com/site/us/en/products/security/ai-defense/ai-supply-chain-risk-management/index.html
- Technical: https://blogs.cisco.com/ai/model-provenance-kit
- Technical: https://github.com/cisco-ai-defense/model-provenance-kit
- Technical: https://blogs.cisco.com/ai/hardening-pickle-file-scanners
- Technical: https://blogs.cisco.com/security/ciscos-foundation-ai-advances-ai-supply-chain-security-with-hugging-face
- Corporate: https://blogs.cisco.com/news/fortifying-the-future-of-security-for-ai-cisco-announces-intent-to-acquire-robust-intelligence
- Corporate: https://www.robustintelligence.com/blog-post/announcing-robust-intelligences-30m-series-b
- Third party: https://techcrunch.com/2021/12/09/robust-intelligence-raises-30m-series-b-to-stress-test-ai-models/amp/ [3P]
- Third party: https://www.securityweek.com/cisco-releases-open-source-tool-for-ai-model-provenance/ [3P]

**DeepKeep**
- Official: https://www.deepkeep.ai
- Official: https://www.deepkeep.ai/about
- Product: https://www.deepkeep.ai/capabilities/ai-firewall
- Product: https://www.deepkeep.ai/capabilities/ai-red-teaming
- Product: https://www.deepkeep.ai/capabilities/ai-lens
- Product: https://www.deepkeep.ai/capabilities/ai-agent-scanner
- Product: https://www.deepkeep.ai/capabilities/model-scanning
- Technical: https://www.deepkeep.ai/resources/research
- Technical: https://docs.deepkeep.ai
- Funding: https://deepkeep.ai/press/deepkeep-comes-out-of-stealth-to-safeguard-genai-with-ai-native-security-and-trustworthiness
- Funding: https://deepkeep.ai/press/deepkeep-selected-as-eic-accelerator-winner-europe-bets-on-ai-security
- Funding: https://www.deepkeep.ai/media
- Third party: https://www.securityweek.com/deepkeep-launches-ai-native-security-platform-with-10-million-in-seed-funding/ [3P]
- Third party: https://www.cbinsights.com/company/deepkeep/financials [3P]

**Noma Security**
- Official: https://noma.security
- Official: https://noma.security/about
- Product: https://noma.security/products/ai-dr
- Product: https://noma.security/products/ai-red-teaming
- Product: https://noma.security/solutions/ai-supply-chain-security
- Product: https://noma.security/solutions/ai-compliance
- Third party: https://www.securityweek.com/noma-security-raises-100-million-for-ai-security-platform/ [3P]
- Third party: https://siliconangle.com/2025/07/31/ai-security-startup-noma-security-closes-100m-funding-round/ [3P]

**Lakera (Check Point)**
- Official: https://www.checkpoint.com/ai-security/
- Product: https://www.checkpoint.com/ai-security/ai-red-teaming/
- Product: https://www.checkpoint.com/press-releases/check-point-launches-ai-defense-plane-to-secure-the-agentic-enterprise-at-scale/
- Technical: https://docs.lakera.ai/docs/agent-security
- Technical: https://docs.lakera.ai/docs/selfhosting
- Corporate: https://www.checkpoint.com/press-releases/check-point-acquires-lakera-to-deliver-end-to-end-ai-security-for-enterprises/
- Corporate: https://www.checkpoint.com/press-releases/check-point-software-reports-fourth-quarter-and-2025-full-year-results/
- Corporate: https://www.lakera.ai/news/lakera-raises-20m-series-a-to-deliver-real-time-genai-security
- Third party: https://techcrunch.com/2024/07/24/lakera-which-protects-enterprises-from-llm-vulnerabilities-raises-20m [3P]
- Third party: https://www.helpnetsecurity.com/2026/03/24/check-point-ai-defense-plane/ [3P]

**Prompt Security (SentinelOne)**
- Official: https://www.prompt.security/
- Product: https://www.sentinelone.com/platform/prompt-security-agentic-ai-security/
- Product: https://www.sentinelone.com/platform/securing-ai-prompt/
- Technical: https://github.com/prompt-security
- Corporate: https://www.sec.gov/Archives/edgar/data/0001583708/000158370826000055/s-20260731.htm
- Corporate: https://prompt.security/press/prompt-security-raises-18m-series-a-to-accelerate-its-mission-to-secure-genai-in-enterprises
- Third party: https://techcrunch.com/2024/01/24/prompt-security-wants-to-make-genai-safe-for-the-enterprise [3P]

**Lasso Security**
- Official: https://www.lasso.security/
- Funding: https://www.prnewswire.com/il/news-releases/lasso-security-emerges-from-stealth-with-6-million-seed-funding-to-pioneer-gen-ai-and-advanced-llm-cybersecurity-301993723.html
- Third party: https://siliconangle.com/2026/09/02/lasso-security-launches-cpu-only-ai-guardrail-raises-30m/ [3P]
- Third party: https://www.helpnetsecurity.com/2026/02/18/lasso-security-intent-deputy/ [3P]

**CalypsoAI (F5)**
- Product: https://www.f5.com/products/ai-guardrails
- Product: https://www.f5.com/products/ai-red-team
- Technical: https://docs.nvidia.com/nemo/guardrails/latest/configure-guardrails/guardrail-catalog/third-party/f5-ai-guardrails.md
- Corporate: https://www.f5.com/company/news/press-releases/f5-to-acquire-calypsoai-to-bring-advanced-ai-guardrails-to-large-enterprises
- Corporate: https://www.f5.com/company/blog/what-are-ai-guardrails
- Corporate: https://www.sec.gov/Archives/edgar/data/0001048695/000104869526000077/ffiv-20260930.htm
- Third party: https://www.helpnetsecurity.com/2023/06/27/calypsoai-funding/ [3P]

**Mindgard**
- Official: https://mindgard.ai
- Official: https://mindgard.ai/about-us
- Product: https://mindgard.ai/ai-red-teaming-pentesting
- Funding: https://www.406ventures.com/news/mindgard-raises-30m-series-a/
- Funding: https://www.lancaster.ac.uk/dsi/about-us/news/lancaster-spinout-mindgard-raises-8m-to-revolutionise-ai-security-1
- Third party: https://siliconangle.com/2026/08/13/mindgard-raises-30m-handle-security-ai-models-applications/ [3P]

**Pillar Security**
- Official: https://www.pillar.security
- Official: https://www.pillar.security/about
- Product: https://www.pillar.security/platform/runtime-guardrails
- Product: https://www.pillar.security/platform/red-teaming-risk-detection
- Product: https://www.pillar.security/platform/governance-compliance
- Product: https://www.pillar.security/platform/deployment
- Corporate: https://www.pillar.security/blog/pillar-security-raises-9m-to-help-companies-build-and-run-secure-ai-software
- Corporate: https://www.vanta.com/resources/vanta-acquires-pillar
- Third party: https://www.calcalistech.com/ctechnews/article/hkjzjkjrfl [3P]

**Zenity**
- Official: https://zenity.io
- Official: https://www.zenity.io/company
- Product: https://zenity.io/platform
- Product: https://www.zenity.io/use-cases/business-needs/compliance/
- Third party: https://www.securityweek.com/zenity-raises-125-million-in-series-c-funding/ [3P]
- Third party: https://siliconangle.com/2026/08/03/israeli-startup-zenity-bags-125m-funding-build-security-layer-ai-agents/ [3P]

**Planet Nine (checked, not a competitor)**
- Homepage: products, the one AI-model line: https://www.planet-nine.io/
- Products and services: https://www.planet-nine.io/products-services/
- Founder and CEO: https://www.planet-nine.io/about/
- Founded, HQ, funding stage: https://startupim.com/company/planet-nine/raw [3P]
- Profile: https://www.startuphub.ai/startups/planet-nine [3P]

**Microsoft and CrowdStrike (research, not products)**
- Microsoft: https://www.microsoft.com/en-us/security/blog/2026/02/04/detecting-backdoored-language-models-at-scale/
- Microsoft: https://arxiv.org/abs/2602.03085
- CrowdStrike: https://www.crowdstrike.com/en-us/blog/supply-chain-risk-from-backdoored-lora-models
- CrowdStrike: https://siliconangle.com/2025/04/29/crowdstrike-introduces-new-tools-blocking-malicious-ai-models-data-exfiltration/ [3P]

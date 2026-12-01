# SCRUM-421: competitive landscape on open-model security, strategy

Item folder for SCRUM-421, "[INCD] Add chapter on competitive landscape on Open Models security". Per the item
convention this README is the strategy and `scrum421.md` is the task; `scrum421.html` is its readable build.

## What this item delivers

A summary table of LuminAI's competitors in AI-model security: what each product reads (the model's internals,
the model file, behaviour through inputs and outputs, or only the text and agent actions around the model), its
leading product, owner and funding, key people, open source, academic depth, model access, lifecycle,
interpretability, agents, compliance mapping, air-gapped deployment, and where each side is stronger. LuminAI is
the reference row.

**Internal.** The table compares named companies with LuminAI and says where each is stronger. It is not report
text: anything lifted into the INCD report is rewritten neutrally first (skeleton 11.1 states the commercial
relationship openly).

## Decisions (Natan, 1 December 2026)

1. **A summary table**, not a long INCD-style document.
2. **Fifteen competitors**, three tiers by what the product reads: tier 1 reads internals (Starseer, Realm Labs,
   Goodfire); tier 2 reads the model file (HiddenLayer, Palo Alto Prisma AIRS, Cisco AI Defense, DeepKeep, Noma);
   tier 3 reads text and agent actions (Lakera / Check Point, Prompt Security / SentinelOne, Lasso, CalypsoAI / F5,
   Mindgard, Pillar, Zenity).
3. **Named in the ticket:** RealmLabs and DeepKeep are in. Planet Nine was checked and is shown as a row marked
   "not a competitor" (a cyber-intelligence firm with no AI-model security product). Epos was dropped (a headset
   maker).
4. **Microsoft and CrowdStrike** backdoor-detection work is research, not product; listed as "research to watch".
5. **Direct and indirect:** direct means the same customers, the same kind of product and the same problem;
   indirect means the same customers and problem with another kind of product.

## Method

- **Evaluation date 1 December 2026.** Every company fact was read on that date from the company's own site,
  documentation, press release or filing. Facts the companies do not publish (funding, headquarters, founding
  year, some acquisition prices) come from press or databases and are marked [3P]. A field with no source says
  "not established". No product was run: "not published" is not "does not exist".
- **Sources:** every row ends with numbered sources, each saying what it supports; the page closes with the links
  grouped by company.
- **Open source and academic** were checked on GitHub, Hugging Face, arXiv and university pages.
- **Conflicts between sources** use the company's or the filing's figure; the main ones are funding totals,
  founding years and acquisition prices.

## Open

1. **Dan's review**, as for the other items.
2. **Not established:** who leads Cisco AI Defense; the Lakera founders' roles at Check Point; Pillar's current
   CEO (its own site conflicts).
3. **To watch:** CrowdStrike Falcon AI Model Scanning, said by the press to detect trojaned models, method
   unpublished.
4. **Refresh before external use:** funding and acquisitions move monthly.

## Files

- `scrum421.md`: the table, with sources and links, as markdown.
- `scrum421.html`: the readable build, with a positioning grid, tier filters and a full / compact view.
- `README.md`: this strategy.

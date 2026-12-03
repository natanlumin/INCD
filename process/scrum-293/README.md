# SCRUM-293 (THR-4): the threat × model-type matrix and the emerging outlook, strategy

Item folder for SCRUM-293, THR-4 in the plan (epic SCRUM-266). Per the item convention this README is the strategy and
`scrum293.md` is the task; the HTML is built from the task only. The Jira gives the item to Dan (0.5d). Drafted
by Natan on 3 December 2026 as a **tentative** chapter, so that ADV-2 (SCRUM-294) and THR-5 (SCRUM-295) can
align to it; the scale and every cell are proposed for Dan. Skeleton sections: 4.5 threat × model-type matrix,
4.7 emerging and forecast threats. Wave 3; blocked by THR-2 and THR-3 (both drafted); blocks THR-5 and ADV-2.

## What the Jira asks

The matrix that makes the analysis usable: every threat crossed against every model type and artefact format,
scored for applicability. Plus a short forward view on emerging vectors (agentic supply chain, MCP and tool
ecosystems, derivative contamination at scale).

## Definition of done (acceptance criteria), state on 3 December

| Criterion | Where in `scrum293.md` | State |
|---|---|---|
| Every threat crossed against every model type | Part 2, Table 2: T1 to T21 × the glossary's three rows (generative, classification, embedding), each covering every modality; a modality column says which modalities each cell covers | met, proposed |
| Every threat crossed against every artefact format | Part 3, Table 3: T1 to T21 × four formats and the engine or container column | met, proposed |
| Scored for applicability | Part 1: est, emg, ne, na, the first two the report's confidence labels | proposed for Dan |
| Matrix complete with no unexplained blanks | every cell holds a value; Table 4 gives the basis of every row and the reason for every emg, ne and na; `check293.py` fails on a blank | met |
| Short forward view on the three named vectors | Part 5: E1 agentic supply chain, E2 MCP and tool ecosystems, E3 derivative contamination at scale | met |
| Emerging items separated from established ones and labelled with confidence | Part 5: each vector split into established, emerging and forecast; Table 5; E ids kept apart from T ids | met |
| The matrix is the input inventory for ADV-2; no row leaves it without a classification decision | Part 6: twenty-four rows; T1 to T21 and E1 to E3 all classified in SCRUM-294 (24/24, 3 Dec) | met |
| Dan (0.5d) | the scale and the cells | pending |

Completion check run 3 Dec (`python3 check293.py`): 21 threats and 3 vectors present in every table, 168 threat
cells and 24 vector cells all valued, every EM source logged and cited, no dashes. Repository checks:
`check_terms.py` 0 hits, `check_refs.py` 0 errors.

## Decisions

1. **Two matrices, not a cube.** Threat × model type and threat × format. The use-time threats do not vary by
   format, so a three-way table would be mostly repeated cells. The file kind (adapter, quantised, merged) is
   named in Table 2 where a threat hinges on it, as the glossary treats it: a qualifier, not a type.
2. **The scale reuses the confidence labels.** est and emg are "established" and "emerging" applied to a cell;
   ne and na separate "the evidence stops here" from "the mechanism cannot occur here". A cell never upgrades
   a threat's own label.
3. **T1 to T21 keep their numbers and names.** SCRUM-294, SCRUM-295, the report draft and `governing/ids.md`
   already use them; THR-4 adds cells, not ids. The emerging vectors get new ids, E1 to E3.
4. **Cells follow the owner entries.** Every value is read from the threat's own "applies to" line, label and
   evidence; a threat whose mechanism does not depend on the type (file, repository, loader, endpoint,
   training) is est on every row once established on one; how often it is seen on a type is its status, not
   its applicability. emg where the effect itself varies by type; ne only where the reach is open. No new threat evidence is introduced; the six new
   sources (EM-01 to EM-06) serve the emerging outlook only.
5. **Research cut-off.** Written to 12 October 2026 from the start, moved to 3 December 2026 with the
   whole report; the E3 basis was re-checked on the 3 December pulls (71 per cent) and no cell changed.

## Hand-offs

- **SCRUM-294 (ADV-2):** done 3 Dec: rows E1 to E3 added (E1 theo, E2 demo, E3 theo); completeness 24/24. T1 to T21 need no re-keying. Disputed rows T4, T9, T20 now have their matrix cells as
  evidence.
- **SCRUM-295 (THR-5):** done 3 Dec: E entries on K4, K16, K22, K27, K28, K30, K34 and M3, M4; the "model type" column can be checked against Table 2.
- **5.3 threat-to-control coverage (THR-6):** Table 2 crossed with SCRUM-295, Table 4.
- **Report draft:** 4.5 from Parts 2 to 4, 4.7 from Part 5, through a paste list.

## Files

- `scrum293.md`: the task. `scrum293.html`: its readable build (python-markdown, tables extension).
- `check293.py`: the completion check.
- `README.md`: this strategy.

# SCRUM-294 (ADV-2): classify every threat and adversarial technique through the cycle, strategy

Item folder for SCRUM-294, ADV-2 in the plan. Report sections 2.3 (threat classification and decision
cycle) and Appendix A (threat disposition table). Wave 4; blocked by ADV-1 (SCRUM-283) and THR-4
(SCRUM-293); blocks ADV-3 (SCRUM-302). Natan 0.75d, Dan 0.25d.

`adv2-disposition.html` is the disposition table, published at
https://claude.ai/artifact/YGQLUH5WFXVUMu3pvjQoYd.

## State on 3 December 2026

- 24 of 24 inventory rows carry a disposition, rationale and decision date; zero unclassified. The inventory is
  THR-4's (SCRUM-293, drafted 3 December as a tentative chapter): T1 to T21 unchanged, plus the emerging
  vectors E1 to E3, classified 3 December.
- Dispositions: 9 demonstration and Advisor, 3 Advisor candidate, 6 demonstration (E2 added), 6 theoretical
  only (E1, E3 added).
- Disputed, for Dan: T4, T9, T20, each with a proposed decision and an alternative; THR-4's matrix cells are
  now their evidence (SCRUM-293, Part 6).
- Re-aligned 3 December to THR-4's revision (three model types covering every modality; T15 and T16
  widened to classification and embedding; training-time threats on every row): T9, T15, T16 and T20 updated
  in rationale, needs and tools; no disposition changed, still 24 of 24.
- December refresh (cut-off 3 December 2026): new public items for T1 to T21 and E1 to E3 screened; none
  changes a threat label or a disposition. Two Hub malware reports (blogs) are motivating only (style guide §2.2).
- Dan's signature: pending.

## Done when THR-4 (SCRUM-293) was drafted (3 December 2026), kept for the record

1. **Replace the inventory.** The table uses the register as it stands: T1 to T8 from
   `process/huggingface/hub-supply-chain-threats.md` (Table 6) and T9 to T21 from
   `process/scrum-288/scrum288.md` (Table 3). Re-key every row to THR-4's ids and names.
2. **Classify every new row.** Any THR-4 row or technique without a T1 to T21 counterpart gets a disposition,
   rationale and date; techniques split out of a threat get their own row and their own blackbox or
   whitebox tag.
3. **Re-check the completeness count** against THR-4's total, not against 21.
4. **Re-read the gate against ADV-1 (SCRUM-283).** The four dispositions and the three-condition promotion
   test are proposed here because ADV-1 is not in this repository.
5. Then Dan adjudicates the disputed rows and signs.

Steps 1 to 3 are done: THR-4 kept T1 to T21, so no row was re-keyed; E1 to E3 were added and classified, and
the count is 24. Step 4 waits for ADV-1; step 5 for Dan.

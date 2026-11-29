# PROVEN: UK: NHS capital plans that name the item (any procurement notice: tender, planning, direct award, award)

**Idea.** A published capital plan names an item (a device, an IT system, a vehicle, a building scheme) for the coming year; the body that owns the line then publishes a notice for that item.
**Rule.** If a published NHS capital plan names an item for year Y, expect a notice from the body that owns the line naming the same item between the day the plan was public and the end of year Y (31 March); wider settings add six months or run to today.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** NHS Integrated Care Board joint capital resource use plans 2025/26 (10 plans with named schemes) and three trust / health board capital programmes

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 149 in the file, 149 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 41%: 61 of 149 (95% interval 33% to 49%) |
| Baseline 1: same organisations, random days away from the signal's own window | 25% (organisation level; after the signal: 53%; n=72) |
| Baseline 2: matched organisations without the signal | 0.4% (54 control organisations) |
| Same organisations, same length of time just before the signal | 30% |
| Lift over random days | 2.08 (95% interval 1.33 to 3.26) |
| Lift over matched organisations | 55.91 (95% interval 8.60 to 363.41) |
| Lead time (signal to tender) | median 181.0 days; middle half 63.0 to 343.0; 88% at least 30 days ahead (n=61) |
| Real tenders in scope | 5247; caught 288 (5.5%); missed 4959 |
| Of those in Viran's dataset | 3 in scope, 1 caught |

## What to tune: how long after the end of the budget year we still wait (0 = 31 March of year Y, 183 = six months more, 240 = to today)
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0 | 149 | 26% (39) | 2.9% (151 of 5247) | 1.45 |
| balanced | 183 | 149 | 41% (61) | 5.5% (288 of 5247) | 2.08 |
| wide | 240 | 149 | 44% (66) | 6.4% (334 of 5247) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 149 scoreable signals (need 30)
- PASS **hit rate**: 41%, 95% interval 33% to 49% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.08 (95% interval 1.33 to 3.26) over a baseline of 25%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 55.91 (95% interval 8.60 to 363.41) over a baseline of 0.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 181.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-06-30: before 37% (39 of 106), after 51% (22 of 43)

## Leakage
- Signals with any linked tender: 85. Tender on or before the signal (and none after): 12. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 3 (4.9%). Signals dated by an archive copy or an estimate: 33. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-06-30: before 37% (39 of 106), after 51% (22 of 43). Holds.

## Organisations
- 41 organisations in the signals, 41 found as buyers in the corpus (41 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-05-29: Public Health Wales NHS Trust, Qiagen Rotor-Gene Q machines (UKNHS0131). [source](https://phw.nhs.wales/app/uploads/sites/2/2026/05/5.3-PHW-2025_05_29-Capital-Plan-2025-26.pdf)  
  **Predicted** If a published NHS capital plan names an item for year Y, expect a notice from the body that owns the line naming the same item between the day the plan was public and the end of year Y (31 March); wider settings add six months or run to today. Window closes 2026-09-30.  
  **Happened** 2026-05-07, 343 days later: Public Health Wales NHS Trust, 2526-043-STA-PHW Rotorgene Maintenance. [fts:041672-2026](https://www.find-tender.service.gov.uk/Notice/041672-2026)
- **Saw** 2025-06-03: University Hospitals of Leicester NHS Trust, Managed Equipment Services (UKNHS0014). [source](https://leicesterleicestershireandrutland.icb.nhs.uk/wp-content/uploads/2025/06/2025-26-Joint-Capital-Plan-v-final.pdf)  
  **Predicted** If a published NHS capital plan names an item for year Y, expect a notice from the body that owns the line naming the same item between the day the plan was public and the end of year Y (31 March); wider settings add six months or run to today. Window closes 2026-09-30.  
  **Happened** 2025-08-05, 63 days later: University Hospitals of Leicester NHS Trust, Managed Equipment Service with associated Medical Consumables & Contrast Media for University Hospitals of Leicester NHS Trust. [fts:046115-2025](https://www.find-tender.service.gov.uk/Notice/046115-2025)
- **Saw** 2025-06-03: Leicestershire Partnership NHS Trust, Repurposing of wards (UKNHS0015). [source](https://leicesterleicestershireandrutland.icb.nhs.uk/wp-content/uploads/2025/06/2025-26-Joint-Capital-Plan-v-final.pdf)  
  **Predicted** If a published NHS capital plan names an item for year Y, expect a notice from the body that owns the line naming the same item between the day the plan was public and the end of year Y (31 March); wider settings add six months or run to today. Window closes 2026-09-30.  
  **Happened** 2025-06-25, 22 days later: LEICESTERSHIRE PARTNERSHIP NHS TRUST, The Provision of Adult Eating Disorder Service- PSR Most Suitable Provider. [fts:035019-2025](https://www.find-tender.service.gov.uk/Notice/035019-2025)
- **Saw** 2025-07-15: East Suffolk and North Essex NHS Foundation Trust, Endoscopy unit, Colchester (UKNHS0074). [source](https://suffolkandnortheastessex.icb.nhs.uk/wp-content/uploads/2025/07/Joint-Capital-Resource-Plan-202526.pdf)  
  **Predicted** If a published NHS capital plan names an item for year Y, expect a notice from the body that owns the line naming the same item between the day the plan was public and the end of year Y (31 March); wider settings add six months or run to today. Window closes 2026-09-30.  
  **Happened** 2026-01-12, 181 days later: East Suffolk and North Essex NHS Foundation Trust, The Provision of a Sterile Service & Endoscopy Decontamination Services Management System. [fts:002177-2026](https://www.find-tender.service.gov.uk/Notice/002177-2026)
- **Saw** 2025-09-02: Dorset County Hospital NHS Foundation Trust, Replacement ventilators, theatre equipment, pumps and drills (UKNHS0064). [source](https://nhsdorset.nhs.uk/wp-content/uploads/2025/09/Joint-capital-resource-use-plan-Dorset-2526.pdf)  
  **Predicted** If a published NHS capital plan names an item for year Y, expect a notice from the body that owns the line naming the same item between the day the plan was public and the end of year Y (31 March); wider settings add six months or run to today. Window closes 2026-09-30.  
  **Happened** 2026-09-25, 388 days later: Dorset County Hospital NHS Foundation Trust, Maintenance of T1 Ventilators. [cf:78e4bc16-02e2-48f4-b9d9-248e09c85291](https://www.contractsfinder.service.gov.uk/Notice/78e4bc16-02e2-48f4-b9d9-248e09c85291)

Signals with no tender (false alarms): 2025-06-30 Royal Cornwall Hospitals NHS Trust (UKNHS0001); 2025-08-21 The Robert Jones and Agnes Hunt Orthopaedic Hospital NHS Foundation Trust (UKNHS0057); 2024-11-03 Sheffield Teaching Hospitals NHS Foundation Trust (UKNHS0104).
Tenders with no signal (misses): [fts:112409-2026](https://www.find-tender.service.gov.uk/Notice/112409-2026) 2026-11-27; [fts:112436-2026](https://www.find-tender.service.gov.uk/Notice/112436-2026) 2026-11-27; [fts:112446-2026](https://www.find-tender.service.gov.uk/Notice/112446-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-04-03 to 2026-11-27; plus lab/corpus_extra/w4-budget-lines-uk-tenders.jsonl (7555 tenders). Thresholds: lab/bench.py, top of file.

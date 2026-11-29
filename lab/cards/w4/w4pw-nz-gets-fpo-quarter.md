# PARTIAL: New Zealand: future procurement opportunities, anchored on the indicative release quarter

**Idea.** New Zealand agencies publish a "Future Procurement Opportunity" (FPO) on GETS to warn the market of a tender to come; when the tender is published the agency links it on the FPO page as a related tender.
**Rule.** If an agency publishes a future procurement opportunity with an indicative release quarter, expect the related tender between 90 days before and 180 days after the first day of that quarter.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** GETS (New Zealand Government Electronic Tenders Service), future procurement opportunities

**Verdict: PARTIAL.** fails: complete tender list (only matched tenders exist for this source: no baseline)

| | |
|---|---|
| Signals | 326 in the file, 218 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 35%: 76 of 218 (95% interval 29% to 41%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Placebo: the code in a notice on or before the signal date | 7 of 114 codes ever seen in a notice |
| Lead time (signal to tender) | median 30.5 days; middle half 16.8 to 67.5; 51% at least 30 days ahead (n=76) |
| Real tenders in scope | 111; caught 105 (95%); missed 6 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long after the start of the indicative quarter we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 250 | 29% (72) | 78% (87 of 111) | n/a |
| balanced | 180 | 218 | 35% (76) | 95% (105 of 111) | n/a |
| wide | 365 | 177 | 32% (57) | 95% (105 of 111) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- FAIL **complete tender list**: only matched tenders exist for this source: no baseline
- PASS **enough signals**: 218 scoreable signals (need 30)
- PASS **hit rate**: 35%, 95% interval 29% to 41% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 5 of 108 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: 223 of 326 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 4.6% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 30.5 days (need 30)
- PASS **holds after the cut date**: cut 2025-05-24: before 28% (43 of 152), after 50% (33 of 66)

## Leakage
- Signals with any linked tender: 108. Tender on or before the signal (and none after): 5. Same procedure as the signal: 0. Share not ahead: 4.6%.
- Hits inside 7 days: 8 (10%). Signals dated by an archive copy or an estimate: 326. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 114; already in a notice on or before the signal date: 7; only ever in awards, direct awards or prior notices (no call): 6.

## Out of time
- cut 2025-05-24: before 28% (43 of 152), after 50% (33 of 66). Holds.

## Organisations
- 94 organisations in the signals, 56 found as buyers in the corpus (55 exact name, 0 by name inside name, 1 by key words, 0 by national id); 38 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-02-13: Criminal Cases Review Commission, Specialist Advisory including Investigators, Lawyers, Psychiatrists / Clinical Psychologists, Forensic Scientists and Pathologists and Forensic IT Specialists | 80101500 - Business and corporate management consultation services 80120000 - Le | open Q1 2021 | indicative release Q1 2021 | value $1M -  (23941560). [source](https://www.gets.govt.nz/CCRC/ExternalTenderDetails.htm?id=23941560)  
  **Predicted** If an agency publishes a future procurement opportunity with an indicative release quarter, expect the related tender between 90 days before and 180 days after the first day of that quarter. Window closes 2021-06-30.  
  **Happened** 2021-03-01, 16 days later: Criminal Cases Review Commission, ROI: Specialist Advisory including Investigators, Lawyers, Psychiatrists / Clinical Psychologists, Forensic Scientists and Pathologists and Forensic IT Specialists. [gets-nz:24027981](https://www.gets.govt.nz/CCRC/ExternalTenderDetails.htm?id=24027981)
- **Saw** 2023-02-28: Health New Zealand (Te Whatu Ora), Healthy Homes Initiative | 85000000 - Healthcare Services 86000000 - Education and Training Services | open Q1 2023 | indicative release Q1 2023 | value - | Initial development (27007797). [source](https://web.archive.org/web/20230228001853/https://www.gets.govt.nz/FutureProcurementOpportunitiesIndex.htm)  
  **Predicted** If an agency publishes a future procurement opportunity with an indicative release quarter, expect the related tender between 90 days before and 180 days after the first day of that quarter. Window closes 2023-06-30.  
  **Happened** 2023-03-06, 6 days later: Health New Zealand (Te Whatu Ora), Healthy Homes Initiative Project 30512. [gets-nz:27041233](https://www.gets.govt.nz/HEALTHNZ/ExternalTenderDetails.htm?id=27041233)
- **Saw** 2024-06-15: Pharmaceutical Management Agency, Future Procurement Opportunity (FPO) - Supply of COVID-19 vaccines | 51000000 - Drugs and Pharmaceutical Products | open Q2 2024 | indicative release Q4 2024 | value $50M - $100M | Initial development (29557585). [source](https://www.gets.govt.nz/PHARMAC/ExternalTenderDetails.htm?id=29557585)  
  **Predicted** If an agency publishes a future procurement opportunity with an indicative release quarter, expect the related tender between 90 days before and 180 days after the first day of that quarter. Window closes 2025-03-30.  
  **Happened** 2024-10-17, 124 days later: Pharmaceutical Management Agency, Request for Proposals - Supply of COVID-19 vaccines. [gets-nz:30424986](https://www.gets.govt.nz/PHARMAC/ExternalTenderDetails.htm?id=30424986)
- **Saw** 2025-01-13: Health New Zealand (Te Whatu Ora), RFP-13380 Purchase of Meat, Dairy, Bread, Pantry, Fruit and Vegetables for National in-house Food Services | 50100000 - Nuts and seeds 50110000 - Meat and poultry products 50121500 - Fish 5 | open Q1 2025 | indicative release Q1 2025 | value $50M - $100M | Awaiting approval (30865568). [source](https://web.archive.org/web/20250113173035/https://www.gets.govt.nz/FutureProcurementOpportunitiesIndex.htm)  
  **Predicted** If an agency publishes a future procurement opportunity with an indicative release quarter, expect the related tender between 90 days before and 180 days after the first day of that quarter. Window closes 2025-06-30.  
  **Happened** 2025-02-12, 30 days later: Health New Zealand (Te Whatu Ora), Purchase of Meat, Dairy, Bread, Pantry, Fruit and Vegetables for National in-house Food Services. [gets-nz:31053745](https://www.gets.govt.nz/HEALTHNZ/ExternalTenderDetails.htm?id=31053745)
- **Saw** 2025-02-03: KiwiRail Group, Wellington Metro Upgrade Programme - Procurement Pipeline | 72000000 - Building and Facility Construction and Maintenance Services 78110000  | open Q1 2025 | indicative release Q3 2025 | value $100M + | Initial development (30972786). [source](https://web.archive.org/web/20250203080821/https://www.gets.govt.nz/FutureProcurementOpportunitiesIndex.htm)  
  **Predicted** If an agency publishes a future procurement opportunity with an indicative release quarter, expect the related tender between 90 days before and 180 days after the first day of that quarter. Window closes 2025-12-28.  
  **Happened** 2025-04-10, 66 days later: KiwiRail Group, Regional Rail Lotted Interactive Procurement Opportunity - civil and track design services. [gets-nz:31381852](https://www.gets.govt.nz/KRG/ExternalTenderDetails.htm?id=31381852)

Signals with no tender (false alarms): 2026-06-02 Waipa District Council (34168358); 2022-06-07 HealthSource New Zealand Limited (25854154); 2024-07-24 Health New Zealand (Te Whatu Ora) (29797717).
Tenders with no signal (misses): [gets-nz:34926159](https://www.gets.govt.nz/NZBS/ExternalTenderDetails.htm?id=34926159) 2026-09-14; [gets-nz:32656415](https://www.gets.govt.nz/HEALTHNZ/ExternalTenderDetails.htm?id=32656415) 2025-10-01; [gets-nz:32178867](https://www.gets.govt.nz/PHARMAC/ExternalTenderDetails.htm?id=32178867) 2025-08-04.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-10-05 to 2026-11-27; plus lab/corpus_extra/w4pw-nz-gets-related-tenders.jsonl (119 tenders). Thresholds: lab/bench.py, top of file.

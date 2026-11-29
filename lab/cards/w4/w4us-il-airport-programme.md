# PROVEN: Illinois: IDOT's yearly Proposed Airport Improvement Program -> IDOT's letting item for the same airport work

**Idea.** A state that lets airport contracts itself publishes each July the list of airport projects it means to fund that year, months before each one appears in its own Notice of Letting.
**Rule.** When IDOT's yearly Proposed Airport Improvement Program lists a construction or equipment project at an airport, expect an IDOT letting item (Transportation Bulletin) for that work at that airport within 540 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Illinois Department of Transportation, Proposed Airport Improvement Program (yearly PDF, fiscal years 2022 to 2026)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 270 in the file, 231 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 30%: 70 of 231 (95% interval 25% to 37%) |
| Baseline 1: same organisations, random days away from the signal's own window | 14% (organisation level; after the signal: 30%; n=231) |
| Baseline 2: matched organisations without the signal | 1.5% (11 control organisations) |
| Same organisations, same length of time just before the signal | 18% |
| Lift over random days | 2.16 (95% interval 1.49 to 3.14) |
| Lift over matched organisations | 18.08 (95% interval 6.63 to 49.30) |
| Lead time (signal to tender) | median 303.5 days; middle half 256.0 to 432.0; 100% at least 30 days ahead (n=70) |
| Real tenders in scope | 259; caught 76 (29%); missed 183 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the letting
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 231 | 20% (47) | 20% (53 of 259) | 1.65 |
| balanced | 540 | 231 | 30% (70) | 29% (76 of 259) | 2.16 |
| wide | 730 | 231 | 39% (89) | 40% (104 of 259) | 2.50 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 231 scoreable signals (need 30)
- PASS **hit rate**: 30%, 95% interval 25% to 37% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.16 (95% interval 1.49 to 3.14) over a baseline of 14%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 18.08 (95% interval 6.63 to 49.30) over a baseline of 1.5%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 303.5 days (need 30)
- PASS **holds after the cut date**: cut 2023-07-01: before 33% (54 of 166), after 25% (16 of 65)

## Leakage
- Signals with any linked tender: 99. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-07-01: before 33% (54 of 166), after 25% (16 of 65). Holds.

## Organisations
- 76 organisations in the signals, 69 found as buyers in the corpus (69 exact name, 0 by name inside name, 0 by key words, 0 by national id); 7 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-07-08: ILAV-MV: Mt. Vernon Outland Airport (airport owner; contract let by the Illinois Department of Transportation), Mt. Vernon Outland Airport: * Replace High Intensity Runway Lights (HIRL) on primary runway and replace Medium Intensity Mount Vernon Runway Lights (MIRL) on crosswind runway (IL2022-53). [source](https://idot.illinois.gov/content/dam/soi/en/web/idot/documents/transportation-system/reports/opp/aip/reports/Published%20Version%20FY%202022%20Airport%20Improvement%20Program%207-8-2021.pdf)  
  **Predicted** When IDOT's yearly Proposed Airport Improvement Program lists a construction or equipment project at an airport, expect an IDOT letting item (Transportation Bulletin) for that work at that airport within 540 days. Window closes 2022-12-30.  
  **Happened** 2022-05-06, 302 days later: ILAV-MV: Mt. Vernon Outland Airport (airport owner; contract let by the Illinois Department of Transportation), Replace Medium Intensity Taxiway Lights (MITL) on all taxiways on the airfield. [idot:2022-06-17:08A-MV067](https://webapps1.dot.illinois.gov/WCTB/LbLettingDetail/Index/47e17f06-726a-42d4-8b61-3be2d42f059e)
- **Saw** 2021-07-08: ILAV-SA: Salem-Leckrone Airport (airport owner; contract let by the Illinois Department of Transportation), Salem-Leckrone Airport: Salem Rehabilitate Bituminous Taxiways (IL2022-60). [source](https://idot.illinois.gov/content/dam/soi/en/web/idot/documents/transportation-system/reports/opp/aip/reports/Published%20Version%20FY%202022%20Airport%20Improvement%20Program%207-8-2021.pdf)  
  **Predicted** When IDOT's yearly Proposed Airport Improvement Program lists a construction or equipment project at an airport, expect an IDOT letting item (Transportation Bulletin) for that work at that airport within 540 days. Window closes 2022-12-30.  
  **Happened** 2021-12-10, 155 days later: ILAV-SA: Salem-Leckrone Airport (airport owner; contract let by the Illinois Department of Transportation), Rehabilitate a portion of main bituminous aircraft parking ramp and bituminous taxiway. [idot:2022-01-21:06A-SA035](https://webapps1.dot.illinois.gov/WCTB/LbLettingDetail/Index/9647cca9-4e89-4e58-b7dc-afd23feb0d94)
- **Saw** 2021-07-08: ILAV-FL: Flora Municipal Airport (airport owner; contract let by the Illinois Department of Transportation), Flora Municipal Airport: Apply asphalt preservation treatment and remark Runway 3-21 and other airfield asphalt Flora pavements (IL2022-34). [source](https://idot.illinois.gov/content/dam/soi/en/web/idot/documents/transportation-system/reports/opp/aip/reports/Published%20Version%20FY%202022%20Airport%20Improvement%20Program%207-8-2021.pdf)  
  **Predicted** When IDOT's yearly Proposed Airport Improvement Program lists a construction or equipment project at an airport, expect an IDOT letting item (Transportation Bulletin) for that work at that airport within 540 days. Window closes 2022-12-30.  
  **Happened** 2022-12-09, 519 days later: ILAV-FL: Flora Municipal Airport (airport owner; contract let by the Illinois Department of Transportation), Maintain and Remark Runway 3-21 and other Airfield Pavements. [idot:2023-01-20:02A-FL034](https://webapps1.dot.illinois.gov/WCTB/LbLettingDetail/Index/99f15991-4050-4117-960e-b012f888a553)
- **Saw** 2023-07-01: ILAV-WA: Waukegan National Airport (airport owner; contract let by the Illinois Department of Transportation), Waukegan National Airport: Waukegan Rehabilitate Pavements in South Hangar Area - Phase 2 (IL2024-189). [source](https://idot.illinois.gov/content/dam/soi/en/web/idot/documents/transportation-system/reports/opp/aip/reports/Published%20Version%20FY%202024%20Airport%20Improvement%20Program%207-1-2023.pdf)  
  **Predicted** When IDOT's yearly Proposed Airport Improvement Program lists a construction or equipment project at an airport, expect an IDOT letting item (Transportation Bulletin) for that work at that airport within 540 days. Window closes 2024-12-22.  
  **Happened** 2024-08-09, 405 days later: ILAV-WA: Waukegan National Airport (airport owner; contract let by the Illinois Department of Transportation), Rehabilitate Hangar Pavements in South Hangar Area - Phase 2. [idot:2024-09-20:01A-WA081](https://webapps1.dot.illinois.gov/WCTB/LbLettingDetail/Index/53da31fa-fb6e-4923-8e7f-86d3f9f0a8ec)
- **Saw** 2024-07-01: ILAV-KA: Greater Kankakee Airport (airport owner; contract let by the Illinois Department of Transportation), Greater Kankakee Airport: Kankakee IKK Obstruction Removal (IL2025-243). [source](https://idot.illinois.gov/content/dam/soi/en/web/idot/documents/transportation-system/reports/opp/aip/reports/FY2025%20Annual%20Airport%20Improvement%20Program%207-1-2024.pdf)  
  **Predicted** When IDOT's yearly Proposed Airport Improvement Program lists a construction or equipment project at an airport, expect an IDOT letting item (Transportation Bulletin) for that work at that airport within 540 days. Window closes 2025-12-23.  
  **Happened** 2025-03-14, 256 days later: ILAV-KA: Greater Kankakee Airport (airport owner; contract let by the Illinois Department of Transportation), Obstruction Removal, Phase 1: Runway 4/22 7:1 Sideslopes. [idot:2025-04-25:13A-KA053](https://webapps1.dot.illinois.gov/WCTB/LbLettingDetail/Index/fe525018-7cb6-485a-a179-a954694c85d0)

Signals with no tender (false alarms): 2021-07-08 ILAV-CA: Abraham Lincoln Capital Airport (Springfield) (airport owner; contract let by the Illinois Department of Transportation) (IL2022-1); 2022-07-22 ILAV-WI: Veterans Airport of Southern Illinois (Williamson County) (airport owner; contract let by the Illinois Department of Transportation) (IL2023-91); 2023-07-01 ILAV-SR: St. Louis Regional Airport (Alton) (airport owner; contract let by the Illinois Department of Transportation) (IL2024-183).
Tenders with no signal (misses): [idot:2026-11-06:01A-AU072](https://webapps1.dot.illinois.gov/WCTB/LbLettingDetail/Index/e46f681e-d9d6-470b-8681-93bf2f5b201b) 2026-09-25; [idot:2026-09-18:01A-AU074](https://webapps1.dot.illinois.gov/WCTB/LbLettingDetail/Index/65d994df-81db-4009-9161-3614364e03e7) 2026-08-07; [idot:2026-09-18:02A-AU075](https://webapps1.dot.illinois.gov/WCTB/LbLettingDetail/Index/65d994df-81db-4009-9161-3614364e03e7) 2026-08-07.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-01-24 to 2026-09-25; plus lab/corpus_extra/w4us-il-idot-airport-lettings.jsonl (323 tenders). Thresholds: lab/bench.py, top of file.

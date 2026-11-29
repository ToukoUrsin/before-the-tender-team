# PROVEN: Illinois: IDOT's yearly Proposed Airport Improvement Program, dated by its first archive copy -> IDOT's letting item for the same airport work

**Idea.** A state that lets airport contracts itself publishes each July the list of airport projects it means to fund that year, months before each one appears in its own Notice of Letting.
**Rule.** When IDOT's yearly Proposed Airport Improvement Program lists a construction or equipment project at an airport, expect an IDOT letting item (Transportation Bulletin) for that work at that airport within 540 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Illinois Department of Transportation, Proposed Airport Improvement Program (yearly PDF, fiscal years 2022 to 2025)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 270 in the file, 231 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 31%: 71 of 231 (95% interval 25% to 37%) |
| Baseline 1: same organisations, random days away from the signal's own window | 13% (organisation level; after the signal: 31%; n=231) |
| Baseline 2: matched organisations without the signal | 0.6% (11 control organisations) |
| Same organisations, same length of time just before the signal | 17% |
| Lift over random days | 2.42 (95% interval 1.64 to 3.57) |
| Lift over matched organisations | 37.63 (95% interval 9.01 to 157.12) |
| Lead time (signal to tender) | median 193.0 days; middle half 99.0 to 284.0; 100% at least 30 days ahead (n=71) |
| Real tenders in scope | 258; caught 87 (34%); missed 171 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the letting
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 231 | 27% (62) | 25% (64 of 258) | 2.80 |
| balanced | 540 | 231 | 31% (71) | 34% (87 of 258) | 2.42 |
| wide | 730 | 165 | 39% (64) | 39% (101 of 258) | 2.14 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 231 scoreable signals (need 30)
- PASS **hit rate**: 31%, 95% interval 25% to 37% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.42 (95% interval 1.64 to 3.57) over a baseline of 13%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 37.63 (95% interval 9.01 to 157.12) over a baseline of 0.6%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 193.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-06-10: before 33% (54 of 165), after 26% (17 of 66)

## Leakage
- Signals with any linked tender: 86. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 270. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-06-10: before 33% (54 of 165), after 26% (17 of 66). Holds.

## Organisations
- 76 organisations in the signals, 69 found as buyers in the corpus (69 exact name, 0 by name inside name, 0 by key words, 0 by national id); 7 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-10-25: ILAV-MB: Macomb Municipal Airport (airport owner; contract let by the Illinois Department of Transportation), Macomb Municipal Airport: Macomb * Rehabilitate Runway 9-27 (IL2022-48). [source](http://web.archive.org/web/20211025132614/https://idot.illinois.gov/Assets/uploads/files/Transportation-System/Reports/OP&P/AIP/FY-2022%20Airport%20Improvement%20Program%205-13-2021.pdf)  
  **Predicted** When IDOT's yearly Proposed Airport Improvement Program lists a construction or equipment project at an airport, expect an IDOT letting item (Transportation Bulletin) for that work at that airport within 540 days. Window closes 2023-04-18.  
  **Happened** 2022-05-06, 193 days later: ILAV-MB: Macomb Municipal Airport (airport owner; contract let by the Illinois Department of Transportation), Rehabilitate Runway 9-27. [idot:2022-06-17:10A-MB034](https://webapps1.dot.illinois.gov/WCTB/LbLettingDetail/Index/47e17f06-726a-42d4-8b61-3be2d42f059e)
- **Saw** 2021-10-25: ILAV-FL: Flora Municipal Airport (airport owner; contract let by the Illinois Department of Transportation), Flora Municipal Airport: Apply asphalt preservation treatment and remark Runway 3-21 and other airfield asphalt Flora pavements (IL2022-34). [source](http://web.archive.org/web/20211025132614/https://idot.illinois.gov/Assets/uploads/files/Transportation-System/Reports/OP&P/AIP/FY-2022%20Airport%20Improvement%20Program%205-13-2021.pdf)  
  **Predicted** When IDOT's yearly Proposed Airport Improvement Program lists a construction or equipment project at an airport, expect an IDOT letting item (Transportation Bulletin) for that work at that airport within 540 days. Window closes 2023-04-18.  
  **Happened** 2022-12-09, 410 days later: ILAV-FL: Flora Municipal Airport (airport owner; contract let by the Illinois Department of Transportation), Maintain and Remark Runway 3-21 and other Airfield Pavements. [idot:2023-01-20:02A-FL034](https://webapps1.dot.illinois.gov/WCTB/LbLettingDetail/Index/99f15991-4050-4117-960e-b012f888a553)
- **Saw** 2023-06-29: ILAV-OL: Olney-Noble Airport (airport owner; contract let by the Illinois Department of Transportation), Olney-Noble Airport: Construct row of small box hangar units on backside of T-hangar area. Olney Hangar construction is contingent upon programming of companion State/Local paving project. (IL2023-97). [source](https://idot.illinois.gov/content/dam/soi/en/web/idot/documents/transportation-system/reports/opp/aip/reports/Published%20Version%20FY%202023%20Airport%20Improvement%20Program%207-22-2022.pdf)  
  **Predicted** When IDOT's yearly Proposed Airport Improvement Program lists a construction or equipment project at an airport, expect an IDOT letting item (Transportation Bulletin) for that work at that airport within 540 days. Window closes 2024-12-20.  
  **Happened** 2023-10-06, 99 days later: ILAV-OL: Olney-Noble Airport (airport owner; contract let by the Illinois Department of Transportation), Rehabilitate Aircraft Hangar Access Pavements. [idot:2023-11-17:02A-OL018](https://webapps1.dot.illinois.gov/WCTB/LbLettingDetail/Index/89771424-6569-48fc-861a-6a446617c78e)
- **Saw** 2023-06-29: ILAV-SR: St. Louis Regional Airport (Alton) (airport owner; contract let by the Illinois Department of Transportation), St. Louis Regional Airport (Alton): Reconstruct T-Hangar Taxilanes (West, Ph.2) - Reconstruct bituminous T- Alton hangar taxilane pavements. (TH/4, TH/5) (IL2023-65). [source](https://idot.illinois.gov/content/dam/soi/en/web/idot/documents/transportation-system/reports/opp/aip/reports/Published%20Version%20FY%202023%20Airport%20Improvement%20Program%207-22-2022.pdf)  
  **Predicted** When IDOT's yearly Proposed Airport Improvement Program lists a construction or equipment project at an airport, expect an IDOT letting item (Transportation Bulletin) for that work at that airport within 540 days. Window closes 2024-12-20.  
  **Happened** 2023-08-11, 43 days later: ILAV-SR: St. Louis Regional Airport (Alton) (airport owner; contract let by the Illinois Department of Transportation), Reconstruct bituminous T-hangar taxilane pavements adjacent to the fuel farm area. (TH/2, TH/3, TH/3-1). [idot:2023-09-22:07A-SR096](https://webapps1.dot.illinois.gov/WCTB/LbLettingDetail/Index/e4d3f35d-9a45-4bed-91fa-8b8c732b2703)
- **Saw** 2024-06-10: ILAV-SD: St. Louis Downtown Airport (Cahokia) (airport owner; contract let by the Illinois Department of Transportation), St. Louis Downtown Airport (Cahokia): * Reconstruct Taxiway B, PH 3 SE & Taxiway B1 Intersection. Includes taxiway lighting & signage & Cahokia paved shoulders (IL2024-182). [source](https://idot.illinois.gov/content/dam/soi/en/web/idot/documents/transportation-system/reports/opp/aip/reports/Published%20Version%20FY%202024%20Airport%20Improvement%20Program%207-1-2023.pdf)  
  **Predicted** When IDOT's yearly Proposed Airport Improvement Program lists a construction or equipment project at an airport, expect an IDOT letting item (Transportation Bulletin) for that work at that airport within 540 days. Window closes 2025-12-02.  
  **Happened** 2025-03-14, 277 days later: ILAV-SD: St. Louis Downtown Airport (Cahokia) (airport owner; contract let by the Illinois Department of Transportation), Relocate/Reconstruct Taxiway B, Phase 3: Construct from Taxiway B5 to B7 and B1 Intersection. [idot:2025-04-25:04A-SD064](https://webapps1.dot.illinois.gov/WCTB/LbLettingDetail/Index/fe525018-7cb6-485a-a179-a954694c85d0)

Signals with no tender (false alarms): 2021-10-25 ILAV-CA: Abraham Lincoln Capital Airport (Springfield) (airport owner; contract let by the Illinois Department of Transportation) (IL2022-1); 2023-06-29 ILAV-WI: Veterans Airport of Southern Illinois (Williamson County) (airport owner; contract let by the Illinois Department of Transportation) (IL2023-90); 2024-06-10 ILAV-UN: University of Illinois-Willard Airport (Champaign-Urbana) (airport owner; contract let by the Illinois Department of Transportation) (IL2024-185).
Tenders with no signal (misses): [idot:2026-11-06:01A-AU072](https://webapps1.dot.illinois.gov/WCTB/LbLettingDetail/Index/e46f681e-d9d6-470b-8681-93bf2f5b201b) 2026-09-25; [idot:2026-09-18:01A-AU074](https://webapps1.dot.illinois.gov/WCTB/LbLettingDetail/Index/65d994df-81db-4009-9161-3614364e03e7) 2026-08-07; [idot:2026-09-18:02A-AU075](https://webapps1.dot.illinois.gov/WCTB/LbLettingDetail/Index/65d994df-81db-4009-9161-3614364e03e7) 2026-08-07.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-01-24 to 2026-09-25; plus lab/corpus_extra/w4us-il-idot-airport-lettings.jsonl (323 tenders). Thresholds: lab/bench.py, top of file.

# PARTIAL: UK: NHS capital plans that name the item (open tender notice)

**Idea.** A published capital plan names an item (a device, an IT system, a vehicle, a building scheme) for the coming year; the body that owns the line then publishes a notice for that item.
**Rule.** If a published NHS capital plan names an item for year Y, expect a notice from the body that owns the line naming the same item between the day the plan was public and the end of year Y (31 March); wider settings add six months or run to today.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** NHS Integrated Care Board joint capital resource use plans 2025/26 (10 plans with named schemes) and three trust / health board capital programmes

**Verdict: PARTIAL.** fails: hit rate (11%, 95% interval 7.2% to 18% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.11 (95% interval 0.49 to 2.48) over a baseline of 14%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 149 in the file, 149 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 11%: 17 of 149 (95% interval 7.2% to 18%) |
| Baseline 1: same organisations, random days away from the signal's own window | 14% (organisation level; after the signal: 15%; n=66) |
| Baseline 2: matched organisations without the signal | 1.9% (50 control organisations) |
| Same organisations, same length of time just before the signal | 11% |
| Lift over random days | 1.11 (95% interval 0.49 to 2.48) |
| Lift over matched organisations | 5.30 (95% interval 1.67 to 16.82) |
| Lead time (signal to tender) | median 136.0 days; middle half 92.0 to 348.0; 88% at least 30 days ahead (n=17) |
| Real tenders in scope | 647; caught 61 (9.4%); missed 586 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long after the end of the budget year we still wait (0 = 31 March of year Y, 183 = six months more, 240 = to today)
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0 | 149 | 6.7% (10) | 6.0% (39 of 647) | 1.20 |
| balanced | 183 | 149 | 11% (17) | 9.4% (61 of 647) | 1.11 |
| wide | 240 | 149 | 11% (17) | 10% (67 of 647) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 149 scoreable signals (need 30)
- FAIL **hit rate**: 11%, 95% interval 7.2% to 18% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.11 (95% interval 0.49 to 2.48) over a baseline of 14%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 5.30 (95% interval 1.67 to 16.82) over a baseline of 1.9%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 136.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-06-30: before 7.5% (8 of 106), after 21% (9 of 43)

## Leakage
- Signals with any linked tender: 23. Tender on or before the signal (and none after): 4. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (5.9%). Signals dated by an archive copy or an estimate: 33. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-06-30: before 7.5% (8 of 106), after 21% (9 of 43). Holds.

## Organisations
- 41 organisations in the signals, 41 found as buyers in the corpus (41 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-06-30: Royal Cornwall Hospitals NHS Trust, Front line digitisation (EPR) (UKNHS0002). [source](https://docs.cios.icb.nhs.uk/DocumentsLibrary/NHSCornwallAndIslesOfScilly/Finances/StrategicReportsAndPlans/CIOSJointCapitalPlan2025To2026.pdf)  
  **Predicted** If a published NHS capital plan names an item for year Y, expect a notice from the body that owns the line naming the same item between the day the plan was public and the end of year Y (31 March); wider settings add six months or run to today. Window closes 2026-09-30.  
  **Happened** 2026-08-04, 400 days later: ROYAL CORNWALL HOSPITALS NHS TRUST, Echocardiography Insourcing. [fts:073800-2026](https://www.find-tender.service.gov.uk/Notice/073800-2026)
- **Saw** 2025-07-29: Mid Cheshire Hospitals NHS Foundation Trust, New Hospital Programme (Leighton) (UKNHS0030). [source](https://www.cheshireandmerseyside.nhs.uk/media/g1mjxub3/2526-ics-capital-resource-plan.pdf)  
  **Predicted** If a published NHS capital plan names an item for year Y, expect a notice from the body that owns the line naming the same item between the day the plan was public and the end of year Y (31 March); wider settings add six months or run to today. Window closes 2026-09-30.  
  **Happened** 2025-12-12, 136 days later: MID CHESHIRE HOSPITALS NHS FOUNDATION TRUST, CCDE System for Healthier Futures. [fts:082345-2025](https://www.find-tender.service.gov.uk/Notice/082345-2025)
- **Saw** 2025-08-21: The Shrewsbury and Telford Hospital NHS Trust, Hospital Transformation Programme (UKNHS0048). [source](https://www.shropshiretelfordandwrekin.nhs.uk/wp-content/uploads/NHS-STW-ICS-Capital-Plan-2526.pdf)  
  **Predicted** If a published NHS capital plan names an item for year Y, expect a notice from the body that owns the line naming the same item between the day the plan was public and the end of year Y (31 March); wider settings add six months or run to today. Window closes 2026-09-30.  
  **Happened** 2025-11-21, 92 days later: The Shrewsbury and Telford Hospital NHS Trust, HTP Enabling Project - RSH VIE Compound Works. [fts:076101-2025](https://www.find-tender.service.gov.uk/Notice/076101-2025)
- **Saw** 2025-08-21: The Shrewsbury and Telford Hospital NHS Trust, Modular wards (UKNHS0049). [source](https://www.shropshiretelfordandwrekin.nhs.uk/wp-content/uploads/NHS-STW-ICS-Capital-Plan-2526.pdf)  
  **Predicted** If a published NHS capital plan names an item for year Y, expect a notice from the body that owns the line naming the same item between the day the plan was public and the end of year Y (31 March); wider settings add six months or run to today. Window closes 2026-09-30.  
  **Happened** 2026-08-04, 348 days later: The Shrewsbury and Telford Hospital NHS Trust, Electrical Infrastructure Works for Modular Theatre. [fts:073488-2026](https://www.find-tender.service.gov.uk/Notice/073488-2026)
- **Saw** 2025-09-02: South Western Ambulance Service NHS Foundation Trust, Ambulance fleet replacement and expansion (DCA) (UKNHS0059). [source](https://nhsdorset.nhs.uk/wp-content/uploads/2025/09/Joint-capital-resource-use-plan-Dorset-2526.pdf)  
  **Predicted** If a published NHS capital plan names an item for year Y, expect a notice from the body that owns the line naming the same item between the day the plan was public and the end of year Y (31 March); wider settings add six months or run to today. Window closes 2026-09-30.  
  **Happened** 2025-09-29, 27 days later: South Western Ambulance Service NHS Foundation Trust, South Western Ambulance Service NHS Foundation Trust - Provision of Taxi Services. [fts:060397-2025](https://www.find-tender.service.gov.uk/Notice/060397-2025)

Signals with no tender (false alarms): 2025-06-30 Royal Cornwall Hospitals NHS Trust (UKNHS0001); 2025-08-21 Shropshire Community Health NHS Trust (UKNHS0052); 2024-11-03 Sheffield Teaching Hospitals NHS Foundation Trust (UKNHS0102).
Tenders with no signal (misses): [fts:112566-2026](https://www.find-tender.service.gov.uk/Notice/112566-2026) 2026-11-27; [fts:112813-2026](https://www.find-tender.service.gov.uk/Notice/112813-2026) 2026-11-27; [fts:112323-2026](https://www.find-tender.service.gov.uk/Notice/112323-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-04-03 to 2026-11-27; plus lab/corpus_extra/w4-budget-lines-uk-tenders.jsonl (7555 tenders). Thresholds: lab/bench.py, top of file.

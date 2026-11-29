# DEAD: Scotland: schools rated condition C (poor) or D (bad) in the School Estate Statistics, then a council works or design tender naming the school

**Idea.** Every Scottish school is graded A to D for condition once a year; a school graded poor or bad should be followed by a refurbishment, replacement or design tender of its council that names it.
**Rule.** If a school is graded condition C or D in the yearly School Estate Statistics, expect a works or design tender (CPV 45, 71, 5070, 5071, 4421) of its council that names the school within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Scottish Government, School Estate Statistics, supplementary tables (school level data: condition, suitability, investment plans)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.77, interval 0.43 to 1.36, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 1228 in the file, 417 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 4.6%: 19 of 417 (95% interval 2.9% to 7.0%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.0% (organisation level; after the signal: 4.6%; n=417) |
| Baseline 2: matched organisations without the signal | 0% (9 control organisations) |
| Same organisations, same length of time just before the signal | 4.8% |
| Lift over random days | 0.77 (95% interval 0.43 to 1.36) |
| Lift over matched organisations | 39.00 (95% interval 2.36 to 643.84) |
| Lead time (signal to tender) | median 407.0 days; middle half 57.0 to 561.5; 95% at least 30 days ahead (n=19) |
| Real tenders in scope | 2799; caught 30 (1.1%); missed 2769 |
| Of those in Viran's dataset | 1 in scope, 0 caught |

## What to tune: how bad the school must be (1.0 = condition D only, 0.6 = also condition C with poor suitability, 0 = every C or D)
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 1.0 | 12 | 33% (4) | 0.3% (8 of 2799) | 1.07 |
| balanced | 0.6 | 417 | 4.6% (19) | 1.1% (30 of 2799) | 0.77 |
| wide | 0.0 | 880 | 3.5% (31) | 1.4% (38 of 2799) | 0.80 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 417 scoreable signals (need 30)
- FAIL **hit rate**: 4.6%, 95% interval 2.9% to 7.0% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.77 (95% interval 0.43 to 1.36) over a baseline of 6.0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 39.00 (95% interval 2.36 to 643.84) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 407.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-09-05: before 4.3% (14 of 322), after 5.3% (5 of 95)

## Leakage
- Signals with any linked tender: 35. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-09-05: before 4.3% (14 of 322), after 5.3% (5 of 95). Holds.

## Organisations
- 27 organisations in the signals, 27 found as buyers in the corpus (27 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-09-06: North Lanarkshire Council, Cardinal Newman High School (North Lanarkshire, Secondary): condition C, suitability C, investment plan flag 0 (School Estate Statistics 2022) (SES-2022-8518637). [source](https://www.gov.scot/publications/school-estate-statistics-2022/documents/)  
  **Predicted** If a school is graded condition C or D in the yearly School Estate Statistics, expect a works or design tender (CPV 45, 71, 5070, 5071, 4421) of its council that names the school within 730 days. Window closes 2024-09-05.  
  **Happened** 2022-10-28, 52 days later: North Lanarkshire Council, Cardinal Newman High School, Bellshill - Fire Stopping Works. [pcs:OCT462877](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=OCT462877)
- **Saw** 2023-09-05: The Highland Council, Nairn Academy (Highland, Secondary): condition C, suitability C, investment plan flag 1 (School Estate Statistics 2023) (SES-2023-5153131). [source](https://www.gov.scot/publications/school-estate-statistics-2023/documents/)  
  **Predicted** If a school is graded condition C or D in the yearly School Estate Statistics, expect a works or design tender (CPV 45, 71, 5070, 5071, 4421) of its council that names the school within 730 days. Window closes 2025-09-04.  
  **Happened** 2024-10-16, 407 days later: The Highland Council, Nairn Academy - New School - Clerk of Works. [pcs:OCT516334](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=OCT516334)
- **Saw** 2023-09-05: North Lanarkshire Council, Aitkenhead Primary School (North Lanarkshire, Primary): condition C, suitability C, investment plan flag 0 (School Estate Statistics 2023) (SES-2023-8519323). [source](https://www.gov.scot/publications/school-estate-statistics-2023/documents/)  
  **Predicted** If a school is graded condition C or D in the yearly School Estate Statistics, expect a works or design tender (CPV 45, 71, 5070, 5071, 4421) of its council that names the school within 730 days. Window closes 2025-09-04.  
  **Happened** 2025-03-11, 553 days later: North Lanarkshire Council, Aitkenhead Primary School, Uddingston - Rewire, Fire Stopping and Redecoration. [pcs:MAR525720](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=MAR525720)
- **Saw** 2024-09-10: The Highland Council, Nairn Academy (Highland, Secondary): condition D, suitability C, investment plan flag 1 (School Estate Statistics 2024) (SES-2024-5153131). [source](https://www.gov.scot/publications/school-estate-statistics-2024/documents/)  
  **Predicted** If a school is graded condition C or D in the yearly School Estate Statistics, expect a works or design tender (CPV 45, 71, 5070, 5071, 4421) of its council that names the school within 730 days. Window closes 2026-09-10.  
  **Happened** 2024-10-16, 36 days later: The Highland Council, Nairn Academy - New School - Clerk of Works. [pcs:OCT516334](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=OCT516334)
- **Saw** 2024-09-10: Comhairle nan Eilean Siar, Castlebay School (Na h-Eileanan Siar, Secondary): condition C, suitability D, investment plan flag 0 (School Estate Statistics 2024) (SES-2024-6203132). [source](https://www.gov.scot/publications/school-estate-statistics-2024/documents/)  
  **Predicted** If a school is graded condition C or D in the yearly School Estate Statistics, expect a works or design tender (CPV 45, 71, 5070, 5071, 4421) of its council that names the school within 730 days. Window closes 2026-09-10.  
  **Happened** 2026-05-04, 601 days later: Comhairle nan Eilean Siar, Castlebay School Electrical Upgrading Phase 1. [pcs:MAY555089](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=MAY555089)

Signals with no tender (false alarms): 2021-09-07 Aberdeen City Council (SES-2021-5242126); 2022-09-06 The Highland Council (SES-2022-5127823); 2023-09-05 The Highland Council (SES-2023-5118522).
Tenders with no signal (misses): [pcs:NOV569723](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV569723) 2026-11-27; [fts:112583-2026](https://www.find-tender.service.gov.uk/Notice/112583-2026) 2026-11-27; [pcs:NOV569438](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV569438) 2026-11-24.

Corpus: 4,720,359 notices (2,120,847 calls), 2019-01-03 to 2026-11-27; plus lab/corpus_extra/w4-asset-age-sct-council-notices.jsonl (9961 tenders). Thresholds: lab/bench.py, top of file.

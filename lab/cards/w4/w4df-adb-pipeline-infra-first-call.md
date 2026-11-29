# PARTIAL: ADB: infrastructure project enters the pipeline (first concept-stage document), then the first invitation for bids filed under the project number

**Idea.** Same as the pipeline signal, kept only where the project title holds an infrastructure word (road, water, power, hospital, urban ...) and no finance or policy word: a filter a reader can apply on the day the document appears.
**Rule.** If ADB posts the initial poverty and social analysis of a project whose title names infrastructure, expect an invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 1,095 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** ADB project documents list, type "Initial Poverty and Social Analysis"

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (18 of 141 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.66 (95% interval 1.41 to 1.95) over a baseline of 45%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 383 in the file, 363 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 29%: 105 of 363 (95% interval 24% to 34%) |
| Baseline 1: same organisations, random days away from the signal's own window | 45% (organisation level; after the signal: 75%; n=227) |
| Baseline 2: matched organisations without the signal | 43% (280 control organisations) |
| Same organisations, same length of time just before the signal | 39% |
| Lift over random days | 1.66 (95% interval 1.41 to 1.95) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.74 (95% interval 1.46 to 2.06) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 18 of 154 codes ever seen in a notice |
| Lead time (signal to tender) | median 343.0 days; middle half 116.0 to 722.0; 91% at least 30 days ahead (n=105) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 730 | 379 | 21% (81) | n/a (0 of 0) | 1.42 |
| balanced | 1095 | 363 | 29% (105) | n/a (0 of 0) | 1.66 |
| wide | 1460 | 300 | 33% (99) | n/a (0 of 0) | 2.24 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 363 scoreable signals (need 30)
- PASS **hit rate**: 29%, 95% interval 24% to 34% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 18 of 141 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.66 (95% interval 1.41 to 1.95) over a baseline of 45%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 383 of 383 dates are estimates; scored 30 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 3.5% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 343.0 days (need 30)
- PASS **holds after the cut date**: cut 2021-12-30: before 28% (72 of 254), after 30% (33 of 109)

## Leakage
- Signals with any linked tender: 141. Tender on or before the signal (and none after): 5. Same procedure as the signal: 0. Share not ahead: 3.5%.
- Hits inside 7 days: 3 (2.9%). Signals dated by an archive copy or an estimate: 383. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 154; already in a notice on or before the signal date: 18; only ever in awards, direct awards or prior notices (no call): 13.

## Out of time
- cut 2021-12-30: before 28% (72 of 254), after 30% (33 of 109). Holds.

## Organisations
- 383 organisations in the signals, 243 found as buyers in the corpus (152 exact name, 0 by name inside name, 91 by key words, 0 by national id); 140 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2018-02-08: ADB project 51190-001, ADB posts the first concept-stage document: Disaster Resilience of Public School Infrastructure and Communities Project: Initial Poverty and Social Analysis (51190-001). [source](https://www.adb.org/projects/documents/nep-51190-001-ipsa)  
  **Predicted** If ADB posts the initial poverty and social analysis of a project whose title names infrastructure, expect an invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 1,095 days. Window closes 2021-02-07.  
  **Happened** 2018-06-04, 116 days later: ADB project 51190-001, 51190-001: Loan No. 51190-NEP: Disaster Resilience of Public School Infrastructure and Communities Project [DRSP/CLPIU/074/75-Okhaldhunga-01]. [adb:425826](https://www.adb.org/sites/default/files/tenders/nep51190-okhaldhunga-01-ext-corr.pdf)
- **Saw** 2018-11-04: ADB project 51423-002, ADB posts the first concept-stage document: Vegetable Production and Irrigated Agriculture: Initial Poverty and Social Analysis (51423-002). [source](https://www.adb.org/projects/documents/mon-51423-002-ipsa)  
  **Predicted** If ADB posts the initial poverty and social analysis of a project whose title names infrastructure, expect an invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 1,095 days. Window closes 2021-11-03.  
  **Happened** 2021-06-02, 941 days later: ADB project 51423-002, 51423-002: Loan 3895-MON: Vegetable Production and Irrigated Agriculture Project (CW 1-1). [adb:705276](https://www.adb.org/sites/default/files/tenders/mon3895-cw-1-1.pdf)
- **Saw** 2019-12-19: ADB project 53109-001, ADB posts the first concept-stage document: Irrigation and Drainage Modernization in the Vaksh River Basin Project: Initial Poverty and Social Analysis (53109-001). [source](https://www.adb.org/projects/documents/taj-53109-001-ipsa)  
  **Predicted** If ADB posts the initial poverty and social analysis of a project whose title names infrastructure, expect an invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 1,095 days. Window closes 2022-12-18.  
  **Happened** 2021-12-10, 722 days later: ADB project 53109-001, 53109-001: 53109-TAJ: Climate- and Disaster-Resilient Irrigation and Drainage Modernization in the Vakhsh River Basin Project (GDS5). [adb:756936](https://www.adb.org/sites/default/files/tenders/taj53109-gds-5-ifb.pdf)
- **Saw** 2020-07-03: ADB project 54107-001, ADB posts the first concept-stage document: Electricity Grid Modernization Project: Initial Poverty and Social Analysis (54107-001). [source](https://www.adb.org/projects/documents/nep-54107-001-ipsa)  
  **Predicted** If ADB posts the initial poverty and social analysis of a project whose title names infrastructure, expect an invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 1,095 days. Window closes 2023-07-03.  
  **Happened** 2020-08-07, 35 days later: ADB project 54107-001, 54107-001: 54107-NEP: Electricity Grid Modernization Project [PMD/EGMP/TLUP-077/78-01] D1. [adb:625096](https://www.adb.org/sites/default/files/tenders/nep54107-d1-ifb-ext3.pdf)
- **Saw** 2023-05-25: ADB project 54272-001, ADB posts the first concept-stage document: Climate-Smart Water Management Improvement Project: Initial Poverty and Social Analysis (54272-001). [source](https://www.adb.org/projects/documents/uzb-54272-001-ipsa)  
  **Predicted** If ADB posts the initial poverty and social analysis of a project whose title names infrastructure, expect an invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 1,095 days. Window closes 2026-05-24.  
  **Happened** 2024-05-02, 343 days later: ADB project 54272-001, 54272-001: Project No. 54272-UZB: Climate-Smart Water Management Improvement Project [CSWMP-DB-01]. [adb:964876](https://www.adb.org/sites/default/files/tenders/uzb54272-cswmp-db-01-ifb-original.pdf)

Signals with no tender (false alarms): 2019-12-27 ADB project 38349-029 (38349-029); 2019-05-30 ADB project 52325-001 (52325-001); 2020-08-01 ADB project 54220-001 (54220-001).

Corpus: 4,720,359 notices (2,120,847 calls), 2017-01-06 to 2026-11-27; plus lab/corpus_extra/w4df-adb-notices.jsonl (4856 tenders). Thresholds: lab/bench.py, top of file.

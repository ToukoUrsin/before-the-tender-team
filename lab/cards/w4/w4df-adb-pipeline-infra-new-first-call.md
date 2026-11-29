# PROVEN: ADB: infrastructure project enters the pipeline and its number is not yet on the tender list, then the first invitation for bids filed under the project number

**Idea.** The infrastructure pipeline signal, kept only where the project number has not yet appeared in any ADB invitation for bids on the signal day (the reader checks the public tender list that day).
**Rule.** If ADB posts the initial poverty and social analysis of a project whose title names infrastructure and whose number is not yet in any invitation for bids, expect an invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 1,095 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** ADB project documents list, type "Initial Poverty and Social Analysis"

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 365 in the file, 345 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 27%: 93 of 345 (95% interval 23% to 32%) |
| Baseline 1: same organisations, random days away from the signal's own window | 47% (organisation level; after the signal: 75%; n=207) |
| Baseline 2: matched organisations without the signal | 43% (274 control organisations) |
| Same organisations, same length of time just before the signal | 36% |
| Lift over random days | 1.61 (95% interval 1.36 to 1.89) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.74 (95% interval 1.46 to 2.08) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 136 codes ever seen in a notice |
| Lead time (signal to tender) | median 392.0 days; middle half 127.0 to 723.0; 91% at least 30 days ahead (n=93) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 730 | 361 | 20% (71) | n/a (0 of 0) | 1.46 |
| balanced | 1095 | 345 | 27% (93) | n/a (0 of 0) | 1.61 |
| wide | 1460 | 284 | 31% (87) | n/a (0 of 0) | 1.86 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 345 scoreable signals (need 30)
- PASS **hit rate**: 27%, 95% interval 23% to 32% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 123 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.61 (95% interval 1.36 to 1.89) over a baseline of 47%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 365 of 365 dates are estimates; scored 30 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 392.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-01-22: before 26% (62 of 241), after 30% (31 of 104)

## Leakage
- Signals with any linked tender: 123. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (2.2%). Signals dated by an archive copy or an estimate: 365. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 136; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 13.

## Out of time
- cut 2022-01-22: before 26% (62 of 241), after 30% (31 of 104). Holds.

## Organisations
- 365 organisations in the signals, 225 found as buyers in the corpus (134 exact name, 0 by name inside name, 91 by key words, 0 by national id); 140 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2018-11-04: ADB project 51423-002, ADB posts the first concept-stage document: Vegetable Production and Irrigated Agriculture: Initial Poverty and Social Analysis (51423-002). [source](https://www.adb.org/projects/documents/mon-51423-002-ipsa)  
  **Predicted** If ADB posts the initial poverty and social analysis of a project whose title names infrastructure and whose number is not yet in any invitation for bids, expect an invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 1,095 days. Window closes 2021-11-03.  
  **Happened** 2021-06-02, 941 days later: ADB project 51423-002, 51423-002: Loan 3895-MON: Vegetable Production and Irrigated Agriculture Project (CW 1-1). [adb:705276](https://www.adb.org/sites/default/files/tenders/mon3895-cw-1-1.pdf)
- **Saw** 2019-08-23: ADB project 52195-001, ADB posts the first concept-stage document: Priority River Basins Flood Risk Management Project: Initial Poverty and Social Analysis (52195-001). [source](https://www.adb.org/projects/documents/nep-52195-001-ipsa)  
  **Predicted** If ADB posts the initial poverty and social analysis of a project whose title names infrastructure and whose number is not yet in any invitation for bids, expect an invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 1,095 days. Window closes 2022-08-22.  
  **Happened** 2020-09-18, 392 days later: ADB project 52195-001, 52195-001: 52195-NEP: Priority River Basins Flood Risk Management Project [PRBFRMP/WORKS/MR-Basin/CW-02]. [adb:638056](https://www.adb.org/sites/default/files/tenders/nep52195-cw-02-ifb.pdf)
- **Saw** 2020-07-03: ADB project 54107-001, ADB posts the first concept-stage document: Electricity Grid Modernization Project: Initial Poverty and Social Analysis (54107-001). [source](https://www.adb.org/projects/documents/nep-54107-001-ipsa)  
  **Predicted** If ADB posts the initial poverty and social analysis of a project whose title names infrastructure and whose number is not yet in any invitation for bids, expect an invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 1,095 days. Window closes 2023-07-03.  
  **Happened** 2020-08-07, 35 days later: ADB project 54107-001, 54107-001: 54107-NEP: Electricity Grid Modernization Project [PMD/EGMP/TLUP-077/78-01] D1. [adb:625096](https://www.adb.org/sites/default/files/tenders/nep54107-d1-ifb-ext3.pdf)
- **Saw** 2021-09-02: ADB project 51264-001, ADB posts the first concept-stage document: Central Asia Regional Economic Cooperation Corridors 1, 2, and 6 Connector Road (Kyzylorda–Zhezkazgan) Reconstruction Project: Initial Poverty and Social Analysis (51264-001). [source](https://www.adb.org/projects/documents/kaz-51264-001-ipsa)  
  **Predicted** If ADB posts the initial poverty and social analysis of a project whose title names infrastructure and whose number is not yet in any invitation for bids, expect an invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 1,095 days. Window closes 2024-09-01.  
  **Happened** 2022-01-07, 127 days later: ADB project 51264-001, 51264-001: 51264-001: Central Asia Regional Economic Cooperation Corridors 1, 2, and 6 Connector Road (Kyzylorda–Zhezkazgan) Reconstruction Project. [adb:762876](https://www.adb.org/sites/default/files/tenders/kaz51264-kyzh-cw-ocb-01-ifb-ext2.pdf)
- **Saw** 2023-07-29: ADB project 56007-001, ADB posts the first concept-stage document: Sustainable Highlands Region Core Road Network Project: Initial Poverty and Social Analysis (56007-001). [source](https://www.adb.org/projects/documents/png-56007-001-ipsa)  
  **Predicted** If ADB posts the initial poverty and social analysis of a project whose title names infrastructure and whose number is not yet in any invitation for bids, expect an invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 1,095 days. Window closes 2026-07-28.  
  **Happened** 2025-07-21, 723 days later: ADB project 56007-001, 56007-001: Loan No. 4569/4570-PNG: Sustainable Highlands Region Core Road Network Project (SHRCRNP) [NPC 2024-58] [Corrigendum 2]. [adb:1069646](https://www.adb.org/sites/default/files/tenders/png-56007-adb-updated-ifb-ak-jul25-2nd-ext.pdf)

Signals with no tender (false alarms): 2019-12-27 ADB project 38349-029 (38349-029); 2019-09-01 ADB project 52329-001 (52329-001); 2023-05-27 ADB project 54224-001 (54224-001).

Corpus: 4,720,359 notices (2,120,847 calls), 2017-01-06 to 2026-11-27; plus lab/corpus_extra/w4df-adb-notices.jsonl (4856 tenders). Thresholds: lab/bench.py, top of file.

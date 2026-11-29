# PARTIAL: ADB: project enters the pipeline (first concept-stage document), then the first invitation for bids filed under the project number

**Idea.** ADB posts an initial poverty and social analysis for every project at concept stage, months before approval; the project number in it is the number the tender notices quote.
**Rule.** If ADB posts the initial poverty and social analysis of a project, expect an invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 1,095 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** ADB project documents list, type "Initial Poverty and Social Analysis"

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (18 of 175 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.32 (95% interval 1.18 to 1.47) over a baseline of 56%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 722 in the file, 666 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 18%: 118 of 666 (95% interval 15% to 21%) |
| Baseline 1: same organisations, random days away from the signal's own window | 56% (organisation level; after the signal: 74%; n=352) |
| Baseline 2: matched organisations without the signal | 43% (281 control organisations) |
| Same organisations, same length of time just before the signal | 52% |
| Lift over random days | 1.32 (95% interval 1.18 to 1.47) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.75 (95% interval 1.52 to 2.01) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 18 of 193 codes ever seen in a notice |
| Lead time (signal to tender) | median 363.0 days; middle half 120.2 to 725.2; 92% at least 30 days ahead (n=118) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 730 | 706 | 13% (89) | n/a (0 of 0) | 1.17 |
| balanced | 1095 | 666 | 18% (118) | n/a (0 of 0) | 1.32 |
| wide | 1460 | 560 | 20% (112) | n/a (0 of 0) | 1.67 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 666 scoreable signals (need 30)
- PASS **hit rate**: 18%, 95% interval 15% to 21% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 18 of 175 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.32 (95% interval 1.18 to 1.47) over a baseline of 56%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 722 of 722 dates are estimates; scored 30 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 2.9% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 363.0 days (need 30)
- PASS **holds after the cut date**: cut 2021-12-25: before 16% (76 of 466), after 21% (42 of 200)

## Leakage
- Signals with any linked tender: 175. Tender on or before the signal (and none after): 5. Same procedure as the signal: 0. Share not ahead: 2.9%.
- Hits inside 7 days: 3 (2.5%). Signals dated by an archive copy or an estimate: 722. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 193; already in a notice on or before the signal date: 18; only ever in awards, direct awards or prior notices (no call): 18.

## Out of time
- cut 2021-12-25: before 16% (76 of 466), after 21% (42 of 200). Holds.

## Organisations
- 722 organisations in the signals, 387 found as buyers in the corpus (190 exact name, 0 by name inside name, 197 by key words, 0 by national id); 335 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2018-05-30: ADB project 51418-001, ADB posts the first concept-stage document: Air Quality Improvement in the Greater Beijing–Tianjin–Hebei Region—Shandong Clean Heating and Cooling Project: Initial Poverty and Social Analysis (51418-001). [source](https://www.adb.org/projects/documents/prc-51418-001-ipsa)  
  **Predicted** If ADB posts the initial poverty and social analysis of a project, expect an invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 1,095 days. Window closes 2021-05-29.  
  **Happened** 2019-05-22, 357 days later: ADB project 51418-001, 51418-001: 51418-001-PRC: Air Quality Improvement in the Greater Beijing-Tianjin- Hebei Region – Shandong Clean Heating and Cooling Project. [adb:503391](https://www.adb.org/sites/default/files/tenders/prc51418-ocb-b01.pdf)
- **Saw** 2018-06-16: ADB project 50275-002, ADB posts the first concept-stage document: Science and Technology Human Resource Development Project: Initial Poverty and Social Analysis (50275-002). [source](https://www.adb.org/projects/documents/sri-50275-002-ipsa)  
  **Predicted** If ADB posts the initial poverty and social analysis of a project, expect an invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 1,095 days. Window closes 2021-06-15.  
  **Happened** 2018-10-12, 118 days later: ADB project 50275-002, 50275-002: Loan No. 3698/3699-SRI: Science and Technology Human Resource Development Project [STHRD-KE-F1]. [adb:458031](https://www.adb.org/sites/default/files/tenders/sri3698-sthrd-ke-f1.pdf)
- **Saw** 2019-07-30: ADB project 53178-001, ADB posts the first concept-stage document: East–West Highway (Shorapani–Argveta Section) Improvement Project: Initial Poverty and Social Analysis (53178-001). [source](https://www.adb.org/projects/documents/geo-53178-001-ipsa)  
  **Predicted** If ADB posts the initial poverty and social analysis of a project, expect an invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 1,095 days. Window closes 2022-07-29.  
  **Happened** 2022-02-28, 944 days later: ADB project 53178-001, 53178-001: 3861-GEO: East-West Highway (Shorapani-Argveta Section) Improvement Project [SARP/GD/OCB-01]. [adb:776976](https://www.adb.org/sites/default/files/tenders/geo3861-sarp-gd-ocb-01-ifb.pdf)
- **Saw** 2020-07-03: ADB project 54107-001, ADB posts the first concept-stage document: Electricity Grid Modernization Project: Initial Poverty and Social Analysis (54107-001). [source](https://www.adb.org/projects/documents/nep-54107-001-ipsa)  
  **Predicted** If ADB posts the initial poverty and social analysis of a project, expect an invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 1,095 days. Window closes 2023-07-03.  
  **Happened** 2020-08-07, 35 days later: ADB project 54107-001, 54107-001: 54107-NEP: Electricity Grid Modernization Project [PMD/EGMP/TLUP-077/78-01] D1. [adb:625096](https://www.adb.org/sites/default/files/tenders/nep54107-d1-ifb-ext3.pdf)
- **Saw** 2023-07-29: ADB project 56007-001, ADB posts the first concept-stage document: Sustainable Highlands Region Core Road Network Project: Initial Poverty and Social Analysis (56007-001). [source](https://www.adb.org/projects/documents/png-56007-001-ipsa)  
  **Predicted** If ADB posts the initial poverty and social analysis of a project, expect an invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 1,095 days. Window closes 2026-07-28.  
  **Happened** 2025-07-21, 723 days later: ADB project 56007-001, 56007-001: Loan No. 4569/4570-PNG: Sustainable Highlands Region Core Road Network Project (SHRCRNP) [NPC 2024-58] [Corrigendum 2]. [adb:1069646](https://www.adb.org/sites/default/files/tenders/png-56007-adb-updated-ifb-ak-jul25-2nd-ext.pdf)

Signals with no tender (false alarms): 2021-05-30 ADB project 37909-034 (37909-034); 2019-05-11 ADB project 52374-001 (52374-001); 2021-02-14 ADB project 54373-001 (54373-001).

Corpus: 4,720,359 notices (2,120,847 calls), 2017-01-06 to 2026-11-27; plus lab/corpus_extra/w4df-adb-notices.jsonl (4856 tenders). Thresholds: lab/bench.py, top of file.

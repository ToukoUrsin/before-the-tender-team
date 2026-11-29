# PROVEN: ADB: the project administration manual lists works packages planned ahead, then the first works invitation under the project

**Idea.** Project-level reading of the same document: no package number needed, the first works invitation quoting the project number counts. Kept only where no works invitation has quoted the project number by the document day.
**Rule.** If an ADB project administration manual lists at least one works package still planned ahead and no works invitation has yet quoted the project number, expect a works invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** ADB project administration manual (or procurement plan where no manual is on file), procurement plan tables

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 39 in the file, 34 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 32%: 11 of 34 (95% interval 19% to 49%) |
| Baseline 1: same organisations, random days away from the signal's own window | 45% (organisation level; after the signal: 78%; n=23) |
| Baseline 2: matched organisations without the signal | 39% (48 control organisations) |
| Same organisations, same length of time just before the signal | 32% |
| Lift over random days | 1.72 (95% interval 1.05 to 2.82) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.72 (95% interval 0.87 to 3.37) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 17 codes ever seen in a notice |
| Lead time (signal to tender) | median 249.0 days; middle half 133.0 to 378.5; 91% at least 30 days ahead (n=11) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 37 | 22% (8) | n/a (0 of 0) | 1.59 |
| balanced | 730 | 34 | 32% (11) | n/a (0 of 0) | 1.72 |
| wide | 1095 | 25 | 36% (9) | n/a (0 of 0) | 1.80 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 34 scoreable signals (need 30)
- PASS **hit rate**: 32%, 95% interval 19% to 49% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 17 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.72 (95% interval 1.05 to 2.82) over a baseline of 45%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 32 of 39 dates are estimates; scored 30 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 249.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-05-17: before 29% (7 of 24), after 40% (4 of 10)

## Leakage
- Signals with any linked tender: 17. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 32. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 17; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2023-05-17: before 29% (7 of 24), after 40% (4 of 10). Holds.

## Organisations
- 39 organisations in the signals, 28 found as buyers in the corpus (16 exact name, 0 by name inside name, 12 by key words, 0 by national id); 11 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2018-02-09: ADB project 41076-048, manual lists 3 works package(s) planned ahead, e.g. PR06: Alicia – Malangas Road (41076-048). [source](https://www.adb.org/sites/default/files/project-documents/41076/41076-048-pam-en.pdf)  
  **Predicted** If an ADB project administration manual lists at least one works package still planned ahead and no works invitation has yet quoted the project number, expect a works invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 730 days. Window closes 2020-02-09.  
  **Happened** 2018-05-25, 105 days later: ADB project 41076-048, 41076-048 : Loan No. 3631-PHI: Improving Growth Corridors in Mindanao Road Sector Project [18Z0003PR09]. [adb:424361](https://www.adb.org/sites/default/files/tenders/phi3631-pr09.pdf)
- **Saw** 2019-06-03: ADB project 51240-001, manual lists 6 works package(s) planned ahead, e.g. TP-CW-01: Lot 1: Construction and rehabilitation of WDCs in Yangiyul district (51240-001). [source](https://www.adb.org/sites/default/files/project-documents/51240/51240-001-pam-en.pdf)  
  **Predicted** If an ADB project administration manual lists at least one works package still planned ahead and no works invitation has yet quoted the project number, expect a works invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 730 days. Window closes 2021-06-02.  
  **Happened** 2020-02-07, 249 days later: ADB project 51240-001, 51240-001: 3782-UZB: Second Tashkent Province Water Supply Development Project [TP-СW-01]. [adb:563546](https://www.adb.org/sites/default/files/tenders/uzb3782-tp-cw-01-ifb-final-ext3.pdf)
- **Saw** 2020-06-12: ADB project 54173-001, manual lists 1 works package(s) planned ahead, e.g. W-01: Construction/ renovation / remodelling and supply/installation of equipment at designated land ports, construction of isolation units and critical care units (54173-001). [source](https://www.adb.org/sites/default/files/project-documents/54173/54173-001-pam-en.pdf)  
  **Predicted** If an ADB project administration manual lists at least one works package still planned ahead and no works invitation has yet quoted the project number, expect a works invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 730 days. Window closes 2022-06-12.  
  **Happened** 2021-06-17, 370 days later: ADB project 54173-001, 54173-001: 3918-BAN(COL): COVID-19 Response Emergency Assistance Project [Package No. W-01 Lot 14]. [adb:708321](https://www.adb.org/sites/default/files/tenders/ban3918-w-01-lot14-ifb-ext.pdf)
- **Saw** 2023-01-06: ADB project 55131-001, manual lists 4 works package(s) planned ahead, e.g. CW-01: Civil works in Bishkek (55131-001). [source](https://www.adb.org/sites/default/files/project-documents/55131/55131-001-pam-en.pdf)  
  **Predicted** If an ADB project administration manual lists at least one works package still planned ahead and no works invitation has yet quoted the project number, expect a works invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 730 days. Window closes 2025-01-05.  
  **Happened** 2024-07-24, 565 days later: ADB project 55131-001, 55131-001: Civil Works in Bishkek. [adb:984456](https://www.adb.org/sites/default/files/tenders/55131kgz-cw-01-ifb.pdf)
- **Saw** 2023-01-22: ADB project 54118-001, manual lists 11 works package(s) planned ahead, e.g. FC-CW-01: Main works of TCM health management center and ASEAN public health training base (including main structure, decoration, electrical, water supply and drainage, e (54118-001). [source](https://www.adb.org/sites/default/files/project-documents/54118/54118-001-pam-en.pdf)  
  **Predicted** If an ADB project administration manual lists at least one works package still planned ahead and no works invitation has yet quoted the project number, expect a works invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 730 days. Window closes 2025-01-21.  
  **Happened** 2023-02-22, 31 days later: ADB project 54118-001, 54118-001: Loan 4224-PRC: Strengthening Public Health Institutions Building Project (YA-P1.1-CW01). [adb:861586](https://www.adb.org/sites/default/files/tenders/prc4224-ya-p11-cw01-ifb.pdf)

Signals with no tender (false alarms): 2019-06-30 ADB project 49309-002 (49309-002); 2021-12-29 ADB project 52245-001 (52245-001); 2024-06-05 ADB project 56289-001 (56289-001).

Corpus: 4,720,359 notices (2,120,847 calls), 2017-02-09 to 2026-11-17; plus lab/corpus_extra/w4df-adb-works-notices.jsonl (1517 tenders). Thresholds: lab/bench.py, top of file.

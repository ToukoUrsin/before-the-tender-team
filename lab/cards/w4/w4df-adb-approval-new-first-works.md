# PROVEN: ADB: investment project approved and its number not yet on the tender list, then the first works notice filed under the project number

**Idea.** As w4df-adb-approval-new-first-call, works notices only.
**Rule.** If ADB approves an investment project whose number is not yet in any invitation for bids, expect a works invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** ADB IATI activity files (CC BY)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 496 in the file, 363 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 22%: 81 of 363 (95% interval 18% to 27%) |
| Baseline 1: same organisations, random days away from the signal's own window | 52% (organisation level; after the signal: 75%; n=248) |
| Baseline 2: matched organisations without the signal | 36% (77 control organisations) |
| Same organisations, same length of time just before the signal | 45% |
| Lift over random days | 1.42 (95% interval 1.24 to 1.64) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 2.19 (95% interval 1.58 to 3.03) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 140 codes ever seen in a notice |
| Lead time (signal to tender) | median 280.0 days; middle half 116.0 to 440.0; 94% at least 30 days ahead (n=81) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 424 | 15% (63) | n/a (0 of 0) | 1.35 |
| balanced | 730 | 363 | 22% (81) | n/a (0 of 0) | 1.42 |
| wide | 1095 | 299 | 25% (74) | n/a (0 of 0) | 1.46 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 363 scoreable signals (need 30)
- PASS **hit rate**: 22%, 95% interval 18% to 27% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 140 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.42 (95% interval 1.24 to 1.64) over a baseline of 52%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 280.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-09-27: before 19% (48 of 254), after 30% (33 of 109)

## Leakage
- Signals with any linked tender: 140. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 140; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2022-09-27: before 19% (48 of 254), after 30% (33 of 109). Holds.

## Organisations
- 496 organisations in the signals, 351 found as buyers in the corpus (138 exact name, 0 by name inside name, 213 by key words, 0 by national id); 145 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2018-04-13: ADB project 46528-002, ADB approves Jalalpur Irrigation Project (other; executing agency: Agriculture Department, Government of the Punjab) (46528-002). [source](https://www.adb.org/projects/46528-002/main)  
  **Predicted** If ADB approves an investment project whose number is not yet in any invitation for bids, expect a works invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 730 days. Window closes 2020-04-12.  
  **Happened** 2018-08-07, 116 days later: ADB (no project number), 3599: Loan No. 3599-PAK: Jalalpur Irrigation Project [JIP/WKS/ ICB – P1]. [adb:438756](https://www.adb.org/sites/default/files/tenders/pak3599-jip-wks-icb-p1-ext.pdf)
- **Saw** 2019-10-30: ADB project 50236-002, ADB approves Sustainable Rural Infrastracture & Watershed Management Sector Project (construction; executing agency: Ministry of Agriculture and Forestry (MAF)) (50236-002). [source](https://www.adb.org/projects/50236-002/main)  
  **Predicted** If ADB approves an investment project whose number is not yet in any invitation for bids, expect a works invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 730 days. Window closes 2021-10-29.  
  **Happened** 2021-05-28, 576 days later: ADB project 50236-002, 50236-002: Grant 0659; Loan 3817-LAO: Sustainable Rural Infrastructure and Watershed Management Sector Project [OP3-CW01-HW/MC/SC]. [adb:704376](https://www.adb.org/sites/default/files/tenders/lao0659-3817-op3-cw01-hw-mc-sc-ifb.pdf)
- **Saw** 2020-05-08: ADB project 50322-002, ADB approves Jilin Yanji Low-Carbon Climate-Resilient Healthy City Project (construction; executing agency: Jilin Provincial Finance Department) (50322-002). [source](https://www.adb.org/projects/50322-002/main)  
  **Predicted** If ADB approves an investment project whose number is not yet in any invitation for bids, expect a works invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 730 days. Window closes 2022-05-08.  
  **Happened** 2021-02-12, 280 days later: ADB project 50322-002, 50322-002: 3876 PRC: Jilin Yanji Low-Carbon Climate Resilient Healthy City Project (BRT-W1, BRT-W2, BRT-W3). [adb:678236](https://www.adb.org/sites/default/files/tenders/prc50322-002-brt-w1-w2-w3.pdf)
- **Saw** 2022-12-15: ADB project 54332-001, ADB approves Supporting Innovation in the Philippine Technical and Vocational Education and Training System Project (other; executing agency: Technical Education & Skills Dev. Authority(TESDA)) (54332-001). [source](https://www.adb.org/projects/54332-001/main)  
  **Predicted** If ADB approves an investment project whose number is not yet in any invitation for bids, expect a works invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 730 days. Window closes 2024-12-14.  
  **Happened** 2024-02-28, 440 days later: ADB project 54332-001, 54332-001: 4268-PHI: Supporting Innovation in the Philippine Technical and Vocational Education and Training System Project [CW301/A] - ORIGINAL. [adb:950721](https://www.adb.org/sites/default/files/tenders/phi4268-cw301-tacloban-ext-orig.pdf)
- **Saw** 2023-11-28: ADB project 51296-002, ADB approves Chattogram Hill Tracts Inclusive and Resilient Urban Water Supply and Sanitation Project (construction; executing agency: Department of Public Health Engineering) (51296-002). [source](https://www.adb.org/projects/51296-002/main)  
  **Predicted** If ADB approves an investment project whose number is not yet in any invitation for bids, expect a works invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 730 days. Window closes 2025-11-27.  
  **Happened** 2024-01-10, 43 days later: ADB project 51296-002, 51296-002: 4366-BAN: Chattogram Hill Tracts Inclusive and Resilient Urban Water Supply and Sanitation Project [Contract Package No. W-02/RHDC]. [adb:937556](https://www.adb.org/sites/default/files/tenders/ban4366-w-02-rhdc-ifb.pdf)

Signals with no tender (false alarms): 2024-04-20 ADB project 34418-025 (34418-025); 2019-05-04 ADB project 51041-002 (51041-002); 2021-08-06 ADB project 53395-001 (53395-001).

Corpus: 4,720,359 notices (2,120,847 calls), 2017-02-09 to 2026-11-17; plus lab/corpus_extra/w4df-adb-works-notices.jsonl (1517 tenders). Thresholds: lab/bench.py, top of file.

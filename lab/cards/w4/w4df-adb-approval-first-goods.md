# PARTIAL: ADB: investment project approved, then the first goods notice filed under the project number

**Idea.** When the Asian Development Bank approves an investment project, the first international goods notice filed under that project number follows within three years.
**Rule.** If ADB approves an investment project, expect a goods invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** ADB IATI activity files (CC BY)

**Verdict: PARTIAL.** fails: hit rate (12%, 95% interval 9.3% to 15% (lower end must reach 10%)); fails: the code is not in tenders before the signal (36 of 137 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.18 (95% interval 1.07 to 1.30) over a baseline of 61%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (16% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 672 in the file, 508 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 12%: 60 of 508 (95% interval 9.3% to 15%) |
| Baseline 1: same organisations, random days away from the signal's own window | 61% (organisation level; after the signal: 71%; n=427) |
| Baseline 2: matched organisations without the signal | 19% (26 control organisations) |
| Same organisations, same length of time just before the signal | 63% |
| Lift over random days | 1.18 (95% interval 1.07 to 1.30) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 3.04 (95% interval 1.32 to 6.99) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 36 of 137 codes ever seen in a notice |
| Lead time (signal to tender) | median 362.0 days; middle half 180.2 to 523.5; 93% at least 30 days ahead (n=60) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 589 | 6.3% (37) | n/a (0 of 0) | 1.09 |
| balanced | 730 | 508 | 12% (60) | n/a (0 of 0) | 1.18 |
| wide | 1095 | 419 | 16% (65) | n/a (0 of 0) | 1.19 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 508 scoreable signals (need 30)
- FAIL **hit rate**: 12%, 95% interval 9.3% to 15% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 36 of 137 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.18 (95% interval 1.07 to 1.30) over a baseline of 61%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 16% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 362.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-11-04: before 12% (42 of 355), after 12% (18 of 153)

## Leakage
- Signals with any linked tender: 137. Tender on or before the signal (and none after): 22. Same procedure as the signal: 0. Share not ahead: 16%.
- Hits inside 7 days: 2 (3.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 137; already in a notice on or before the signal date: 36; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2022-11-04: before 12% (42 of 355), after 12% (18 of 153). Holds.

## Organisations
- 672 organisations in the signals, 570 found as buyers in the corpus (140 exact name, 7 by name inside name, 423 by key words, 0 by national id); 102 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2018-11-06: ADB project 48409-003, ADB approves Climate-Friendly Agribusiness Value Chains Sector Project (other; executing agency: Ministry of Agriculture, Livestock and Irrigation) (48409-003). [source](https://www.adb.org/projects/48409-003/main)  
  **Predicted** If ADB approves an investment project, expect a goods invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 730 days. Window closes 2020-11-05.  
  **Happened** 2020-04-08, 519 days later: ADB project 48409-003, 48409-003: Loan 3724- & Grant 617-MYA; Climate Friendly Agribusiness Value Chains Sector Project (CFAVC) [GD-04]. [adb:578811](https://www.adb.org/sites/default/files/tenders/mya3724-0617-gd-04-ext.pdf)
- **Saw** 2018-11-09: ADB project 50190-002, ADB approves Primary Health Care Improvement Project (medical; executing agency: Ministry of Health) (50190-002). [source](https://www.adb.org/projects/50190-002/main)  
  **Predicted** If ADB approves an investment project, expect a goods invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 730 days. Window closes 2020-11-08.  
  **Happened** 2019-04-09, 151 days later: ADB project 50190-002, 50190-002: 3600-UZB: Primary Health Care Improvement Project [PHCIP/ICB-G1]. [adb:496246](https://www.adb.org/sites/default/files/tenders/uzb3600-g1-ifb.pdf)
- **Saw** 2019-01-17: ADB project 50275-002, ADB approves Science And Technology Human Resource Development Project (other; executing agency: Ministry of Education) (50275-002). [source](https://www.adb.org/projects/50275-002/main)  
  **Predicted** If ADB approves an investment project, expect a goods invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 730 days. Window closes 2021-01-16.  
  **Happened** 2019-02-27, 41 days later: ADB project 50275-002, 50275-002: 3698/3699-SRI:Science and Technology Human Resource Development Project [STHRD/RJ-E5]. [adb:487786](https://www.adb.org/sites/default/files/tenders/sri3698-rj-e5-ifb-ext.pdf)
- **Saw** 2019-12-10: ADB project 49122-004, ADB approves Skills And Knowledge for Inclusive Economic Growth Project (other; executing agency: Ministry of Labor, Invalids and Social Welfare) (49122-004). [source](https://www.adb.org/projects/49122-004/main)  
  **Predicted** If ADB approves an investment project, expect a goods invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 730 days. Window closes 2021-12-09.  
  **Happened** 2021-08-25, 624 days later: ADB project 49122-004, 49122-004: 3761-VIE: Skills and Knowledge for Inclusive Economic Growth Project [TB10]. [adb:726771](https://www.adb.org/sites/default/files/tenders/vie3761-tb10-ifb.pdf)
- **Saw** 2023-12-15: ADB project 56151-001, ADB approves Khyber Pakhtunkhwa Food Security Support Project (other; executing agency: Agriculture Department, Khyber Pakhtunkhwa) (56151-001). [source](https://www.adb.org/projects/56151-001/main)  
  **Predicted** If ADB approves an investment project, expect a goods invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 730 days. Window closes 2025-12-14.  
  **Happened** 2024-12-10, 361 days later: ADB project 56151-001, 56151-001: L4412-PAK: Khyber Pakhtunkhwa Food Security Support Project [GD-IT-02]. [adb:1017781](https://www.adb.org/sites/default/files/tenders/pak4412-it-02-ifb-goods-original.pdf)

Signals with no tender (false alarms): 2024-04-20 ADB project 34418-025 (34418-025); 2018-11-29 ADB project 50282-001 (50282-001); 2019-12-31 ADB project 53242-001 (53242-001).

Corpus: 4,720,359 notices (2,120,847 calls), 2017-02-23 to 2026-11-25; plus lab/corpus_extra/w4df-adb-goods-notices.jsonl (943 tenders). Thresholds: lab/bench.py, top of file.

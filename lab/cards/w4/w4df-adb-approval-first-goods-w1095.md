# PARTIAL: ADB: investment project approved, then the first goods notice filed under the project number (1,095-day window)

**Idea.** When the Asian Development Bank approves an investment project, the first international goods notice filed under that project number follows within three years. Variant written on 28 Nov 2026 after the 730-day card was read: goods invitations come later than works (median 392 days), so this file scores the 1,095-day window. Not a pre-registered setting.
**Rule.** If ADB approves an investment project, expect a goods invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 1,095 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** ADB IATI activity files (CC BY)

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (36 of 137 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.20 (95% interval 1.09 to 1.33) over a baseline of 64%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (16% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 672 in the file, 419 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 16%: 65 of 419 (95% interval 12% to 19%) |
| Baseline 1: same organisations, random days away from the signal's own window | 64% (organisation level; after the signal: 76%; n=331) |
| Baseline 2: matched organisations without the signal | 25% (26 control organisations) |
| Same organisations, same length of time just before the signal | 69% |
| Lift over random days | 1.20 (95% interval 1.09 to 1.33) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 2.80 (95% interval 1.33 to 5.87) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 36 of 137 codes ever seen in a notice |
| Lead time (signal to tender) | median 500.0 days; middle half 259.0 to 724.0; 94% at least 30 days ahead (n=65) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 730 | 508 | 12% (60) | n/a (0 of 0) | 1.18 |
| balanced | 1095 | 419 | 16% (65) | n/a (0 of 0) | 1.20 |
| wide | 1460 | 357 | 18% (63) | n/a (0 of 0) | 1.22 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 419 scoreable signals (need 30)
- PASS **hit rate**: 16%, 95% interval 12% to 19% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 36 of 137 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.20 (95% interval 1.09 to 1.33) over a baseline of 64%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 16% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 500.0 days (need 30)
- PASS **holds after the cut date**: cut 2021-10-04: before 16% (48 of 293), after 13% (17 of 126)

## Leakage
- Signals with any linked tender: 137. Tender on or before the signal (and none after): 22. Same procedure as the signal: 0. Share not ahead: 16%.
- Hits inside 7 days: 2 (3.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 137; already in a notice on or before the signal date: 36; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2021-10-04: before 16% (48 of 293), after 13% (17 of 126). Holds.

## Organisations
- 672 organisations in the signals, 570 found as buyers in the corpus (140 exact name, 7 by name inside name, 423 by key words, 0 by national id); 102 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2018-01-04: ADB project 49029-002, ADB approves Xinjiang Changji Integrated Urban-Rural Infrastructure Demonstration Project (construction; executing agency: Xinjiang Uygur Autonomous Region Government) (49029-002). [source](https://www.adb.org/projects/49029-002/main)  
  **Predicted** If ADB approves an investment project, expect a goods invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 1,095 days. Window closes 2021-01-03.  
  **Happened** 2018-03-06, 61 days later: ADB project 49029-002, 49029-002: 3568-PRC: Xinjiang Changji Integrated Urban-Rural Infrastructure Demonstration Project [FK-G1] - ORIGINAL. [adb:404466](https://www.adb.org/sites/default/files/tenders/prc3568-fk-g1-ifb-rev.pdf)
- **Saw** 2018-01-22: ADB project 50010-002, ADB approves Shandong Spring City Green Modern Trolley Bus Demonstration Project (transport; executing agency: Jinan Municipal Government) (50010-002). [source](https://www.adb.org/projects/50010-002/main)  
  **Predicted** If ADB approves an investment project, expect a goods invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 1,095 days. Window closes 2021-01-21.  
  **Happened** 2019-06-06, 500 days later: ADB project 50010-002, 50010-002: 3583-PRC: Shandong Spring City Green Modern Trolley Bus Demonstration Project. [adb:506321](https://www.adb.org/sites/default/files/tenders/prc3583-cl0102-ext2-corr2.pdf)
- **Saw** 2019-09-27: ADB project 51271-001, ADB approves Urban Water Supply and Sanitation Sector Project (construction; executing agency: Ministry of Finance and Treasury) (51271-001). [source](https://www.adb.org/projects/51271-001/main)  
  **Predicted** If ADB approves an investment project, expect a goods invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 1,095 days. Window closes 2022-09-26.  
  **Happened** 2021-09-20, 724 days later: ADB project 51271-001, 51271-001: SOL 5121-001: Urban Water Supply and Sanitation Sector Project (Co-financed between ADB/EU/WB). [adb:734216](https://www.adb.org/sites/default/files/tenders/sol-0603-p1.pdf)
- **Saw** 2021-09-08: ADB project 52028-004, ADB approves Jharkhand Urban Water Supply Improvement Project (construction; executing agency: Urban Dev&apos;t & Housing Dep&apos;t, Gov of Jharkhand) (52028-004). [source](https://www.adb.org/projects/52028-004/main)  
  **Predicted** If ADB approves an investment project, expect a goods invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 1,095 days. Window closes 2024-09-07.  
  **Happened** 2022-05-25, 259 days later: ADB project 52028-004, 52028-004: L4092-IND: Jharkhand Urban Water Supply Improvement Project [JUWSIP/03]. [adb:798526](https://www.adb.org/sites/default/files/tenders/ind4092-juwsip-03-ifb.pdf)
- **Saw** 2022-12-07: ADB project 55131-001, ADB approves Strengthening Regional Health Security Project (medical; executing agency: Ministry of Health) (55131-001). [source](https://www.adb.org/projects/55131-001/main)  
  **Predicted** If ADB approves an investment project, expect a goods invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 1,095 days. Window closes 2025-12-06.  
  **Happened** 2025-05-28, 903 days later: ADB project 55131-001, 55131-001: 0847/4212-KGZ: Strengthening Regional Health Security Project [G-02]. [adb:1058366](https://www.adb.org/sites/default/files/tenders/ifb-g-02-cytology-0.pdf)

Signals with no tender (false alarms): 2018-03-16 ADB project 36330-043 (36330-043); 2018-10-31 ADB project 50110-001 (50110-001); 2021-03-26 ADB project 53050-001 (53050-001).

Corpus: 4,720,359 notices (2,120,847 calls), 2017-02-23 to 2026-11-25; plus lab/corpus_extra/w4df-adb-goods-notices.jsonl (943 tenders). Thresholds: lab/bench.py, top of file.

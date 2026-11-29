# PROVEN: ADB: investment project approved and its number not yet on the tender list, then the first goods notice filed under the project number (1,095-day window)

**Idea.** As w4df-adb-approval-new-first-call, goods notices only. Variant written on 28 Nov 2026 after the 730-day card was read: goods invitations come later than works (median 392 days), so this file scores the 1,095-day window. Not a pre-registered setting.
**Rule.** If ADB approves an investment project whose number is not yet in any invitation for bids, expect a goods invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 1,095 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** ADB IATI activity files (CC BY)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 496 in the file, 300 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 14%: 43 of 300 (95% interval 11% to 19%) |
| Baseline 1: same organisations, random days away from the signal's own window | 61% (organisation level; after the signal: 77%; n=223) |
| Baseline 2: matched organisations without the signal | 28% (25 control organisations) |
| Same organisations, same length of time just before the signal | 64% |
| Lift over random days | 1.26 (95% interval 1.11 to 1.43) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 2.66 (95% interval 1.19 to 5.94) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 81 codes ever seen in a notice |
| Lead time (signal to tender) | median 500.0 days; middle half 291.0 to 655.0; 93% at least 30 days ahead (n=43) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 730 | 368 | 11% (40) | n/a (0 of 0) | 1.19 |
| balanced | 1095 | 300 | 14% (43) | n/a (0 of 0) | 1.26 |
| wide | 1460 | 257 | 17% (43) | n/a (0 of 0) | 1.21 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 300 scoreable signals (need 30)
- PASS **hit rate**: 14%, 95% interval 11% to 19% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 81 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.26 (95% interval 1.11 to 1.43) over a baseline of 61%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 500.0 days (need 30)
- PASS **holds after the cut date**: cut 2021-09-08: before 15% (32 of 211), after 12% (11 of 89)

## Leakage
- Signals with any linked tender: 81. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (2.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 81; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2021-09-08: before 15% (32 of 211), after 12% (11 of 89). Holds.

## Organisations
- 496 organisations in the signals, 405 found as buyers in the corpus (84 exact name, 5 by name inside name, 316 by key words, 0 by national id); 91 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2018-01-22: ADB project 50010-002, ADB approves Shandong Spring City Green Modern Trolley Bus Demonstration Project (transport; executing agency: Jinan Municipal Government) (50010-002). [source](https://www.adb.org/projects/50010-002/main)  
  **Predicted** If ADB approves an investment project whose number is not yet in any invitation for bids, expect a goods invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 1,095 days. Window closes 2021-01-21.  
  **Happened** 2019-06-06, 500 days later: ADB project 50010-002, 50010-002: 3583-PRC: Shandong Spring City Green Modern Trolley Bus Demonstration Project. [adb:506321](https://www.adb.org/sites/default/files/tenders/prc3583-cl0102-ext2-corr2.pdf)
- **Saw** 2018-08-16: ADB project 51077-002, ADB approves Greater Male Environmental Improvement And Waste Management Project (construction; executing agency: Ministry of Finance (formerly Ministry of Finance and Treasury)) (51077-002). [source](https://www.adb.org/projects/51077-002/main)  
  **Predicted** If ADB approves an investment project whose number is not yet in any invitation for bids, expect a goods invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 1,095 days. Window closes 2021-08-15.  
  **Happened** 2020-05-21, 644 days later: ADB project 51077-002, 51077-002: G0580-MLD: Greater Male Environmental Improvement and Waste Management Project [ICB No: DBI/02]. [adb:606566](https://www.adb.org/sites/default/files/tenders/mld0580-dbi-02-ifb-ext3.pdf)
- **Saw** 2018-11-02: ADB project 51084-001, ADB approves Strengthening Information and Communication Technology Systems for Efficient and Transparent Public Investment and Tax Administration Project (other; executing agency: Ministry of Finance (formerly Ministry of Finance and Economy)) (51084-001). [source](https://www.adb.org/projects/51084-001/main)  
  **Predicted** If ADB approves an investment project whose number is not yet in any invitation for bids, expect a goods invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 1,095 days. Window closes 2021-11-01.  
  **Happened** 2019-08-08, 279 days later: ADB project 51084-001, 51084-001: 3709-MON: Strengthening Information and Communication Technology Systems for Efficient and Transparent Public Investment and Tax Administration Project (GD-04). [adb:517501](https://www.adb.org/sites/default/files/tenders/mon3709-gd-04-ifb-final.pdf)
- **Saw** 2019-09-13: ADB project 49455-002, ADB approves Integrated Urban Resilience Sector Project (construction; executing agency: Ministry of Finance) (49455-002). [source](https://www.adb.org/projects/49455-002/main)  
  **Predicted** If ADB approves an investment project whose number is not yet in any invitation for bids, expect a goods invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 1,095 days. Window closes 2022-09-12.  
  **Happened** 2021-12-08, 817 days later: ADB project 49455-002, 49455-002: TON 0651: Integrated Urban Resilience Sector Project (IURSP-G-06). [adb:756041](https://www.adb.org/sites/default/files/tenders/ton0651-iursp-g-06-final-rev-ext2.pdf)
- **Saw** 2020-12-29: ADB project 49423-006, ADB approves Bangladesh Power System Enhancement and Efficiency Improvement Project -Additional Financing (energy; executing agency: Bangladesh Rural Electrification Board) (49423-006). [source](https://www.adb.org/projects/49423-006/main)  
  **Predicted** If ADB approves an investment project whose number is not yet in any invitation for bids, expect a goods invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 1,095 days. Window closes 2023-12-29.  
  **Happened** 2021-05-19, 141 days later: ADB project 49423-006, 49423-006: 4039/4040-BAN: Bangladesh Power System Enhancement and Efficiency Improvement Project-Additional Financing [MCEP/BREB/KD-G-21]. [adb:702416](https://www.adb.org/sites/default/files/tenders/ban4039-4040-eq06-spcpoles-ifb-ext.pdf)

Signals with no tender (false alarms): 2018-03-16 ADB project 36330-043 (36330-043); 2019-11-13 ADB project 50301-003 (50301-003); 2020-12-30 ADB project 53189-001 (53189-001).

Corpus: 4,720,359 notices (2,120,847 calls), 2017-02-23 to 2026-11-25; plus lab/corpus_extra/w4df-adb-goods-notices.jsonl (943 tenders). Thresholds: lab/bench.py, top of file.

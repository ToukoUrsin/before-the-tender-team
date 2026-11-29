# PARTIAL: ADB: investment project approved and its number not yet on the tender list, then the first goods notice filed under the project number

**Idea.** As w4df-adb-approval-new-first-call, goods notices only.
**Rule.** If ADB approves an investment project whose number is not yet in any invitation for bids, expect a goods invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** ADB IATI activity files (CC BY)

**Verdict: PARTIAL.** fails: hit rate (11%, 95% interval 8.1% to 14% (lower end must reach 10%))

| | |
|---|---|
| Signals | 496 in the file, 368 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 11%: 40 of 368 (95% interval 8.1% to 14%) |
| Baseline 1: same organisations, random days away from the signal's own window | 58% (organisation level; after the signal: 70%; n=295) |
| Baseline 2: matched organisations without the signal | 21% (25 control organisations) |
| Same organisations, same length of time just before the signal | 56% |
| Lift over random days | 1.20 (95% interval 1.06 to 1.36) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 3.21 (95% interval 1.28 to 8.02) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 81 codes ever seen in a notice |
| Lead time (signal to tender) | median 406.0 days; middle half 242.2 to 537.5; 92% at least 30 days ahead (n=40) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 429 | 5.4% (23) | n/a (0 of 0) | 1.07 |
| balanced | 730 | 368 | 11% (40) | n/a (0 of 0) | 1.20 |
| wide | 1095 | 300 | 14% (43) | n/a (0 of 0) | 1.22 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 368 scoreable signals (need 30)
- FAIL **hit rate**: 11%, 95% interval 8.1% to 14% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 81 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.20 (95% interval 1.06 to 1.36) over a baseline of 58%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 406.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-11-07: before 11% (29 of 257), after 9.9% (11 of 111)

## Leakage
- Signals with any linked tender: 81. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (2.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 81; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2022-11-07: before 11% (29 of 257), after 9.9% (11 of 111). Holds.

## Organisations
- 496 organisations in the signals, 405 found as buyers in the corpus (84 exact name, 5 by name inside name, 316 by key words, 0 by national id); 91 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2018-01-04: ADB project 42019-013, ADB approves Mountain Railway Safety Enhancement Project (transport; executing agency: China Railway Corporation (Formerly Ministry of Railways)) (42019-013). [source](https://www.adb.org/projects/42019-013/main)  
  **Predicted** If ADB approves an investment project whose number is not yet in any invitation for bids, expect a goods invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 730 days. Window closes 2020-01-04.  
  **Happened** 2019-01-31, 392 days later: ADB project 42019-013, 42019-013: 3556-PRC: Mountain Railway Safety Enhancement Project [Package 1]. [adb:483351](https://www.adb.org/sites/default/files/tenders/prc3556-1-bb1-bb2-ifb.pdf)
- **Saw** 2018-11-29: ADB project 50347-002, ADB approves Dushanbe Water Supply and Sanitation Project (Supplemental Financing) (construction; executing agency: State Executive Authority of Dushanbe City) (50347-002). [source](https://www.adb.org/projects/50347-002/main)  
  **Predicted** If ADB approves an investment project whose number is not yet in any invitation for bids, expect a goods invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 730 days. Window closes 2020-11-28.  
  **Happened** 2020-08-31, 641 days later: ADB project 50347-002, 50347-002: 0612-TAJ: Dushanbe Water Supply and Sanitation Project. [adb:633541](https://www.adb.org/sites/default/files/tenders/taj-50347-002-ifb-goods-01-omeq-final.pdf)
- **Saw** 2018-12-19: ADB project 48443-002, ADB approves Hunan Xiangjiang River Watershed Existing Solid Waste Comprehensive Treatment Project (construction; executing agency: Bureau of Finance, Hunan Province) (48443-002). [source](https://www.adb.org/projects/48443-002/main)  
  **Predicted** If ADB approves an investment project whose number is not yet in any invitation for bids, expect a goods invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 730 days. Window closes 2020-12-18.  
  **Happened** 2020-06-08, 537 days later: ADB project 48443-002, 48443-002: 12 PRC: Hunan Xiangjiang River Watershed Existing Solid Waste Comprehensive Treatment Project (E-X02). [adb:611051](https://www.adb.org/sites/default/files/tenders/prc48443-002-e-zx02.pdf)
- **Saw** 2023-11-28: ADB project 51296-002, ADB approves Chattogram Hill Tracts Inclusive and Resilient Urban Water Supply and Sanitation Project (construction; executing agency: Department of Public Health Engineering) (51296-002). [source](https://www.adb.org/projects/51296-002/main)  
  **Predicted** If ADB approves an investment project whose number is not yet in any invitation for bids, expect a goods invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 730 days. Window closes 2025-11-27.  
  **Happened** 2024-01-10, 43 days later: ADB project 51296-002, 51296-002: 4366-BAN: Chattogram Hill Tracts Inclusive and Resilient Urban Water Supply and Sanitation Project [Contract Package No. W-15/LPS]. [adb:937591](https://www.adb.org/sites/default/files/tenders/ban4366-w-15-lps-ifb.pdf)
- **Saw** 2024-11-06: ADB project 56073-001, ADB approves Climate-Resilient Landscapes and Livelihoods Project (other; executing agency: Ministry of Forests and Environment) (56073-001). [source](https://www.adb.org/projects/56073-001/main)  
  **Predicted** If ADB approves an investment project whose number is not yet in any invitation for bids, expect a goods invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 730 days. Window closes 2026-11-06.  
  **Happened** 2025-06-13, 219 days later: ADB project 56073-001, 56073-001: 0972-NEP: Climate-Resilient Landscapes and Livelihoods Project [G-01]. [adb:1061151](https://www.adb.org/sites/default/files/tenders/nep0972-g-01-ifb.pdf)

Signals with no tender (false alarms): 2024-04-20 ADB project 34418-025 (34418-025); 2019-08-16 ADB project 50394-002 (50394-002); 2021-12-08 ADB project 53372-001 (53372-001).

Corpus: 4,720,359 notices (2,120,847 calls), 2017-02-23 to 2026-11-25; plus lab/corpus_extra/w4df-adb-goods-notices.jsonl (943 tenders). Thresholds: lab/bench.py, top of file.

# PROVEN: ADB: investment project approved and its number not yet on the tender list, then the first invitation for bids filed under the project number

**Idea.** The approval signal kept only where no invitation for bids has yet quoted the project number on the approval day (the reader checks the public tender list that day): projects without advance contracting.
**Rule.** If ADB approves an investment project whose number is not yet in any invitation for bids, expect an invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** ADB IATI activity files (CC BY)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 496 in the file, 370 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 32%: 117 of 370 (95% interval 27% to 37%) |
| Baseline 1: same organisations, random days away from the signal's own window | 44% (organisation level; after the signal: 72%; n=268) |
| Baseline 2: matched organisations without the signal | 34% (249 control organisations) |
| Same organisations, same length of time just before the signal | 34% |
| Lift over random days | 1.64 (95% interval 1.41 to 1.92) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 2.00 (95% interval 1.62 to 2.48) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 222 codes ever seen in a notice |
| Lead time (signal to tender) | median 284.0 days; middle half 146.0 to 467.0; 94% at least 30 days ahead (n=117) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 429 | 21% (89) | n/a (0 of 0) | 1.51 |
| balanced | 730 | 370 | 32% (117) | n/a (0 of 0) | 1.64 |
| wide | 1095 | 307 | 36% (111) | n/a (0 of 0) | 1.56 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 370 scoreable signals (need 30)
- PASS **hit rate**: 32%, 95% interval 27% to 37% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 184 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.64 (95% interval 1.41 to 1.92) over a baseline of 44%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 284.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-12-01: before 29% (76 of 259), after 37% (41 of 111)

## Leakage
- Signals with any linked tender: 184. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (0.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 222; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 38.

## Out of time
- cut 2022-12-01: before 29% (76 of 259), after 37% (41 of 111). Holds.

## Organisations
- 496 organisations in the signals, 357 found as buyers in the corpus (218 exact name, 0 by name inside name, 139 by key words, 0 by national id); 139 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2019-06-03: ADB project 49387-003, ADB approves Second Greater Mekong Subregion Tourism Infrastructure for Inclusive Growth Project (transport; executing agency: Hoa Binh Provincial People&apos;s Committee) (49387-003). [source](https://www.adb.org/projects/49387-003/main)  
  **Predicted** If ADB approves an investment project whose number is not yet in any invitation for bids, expect an invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 730 days. Window closes 2021-06-02.  
  **Happened** 2020-12-18, 564 days later: ADB project 49387-003, 49387-003: Loan 3757-VIE: Second Greater Mekong Subregion Tourism Infrastructure for Inclusive Growth Project [TIIGP2-VIE-W06]. [adb:664131](https://www.adb.org/sites/default/files/tenders/vie3757-tiigp2-vie-w06-ifb.pdf)
- **Saw** 2020-04-09: ADB project 42019-014, ADB approves Multimodal Passenger Hub and Railway Maintenance Project (transport; executing agency: China Railway Corporation (Formerly Ministry of Railways)) (42019-014). [source](https://www.adb.org/projects/42019-014/main)  
  **Predicted** If ADB approves an investment project whose number is not yet in any invitation for bids, expect an invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 730 days. Window closes 2022-04-09.  
  **Happened** 2021-01-18, 284 days later: ADB project 42019-014, 42019-014: 3797-PRC: Multimodal Passenger Hub and Railway Maintenance Project (CW-1). [adb:671586](https://www.adb.org/sites/default/files/tenders/prc3797-cw1-rev.pdf)
- **Saw** 2023-10-05: ADB project 48186-008, ADB approves Regional Road Development and Maintenance Project (Phase 3) (transport; executing agency: Ministry of Road and Transport Development of Mongolia) (48186-008). [source](https://www.adb.org/projects/48186-008/main)  
  **Predicted** If ADB approves an investment project whose number is not yet in any invitation for bids, expect an invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 730 days. Window closes 2025-10-04.  
  **Happened** 2024-02-28, 146 days later: ADB project 48186-008, 48186-008: Loan 4342/4343-MON (P48186-008): Regional Road Development and Maintenance Project (Phase 3) [CW1 Khovd – Ulaangom Road]. [adb:950796](https://www.adb.org/sites/default/files/tenders/mon4342-4343-cw1-ifb.pdf)
- **Saw** 2024-01-17: ADB project 55346-001, ADB approves Urban Resilience and Livability Improvement Project (construction; executing agency: Ministry of Urban Development) (55346-001). [source](https://www.adb.org/projects/55346-001/main)  
  **Predicted** If ADB approves an investment project whose number is not yet in any invitation for bids, expect an invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 730 days. Window closes 2026-01-16.  
  **Happened** 2024-03-06, 49 days later: ADB project 55346-001, 55346-001: 4433-NEP/0927-NEP: Urban Resilience and Livability Improvement Project. [adb:957181](https://www.adb.org/sites/default/files/tenders/nep-4433-urlip-sdn-cw01-ifb-final-ext.pdf)
- **Saw** 2024-11-27: ADB project 51335-001, ADB approves Luganville Resilient Urban Water Supply and Sanitation Project (construction; executing agency: Ministry of Finance & Economic Management) (51335-001). [source](https://www.adb.org/projects/51335-001/main)  
  **Predicted** If ADB approves an investment project whose number is not yet in any invitation for bids, expect an invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 730 days. Window closes 2026-11-27.  
  **Happened** 2026-03-09, 467 days later: ADB project 51335-001, 51335-001: Loan 4490/Grant 0966-VAN: Luganville Resilient Urban Water Supply and Sanitation Project [CW-1]. [adb:1130501](https://www.adb.org/sites/default/files/tenders/van4490-0966-cw-1-ifb-orig-2.pdf)

Signals with no tender (false alarms): 2024-04-20 ADB project 34418-025 (34418-025); 2022-12-15 ADB project 51131-003 (51131-003); 2023-04-20 ADB project 54056-002 (54056-002).

Corpus: 4,720,359 notices (2,120,847 calls), 2017-01-06 to 2026-11-27; plus lab/corpus_extra/w4df-adb-notices.jsonl (4856 tenders). Thresholds: lab/bench.py, top of file.

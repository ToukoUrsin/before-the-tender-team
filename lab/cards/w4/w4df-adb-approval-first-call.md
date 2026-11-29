# PARTIAL: ADB: investment project approved, then the first invitation for bids filed under the project number

**Idea.** When the Asian Development Bank approves an investment project, an international invitation for bids filed under that project number follows within two years for about a third of them.
**Rule.** If ADB approves an investment project, expect an invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** ADB IATI activity files (CC BY)

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (174 of 358 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.72 (95% interval 1.49 to 1.98) over a baseline of 38%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (21% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 672 in the file, 510 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 37%: 191 of 510 (95% interval 33% to 42%) |
| Baseline 1: same organisations, random days away from the signal's own window | 38% (organisation level; after the signal: 66%; n=405) |
| Baseline 2: matched organisations without the signal | 32% (264 control organisations) |
| Same organisations, same length of time just before the signal | 53% |
| Lift over random days | 1.72 (95% interval 1.49 to 1.98) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.98 (95% interval 1.66 to 2.36) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 176 of 398 codes ever seen in a notice |
| Lead time (signal to tender) | median 260.0 days; middle half 100.5 to 443.5; 93% at least 30 days ahead (n=191) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 589 | 26% (151) | n/a (0 of 0) | 1.62 |
| balanced | 730 | 510 | 37% (191) | n/a (0 of 0) | 1.72 |
| wide | 1095 | 426 | 43% (183) | n/a (0 of 0) | 1.60 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 510 scoreable signals (need 30)
- PASS **hit rate**: 37%, 95% interval 33% to 42% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 174 of 358 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.72 (95% interval 1.49 to 1.98) over a baseline of 38%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 21% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 260.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-11-10: before 36% (128 of 357), after 41% (63 of 153)

## Leakage
- Signals with any linked tender: 358. Tender on or before the signal (and none after): 75. Same procedure as the signal: 0. Share not ahead: 21%.
- Hits inside 7 days: 2 (1.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 398; already in a notice on or before the signal date: 176; only ever in awards, direct awards or prior notices (no call): 40.

## Out of time
- cut 2022-11-10: before 36% (128 of 357), after 41% (63 of 153). Holds.

## Organisations
- 672 organisations in the signals, 530 found as buyers in the corpus (389 exact name, 1 by name inside name, 140 by key words, 0 by national id); 142 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2019-01-17: ADB project 50275-002, ADB approves Science And Technology Human Resource Development Project (other; executing agency: Ministry of Education) (50275-002). [source](https://www.adb.org/projects/50275-002/main)  
  **Predicted** If ADB approves an investment project, expect an invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 730 days. Window closes 2021-01-16.  
  **Happened** 2019-02-27, 41 days later: ADB project 50275-002, 50275-002: 3698/3699-SRI:Science and Technology Human Resource Development Project [STHRD/RJ-E5]. [adb:487786](https://www.adb.org/sites/default/files/tenders/sri3698-rj-e5-ifb-ext.pdf)
- **Saw** 2019-06-03: ADB project 49387-003, ADB approves Second Greater Mekong Subregion Tourism Infrastructure for Inclusive Growth Project (transport; executing agency: Hoa Binh Provincial People&apos;s Committee) (49387-003). [source](https://www.adb.org/projects/49387-003/main)  
  **Predicted** If ADB approves an investment project, expect an invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 730 days. Window closes 2021-06-02.  
  **Happened** 2020-12-18, 564 days later: ADB project 49387-003, 49387-003: Loan 3757-VIE: Second Greater Mekong Subregion Tourism Infrastructure for Inclusive Growth Project [TIIGP2-VIE-W06]. [adb:664131](https://www.adb.org/sites/default/files/tenders/vie3757-tiigp2-vie-w06-ifb.pdf)
- **Saw** 2020-05-26: ADB project 52023-001, ADB approves Henan Dengzhou Integrated River Restoration and Ecological Protection Project (construction; executing agency: Dengzhou City Government) (52023-001). [source](https://www.adb.org/projects/52023-001/main)  
  **Predicted** If ADB approves an investment project, expect an invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 730 days. Window closes 2022-05-26.  
  **Happened** 2021-02-10, 260 days later: ADB project 52023-001, 52023-001: PRC 52023-001: Henan Dengzhou Integrated River Restoration and Ecological Protection Project (EP-CW-10). [adb:677781](https://www.adb.org/sites/default/files/tenders/prc52023-001-ep-cw10.pdf)
- **Saw** 2022-12-14: ADB project 52201-001, ADB approves Civil Aviation Development Investment Project II (other; executing agency: National Airports Corporation) (52201-001). [source](https://www.adb.org/projects/52201-001/main)  
  **Predicted** If ADB approves an investment project, expect an invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 730 days. Window closes 2024-12-13.  
  **Happened** 2023-03-24, 100 days later: ADB project 52201-001, 52201-001: L4267/4277-PNG: Civil Aviation Development Investment Project II. [adb:870831](https://www.adb.org/sites/default/files/tenders/png4267-4277-cadip-ii-42-2a1-cw3-final.pdf)
- **Saw** 2022-12-28: ADB project 53335-001, ADB approves Assam South Asia Subregional Economic Cooperation Corridor Connectivity Improvement Project (transport; executing agency: Public Works (Roads) Department, Government of Assam) (53335-001). [source](https://www.adb.org/projects/53335-001/main)  
  **Predicted** If ADB approves an investment project, expect an invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 730 days. Window closes 2024-12-27.  
  **Happened** 2024-03-15, 443 days later: ADB project 53335-001, 53335-001 : L4265-IND: Assam South Asia Subregional Economic Cooperation Corridor Connectivity Improvement Project (ASCCIP) [A/RI-8A]. [adb:954276](https://www.adb.org/sites/default/files/tenders/ind4265-asccip-ri-8a-ifb.pdf)

Signals with no tender (false alarms): 2024-04-20 ADB project 34418-025 (34418-025); 2021-09-30 ADB project 51012-003 (51012-003); 2024-05-17 ADB project 53290-002 (53290-002).

Corpus: 4,720,359 notices (2,120,847 calls), 2017-01-06 to 2026-11-27; plus lab/corpus_extra/w4df-adb-notices.jsonl (4856 tenders). Thresholds: lab/bench.py, top of file.

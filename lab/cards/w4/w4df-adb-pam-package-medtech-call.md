# PARTIAL: ADB: a medical or laboratory equipment package named in the project administration manual, then the invitation quoting that package number

**Idea.** As w4df-adb-pam-package-call, only goods packages whose description names medical or laboratory equipment (imaging, laboratory, sterilisation, intensive care, cold chain, medical gas, medical furniture and supplies); read per object: vehicles and ambulances, vaccines, IT platforms, communication gear, waste plant and training simulators are left out.
**Rule.** If an ADB project administration manual lists a medical or laboratory equipment package still planned ahead, expect an invitation for bids filed under the same project number in the ADB tender list (adb.org/projects/tenders) whose list title or notice PDF quotes that package number, within 1,095 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** ADB project administration manual (or procurement plan where no manual is on file), procurement plan tables

**Verdict: PARTIAL.** fails: hit rate (4.7%, 95% interval 1.3% to 15% (lower end must reach 10%))

| | |
|---|---|
| Signals | 68 in the file, 43 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 4.7%: 2 of 43 (95% interval 1.3% to 15%) |
| Baseline 1: same organisations, random days away from the signal's own window | 19% (organisation level; after the signal: 83%; n=29) |
| Baseline 2: matched organisations without the signal | 43% (62 control organisations) |
| Same organisations, same length of time just before the signal | 23% |
| Lift over random days | 4.05 (95% interval 1.95 to 8.42) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.86 (95% interval 1.17 to 2.95) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 4 codes ever seen in a notice |
| Lead time (signal to tender) | median 772.0 days; middle half 771.0 to 773.0; 100% at least 30 days ahead (n=2) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 730 | 55 | 0% (0) | n/a (0 of 0) | 4.90 |
| balanced | 1095 | 43 | 4.7% (2) | n/a (0 of 0) | 4.05 |
| wide | 1460 | 25 | 4.0% (1) | n/a (0 of 0) | 5.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 43 scoreable signals (need 30)
- FAIL **hit rate**: 4.7%, 95% interval 1.3% to 15% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 4 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 4.05 (95% interval 1.95 to 8.42) over a baseline of 19%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 53 of 68 dates are estimates; scored 30 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 772.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-01-21: before 3.0% (1 of 33), after 10% (1 of 10)

## Leakage
- Signals with any linked tender: 4. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 53. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 4; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2023-01-21: before 3.0% (1 of 33), after 10% (1 of 10). Holds.

## Organisations
- 24 organisations in the signals, 17 found as buyers in the corpus (13 exact name, 0 by name inside name, 4 by key words, 0 by national id); 7 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2019-01-30: ADB project 51010-002, goods package G04: Medical Bags for General Practitioners and Nurses | estimate 450,900.00 $ | method OCB | planned advertisement Q1 / 2021 (51010-002/G04). [source](https://www.adb.org/sites/default/files/project-documents/51010/51010-002-pam-en.pdf)  
  **Predicted** If an ADB project administration manual lists a medical or laboratory equipment package still planned ahead, expect an invitation for bids filed under the same project number in the ADB tender list (adb.org/projects/tenders) whose list title or notice PDF quotes that package number, within 1,095 days. Window closes 2022-01-29.  
  **Happened** 2021-03-10, 770 days later: ADB project 51010-002, 51010-002: 0627-TAJ: Maternal and Child Health Integrated Care Project (MCHICP). [adb:683951](https://www.adb.org/sites/default/files/tenders/taj-0627-ifb-g04-final.pdf)
- **Saw** 2023-01-22: ADB project 54118-001, goods package YA-P2.2-G03: Original hospital site: Medical Equipment Upgrades | estimate 5,000,000.00 $ | method OCB | planned advertisement Q2 / 2023 (54118-001/YA-P2.2-G03). [source](https://www.adb.org/sites/default/files/project-documents/54118/54118-001-pam-en.pdf)  
  **Predicted** If an ADB project administration manual lists a medical or laboratory equipment package still planned ahead, expect an invitation for bids filed under the same project number in the ADB tender list (adb.org/projects/tenders) whose list title or notice PDF quotes that package number, within 1,095 days. Window closes 2026-01-21.  
  **Happened** 2025-03-06, 774 days later: ADB project 54118-001, 54118-001: Strengthening Public Health Institutions Building Project. [adb:1042326](https://www.adb.org/sites/default/files/tenders/prc4224-ya-p22-g053-ifb.pdf)

Signals with no tender (false alarms): 2020-01-09 ADB project 40354-017 (40354-017/G8); 2022-01-22 ADB project 51384-001 (51384-001/G-WH-02); 2023-01-22 ADB project 54118-001 (54118-001/GY-CG5).

Corpus: 4,720,359 notices (2,120,847 calls), 2017-01-06 to 2026-11-27; plus lab/corpus_extra/w4df-adb-package-notices.jsonl (3786 tenders). Thresholds: lab/bench.py, top of file.

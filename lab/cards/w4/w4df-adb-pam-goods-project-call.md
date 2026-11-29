# PROVEN: ADB: the project administration manual lists goods packages planned ahead, then the first goods invitation under the project

**Idea.** Project-level reading of the same document: no package number needed, the first goods invitation quoting the project number counts. Kept only where no goods invitation has quoted the project number by the document day.
**Rule.** If an ADB project administration manual lists at least one goods package still planned ahead and no goods invitation has yet quoted the project number, expect a goods invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** ADB project administration manual (or procurement plan where no manual is on file), procurement plan tables

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 51 in the file, 40 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 32%: 13 of 40 (95% interval 20% to 48%) |
| Baseline 1: same organisations, random days away from the signal's own window | 52% (organisation level; after the signal: 88%; n=34) |
| Baseline 2: matched organisations without the signal | 15% (35 control organisations) |
| Same organisations, same length of time just before the signal | 56% |
| Lift over random days | 1.68 (95% interval 1.19 to 2.37) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 5.04 (95% interval 1.38 to 18.41) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 20 codes ever seen in a notice |
| Lead time (signal to tender) | median 425.0 days; middle half 229.0 to 587.0; 92% at least 30 days ahead (n=13) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 45 | 16% (7) | n/a (0 of 0) | 1.31 |
| balanced | 730 | 40 | 32% (13) | n/a (0 of 0) | 1.68 |
| wide | 1095 | 31 | 45% (14) | n/a (0 of 0) | 1.96 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 40 scoreable signals (need 30)
- PASS **hit rate**: 32%, 95% interval 20% to 48% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 20 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.68 (95% interval 1.19 to 2.37) over a baseline of 52%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 45 of 51 dates are estimates; scored 30 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 425.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-01-27: before 36% (10 of 28), after 25% (3 of 12)

## Leakage
- Signals with any linked tender: 20. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (7.7%). Signals dated by an archive copy or an estimate: 45. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 20; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2023-01-27: before 36% (10 of 28), after 25% (3 of 12). Holds.

## Organisations
- 51 organisations in the signals, 44 found as buyers in the corpus (19 exact name, 0 by name inside name, 25 by key words, 0 by national id); 7 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2018-12-09: ADB project 50190-002, manual lists 1 goods package(s) planned ahead, e.g. G2: IT equipment for pilot health management information system (HMIS) (50190-002). [source](https://www.adb.org/sites/default/files/project-documents/50190/50190-002-pam-en.pdf)  
  **Predicted** If an ADB project administration manual lists at least one goods package still planned ahead and no goods invitation has yet quoted the project number, expect a goods invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 730 days. Window closes 2020-12-08.  
  **Happened** 2019-04-09, 121 days later: ADB project 50190-002, 50190-002: 3600-UZB: Primary Health Care Improvement Project [PHCIP/ICB-G1]. [adb:496246](https://www.adb.org/sites/default/files/tenders/uzb3600-g1-ifb.pdf)
- **Saw** 2021-07-21: ADB project 55078-001, manual lists 2 goods package(s) planned ahead, e.g. G01: Office Equipment and Furniture for Administration (55078-001). [source](https://www.adb.org/sites/default/files/project-documents/55078/55078-001-pam-en.pdf)  
  **Predicted** If an ADB project administration manual lists at least one goods package still planned ahead and no goods invitation has yet quoted the project number, expect a goods invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 730 days. Window closes 2023-07-21.  
  **Happened** 2023-05-17, 665 days later: ADB project 55078-001, 55078-001: 0791-TAJ: COVID-19 Vaccine Support Project under the Asia Pacific Vaccine Access Facility (APVAX) [G05]. [adb:883241](https://www.adb.org/sites/default/files/tenders/taj0791-g05-ifb.pdf)
- **Saw** 2022-09-04: ADB project 55083-001, manual lists 4 goods package(s) planned ahead, e.g. G-01: COVID-19 Vaccines (55083-001). [source](https://www.adb.org/sites/default/files/project-documents/55083/55083-001-pam-en.pdf)  
  **Predicted** If an ADB project administration manual lists at least one goods package still planned ahead and no goods invitation has yet quoted the project number, expect a goods invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 730 days. Window closes 2024-09-03.  
  **Happened** 2023-11-03, 425 days later: ADB project 55083-001, 55083-001: G9230-BHU: Responsive COVID-19 Vaccines for Recovery Project Under the Asia Pacific Vaccine Access Facility [MoH/APVAX/GD-03/2023/5149]. [adb:921466](https://www.adb.org/sites/default/files/tenders/bhu-g-03-mmu-ifb.pdf)
- **Saw** 2022-10-27: ADB project 55086-001, manual lists 9 goods package(s) planned ahead, e.g. G01: Vehicles purchased for timely and efficient delivery of vaccines: (4 land vehicles) (55086-001). [source](https://www.adb.org/sites/default/files/project-documents/55086/55086-001-pam-en.pdf)  
  **Predicted** If an ADB project administration manual lists at least one goods package still planned ahead and no goods invitation has yet quoted the project number, expect a goods invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 730 days. Window closes 2024-10-26.  
  **Happened** 2023-06-13, 229 days later: ADB project 55086-001, 55086-001: G0848-MLD: Responsive COVID-19 Vaccination for Recovery Project under ADB's Asia Pacific Vaccine Access Facility (APVAX). [adb:887691](https://www.adb.org/sites/default/files/tenders/mld0848-g01-1.pdf)
- **Saw** 2024-08-27: ADB project 54111-008, manual lists 11 goods package(s) planned ahead, e.g. G01: Laboratory Equipment (54111-008). [source](https://www.adb.org/sites/default/files/project-documents/54111/54111-008-pam-en.pdf)  
  **Predicted** If an ADB project administration manual lists at least one goods package still planned ahead and no goods invitation has yet quoted the project number, expect a goods invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 730 days. Window closes 2026-08-27.  
  **Happened** 2026-04-06, 587 days later: ADB project 54111-008, 54111-008 : 0958-TAJ: Resilient Livelihoods and Empowerment of Rural Women Project [G12]. [adb:1136851](https://www.adb.org/sites/default/files/tenders/taj0958-g12-ifb.pdf)

Signals with no tender (false alarms): 2020-01-09 ADB project 40354-017 (40354-017); 2023-01-21 ADB project 53290-001 (53290-001); 2024-01-11 ADB project 50236-003 (50236-003).

Corpus: 4,720,359 notices (2,120,847 calls), 2017-02-23 to 2026-11-25; plus lab/corpus_extra/w4df-adb-goods-notices.jsonl (943 tenders). Thresholds: lab/bench.py, top of file.

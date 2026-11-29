# PARTIAL: ADB: a package planned for international or open competitive bidding in the project administration manual, then the invitation quoting that package number

**Idea.** As w4df-adb-pam-package-call, only packages whose planned method is international or open competitive bidding (ICB / OCB): the ones ADB advertises on its own site.
**Rule.** If an ADB project administration manual lists a package planned for international or open competitive bidding, expect an invitation for bids filed under the same project number in the ADB tender list (adb.org/projects/tenders) whose list title or notice PDF quotes that package number, within 1,095 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** ADB project administration manual (or procurement plan where no manual is on file), procurement plan tables

**Verdict: PARTIAL.** fails: hit rate (7.0%, 95% interval 4.9% to 10% (lower end must reach 10%)); fails: holds after the cut date (cut 2023-01-27: before 9.3% (26 of 278), after 1.7% (2 of 119))

| | |
|---|---|
| Signals | 534 in the file, 397 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 7.0%: 28 of 397 (95% interval 4.9% to 10%) |
| Baseline 1: same organisations, random days away from the signal's own window | 10% (organisation level; after the signal: 96%; n=237) |
| Baseline 2: matched organisations without the signal | 53% (149 control organisations) |
| Same organisations, same length of time just before the signal | 13% |
| Lift over random days | 9.04 (95% interval 6.25 to 13.08) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.81 (95% interval 1.61 to 2.05) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 2 of 46 codes ever seen in a notice |
| Lead time (signal to tender) | median 413.0 days; middle half 349.2 to 771.0; 100% at least 30 days ahead (n=28) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 730 | 451 | 5.8% (26) | n/a (0 of 0) | 6.26 |
| balanced | 1095 | 397 | 7.0% (28) | n/a (0 of 0) | 9.04 |
| wide | 1460 | 143 | 9.1% (13) | n/a (0 of 0) | 1.92 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 397 scoreable signals (need 30)
- FAIL **hit rate**: 7.0%, 95% interval 4.9% to 10% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 2 of 46 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 9.04 (95% interval 6.25 to 13.08) over a baseline of 10%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 473 of 534 dates are estimates; scored 30 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 4.3% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 413.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-01-27: before 9.3% (26 of 278), after 1.7% (2 of 119)

## Leakage
- Signals with any linked tender: 46. Tender on or before the signal (and none after): 2. Same procedure as the signal: 0. Share not ahead: 4.3%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 473. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 46; already in a notice on or before the signal date: 2; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2023-01-27: before 9.3% (26 of 278), after 1.7% (2 of 119). Does not hold.

## Organisations
- 61 organisations in the signals, 47 found as buyers in the corpus (38 exact name, 0 by name inside name, 9 by key words, 0 by national id); 14 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2018-11-02: ADB project 48493-002, works package MPSDP/GSP/Works/01: Construction of Global Skills Park | estimate 54.94 $ million | method ICB | planned advertisement Q1/2019 (48493-002/MPSDP/GSP/WORKS/01). [source](https://www.adb.org/sites/default/files/project-documents/48493/48493-002-pam-en.pdf)  
  **Predicted** If an ADB project administration manual lists a package planned for international or open competitive bidding, expect an invitation for bids filed under the same project number in the ADB tender list (adb.org/projects/tenders) whose list title or notice PDF quotes that package number, within 1,095 days. Window closes 2021-11-01.  
  **Happened** 2019-10-03, 335 days later: ADB project 48493-002, 48493-002: 3710-IND: Madhya Pradesh Skills Development Project [MPSDP/GSP/Works/01]. [adb:529591](https://www.adb.org/sites/default/files/tenders/ind3710-mpsdp-gsp-w01-ifb-final-ext2.pdf)
- **Saw** 2019-01-30: ADB project 51010-002, goods package G04: Medical Bags for General Practitioners and Nurses | estimate 450,900.00 $ | method OCB | planned advertisement Q1 / 2021 (51010-002/G04). [source](https://www.adb.org/sites/default/files/project-documents/51010/51010-002-pam-en.pdf)  
  **Predicted** If an ADB project administration manual lists a package planned for international or open competitive bidding, expect an invitation for bids filed under the same project number in the ADB tender list (adb.org/projects/tenders) whose list title or notice PDF quotes that package number, within 1,095 days. Window closes 2022-01-29.  
  **Happened** 2021-03-10, 770 days later: ADB project 51010-002, 51010-002: 0627-TAJ: Maternal and Child Health Integrated Care Project (MCHICP). [adb:683951](https://www.adb.org/sites/default/files/tenders/taj-0627-ifb-g04-final.pdf)
- **Saw** 2022-10-27: ADB project 55086-001, goods package IT01: Installation of new servers and procurement of 30 kva UPS for server room | estimate 427,000 $ | method OCB | planned advertisement Q4 2022 (55086-001/IT01). [source](https://www.adb.org/sites/default/files/project-documents/55086/55086-001-pam-en.pdf)  
  **Predicted** If an ADB project administration manual lists a package planned for international or open competitive bidding, expect an invitation for bids filed under the same project number in the ADB tender list (adb.org/projects/tenders) whose list title or notice PDF quotes that package number, within 1,095 days. Window closes 2025-10-26.  
  **Happened** 2023-11-23, 392 days later: ADB project 55086-001, 55086-001: G0848-MLD: Responsive COVID-19 Vaccination for Recovery Project under the Asia Pacific Vaccine Access Facility (APVAX) [IT01]. [adb:926716](https://www.adb.org/sites/default/files/tenders/mld0848-it01-ifb.pdf)
- **Saw** 2022-10-27: ADB project 55086-001, goods package G01: Vehicles purchased for timely and efficient delivery of vaccines: (4 land vehicles) | estimate 169,600 $ | method OCB | planned advertisement Q4 2022 (55086-001/G01). [source](https://www.adb.org/sites/default/files/project-documents/55086/55086-001-pam-en.pdf)  
  **Predicted** If an ADB project administration manual lists a package planned for international or open competitive bidding, expect an invitation for bids filed under the same project number in the ADB tender list (adb.org/projects/tenders) whose list title or notice PDF quotes that package number, within 1,095 days. Window closes 2025-10-26.  
  **Happened** 2023-06-13, 229 days later: ADB project 55086-001, 55086-001: G0848-MLD: Responsive COVID-19 Vaccination for Recovery Project under ADB's Asia Pacific Vaccine Access Facility (APVAX). [adb:887691](https://www.adb.org/sites/default/files/tenders/mld0848-g01-1.pdf)
- **Saw** 2022-12-03: ADB project 53120-001, goods package CAWRMP-NGP-01: Improvement of the operation of Jondor canals (SCADA) | estimate 634,745 $ | method OCB | planned advertisement Q1 2024 (53120-001/CAWRMP-NGP-01). [source](https://www.adb.org/sites/default/files/project-documents/53120/53120-001-pam-en.pdf)  
  **Predicted** If an ADB project administration manual lists a package planned for international or open competitive bidding, expect an invitation for bids filed under the same project number in the ADB tender list (adb.org/projects/tenders) whose list title or notice PDF quotes that package number, within 1,095 days. Window closes 2025-12-02.  
  **Happened** 2025-09-19, 1021 days later: ADB project 53120-001, 53120-001: 4207-UZB (COL) – Climate Adaptive Water Resources Management in the Aral Sea Basin Sector Project [CAWRMP-NGP-01]. [adb:1084826](https://www.adb.org/sites/default/files/tenders/uzb0842-cawrmp-ngp-01.pdf)

Signals with no tender (false alarms): 2018-12-09 ADB project 50190-002 (50190-002/G2); 2023-01-22 ADB project 54118-001 (54118-001/FC-GS-06); 2023-01-27 ADB project 54027-002 (54027-002/SD-YGC-CW06).

Corpus: 4,720,359 notices (2,120,847 calls), 2017-01-06 to 2026-11-27; plus lab/corpus_extra/w4df-adb-package-notices.jsonl (3786 tenders). Thresholds: lab/bench.py, top of file.

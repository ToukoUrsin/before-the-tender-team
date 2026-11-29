# PARTIAL: ADB health projects: a goods package named in the project administration manual, then the invitation quoting that package number

**Idea.** As w4df-adb-pam-package-call, goods packages of health projects only (medical and laboratory equipment, ambulances, furniture, IT).
**Rule.** If the project administration manual of an ADB health project lists a goods package still planned ahead, expect an invitation for bids filed under the same project number in the ADB tender list (adb.org/projects/tenders) whose list title or notice PDF quotes that package number, within 1,095 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** ADB project administration manual (or procurement plan where no manual is on file), procurement plan tables

**Verdict: PARTIAL.** fails: hit rate (5.9%, 95% interval 3.2% to 10% (lower end must reach 10%))

| | |
|---|---|
| Signals | 250 in the file, 171 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 5.9%: 10 of 171 (95% interval 3.2% to 10%) |
| Baseline 1: same organisations, random days away from the signal's own window | 16% (organisation level; after the signal: 79%; n=121) |
| Baseline 2: matched organisations without the signal | 43% (71 control organisations) |
| Same organisations, same length of time just before the signal | 17% |
| Lift over random days | 4.94 (95% interval 3.25 to 7.52) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.82 (95% interval 1.45 to 2.29) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 16 codes ever seen in a notice |
| Lead time (signal to tender) | median 719.5 days; middle half 456.2 to 893.2; 100% at least 30 days ahead (n=10) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 730 | 197 | 2.5% (5) | n/a (0 of 0) | 4.15 |
| balanced | 1095 | 171 | 5.9% (10) | n/a (0 of 0) | 4.94 |
| wide | 1460 | 125 | 4.8% (6) | n/a (0 of 0) | 4.57 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 171 scoreable signals (need 30)
- FAIL **hit rate**: 5.9%, 95% interval 3.2% to 10% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 16 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 4.94 (95% interval 3.25 to 7.52) over a baseline of 16%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 224 of 250 dates are estimates; scored 30 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 719.5 days (need 30)
- PASS **holds after the cut date**: cut 2022-10-27: before 4.8% (6 of 125), after 8.7% (4 of 46)

## Leakage
- Signals with any linked tender: 16. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 224. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 16; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2022-10-27: before 4.8% (6 of 125), after 8.7% (4 of 46). Holds.

## Organisations
- 35 organisations in the signals, 26 found as buyers in the corpus (20 exact name, 0 by name inside name, 6 by key words, 0 by national id); 9 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-10-27: ADB project 55086-001, goods package IT02: Procurement of 20 manageable switches (48 ports), 24 port manageable switch for atolls, Procurement of Cat6 Ethernet, SD WAN connectivity initial hardware - 1 firewall for each atoll hospital, 1 switc | estimate 390,000 $ | method OCB | planned advertisement Q4 2022 (55086-001/IT02). [source](https://www.adb.org/sites/default/files/project-documents/55086/55086-001-pam-en.pdf)  
  **Predicted** If the project administration manual of an ADB health project lists a goods package still planned ahead, expect an invitation for bids filed under the same project number in the ADB tender list (adb.org/projects/tenders) whose list title or notice PDF quotes that package number, within 1,095 days. Window closes 2025-10-26.  
  **Happened** 2024-01-04, 434 days later: ADB project 55086-001, 55086-001: G0848-MLD: Responsive COVID-19 Vaccination for Recovery Project under the Asia Pacific Vaccine Access Facility (APVAX) [IT02]. [adb:936521](https://www.adb.org/sites/default/files/tenders/mld0848-apvax-it02-ifb.pdf)
- **Saw** 2022-10-27: ADB project 55086-001, goods package G01: Vehicles purchased for timely and efficient delivery of vaccines: (4 land vehicles) | estimate 169,600 $ | method OCB | planned advertisement Q4 2022 (55086-001/G01). [source](https://www.adb.org/sites/default/files/project-documents/55086/55086-001-pam-en.pdf)  
  **Predicted** If the project administration manual of an ADB health project lists a goods package still planned ahead, expect an invitation for bids filed under the same project number in the ADB tender list (adb.org/projects/tenders) whose list title or notice PDF quotes that package number, within 1,095 days. Window closes 2025-10-26.  
  **Happened** 2023-06-13, 229 days later: ADB project 55086-001, 55086-001: G0848-MLD: Responsive COVID-19 Vaccination for Recovery Project under ADB's Asia Pacific Vaccine Access Facility (APVAX). [adb:887691](https://www.adb.org/sites/default/files/tenders/mld0848-g01-1.pdf)
- **Saw** 2023-01-22: ADB project 54118-001, goods package YA-P1.1-G05: Women and Children's Branch: Medical Technology Purification | estimate 3,910,000.00 $ | method OCB | planned advertisement Q3 / 2023 (54118-001/YA-P1.1-G05). [source](https://www.adb.org/sites/default/files/project-documents/54118/54118-001-pam-en.pdf)  
  **Predicted** If the project administration manual of an ADB health project lists a goods package still planned ahead, expect an invitation for bids filed under the same project number in the ADB tender list (adb.org/projects/tenders) whose list title or notice PDF quotes that package number, within 1,095 days. Window closes 2026-01-21.  
  **Happened** 2024-11-21, 669 days later: ADB project 54118-001, 54118-001: Strengthening Public Health Institutions Building Project. [adb:1015871](https://www.adb.org/sites/default/files/tenders/prc4224-ya-p11-g05-ifb.pdf)
- **Saw** 2023-01-22: ADB project 54118-001, goods package YA-P2.2-G03: Original hospital site: Medical Equipment Upgrades | estimate 5,000,000.00 $ | method OCB | planned advertisement Q2 / 2023 (54118-001/YA-P2.2-G03). [source](https://www.adb.org/sites/default/files/project-documents/54118/54118-001-pam-en.pdf)  
  **Predicted** If the project administration manual of an ADB health project lists a goods package still planned ahead, expect an invitation for bids filed under the same project number in the ADB tender list (adb.org/projects/tenders) whose list title or notice PDF quotes that package number, within 1,095 days. Window closes 2026-01-21.  
  **Happened** 2025-03-06, 774 days later: ADB project 54118-001, 54118-001: Strengthening Public Health Institutions Building Project. [adb:1042326](https://www.adb.org/sites/default/files/tenders/prc4224-ya-p22-g053-ifb.pdf)
- **Saw** 2023-01-22: ADB project 54118-001, goods package FC-GS-03: Medical Equipment Lot 1: Medical imaging equipment (CT, MRI, Dr) Lot 2: Equipment of nuclear medicine discipline, intervention room, anesthesiology department and critical medicine department Lot 3: E | estimate 41,414,072.00 $ | method OCB | planned advertisement None (54118-001/FC-GS-03). [source](https://www.adb.org/sites/default/files/project-documents/54118/54118-001-pam-en.pdf)  
  **Predicted** If the project administration manual of an ADB health project lists a goods package still planned ahead, expect an invitation for bids filed under the same project number in the ADB tender list (adb.org/projects/tenders) whose list title or notice PDF quotes that package number, within 1,095 days. Window closes 2026-01-21.  
  **Happened** 2025-10-17, 999 days later: ADB project 54118-001, 54118-001: Strengthening Public Health Institutions Building Project. [adb:1091916](https://www.adb.org/sites/default/files/tenders/prc4224-fc-gs-03-ifb.pdf)

Signals with no tender (false alarms): 2019-06-30 ADB project 49309-002 (49309-002/YC-TC-E21); 2019-12-22 ADB project 50391-001 (50391-001/TCM1-G4); 2023-01-22 ADB project 54118-001 (54118-001/GY-CG1).

Corpus: 4,720,359 notices (2,120,847 calls), 2017-01-06 to 2026-11-27; plus lab/corpus_extra/w4df-adb-package-notices.jsonl (3786 tenders). Thresholds: lab/bench.py, top of file.

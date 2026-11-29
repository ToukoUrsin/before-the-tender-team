# PARTIAL: ADB: a goods or works package named in the project administration manual, then the invitation for bids under the same project that quotes that package number

**Idea.** The manual ADB posts when it approves a project lists every planned package with number, description, estimate and planned quarter; the invitation for bids later quotes the same package number.
**Rule.** If an ADB project administration manual lists a goods or works package still planned ahead, expect an invitation for bids filed under the same project number in the ADB tender list (adb.org/projects/tenders) whose list title or notice PDF quotes that package number, within 1,095 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** ADB project administration manual (or procurement plan where no manual is on file), procurement plan tables

**Verdict: PARTIAL.** fails: hit rate (6.9%, 95% interval 5.0% to 9.3% (lower end must reach 10%)); fails: holds after the cut date (cut 2023-01-27: before 8.5% (36 of 425), after 1.5% (2 of 130))

| | |
|---|---|
| Signals | 768 in the file, 555 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 6.9%: 38 of 555 (95% interval 5.0% to 9.3%) |
| Baseline 1: same organisations, random days away from the signal's own window | 15% (organisation level; after the signal: 91%; n=341) |
| Baseline 2: matched organisations without the signal | 53% (139 control organisations) |
| Same organisations, same length of time just before the signal | 14% |
| Lift over random days | 6.09 (95% interval 4.72 to 7.87) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.70 (95% interval 1.53 to 1.89) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 2 of 56 codes ever seen in a notice |
| Lead time (signal to tender) | median 567.0 days; middle half 371.2 to 794.0; 100% at least 30 days ahead (n=38) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 730 | 646 | 4.2% (27) | n/a (0 of 0) | 4.44 |
| balanced | 1095 | 555 | 6.9% (38) | n/a (0 of 0) | 6.09 |
| wide | 1460 | 244 | 9.4% (23) | n/a (0 of 0) | 2.52 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 555 scoreable signals (need 30)
- FAIL **hit rate**: 6.9%, 95% interval 5.0% to 9.3% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 2 of 56 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 6.09 (95% interval 4.72 to 7.87) over a baseline of 15%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 682 of 768 dates are estimates; scored 30 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 3.6% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 567.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-01-27: before 8.5% (36 of 425), after 1.5% (2 of 130)

## Leakage
- Signals with any linked tender: 56. Tender on or before the signal (and none after): 2. Same procedure as the signal: 0. Share not ahead: 3.6%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 682. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 56; already in a notice on or before the signal date: 2; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2023-01-27: before 8.5% (36 of 425), after 1.5% (2 of 130). Does not hold.

## Organisations
- 69 organisations in the signals, 55 found as buyers in the corpus (42 exact name, 0 by name inside name, 13 by key words, 0 by national id); 14 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2018-11-02: ADB project 48493-002, goods package MPSDP/ITI/Equipment/01: Procurement of ITI equipment for trades (i) basic cosmetology, (ii) dress making, (iii) fashion design technology, (iv) sewing technology | estimate 0.67 $ million | method NCB | planned advertisement Q4/2019 (48493-002/MPSDP/ITI/EQUIPMENT/01). [source](https://www.adb.org/sites/default/files/project-documents/48493/48493-002-pam-en.pdf)  
  **Predicted** If an ADB project administration manual lists a goods or works package still planned ahead, expect an invitation for bids filed under the same project number in the ADB tender list (adb.org/projects/tenders) whose list title or notice PDF quotes that package number, within 1,095 days. Window closes 2021-11-01.  
  **Happened** 2021-01-04, 794 days later: ADB project 48493-002, 48493-002: 3710-IND: Madhya Pradesh Skills Development Project [MPSDP/ITI/Equipment/01]. [adb:666891](https://www.adb.org/sites/default/files/tenders/ind3710-mpsdp-iti-equip01-ifb-ext.pdf)
- **Saw** 2020-06-12: ADB project 54173-001, works package W-01: Construction/ renovation / remodelling and supply/installation of equipment at designated land ports, construction of isolation units and critical care units | estimate 15.156 $ million | method OCB-N/RfQ | planned advertisement May/June 2020 (54173-001/W-01). [source](https://www.adb.org/sites/default/files/project-documents/54173/54173-001-pam-en.pdf)  
  **Predicted** If an ADB project administration manual lists a goods or works package still planned ahead, expect an invitation for bids filed under the same project number in the ADB tender list (adb.org/projects/tenders) whose list title or notice PDF quotes that package number, within 1,095 days. Window closes 2023-06-12.  
  **Happened** 2021-06-17, 370 days later: ADB project 54173-001, 54173-001: 3918-BAN(COL): COVID-19 Response Emergency Assistance Project [Package No. W-01 Lot 15]. [adb:708326](https://www.adb.org/sites/default/files/tenders/ban3918-w-01-lot15-ifb-ext.pdf)
- **Saw** 2023-01-06: ADB project 55131-001, works package CW-01: Civil works in Bishkek | estimate 1,550,000.00 $ | method OCB | planned advertisement Q4 / 2022 (55131-001/CW-01). [source](https://www.adb.org/sites/default/files/project-documents/55131/55131-001-pam-en.pdf)  
  **Predicted** If an ADB project administration manual lists a goods or works package still planned ahead, expect an invitation for bids filed under the same project number in the ADB tender list (adb.org/projects/tenders) whose list title or notice PDF quotes that package number, within 1,095 days. Window closes 2026-01-05.  
  **Happened** 2024-07-24, 565 days later: ADB project 55131-001, 55131-001: Civil Works in Bishkek. [adb:984456](https://www.adb.org/sites/default/files/tenders/55131kgz-cw-01-ifb.pdf)
- **Saw** 2023-01-22: ADB project 54118-001, goods package FC-GS-03: Medical Equipment Lot 1: Medical imaging equipment (CT, MRI, Dr) Lot 2: Equipment of nuclear medicine discipline, intervention room, anesthesiology department and critical medicine department Lot 3: E | estimate 41,414,072.00 $ | method OCB | planned advertisement None (54118-001/FC-GS-03). [source](https://www.adb.org/sites/default/files/project-documents/54118/54118-001-pam-en.pdf)  
  **Predicted** If an ADB project administration manual lists a goods or works package still planned ahead, expect an invitation for bids filed under the same project number in the ADB tender list (adb.org/projects/tenders) whose list title or notice PDF quotes that package number, within 1,095 days. Window closes 2026-01-21.  
  **Happened** 2025-10-17, 999 days later: ADB project 54118-001, 54118-001: Strengthening Public Health Institutions Building Project. [adb:1091916](https://www.adb.org/sites/default/files/tenders/prc4224-fc-gs-03-ifb.pdf)
- **Saw** 2023-05-17: ADB project 56339-001, works package LGED/W-1(A)/Sylhet-1: Road rehabilitation works in Sylhet District, Area R-1 | estimate 1.15 $ million | method OCB | planned advertisement Q2, 2023 (56339-001/LGED/W-1(A)/SYLHET-1). [source](https://www.adb.org/sites/default/files/project-documents/56339/56339-001-pam-en.pdf)  
  **Predicted** If an ADB project administration manual lists a goods or works package still planned ahead, expect an invitation for bids filed under the same project number in the ADB tender list (adb.org/projects/tenders) whose list title or notice PDF quotes that package number, within 1,095 days. Window closes 2026-05-16.  
  **Happened** 2024-02-05, 264 days later: ADB project 56339-001, 56339-001: 4305-BAN: Flood Reconstruction Emergency Assistance Project (FREAP) [LGED/W-1A/Sylhet-1]. [adb:943426](https://www.adb.org/sites/default/files/tenders/ban4305-lged-w-1a-sylhet-1-ifb.pdf)

Signals with no tender (false alarms): 2019-06-30 ADB project 49309-002 (49309-002/YC-XL-C01); 2023-01-22 ADB project 54118-001 (54118-001/GY-CG1); 2023-01-27 ADB project 54027-002 (54027-002/QH-DTC-CW01).

Corpus: 4,720,359 notices (2,120,847 calls), 2017-01-06 to 2026-11-27; plus lab/corpus_extra/w4df-adb-package-notices.jsonl (3786 tenders). Thresholds: lab/bench.py, top of file.

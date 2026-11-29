# PARTIAL: AfDB: project approved, then the first goods notice on the AfDB site list matched to the project

**Idea.** Same approval signal as w4df-afdb-approval-first-call, scored against the AfDB site list of notices (posting date as listed) instead of the notices AfDB links in IATI.
**Rule.** If AfDB approves a project, expect a goods notice on the AfDB notice list (afdb.org) that can be tied to the project (AfDB's own IATI link to the same file, or the project id, the loan or grant number or the project name printed in the notice) within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** AfDB IATI activity files

**Verdict: PARTIAL.** fails: hit rate (8.8%, 95% interval 7.1% to 11% (lower end must reach 10%))

| | |
|---|---|
| Signals | 1103 in the file, 838 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 8.8%: 74 of 838 (95% interval 7.1% to 11%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Placebo: the code in a notice on or before the signal date | 4 of 146 codes ever seen in a notice |
| Lead time (signal to tender) | median 435.5 days; middle half 256.2 to 607.8; 100% at least 30 days ahead (n=74) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 987 | 3.2% (32) | n/a (0 of 0) | n/a |
| balanced | 730 | 838 | 8.8% (74) | n/a (0 of 0) | n/a |
| wide | 1095 | 684 | 12% (79) | n/a (0 of 0) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 838 scoreable signals (need 30)
- FAIL **hit rate**: 8.8%, 95% interval 7.1% to 11% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 4 of 146 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 2.7% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 435.5 days (need 30)
- PASS **holds after the cut date**: cut 2023-03-08: before 7.1% (42 of 588), after 13% (32 of 250)

## Leakage
- Signals with any linked tender: 146. Tender on or before the signal (and none after): 4. Same procedure as the signal: 0. Share not ahead: 2.7%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 146; already in a notice on or before the signal date: 4; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2023-03-08: before 7.1% (42 of 588), after 13% (32 of 250). Holds.

## Organisations
- 1103 organisations in the signals, 0 found as buyers in the corpus (0 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1103 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2019-12-18: AfDB project P-ZW-KF0-012, AfDB approves Zimbabwe - Tax and Accountability Enhancement Project (TAEP) (other) (P-ZW-KF0-012). [source](https://mapafrica.afdb.org/en/projects/46002-P-ZW-KF0-012)  
  **Predicted** If AfDB approves a project, expect a goods notice on the AfDB notice list (afdb.org) that can be tied to the project (AfDB's own IATI link to the same file, or the project id, the loan or grant number or the project name printed in the notice) within 730 days. Window closes 2021-12-17.  
  **Happened** 2021-08-16, 607 days later: AfDB project P-ZW-KF0-012, SPN - Zimbabwe - Design, Supply and Installation of Tax and Revenue Management System (TaRMS) - TAEP. [afdbsite:f711912350cffe9d](https://www.afdb.org/en/documents/spn-zimbabwe-design-supply-and-installation-tax-and-revenue-management-system-tarms-taep)
- **Saw** 2021-01-25: AfDB project P-CF-AA0-010, AfDB approves Central African Republic - Resilience, Food and Nutrition Security Support Project in Kemo and Ouaka Prefectures (PARSANKO) (other) (P-CF-AA0-010). [source](https://mapafrica.afdb.org/en/projects/46002-P-CF-AA0-010)  
  **Predicted** If AfDB approves a project, expect a goods notice on the AfDB notice list (afdb.org) that can be tied to the project (AfDB's own IATI link to the same file, or the project id, the loan or grant number or the project name printed in the notice) within 730 days. Window closes 2023-01-25.  
  **Happened** 2022-11-16, 660 days later: AfDB project P-CF-AA0-010, AAO - RCA - fourniture des Engins et des Equipements Agricoles à la Cellule de Gestion du PARSANKO. [afdbsite:07e88386bcb2ccae](https://www.afdb.org/en/documents/aao-rca-fourniture-des-engins-et-des-equipements-agricoles-la-cellule-de-gestion-du-parsanko)
- **Saw** 2022-03-21: AfDB project P-Z1-K00-115, AfDB approves Multinational - East African Community Capacity Building Project (other) (P-Z1-K00-115). [source](https://mapafrica.afdb.org/en/projects/46002-P-Z1-K00-115)  
  **Predicted** If AfDB approves a project, expect a goods notice on the AfDB notice list (afdb.org) that can be tied to the project (AfDB's own IATI link to the same file, or the project id, the loan or grant number or the project name printed in the notice) within 730 days. Window closes 2024-03-20.  
  **Happened** 2023-05-24, 429 days later: AfDB project P-Z1-K00-115, SPN - Tanzania - Supply of Two All-Terrain Drive Vehicles - EAC/CBP. [afdbsite:c7a445974937dbb4](https://www.afdb.org/en/documents/spn-tanzania-supply-two-all-terrain-drive-vehicles-eac/cbp)
- **Saw** 2022-11-30: AfDB project P-LS-E00-008, AfDB approves Lesotho - Lesotho Lowlands Water Development and Sanitation Project, Phase 3 (construction) (P-LS-E00-008). [source](https://mapafrica.afdb.org/en/projects/46002-P-LS-E00-008)  
  **Predicted** If AfDB approves a project, expect a goods notice on the AfDB notice list (afdb.org) that can be tied to the project (AfDB's own IATI link to the same file, or the project id, the loan or grant number or the project name printed in the notice) within 730 days. Window closes 2024-11-29.  
  **Happened** 2023-03-24, 114 days later: AfDB project P-LS-E00-008, SPN - Lesotho - Supply and Delivery of Vehicles - Lesotho Lowlands Water Development and Sanitation Project Phase III. [afdbsite:a9972e00e54e7e0c](https://www.afdb.org/en/documents/spn-lesotho-supply-and-delivery-vehicles-lesotho-lowlands-water-development-and-sanitation-project-phase-iii)
- **Saw** 2023-07-14: AfDB project P-GM-FA0-004, AfDB approves The Gambia - The Gambia Electricity System Rehabilitation and Expansion Project (GESREP) (energy) (P-GM-FA0-004). [source](https://mapafrica.afdb.org/en/projects/46002-P-GM-FA0-004)  
  **Predicted** If AfDB approves a project, expect a goods notice on the AfDB notice list (afdb.org) that can be tied to the project (AfDB's own IATI link to the same file, or the project id, the loan or grant number or the project name printed in the notice) within 730 days. Window closes 2025-07-13.  
  **Happened** 2024-03-25, 255 days later: AfDB project P-GM-FA0-004, SPN - Gambia - Design, Supply, and Installation of 33/11KV Substations and 11/0.415KV Package Substations within the GBA - GESREP. [afdbsite:844de6a6199b3524](https://www.afdb.org/en/documents/spn-gambia-design-supply-and-installation-33/11kv-substations-and-11/0415kv-package-substations-within-gba-gesrep)

Signals with no tender (false alarms): 2023-12-13 AfDB project P-AO-AA0-011 (P-AO-AA0-011); 2022-05-26 AfDB project P-MG-A00-007 (P-MG-A00-007); 2023-12-04 AfDB project P-TZ-HAB-022 (P-TZ-HAB-022).

Corpus: 4,720,359 notices (2,120,847 calls), 2019-01-07 to 2026-11-27; plus lab/corpus_extra/w4df-afdb-site-goods-notices.jsonl (757 tenders). Thresholds: lab/bench.py, top of file.

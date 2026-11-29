# DEAD: UK: adviser, design team or study contract names a project, then the works or supply call

**Idea.** When a UK buyer advertises or awards a design team, project manager, cost consultant, feasibility study or procurement adviser for a named project, the works or supply tender for that project follows.
**Rule.** If a UK buyer publishes a call or an award for an adviser contract (design team, project or cost manager, study, procurement or legal adviser) whose title names a project, expect a works or supply call from the same buyer whose title repeats the project name within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Contracts Finder (UK national low-value register), OCDS

**Verdict: DEAD.** almost never followed by a tender: 4.2% of 5219, interval tops out at 4.8%

| | |
|---|---|
| Signals | 9514 in the file, 5219 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 4.2%: 218 of 5219 (95% interval 3.7% to 4.8%) |
| Baseline 1: same organisations, random days away from the signal's own window | 1.7% (organisation level; after the signal: 4.2%; n=5219) |
| Baseline 2: matched organisations without the signal | 0% (518 control organisations) |
| Same organisations, same length of time just before the signal | 3.2% |
| Lift over random days | 2.46 (95% interval 1.93 to 3.14) |
| Lift over matched organisations | 312.14 (95% interval 29.89 to 3260.20) |
| Lead time (signal to tender) | median 266.0 days; middle half 121.8 to 435.5; 96% at least 30 days ahead (n=218) |
| Real tenders in scope | 60320; caught 276 (0.5%); missed 60044 |
| Of those in Viran's dataset | 44 in scope, 0 caught |

## What to tune: how specific the project name must be (score of its rare words: 1, 2 or 3+)
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 1.0 | 2508 | 3.1% (79) | 0.2% (101 of 60320) | 5.22 |
| balanced | 0.66 | 5219 | 4.2% (218) | 0.5% (276 of 60320) | 2.46 |
| wide | 0.33 | 7803 | 5.2% (404) | 0.9% (554 of 60320) | 2.32 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 5219 scoreable signals (need 30)
- FAIL **hit rate**: 4.2%, 95% interval 3.7% to 4.8% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.46 (95% interval 1.93 to 3.14) over a baseline of 1.7%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 312.14 (95% interval 29.89 to 3260.20) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 266.0 days (need 30)
- FAIL **holds after the cut date**: cut 2022-01-01: before 5.6% (152 of 2718), after 2.6% (66 of 2501)

## Leakage
- Signals with any linked tender: 406. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (0.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2022-01-01: before 5.6% (152 of 2718), after 2.6% (66 of 2501). Does not hold.

## Organisations
- 1387 organisations in the signals, 1311 found as buyers in the corpus (1248 exact name, 38 by name inside name, 25 by key words, 0 by national id); 76 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2018-09-27: Supply Hertfordshire, DBC (AL) Employers Agent Services for Eastwick Row (CF:0A324BDC-1D58-45E2-9E10-790E70D9EB4D). [source](https://www.contractsfinder.service.gov.uk/Notice/0a324bdc-1d58-45e2-9e10-790e70d9eb4d)  
  **Predicted** If a UK buyer publishes a call or an award for an adviser contract (design team, project or cost manager, study, procurement or legal adviser) whose title names a project, expect a works or supply call from the same buyer whose title repeats the project name within 730 days. Window closes 2020-09-26.  
  **Happened** 2019-11-20, 419 days later: Supply Hertfordshire, DBC (AL) Development of 2 no. Houses and 34 no. Flats at Eastwick Row, Hemel Hempstead. [cf:5ad79ee4-5fd0-44ad-9d06-8219484a8c5d](https://www.contractsfinder.service.gov.uk/Notice/5ad79ee4-5fd0-44ad-9d06-8219484a8c5d)
- **Saw** 2021-11-12: MCA - Maritime and Coastguard Agency, EXTENSION - Technology Project Management Service in Relation to the RNIR Project (CF:31F25990-CF7E-4936-899C-EE9876DCAD68). [source](https://www.contractsfinder.service.gov.uk/Notice/31f25990-cf7e-4936-899c-ee9876dcad68)  
  **Predicted** If a UK buyer publishes a call or an award for an adviser contract (design team, project or cost manager, study, procurement or legal adviser) whose title names a project, expect a works or supply call from the same buyer whose title repeats the project name within 730 days. Window closes 2023-11-12.  
  **Happened** 2023-06-02, 567 days later: MCA - Maritime and Coastguard Agency, Multi Agency Information Transfer (MAIT) for the RNIR Programme. [cf:057f4755-e256-47e2-8e52-69734bea56ba](https://www.contractsfinder.service.gov.uk/Notice/057f4755-e256-47e2-8e52-69734bea56ba)
- **Saw** 2022-01-07: Brighton & Hove City Council, BHCC HP LW Planning Consultancy Services - Moulsecoomb Hub & Housing Project (CF:1DC31671-D3DE-444A-831C-00395B7366AE). [source](https://www.contractsfinder.service.gov.uk/Notice/1dc31671-d3de-444a-831c-00395b7366ae)  
  **Predicted** If a UK buyer publishes a call or an award for an adviser contract (design team, project or cost manager, study, procurement or legal adviser) whose title names a project, expect a works or supply call from the same buyer whose title repeats the project name within 730 days. Window closes 2024-01-07.  
  **Happened** 2022-09-29, 265 days later: Brighton & Hove City Council, BHCC AH 4764 Moulsecoomb Primary. [cf:433f65af-3521-4d17-b5aa-6815fb0efab8](https://www.contractsfinder.service.gov.uk/Notice/433f65af-3521-4d17-b5aa-6815fb0efab8)
- **Saw** 2023-06-19: London Borough of Southwark, Peckham Library Sq QS (CF:56D851A6-B9F3-4C2B-BEE4-8D320FE59A32). [source](https://www.contractsfinder.service.gov.uk/Notice/56d851a6-b9f3-4c2b-bee4-8d320fe59a32)  
  **Predicted** If a UK buyer publishes a call or an award for an adviser contract (design team, project or cost manager, study, procurement or legal adviser) whose title names a project, expect a works or supply call from the same buyer whose title repeats the project name within 730 days. Window closes 2025-06-18.  
  **Happened** 2023-10-18, 121 days later: London Borough of Southwark, 89-93 Peckham High Street. [cf:5e492bf0-690f-4bea-8fa1-0feb7254589c](https://www.contractsfinder.service.gov.uk/Notice/5e492bf0-690f-4bea-8fa1-0feb7254589c)
- **Saw** 2024-03-25: The Oil and Pipeline Agency, GB-Gosport: OPA 597 Oil Fuel Depot (OFD) Garelochhead Front End Design Study for LV Power Resilience. (CF:8AB9402E-7BDB-41B8-8F43-2AA48BA36310). [source](https://www.contractsfinder.service.gov.uk/Notice/8ab9402e-7bdb-41b8-8f43-2aa48ba36310)  
  **Predicted** If a UK buyer publishes a call or an award for an adviser contract (design team, project or cost manager, study, procurement or legal adviser) whose title names a project, expect a works or supply call from the same buyer whose title repeats the project name within 730 days. Window closes 2026-03-25.  
  **Happened** 2024-05-21, 57 days later: The Oil and Pipelines Agency, GB-Garelochhead: OPA/T652 OFD Garelochhead White Oils Manifold Repairs. [cf:14328728-d089-4a10-984e-4ecc2d7fbd57](https://www.contractsfinder.service.gov.uk/Notice/14328728-d089-4a10-984e-4ecc2d7fbd57)

Signals with no tender (false alarms): 2017-10-10 COUNTY DURHAM AND DARLINGTON NHS FOUNDATION TRUST (CF:1B94BD10-F121-495A-9D35-356E7D32AC7E); 2020-06-16 Tower Hamlets (CF:420FB9E6-90BE-452F-9529-6ABD4086A3A5); 2023-05-05 Richmondshire District Council (CF:D59AB83F-DD35-4AC9-A27A-E52F835391CB).
Tenders with no signal (misses): [fts:ocds-h6vhtk-07c3d7](https://www.find-tender.service.gov.uk/api/1.0/ocdsRecordPackages/ocds-h6vhtk-07c3d7) 2026-11-25; [v:uk_find_a_tender:GB:108528-2026](None) 2026-11-16; [v:uk_find_a_tender:GB:107027-2026](None) 2026-11-11.

Corpus: 4,720,359 notices (2,120,847 calls), 2015-01-06 to 2026-11-26; plus lab/corpus_extra/w4-precursors-uk-main-calls.jsonl (243323 tenders). Thresholds: lab/bench.py, top of file.

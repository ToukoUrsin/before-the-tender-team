# PARTIAL: UK: adviser contract names a project, then any non-consultancy call for it

**Idea.** Same signal, any later call that is not itself a consultancy contract.
**Rule.** If a UK buyer publishes a call or an award for an adviser contract whose title names a project, expect any non-consultancy call from the same buyer whose title repeats the project name within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Contracts Finder (UK national low-value register), OCDS

**Verdict: PARTIAL.** fails: hit rate (5.7%, 95% interval 5.1% to 6.4% (lower end must reach 10%))

| | |
|---|---|
| Signals | 9514 in the file, 5219 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 5.7%: 298 of 5219 (95% interval 5.1% to 6.4%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.4% (organisation level; after the signal: 5.7%; n=5218) |
| Baseline 2: matched organisations without the signal | 0% (747 control organisations) |
| Same organisations, same length of time just before the signal | 4.7% |
| Lift over random days | 2.37 (95% interval 1.93 to 2.91) |
| Lift over matched organisations | 426.43 (95% interval 40.87 to 4449.40) |
| Lead time (signal to tender) | median 250.0 days; middle half 105.5 to 401.5; 93% at least 30 days ahead (n=298) |
| Real tenders in scope | 143586; caught 426 (0.3%); missed 143160 |
| Of those in Viran's dataset | 61 in scope, 0 caught |

## What to tune: how specific the project name must be (score of its rare words: 1, 2 or 3+)
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 1.0 | 2508 | 4.1% (103) | 0.1% (150 of 143586) | 5.38 |
| balanced | 0.66 | 5219 | 5.7% (298) | 0.3% (426 of 143586) | 2.37 |
| wide | 0.33 | 7803 | 8.0% (620) | 0.7% (1047 of 143586) | 2.19 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 5219 scoreable signals (need 30)
- FAIL **hit rate**: 5.7%, 95% interval 5.1% to 6.4% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.37 (95% interval 1.93 to 2.91) over a baseline of 2.4%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 426.43 (95% interval 40.87 to 4449.40) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 250.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-01-01: before 6.8% (185 of 2718), after 4.5% (113 of 2501)

## Leakage
- Signals with any linked tender: 668. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 6 (2.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2022-01-01: before 6.8% (185 of 2718), after 4.5% (113 of 2501). Holds.

## Organisations
- 1387 organisations in the signals, 1311 found as buyers in the corpus (1248 exact name, 38 by name inside name, 25 by key words, 0 by national id); 76 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2018-06-27: London Borough of Hillingdon, Multi-Disciplinary Consultant for the Battle of Britain Bunker Remedial Works (CF:3428FF5E-782C-4309-8BF2-8CDA98C0D4F9). [source](https://www.contractsfinder.service.gov.uk/Notice/3428ff5e-782c-4309-8bf2-8cda98c0d4f9)  
  **Predicted** If a UK buyer publishes a call or an award for an adviser contract whose title names a project, expect any non-consultancy call from the same buyer whose title repeats the project name within 730 days. Window closes 2020-06-26.  
  **Happened** 2020-01-15, 567 days later: London Borough of Hillingdon, Water Ingress Remedial works at Battle of Britain Bunker, Uxbridge. [cf:eebfff18-eab7-4eac-967d-8b251df35aaf](https://www.contractsfinder.service.gov.uk/Notice/eebfff18-eab7-4eac-967d-8b251df35aaf)
- **Saw** 2018-09-27: Blackpool Council, Provision of Architectural Services - Redevelopment of Troutbeck Crescent (CF:42545240-9239-44DF-BD2F-3FBAB577AAD0). [source](https://www.contractsfinder.service.gov.uk/Notice/42545240-9239-44df-bd2f-3fbab577aad0)  
  **Predicted** If a UK buyer publishes a call or an award for an adviser contract whose title names a project, expect any non-consultancy call from the same buyer whose title repeats the project name within 730 days. Window closes 2020-09-26.  
  **Happened** 2019-06-03, 249 days later: Blackpool Council, Proposed Residential Design and Build Project for Troutbeck Crescent. [cf:48dc7031-3f95-4f22-9b5a-4b6238080ed7](https://www.contractsfinder.service.gov.uk/Notice/48dc7031-3f95-4f22-9b5a-4b6238080ed7)
- **Saw** 2022-09-01: Police and Crime Commissioner for North Wales Police & North Wales Police, Cost Consultant Service for Holyhead New Police Station (CF:DFD19D64-9AAB-48FB-96C1-9B9C3A925D7C). [source](https://www.contractsfinder.service.gov.uk/Notice/dfd19d64-9aab-48fb-96c1-9b9c3a925d7c)  
  **Predicted** If a UK buyer publishes a call or an award for an adviser contract whose title names a project, expect any non-consultancy call from the same buyer whose title repeats the project name within 730 days. Window closes 2024-08-31.  
  **Happened** 2023-10-06, 400 days later: Police and Crime Commissioner for North Wales Police & North Wales Police, Holyhead Police Station New Build. [cf:4a2c8f53-7483-4dba-9e8a-37134b9e4be5](https://www.contractsfinder.service.gov.uk/Notice/4a2c8f53-7483-4dba-9e8a-37134b9e4be5)
- **Saw** 2023-02-20: London Borough of Merton, Perseid School Expansion - Design Services (CF:5A81F784-1CCB-4D54-B3BE-9CE720D1CD97). [source](https://www.contractsfinder.service.gov.uk/Notice/5a81f784-1ccb-4d54-b3be-9ce720d1cd97)  
  **Predicted** If a UK buyer publishes a call or an award for an adviser contract whose title names a project, expect any non-consultancy call from the same buyer whose title repeats the project name within 730 days. Window closes 2025-02-19.  
  **Happened** 2023-06-05, 105 days later: London Borough of Merton, Perseid Upper School Creation Suctioning Room. [cf:c4138f78-83ee-41a1-a79f-149a2dbfdbb2](https://www.contractsfinder.service.gov.uk/Notice/c4138f78-83ee-41a1-a79f-149a2dbfdbb2)
- **Saw** 2024-01-10: Coventry City Council (COV), COV - Stoney Road Allotments Summerhouse Repairs Phase 1 Lead Consultant & Design Team - AWARD (CF:6533A24C-2F34-4E0E-AB7D-934F061B8B0C). [source](https://www.contractsfinder.service.gov.uk/Notice/6533a24c-2f34-4e0e-ab7d-934f061b8b0c)  
  **Predicted** If a UK buyer publishes a call or an award for an adviser contract whose title names a project, expect any non-consultancy call from the same buyer whose title repeats the project name within 730 days. Window closes 2026-01-09.  
  **Happened** 2024-02-19, 40 days later: Coventry City Council (COV), COV - Stoney Road Allotments Summerhouse Repairs Phase 1 - Principal Contractor. [cf:7fbd39df-4cb9-476f-afb6-0f4d61da7922](https://www.contractsfinder.service.gov.uk/Notice/7fbd39df-4cb9-476f-afb6-0f4d61da7922)

Signals with no tender (false alarms): 2017-05-11 Ministry of Justice (CF:7E112D3D-18E0-4291-990A-8D41E906F0A4); 2020-03-09 BFI (CF:41B571C4-11C2-473B-B7F0-969C9A4BDE15); 2023-02-03 Craven District Council (CF:33D5E766-76C9-4C13-B112-6D1C7DD98ACB).
Tenders with no signal (misses): [fts:112273-2026](https://www.find-tender.service.gov.uk/Notice/112273-2026) 2026-11-26; [fts:111927-2026](https://www.find-tender.service.gov.uk/Notice/111927-2026) 2026-11-26; [fts:112188-2026](https://www.find-tender.service.gov.uk/Notice/112188-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2015-01-06 to 2026-11-26; plus lab/corpus_extra/w4-precursors-uk-main-calls.jsonl (243323 tenders). Thresholds: lab/bench.py, top of file.

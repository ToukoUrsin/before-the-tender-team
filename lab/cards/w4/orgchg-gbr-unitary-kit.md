# PARTIAL: England: a Structural Changes Order founds a new unitary council -> its one-per-body contracts (kit)

**Idea.** A new council needs one bank, one insurer, one payroll, one waste collector and so on, where the old councils had one each; these should be tendered once in the new name soon after vesting day.
**Rule.** If a Structural Changes Order founds a new unitary council, expect one call for competition in the new council's own name for each 'bought once per body' contract (banking, insurance, audit, payroll, finance system, revenues and benefits, waste collection, leisure operator, care records system, telephony, occupational health, cash collection, treasury advice) within 24 months of its vesting day.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** legislation.gov.uk: Structural Changes Orders (statutory instruments), title search feed

**Verdict: PARTIAL.** fails: hit rate (7.7%, 95% interval 4.1% to 14% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 3.36 (95% interval 0.91 to 12.39) over a baseline of 2.0%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.27 (95% interval 0.50 to 3.19) over a baseline of 6.0%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 143 in the file, 117 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 7.7%: 9 of 117 (95% interval 4.1% to 14%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.0% (organisation level; after the signal: 7.7%; n=117) |
| Baseline 2: matched organisations without the signal | 6.0% (40 control organisations) |
| Same organisations, same length of time just before the signal | 0.9% |
| Lift over random days | 3.36 (95% interval 0.91 to 12.39) |
| Lift over matched organisations | 1.27 (95% interval 0.50 to 3.19) |
| Lead time (signal to tender) | median 628.0 days; middle half 510.0 to 721.0; 100% at least 30 days ahead (n=9) |
| Real tenders in scope | 2349; caught 12 (0.5%); missed 2337 |
| Of those in Viran's dataset | 2 in scope, 0 caught |

## What to tune: how long after vesting day we wait for the kit call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 117 | 6.8% (8) | 0.4% (10 of 2349) | 3.77 |
| balanced | 730 | 117 | 7.7% (9) | 0.5% (12 of 2349) | 3.36 |
| wide | 1095 | 117 | 11% (13) | 0.7% (16 of 2349) | 3.32 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 117 scoreable signals (need 30)
- FAIL **hit rate**: 7.7%, 95% interval 4.1% to 14% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 3.36 (95% interval 0.91 to 12.39) over a baseline of 2.0%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.27 (95% interval 0.50 to 3.19) over a baseline of 6.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 628.0 days (need 30)
- PASS **holds after the cut date**: cut 2020-02-13: before 9.2% (6 of 65), after 5.8% (3 of 52)

## Leakage
- Signals with any linked tender: 19. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2020-02-13: before 9.2% (6 of 65), after 5.8% (3 of 52). Holds.

## Organisations
- 11 organisations in the signals, 9 found as buyers in the corpus (9 exact name, 0 by name inside name, 0 by key words, 0 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2018-05-25: Dorset Council, New unitary council founded by The Bournemouth, Dorset and Poole (Structural Changes) Order 2018; vesting day 2019-04-01. Predicted: first banking services call.. [source](https://www.legislation.gov.uk/uksi/2018/648/made)  
  **Predicted** If a Structural Changes Order founds a new unitary council, expect one call for competition in the new council's own name for each 'bought once per body' contract (banking, insurance, audit, payroll, finance system, revenues and benefits, waste collection, leisure operator, care records system, telephony, occupational health, cash collection, treasury advice) within 24 months of its vesting day. Window closes 2021-03-31.  
  **Happened** 2019-10-17, 510 days later: Dorset Council, Provision of Banking Services. [CF-196e50fc-b92d-43a0-9be5-2cff83af638a](https://www.contractsfinder.service.gov.uk/Notice/196e50fc-b92d-43a0-9be5-2cff83af638a)
- **Saw** 2020-02-13: North Northamptonshire Council, New unitary council founded by The Northamptonshire (Structural Changes) Order 2020; vesting day 2021-04-01. Predicted: first treasury advice call.. [source](https://www.legislation.gov.uk/uksi/2020/156/made)  
  **Predicted** If a Structural Changes Order founds a new unitary council, expect one call for competition in the new council's own name for each 'bought once per body' contract (banking, insurance, audit, payroll, finance system, revenues and benefits, waste collection, leisure operator, care records system, telephony, occupational health, cash collection, treasury advice) within 24 months of its vesting day. Window closes 2023-04-01.  
  **Happened** 2022-02-03, 721 days later: North Northamptonshire Council, NNC - Treasury Management Consultancy Service. [CF-b6ce8d26-1fdb-4198-8775-c2cc1f4a8131](https://www.contractsfinder.service.gov.uk/Notice/b6ce8d26-1fdb-4198-8775-c2cc1f4a8131)
- **Saw** 2020-02-13: North Northamptonshire Council, New unitary council founded by The Northamptonshire (Structural Changes) Order 2020; vesting day 2021-04-01. Predicted: first leisure management or operator call.. [source](https://www.legislation.gov.uk/uksi/2020/156/made)  
  **Predicted** If a Structural Changes Order founds a new unitary council, expect one call for competition in the new council's own name for each 'bought once per body' contract (banking, insurance, audit, payroll, finance system, revenues and benefits, waste collection, leisure operator, care records system, telephony, occupational health, cash collection, treasury advice) within 24 months of its vesting day. Window closes 2023-04-01.  
  **Happened** 2022-03-25, 771 days later: North Northamptonshire Council, NNC- Leisure Management Service. [CF-0d2471ff-e441-4aa6-b72b-3e2ee377179b](https://www.contractsfinder.service.gov.uk/Notice/0d2471ff-e441-4aa6-b72b-3e2ee377179b)
- **Saw** 2022-03-17: Somerset Council, New unitary council founded by The Somerset (Structural Changes) Order 2022; vesting day 2023-04-01. Predicted: first occupational health call.. [source](https://www.legislation.gov.uk/uksi/2022/329/made)  
  **Predicted** If a Structural Changes Order founds a new unitary council, expect one call for competition in the new council's own name for each 'bought once per body' contract (banking, insurance, audit, payroll, finance system, revenues and benefits, waste collection, leisure operator, care records system, telephony, occupational health, cash collection, treasury advice) within 24 months of its vesting day. Window closes 2025-03-31.  
  **Happened** 2023-12-05, 628 days later: Bath and North East Somerset Council, Occupational Health Service and Employee Assistance Scheme. [CF-10330289-9c90-4a23-94cb-ec54051b93d9](https://www.contractsfinder.service.gov.uk/Notice/10330289-9c90-4a23-94cb-ec54051b93d9)
- **Saw** 2022-03-17: North Yorkshire Council, New unitary council founded by The North Yorkshire (Structural Changes) Order 2022; vesting day 2023-04-01. Predicted: first care records or case management system call.. [source](https://www.legislation.gov.uk/uksi/2022/328/made)  
  **Predicted** If a Structural Changes Order founds a new unitary council, expect one call for competition in the new council's own name for each 'bought once per body' contract (banking, insurance, audit, payroll, finance system, revenues and benefits, waste collection, leisure operator, care records system, telephony, occupational health, cash collection, treasury advice) within 24 months of its vesting day. Window closes 2025-03-31.  
  **Happened** 2023-05-24, 433 days later: The North Yorkshire Council, Digital Care Records and e-Scheduling Systems. [CF-6de83197-adbe-4beb-87ca-7d6efa635574](https://www.contractsfinder.service.gov.uk/Notice/6de83197-adbe-4beb-87ca-7d6efa635574)

Signals with no tender (false alarms): 2018-05-25 Dorset Council; 2020-02-13 North Northamptonshire Council; 2022-03-17 Westmorland and Furness Council.
Tenders with no signal (misses): [FTS-112244-2026](https://www.find-tender.service.gov.uk/Notice/112244-2026) 2026-11-26; [FTS-111438-2026](https://www.find-tender.service.gov.uk/Notice/111438-2026) 2026-11-25; [FTS-111821-2026](https://www.find-tender.service.gov.uk/Notice/111821-2026) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2014-12-17 to 2026-11-26; plus lab/corpus_extra/w4oc-uk-calls-titles.jsonl (222664 tenders). Thresholds: lab/bench.py, top of file.

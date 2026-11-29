# DEAD: England: a Structural Changes Order -> the kit contracts of the whole area (old councils and new council together)

**Idea.** The same kit, counted for the whole reorganisation area: a predecessor often tenders for the new council before vesting day, so the buyer name can be an old council.
**Rule.** If a Structural Changes Order is made for an area, expect one call for competition for each 'bought once per body' contract from an old council or the new council of that area within 36 months of the day the Order was made.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** legislation.gov.uk: Structural Changes Orders (statutory instruments), title search feed

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.64, interval 0.38 to 1.09, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 91 in the file, 78 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 21%: 16 of 78 (95% interval 13% to 31%) |
| Baseline 1: same organisations, random days away from the signal's own window | 32% (organisation level; after the signal: 21%; n=78) |
| Baseline 2: matched organisations without the signal | 19% (18 control organisations) |
| Same organisations, same length of time just before the signal | 42% |
| Lift over random days | 0.64 (95% interval 0.38 to 1.09) |
| Lift over matched organisations | 1.09 (95% interval 0.59 to 2.04) |
| Lead time (signal to tender) | median 392.0 days; middle half 185.2 to 595.8; 100% at least 30 days ahead (n=16) |
| Real tenders in scope | 5836; caught 26 (0.4%); missed 5810 |
| Of those in Viran's dataset | 2 in scope, 0 caught |

## What to tune: how long after the Order we wait for the kit call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 730 | 78 | 18% (14) | 0.4% (21 of 5836) | 0.87 |
| balanced | 1095 | 78 | 21% (16) | 0.4% (26 of 5836) | 0.64 |
| wide | 1460 | 78 | 24% (19) | 0.5% (31 of 5836) | 0.49 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 78 scoreable signals (need 30)
- PASS **hit rate**: 21%, 95% interval 13% to 31% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.64 (95% interval 0.38 to 1.09) over a baseline of 32%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.09 (95% interval 0.59 to 2.04) over a baseline of 19%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 392.0 days (need 30)
- FAIL **holds after the cut date**: cut 2020-02-13: before 23% (9 of 39), after 18% (7 of 39)

## Leakage
- Signals with any linked tender: 23. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2020-02-13: before 23% (9 of 39), after 18% (7 of 39). Does not hold.

## Organisations
- 7 organisations in the signals, 7 found as buyers in the corpus (7 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2018-05-25: Bournemouth Christchurch and Poole Council, Reorganisation area Dorset + Bournemouth, Christchurch and Poole (2 new councils): Order made 2018-05-25, vesting day 2019-04-01. Predicted: a insurance or insurance broker call from an old or the new council.. [source](https://www.legislation.gov.uk/uksi/2018/648/made)  
  **Predicted** If a Structural Changes Order is made for an area, expect one call for competition for each 'bought once per body' contract from an old council or the new council of that area within 36 months of the day the Order was made. Window closes 2021-05-24.  
  **Happened** 2018-10-25, 153 days later: Dorset County Council, Dorset Council 2018 Insurance Services Tender. [CF-a0e72b5d-cf65-4faf-9861-79eb6b554416](https://www.contractsfinder.service.gov.uk/Notice/a0e72b5d-cf65-4faf-9861-79eb6b554416)
- **Saw** 2020-02-13: North Northamptonshire Council, Reorganisation area North + West Northamptonshire (2 new councils): Order made 2020-02-13, vesting day 2021-04-01. Predicted: a treasury advice call from an old or the new council.. [source](https://www.legislation.gov.uk/uksi/2020/156/made)  
  **Predicted** If a Structural Changes Order is made for an area, expect one call for competition for each 'bought once per body' contract from an old council or the new council of that area within 36 months of the day the Order was made. Window closes 2023-02-12.  
  **Happened** 2022-02-03, 721 days later: North Northamptonshire Council, NNC - Treasury Management Consultancy Service. [CF-b6ce8d26-1fdb-4198-8775-c2cc1f4a8131](https://www.contractsfinder.service.gov.uk/Notice/b6ce8d26-1fdb-4198-8775-c2cc1f4a8131)
- **Saw** 2022-03-17: Somerset County Council, Reorganisation area Somerset Council: Order made 2022-03-17, vesting day 2023-04-01. Predicted: a internal or external audit call from an old or the new council.. [source](https://www.legislation.gov.uk/uksi/2022/329/made)  
  **Predicted** If a Structural Changes Order is made for an area, expect one call for competition for each 'bought once per body' contract from an old council or the new council of that area within 36 months of the day the Order was made. Window closes 2025-03-16.  
  **Happened** 2023-03-03, 351 days later: Homes in Sedgemoor, Homes In Sedgemoor Tender for External Auditors. [CF-6ee74fb3-39ea-4aa0-8a06-5c66e67ec9d7](https://www.contractsfinder.service.gov.uk/Notice/6ee74fb3-39ea-4aa0-8a06-5c66e67ec9d7)
- **Saw** 2022-03-17: Somerset County Council, Reorganisation area Somerset Council: Order made 2022-03-17, vesting day 2023-04-01. Predicted: a waste collection call from an old or the new council.. [source](https://www.legislation.gov.uk/uksi/2022/329/made)  
  **Predicted** If a Structural Changes Order is made for an area, expect one call for competition for each 'bought once per body' contract from an old council or the new council of that area within 36 months of the day the Order was made. Window closes 2025-03-16.  
  **Happened** 2023-10-23, 585 days later: Somerset Council, Somerset Council Waste Collection ITT. [CF-c3dc24d6-8f69-4d69-b637-897ccd32df36](https://www.contractsfinder.service.gov.uk/Notice/c3dc24d6-8f69-4d69-b637-897ccd32df36)
- **Saw** 2022-03-17: Cumbria County Council, Reorganisation area Cumberland + Westmorland and Furness (2 new councils): Order made 2022-03-17, vesting day 2023-04-01. Predicted: a banking services call from an old or the new council.. [source](https://www.legislation.gov.uk/uksi/2022/331/made)  
  **Predicted** If a Structural Changes Order is made for an area, expect one call for competition for each 'bought once per body' contract from an old council or the new council of that area within 36 months of the day the Order was made. Window closes 2025-03-16.  
  **Happened** 2022-08-08, 144 days later: Cumbria County Council, Request for Quote for Cumberland Council Banking Services. [CF-9690efa0-8042-4152-83eb-b11f999a0e33](https://www.contractsfinder.service.gov.uk/Notice/9690efa0-8042-4152-83eb-b11f999a0e33)

Signals with no tender (false alarms): 2018-05-25 Bournemouth Christchurch and Poole Council; 2020-02-13 North Northamptonshire Council; 2022-03-17 Cumbria County Council.
Tenders with no signal (misses): [FTS-112244-2026](https://www.find-tender.service.gov.uk/Notice/112244-2026) 2026-11-26; [FTS-112327-2026](https://www.find-tender.service.gov.uk/Notice/112327-2026) 2026-11-26; [FTS-112086-2026](https://www.find-tender.service.gov.uk/Notice/112086-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2014-12-17 to 2026-11-26; plus lab/corpus_extra/w4oc-uk-calls-titles.jsonl (222664 tenders). Thresholds: lab/bench.py, top of file.

# PROVEN: Massachusetts: voters approve the debt for a named public building, then the main construction notice for it is advertised

**Idea.** A town may only borrow outside its tax limit after a ballot vote. A won vote for a fire station, school, library or similar building is the money decision; prequalification and the main bid follow in under a year on average.
**Rule.** If the voters of a Massachusetts town approve a debt exclusion for a named building (fire or police station, school, library, town hall, senior or community centre, public works building, treatment plant), expect a Central Register general-contracts notice from that town for that building within 730 days that is a prequalification request, a trade or general contractor notice, or a bid estimated at 1 million dollars or more.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Massachusetts Division of Local Services, Gateway report of all Proposition 2 1/2 debt exclusion votes (wins and losses)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 524 in the file, 433 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 46%: 197 of 433 (95% interval 41% to 50%) |
| Baseline 1: same organisations, random days away from the signal's own window | 9.1% (organisation level; after the signal: 46%; n=433) |
| Baseline 2: matched organisations without the signal | 5.4% (132 control organisations) |
| Same organisations, same length of time just before the signal | 16% |
| Lift over random days | 4.95 (95% interval 3.62 to 6.77) |
| Lift over matched organisations | 8.26 (95% interval 5.52 to 12.37) |
| Lead time (signal to tender) | median 231.0 days; middle half 146.0 to 384.0; 94% at least 30 days ahead (n=197) |
| Real tenders in scope | 4474; caught 545 (12%); missed 3929 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 477 | 34% (162) | 8.5% (381 of 4474) | 5.41 |
| balanced | 730 | 433 | 46% (197) | 12% (545 of 4474) | 4.95 |
| wide | 1095 | 392 | 50% (195) | 13% (591 of 4474) | 4.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 433 scoreable signals (need 30)
- PASS **hit rate**: 46%, 95% interval 41% to 50% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 4.95 (95% interval 3.62 to 6.77) over a baseline of 9.1%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 8.26 (95% interval 5.52 to 12.37) over a baseline of 5.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 524 of 524 dates are estimates; scored 30 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 231.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-03-03: before 45% (135 of 303), after 48% (62 of 130)

## Leakage
- Signals with any linked tender: 259. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (1.0%). Signals dated by an archive copy or an estimate: 524. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2022-03-03: before 45% (135 of 303), after 48% (62 of 130). Holds.

## Organisations
- 215 organisations in the signals, 215 found as buyers in the corpus (214 exact name, 1 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2016-03-31: Granby, Debt exclusion vote WON (1649 yes, 800 no): Bonds For Projects At East Meadow Elem. [source](https://dlsgateway.dor.state.ma.us/reports/rdPage.aspx?rdReport=Votes.Prop2_5.DebtExclusionVotes)  
  **Predicted** If the voters of a Massachusetts town approve a debt exclusion for a named building (fire or police station, school, library, town hall, senior or community centre, public works building, treatment plant), expect a Central Register general-contracts notice from that town for that building within 730 days that is a prequalification request, a trade or general contractor notice, or a bid estimated at 1 million dollars or more. Window closes 2018-03-31.  
  **Happened** 2016-08-24, 146 days later: Granby, Town of, [CR2-GENERAL-PREQUAL] Request for Qualifications for the Granby Elementary School Project consisting of a new 31,730 square foot addition and renovation to the existing 37,030 square. [macr:2016-08-24:g0037](https://archives.lib.state.ma.us/server/api/core/bitstreams/e5bea064-b480-46c0-b56f-7bb97798e1f7/content#page=23)
- **Saw** 2017-06-08: Monterey, Debt exclusion vote WON (130 yes, 17 no): Bonds Design, Renovation And Construction Of Library. [source](https://dlsgateway.dor.state.ma.us/reports/rdPage.aspx?rdReport=Votes.Prop2_5.DebtExclusionVotes)  
  **Predicted** If the voters of a Massachusetts town approve a debt exclusion for a named building (fire or police station, school, library, town hall, senior or community centre, public works building, treatment plant), expect a Central Register general-contracts notice from that town for that building within 730 days that is a prequalification request, a trade or general contractor notice, or a bid estimated at 1 million dollars or more. Window closes 2019-06-08.  
  **Happened** 2018-06-27, 384 days later: Monterey, Town of, [CR2-GENERAL-BIGBID] Addition and renovation - Monterey Public Library. Building is a single story, plus basement, 6,300 sq. ft. Scope includes site work.. [macr:2018-06-27:g0053](https://archives.lib.state.ma.us/server/api/core/bitstreams/862cc228-7d24-4e90-ac6d-344978cb5251/content#page=31)
- **Saw** 2018-12-06: Merrimac, Debt exclusion vote WON (1885 yes, 1363 no): Bonds To Pay For New Police Station. [source](https://dlsgateway.dor.state.ma.us/reports/rdPage.aspx?rdReport=Votes.Prop2_5.DebtExclusionVotes)  
  **Predicted** If the voters of a Massachusetts town approve a debt exclusion for a named building (fire or police station, school, library, town hall, senior or community centre, public works building, treatment plant), expect a Central Register general-contracts notice from that town for that building within 730 days that is a prequalification request, a trade or general contractor notice, or a bid estimated at 1 million dollars or more. Window closes 2020-12-05.  
  **Happened** 2019-02-06, 62 days later: Merrimac, Town of, [CR2-GENERAL-BIGBID] Construction of the New Merrimac Police Headquarters.. [macr:2019-02-06:g0062](https://archives.lib.state.ma.us/server/api/core/bitstreams/48a658e9-332f-4980-92d7-544aa0d08392/content#page=35)
- **Saw** 2021-04-29: Winchester, Debt exclusion vote WON (2734 yes, 909 no): Bonds For Muraco Elementary School Culvert. [source](https://dlsgateway.dor.state.ma.us/reports/rdPage.aspx?rdReport=Votes.Prop2_5.DebtExclusionVotes)  
  **Predicted** If the voters of a Massachusetts town approve a debt exclusion for a named building (fire or police station, school, library, town hall, senior or community centre, public works building, treatment plant), expect a Central Register general-contracts notice from that town for that building within 730 days that is a prequalification request, a trade or general contractor notice, or a bid estimated at 1 million dollars or more. Window closes 2023-04-29.  
  **Happened** 2022-10-05, 524 days later: Winchester, Town of, [CR2-GENERAL-BIGBID] Upgrades to the Main Electrical System at the Muraco Elementary School. Contract awarded in October 2022 and work in building to commence in late June 2023.. [macr:2022-10-05:g0081](https://archives.lib.state.ma.us/server/api/core/bitstreams/45a198e7-c204-4b6b-bb6e-21f48af9df40/content#page=45)
- **Saw** 2024-07-10: Clinton, Debt exclusion vote WON (1040 yes, 477 no): Design, Construct And Equip New Middle School. [source](https://dlsgateway.dor.state.ma.us/reports/rdPage.aspx?rdReport=Votes.Prop2_5.DebtExclusionVotes)  
  **Predicted** If the voters of a Massachusetts town approve a debt exclusion for a named building (fire or police station, school, library, town hall, senior or community centre, public works building, treatment plant), expect a Central Register general-contracts notice from that town for that building within 730 days that is a prequalification request, a trade or general contractor notice, or a bid estimated at 1 million dollars or more. Window closes 2026-07-10.  
  **Happened** 2025-02-26, 231 days later: Clinton, Town of, [CR2-GENERAL-PREQUAL] The prequalification committee is accepting qualifications for the Waterproofing, Damp-proofing Pt1, and Elevator bids for the New Clinton Middle School- Bid Pa. [macr:2025-02-26:g0035](https://archives.lib.state.ma.us/server/api/core/bitstreams/deec35f4-bb07-42b0-b589-da337a89d2a3/content#page=22)

Signals with no tender (false alarms): 2020-01-16 Acton; 2023-06-08 Great Barrington; 2016-06-16 Orleans.
Tenders with no signal (misses): [macr:2026-11-25:g0008](https://archives.lib.state.ma.us/server/api/core/bitstreams/8c3d2b55-e01b-4f5d-bf4b-4fefcc329504/content#page=9) 2026-11-25; [macr:2026-11-25:g0030](https://archives.lib.state.ma.us/server/api/core/bitstreams/8c3d2b55-e01b-4f5d-bf4b-4fefcc329504/content#page=20) 2026-11-25; [macr:2026-11-25:g0031](https://archives.lib.state.ma.us/server/api/core/bitstreams/8c3d2b55-e01b-4f5d-bf4b-4fefcc329504/content#page=20) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2016-01-06 to 2026-11-25; plus lab/corpus_extra/w4us-ma-central-register.jsonl (67640 tenders). Thresholds: lab/bench.py, top of file.

# PROVEN: Massachusetts: school authority approves project scope and budget, then trade prequalification and the main bid for the named school are advertised

**Idea.** Once the state approves scope, budget and its grant for a named school, the trade and general contractor prequalification and the main bid notices for that school follow. The construction-manager request is not predicted: it usually comes before this vote.
**Rule.** If the Massachusetts School Building Authority board approves the project scope and budget of a named school, expect a Central Register general-contracts notice from the same town or district naming that school within 730 days that is a prequalification request, a trade or general contractor notice, or a bid estimated at 1 million dollars or more.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Massachusetts School Building Authority, board meeting information pages and dated press releases

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 157 in the file, 130 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 75%: 97 of 130 (95% interval 66% to 81%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.5% (organisation level; after the signal: 75%; n=130) |
| Baseline 2: matched organisations without the signal | 0.1% (59 control organisations) |
| Same organisations, same length of time just before the signal | 6.8% |
| Lift over random days | 15.25 (95% interval 7.11 to 32.69) |
| Lift over matched organisations | 139.29 (95% interval 13.44 to 1443.84) |
| Lead time (signal to tender) | median 293.0 days; middle half 203.0 to 350.0; 96% at least 30 days ahead (n=97) |
| Real tenders in scope | 1324; caught 330 (25%); missed 994 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 143 | 56% (80) | 14% (183 of 1324) | 12.19 |
| balanced | 730 | 130 | 75% (97) | 25% (330 of 1324) | 15.25 |
| wide | 1095 | 114 | 75% (85) | 26% (339 of 1324) | 9.53 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 130 scoreable signals (need 30)
- PASS **hit rate**: 75%, 95% interval 66% to 81% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 15.25 (95% interval 7.11 to 32.69) over a baseline of 4.5%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 139.29 (95% interval 13.44 to 1443.84) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 18 of 157 dates are estimates; scored 14 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 293.0 days (need 30)
- PASS **holds after the cut date**: cut 2021-10-27: before 69% (66 of 95), after 89% (31 of 35)

## Leakage
- Signals with any linked tender: 109. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 18. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2021-10-27: before 69% (66 of 95), after 89% (31 of 35). Holds.

## Organisations
- 137 organisations in the signals, 136 found as buyers in the corpus (136 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2016-05-26: Stoughton, Invitation to Project Scope and Budget: Stoughton High School (Stoughton). Board meeting of 2016-05-25. Date proof: press release of 2016-05-26: https://www.massschoolbuildings.org/stoughton_hs-pfa/. [source](https://www.massschoolbuildings.org/events-meetings/board-meetings/5-25-16/)  
  **Predicted** If the Massachusetts School Building Authority board approves the project scope and budget of a named school, expect a Central Register general-contracts notice from the same town or district naming that school within 730 days that is a prequalification request, a trade or general contractor notice, or a bid estimated at 1 million dollars or more. Window closes 2018-05-26.  
  **Happened** 2017-03-15, 293 days later: Stoughton, Town of, [CR2-GENERAL-TRADEGC] REPOSTING FOR SPECIFIC SUBCONTRACTORS ELEVATOR AND RESILIENT FLOORING. The new Stoughton High School design is 214,000 sf. School which will sited on Adams and . [macr:2017-03-15:g0132](https://archives.lib.state.ma.us/server/api/core/bitstreams/1397ee53-ceb1-4186-95ed-5f8fc6e95ebf/content#page=71)
- **Saw** 2018-12-12: Wareham, Invitation to Project Scope and Budget – Estimated Maximum Total Facilities Gran: Minot Forest Elementary School (Wareham). Board meeting of 2018-12-12. Date proof: press release of 2018-12-12: https://www.massschoolbuildings.org/forest_es_grant/. [source](https://www.massschoolbuildings.org/events-meetings/board-meetings/12-12-18/)  
  **Predicted** If the Massachusetts School Building Authority board approves the project scope and budget of a named school, expect a Central Register general-contracts notice from the same town or district naming that school within 730 days that is a prequalification request, a trade or general contractor notice, or a bid estimated at 1 million dollars or more. Window closes 2020-12-11.  
  **Happened** 2019-03-20, 98 days later: Wareham, Town of, [CR2-GENERAL-BIGBID] Wareham Minot Forest Elementary School Asbestos Removal and Demolition Early Package. This is an Invitation for Bids for Asbestos Removal and Demolition Contrac. [macr:2019-03-20:g0105](https://archives.lib.state.ma.us/server/api/core/bitstreams/a9f978bf-8904-46c9-8455-61340d1cfaa9/content#page=57)
- **Saw** 2019-07-17: Lowell, Invitation to Project Scope and Budget – Estimated Maximum Total Facilities Gran: Lowell High School (Lowell). Board meeting of 2019-04-10. Date proof: no dated press release found; board meeting page created 2019-07-03. [source](https://www.massschoolbuildings.org/events-meetings/board-meetings/4-10-19/)  
  **Predicted** If the Massachusetts School Building Authority board approves the project scope and budget of a named school, expect a Central Register general-contracts notice from the same town or district naming that school within 730 days that is a prequalification request, a trade or general contractor notice, or a bid estimated at 1 million dollars or more. Window closes 2021-07-16.  
  **Happened** 2020-10-21, 462 days later: Lowell, City of, [CR2-GENERAL-PREQUAL] Request for Qualifications (RFQ) for Trade Contractors for Lowell High School. The Project consists of addition/renovation construction of 623,000 sf high schoo. [macr:2020-10-21:g0041](https://archives.lib.state.ma.us/server/api/core/bitstreams/b43f9a73-4ede-4818-80da-9a74b7733540/content#page=25)
- **Saw** 2019-09-25: Bridgewater-Raynham Regional School District, Invitation to Project Scope and Budget – Estimated Maximum Total Facilities Gran: George H. Mitchell Elementary School (Bridgewater-Raynham Regional School District). Board meeting of 2019-08-28. Date proof: no dated press release found; board meeting page created 2019-09-11. [source](https://www.massschoolbuildings.org/events-meetings/board-meetings/8-28-19/)  
  **Predicted** If the Massachusetts School Building Authority board approves the project scope and budget of a named school, expect a Central Register general-contracts notice from the same town or district naming that school within 730 days that is a prequalification request, a trade or general contractor notice, or a bid estimated at 1 million dollars or more. Window closes 2021-09-24.  
  **Happened** 2020-04-15, 203 days later: Bridgewater Regional School District, [CR2-GENERAL-BIGBID] Demolition of the existing George H. Mitchell Elementary School, 500 South Street, Bridgewater MA. [macr:2020-04-15:g0065](https://archives.lib.state.ma.us/server/api/core/bitstreams/f876f606-47b8-40d4-9907-eb7d486b0a80/content#page=37)
- **Saw** 2022-12-21: Wakefield, Invitation to Project Scope and Budget – Estimated Maximum Total Facilities Gran: Wakefield Memorial High School (Wakefield). Board meeting of 2022-12-21. Date proof: press release of 2022-12-21: https://www.massschoolbuildings.org/wakefieldmhs/. [source](https://www.massschoolbuildings.org/events-meetings/board-meetings/12-21-2022/)  
  **Predicted** If the Massachusetts School Building Authority board approves the project scope and budget of a named school, expect a Central Register general-contracts notice from the same town or district naming that school within 730 days that is a prequalification request, a trade or general contractor notice, or a bid estimated at 1 million dollars or more. Window closes 2024-12-20.  
  **Happened** 2023-12-06, 350 days later: Wakefield, Town of, [CR2-GENERAL-PREQUAL] Wakefield Memorial High School, 60 Farm Street, Wakefield MA 01880 ±Request for Qualifications (RFQ) for Elevator Trade Contractors. [macr:2023-12-06:g0074](https://archives.lib.state.ma.us/server/api/core/bitstreams/a0b58bf8-2564-4908-9539-ec3ddbd0d67f/content#page=41)

Signals with no tender (false alarms): 2016-01-28 Granby; 2018-02-14 Tisbury; 2020-06-24 Springfield.
Tenders with no signal (misses): [macr:2026-11-25:g0032](https://archives.lib.state.ma.us/server/api/core/bitstreams/8c3d2b55-e01b-4f5d-bf4b-4fefcc329504/content#page=21) 2026-11-25; [macr:2026-11-18:g0041](https://archives.lib.state.ma.us/server/api/core/bitstreams/c7726e35-5dc3-4876-82ff-eaab95f03562/content#page=25) 2026-11-18; [macr:2026-11-18:g0042](https://archives.lib.state.ma.us/server/api/core/bitstreams/c7726e35-5dc3-4876-82ff-eaab95f03562/content#page=25) 2026-11-18.

Corpus: 4,720,359 notices (2,120,847 calls), 2016-01-06 to 2026-11-25; plus lab/corpus_extra/w4us-ma-central-register.jsonl (67640 tenders). Thresholds: lab/bench.py, top of file.

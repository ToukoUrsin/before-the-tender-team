# PROVEN: Massachusetts: school authority approves the preferred schematic design, then trade prequalification and the main bid for the named school are advertised

**Idea.** The preferred schematic vote fixes new build or renovation for a named school about a year and a half before the prequalification and bid notices.
**Rule.** If the Massachusetts School Building Authority board approves the preferred schematic design of a named school, expect a Central Register general-contracts notice from the same town or district naming that school within 900 days that is a prequalification request, a trade or general contractor notice, or a bid estimated at 1 million dollars or more.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Massachusetts School Building Authority, board meeting information pages and dated press releases

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 162 in the file, 125 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 72%: 90 of 125 (95% interval 64% to 79%) |
| Baseline 1: same organisations, random days away from the signal's own window | 5.3% (organisation level; after the signal: 72%; n=125) |
| Baseline 2: matched organisations without the signal | 0.2% (62 control organisations) |
| Same organisations, same length of time just before the signal | 3.4% |
| Lift over random days | 12.78 (95% interval 6.20 to 26.36) |
| Lift over matched organisations | 129.29 (95% interval 12.47 to 1340.39) |
| Lead time (signal to tender) | median 469.0 days; middle half 358.5 to 553.0; 99% at least 30 days ahead (n=90) |
| Real tenders in scope | 1323; caught 307 (23%); missed 1016 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 450 | 144 | 32% (46) | 6.7% (89 of 1323) | 4.45 |
| balanced | 900 | 125 | 72% (90) | 23% (307 of 1323) | 12.78 |
| wide | 1350 | 106 | 74% (78) | 25% (326 of 1323) | 7.71 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 125 scoreable signals (need 30)
- PASS **hit rate**: 72%, 95% interval 64% to 79% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 12.78 (95% interval 6.20 to 26.36) over a baseline of 5.3%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 129.29 (95% interval 12.47 to 1340.39) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 33 of 162 dates are estimates; scored 14 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 469.0 days (need 30)
- PASS **holds after the cut date**: cut 2021-04-14: before 70% (62 of 89), after 78% (28 of 36)

## Leakage
- Signals with any linked tender: 104. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 33. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2021-04-14: before 70% (62 of 89), after 78% (28 of 36). Holds.

## Organisations
- 140 organisations in the signals, 140 found as buyers in the corpus (140 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2016-10-03: Millis, Recommendation for Preferred Schematic Design: Clyde F. Brown Elementary School (Millis). Board meeting of 2016-09-28. Date proof: press release of 2016-10-03: https://www.massschoolbuildings.org/board_votes_millis/. [source](https://www.massschoolbuildings.org/events-meetings/board-meetings/9-28-16/)  
  **Predicted** If the Massachusetts School Building Authority board approves the preferred schematic design of a named school, expect a Central Register general-contracts notice from the same town or district naming that school within 900 days that is a prequalification request, a trade or general contractor notice, or a bid estimated at 1 million dollars or more. Window closes 2019-03-22.  
  **Happened** 2017-05-10, 219 days later: Millis, Town of, [CR2-GENERAL-BIGBID] New 89,850 GSF elementary school project on an existing school campus. The two story Clyde F. Brown Education School will house grades Pre-K through 5th grade. . [macr:2017-05-10:g0182](https://archives.lib.state.ma.us/server/api/core/bitstreams/1814606e-ec9d-4d9d-9476-5a47cd59ff54/content#page=96)
- **Saw** 2017-03-01: Westport, Recommendation for Preferred Schematic Design: Westport Middle School (Westport). Board meeting of 2017-02-15. Date proof: no dated press release found; board meeting page created 2017-01-27. [source](https://www.massschoolbuildings.org/events-meetings/board-meetings/2-15-17/)  
  **Predicted** If the Massachusetts School Building Authority board approves the preferred schematic design of a named school, expect a Central Register general-contracts notice from the same town or district naming that school within 900 days that is a prequalification request, a trade or general contractor notice, or a bid estimated at 1 million dollars or more. Window closes 2019-08-18.  
  **Happened** 2019-02-27, 728 days later: Westport, Town of, [CR2-GENERAL-BIGBID] Westport Middle-High School - Construction of a new 187,100 sq. ft. Middle-High School located on a 40-acre site. The school will be designed to accommodate a d. [macr:2019-02-27:g0075](https://archives.lib.state.ma.us/server/api/core/bitstreams/19368f0b-d4c0-42ef-825a-1d513e62f165/content#page=42)
- **Saw** 2017-08-23: Taunton, Recommendation for Preferred Schematic Design: James L. Mulcahey Elementary School (Taunton). Board meeting of 2017-08-23. Date proof: press release of 2017-08-23: https://www.massschoolbuildings.org/jameslmulcahey_es_sd/. [source](https://www.massschoolbuildings.org/events-meetings/board-meetings/8-23-17/)  
  **Predicted** If the Massachusetts School Building Authority board approves the preferred schematic design of a named school, expect a Central Register general-contracts notice from the same town or district naming that school within 900 days that is a prequalification request, a trade or general contractor notice, or a bid estimated at 1 million dollars or more. Window closes 2020-02-09.  
  **Happened** 2018-08-08, 350 days later: Taunton, City of, [CR2-GENERAL-PREQUAL] The City of Taunton is soliciting Requests for Qualifications (RFQ) and invites qualified and experienced General Contractors and Filed Sub-Bid Subcontractors t. [macr:2018-08-08:g0069](https://archives.lib.state.ma.us/server/api/core/bitstreams/38fae93a-ca07-4170-859f-10a1b6de1e69/content#page=39)
- **Saw** 2018-02-14: Northbridge, Recommendation for Preferred Schematic Design: W. Edward Balmer Elementary School (Northbridge). Board meeting of 2018-02-14. Date proof: press release of 2018-02-14: https://www.massschoolbuildings.org/wedwardbalmer_es_sd/. [source](https://www.massschoolbuildings.org/events-meetings/board-meetings/2-14-18/)  
  **Predicted** If the Massachusetts School Building Authority board approves the preferred schematic design of a named school, expect a Central Register general-contracts notice from the same town or district naming that school within 900 days that is a prequalification request, a trade or general contractor notice, or a bid estimated at 1 million dollars or more. Window closes 2020-08-02.  
  **Happened** 2019-05-29, 469 days later: Northbridge, Town of, [CR2-GENERAL-PREQUAL] Waterproofing, Dampproofing and Caulking Work and Elevator Work to support the Early Foundation and Steel Package for the New W. Edward Balmer Elementary School. [macr:2019-05-29:g0088](https://archives.lib.state.ma.us/server/api/core/bitstreams/f6fcedfe-edd7-4f6e-b9c1-f34b8b69f0a6/content#page=49)
- **Saw** 2020-06-24: Groton-Dunstable Regional School District, Recommendation for Preferred Schematic Design: Florence Roche School (Groton-Dunstable Regional School District). Board meeting of 2020-06-24. Date proof: press release of 2020-06-24: https://www.massschoolbuildings.org/florenceroche_es_sd/. [source](https://www.massschoolbuildings.org/events-meetings/board-meetings/6-24-20/)  
  **Predicted** If the Massachusetts School Building Authority board approves the preferred schematic design of a named school, expect a Central Register general-contracts notice from the same town or district naming that school within 900 days that is a prequalification request, a trade or general contractor notice, or a bid estimated at 1 million dollars or more. Window closes 2022-12-11.  
  **Happened** 2021-12-29, 553 days later: Groton, Town of, [CR2-GENERAL-BIGBID] Florence Roche Elementary School, 342 Main Street, Groton, MA 01450. [macr:2021-12-29:g0026](https://archives.lib.state.ma.us/server/api/core/bitstreams/ebb85a99-04ef-42af-98bf-39157bb992ae/content#page=18)

Signals with no tender (false alarms): 2016-01-28 Needham; 2018-02-28 Foxborough; 2019-12-11 Springfield.
Tenders with no signal (misses): [macr:2026-11-25:g0032](https://archives.lib.state.ma.us/server/api/core/bitstreams/8c3d2b55-e01b-4f5d-bf4b-4fefcc329504/content#page=21) 2026-11-25; [macr:2026-11-18:g0041](https://archives.lib.state.ma.us/server/api/core/bitstreams/c7726e35-5dc3-4876-82ff-eaab95f03562/content#page=25) 2026-11-18; [macr:2026-11-18:g0042](https://archives.lib.state.ma.us/server/api/core/bitstreams/c7726e35-5dc3-4876-82ff-eaab95f03562/content#page=25) 2026-11-18.

Corpus: 4,720,359 notices (2,120,847 calls), 2016-01-06 to 2026-11-25; plus lab/corpus_extra/w4us-ma-central-register.jsonl (67640 tenders). Thresholds: lab/bench.py, top of file.

# PROVEN: Massachusetts: school authority invites a school into the eligibility period, then the district advertises for project manager and designer

**Idea.** The eligibility invitation is the first public yes from the state for a named school; the design-team requests follow one to two years later.
**Rule.** If the Massachusetts School Building Authority board votes to invite a named school into the eligibility period, expect a Central Register designer-services notice (owner's project manager or designer) from the same town or district naming that school within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Massachusetts School Building Authority, board meeting information pages and dated press releases

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 206 in the file, 168 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 84%: 141 of 168 (95% interval 78% to 89%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.4% (organisation level; after the signal: 84%; n=168) |
| Baseline 2: matched organisations without the signal | 0.2% (51 control organisations) |
| Same organisations, same length of time just before the signal | 12% |
| Lift over random days | 10.95 (95% interval 6.46 to 18.56) |
| Lift over matched organisations | 157.22 (95% interval 20.01 to 1235.52) |
| Lead time (signal to tender) | median 441.0 days; middle half 350.0 to 539.0; 100% at least 30 days ahead (n=141) |
| Real tenders in scope | 838; caught 251 (30%); missed 587 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 190 | 25% (47) | 6.4% (54 of 838) | 2.88 |
| balanced | 730 | 168 | 84% (141) | 30% (251 of 838) | 10.95 |
| wide | 1095 | 148 | 86% (128) | 32% (268 of 838) | 14.27 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 168 scoreable signals (need 30)
- PASS **hit rate**: 84%, 95% interval 78% to 89% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 10.95 (95% interval 6.46 to 18.56) over a baseline of 7.4%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 157.22 (95% interval 20.01 to 1235.52) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 34 of 206 dates are estimates; scored 14 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 441.0 days (need 30)
- PASS **holds after the cut date**: cut 2021-04-14: before 82% (99 of 120), after 88% (42 of 48)

## Leakage
- Signals with any linked tender: 165. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 34. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2021-04-14: before 82% (99 of 120), after 88% (42 of 48). Holds.

## Organisations
- 153 organisations in the signals, 152 found as buyers in the corpus (152 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2016-02-10: Danvers, Invitation to Eligibility Period, 2015 Core Program SOI Applicants: Ivan G. Smith Elementary School (Danvers). Board meeting of 2016-01-27. Date proof: no dated press release found; board meeting page created 2016-01-21. [source](https://www.massschoolbuildings.org/events-meetings/board-meetings/1-27-16/)  
  **Predicted** If the Massachusetts School Building Authority board votes to invite a named school into the eligibility period, expect a Central Register designer-services notice (owner's project manager or designer) from the same town or district naming that school within 730 days. Window closes 2018-02-09.  
  **Happened** 2017-01-25, 350 days later: Danvers, Town of, [CR1-OPM] Seeking the services of a qualified Owners Project Manager(OPM)for the Smith Elementary School, located at 15 Lobao Drive, Danvers MA.. [macr:2017-01-25:d0004](https://archives.lib.state.ma.us/server/api/core/bitstreams/52d75599-73c2-4bb1-a3e9-2e12b4e5b987/content#page=6)
- **Saw** 2017-02-15: Bridgewater-Raynham Regional School District, Invitation to Eligibility Period, 2016 Core Program SOI Applicants: George H. Mitchell Elementary School (Bridgewater-Raynham Regional School District). Board meeting of 2017-02-15. Date proof: press release of 2017-02-15: https://www.massschoolbuildings.org/georgehmitchell_es_ep/. [source](https://www.massschoolbuildings.org/events-meetings/board-meetings/2-15-17/)  
  **Predicted** If the Massachusetts School Building Authority board votes to invite a named school into the eligibility period, expect a Central Register designer-services notice (owner's project manager or designer) from the same town or district naming that school within 730 days. Window closes 2019-02-15.  
  **Happened** 2017-11-22, 280 days later: Bridgewater-Raynham Regional School District, [CR1-OPM] Feasibility Study for the Mitchell Elementary School Repair, Renovation, Renovation/Addition, and/or New Construction Project.. [macr:2017-11-22:d0008](https://archives.lib.state.ma.us/server/api/core/bitstreams/b6372ac1-5f3f-41bb-8a00-615f83199703/content#page=8)
- **Saw** 2017-12-14: Bristol-Plymouth Regional Vocational Technical School District, Invitation to Eligibility Period, 2017 Core Program SOI Applicants: Bristol-Plymouth Regional Vocational Technical High School (Bristol-Plymouth Regional Vocational Technical School District). Board meeting of 2017-12-13. Date proof: press release of 2017-12-14: https://www.massschoolbuildings.org/b. [source](https://www.massschoolbuildings.org/events-meetings/board-meetings/12-13-17/)  
  **Predicted** If the Massachusetts School Building Authority board votes to invite a named school into the eligibility period, expect a Central Register designer-services notice (owner's project manager or designer) from the same town or district naming that school within 730 days. Window closes 2019-12-14.  
  **Happened** 2019-08-28, 622 days later: Bristol-Plymouth Regional Technical, [CR1-OPM] The Bristol-Plymouth Regional Technical School District (the "Owner") is seeking the services of a qualified Owners Project Manager (OPM) as defined in MGL Chap. [macr:2019-08-28:d0009](https://archives.lib.state.ma.us/server/api/core/bitstreams/9fe29e19-a114-496f-903a-cc972e312650/content#page=9)
- **Saw** 2018-12-12: Brookline, Invitation to Eligibility Period: John R. Pierce School (Brookline). Board meeting of 2018-12-12. Date proof: press release of 2018-12-12: https://www.massschoolbuildings.org/johnrpierce_es_ep/. [source](https://www.massschoolbuildings.org/events-meetings/board-meetings/12-12-18/)  
  **Predicted** If the Massachusetts School Building Authority board votes to invite a named school into the eligibility period, expect a Central Register designer-services notice (owner's project manager or designer) from the same town or district naming that school within 730 days. Window closes 2020-12-11.  
  **Happened** 2020-06-03, 539 days later: Brookline, Town of, [CR1-DESIGNER] John R. Pierce School Project 50 School Street Brookline, Massachusetts 02446. [macr:2020-06-03:d0001](https://archives.lib.state.ma.us/server/api/core/bitstreams/3f9552b2-8676-46b0-9ce2-167b2ce19ab5/content#page=5)
- **Saw** 2019-12-11: Wakefield, Invitation to Eligibility Period: Wakefield Memorial High School (Wakefield). Board meeting of 2019-12-11. Date proof: press release of 2019-12-11: https://www.massschoolbuildings.org/wakefieldmemorial_hs_ep/. [source](https://www.massschoolbuildings.org/events-meetings/board-meetings/12-11-19/)  
  **Predicted** If the Massachusetts School Building Authority board votes to invite a named school into the eligibility period, expect a Central Register designer-services notice (owner's project manager or designer) from the same town or district naming that school within 730 days. Window closes 2021-12-10.  
  **Happened** 2021-02-24, 441 days later: Wakefield, Town of, [CR1-OPM] Request for Owners Project Manager Services for Design, Construction, addition to and/or renovation of the Wakefield Memorial High School.. [macr:2021-02-24:d0005](https://archives.lib.state.ma.us/server/api/core/bitstreams/38e7b3e2-1ef3-439c-a183-cd9b2d2c2911/content#page=7)

Signals with no tender (false alarms): 2016-02-10 Blue Hills Regional School District; 2018-09-12 Amesbury; 2020-04-29 Fitchburg.
Tenders with no signal (misses): [macr:2026-11-18:d0002](https://archives.lib.state.ma.us/server/api/core/bitstreams/c7726e35-5dc3-4876-82ff-eaab95f03562/content#page=5) 2026-11-18; [macr:2026-11-11:d0004](https://archives.lib.state.ma.us/server/api/core/bitstreams/bd181377-dcc8-4768-a06c-98002b342acd/content#page=6) 2026-11-11; [macr:2026-11-11:d0005](https://archives.lib.state.ma.us/server/api/core/bitstreams/bd181377-dcc8-4768-a06c-98002b342acd/content#page=7) 2026-11-11.

Corpus: 4,720,359 notices (2,120,847 calls), 2016-01-06 to 2026-11-25; plus lab/corpus_extra/w4us-ma-central-register.jsonl (67640 tenders). Thresholds: lab/bench.py, top of file.

# PARTIAL: Massachusetts (control, expected dead): school authority approves project scope and budget, then a construction-manager request for the named school

**Idea.** Control rule. Districts that build with a construction manager at risk ask for that manager before the scope-and-budget vote, so this notice should NOT follow the vote more often than it precedes it.
**Rule.** If the Massachusetts School Building Authority board approves the project scope and budget of a named school, expect a Central Register request for a construction manager from the same town or district naming that school within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Massachusetts School Building Authority, board meeting information pages and dated press releases

**Verdict: PARTIAL.** fails: hit rate (6.9%, 95% interval 3.7% to 13% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 2.86 (95% interval 0.84 to 9.73) over a baseline of 2.2%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 19.00 (95% interval 1.12 to 323.10) over a baseline of 0%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 157 in the file, 130 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 6.9%: 9 of 130 (95% interval 3.7% to 13%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.2% (organisation level; after the signal: 6.9%; n=130) |
| Baseline 2: matched organisations without the signal | 0% (11 control organisations) |
| Same organisations, same length of time just before the signal | 19% |
| Lift over random days | 2.86 (95% interval 0.84 to 9.73) |
| Lift over matched organisations | 19.00 (95% interval 1.12 to 323.10) |
| Lead time (signal to tender) | median 196.0 days; middle half 48.0 to 399.0; 89% at least 30 days ahead (n=9) |
| Real tenders in scope | 87; caught 12 (14%); missed 75 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 143 | 4.9% (7) | 9.2% (8 of 87) | 3.00 |
| balanced | 730 | 130 | 6.9% (9) | 14% (12 of 87) | 2.86 |
| wide | 1095 | 114 | 7.9% (9) | 15% (13 of 87) | 3.04 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 130 scoreable signals (need 30)
- FAIL **hit rate**: 6.9%, 95% interval 3.7% to 13% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 2.86 (95% interval 0.84 to 9.73) over a baseline of 2.2%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 19.00 (95% interval 1.12 to 323.10) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 18 of 157 dates are estimates; scored 14 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 196.0 days (need 30)
- PASS **holds after the cut date**: cut 2021-10-27: before 6.3% (6 of 95), after 8.6% (3 of 35)

## Leakage
- Signals with any linked tender: 14. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 18. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2021-10-27: before 6.3% (6 of 95), after 8.6% (3 of 35). Holds.

## Organisations
- 137 organisations in the signals, 136 found as buyers in the corpus (136 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2019-02-13: Marblehead, Invitation to Project Scope and Budget – Estimated Maximum Total Facilities Gran: Elbridge Gerry Elementary School (Marblehead). Board meeting of 2019-02-13. Date proof: press release of 2019-02-13: https://www.massschoolbuildings.org/elbridgegerry_es_grant/. [source](https://www.massschoolbuildings.org/events-meetings/board-meetings/2-13-19/)  
  **Predicted** If the Massachusetts School Building Authority board approves the project scope and budget of a named school, expect a Central Register request for a construction manager from the same town or district naming that school within 730 days. Window closes 2021-02-12.  
  **Happened** 2019-08-28, 196 days later: Marblehead, Town of, [CR2-GENERAL-CM] Construction Manager at Risk RFQ (Request For Qualifications) for the Elbridge Gerry Elementary School located in Marblehead, MA. [macr:2019-08-28:g0048](https://archives.lib.state.ma.us/server/api/core/bitstreams/9fe29e19-a114-496f-903a-cc972e312650/content#page=28)
- **Saw** 2021-02-11: Groton-Dunstable Regional School District, Invitation to Project Scope and Budget – Estimated Maximum Total Facilities Gran: Florence Roche School (Groton-Dunstable Regional School District). Board meeting of 2021-02-11. Date proof: press release of 2021-02-11: https://www.massschoolbuildings.org/grotondunstable_es_grant/. [source](https://www.massschoolbuildings.org/events-meetings/board-meetings/2-11-21/)  
  **Predicted** If the Massachusetts School Building Authority board approves the project scope and budget of a named school, expect a Central Register request for a construction manager from the same town or district naming that school within 730 days. Window closes 2023-02-11.  
  **Happened** 2021-03-31, 48 days later: Groton, Town of, [CR2-GENERAL-CM] Construction Manager at Risk RFQ (Request for Qualifications) for the Florence Roche Elementary School located in Groton, MA. [macr:2021-03-31:g0052](https://archives.lib.state.ma.us/server/api/core/bitstreams/16a52bb7-20a2-437a-a9c5-5d89abf42e66/content#page=31)
- **Saw** 2021-08-25: Boston, Invitation to Project Scope and Budget – Estimated Maximum Total Facilities Gran: William E. Carter School (Boston). Board meeting of 2021-08-25. Date proof: press release of 2021-08-25: https://www.massschoolbuildings.org/feasibilitystudies/. [source](https://www.massschoolbuildings.org/events-meetings/board-meetings/8-25-21/)  
  **Predicted** If the Massachusetts School Building Authority board approves the project scope and budget of a named school, expect a Central Register request for a construction manager from the same town or district naming that school within 730 days. Window closes 2023-08-25.  
  **Happened** 2021-09-01, 7 days later: Boston, City of, [CR2-GENERAL-CM] Request for Qualifications Construction Management at Risk Services William E. Carter School Project. [macr:2021-09-01:g0011](https://archives.lib.state.ma.us/server/api/core/bitstreams/20ab7ee8-8924-421a-ac09-b6dcfeb06f93/content#page=10)
- **Saw** 2022-06-22: Spencer-East Brookfield Regional School District, Invitation to Project Scope and Budget – Estimated Maximum Total Facilities Gran: David Prouty High School (Spencer-East Brookfield Regional School District). Board meeting of 2022-06-22. Date proof: press release of 2022-06-22: https://www.massschoolbuildings.org/spencerphs/. [source](https://www.massschoolbuildings.org/events-meetings/board-meetings/6-22-2022/)  
  **Predicted** If the Massachusetts School Building Authority board approves the project scope and budget of a named school, expect a Central Register request for a construction manager from the same town or district naming that school within 730 days. Window closes 2024-06-21.  
  **Happened** 2023-07-26, 399 days later: Spencer/East Brookfield School District, [CR2-GENERAL-CM] David Prouty High School Add/Reno. Elevator Bids Only at this time: A +-126,823 David Prouty High School Add/Reno Project located at 302 Main St., Spencer, MA 0. [macr:2023-07-26:g0122](https://archives.lib.state.ma.us/server/api/core/bitstreams/1f2eeed6-0bbe-4a7a-a732-fd755ce4bfef/content#page=65)
- **Saw** 2024-04-24: Stoughton, Invitation to Project Scope and Budget: Estimated Maximum Total Facilities Grant: South Elementary School (Stoughton). Board meeting of 2024-04-24. Date proof: press release of 2024-04-24: https://www.massschoolbuildings.org/grantstoughton/. [source](https://www.massschoolbuildings.org/events-meetings/board-meetings/4-24-2024/)  
  **Predicted** If the Massachusetts School Building Authority board approves the project scope and budget of a named school, expect a Central Register request for a construction manager from the same town or district naming that school within 730 days. Window closes 2026-04-24.  
  **Happened** 2025-06-11, 413 days later: Stoughton, Town of, [CR2-GENERAL-CM] QUALIFICATIONS FOR CONSTRUCTION MANAGER AT RISK The proposed South Elementary School is a three-story, 101,370 gsf building for 515 students in grades K±Loca. [macr:2025-06-11:g0104](https://archives.lib.state.ma.us/server/api/core/bitstreams/eb3e1592-7898-4089-b887-907e2fd6c35a/content#page=56)

Signals with no tender (false alarms): 2016-01-28 Billerica; 2018-08-29 Manchester Essex Regional School District; 2021-08-25 Stoneham.
Tenders with no signal (misses): [macr:2026-10-14:g0069](https://archives.lib.state.ma.us/server/api/core/bitstreams/3749e210-0290-4190-8749-0f4b09c06ff4/content#page=39) 2026-10-14; [macr:2026-10-07:g0035](https://archives.lib.state.ma.us/server/api/core/bitstreams/40bcbf88-6a70-4b18-9a46-4a23bb7e636f/content#page=22) 2026-10-07; [macr:2026-09-23:g0099](https://archives.lib.state.ma.us/server/api/core/bitstreams/dc076511-ba6e-4e09-a1d5-6cf63849dad2/content#page=54) 2026-09-23.

Corpus: 4,720,359 notices (2,120,847 calls), 2016-01-06 to 2026-11-25; plus lab/corpus_extra/w4us-ma-central-register.jsonl (67640 tenders). Thresholds: lab/bench.py, top of file.

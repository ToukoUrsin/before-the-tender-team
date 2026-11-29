# PROVEN: Massachusetts: school authority authorises the funding agreement for a named school repair (roof, windows, boilers), then the bid for that work is advertised

**Idea.** The funding agreement vote names the school and the work (roof, boiler, windows and doors) a few months before the bid notice for that work.
**Rule.** If the Massachusetts School Building Authority board authorises a project funding agreement for an accelerated repair at a named school, expect a Central Register general-contracts notice from the same town or district naming that school and that kind of work (roof, boiler or heating, windows or doors) within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Massachusetts School Building Authority, board meeting information pages and dated press releases

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 339 in the file, 285 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 63%: 179 of 285 (95% interval 57% to 68%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.6% (organisation level; after the signal: 63%; n=285) |
| Baseline 2: matched organisations without the signal | 0.1% (163 control organisations) |
| Same organisations, same length of time just before the signal | 3.9% |
| Lift over random days | 22.44 (95% interval 11.26 to 44.69) |
| Lift over matched organisations | 256.43 (95% interval 24.66 to 2665.99) |
| Lead time (signal to tender) | median 119.0 days; middle half 70.0 to 188.5; 89% at least 30 days ahead (n=179) |
| Real tenders in scope | 3609; caught 231 (6.4%); missed 3378 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 182 | 310 | 45% (140) | 4.3% (156 of 3609) | 24.12 |
| balanced | 365 | 285 | 63% (179) | 6.4% (231 of 3609) | 22.44 |
| wide | 547 | 246 | 64% (158) | 6.8% (246 of 3609) | 14.54 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 285 scoreable signals (need 30)
- PASS **hit rate**: 63%, 95% interval 57% to 68% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 22.44 (95% interval 11.26 to 44.69) over a baseline of 2.6%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 256.43 (95% interval 24.66 to 2665.99) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 56 of 339 dates are estimates; scored 14 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 119.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-08-31: before 62% (126 of 202), after 64% (53 of 83)

## Leakage
- Signals with any linked tender: 204. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 3 (1.7%). Signals dated by an archive copy or an estimate: 56. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2022-08-31: before 62% (126 of 202), after 64% (53 of 83). Holds.

## Organisations
- 111 organisations in the signals, 107 found as buyers in the corpus (107 exact name, 0 by name inside name, 0 by key words, 0 by national id); 4 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2016-01-28: Springfield, Authorization to Execute Project Funding Agreement – Accelerated Repair Program: Mary M. Walsh School (Springfield). Board meeting of 2016-01-27. Date proof: press release of 2016-01-28: https://www.massschoolbuildings.org/final_audit-10/. [source](https://www.massschoolbuildings.org/events-meetings/board-meetings/1-27-16/)  
  **Predicted** If the Massachusetts School Building Authority board authorises a project funding agreement for an accelerated repair at a named school, expect a Central Register general-contracts notice from the same town or district naming that school and that kind of work (roof, boiler or heating, windows or doors) within 365 days. Window closes 2017-01-27.  
  **Happened** 2016-08-03, 188 days later: Springfield, City of, [CR2-GENERAL-BIGBID] Window and Door Replacements and Accessibility Upgrades at Mary M. Walsh Elementary School: Work includes, but is not limited to, replacement of windows, doors . [macr:2016-08-03:g0074](https://archives.lib.state.ma.us/server/api/core/bitstreams/b6e5bbc7-6bc4-4cc7-8be5-a2e99b3b6efd/content#page=42)
- **Saw** 2017-02-16: Springfield, Authorization to Execute Project Funding Agreement – Accelerated Repair Program,: M. Marcus Kiley Middle School (Springfield). Board meeting of 2017-02-15. Date proof: press release of 2017-02-16: https://www.massschoolbuildings.org/accelerated_repair_grants/. [source](https://www.massschoolbuildings.org/events-meetings/board-meetings/2-15-17/)  
  **Predicted** If the Massachusetts School Building Authority board authorises a project funding agreement for an accelerated repair at a named school, expect a Central Register general-contracts notice from the same town or district naming that school and that kind of work (roof, boiler or heating, windows or doors) within 365 days. Window closes 2018-02-16.  
  **Happened** 2017-10-25, 251 days later: Springfield, City of, [CR2-GENERAL-BIGBID] Window and Door Replacement, Accessibility Upgrades and Associated Work at Kiley Middle School. Removal and replacement of all exterior windows, storefronts and. [macr:2017-10-25:g0067](https://archives.lib.state.ma.us/server/api/core/bitstreams/da20bab1-bc5d-4cd5-b740-8e6cb16f98e7/content#page=38)
- **Saw** 2018-02-14: Athol-Royalston Regional School District, Authorization to Execute Project Funding Agreement – Accelerated Repair Program,: Athol High School (Athol-Royalston Regional School District). Board meeting of 2018-02-14. Date proof: press release of 2018-02-14: https://www.massschoolbuildings.org/accelerated_repair_grants-5/. [source](https://www.massschoolbuildings.org/events-meetings/board-meetings/2-14-18/)  
  **Predicted** If the Massachusetts School Building Authority board authorises a project funding agreement for an accelerated repair at a named school, expect a Central Register general-contracts notice from the same town or district naming that school and that kind of work (roof, boiler or heating, windows or doors) within 365 days. Window closes 2019-02-14.  
  **Happened** 2018-04-25, 70 days later: Athol-Royalston Regional School District, [CR2-GENERAL-BIGBID] Roof Replacement and Associated Repairs at Athol High School, 2363 Main Street, Athol, MA. [macr:2018-04-25:g0110](https://archives.lib.state.ma.us/server/api/core/bitstreams/03c7e3b6-8a4c-43e3-b4bd-0118536cfded/content#page=60)
- **Saw** 2018-02-14: Weymouth, Authorization to Execute Project Funding Agreement – Accelerated Repair Program,: Wessagusset Primary School (Weymouth). Board meeting of 2018-02-14. Date proof: press release of 2018-02-14: https://www.massschoolbuildings.org/accelerated_repair_grants-5/. [source](https://www.massschoolbuildings.org/events-meetings/board-meetings/2-14-18/)  
  **Predicted** If the Massachusetts School Building Authority board authorises a project funding agreement for an accelerated repair at a named school, expect a Central Register general-contracts notice from the same town or district naming that school and that kind of work (roof, boiler or heating, windows or doors) within 365 days. Window closes 2019-02-14.  
  **Happened** 2018-03-14, 28 days later: Weymouth, Town of, [CR2-GENERAL-BIGBID] MSBA Accelerated Repairs Program. Boiler Room Renovations at Thomas W. Hamilton and Wessagusset Primary Schools. DCAMM Certificate: HVAC. [macr:2018-03-14:g0110](https://archives.lib.state.ma.us/server/api/core/bitstreams/98c07462-dc36-4aab-9d78-a37fe01aa4f0/content#page=60)
- **Saw** 2021-06-23: Cambridge, Authorization to Execute Project Funding Agreement – Accelerated Repair Program,: Cambridgeport School (Cambridge). Board meeting of 2021-06-23. Date proof: press release of 2021-06-23: https://www.massschoolbuildings.org/accelerated_repair_grants-16/. [source](https://www.massschoolbuildings.org/events-meetings/board-meetings/6-23-21/)  
  **Predicted** If the Massachusetts School Building Authority board authorises a project funding agreement for an accelerated repair at a named school, expect a Central Register general-contracts notice from the same town or district naming that school and that kind of work (roof, boiler or heating, windows or doors) within 365 days. Window closes 2022-06-23.  
  **Happened** 2021-10-20, 119 days later: Cambridge, City of, [CR2-GENERAL-BIGBID] Cambridgeport Elementary School Door and Window Replacement. DCAMM General Category: Doors and Windows. [macr:2021-10-20:g0020](https://archives.lib.state.ma.us/server/api/core/bitstreams/6ef15436-62f6-4e8e-baaa-f3a4b4b8f87e/content#page=15)

Signals with no tender (false alarms): 2016-02-10 Cambridge; 2018-07-11 Norton; 2021-12-15 Plymouth.
Tenders with no signal (misses): [macr:2026-11-25:g0010](https://archives.lib.state.ma.us/server/api/core/bitstreams/8c3d2b55-e01b-4f5d-bf4b-4fefcc329504/content#page=10) 2026-11-25; [macr:2026-11-25:g0032](https://archives.lib.state.ma.us/server/api/core/bitstreams/8c3d2b55-e01b-4f5d-bf4b-4fefcc329504/content#page=21) 2026-11-25; [macr:2026-11-25:g0070](https://archives.lib.state.ma.us/server/api/core/bitstreams/8c3d2b55-e01b-4f5d-bf4b-4fefcc329504/content#page=40) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2016-01-06 to 2026-11-25; plus lab/corpus_extra/w4us-ma-central-register.jsonl (67640 tenders). Thresholds: lab/bench.py, top of file.

# PROVEN: Massachusetts: school authority invites a district into a feasibility study, then the district advertises for its project manager and designer

**Idea.** When the state school building authority votes a named school into feasibility study, the district must hire an owner's project manager and a designer by public request, usually within two to six months.
**Rule.** If the Massachusetts School Building Authority board votes to invite a named school into feasibility study, expect a Central Register designer-services notice (owner's project manager or designer) from the same town or district naming that school within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Massachusetts School Building Authority, board meeting information pages and dated press releases

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 166 in the file, 143 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 93%: 133 of 143 (95% interval 88% to 96%) |
| Baseline 1: same organisations, random days away from the signal's own window | 3.5% (organisation level; after the signal: 93%; n=143) |
| Baseline 2: matched organisations without the signal | 0% (54 control organisations) |
| Same organisations, same length of time just before the signal | 4.0% |
| Lift over random days | 24.20 (95% interval 10.66 to 54.92) |
| Lift over matched organisations | 267.00 (95% interval 16.77 to 4249.98) |
| Lead time (signal to tender) | median 70.0 days; middle half 49.0 to 112.0; 90% at least 30 days ahead (n=133) |
| Real tenders in scope | 817; caught 266 (33%); missed 551 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 182 | 158 | 82% (129) | 24% (193 of 817) | 29.48 |
| balanced | 365 | 143 | 93% (133) | 33% (266 of 817) | 24.20 |
| wide | 547 | 139 | 93% (129) | 33% (267 of 817) | 15.30 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 143 scoreable signals (need 30)
- PASS **hit rate**: 93%, 95% interval 88% to 96% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 24.20 (95% interval 10.66 to 54.92) over a baseline of 3.5%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 267.00 (95% interval 16.77 to 4249.98) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 7 of 166 dates are estimates; scored 14 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 70.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-12-21: before 92% (92 of 100), after 95% (41 of 43)

## Leakage
- Signals with any linked tender: 149. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (0.8%). Signals dated by an archive copy or an estimate: 7. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2022-12-21: before 92% (92 of 100), after 95% (41 of 43). Holds.

## Organisations
- 140 organisations in the signals, 140 found as buyers in the corpus (140 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2016-11-15: Dennis- Yarmouth Regional School District, Invitation to Feasibility Study: Mattacheese Middle School (Dennis- Yarmouth Regional School District). Board meeting of 2016-11-09. Date proof: press release of 2016-11-15: https://www.massschoolbuildings.org/fs_invitations/. [source](https://www.massschoolbuildings.org/events-meetings/board-meetings/11-9-16/)  
  **Predicted** If the Massachusetts School Building Authority board votes to invite a named school into feasibility study, expect a Central Register designer-services notice (owner's project manager or designer) from the same town or district naming that school within 365 days. Window closes 2017-11-15.  
  **Happened** 2016-12-14, 29 days later: Dennis-Yarmouth Regional School District, [CR1-OPM] REQUEST FOR SERVICES for Owners Project Manager to represent owner during feasibility study and schematic design phases of project initially for the Mattacheese. [macr:2016-12-14:d0007](https://archives.lib.state.ma.us/server/api/core/bitstreams/cc0c2002-c9a3-445b-a113-832b6ec3f779/content#page=8)
- **Saw** 2017-10-25: Gardner, Invitation to Feasibility Study: Waterford Street Elementary School (Gardner). Board meeting of 2017-10-25. Date proof: press release of 2017-10-25: https://www.massschoolbuildings.org/feasability_studies-2/. [source](https://www.massschoolbuildings.org/events-meetings/board-meetings/10-25-17/)  
  **Predicted** If the Massachusetts School Building Authority board votes to invite a named school into feasibility study, expect a Central Register designer-services notice (owner's project manager or designer) from the same town or district naming that school within 365 days. Window closes 2018-10-25.  
  **Happened** 2017-12-13, 49 days later: Gardner, City of, [CR1-OPM] Request for Services for an OPM for an MSBA School Project. [macr:2017-12-13:d0004](https://archives.lib.state.ma.us/server/api/core/bitstreams/eeb8d2a5-bfcc-4a69-8e13-3041b778a935/content#page=6)
- **Saw** 2022-03-02: Dedham, Invitation to Feasibility Study: Oakdale Elementary School (Dedham). Board meeting of 2022-03-02. Date proof: press release of 2022-03-02: https://www.massschoolbuildings.org/feasibilitystudies-3/. [source](https://www.massschoolbuildings.org/events-meetings/board-meetings/3-2-2022/)  
  **Predicted** If the Massachusetts School Building Authority board votes to invite a named school into feasibility study, expect a Central Register designer-services notice (owner's project manager or designer) from the same town or district naming that school within 365 days. Window closes 2023-03-02.  
  **Happened** 2022-05-11, 70 days later: Dedham, Town of, [CR1-OPM] The Town of Dedham is seeking the services of a qualified Owner¶s Project Manager (OPM) as defined in M.G.L. c.149, § 44A½ and as further defined by the provisi. [macr:2022-05-11:d0003](https://archives.lib.state.ma.us/server/api/core/bitstreams/7ede3931-e5d6-4e7b-a13c-32de95cc035f/content#page=6)
- **Saw** 2023-12-13: West Bridgewater, Invitation to Feasibility Study – Vote: Rose L. MacDonald Elementary School (West Bridgewater). Board meeting of 2023-12-13. Date proof: press release of 2023-12-13: https://www.massschoolbuildings.org/feasibilitystudywestbridgewater/. [source](https://www.massschoolbuildings.org/events-meetings/board-meetings/12-13-2023/)  
  **Predicted** If the Massachusetts School Building Authority board votes to invite a named school into feasibility study, expect a Central Register designer-services notice (owner's project manager or designer) from the same town or district naming that school within 365 days. Window closes 2024-12-12.  
  **Happened** 2024-06-19, 189 days later: West Bridgewater, Town of, [CR1-DESIGNER] Rose L. MacDonald Elementary School. [macr:2024-06-19:d0006](https://archives.lib.state.ma.us/server/api/core/bitstreams/01c81a7a-809d-41bf-b762-75c2aa374451/content#page=7)
- **Saw** 2025-02-26: Framingham, Invitation to Feasibility Study – Vote: Hemenway Elementary School (Framingham). Board meeting of 2025-02-26. Date proof: press release of 2025-02-26: https://www.massschoolbuildings.org/feasibilitystudy-11/. [source](https://www.massschoolbuildings.org/events-meetings/board-meetings/2-26-2025/)  
  **Predicted** If the Massachusetts School Building Authority board votes to invite a named school into feasibility study, expect a Central Register designer-services notice (owner's project manager or designer) from the same town or district naming that school within 365 days. Window closes 2026-02-26.  
  **Happened** 2025-06-18, 112 days later: Framingham, City of, [CR1-OPM] OPM Hemenway Elementary School.. [macr:2025-06-18:d0001](https://archives.lib.state.ma.us/server/api/core/bitstreams/1cc61764-7567-435b-80fa-31453142038f/content#page=5)

Signals with no tender (false alarms): 2016-05-26 Tisbury; 2017-02-15 Shrewsbury; 2022-04-27 Holyoke.
Tenders with no signal (misses): [macr:2026-11-18:d0002](https://archives.lib.state.ma.us/server/api/core/bitstreams/c7726e35-5dc3-4876-82ff-eaab95f03562/content#page=5) 2026-11-18; [macr:2026-11-11:d0004](https://archives.lib.state.ma.us/server/api/core/bitstreams/bd181377-dcc8-4768-a06c-98002b342acd/content#page=6) 2026-11-11; [macr:2026-11-11:d0005](https://archives.lib.state.ma.us/server/api/core/bitstreams/bd181377-dcc8-4768-a06c-98002b342acd/content#page=7) 2026-11-11.

Corpus: 4,720,359 notices (2,120,847 calls), 2016-01-06 to 2026-11-25; plus lab/corpus_extra/w4us-ma-central-register.jsonl (67640 tenders). Thresholds: lab/bench.py, top of file.

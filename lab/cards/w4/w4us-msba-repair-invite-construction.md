# PROVEN: Massachusetts: school authority invites a school into the accelerated repair programme (roof, windows, boilers), then the repair bid is advertised

**Idea.** An invitation into the repair programme names the school whose roof, windows or boilers will be replaced; the bid notice follows in one to two years.
**Rule.** If the Massachusetts School Building Authority board invites a named school into the accelerated repair programme, expect a Central Register general-contracts notice from the same town or district naming that school and roof, boiler, heating, window or door work within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Massachusetts School Building Authority, board meeting information pages and dated press releases

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 406 in the file, 311 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 62%: 192 of 311 (95% interval 56% to 67%) |
| Baseline 1: same organisations, random days away from the signal's own window | 15% (organisation level; after the signal: 62%; n=311) |
| Baseline 2: matched organisations without the signal | 0.1% (152 control organisations) |
| Same organisations, same length of time just before the signal | 17% |
| Lift over random days | 4.19 (95% interval 3.16 to 5.55) |
| Lift over matched organisations | 275.00 (95% interval 26.45 to 2859.56) |
| Lead time (signal to tender) | median 430.5 days; middle half 307.5 to 517.0; 100% at least 30 days ahead (n=192) |
| Real tenders in scope | 4017; caught 260 (6.5%); missed 3757 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 401 | 18% (74) | 2.2% (89 of 4017) | 1.97 |
| balanced | 730 | 311 | 62% (192) | 6.5% (260 of 4017) | 4.19 |
| wide | 1095 | 241 | 67% (162) | 7.3% (292 of 4017) | 3.44 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 311 scoreable signals (need 30)
- PASS **hit rate**: 62%, 95% interval 56% to 67% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 4.19 (95% interval 3.16 to 5.55) over a baseline of 15%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 275.00 (95% interval 26.45 to 2859.56) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 76 of 406 dates are estimates; scored 14 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 430.5 days (need 30)
- PASS **holds after the cut date**: cut 2022-10-26: before 62% (149 of 241), after 61% (43 of 70)

## Leakage
- Signals with any linked tender: 229. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 76. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2022-10-26: before 62% (149 of 241), after 61% (43 of 70). Holds.

## Organisations
- 136 organisations in the signals, 132 found as buyers in the corpus (132 exact name, 0 by name inside name, 0 by key words, 0 by national id); 4 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2016-05-26: Mashpee, Invitation to Accelerated Repair Program – Project List: Quashnet Elementary School (Mashpee). Board meeting of 2016-05-25. Date proof: press release of 2016-05-26: https://www.massschoolbuildings.org/arp-7/. [source](https://www.massschoolbuildings.org/events-meetings/board-meetings/5-25-16/)  
  **Predicted** If the Massachusetts School Building Authority board invites a named school into the accelerated repair programme, expect a Central Register general-contracts notice from the same town or district naming that school and roof, boiler, heating, window or door work within 730 days. Window closes 2018-05-26.  
  **Happened** 2017-10-25, 517 days later: Mashpee, Town of, [CR2-GENERAL-BIGBID] MSBA ARP Windows & Doors, EIFS and Roof Replacement with ADA Accessibility Upgrade Project at Quashnet Elementary School, 150 Old Barnstable Road, Mashpee, MA 0. [macr:2017-10-25:g0041](https://archives.lib.state.ma.us/server/api/core/bitstreams/da20bab1-bc5d-4cd5-b740-8e6cb16f98e7/content#page=25)
- **Saw** 2017-05-12: Weymouth, Invitation to Accelerated Repair Program: Wessagusset Primary School (Weymouth). Board meeting of 2017-05-12. Date proof: press release of 2017-05-11: https://www.massschoolbuildings.org/accelerated_repair_program/. [source](https://www.massschoolbuildings.org/events-meetings/board-meetings/5-12-17/)  
  **Predicted** If the Massachusetts School Building Authority board invites a named school into the accelerated repair programme, expect a Central Register general-contracts notice from the same town or district naming that school and roof, boiler, heating, window or door work within 730 days. Window closes 2019-05-12.  
  **Happened** 2018-03-14, 306 days later: Weymouth, Town of, [CR2-GENERAL-BIGBID] MSBA Accelerated Repairs Program. Boiler Room Renovations at Thomas W. Hamilton and Wessagusset Primary Schools. DCAMM Certificate: HVAC. [macr:2018-03-14:g0110](https://archives.lib.state.ma.us/server/api/core/bitstreams/98c07462-dc36-4aab-9d78-a37fe01aa4f0/content#page=60)
- **Saw** 2019-07-10: Brockton, Invitation to Accelerated Repair Program: Huntington Alternative School (Brockton). Board meeting of 2019-06-26. Date proof: no dated press release found; board meeting page created 2019-06-26. [source](https://www.massschoolbuildings.org/events-meetings/board-meetings/6-26-19/)  
  **Predicted** If the Massachusetts School Building Authority board invites a named school into the accelerated repair programme, expect a Central Register general-contracts notice from the same town or district naming that school and roof, boiler, heating, window or door work within 730 days. Window closes 2021-07-09.  
  **Happened** 2021-02-10, 581 days later: Brockton, City of, [CR2-GENERAL-BIGBID] Huntington Alternative School - roof replacement project 121 Warren Ave., Brockton, MA 02301. [macr:2021-02-10:g0031](https://archives.lib.state.ma.us/server/api/core/bitstreams/f1b07fc7-d457-499d-9ab5-2187ee5836bb/content#page=20)
- **Saw** 2020-12-16: Worcester, Invitation to Accelerated Repair Program: Worcester Arts Magnet School (Worcester). Board meeting of 2020-12-16. Date proof: press release of 2020-12-15: https://www.massschoolbuildings.org/accelerated_repair_program-4/. [source](https://www.massschoolbuildings.org/events-meetings/board-meetings/12-16-20/)  
  **Predicted** If the Massachusetts School Building Authority board invites a named school into the accelerated repair programme, expect a Central Register general-contracts notice from the same town or district naming that school and roof, boiler, heating, window or door work within 730 days. Window closes 2022-12-16.  
  **Happened** 2022-02-16, 427 days later: Worcester, City of, [CR2-GENERAL-BIGBID] Roof Replacement Project at Worcester Arts Magnet School, 315 St. Nicholas Avenue, Worcester, MA 01606.. [macr:2022-02-16:g0129](https://archives.lib.state.ma.us/server/api/core/bitstreams/53c048b9-3ef1-4b34-b56e-b43a1f938f95/content#page=69)
- **Saw** 2022-10-26: Scituate, Invitation to Accelerated Repair Program – Vote: Scituate High School (Scituate). Board meeting of 2022-10-26. Date proof: press release of 2022-10-26: https://www.massschoolbuildings.org/arp-13/. [source](https://www.massschoolbuildings.org/events-meetings/board-meetings/10-26-2022/)  
  **Predicted** If the Massachusetts School Building Authority board invites a named school into the accelerated repair programme, expect a Central Register general-contracts notice from the same town or district naming that school and roof, boiler, heating, window or door work within 730 days. Window closes 2024-10-25.  
  **Happened** 2023-06-28, 245 days later: Scituate, Town of, [CR2-GENERAL-BIGBID] Phase II ±Girls Team Room renovation of the Scituate High School Locker Rooms at 606 Chief Justice Cushing Hwy, Scituate, MA. the demolition of the existing gi. [macr:2023-06-28:g0066](https://archives.lib.state.ma.us/server/api/core/bitstreams/d184625b-4450-4747-8440-680fdb6033d3/content#page=38)

Signals with no tender (false alarms): 2016-05-26 Agawam; 2018-07-11 Swansea; 2021-10-27 Westford.
Tenders with no signal (misses): [macr:2026-11-25:g0010](https://archives.lib.state.ma.us/server/api/core/bitstreams/8c3d2b55-e01b-4f5d-bf4b-4fefcc329504/content#page=10) 2026-11-25; [macr:2026-11-25:g0050](https://archives.lib.state.ma.us/server/api/core/bitstreams/8c3d2b55-e01b-4f5d-bf4b-4fefcc329504/content#page=30) 2026-11-25; [macr:2026-11-25:g0070](https://archives.lib.state.ma.us/server/api/core/bitstreams/8c3d2b55-e01b-4f5d-bf4b-4fefcc329504/content#page=40) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2016-01-06 to 2026-11-25; plus lab/corpus_extra/w4us-ma-central-register.jsonl (67640 tenders). Thresholds: lab/bench.py, top of file.

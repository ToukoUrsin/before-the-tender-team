# PARTIAL: Ireland: planning application on a school site, then any works tender naming the school

**Idea.** A school extension or new school building needs planning permission from the council before the works are tendered.
**Rule.** If a planning application is received for a named Irish school site, expect a works tender (CPV 45) of the school board, the education and training board or the Department of Education naming that school within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** National Planning Application Database (Ireland, open ArcGIS feature service of the planning registers of all 31 councils), applications on school sites received 2019 to 2026

**Verdict: PARTIAL.** fails: hit rate (9.6%, 95% interval 7.5% to 12% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.31 (95% interval 0.87 to 1.95) over a baseline of 7.1%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 1434 in the file, 615 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 9.6%: 59 of 615 (95% interval 7.5% to 12%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.1% (organisation level; after the signal: 9.3%; n=538) |
| Baseline 2: matched organisations without the signal | 0% (5 control organisations) |
| Same organisations, same length of time just before the signal | 3.5% |
| Lift over random days | 1.31 (95% interval 0.87 to 1.95) |
| Lift over matched organisations | 119.00 (95% interval 7.37 to 1920.54) |
| Lead time (signal to tender) | median 296.0 days; middle half 160.0 to 441.0; 100% at least 30 days ahead (n=59) |
| Real tenders in scope | 776; caught 149 (19%); missed 627 |
| Of those in Viran's dataset | 10 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 810 | 6.8% (55) | 13% (98 of 776) | 1.69 |
| balanced | 730 | 615 | 9.6% (59) | 19% (149 of 776) | 1.31 |
| wide | 1095 | 470 | 14% (64) | 25% (196 of 776) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 615 scoreable signals (need 30)
- FAIL **hit rate**: 9.6%, 95% interval 7.5% to 12% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.31 (95% interval 0.87 to 1.95) over a baseline of 7.1%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 119.00 (95% interval 7.37 to 1920.54) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 1434 of 1434 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 296.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-09-20: before 8.3% (36 of 431), after 12% (23 of 184)

## Leakage
- Signals with any linked tender: 168. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 1434. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-09-20: before 8.3% (36 of 431), after 12% (23 of 184). Holds.

## Organisations
- 230 organisations in the signals, 230 found as buyers in the corpus (230 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-10-01: Department of Education, Permission at Grange Road, Baldoyle, Donaghmede: The development will consist of amendments to previously approved Planning (Reference No. F19A/0461) to the 16 Classroom Primary School: The addition of 3 No. flagpoles to the front of the school. The single storey SNU wing is to be raised in height t (FINGALCOUN-F21A-0498). [source](https://planning.agileapplications.ie/fingal/application-details/?ref=F21A/0498)  
  **Predicted** If a planning application is received for a named Irish school site, expect a works tender (CPV 45) of the school board, the education and training board or the Department of Education naming that school within 730 days. Window closes 2023-10-01.  
  **Happened** 2022-03-07, 157 days later: Newtownmountkennedy Primary School, New build 10 classroom primary school with 2 classroom SEN unit on existing school site at Newtownmountkennedy Primary School, Newtownmountkennedy, Co. Wicklow. [ted:118469-2022](https://ted.europa.eu/en/notice/-/detail/118469-2022)
- **Saw** 2023-03-16: Department of Education, PERMISSION at Templemichael College , Templemichael Glebe , Co. Longford: the development will consist of (a) a new single-storey extension consisting of a two classroom special needs unit to the west side of the existing school (b) a new standalone two storey gym building to the west of the existin (LONGFORDCO-2345). [source](http://www.eplanning.ie/LongfordCC/AppFileRefDetails/2345/0)  
  **Predicted** If a planning application is received for a named Irish school site, expect a works tender (CPV 45) of the school board, the education and training board or the Department of Education naming that school within 730 days. Window closes 2025-03-15.  
  **Happened** 2023-06-02, 78 days later: Longford and Westmeath Education and Training Board, Roof Works at Templemichael College RN 71730O, County Longford. [ted:330557-2023](https://ted.europa.eu/en/notice/-/detail/330557-2023)
- **Saw** 2023-10-02: Department of Education, PERMISSION at Athleague National School , Athleague , Co. Roscommon: Permission for construction of a single-storey classroom extension with ancillary accommodations and associated site work at (ROSCOMMONC-2360113). [source](http://www.eplanning.ie/RoscommonCC/AppFileRefDetails/2360113/0)  
  **Predicted** If a planning application is received for a named Irish school site, expect a works tender (CPV 45) of the school board, the education and training board or the Department of Education naming that school within 730 days. Window closes 2025-10-01.  
  **Happened** 2025-05-19, 595 days later: Athleague National School, Building Works at Athleague National School, Athleague, Co. Roscommon. [ted:321416-2025](https://ted.europa.eu/en/notice/-/detail/321416-2025)
- **Saw** 2024-01-23: Department of Education, PERMISSION at Scoil Mhuire agus Íde , Bóher Buí Newcastle West , Co. Limerick: The development will consist of: (i) A new two storey school building standalone extension, incorporating Classrooms, Specialist Teaching spaces, Special Education Needs Unit, Offices and Ancillary accommodation. Services (LIMERICKCO-2460013). [source](https://eplanning.ie/LimerickCCC/AppFileRefDetails/2460013/0)  
  **Predicted** If a planning application is received for a named Irish school site, expect a works tender (CPV 45) of the school board, the education and training board or the Department of Education naming that school within 730 days. Window closes 2026-01-22.  
  **Happened** 2024-11-14, 296 days later: Scoil Mhuire, Caisleán Nua, Proposed single-storey extension to an existing national school building, including all associated site works at Scoil Mhuire National School, Newcastle, Co. Tipperary. [ted:694657-2024](https://ted.europa.eu/en/notice/-/detail/694657-2024)
- **Saw** 2024-03-14: Department of Education, PERMISSION at Rahugh National School , Rahugh , Co. Westmeath: construction of a single-storey classroom extension with ancillary accommodations and associated site works (WESTMEATHC-2460057). [source](http://www.eplanning.ie/WestmeathCC/AppFileRefDetails/2460057/0)  
  **Predicted** If a planning application is received for a named Irish school site, expect a works tender (CPV 45) of the school board, the education and training board or the Department of Education naming that school within 730 days. Window closes 2026-03-14.  
  **Happened** 2025-05-27, 439 days later: Rahugh National School, Building Works at Rahugh NS. [ted:340202-2025](https://ted.europa.eu/en/notice/-/detail/340202-2025)

Signals with no tender (false alarms): 2021-04-21 Department of Education (LONGFORDCO-2193); 2023-12-01 Department of Education (DUBLINCITY-4795-23); 2021-02-17 Department of Education (TIPPERARYC-21110).
Tenders with no signal (misses): [ted:825511-2026](https://ted.europa.eu/en/notice/-/detail/825511-2026) 2026-11-27; [ted:822571-2026](https://ted.europa.eu/en/notice/-/detail/822571-2026) 2026-11-26; [ted:799729-2026](https://ted.europa.eu/en/notice/-/detail/799729-2026) 2026-11-17.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

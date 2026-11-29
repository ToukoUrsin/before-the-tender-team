# DEAD: Ireland: planning application for a named school building project, then the design services tender

**Idea.** Control: design teams are bought before the planning application, so this should not lead.
**Rule.** If a planning application for a named Irish school describes a building project, expect an architectural or engineering services tender (CPV 71) naming the same school and the same kind of project within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** National Planning Application Database (Ireland, open ArcGIS feature service of the planning registers of all 31 councils), applications on school sites received 2019 to 2026

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.55, interval 0.27 to 1.10, a lift of 1.5 is ruled out; almost never followed by a tender: 2.2% of 509, interval tops out at 3.8%

| | |
|---|---|
| Signals | 1179 in the file, 509 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 2.2%: 11 of 509 (95% interval 1.2% to 3.8%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.7% (organisation level; after the signal: 2.5%; n=436) |
| Baseline 2: matched organisations without the signal | 0% (5 control organisations) |
| Same organisations, same length of time just before the signal | 2.1% |
| Lift over random days | 0.55 (95% interval 0.27 to 1.10) |
| Lift over matched organisations | 23.00 (95% interval 1.36 to 389.28) |
| Lead time (signal to tender) | median 342.0 days; middle half 191.5 to 508.0; 100% at least 30 days ahead (n=11) |
| Real tenders in scope | 649; caught 39 (6.0%); missed 610 |
| Of those in Viran's dataset | 1 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 678 | 1.0% (7) | 3.7% (24 of 649) | 0.57 |
| balanced | 730 | 509 | 2.2% (11) | 6.0% (39 of 649) | 0.55 |
| wide | 1095 | 384 | 5.0% (19) | 8.2% (53 of 649) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 509 scoreable signals (need 30)
- FAIL **hit rate**: 2.2%, 95% interval 1.2% to 3.8% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.55 (95% interval 0.27 to 1.10) over a baseline of 4.7%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 23.00 (95% interval 1.36 to 389.28) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 1179 of 1179 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 342.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-09-27: before 2.5% (9 of 356), after 1.3% (2 of 153)

## Leakage
- Signals with any linked tender: 34. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 1179. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-09-27: before 2.5% (9 of 356), after 1.3% (2 of 153). Does not hold.

## Organisations
- 200 organisations in the signals, 200 found as buyers in the corpus (200 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-06-15: Department of Education, PERMISSION at Block Road , Beladd , Portlaoise: a) construct a single-storey Special School (2495 m2) including 8 no. general classrooms, a GP Hall, specialist educational spaces, administration areas, circulation areas, and other ancillary accommodation. b) provide new vehicular / pedestrian site e (LAOISCOUNT-21395). [source](http://www.eplanning.ie/LaoisCC/AppFileRefDetails/21395/0)  
  **Predicted** If a planning application for a named Irish school describes a building project, expect an architectural or engineering services tender (CPV 71) naming the same school and the same kind of project within 730 days. Window closes 2023-06-15.  
  **Happened** 2022-05-23, 342 days later: St. Francis School (Portlaoise), Architectural  Services for Additional Accommodation at St Francis Special School, Borris Road, Portlaoise, Co. Laois. [ted:274540-2022](https://ted.europa.eu/en/notice/-/detail/274540-2022)
- **Saw** 2021-08-19: Department of Education, Permission at Abacus Kilbarrack C/O Scoil Eoin, Greendale Road, Kilbarrack, Dublin 5: Planning permission for the construction of an approx. 209 sqm single-storey standalone prefabricated permanent building, comprising of 3 no. classroom bases, multipurpose room, office, WC assisted-user shower area (DUBLINCITY-3272-21). [source](https://services.arcgis.com/NzlPQPKn5QF9v2US/arcgis/rest/services/IrishPlanningApplications/FeatureServer/0/query?where=PlanningAuthority%3D%27Dublin+City+Council%27+AND+ApplicationNumber%3D%273272%2F21%27&outFields=PlanningAuthority%2CApplicationNumber%2CDevelopmentDescription%2CDevelopmentAddress%2CApplicationType%2CDecision%2CReceivedDate%2CDecisionDate%2CGrantDate%2CLinkAppDetails&f=pjson)  
  **Predicted** If a planning application for a named Irish school describes a building project, expect an architectural or engineering services tender (CPV 71) naming the same school and the same kind of project within 730 days. Window closes 2023-08-19.  
  **Happened** 2022-02-22, 187 days later: Scoil Eoin Baiste (Carrigart NS), Quantity Surveying Services for Additional Accommodation at Scoil Eoin Baiste, Carrigart NS, Umlagh, Carrigart, Co. Donegal, Ireland. [ted:95934-2022](https://ted.europa.eu/en/notice/-/detail/95934-2022)
- **Saw** 2023-07-26: Department of Education, PERMISSION at Presentation Secondary School , Joe Murphy Road , Ballyphehane: Permission is sought for material change of use of part of the existing ground floor from classrooms to a childcare facility to provide 56 no. creche and ECCE preschool spaces, with opening hours between 8am and 6 pm. (CORKCITYCO-2342151). [source](http://planning.corkcity.ie/AppFileRefDetails/2342151/0)  
  **Predicted** If a planning application for a named Irish school describes a building project, expect an architectural or engineering services tender (CPV 71) naming the same school and the same kind of project within 730 days. Window closes 2025-07-25.  
  **Happened** 2025-02-25, 580 days later: Presentation Secondary School (Ballyphehane), 2025 Architectural Consultancy Services for Presentation Secondary School, Joe Murphy Road, Ballyphehane, Cork, Roll Number 62693K. [ted:125105-2025](https://ted.europa.eu/en/notice/-/detail/125105-2025)
- **Saw** 2023-08-25: Department of Education, PERMISSION at Banogue National School , Banogue , Co. Limerick: the (i) erection of modular primary classroom unit, (ii) erection of modular SEN unit, (iii) erection of new covered walkway, (iv) provide soft play area (v) modification of existing sensory footpath (vi) connection to existing services (LIMERICKCO-2360571). [source](https://eplanning.ie/LimerickCCC/AppFileRefDetails/2360571/0)  
  **Predicted** If a planning application for a named Irish school describes a building project, expect an architectural or engineering services tender (CPV 71) naming the same school and the same kind of project within 730 days. Window closes 2025-08-24.  
  **Happened** 2024-12-18, 481 days later: banogue nS, Banogue NS Special Needs Classroom. [ted:775396-2024](https://ted.europa.eu/en/notice/-/detail/775396-2024)
- **Saw** 2023-10-23: Department of Education, PERMISSION at Rice College , New Road , Ennis Co. Clare: for 1. Demolition of existing buildings 2. Construction of a two storey/part three-storey extension to existing buildings comprising classroom accommodation & new PE hall 3. Proposed hurling wall & 4. Proposed new vehicular entrance, cycle & c (CLARECOUNT-2360415). [source](http://www.eplanning.ie/ClareCC/AppFileRefDetails/2360415/0)  
  **Predicted** If a planning application for a named Irish school describes a building project, expect an architectural or engineering services tender (CPV 71) naming the same school and the same kind of project within 730 days. Window closes 2025-10-22.  
  **Happened** 2024-03-22, 151 days later: St Josephs CBS Secondary School (Fairview), 2024 St. Joseph’s CBS Fairview Architectural Services for Additional Accommodation at St. Joseph’s CBS Secondary School, Merville Avenue, Fairview, Dublin 3. [ted:173319-2024](https://ted.europa.eu/en/notice/-/detail/173319-2024)

Signals with no tender (false alarms): 2021-04-21 Department of Education (LONGFORDCO-2193); 2022-05-03 Department of Education (CORKCOUNTY-22-4866); 2023-07-03 Department of Education (TIPPERARYC-2360430).
Tenders with no signal (misses): [ted:827666-2026](https://ted.europa.eu/en/notice/-/detail/827666-2026) 2026-11-27; [ted:821258-2026](https://ted.europa.eu/en/notice/-/detail/821258-2026) 2026-11-26; [ted:822571-2026](https://ted.europa.eu/en/notice/-/detail/822571-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

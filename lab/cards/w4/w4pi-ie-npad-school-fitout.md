# DEAD: Ireland: planning application on a school site, then a furniture or equipment tender naming the school

**Idea.** Fit-out test: after the building application, does a furniture, IT or equipment tender name the same school?
**Rule.** If a planning application is received for a named Irish school site, expect a furniture, office-machine, IT, sports or laboratory equipment tender (CPV 39, 30, 32, 37, 38) naming that school within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** National Planning Application Database (Ireland, open ArcGIS feature service of the planning registers of all 31 councils), applications on school sites received 2019 to 2026

**Verdict: DEAD.** almost never followed by a tender: 1.5% of 615, interval tops out at 2.8%

| | |
|---|---|
| Signals | 1434 in the file, 615 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 1.5%: 9 of 615 (95% interval 0.8% to 2.8%) |
| Baseline 1: same organisations, random days away from the signal's own window | 1.1% (organisation level; after the signal: 1.6%; n=515) |
| Baseline 2: matched organisations without the signal | 0% (5 control organisations) |
| Same organisations, same length of time just before the signal | 0.7% |
| Lift over random days | 1.44 (95% interval 0.51 to 4.09) |
| Lift over matched organisations | 19.00 (95% interval 1.11 to 325.74) |
| Lead time (signal to tender) | median 430.0 days; middle half 314.0 to 500.0; 100% at least 30 days ahead (n=9) |
| Real tenders in scope | 725; caught 17 (2.3%); missed 708 |
| Of those in Viran's dataset | 41 in scope, 3 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 810 | 0.9% (7) | 1.7% (12 of 725) | 1.12 |
| balanced | 730 | 615 | 1.5% (9) | 2.3% (17 of 725) | 1.44 |
| wide | 1095 | 470 | 1.9% (9) | 4.5% (33 of 725) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 615 scoreable signals (need 30)
- FAIL **hit rate**: 1.5%, 95% interval 0.8% to 2.8% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.44 (95% interval 0.51 to 4.09) over a baseline of 1.1%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 19.00 (95% interval 1.11 to 325.74) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 1434 of 1434 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 430.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-09-20: before 0.9% (4 of 431), after 2.7% (5 of 184)

## Leakage
- Signals with any linked tender: 30. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 1434. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-09-20: before 0.9% (4 of 431), after 2.7% (5 of 184). Holds.

## Organisations
- 230 organisations in the signals, 230 found as buyers in the corpus (230 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-02-22: Department of Education, PERMISSION at Newtown School grounds at the corner of , Wilkin Street and Passage Road , Waterford: demolition of a portion of the existing 20th Century rubble stone boundary wall of approximately 30 metres long and c.2.5m high at the junction of Wilkin Street and Passage Road. Reconstruction of the (WATERFORDC-2279). [source](http://www.eplanning.ie/WaterfordCCC/AppFileRefDetails/2279/0)  
  **Predicted** If a planning application is received for a named Irish school site, expect a furniture, office-machine, IT, sports or laboratory equipment tender (CPV 39, 30, 32, 37, 38) naming that school within 730 days. Window closes 2024-02-22.  
  **Happened** 2023-07-07, 500 days later: Newtown School, Newtown School - Main Boiler House Upgrade. [ted:411997-2023](https://ted.europa.eu/en/notice/-/detail/411997-2023)
- **Saw** 2022-05-03: Department of Education, PERMISSION at Newtown School Grounds , Corner of Wilkin Street , and Passage Road: for demolition of a portion of the existing 20th Century rubble stone boundary wall of approximately 30 metres long and c. 2.5m high. Reconstruction of the boundary wall in rubble stone to new alignment to enclose a p (WATERFORDC-22326). [source](http://www.eplanning.ie/WaterfordCCC/AppFileRefDetails/22326/0)  
  **Predicted** If a planning application is received for a named Irish school site, expect a furniture, office-machine, IT, sports or laboratory equipment tender (CPV 39, 30, 32, 37, 38) naming that school within 730 days. Window closes 2024-05-02.  
  **Happened** 2023-07-07, 430 days later: Newtown School, Newtown School - Main Boiler House Upgrade. [ted:411997-2023](https://ted.europa.eu/en/notice/-/detail/411997-2023)
- **Saw** 2024-01-04: Department of Education, PERMISSION at St Ailbe’s Secondary School , Rosanna Road , Tipperary Town Co. Tipperary: a single storey extension to the rear of the existing school, comprising 5 classrooms, a music room, a base area and expanded construction technology facilities, as well as a single-storey extension to the west  (TIPPERARYC-2361025). [source](http://www.eplanning.ie/TipperaryCC/AppFileRefDetails/2361025/0)  
  **Predicted** If a planning application is received for a named Irish school site, expect a furniture, office-machine, IT, sports or laboratory equipment tender (CPV 39, 30, 32, 37, 38) naming that school within 730 days. Window closes 2026-01-03.  
  **Happened** 2024-04-11, 98 days later: Tipperary Education and Training Board_1284, Canteen Catering Service for St. Ailbe's School, Tipperary ETB. [ted:213223-2024](https://ted.europa.eu/en/notice/-/detail/213223-2024)
- **Saw** 2024-08-15: Department of Education, PERMISSION at Bailieborough Community School , Virginia Rd Tanderagee , Bailieborough Co. Cavan: for (i) The construction of a new three-storey extension consisting of 10 no. general classrooms, specialist classrooms, and general offices (Total Area = 2767m²). Refurbishment works, and (ii) extension (CAVANCOUNT-2460349). [source](http://www.eplanning.ie/CavanCC/AppFileRefDetails/2460349/0)  
  **Predicted** If a planning application is received for a named Irish school site, expect a furniture, office-machine, IT, sports or laboratory equipment tender (CPV 39, 30, 32, 37, 38) naming that school within 730 days. Window closes 2026-08-15.  
  **Happened** 2025-06-25, 314 days later: Bailieborough Community School, Call for Tenders dated 24 June 2025 for the supply, delivery, installation and maintenance of tools and equipment for T4 subjects for Bailieborough Community School 91351S. [ted:409523-2025](https://ted.europa.eu/en/notice/-/detail/409523-2025)
- **Saw** 2024-08-28: Department of Education, PERMISSION at Colaiste Choilm , Poulavone , Ballincollig: Permission is sought for development at the existing secondary school to include: removal of existing temporary accommodation, partial demolitions and alterations to the existing building, extensions ranging from part four-storey, three-store (CORKCITYCO-2443185). [source](http://planning.corkcity.ie/AppFileRefDetails/2443185/0)  
  **Predicted** If a planning application is received for a named Irish school site, expect a furniture, office-machine, IT, sports or laboratory equipment tender (CPV 39, 30, 32, 37, 38) naming that school within 730 days. Window closes 2026-08-28.  
  **Happened** 2026-07-16, 687 days later: Coláiste Choilm, Call for Tenders for the supply, delivery, installation and maintenance of tools and equipment for T4 subjects to Coláiste Choilm Tullamore 65610S. [ted:493030-2026](https://ted.europa.eu/en/notice/-/detail/493030-2026) (in Viran's dataset)

Signals with no tender (false alarms): 2021-04-21 Department of Education (LONGFORDCO-2193); 2024-02-23 Department of Education (DUBLINCITY-3171-24); 2021-04-08 Department of Education (LIMERICKCO-21365).
Tenders with no signal (misses): [ted:824352-2026](https://ted.europa.eu/en/notice/-/detail/824352-2026) 2026-11-26; [ted:818131-2026](https://ted.europa.eu/en/notice/-/detail/818131-2026) 2026-11-25; [ted:814354-2026](https://ted.europa.eu/en/notice/-/detail/814354-2026) 2026-11-24.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

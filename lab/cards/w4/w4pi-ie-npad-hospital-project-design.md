# DEAD: Ireland: planning application for a named hospital department, then the design services tender

**Idea.** Control: design teams are bought before the planning application, so this should not lead.
**Rule.** If a planning application for a named Irish public hospital describes a clinical department, expect an architectural or engineering services tender (CPV 71) naming the same hospital and the same department within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** National Planning Application Database (Ireland, open ArcGIS feature service of the planning registers of all 31 councils), applications on public hospital sites received 2019 to 2026

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.51, interval 0.19 to 1.38, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 204 in the file, 112 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 6.2%: 7 of 112 (95% interval 3.1% to 12%) |
| Baseline 1: same organisations, random days away from the signal's own window | 9.9% (organisation level; after the signal: 4.8%; n=104) |
| Baseline 2: matched organisations without the signal | 0% (5 control organisations) |
| Same organisations, same length of time just before the signal | 14% |
| Lift over random days | 0.51 (95% interval 0.19 to 1.38) |
| Lift over matched organisations | 15.00 (95% interval 0.87 to 259.54) |
| Lead time (signal to tender) | median 360.0 days; middle half 35.5 to 456.5; 71% at least 30 days ahead (n=7) |
| Real tenders in scope | 376; caught 7 (1.9%); missed 369 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 137 | 2.9% (4) | 1.1% (4 of 376) | 0.54 |
| balanced | 730 | 112 | 6.2% (7) | 1.9% (7 of 376) | 0.51 |
| wide | 1095 | 67 | 12% (8) | 4.8% (18 of 376) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 112 scoreable signals (need 30)
- FAIL **hit rate**: 6.2%, 95% interval 3.1% to 12% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.51 (95% interval 0.19 to 1.38) over a baseline of 9.9%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 15.00 (95% interval 0.87 to 259.54) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 204 of 204 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 360.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-04-23: before 9.0% (7 of 78), after 0% (0 of 34)

## Leakage
- Signals with any linked tender: 15. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 204. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-04-23: before 9.0% (7 of 78), after 0% (0 of 34). Does not hold.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-12-31: Health Service Executive, PERMISSION at Cork University Hospital , Bishopstown Road , Wilton: Permission for development at Cork university Hospital, Bishopstown Road, Wilton, Cork. The development consists of: A 5 no. storey extension to the existing paediatric unit at Cork University Hospital. The proposed development will (CORKCITYCO-2140747). [source](http://planning.corkcity.ie/AppFileRefDetails/2140747/0)  
  **Predicted** If a planning application for a named Irish public hospital describes a clinical department, expect an architectural or engineering services tender (CPV 71) naming the same hospital and the same department within 730 days. Window closes 2023-12-31.  
  **Happened** 2023-06-22, 538 days later: Health Service Executive HSE, Project Controls Team for Rapid Build Surgical Hubs located at Cork, Limerick, Galway and Waterford. [ted:372813-2023](https://ted.europa.eu/en/notice/-/detail/372813-2023)
- **Saw** 2022-06-23: Health Service Executive, Permission at Beaumont Hospital, Beaumont Road, Dublin 9: Development will comprise the following: provision of a new single storey modular building to accommodate the Hospital Medical Records Department (gross floor area: 339 sq.m) and the provision of stair and ramp access with canopy overhead. Pr (DUBLINCITY-4183-22). [source](https://services.arcgis.com/NzlPQPKn5QF9v2US/arcgis/rest/services/IrishPlanningApplications/FeatureServer/0/query?where=PlanningAuthority%3D%27Dublin+City+Council%27+AND+ApplicationNumber%3D%274183%2F22%27&outFields=PlanningAuthority%2CApplicationNumber%2CDevelopmentDescription%2CDevelopmentAddress%2CApplicationType%2CDecision%2CReceivedDate%2CDecisionDate%2CGrantDate%2CLinkAppDetails&f=pjson)  
  **Predicted** If a planning application for a named Irish public hospital describes a clinical department, expect an architectural or engineering services tender (CPV 71) naming the same hospital and the same department within 730 days. Window closes 2024-06-22.  
  **Happened** 2023-07-03, 375 days later: Beaumont Hospital, Multi-Disciplinary Design Team Services re: the Construction of a Multistorey Car Park on Beaumont Hospital's Campus. [ted:397442-2023](https://ted.europa.eu/en/notice/-/detail/397442-2023)
- **Saw** 2022-07-08: Health Service Executive, Permission at Beaumont Hospital, Beaumont Road, Dublin 9: The development will comprise the following : provision of a new single storey modular building to accommodate the hospital medical records department (gross floor area: 339 sqm) and the provision of stair and ramp access with canopy overhead (DUBLINCITY-4305-22). [source](https://services.arcgis.com/NzlPQPKn5QF9v2US/arcgis/rest/services/IrishPlanningApplications/FeatureServer/0/query?where=PlanningAuthority%3D%27Dublin+City+Council%27+AND+ApplicationNumber%3D%274305%2F22%27&outFields=PlanningAuthority%2CApplicationNumber%2CDevelopmentDescription%2CDevelopmentAddress%2CApplicationType%2CDecision%2CReceivedDate%2CDecisionDate%2CGrantDate%2CLinkAppDetails&f=pjson)  
  **Predicted** If a planning application for a named Irish public hospital describes a clinical department, expect an architectural or engineering services tender (CPV 71) naming the same hospital and the same department within 730 days. Window closes 2024-07-07.  
  **Happened** 2023-07-03, 360 days later: Beaumont Hospital, Multi-Disciplinary Design Team Services re: the Construction of a Multistorey Car Park on Beaumont Hospital's Campus. [ted:397442-2023](https://ted.europa.eu/en/notice/-/detail/397442-2023)
- **Saw** 2023-03-13: Health Service Executive, Permission at Beaumont Hospital, Beaumont Road, Dublin 9: Permission for development at the site at Beaumont Hospital for the development of a new ground floor single storey hybrid theatre to the internal courtyard in conjunction with refurbishment to the existing theatre and supplies department to  (DUBLINCITY-3281-23). [source](https://services.arcgis.com/NzlPQPKn5QF9v2US/arcgis/rest/services/IrishPlanningApplications/FeatureServer/0/query?where=PlanningAuthority%3D%27Dublin+City+Council%27+AND+ApplicationNumber%3D%273281%2F23%27&outFields=PlanningAuthority%2CApplicationNumber%2CDevelopmentDescription%2CDevelopmentAddress%2CApplicationType%2CDecision%2CReceivedDate%2CDecisionDate%2CGrantDate%2CLinkAppDetails&f=pjson)  
  **Predicted** If a planning application for a named Irish public hospital describes a clinical department, expect an architectural or engineering services tender (CPV 71) naming the same hospital and the same department within 730 days. Window closes 2025-03-12.  
  **Happened** 2023-04-05, 23 days later: Beaumont Hospital, Multi-Disciplinary Design Team Services re: the Construction of a Diagnostic Centre and Operating Theatre at St. Joseph's Hospital, Raheny. [ted:203867-2023](https://ted.europa.eu/en/notice/-/detail/203867-2023)
- **Saw** 2024-03-22: Health Service Executive, Permission at Beaumont Hospital, Beaumont Road, Dublin 9: The development will comprise of a single-storey temporary modular unit for Emergency Department patient use (c. 104 sq. metres) at lower ground floor level at internal courtyard no.2, to the East of the existing emergency department. The pro (DUBLINCITY-3340-24). [source](https://services.arcgis.com/NzlPQPKn5QF9v2US/arcgis/rest/services/IrishPlanningApplications/FeatureServer/0/query?where=PlanningAuthority%3D%27Dublin+City+Council%27+AND+ApplicationNumber%3D%273340%2F24%27&outFields=PlanningAuthority%2CApplicationNumber%2CDevelopmentDescription%2CDevelopmentAddress%2CApplicationType%2CDecision%2CReceivedDate%2CDecisionDate%2CGrantDate%2CLinkAppDetails&f=pjson)  
  **Predicted** If a planning application for a named Irish public hospital describes a clinical department, expect an architectural or engineering services tender (CPV 71) naming the same hospital and the same department within 730 days. Window closes 2026-03-22.  
  **Happened** 2024-04-04, 13 days later: Beaumont Hospital_403, Design and Build Contract for Construction of CT Room in Emergency Department. [ted:199014-2024](https://ted.europa.eu/en/notice/-/detail/199014-2024)

Signals with no tender (false alarms): 2024-09-05 Health Service Executive (FINGALCOUN-FW24A-0344); 2021-05-24 Health Service Executive (DUBLINCITY-2743-21); 2023-08-01 Health Service Executive (LIMERICKCO-2360506).
Tenders with no signal (misses): [ted:782696-2026](https://ted.europa.eu/en/notice/-/detail/782696-2026) 2026-11-10; [ted:738167-2026](https://ted.europa.eu/en/notice/-/detail/738167-2026) 2026-10-26; [ted:715155-2026](https://ted.europa.eu/en/notice/-/detail/715155-2026) 2026-10-16.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

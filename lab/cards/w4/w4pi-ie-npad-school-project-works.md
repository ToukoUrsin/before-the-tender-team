# PARTIAL: Ireland: planning application for a named school building project, then the works tender for it

**Idea.** The application describes what is to be built (extension, classrooms, special-needs unit, new school building, sports hall, modular building, pitch, roof or windows); the works tender names the same school and the same kind of project.
**Rule.** If a planning application for a named Irish school describes a building project, expect a works tender (CPV 45) naming the same school and the same kind of project (within 300 characters of the school name) within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** National Planning Application Database (Ireland, open ArcGIS feature service of the planning registers of all 31 councils), applications on school sites received 2019 to 2026

**Verdict: PARTIAL.** fails: hit rate (7.3%, 95% interval 5.3% to 9.9% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.08 (95% interval 0.67 to 1.76) over a baseline of 6.7%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 1179 in the file, 509 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 7.3%: 37 of 509 (95% interval 5.3% to 9.9%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.7% (organisation level; after the signal: 7.2%; n=429) |
| Baseline 2: matched organisations without the signal | 0% (5 control organisations) |
| Same organisations, same length of time just before the signal | 1.3% |
| Lift over random days | 1.08 (95% interval 0.67 to 1.76) |
| Lift over matched organisations | 75.00 (95% interval 4.62 to 1218.12) |
| Lead time (signal to tender) | median 354.0 days; middle half 249.0 to 510.0; 100% at least 30 days ahead (n=37) |
| Real tenders in scope | 752; caught 82 (11%); missed 670 |
| Of those in Viran's dataset | 10 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 678 | 4.0% (27) | 6.7% (50 of 752) | 1.16 |
| balanced | 730 | 509 | 7.3% (37) | 11% (82 of 752) | 1.08 |
| wide | 1095 | 384 | 12% (46) | 15% (113 of 752) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 509 scoreable signals (need 30)
- FAIL **hit rate**: 7.3%, 95% interval 5.3% to 9.9% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.08 (95% interval 0.67 to 1.76) over a baseline of 6.7%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 75.00 (95% interval 4.62 to 1218.12) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 1179 of 1179 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 354.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-09-27: before 5.9% (21 of 356), after 10% (16 of 153)

## Leakage
- Signals with any linked tender: 111. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 1179. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-09-27: before 5.9% (21 of 356), after 10% (16 of 153). Holds.

## Organisations
- 200 organisations in the signals, 200 found as buyers in the corpus (200 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-12-29: Department of Education, Permission at Rosary College, Armagh Road, Crumlin, Dublin 12: Planning permission for the construction of an approx. 245 sqm single-storey extension comprising a new construction studies & prep room, a new project store & covered external area, connected to the existing school via a new glazed link (DUBLINCITY-4086-21). [source](https://services.arcgis.com/NzlPQPKn5QF9v2US/arcgis/rest/services/IrishPlanningApplications/FeatureServer/0/query?where=PlanningAuthority%3D%27Dublin+City+Council%27+AND+ApplicationNumber%3D%274086%2F21%27&outFields=PlanningAuthority%2CApplicationNumber%2CDevelopmentDescription%2CDevelopmentAddress%2CApplicationType%2CDecision%2CReceivedDate%2CDecisionDate%2CGrantDate%2CLinkAppDetails&f=pjson)  
  **Predicted** If a planning application for a named Irish school describes a building project, expect a works tender (CPV 45) naming the same school and the same kind of project (within 300 characters of the school name) within 730 days. Window closes 2023-12-29.  
  **Happened** 2023-08-28, 607 days later: Rosary College Crumlin, Additional Accommodation Project at Rosary College, Crumlin. [ted:518940-2023](https://ted.europa.eu/en/notice/-/detail/518940-2023)
- **Saw** 2022-11-18: Department of Education, PERMISSION at Sexton Street , Limerick: the redevelopment of the existing school and its grounds at Sexton Street, Limerick (Eircode V94 NF25). It is noted that the development is proposed to be undertaken within the demesne of protected structure (Main School Building: RPS City No: 3357 / NIAH 2151 (LIMERICKCO-221186). [source](https://eplanning.ie/LimerickCCC/AppFileRefDetails/221186/0)  
  **Predicted** If a planning application for a named Irish school describes a building project, expect a works tender (CPV 45) naming the same school and the same kind of project (within 300 characters of the school name) within 730 days. Window closes 2024-11-17.  
  **Happened** 2023-07-25, 249 days later: Clooneyquinn NS, Clooneyquinn National School, Killinamor, Elphin, Co Roscommon – RN:18027T - LPHW Space Heating Upgrade Works. [ted:450173-2023](https://ted.europa.eu/en/notice/-/detail/450173-2023)
- **Saw** 2023-04-10: Department of Education, PERMISSION at Scoil Mhuire National School , Bornacoola , Carrick on Shannon: single storey extension to east of school building as new Special Education Needs Unit (SEN) WITH 2 No. Main stream classrooms & 2 No. SET Room and ancillary services: new layout to east end and external central soft play  (LEITRIMCOU-2338). [source](http://www.eplanning.ie/LeitrimCC/AppFileRefDetails/2338/0)  
  **Predicted** If a planning application for a named Irish school describes a building project, expect a works tender (CPV 45) naming the same school and the same kind of project (within 300 characters of the school name) within 730 days. Window closes 2025-04-09.  
  **Happened** 2024-03-29, 354 days later: Scoil Mhuire National School Bornacoola, Scoil Mhuire National School Bornacoola Co. Leitrim. [ted:189042-2024](https://ted.europa.eu/en/notice/-/detail/189042-2024)
- **Saw** 2023-06-14: Department of Education, PERMISSION at Coláiste Bhríde , Carnew , County Wicklow: the proposed development will consist of: demolition of the existing one to two storey school building (c. 4,961sq.m) and removal of temporary classroom accommodation (c. 1,081sq.m) and ball courts; refurbishment of the existing 1930’s school  (WICKLOWCOU-2360079). [source](http://www.eplanning.ie/WicklowCC/AppFileRefDetails/2360079/0)  
  **Predicted** If a planning application for a named Irish school describes a building project, expect a works tender (CPV 45) naming the same school and the same kind of project (within 300 characters of the school name) within 730 days. Window closes 2025-06-13.  
  **Happened** 2024-11-05, 510 days later: Kildare and Wicklow Education and Training Board, Colaiste Bhride Emergency Works for Prefab Roof Repair. [ted:671491-2024](https://ted.europa.eu/en/notice/-/detail/671491-2024)
- **Saw** 2024-11-18: Department of Education, PERMISSION at Youghalarra National School , Newtown , Nenagh: 1) Increasing the car park area, 2) The removal of an existing prefab and oil tank, 3) Resurfacing the existing tarmac area, 3) construction of a new ball court. (TIPPERARYC-2460938). [source](http://www.eplanning.ie/TipperaryCC/AppFileRefDetails/2460938/0)  
  **Predicted** If a planning application for a named Irish school describes a building project, expect a works tender (CPV 45) naming the same school and the same kind of project (within 300 characters of the school name) within 730 days. Window closes 2026-11-18.  
  **Happened** 2025-04-11, 144 days later: Youghalarra National School, Youghalarra N.S. Playground Works. [ted:237450-2025](https://ted.europa.eu/en/notice/-/detail/237450-2025)

Signals with no tender (false alarms): 2021-04-21 Department of Education (LONGFORDCO-2193); 2021-05-21 Department of Education (CORKCOUNTY-21-5249); 2021-08-12 Department of Education (TIPPERARYC-211120).
Tenders with no signal (misses): [ted:825511-2026](https://ted.europa.eu/en/notice/-/detail/825511-2026) 2026-11-27; [ted:822571-2026](https://ted.europa.eu/en/notice/-/detail/822571-2026) 2026-11-26; [ted:799729-2026](https://ted.europa.eu/en/notice/-/detail/799729-2026) 2026-11-17.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

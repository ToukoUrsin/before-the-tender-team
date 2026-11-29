# PARTIAL: Ireland: planning application for a named clinical department of a hospital, then the works tender for it

**Idea.** Tighter setting of the project rule: only clinical department words count (emergency department, ward block, theatre, radiology, endoscopy, intensive care and so on), not car parks, energy centres, kitchens or modular buildings.
**Rule.** If a planning application for a named Irish public hospital describes a clinical department, expect a works tender (CPV 45) naming the same hospital and the same department within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** National Planning Application Database (Ireland, open ArcGIS feature service of the planning registers of all 31 councils), applications on public hospital sites received 2019 to 2026

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.55 (95% interval 0.75 to 3.22) over a baseline of 17%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 120 in the file, 61 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 30%: 18 of 61 (95% interval 20% to 42%) |
| Baseline 1: same organisations, random days away from the signal's own window | 17% (organisation level; after the signal: 27%; n=52) |
| Baseline 2: matched organisations without the signal | 0% (5 control organisations) |
| Same organisations, same length of time just before the signal | 29% |
| Lift over random days | 1.55 (95% interval 0.75 to 3.22) |
| Lift over matched organisations | 37.00 (95% interval 2.28 to 600.55) |
| Lead time (signal to tender) | median 261.0 days; middle half 224.5 to 455.5; 94% at least 30 days ahead (n=18) |
| Real tenders in scope | 374; caught 28 (7.5%); missed 346 |
| Of those in Viran's dataset | 4 in scope, 2 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 80 | 20% (16) | 4.8% (18 of 374) | 1.76 |
| balanced | 730 | 61 | 30% (18) | 7.5% (28 of 374) | 1.55 |
| wide | 1095 | 41 | 32% (13) | 9.9% (37 of 374) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 61 scoreable signals (need 30)
- PASS **hit rate**: 30%, 95% interval 20% to 42% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.55 (95% interval 0.75 to 3.22) over a baseline of 17%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 37.00 (95% interval 2.28 to 600.55) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 120 of 120 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 261.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-01-01: before 23% (10 of 43), after 44% (8 of 18)

## Leakage
- Signals with any linked tender: 37. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 120. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-01-01: before 23% (10 of 43), after 44% (8 of 18). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-12-31: Health Service Executive, PERMISSION at Cork University Hospital , Bishopstown Road , Wilton: Permission for development at Cork university Hospital, Bishopstown Road, Wilton, Cork. The development consists of: A 5 no. storey extension to the existing paediatric unit at Cork University Hospital. The proposed development will (CORKCITYCO-2140747). [source](http://planning.corkcity.ie/AppFileRefDetails/2140747/0)  
  **Predicted** If a planning application for a named Irish public hospital describes a clinical department, expect a works tender (CPV 45) naming the same hospital and the same department within 730 days. Window closes 2023-12-31.  
  **Happened** 2022-09-14, 257 days later: Health Service Executive (HSE), TURNKEY DESIGN AND BUILD OPTION(S) FOR THEATRES AND DAY RECOVERY UNIT AT CORK UNIVERSITY HOSPITAL. [ted:500373-2022](https://ted.europa.eu/en/notice/-/detail/500373-2022)
- **Saw** 2023-02-16: Health Service Executive, Permission at Beaumont Hospital, Beamont Road, Dublin 9: The development of a new ground floor single storey hybrid theatre to the internal courtyard in conjunction with refurbishment to the existing theatre and supplies department to include for theatre suite, anaesthetic room, scrub, dirty utility (DUBLINCITY-3162-23). [source](https://services.arcgis.com/NzlPQPKn5QF9v2US/arcgis/rest/services/IrishPlanningApplications/FeatureServer/0/query?where=PlanningAuthority%3D%27Dublin+City+Council%27+AND+ApplicationNumber%3D%273162%2F23%27&outFields=PlanningAuthority%2CApplicationNumber%2CDevelopmentDescription%2CDevelopmentAddress%2CApplicationType%2CDecision%2CReceivedDate%2CDecisionDate%2CGrantDate%2CLinkAppDetails&f=pjson)  
  **Predicted** If a planning application for a named Irish public hospital describes a clinical department, expect a works tender (CPV 45) naming the same hospital and the same department within 730 days. Window closes 2025-02-15.  
  **Happened** 2024-04-18, 427 days later: Beaumont Hospital_403, THE PROVISION AND INSTALLATION OF SPECIALIST FLOORING (INCLUDING REPAIRS AS REQUIRED) AND INTERNAL WALL CLADDING. [ted:230662-2024](https://ted.europa.eu/en/notice/-/detail/230662-2024)
- **Saw** 2023-05-26: Health Service Executive, Permission at The Earl Building, Earl Street North and Earl Place, Dublin 1: Change of use of The Earl Building, Earl Street North and Earl Place, Dublin 1 from approved (but not yet occupied) offices to Health Clinic containing Maternal Outpatients Department, Paediatric Outpatients Department medi (DUBLINCITY-3743-23). [source](https://services.arcgis.com/NzlPQPKn5QF9v2US/arcgis/rest/services/IrishPlanningApplications/FeatureServer/0/query?where=PlanningAuthority%3D%27Dublin+City+Council%27+AND+ApplicationNumber%3D%273743%2F23%27&outFields=PlanningAuthority%2CApplicationNumber%2CDevelopmentDescription%2CDevelopmentAddress%2CApplicationType%2CDecision%2CReceivedDate%2CDecisionDate%2CGrantDate%2CLinkAppDetails&f=pjson)  
  **Predicted** If a planning application for a named Irish public hospital describes a clinical department, expect a works tender (CPV 45) naming the same hospital and the same department within 730 days. Window closes 2025-05-25.  
  **Happened** 2023-06-28, 33 days later: Health Service Executive HSE, Earl Building - Rotunda OPD Fit-Out. [ted:385791-2023](https://ted.europa.eu/en/notice/-/detail/385791-2023)
- **Saw** 2024-07-03: Health Service Executive, PERMISSION at Cavan General Hospital 2 R212 , Lisdarn , Co. Cavan: for the development of 7,588sqm accommodation, will comprise the following: 1) New 5 storey extension to accommodate an Emergency Department at Lower Ground Floor, an Endoscopy Unit at Ground Floor, Inpatient Ward Accommodation at Fi (CAVANCOUNT-2460276). [source](http://www.eplanning.ie/CavanCC/AppFileRefDetails/2460276/0)  
  **Predicted** If a planning application for a named Irish public hospital describes a clinical department, expect a works tender (CPV 45) naming the same hospital and the same department within 730 days. Window closes 2026-07-03.  
  **Happened** 2025-02-10, 222 days later: Health Service Executive (HSE), 2025 - EST - CN0001 - 01 - 05 - Extension to Cavan General Hospital. [ted:88251-2025](https://ted.europa.eu/en/notice/-/detail/88251-2025)
- **Saw** 2024-11-14: Health Service Executive, Permission at Beaumont Hospital, Beaumont Road, Dublin 9: The proposed development will consist of: • Provision of two-storey emergency department to provide healthcare facilities comprising treatment areas, visitor areas, offices and staff facilities, stair and 7-storey lift vertical core, and stor (DUBLINCITY-WEB2413-24). [source](https://services.arcgis.com/NzlPQPKn5QF9v2US/arcgis/rest/services/IrishPlanningApplications/FeatureServer/0/query?where=PlanningAuthority%3D%27Dublin+City+Council%27+AND+ApplicationNumber%3D%27WEB2413%2F24%27&outFields=PlanningAuthority%2CApplicationNumber%2CDevelopmentDescription%2CDevelopmentAddress%2CApplicationType%2CDecision%2CReceivedDate%2CDecisionDate%2CGrantDate%2CLinkAppDetails&f=pjson)  
  **Predicted** If a planning application for a named Irish public hospital describes a clinical department, expect a works tender (CPV 45) naming the same hospital and the same department within 730 days. Window closes 2026-11-14.  
  **Happened** 2026-07-20, 613 days later: Beaumont Hospital_403, Works Contract for Proposed Modular Expansions and Internal Refurbishment Works to Emergency Department at Beaumont Hospital. [v:etenders_ie:IE:8671388](https://www.etenders.gov.ie/epps/cft/prepareViewCfTWS.do?resourceId=8671388) (in Viran's dataset)

Signals with no tender (false alarms): 2024-09-05 Health Service Executive (FINGALCOUN-FW24A-0344); 2021-12-02 Health Service Executive (DUBLINCITY-3895-21); 2021-04-05 Health Service Executive (FINGALCOUN-FW21A-0055).
Tenders with no signal (misses): [ted:810006-2026](https://ted.europa.eu/en/notice/-/detail/810006-2026) 2026-11-20; [ted:746792-2026](https://ted.europa.eu/en/notice/-/detail/746792-2026) 2026-10-28; [ted:700349-2026](https://ted.europa.eu/en/notice/-/detail/700349-2026) 2026-10-12.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

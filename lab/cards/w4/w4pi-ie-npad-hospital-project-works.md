# PARTIAL: Ireland: planning application for a named hospital department, then the works tender for it

**Idea.** The application describes the department to be built (emergency department, ward block, theatre, radiology, endoscopy); the works tender names the same hospital and the same department.
**Rule.** If a planning application for a named Irish public hospital describes a clinical department or building type, expect a works tender (CPV 45) naming the same hospital and the same department within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** National Planning Application Database (Ireland, open ArcGIS feature service of the planning registers of all 31 councils), applications on public hospital sites received 2019 to 2026

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.19 (95% interval 0.68 to 2.07) over a baseline of 18%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 204 in the file, 112 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 21%: 24 of 112 (95% interval 15% to 30%) |
| Baseline 1: same organisations, random days away from the signal's own window | 18% (organisation level; after the signal: 22%; n=96) |
| Baseline 2: matched organisations without the signal | 0% (5 control organisations) |
| Same organisations, same length of time just before the signal | 23% |
| Lift over random days | 1.19 (95% interval 0.68 to 2.07) |
| Lift over matched organisations | 49.00 (95% interval 3.02 to 796.04) |
| Lead time (signal to tender) | median 348.0 days; middle half 236.5 to 436.5; 96% at least 30 days ahead (n=24) |
| Real tenders in scope | 374; caught 34 (9.1%); missed 340 |
| Of those in Viran's dataset | 4 in scope, 2 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 137 | 14% (19) | 5.9% (22 of 374) | 1.43 |
| balanced | 730 | 112 | 21% (24) | 9.1% (34 of 374) | 1.19 |
| wide | 1095 | 67 | 25% (17) | 12% (43 of 374) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 112 scoreable signals (need 30)
- PASS **hit rate**: 21%, 95% interval 15% to 30% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.19 (95% interval 0.68 to 2.07) over a baseline of 18%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 49.00 (95% interval 3.02 to 796.04) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 204 of 204 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 348.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-04-23: before 21% (16 of 78), after 24% (8 of 34)

## Leakage
- Signals with any linked tender: 44. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 204. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-04-23: before 21% (16 of 78), after 24% (8 of 34). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-08-12: Health Service Executive, PERMISSION at Bantry General Hospital Carrignagat Bantry Co. Cork: Construction of a single storey Endoscopy Unit and the construction of a single storey extension to the existing hospital to provide 16 no. beds for a Stroke Rehabilitation Unit and all associated site development works including a l (CORKCOUNTY-21-536). [source](https://planning.agileapplications.ie/corkcoco/application-details/?ref=21/536)  
  **Predicted** If a planning application for a named Irish public hospital describes a clinical department or building type, expect a works tender (CPV 45) naming the same hospital and the same department within 730 days. Window closes 2023-08-12.  
  **Happened** 2022-01-11, 152 days later: Health Service Executive (HSE), Co. Cork - Bantry General Hospital, Clinical Capacity Expansion. [ted:13169-2022](https://ted.europa.eu/en/notice/-/detail/13169-2022)
- **Saw** 2023-02-16: Health Service Executive, Permission at Beaumont Hospital, Beamont Road, Dublin 9: The development of a new ground floor single storey hybrid theatre to the internal courtyard in conjunction with refurbishment to the existing theatre and supplies department to include for theatre suite, anaesthetic room, scrub, dirty utility (DUBLINCITY-3162-23). [source](https://services.arcgis.com/NzlPQPKn5QF9v2US/arcgis/rest/services/IrishPlanningApplications/FeatureServer/0/query?where=PlanningAuthority%3D%27Dublin+City+Council%27+AND+ApplicationNumber%3D%273162%2F23%27&outFields=PlanningAuthority%2CApplicationNumber%2CDevelopmentDescription%2CDevelopmentAddress%2CApplicationType%2CDecision%2CReceivedDate%2CDecisionDate%2CGrantDate%2CLinkAppDetails&f=pjson)  
  **Predicted** If a planning application for a named Irish public hospital describes a clinical department or building type, expect a works tender (CPV 45) naming the same hospital and the same department within 730 days. Window closes 2025-02-15.  
  **Happened** 2024-04-18, 427 days later: Beaumont Hospital_403, THE PROVISION AND INSTALLATION OF SPECIALIST FLOORING (INCLUDING REPAIRS AS REQUIRED) AND INTERNAL WALL CLADDING. [ted:230662-2024](https://ted.europa.eu/en/notice/-/detail/230662-2024)
- **Saw** 2023-12-25: Health Service Executive, PERMISSION at Mayo University Hospital , Westport Road Knockaphunta Castlebar , Co. Mayo: The development will consist of a new two storey extension with rooftop plantroom to the existing courtyard forming the expansion of the Emergency Department at Ground Floor and a new Acute Medical Admissions U (MAYOCOUNTY-2360530). [source](http://www.eplanning.ie/MayoCC/AppFileRefDetails/2360530/0)  
  **Predicted** If a planning application for a named Irish public hospital describes a clinical department or building type, expect a works tender (CPV 45) naming the same hospital and the same department within 730 days. Window closes 2025-12-24.  
  **Happened** 2024-08-13, 232 days later: Health Service Executive (HSE), EST Construction - Mayo University Hospital, Emergency Department Extension and Medical Admissions Unit. [ted:488026-2024](https://ted.europa.eu/en/notice/-/detail/488026-2024)
- **Saw** 2024-03-08: Health Service Executive, PERMISSION at Mayo University Hospital , Westport Road Knockaphunta Castlebar , Co. Mayo: The development will consist of the relocation and modification of the existing Temporary Covid Modular Building and all other necessary ancillary site works. Site-wide signage will be erected to provide clear  (MAYOCOUNTY-2460073). [source](http://www.eplanning.ie/MayoCC/AppFileRefDetails/2460073/0)  
  **Predicted** If a planning application for a named Irish public hospital describes a clinical department or building type, expect a works tender (CPV 45) naming the same hospital and the same department within 730 days. Window closes 2026-03-08.  
  **Happened** 2025-02-07, 336 days later: Health Service Executive (HSE), Est Construction Temporary Modular Covid Building - Mayo University Hospital. [ted:84211-2025](https://ted.europa.eu/en/notice/-/detail/84211-2025)
- **Saw** 2024-11-14: Health Service Executive, Permission at Beaumont Hospital, Beaumont Road, Dublin 9: The proposed development will consist of: • Provision of two-storey emergency department to provide healthcare facilities comprising treatment areas, visitor areas, offices and staff facilities, stair and 7-storey lift vertical core, and stor (DUBLINCITY-WEB2413-24). [source](https://services.arcgis.com/NzlPQPKn5QF9v2US/arcgis/rest/services/IrishPlanningApplications/FeatureServer/0/query?where=PlanningAuthority%3D%27Dublin+City+Council%27+AND+ApplicationNumber%3D%27WEB2413%2F24%27&outFields=PlanningAuthority%2CApplicationNumber%2CDevelopmentDescription%2CDevelopmentAddress%2CApplicationType%2CDecision%2CReceivedDate%2CDecisionDate%2CGrantDate%2CLinkAppDetails&f=pjson)  
  **Predicted** If a planning application for a named Irish public hospital describes a clinical department or building type, expect a works tender (CPV 45) naming the same hospital and the same department within 730 days. Window closes 2026-11-14.  
  **Happened** 2026-07-20, 613 days later: Beaumont Hospital_403, Works Contract for Proposed Modular Expansions and Internal Refurbishment Works to Emergency Department at Beaumont Hospital. [v:etenders_ie:IE:8671388](https://www.etenders.gov.ie/epps/cft/prepareViewCfTWS.do?resourceId=8671388) (in Viran's dataset)

Signals with no tender (false alarms): 2024-09-05 Health Service Executive (FINGALCOUN-FW24A-0344); 2024-07-19 Health Service Executive (DUBLINCITY-3967-24); 2023-08-01 Health Service Executive (LIMERICKCO-2360506).
Tenders with no signal (misses): [ted:810006-2026](https://ted.europa.eu/en/notice/-/detail/810006-2026) 2026-11-20; [ted:746792-2026](https://ted.europa.eu/en/notice/-/detail/746792-2026) 2026-10-28; [ted:700349-2026](https://ted.europa.eu/en/notice/-/detail/700349-2026) 2026-10-12.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

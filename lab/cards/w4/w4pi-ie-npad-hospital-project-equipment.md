# PARTIAL: Ireland: planning application for a named hospital department, then the medical equipment tender

**Idea.** Fit-out test: after the building application, does a medical equipment tender name the same hospital and department?
**Rule.** If a planning application for a named Irish public hospital describes a clinical department, expect a medical equipment tender (CPV 33) naming the same hospital and the same department within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** National Planning Application Database (Ireland, open ArcGIS feature service of the planning registers of all 31 councils), applications on public hospital sites received 2019 to 2026

**Verdict: PARTIAL.** fails: hit rate (4.5%, 95% interval 1.9% to 10% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 0.97 (95% interval 0.31 to 3.04) over a baseline of 5.2%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 11.00 (95% interval 0.62 to 196.61) over a baseline of 0%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2024-04-23: before 5.1% (4 of 78), after 2.9% (1 of 34))

| | |
|---|---|
| Signals | 204 in the file, 112 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 4.5%: 5 of 112 (95% interval 1.9% to 10%) |
| Baseline 1: same organisations, random days away from the signal's own window | 5.2% (organisation level; after the signal: 5.0%; n=100) |
| Baseline 2: matched organisations without the signal | 0% (5 control organisations) |
| Same organisations, same length of time just before the signal | 5.8% |
| Lift over random days | 0.97 (95% interval 0.31 to 3.04) |
| Lift over matched organisations | 11.00 (95% interval 0.62 to 196.61) |
| Lead time (signal to tender) | median 188.0 days; middle half 171.0 to 402.0; 80% at least 30 days ahead (n=5) |
| Real tenders in scope | 349; caught 11 (3.1%); missed 338 |
| Of those in Viran's dataset | 25 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 137 | 2.9% (4) | 2.0% (7 of 349) | 0.97 |
| balanced | 730 | 112 | 4.5% (5) | 3.1% (11 of 349) | 0.97 |
| wide | 1095 | 67 | 9.0% (6) | 4.0% (14 of 349) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 112 scoreable signals (need 30)
- FAIL **hit rate**: 4.5%, 95% interval 1.9% to 10% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.97 (95% interval 0.31 to 3.04) over a baseline of 5.2%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 11.00 (95% interval 0.62 to 196.61) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 204 of 204 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 188.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-04-23: before 5.1% (4 of 78), after 2.9% (1 of 34)

## Leakage
- Signals with any linked tender: 14. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 204. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-04-23: before 5.1% (4 of 78), after 2.9% (1 of 34). Does not hold.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-02-16: Health Service Executive, Permission at Beaumont Hospital, Beamont Road, Dublin 9: The development of a new ground floor single storey hybrid theatre to the internal courtyard in conjunction with refurbishment to the existing theatre and supplies department to include for theatre suite, anaesthetic room, scrub, dirty utility (DUBLINCITY-3162-23). [source](https://services.arcgis.com/NzlPQPKn5QF9v2US/arcgis/rest/services/IrishPlanningApplications/FeatureServer/0/query?where=PlanningAuthority%3D%27Dublin+City+Council%27+AND+ApplicationNumber%3D%273162%2F23%27&outFields=PlanningAuthority%2CApplicationNumber%2CDevelopmentDescription%2CDevelopmentAddress%2CApplicationType%2CDecision%2CReceivedDate%2CDecisionDate%2CGrantDate%2CLinkAppDetails&f=pjson)  
  **Predicted** If a planning application for a named Irish public hospital describes a clinical department, expect a medical equipment tender (CPV 33) naming the same hospital and the same department within 730 days. Window closes 2025-02-15.  
  **Happened** 2024-04-18, 427 days later: Beaumont Hospital_403, THE PROVISION AND INSTALLATION OF SPECIALIST FLOORING (INCLUDING REPAIRS AS REQUIRED) AND INTERNAL WALL CLADDING. [ted:230662-2024](https://ted.europa.eu/en/notice/-/detail/230662-2024)
- **Saw** 2023-03-13: Health Service Executive, Permission at Beaumont Hospital, Beaumont Road, Dublin 9: Permission for development at the site at Beaumont Hospital for the development of a new ground floor single storey hybrid theatre to the internal courtyard in conjunction with refurbishment to the existing theatre and supplies department to  (DUBLINCITY-3281-23). [source](https://services.arcgis.com/NzlPQPKn5QF9v2US/arcgis/rest/services/IrishPlanningApplications/FeatureServer/0/query?where=PlanningAuthority%3D%27Dublin+City+Council%27+AND+ApplicationNumber%3D%273281%2F23%27&outFields=PlanningAuthority%2CApplicationNumber%2CDevelopmentDescription%2CDevelopmentAddress%2CApplicationType%2CDecision%2CReceivedDate%2CDecisionDate%2CGrantDate%2CLinkAppDetails&f=pjson)  
  **Predicted** If a planning application for a named Irish public hospital describes a clinical department, expect a medical equipment tender (CPV 33) naming the same hospital and the same department within 730 days. Window closes 2025-03-12.  
  **Happened** 2024-04-18, 402 days later: Beaumont Hospital_403, THE PROVISION AND INSTALLATION OF SPECIALIST FLOORING (INCLUDING REPAIRS AS REQUIRED) AND INTERNAL WALL CLADDING. [ted:230662-2024](https://ted.europa.eu/en/notice/-/detail/230662-2024)
- **Saw** 2023-08-01: Health Service Executive, PERMISSION at University Hospital Limerick , St. Nessan’s Road Dooradoyle , Limerick: development at the University Hospital Limerick, St. Nessan’s Road, Dooradoyle, Limerick, V94F858. The application site is principally bounded by an existing internal access road to the north; by the existing Emerg (LIMERICKCO-2360506). [source](https://eplanning.ie/LimerickCCC/AppFileRefDetails/2360506/0)  
  **Predicted** If a planning application for a named Irish public hospital describes a clinical department, expect a medical equipment tender (CPV 33) naming the same hospital and the same department within 730 days. Window closes 2025-07-31.  
  **Happened** 2024-02-05, 188 days later: Health Service Executive (HSE), Provision for Renal Equipment and Consumables for Saolta Letterkenny UH, Galway UH, Sligo UH, Mayo UH and University Hospital Limerick. [ted:75401-2024](https://ted.europa.eu/en/notice/-/detail/75401-2024)
- **Saw** 2024-03-22: Health Service Executive, Permission at Beaumont Hospital, Beaumont Road, Dublin 9: The development will comprise of a single-storey temporary modular unit for Emergency Department patient use (c. 104 sq. metres) at lower ground floor level at internal courtyard no.2, to the East of the existing emergency department. The pro (DUBLINCITY-3340-24). [source](https://services.arcgis.com/NzlPQPKn5QF9v2US/arcgis/rest/services/IrishPlanningApplications/FeatureServer/0/query?where=PlanningAuthority%3D%27Dublin+City+Council%27+AND+ApplicationNumber%3D%273340%2F24%27&outFields=PlanningAuthority%2CApplicationNumber%2CDevelopmentDescription%2CDevelopmentAddress%2CApplicationType%2CDecision%2CReceivedDate%2CDecisionDate%2CGrantDate%2CLinkAppDetails&f=pjson)  
  **Predicted** If a planning application for a named Irish public hospital describes a clinical department, expect a medical equipment tender (CPV 33) naming the same hospital and the same department within 730 days. Window closes 2026-03-22.  
  **Happened** 2024-09-09, 171 days later: Beaumont Hospital_403, THE PROVISION AND SUPPORT OF A NATIONAL COCHLEAR IMPLANT REGISTRY. [ted:541138-2024](https://ted.europa.eu/en/notice/-/detail/541138-2024)
- **Saw** 2024-08-29: Health Service Executive, Permission at Fourth Avenue, Cookstown Industrial Estate, Adjoining & Bounded by Tallaght University Hospital, Tallaght, Dublin 24, D24 K599: The proposed development, Innovate Health, Centre of Excellence in Brain Health and Dementia, which will consist of: The demolition (in part) of the existing  (SOUTHDUBLI-SD24A-0196W). [source](https://planning.agileapplications.ie/southdublin/application-details/66705)  
  **Predicted** If a planning application for a named Irish public hospital describes a clinical department, expect a medical equipment tender (CPV 33) naming the same hospital and the same department within 730 days. Window closes 2026-08-29.  
  **Happened** 2024-09-17, 19 days later: Tallaght University Hospital, Spinal Robotic Navigation Surgery Platform and associated Radiology Equipment. [ted:558469-2024](https://ted.europa.eu/en/notice/-/detail/558469-2024)

Signals with no tender (false alarms): 2024-09-05 Health Service Executive (FINGALCOUN-FW24A-0344); 2024-11-05 Health Service Executive (DUBLINCITY-WEB2343-24); 2024-03-21 Health Service Executive (MEATHCOUNT-2460166).
Tenders with no signal (misses): [ted:813644-2026](https://ted.europa.eu/en/notice/-/detail/813644-2026) 2026-11-23; [ted:788765-2026](https://ted.europa.eu/en/notice/-/detail/788765-2026) 2026-11-12; [ted:756472-2026](https://ted.europa.eu/en/notice/-/detail/756472-2026) 2026-11-02.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

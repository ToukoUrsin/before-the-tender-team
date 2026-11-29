# DEAD: Ireland: planning application on a public hospital site, then any works tender naming the hospital

**Idea.** A hospital extension needs planning permission from the council before the works are tendered.
**Rule.** If a planning application is received for a named Irish public hospital site, expect a works tender (CPV 45) of the health service or the hospital naming that hospital within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** National Planning Application Database (Ireland, open ArcGIS feature service of the planning registers of all 31 councils), applications on public hospital sites received 2019 to 2026

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.12, interval 0.85 to 1.48, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 344 in the file, 185 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 41%: 76 of 185 (95% interval 34% to 48%) |
| Baseline 1: same organisations, random days away from the signal's own window | 37% (organisation level; after the signal: 41%; n=156) |
| Baseline 2: matched organisations without the signal | 0% (5 control organisations) |
| Same organisations, same length of time just before the signal | 42% |
| Lift over random days | 1.12 (95% interval 0.85 to 1.48) |
| Lift over matched organisations | 153.00 (95% interval 9.55 to 2450.15) |
| Lead time (signal to tender) | median 180.0 days; middle half 89.0 to 354.0; 90% at least 30 days ahead (n=76) |
| Real tenders in scope | 374; caught 116 (31%); missed 258 |
| Of those in Viran's dataset | 4 in scope, 2 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 225 | 34% (76) | 25% (93 of 374) | 1.28 |
| balanced | 730 | 185 | 41% (76) | 31% (116 of 374) | 1.12 |
| wide | 1095 | 111 | 43% (48) | 34% (129 of 374) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 185 scoreable signals (need 30)
- PASS **hit rate**: 41%, 95% interval 34% to 48% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.12 (95% interval 0.85 to 1.48) over a baseline of 37%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 153.00 (95% interval 9.55 to 2450.15) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 344 of 344 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 180.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-03-29: before 33% (42 of 129), after 61% (34 of 56)

## Leakage
- Signals with any linked tender: 146. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (1.3%). Signals dated by an archive copy or an estimate: 344. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-03-29: before 33% (42 of 129), after 61% (34 of 56). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-04-26: Health Service Executive, Permission at Royal Victoria Eye and Ear Hospital, Adelaide Road, Dublin 2, D02 XK51: PROTECTED STRUCTURE: Permission is sought for the proposed works totalling 18.9 sqm. Consisting of new external entrance canopy (17 sqm) to the existing Emergency Department and external signage (1.9 sqm). The exte (DUBLINCITY-3719-22). [source](https://services.arcgis.com/NzlPQPKn5QF9v2US/arcgis/rest/services/IrishPlanningApplications/FeatureServer/0/query?where=PlanningAuthority%3D%27Dublin+City+Council%27+AND+ApplicationNumber%3D%273719%2F22%27&outFields=PlanningAuthority%2CApplicationNumber%2CDevelopmentDescription%2CDevelopmentAddress%2CApplicationType%2CDecision%2CReceivedDate%2CDecisionDate%2CGrantDate%2CLinkAppDetails&f=pjson)  
  **Predicted** If a planning application is received for a named Irish public hospital site, expect a works tender (CPV 45) of the health service or the hospital naming that hospital within 730 days. Window closes 2024-04-25.  
  **Happened** 2023-11-20, 573 days later: Royal Victoria Eye and Ear, Royal Victoria Eye and Ear Hospital Cataract theatre Project. [ted:703167-2023](https://ted.europa.eu/en/notice/-/detail/703167-2023)
- **Saw** 2022-06-23: Health Service Executive, PERMISSION at Cork University Hospital , Wilton , Cork: Permission is sought for the construction of a site compound together with all associated site development works. (CORKCITYCO-2241170). [source](http://planning.corkcity.ie/AppFileRefDetails/2241170/0)  
  **Predicted** If a planning application is received for a named Irish public hospital site, expect a works tender (CPV 45) of the health service or the hospital naming that hospital within 730 days. Window closes 2024-06-22.  
  **Happened** 2022-09-14, 83 days later: Health Service Executive (HSE), TURNKEY DESIGN AND BUILD OPTION(S) FOR THEATRES AND DAY RECOVERY UNIT AT CORK UNIVERSITY HOSPITAL. [ted:500373-2022](https://ted.europa.eu/en/notice/-/detail/500373-2022)
- **Saw** 2023-04-20: Health Service Executive, PERMISSION at Cork University Hospital , Bishopstown Road , Wilton: Permission for development at Cork University Hospital, Bishopstown Road, Wilton, Cork. The development will consist of: The construction of a two-storey extension to the existing Accident and Emergency Department and the provision  (CORKCITYCO-2341901). [source](http://planning.corkcity.ie/AppFileRefDetails/2341901/0)  
  **Predicted** If a planning application is received for a named Irish public hospital site, expect a works tender (CPV 45) of the health service or the hospital naming that hospital within 730 days. Window closes 2025-04-19.  
  **Happened** 2023-05-16, 26 days later: Health Service Executive (HSE), Cork University Hospital, Wilton - Cork University Clinical Medical School. [ted:290766-2023](https://ted.europa.eu/en/notice/-/detail/290766-2023)
- **Saw** 2023-08-22: Health Service Executive, PERMISSION at Midland Regional Hospital , Block Road , Portlaoise: construct a temporary car park for Midland Regional Hospital Portlaoise, to accommodate 106 No. car park spaces together with all associated site works, located on Block Road, to the Southwest of Midland Regional Hospital Portlaoise. (LAOISCOUNT-2360314). [source](http://www.eplanning.ie/LaoisCC/AppFileRefDetails/2360314/0)  
  **Predicted** If a planning application is received for a named Irish public hospital site, expect a works tender (CPV 45) of the health service or the hospital naming that hospital within 730 days. Window closes 2025-08-21.  
  **Happened** 2024-08-08, 352 days later: Health Service Executive (HSE), Anti Ligature Upgrade Works at Department of Psychiarty, Midland Regional Hospital, Portlaoise, Co. Loais. [ted:478532-2024](https://ted.europa.eu/en/notice/-/detail/478532-2024)
- **Saw** 2023-11-10: Health Service Executive, PERMISSION at Our Lady of Lourdes Hospital Department of Psychiatry , Cross Lane Moneymore , Drogheda Co. Louth: Permission for the construction of a new two storey extension to the existing Our Lady of Lourdes Hospital Department of Psychiatry to provide: at ground floor level 10no. inpatient bedro (LOUTHCOUNT-2360428). [source](http://www.eplanning.ie/LouthCC/AppFileRefDetails/2360428/0)  
  **Predicted** If a planning application is received for a named Irish public hospital site, expect a works tender (CPV 45) of the health service or the hospital naming that hospital within 730 days. Window closes 2025-11-09.  
  **Happened** 2024-05-06, 178 days later: Health Service Executive (HSE), 2024 LH001-25_New Outpatients Building at Our Lady of Lourdes Hospital, Cross Lane/Twenties Lane, Drogheda, Co Louth.. [ted:266599-2024](https://ted.europa.eu/en/notice/-/detail/266599-2024)

Signals with no tender (false alarms): 2023-01-13 Health Service Executive (SLIGOCOUNT-22444); 2022-02-18 Health Service Executive (CORKCOUNTY-22-4221); 2023-06-09 Health Service Executive (MONAGHANCO-23131).
Tenders with no signal (misses): [ted:810006-2026](https://ted.europa.eu/en/notice/-/detail/810006-2026) 2026-11-20; [ted:688730-2026](https://ted.europa.eu/en/notice/-/detail/688730-2026) 2026-10-06; [ted:644603-2026](https://ted.europa.eu/en/notice/-/detail/644603-2026) 2026-09-18.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

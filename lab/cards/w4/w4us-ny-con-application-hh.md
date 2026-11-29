# PROVEN: United States (New York): Certificate of Need application, then the public hospital's tender

**Idea.** A public hospital must file a state permit application before it buys an MRI, a linear accelerator or rebuilds a clinical unit; the application is public months before the tender.
**Rule.** If a New York City public hospital files a Certificate of Need application for a named clinical unit or machine, expect a City Record tender from the same hospital naming that unit or machine within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** New York State Department of Health, Certificate of Need register (open data h343-jwie)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 80 in the file, 67 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 34%: 23 of 67 (95% interval 24% to 46%) |
| Baseline 1: same organisations, random days away from the signal's own window | 8.0% (organisation level; after the signal: 34%; n=67) |
| Baseline 2: matched organisations without the signal | 1.8% (8 control organisations) |
| Same organisations, same length of time just before the signal | 10% |
| Lift over random days | 4.01 (95% interval 1.73 to 9.30) |
| Lift over matched organisations | 13.82 (95% interval 3.02 to 63.20) |
| Lead time (signal to tender) | median 240.0 days; middle half 172.0 to 480.0; 96% at least 30 days ahead (n=23) |
| Real tenders in scope | 352; caught 25 (7.1%); missed 327 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 74 | 19% (14) | 4.0% (14 of 352) | 3.61 |
| balanced | 730 | 67 | 34% (23) | 7.1% (25 of 352) | 4.01 |
| wide | 1095 | 60 | 38% (23) | 8.2% (29 of 352) | 2.87 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 67 scoreable signals (need 30)
- PASS **hit rate**: 34%, 95% interval 24% to 46% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 4.01 (95% interval 1.73 to 9.30) over a baseline of 8.0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 13.82 (95% interval 3.02 to 63.20) over a baseline of 1.8%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 80 of 80 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 240.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-02-13: before 21% (10 of 47), after 65% (13 of 20)

## Leakage
- Signals with any linked tender: 31. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 80. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-02-13: before 21% (10 of 47), after 65% (13 of 20). Holds.

## Organisations
- 20 organisations in the signals, 18 found as buyers in the corpus (18 exact name, 0 by name inside name, 0 by key words, 0 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-04-06: NYC Health + Hospitals / Kings County, Perform renovations to create a new outpatient clinic on the first floor of the R Building on the hospital campus to provide primary care services to behavioral health patients | Limited Review - Minor Construction | status Under Construction (221117). [source](https://health.data.ny.gov/resource/h343-jwie.json?con_project_number=221117)  
  **Predicted** If a New York City public hospital files a Certificate of Need application for a named clinical unit or machine, expect a City Record tender from the same hospital naming that unit or machine within 730 days. Window closes 2024-04-05.  
  **Happened** 2022-06-03, 58 days later: NYC Health + Hospitals / Kings County, Correction: KINGS CO. (re-bid) BEHAVIORAL HEALTH INTEGRATION 700K - 800K. [nycr:20220531108](https://a856-cityrecord.nyc.gov/RequestDetail/20220531108)
- **Saw** 2022-08-17: NYC Health + Hospitals / Bellevue, Perform renovations to expand an inpatient  behavioral health unit | Limited Review - Minor Construction | status Under Construction (222049). [source](https://health.data.ny.gov/resource/h343-jwie.json?con_project_number=222049)  
  **Predicted** If a New York City public hospital files a Certificate of Need application for a named clinical unit or machine, expect a City Record tender from the same hospital naming that unit or machine within 730 days. Window closes 2024-08-16.  
  **Happened** 2023-04-14, 240 days later: NYC Health + Hospitals / Bellevue, BELLEVUE ANTI-LIGATURE RENOVATION. [nycr:20230412110](https://a856-cityrecord.nyc.gov/RequestDetail/20230412110)
- **Saw** 2022-12-13: NYC Health + Hospitals / Elmhurst, Perform renovations to upgrade and expand the Labor and Delivery Department | Limited Review - Minor Construction | status Under Construction (222228). [source](https://health.data.ny.gov/resource/h343-jwie.json?con_project_number=222228)  
  **Predicted** If a New York City public hospital files a Certificate of Need application for a named clinical unit or machine, expect a City Record tender from the same hospital naming that unit or machine within 730 days. Window closes 2024-12-12.  
  **Happened** 2024-03-13, 456 days later: NYC Health + Hospitals / Elmhurst, Bid Extension: 33201901_Elmhurst_LABOR AND DELIVERY RENOVATION 5TH FLOOR. [nycr:20240109107](https://a856-cityrecord.nyc.gov/RequestDetail/20240109107)
- **Saw** 2023-07-24: NYC Health + Hospitals / Bellevue, Perform renovations to create an infusion suite | Limited Review - Minor Construction | status Under Construction (232018). [source](https://health.data.ny.gov/resource/h343-jwie.json?con_project_number=232018)  
  **Predicted** If a New York City public hospital files a Certificate of Need application for a named clinical unit or machine, expect a City Record tender from the same hospital naming that unit or machine within 730 days. Window closes 2025-07-23.  
  **Happened** 2024-01-11, 171 days later: NYC Health + Hospitals / Bellevue, Correction: Bellevue Hospital 16th Floor Infusion Center / Bid Extension: Bellevue Hospital 16th Floor Infusion Center. [nycr:20240105101](https://a856-cityrecord.nyc.gov/RequestDetail/20240105101)
- **Saw** 2024-10-28: NYC Health + Hospitals / Harlem, Perform renovations to existing space on the first floor to create a Retail Pharmacy | Limited Review - Minor Construction | status Awaiting Construction Start Notification from Applicant (242211). [source](https://health.data.ny.gov/resource/h343-jwie.json?con_project_number=242211)  
  **Predicted** If a New York City public hospital files a Certificate of Need application for a named clinical unit or machine, expect a City Record tender from the same hospital naming that unit or machine within 730 days. Window closes 2026-10-28.  
  **Happened** 2026-06-22, 602 days later: NYC Health + Hospitals / Harlem, Bid Extension: 13202301: Harlem Community Retail Pharmacy. [nycr:20260603051](https://a856-cityrecord.nyc.gov/RequestDetail/20260603051)

Signals with no tender (false alarms): 2014-08-07 NYC Health + Hospitals / North Central Bronx (142046); 2017-01-05 NYC Health + Hospitals / Jacobi (162582); 2020-08-28 NYC Health + Hospitals / Carter (202077).
Tenders with no signal (misses): [nycr:20261119004](https://a856-cityrecord.nyc.gov/RequestDetail/20261119004) 2026-11-27; [nycr:20261106018](https://a856-cityrecord.nyc.gov/RequestDetail/20261106018) 2026-11-13; [nycr:20261106020](https://a856-cityrecord.nyc.gov/RequestDetail/20261106020) 2026-11-13.

## Earlier claim
- {"where": "signals/proof/w3-us-patient-zero.md section 3", "n_signals": 28, "hit_rate": 0.64, "median_lead_days": 235.5, "baseline": 0.14, "verdict": "PROVEN", "text": "applications 2022 to 2024, 24 months: 18 of 28 against 4 of 28 in the 24 months before (hand-checked)"}

Corpus: 4,720,359 notices (2,120,847 calls), 2012-01-03 to 2026-11-27; plus lab/corpus_extra/w4us-ny-hh-cityrecord.jsonl (1082 tenders). Thresholds: lab/bench.py, top of file.

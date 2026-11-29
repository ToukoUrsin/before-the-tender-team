# PARTIAL: United States (New York): Certificate of Need application for imaging, radiotherapy or other heavy equipment, then the public hospital's tender

**Idea.** A public hospital asks the state for permission to install or replace an MRI, CT, PET, linear accelerator, cath lab, X-ray room or surgical robot; the tender for the machine or its room follows.
**Rule.** If a New York public hospital files a Certificate of Need application naming heavy equipment (MRI, CT, PET, linear accelerator, cath lab, X-ray, robot), expect its tender naming that equipment within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** New York State Department of Health, Certificate of Need register (open data h343-jwie)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.50 (95% interval 1.05 to 2.16) over a baseline of 38%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 74 in the file, 68 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 57%: 39 of 68 (95% interval 46% to 68%) |
| Baseline 1: same organisations, random days away from the signal's own window | 38% (organisation level; after the signal: 57%; n=68) |
| Baseline 2: matched organisations without the signal | 1.8% (9 control organisations) |
| Same organisations, same length of time just before the signal | 41% |
| Lift over random days | 1.50 (95% interval 1.05 to 2.16) |
| Lift over matched organisations | 23.24 (95% interval 5.19 to 103.98) |
| Lead time (signal to tender) | median 175.0 days; middle half 72.0 to 377.5; 90% at least 30 days ahead (n=39) |
| Real tenders in scope | 6838; caught 112 (1.6%); missed 6726 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 72 | 44% (32) | 1.1% (74 of 6838) | 1.51 |
| balanced | 730 | 68 | 57% (39) | 1.6% (112 of 6838) | 1.50 |
| wide | 1095 | 64 | 66% (42) | 1.9% (133 of 6838) | 1.50 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 68 scoreable signals (need 30)
- PASS **hit rate**: 57%, 95% interval 46% to 68% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.50 (95% interval 1.05 to 2.16) over a baseline of 38%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 23.24 (95% interval 5.19 to 103.98) over a baseline of 1.8%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 74 of 74 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 175.0 days (need 30)
- PASS **holds after the cut date**: cut 2020-12-15: before 62% (29 of 47), after 48% (10 of 21)

## Leakage
- Signals with any linked tender: 51. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 3 (7.7%). Signals dated by an archive copy or an estimate: 74. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2020-12-15: before 62% (29 of 47), after 48% (10 of 21). Holds.

## Organisations
- 17 organisations in the signals, 17 found as buyers in the corpus (17 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2014-01-22: Stony Brook University (SUNY) and University Hospital, Acquire a new 3T MRI and renovate requisite space adjacent to the Emergency Department on level 4 to house the new unit | Limited Review - Equipment | status Project Complete (141022). [source](https://health.data.ny.gov/resource/h343-jwie.json?con_project_number=141022)  
  **Predicted** If a New York public hospital files a Certificate of Need application naming heavy equipment (MRI, CT, PET, linear accelerator, cath lab, X-ray, robot), expect its tender naming that equipment within 730 days. Window closes 2016-01-22.  
  **Happened** 2014-04-02, 70 days later: Stony Brook University (SUNY) and University Hospital, Automated Post-discharge Calls for Emergency Department Patients. [nyscr:2002577](https://www.nyscr.ny.gov/Ads/Search?Status=Archived&DateFilter=All&Keyword=2002577)
- **Saw** 2019-07-31: Stony Brook University (SUNY) and University Hospital, Perform requisite construction to replace the equipment in the cardiac catheterization and electrophysiology laboratories | Limited Review - Equipment | status Project Complete (192055). [source](https://health.data.ny.gov/resource/h343-jwie.json?con_project_number=192055)  
  **Predicted** If a New York public hospital files a Certificate of Need application naming heavy equipment (MRI, CT, PET, linear accelerator, cath lab, X-ray, robot), expect its tender naming that equipment within 730 days. Window closes 2021-07-30.  
  **Happened** 2019-08-16, 16 days later: Stony Brook University (SUNY) and University Hospital, Aortic Abdominal Aneurysm Endovascular  Grafts and Related Items. [nyscr:2058042](https://www.nyscr.ny.gov/Ads/Search?Status=Archived&DateFilter=All&Keyword=2058042)
- **Saw** 2020-09-23: NYC Health + Hospitals / Elmhurst, Renovate two (2) operating rooms to create two (2) robotic-capable operating rooms | Limited Review - Minor Construction | status Under Construction (202125). [source](https://health.data.ny.gov/resource/h343-jwie.json?con_project_number=202125)  
  **Predicted** If a New York public hospital files a Certificate of Need application naming heavy equipment (MRI, CT, PET, linear accelerator, cath lab, X-ray, robot), expect its tender naming that equipment within 730 days. Window closes 2022-09-23.  
  **Happened** 2021-09-21, 363 days later: NYC Health + Hospitals / Elmhurst, ELMHURST CYSTO OR's conversion gc work (includes misc mep trades) 1.4M - 1.6M. [nycr:20210917107](https://a856-cityrecord.nyc.gov/RequestDetail/20210917107)
- **Saw** 2020-12-15: SUNY Upstate Medical University, Certify an extension clinic d/b/a UPSTATE Cancer Center at Verona to be located at 5548 State Route 31, Verona to include Therapeutic Radiology Services and the addition of a Linear Accelerator | Full Review - Construction (Non-Establishment) | status Project Complete (202244). [source](https://health.data.ny.gov/resource/h343-jwie.json?con_project_number=202244)  
  **Predicted** If a New York public hospital files a Certificate of Need application naming heavy equipment (MRI, CT, PET, linear accelerator, cath lab, X-ray, robot), expect its tender naming that equipment within 730 days. Window closes 2022-12-15.  
  **Happened** 2021-06-08, 175 days later: SUNY Upstate Medical University, Upstate Cancer Center CT Replacement. [nyscr:2076187](https://www.nyscr.ny.gov/Ads/Search?Status=Archived&DateFilter=All&Keyword=2076187)
- **Saw** 2021-03-22: Stony Brook University (SUNY) and University Hospital, Renovate and upgrade the existing MRI suite and utilize a self-contained mobile MRI trailer during renovations | Limited Review - Equipment,Limited Review - Minor Construction | status Project Complete (211104). [source](https://health.data.ny.gov/resource/h343-jwie.json?con_project_number=211104)  
  **Predicted** If a New York public hospital files a Certificate of Need application naming heavy equipment (MRI, CT, PET, linear accelerator, cath lab, X-ray, robot), expect its tender naming that equipment within 730 days. Window closes 2023-03-22.  
  **Happened** 2022-08-16, 512 days later: Stony Brook University (SUNY) and University Hospital, MRI Infusion System and Related Items. [nyscr:2089669](https://www.nyscr.ny.gov/Ads/Search?Status=Archived&DateFilter=All&Keyword=2089669)

Signals with no tender (false alarms): 2015-09-10 NYC Health + Hospitals / East New York (152151); 2021-05-20 NYC Health + Hospitals / Harlem (211222); 2017-04-16 Roswell Park Comprehensive Cancer Center (171275).
Tenders with no signal (misses): [nycr:20261119004](https://a856-cityrecord.nyc.gov/RequestDetail/20261119004) 2026-11-27; [nycr:20261106018](https://a856-cityrecord.nyc.gov/RequestDetail/20261106018) 2026-11-13; [nycr:20261106020](https://a856-cityrecord.nyc.gov/RequestDetail/20261106020) 2026-11-13.

## Earlier claim
- {"where": "signals/proof/w3-us-patient-zero.md section 3", "n_signals": 19, "hit_rate": 0.32, "median_lead_days": null, "baseline": 0.11, "verdict": "PROVEN", "text": "NYC Health + Hospitals imaging and other equipment applications: 6 of 19 (baseline 2)"}

Corpus: 4,720,359 notices (2,120,847 calls), 2012-01-02 to 2026-11-27; plus lab/corpus_extra/w4us-ny-public-hospitals-all.jsonl (18083 tenders). Thresholds: lab/bench.py, top of file.

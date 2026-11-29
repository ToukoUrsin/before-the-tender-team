# PARTIAL: United States (New York): Certificate of Need application, then the tender of state and county hospitals outside New York City

**Idea.** A state university hospital or county hospital files a state permit application for a machine or clinical unit; its advertisement in the State Contract Reporter follows.
**Rule.** If a New York public hospital outside New York City files a Certificate of Need application for a named clinical unit or machine, expect its State Contract Reporter advertisement naming that unit or machine within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** New York State Department of Health, Certificate of Need register (open data h343-jwie)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.27 (95% interval 0.98 to 1.64) over a baseline of 48%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 113 in the file, 101 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 60%: 61 of 101 (95% interval 51% to 69%) |
| Baseline 1: same organisations, random days away from the signal's own window | 48% (organisation level; after the signal: 60%; n=101) |
| Baseline 2: matched organisations without the signal | 0.2% (5 control organisations) |
| Same organisations, same length of time just before the signal | 50% |
| Lift over random days | 1.27 (95% interval 0.98 to 1.64) |
| Lift over matched organisations | 87.86 (95% interval 8.46 to 911.98) |
| Lead time (signal to tender) | median 160.0 days; middle half 70.0 to 308.0; 88% at least 30 days ahead (n=61) |
| Real tenders in scope | 6543; caught 178 (2.7%); missed 6365 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 109 | 50% (54) | 1.8% (119 of 6543) | 1.41 |
| balanced | 730 | 101 | 60% (61) | 2.7% (178 of 6543) | 1.27 |
| wide | 1095 | 92 | 64% (59) | 3.2% (211 of 6543) | 1.17 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 101 scoreable signals (need 30)
- PASS **hit rate**: 60%, 95% interval 51% to 69% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.27 (95% interval 0.98 to 1.64) over a baseline of 48%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 87.86 (95% interval 8.46 to 911.98) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 113 of 113 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 160.0 days (need 30)
- PASS **holds after the cut date**: cut 2021-01-15: before 65% (46 of 71), after 50% (15 of 30)

## Leakage
- Signals with any linked tender: 84. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 3 (4.9%). Signals dated by an archive copy or an estimate: 113. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2021-01-15: before 65% (46 of 71), after 50% (15 of 30). Holds.

## Organisations
- 7 organisations in the signals, 7 found as buyers in the corpus (7 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2014-01-22: Stony Brook University (SUNY) and University Hospital, Acquire a new 3T MRI and renovate requisite space adjacent to the Emergency Department on level 4 to house the new unit | Limited Review - Equipment | status Project Complete (141022). [source](https://health.data.ny.gov/resource/h343-jwie.json?con_project_number=141022)  
  **Predicted** If a New York public hospital outside New York City files a Certificate of Need application for a named clinical unit or machine, expect its State Contract Reporter advertisement naming that unit or machine within 730 days. Window closes 2016-01-22.  
  **Happened** 2014-04-02, 70 days later: Stony Brook University (SUNY) and University Hospital, Automated Post-discharge Calls for Emergency Department Patients. [nyscr:2002577](https://www.nyscr.ny.gov/Ads/Search?Status=Archived&DateFilter=All&Keyword=2002577)
- **Saw** 2014-07-17: Westchester County Health Care Corporation, Renovate space for a Clinical Decision Unit on the 1st floor adjacent to the existing Emergency Department | Limited Review - Minor Construction | status Project Complete (142019). [source](https://health.data.ny.gov/resource/h343-jwie.json?con_project_number=142019)  
  **Predicted** If a New York public hospital outside New York City files a Certificate of Need application for a named clinical unit or machine, expect its State Contract Reporter advertisement naming that unit or machine within 730 days. Window closes 2016-07-16.  
  **Happened** 2015-05-21, 308 days later: Westchester County Health Care Corporation, DOOR REPLACEMENT TRAUMA INTENSIVE CARE UNIT. [nyscr:2014024](https://www.nyscr.ny.gov/Ads/Search?Status=Archived&DateFilter=All&Keyword=2014024)
- **Saw** 2015-06-23: Erie County Medical Center Corporation, Replace two CT scanners and a Radiographic - Fluoroscopic unit, and perform requisite renovations | Limited Review - Minor Construction | status Project Complete (151294). [source](https://health.data.ny.gov/resource/h343-jwie.json?con_project_number=151294)  
  **Predicted** If a New York public hospital outside New York City files a Certificate of Need application for a named clinical unit or machine, expect its State Contract Reporter advertisement naming that unit or machine within 730 days. Window closes 2017-06-22.  
  **Happened** 2016-10-24, 489 days later: Erie County Medical Center Corporation, CORE BIOPSY SURGICAL SPECIMEN RADIOGRAPHIC SYSTEM. [nyscr:2027907](https://www.nyscr.ny.gov/Ads/Search?Status=Archived&DateFilter=All&Keyword=2027907)
- **Saw** 2016-06-22: SUNY Upstate Medical University, Certify a new extension clinic by converting an existing private oncology infusion practice located at 140 West Sixth Street, Oswego | Administrative Review | status Project Complete (161437). [source](https://health.data.ny.gov/resource/h343-jwie.json?con_project_number=161437)  
  **Predicted** If a New York public hospital outside New York City files a Certificate of Need application for a named clinical unit or machine, expect its State Contract Reporter advertisement naming that unit or machine within 730 days. Window closes 2018-06-22.  
  **Happened** 2016-07-13, 21 days later: SUNY Upstate Medical University, Cancer Center Fit Out Floors 4 & 5. [nyscr:2025320](https://www.nyscr.ny.gov/Ads/Search?Status=Archived&DateFilter=All&Keyword=2025320)
- **Saw** 2019-10-01: SUNY Upstate Medical University, Certify therapeutic radiology services and perform renovations to create an infusion center | Full Review - Construction (Non-Establishment) | status Project Complete (192161). [source](https://health.data.ny.gov/resource/h343-jwie.json?con_project_number=192161)  
  **Predicted** If a New York public hospital outside New York City files a Certificate of Need application for a named clinical unit or machine, expect its State Contract Reporter advertisement naming that unit or machine within 730 days. Window closes 2021-09-30.  
  **Happened** 2020-03-09, 160 days later: SUNY Upstate Medical University, Infusion Clinic at Upstate Cancer Center Community Campus. [nyscr:2064064](https://www.nyscr.ny.gov/Ads/Search?Status=Archived&DateFilter=All&Keyword=2064064)

Signals with no tender (false alarms): 2014-01-20 Stony Brook University (SUNY) and University Hospital (141015); 2017-09-22 Erie County Medical Center Corporation (172173); 2021-05-19 Nassau Health Care Corporation (211217).
Tenders with no signal (misses): [nyscr:2139169](https://www.nyscr.ny.gov/Ads/Search?Status=Archived&DateFilter=All&Keyword=2139169) 2026-09-18; [nyscr:2139203](https://www.nyscr.ny.gov/Ads/Search?Status=Archived&DateFilter=All&Keyword=2139203) 2026-09-18; [nyscr:2139155](https://www.nyscr.ny.gov/Ads/Search?Status=Archived&DateFilter=All&Keyword=2139155) 2026-09-17.

## Earlier claim
- {"where": "signals/proof/w3-us-patient-zero.md section 3", "n_signals": 93, "hit_rate": 0.37, "median_lead_days": 289.5, "baseline": 0.22, "verdict": "PARTIAL", "text": "34 of 93 within 36 months against 20 of 93 in the 36 months before (21 strict, hand-checked)"}

Corpus: 4,720,359 notices (2,120,847 calls), 2012-01-02 to 2026-11-12; plus lab/corpus_extra/w4us-ny-nyscr-public-hospitals.jsonl (17001 tenders). Thresholds: lab/bench.py, top of file.

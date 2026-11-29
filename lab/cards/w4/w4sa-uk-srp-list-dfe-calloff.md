# PROVEN: England: school named in the School Rebuilding Programme -> DfE contractor award notice that names the school

**Idea.** When the Department for Education names a school in a round of the School Rebuilding Programme (buildings chosen for their bad condition), a DfE award notice naming that school (pre-construction services, then main works) follows within two years and names the main contractor.
**Rule.** If a school is named in a round of the School Rebuilding Programme, expect a Department for Education award notice that names the school (pre-construction services, early or main works) within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** DfE: School rebuilding programme, list of selected schools (gov.uk; rounds announced 5 Feb 2021, 19 Jul 2021, 12 Jul 2022, 16 Dec 2022, 8 Feb 2024, later additions by list edition)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 524 in the file, 517 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 14%: 73 of 517 (95% interval 11% to 17%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0% (organisation level; after the signal: 0%; n=17) |
| Baseline 2: matched organisations without the signal | 100% (1 control organisations) |
| Same organisations, same length of time just before the signal | 0% |
| Lift over random days | 1.00 (95% interval 0.02 to 47.71) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 0.02 (95% interval 0.00 to 0.29) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 6 of 161 codes ever seen in a notice |
| Lead time (signal to tender) | median 517.0 days; middle half 377.0 to 619.0; 99% at least 30 days ahead (n=73) |
| Real tenders in scope | 1821; caught 98 (5.4%); missed 1723 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the award notice that names the school
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 517 | 3.5% (18) | 1.6% (29 of 1821) | 1.00 |
| balanced | 730 | 517 | 14% (73) | 5.4% (98 of 1821) | 1.00 |
| wide | 1095 | 402 | 26% (103) | 10% (186 of 1821) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 517 scoreable signals (need 30)
- PASS **hit rate**: 14%, 95% interval 11% to 17% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 6 of 161 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.02 to 47.71) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 1.9% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 517.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-12-16: before 15% (61 of 402), after 10% (12 of 115)

## Leakage
- Signals with any linked tender: 161. Tender on or before the signal (and none after): 3. Same procedure as the signal: 0. Share not ahead: 1.9%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 161; already in a notice on or before the signal date: 6; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2022-12-16: before 15% (61 of 402), after 10% (12 of 115). Holds.

## Organisations
- 522 organisations in the signals, 25 found as buyers in the corpus (9 exact name, 4 by name inside name, 12 by key words, 0 by national id); 497 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-02-05: Thomas Keble School, Set 1 - February 2021: Thomas Keble School, Secondary, Gloucestershire (responsible body: Thomas Keble School) (URN137059). [source](https://www.gov.uk/government/news/first-phase-of-school-transformation-launched)  
  **Predicted** If a school is named in a round of the School Rebuilding Programme, expect a Department for Education award notice that names the school (pre-construction services, early or main works) within 730 days. Window closes 2023-02-05.  
  **Happened** 2022-07-07, 517 days later: Department For Education, Thomas Keble School - PCSA (con_14893). [cf:ocds-b5fd17-58ef5216-7bb8-44f9-8e83-fdfb83036f42](https://www.contractsfinder.service.gov.uk/Published/OCDS/Record/ocds-b5fd17-58ef5216-7bb8-44f9-8e83-fdfb83036f42)
- **Saw** 2021-02-05: Coundon Court, Set 1 - February 2021: Coundon Court, Secondary, Coventry (responsible body: Coundon Court) (URN138023). [source](https://www.gov.uk/government/news/first-phase-of-school-transformation-launched)  
  **Predicted** If a school is named in a round of the School Rebuilding Programme, expect a Department for Education award notice that names the school (pre-construction services, early or main works) within 730 days. Window closes 2023-02-05.  
  **Happened** 2022-02-17, 377 days later: Department For Education, Coundon Court - PCSA (con_12909). [cf:ocds-b5fd17-7794e688-1feb-4c60-bf3d-d132d978a43b](https://www.contractsfinder.service.gov.uk/Published/OCDS/Record/ocds-b5fd17-7794e688-1feb-4c60-bf3d-d132d978a43b)
- **Saw** 2021-02-05: Lytham St Annes High School, Set 1 - February 2021: Lytham St Annes High School, Secondary, Lancashire (responsible body: TFSP LSA Learning Trust) (URN119740). [source](https://www.gov.uk/government/news/first-phase-of-school-transformation-launched)  
  **Predicted** If a school is named in a round of the School Rebuilding Programme, expect a Department for Education award notice that names the school (pre-construction services, early or main works) within 730 days. Window closes 2023-02-05.  
  **Happened** 2021-09-08, 215 days later: Department For Education, Lytham St Annes High School-PCSA (con_11342). [cf:ocds-b5fd17-788bc549-5317-4ed6-916f-0fa74dea37fa](https://www.contractsfinder.service.gov.uk/Published/OCDS/Record/ocds-b5fd17-788bc549-5317-4ed6-916f-0fa74dea37fa)
- **Saw** 2021-02-05: St Peter's Collegiate Academy, Set 1 - February 2021: St Peter's Collegiate Academy, Secondary, Wolverhampton (responsible body: S. Peter's Collegiate Church of England Academy Trust) (URN138852). [source](https://www.gov.uk/government/news/first-phase-of-school-transformation-launched)  
  **Predicted** If a school is named in a round of the School Rebuilding Programme, expect a Department for Education award notice that names the school (pre-construction services, early or main works) within 730 days. Window closes 2023-02-05.  
  **Happened** 2022-12-20, 683 days later: Department For Education, St. Peter's Collegiate Academy - PCSA (con_17813). [cf:ocds-b5fd17-58643d43-279e-40d1-9754-b5ac72860bb7](https://www.contractsfinder.service.gov.uk/Published/OCDS/Record/ocds-b5fd17-58643d43-279e-40d1-9754-b5ac72860bb7)
- **Saw** 2021-07-19: Patchway Community School, Set 2 - July 2021: Patchway Community School, Secondary, South Gloucestershire (responsible body: The Olympus Academy Trust) (URN145124). [source](https://www.gov.uk/government/news/second-round-of-prime-ministers-school-rebuilding-programme-launched)  
  **Predicted** If a school is named in a round of the School Rebuilding Programme, expect a Department for Education award notice that names the school (pre-construction services, early or main works) within 730 days. Window closes 2023-07-19.  
  **Happened** 2023-03-30, 619 days later: Department For Education, Patchway Community School - PCSA (con_19593). [cf:ocds-b5fd17-d4c6bc46-2082-45d1-bb7d-fa118bee60e0](https://www.contractsfinder.service.gov.uk/Published/OCDS/Record/ocds-b5fd17-d4c6bc46-2082-45d1-bb7d-fa118bee60e0)

Signals with no tender (false alarms): 2021-02-05 Bay House School (URN137791); 2022-12-16 Cranbourne (URN116432); 2022-12-16 The Brooksbank School (URN149531).
Tenders with no signal (misses): [fts:ocds-h6vhtk-078fa5](https://www.find-tender.service.gov.uk/api/1.0/ocdsRecordPackages/ocds-h6vhtk-078fa5) 2026-10-23; [fts:ocds-h6vhtk-078fa7](https://www.find-tender.service.gov.uk/api/1.0/ocdsRecordPackages/ocds-h6vhtk-078fa7) 2026-10-23; [fts:ocds-h6vhtk-077e23](https://www.find-tender.service.gov.uk/api/1.0/ocdsRecordPackages/ocds-h6vhtk-077e23) 2026-09-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-26; plus lab/corpus_extra/w4sa-uk-dfe-notices-srp.jsonl (4280 tenders). Thresholds: lab/bench.py, top of file.

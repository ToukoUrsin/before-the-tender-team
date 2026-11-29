# PARTIAL: England: school with a successful Condition Improvement Fund project -> open call for the same kind of works that names the school

**Idea.** Each spring the Department for Education publishes every academy and sixth-form college that won Condition Improvement Fund money and for what (roof, boiler, fire safety, windows). The school or its trust must then buy the works, so an open call naming the school and the same object should follow within a year.
**Rule.** If a school is on a Condition Improvement Fund outcome list, expect an open call or planning notice that names the school and the same kind of works within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** DfE: Condition Improvement Fund outcome lists 2021-22 to 2026-27 (gov.uk spreadsheets, one per year)

**Verdict: PARTIAL.** fails: hit rate (0.1%, 95% interval 0.1% to 0.3% (lower end must reach 10%)); fails: the code is not in tenders before the signal (7 of 14 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.15 (95% interval 0.98 to 1.34) over a baseline of 25%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (50% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)); fails: holds after the cut date (cut 2023-05-22: before 0.2% (5 of 3191), after 0% (0 of 1364))

| | |
|---|---|
| Signals | 5232 in the file, 4555 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 0.1%: 5 of 4555 (95% interval 0.1% to 0.3%) |
| Baseline 1: same organisations, random days away from the signal's own window | 25% (organisation level; after the signal: 29%; n=826) |
| Baseline 2: matched organisations without the signal | 21% (136 control organisations) |
| Same organisations, same length of time just before the signal | 23% |
| Lift over random days | 1.15 (95% interval 0.98 to 1.34) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.35 (95% interval 1.14 to 1.59) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 7 of 14 codes ever seen in a notice |
| Lead time (signal to tender) | median 254.0 days; middle half 246.0 to 309.0; 100% at least 30 days ahead (n=5) |
| Real tenders in scope | 16819; caught 9 (0.1%); missed 16810 |
| Of those in Viran's dataset | 379 in scope, 0 caught |

## What to tune: how long we wait for the call that names the school
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 5232 | 0.0% (1) | 0.0% (2 of 16819) | 0.95 |
| balanced | 365 | 4555 | 0.1% (5) | 0.1% (9 of 16819) | 1.15 |
| wide | 540 | 4555 | 0.1% (5) | 0.1% (9 of 16819) | 1.07 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 4555 scoreable signals (need 30)
- FAIL **hit rate**: 0.1%, 95% interval 0.1% to 0.3% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 7 of 14 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.15 (95% interval 0.98 to 1.34) over a baseline of 25%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 50% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 254.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-05-22: before 0.2% (5 of 3191), after 0% (0 of 1364)

## Leakage
- Signals with any linked tender: 14. Tender on or before the signal (and none after): 7. Same procedure as the signal: 0. Share not ahead: 50%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 14; already in a notice on or before the signal date: 7; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2023-05-22: before 0.2% (5 of 3191), after 0% (0 of 1364). Does not hold.

## Organisations
- 2983 organisations in the signals, 443 found as buyers in the corpus (223 exact name, 90 by name inside name, 130 by key words, 0 by national id); 2540 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-06-23: Dysart School, Condition Improvement Fund 2021-22, successful project: Dysart School (URN 142698): Safeguarding and associated Fencing works (CIF-142698-2021-22). [source](https://www.gov.uk/government/publications/condition-improvement-fund-2021-to-2022-outcome)  
  **Predicted** If a school is on a Condition Improvement Fund outcome list, expect an open call or planning notice that names the school and the same kind of works within 365 days. Window closes 2022-06-23.  
  **Happened** 2022-02-24, 246 days later: Orchard Hill College & Academy Trust, Dysart Academy, OHCAT, Safeguarding (fencing and gates) Project. [fts:ocds-h6vhtk-031ab2](https://www.find-tender.service.gov.uk/api/1.0/ocdsRecordPackages/ocds-h6vhtk-031ab2)
- **Saw** 2021-06-23: Link Secondary School, Condition Improvement Fund 2021-22, successful project: Link Secondary School (URN 144852): Safeguarding (CIF-144852-2021-22). [source](https://www.gov.uk/government/publications/condition-improvement-fund-2021-to-2022-outcome)  
  **Predicted** If a school is on a Condition Improvement Fund outcome list, expect an open call or planning notice that names the school and the same kind of works within 365 days. Window closes 2022-06-23.  
  **Happened** 2022-04-28, 309 days later: Orchard Hill College & Academy Trust, Link Secondary School, OHCAT, Ground Works, Safeguarding (fencing and gates) and MUGA. [fts:ocds-h6vhtk-033143](https://www.find-tender.service.gov.uk/api/1.0/ocdsRecordPackages/ocds-h6vhtk-033143)
- **Saw** 2021-06-23: Carew Academy, Condition Improvement Fund 2021-22, successful project: Carew Academy (URN 139722): Urgent Works to Upgrade Fire Safety; Urgent Replacement of Pitched Roof Coverings (CIF-139722-2021-22). [source](https://www.gov.uk/government/publications/condition-improvement-fund-2021-to-2022-outcome)  
  **Predicted** If a school is on a Condition Improvement Fund outcome list, expect an open call or planning notice that names the school and the same kind of works within 365 days. Window closes 2022-06-23.  
  **Happened** 2021-10-18, 117 days later: Orchard Hill College & Academy Trust, Carew Academy, OHCAT, Roofing Works Project. [fts:ocds-h6vhtk-02ecab](https://www.find-tender.service.gov.uk/api/1.0/ocdsRecordPackages/ocds-h6vhtk-02ecab)
- **Saw** 2021-06-23: Grafham Grange School, Condition Improvement Fund 2021-22, successful project: Grafham Grange School (URN 145383): Urgent replacement of defunct sewage treatment plant serving entire site; Urgent replacement of life expired LTHW heating distribution to main building (CIF-145383-2021-22). [source](https://www.gov.uk/government/publications/condition-improvement-fund-2021-to-2022-outcome)  
  **Predicted** If a school is on a Condition Improvement Fund outcome list, expect an open call or planning notice that names the school and the same kind of works within 365 days. Window closes 2022-06-23.  
  **Happened** 2022-05-04, 315 days later: Orchard Hill College & Academy Trust, Grafham Grange School, OHCAT, Heating Distribution Replacement. [fts:ocds-h6vhtk-0333b5](https://www.find-tender.service.gov.uk/api/1.0/ocdsRecordPackages/ocds-h6vhtk-0333b5)
- **Saw** 2023-05-22: Liverpool College, Condition Improvement Fund 2023-24, successful project: Liverpool College (URN 139686): Fire Safety and Compliance Works (CIF-139686-2023-24). [source](https://www.gov.uk/government/publications/condition-improvement-fund-2023-to-2024-outcome)  
  **Predicted** If a school is on a Condition Improvement Fund outcome list, expect an open call or planning notice that names the school and the same kind of works within 365 days. Window closes 2024-05-21.  
  **Happened** 2024-01-31, 254 days later: The City of Liverpool College, The City of Liverpool College - Fire Dampers Servicing. [cf:ocds-b5fd17-02706747-9fba-4b91-8e88-dc22df61e199](https://www.contractsfinder.service.gov.uk/Published/OCDS/Record/ocds-b5fd17-02706747-9fba-4b91-8e88-dc22df61e199)

Signals with no tender (false alarms): 2021-06-23 Thames View Infants (CIF-138684-2021-22); 2022-05-13 St Bede's Inter-Church School (CIF-137924-2022-23); 2023-05-22 The Ashcombe School (CIF-143901-2023-24).
Tenders with no signal (misses): [fts:ocds-h6vhtk-07b354](https://www.find-tender.service.gov.uk/api/1.0/ocdsRecordPackages/ocds-h6vhtk-07b354) 2026-11-26; [fts:ocds-h6vhtk-07c501](https://www.find-tender.service.gov.uk/Notice/112286-2026) 2026-11-26; [fts:ocds-h6vhtk-07c511](https://www.find-tender.service.gov.uk/Notice/112313-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-06-08 to 2026-11-26; plus lab/corpus_extra/w4sa-uk-school-calls-cif.jsonl (17336 tenders). Thresholds: lab/bench.py, top of file.

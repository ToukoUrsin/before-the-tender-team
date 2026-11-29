# PARTIAL: UK: school on the DfE confirmed-RAAC list, then an open call for building work naming the school

**Idea.** When a school is listed with confirmed RAAC, its council, trust or the school itself should soon publish an open tender for temporary classrooms, RAAC removal, a roof or a rebuild that names the school.
**Rule.** If a school is named on the DfE list of settings with confirmed RAAC, expect an open tender or planning notice for building work (temporary classrooms, RAAC removal, roof, rebuild, design team) that names the school within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Department for Education: list of education settings with confirmed RAAC (gov.uk, five dated editions 6 Sep 2023 to 8 Feb 2024)

**Verdict: PARTIAL.** fails: hit rate (1.7%, 95% interval 0.7% to 4.2% (lower end must reach 10%)); fails: the code is not in tenders before the signal (6 of 14 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.41 to 2.44) over a baseline of 32%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (29% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 240 in the file, 240 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 1.7%: 4 of 240 (95% interval 0.7% to 4.2%) |
| Baseline 1: same organisations, random days away from the signal's own window | 32% (organisation level; after the signal: 32%; n=19) |
| Baseline 2: matched organisations without the signal | 25% (32 control organisations) |
| Same organisations, same length of time just before the signal | 30% |
| Lift over random days | 1.00 (95% interval 0.41 to 2.44) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.18 (95% interval 0.45 to 3.09) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 6 of 14 codes ever seen in a notice |
| Lead time (signal to tender) | median 387.5 days; middle half 239.8 to 535.5; 100% at least 30 days ahead (n=4) |
| Real tenders in scope | 2411; caught 8 (0.3%); missed 2403 |
| Of those in Viran's dataset | 379 in scope, 0 caught |

## What to tune: how long we wait for the notice that names the school
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 240 | 0.8% (2) | 0.2% (4 of 2411) | 0.87 |
| balanced | 730 | 240 | 1.7% (4) | 0.3% (8 of 2411) | 1.00 |
| wide | 1095 | 219 | 3.6% (8) | 0.8% (18 of 2411) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 240 scoreable signals (need 30)
- FAIL **hit rate**: 1.7%, 95% interval 0.7% to 4.2% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 6 of 14 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.41 to 2.44) over a baseline of 32%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 29% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 387.5 days (need 30)
- PASS **holds after the cut date**: cut 2023-09-19: before 1.1% (2 of 176), after 3.1% (2 of 64)

## Leakage
- Signals with any linked tender: 14. Tender on or before the signal (and none after): 4. Same procedure as the signal: 0. Share not ahead: 29%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 14; already in a notice on or before the signal date: 6; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2023-09-19: before 1.1% (2 of 176), after 3.1% (2 of 64). Holds.

## Organisations
- 238 organisations in the signals, 20 found as buyers in the corpus (10 exact name, 3 by name inside name, 7 by key words, 0 by national id); 218 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-09-06: Petroc, Petroc (Devon, 16 plus; list of 6 Sep 2023 (settings confirmed by 30 Aug 2023)); confirmed RAAC; removal route named on 8 Feb 2024: Grant (URN130646). [source](https://www.gov.uk/government/publications/reinforced-autoclaved-aerated-concrete-raac-management-information)  
  **Predicted** If a school is named on the DfE list of settings with confirmed RAAC, expect an open tender or planning notice for building work (temporary classrooms, RAAC removal, roof, rebuild, design team) that names the school within 730 days. Window closes 2025-09-05.  
  **Happened** 2025-01-29, 511 days later: Devon County Council, CP2549-24: Devon and Somerset Standing List of Approved Contractors (SLoAC) 2025. [cf:ocds-b5fd17-e7b9dbb0-6849-46e7-b359-304e0d10fabf](https://www.contractsfinder.service.gov.uk/Published/OCDS/Record/ocds-b5fd17-e7b9dbb0-6849-46e7-b359-304e0d10fabf)
- **Saw** 2023-09-06: The London Oratory School, The London Oratory School (Hammersmith and Fulham, Secondary; list of 6 Sep 2023 (settings confirmed by 30 Aug 2023)); confirmed RAAC; removal route named on 8 Feb 2024: Grant (URN137157). [source](https://www.gov.uk/government/publications/reinforced-autoclaved-aerated-concrete-raac-management-information)  
  **Predicted** If a school is named on the DfE list of settings with confirmed RAAC, expect an open tender or planning notice for building work (temporary classrooms, RAAC removal, roof, rebuild, design team) that names the school within 730 days. Window closes 2025-09-05.  
  **Happened** 2025-05-07, 609 days later: THE LONDON ORATORY SCHOOL, RAAC Wall Remediation. [fts:ocds-h6vhtk-050de8](https://www.find-tender.service.gov.uk/Notice/019402-2025)
- **Saw** 2023-10-19: Camborne College (part of Cornwall College), Camborne College (part of Cornwall College) (Cornwall, 16 plus; list of 19 Oct 2023 (confirmed by 16 Oct 2023)); confirmed RAAC; removal route named on 8 Feb 2024: Other (URN130627). [source](https://www.gov.uk/government/publications/reinforced-autoclaved-aerated-concrete-raac-management-information)  
  **Predicted** If a school is named on the DfE list of settings with confirmed RAAC, expect an open tender or planning notice for building work (temporary classrooms, RAAC removal, roof, rebuild, design team) that names the school within 730 days. Window closes 2025-10-18.  
  **Happened** 2024-07-09, 264 days later: University of Exeter, Fusion Bead Machine. [cf:ocds-b5fd17-f35ee75c-c1e8-4593-9905-f92bb7298199](https://www.contractsfinder.service.gov.uk/Published/OCDS/Record/ocds-b5fd17-f35ee75c-c1e8-4593-9905-f92bb7298199)
- **Saw** 2023-12-06: Barnet and Southgate College, Barnet and Southgate College (Enfield, 16 plus; list of 6 Dec 2023 (confirmed by 27 Nov 2023)); confirmed RAAC; removal route named on 8 Feb 2024: Grant (URN130425). [source](https://www.gov.uk/government/publications/reinforced-autoclaved-aerated-concrete-raac-management-information)  
  **Predicted** If a school is named on the DfE list of settings with confirmed RAAC, expect an open tender or planning notice for building work (temporary classrooms, RAAC removal, roof, rebuild, design team) that names the school within 730 days. Window closes 2025-12-05.  
  **Happened** 2024-05-21, 167 days later: Barnet and Southgate College, RA341996 - B&SC - Cisco equipment. [cf:ocds-b5fd17-0dcc7c0f-534f-4967-a03f-08a053dcd9cf](https://www.contractsfinder.service.gov.uk/Published/OCDS/Record/ocds-b5fd17-0dcc7c0f-534f-4967-a03f-08a053dcd9cf)

Signals with no tender (false alarms): 2024-02-08 Barking and Dagenham College (URN130424); 2023-09-19 Myton School (URN136907); 2023-09-06 Northampton International Academy (URN142485).
Tenders with no signal (misses): [fts:ocds-h6vhtk-07c501](https://www.find-tender.service.gov.uk/Notice/112286-2026) 2026-11-26; [v:sell2wales:GB:NOV675099](https://www.sell2wales.gov.wales/search/show/search_view.aspx?ID=NOV675099) 2026-11-25; [v:uk_find_a_tender:GB:111463-2026](None) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-26; plus lab/corpus_extra/w4sa-uk-school-building-calls.jsonl (3337 tenders). Thresholds: lab/bench.py, top of file.

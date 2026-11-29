# PARTIAL: UK: school on the DfE confirmed-RAAC list, then a DfE construction call-off award naming the school

**Idea.** When the Department for Education lists a school as having confirmed RAAC, the department later awards pre-construction and main works call-offs for that school from its construction framework and publishes each award on Contracts Finder with the school name in the title.
**Rule.** If a school is named on the DfE list of settings with confirmed RAAC, expect a Department for Education award notice (pre-construction services, main works, temporary works) that names the school within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Department for Education: list of education settings with confirmed RAAC (gov.uk, five dated editions 6 Sep 2023 to 8 Feb 2024)

**Verdict: PARTIAL.** fails: hit rate (7.5%, 95% interval 4.8% to 12% (lower end must reach 10%))

| | |
|---|---|
| Signals | 240 in the file, 240 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 7.5%: 18 of 240 (95% interval 4.8% to 12%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.1% (organisation level; after the signal: 0%; n=14) |
| Baseline 2: matched organisations without the signal | 10% (15 control organisations) |
| Same organisations, same length of time just before the signal | 7.1% |
| Lift over random days | 0.33 (95% interval 0.01 to 7.55) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 0.26 (95% interval 0.01 to 5.46) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 2 of 35 codes ever seen in a notice |
| Lead time (signal to tender) | median 505.0 days; middle half 374.8 to 628.8; 100% at least 30 days ahead (n=18) |
| Real tenders in scope | 488; caught 23 (4.7%); missed 465 |
| Of those in Viran's dataset | 9 in scope, 0 caught |

## What to tune: how long we wait for the notice that names the school
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 240 | 1.7% (4) | 1.0% (5 of 488) | 0.57 |
| balanced | 730 | 240 | 7.5% (18) | 4.7% (23 of 488) | 0.33 |
| wide | 1095 | 219 | 14% (31) | 8.6% (42 of 488) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 240 scoreable signals (need 30)
- FAIL **hit rate**: 7.5%, 95% interval 4.8% to 12% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 2 of 35 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 0.33 (95% interval 0.01 to 7.55) over a baseline of 7.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 5.7% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 505.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-09-19: before 8.5% (15 of 176), after 4.7% (3 of 64)

## Leakage
- Signals with any linked tender: 35. Tender on or before the signal (and none after): 2. Same procedure as the signal: 0. Share not ahead: 5.7%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 35; already in a notice on or before the signal date: 2; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2023-09-19: before 8.5% (15 of 176), after 4.7% (3 of 64). Holds.

## Organisations
- 238 organisations in the signals, 14 found as buyers in the corpus (6 exact name, 3 by name inside name, 5 by key words, 0 by national id); 224 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-09-06: Katherines Primary Academy and Nursery, Katherines Primary Academy and Nursery (Essex, Primary; list of 6 Sep 2023 (settings confirmed by 30 Aug 2023)); confirmed RAAC; removal route named on 8 Feb 2024: School Rebuilding Programme (URN144823). [source](https://www.gov.uk/government/publications/reinforced-autoclaved-aerated-concrete-raac-management-information)  
  **Predicted** If a school is named on the DfE list of settings with confirmed RAAC, expect a Department for Education award notice (pre-construction services, main works, temporary works) that names the school within 730 days. Window closes 2025-09-05.  
  **Happened** 2024-10-30, 420 days later: Department For Education, Katherines Primary Academy - Main Works (con_26064). [cf:ocds-b5fd17-2b18525e-0156-4179-b10e-397535afb5d2](https://www.contractsfinder.service.gov.uk/Published/OCDS/Record/ocds-b5fd17-2b18525e-0156-4179-b10e-397535afb5d2)
- **Saw** 2023-09-06: The Bromfords School, The Bromfords School (Essex, Secondary; list of 6 Sep 2023 (settings confirmed by 30 Aug 2023)); confirmed RAAC; removal route named on 8 Feb 2024: School Rebuilding Programme (URN139181). [source](https://www.gov.uk/government/publications/reinforced-autoclaved-aerated-concrete-raac-management-information)  
  **Predicted** If a school is named on the DfE list of settings with confirmed RAAC, expect a Department for Education award notice (pre-construction services, main works, temporary works) that names the school within 730 days. Window closes 2025-09-05.  
  **Happened** 2024-09-13, 373 days later: Department For Education, Bromfords School - Main Works (con_25946). [cf:ocds-b5fd17-8f8f3b1b-cff1-42c8-8b57-dd0aef23864f](https://www.contractsfinder.service.gov.uk/Published/OCDS/Record/ocds-b5fd17-8f8f3b1b-cff1-42c8-8b57-dd0aef23864f)
- **Saw** 2023-09-06: Parks Primary School, Parks Primary School (Leicester, Primary; list of 6 Sep 2023 (settings confirmed by 30 Aug 2023)); confirmed RAAC; removal route named on 8 Feb 2024: School Rebuilding Programme (URN120088). [source](https://www.gov.uk/government/publications/reinforced-autoclaved-aerated-concrete-raac-management-information)  
  **Predicted** If a school is named on the DfE list of settings with confirmed RAAC, expect a Department for Education award notice (pre-construction services, main works, temporary works) that names the school within 730 days. Window closes 2025-09-05.  
  **Happened** 2024-08-14, 343 days later: Department For Education, Parks Primary School - Main Works (con_25807). [cf:ocds-b5fd17-e6e53584-210c-4e7f-96dc-a88bf33d81b9](https://www.contractsfinder.service.gov.uk/Published/OCDS/Record/ocds-b5fd17-e6e53584-210c-4e7f-96dc-a88bf33d81b9)
- **Saw** 2023-09-06: Anglo European School, Anglo European School (Essex, Secondary; list of 6 Sep 2023 (settings confirmed by 30 Aug 2023)); confirmed RAAC; removal route named on 8 Feb 2024: School Rebuilding Programme (URN137727). [source](https://www.gov.uk/government/publications/reinforced-autoclaved-aerated-concrete-raac-management-information)  
  **Predicted** If a school is named on the DfE list of settings with confirmed RAAC, expect a Department for Education award notice (pre-construction services, main works, temporary works) that names the school within 730 days. Window closes 2025-09-05.  
  **Happened** 2025-07-10, 673 days later: Department for Education, Anglo European School - PCSA (con_27712). [cf:ocds-b5fd17-40edc36c-1044-46b2-834a-0d3d83e7e90d](https://www.contractsfinder.service.gov.uk/Published/OCDS/Record/ocds-b5fd17-40edc36c-1044-46b2-834a-0d3d83e7e90d)
- **Saw** 2023-12-06: Bramhall High School, Bramhall High School (Stockport, Secondary; list of 6 Dec 2023 (confirmed by 27 Nov 2023)); confirmed RAAC; removal route named on 8 Feb 2024: School Rebuilding Programme (URN106139). [source](https://www.gov.uk/government/publications/reinforced-autoclaved-aerated-concrete-raac-management-information)  
  **Predicted** If a school is named on the DfE list of settings with confirmed RAAC, expect a Department for Education award notice (pre-construction services, main works, temporary works) that names the school within 730 days. Window closes 2025-12-05.  
  **Happened** 2025-08-22, 625 days later: Department for Education, Bramhall High School - PCSA (con_28302). [cf:ocds-b5fd17-5b0766bb-6893-4082-8467-522022d9d827](https://www.contractsfinder.service.gov.uk/Published/OCDS/Record/ocds-b5fd17-5b0766bb-6893-4082-8467-522022d9d827)

Signals with no tender (false alarms): 2024-02-08 Barking and Dagenham College (URN130424); 2023-09-19 Merrylands Primary School (URN143205); 2023-09-06 Park View School (URN131757).
Tenders with no signal (misses): [fts:ocds-h6vhtk-07c375](https://www.find-tender.service.gov.uk/Notice/111595-2026) 2026-11-25; [fts:ocds-h6vhtk-07c414](https://www.find-tender.service.gov.uk/Notice/111870-2026) 2026-11-25; [v:public_contracts_scotland:GB:NOV569437](None) 2026-11-24.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-26; plus lab/corpus_extra/w4sa-uk-dfe-notices.jsonl (4280 tenders). Thresholds: lab/bench.py, top of file.

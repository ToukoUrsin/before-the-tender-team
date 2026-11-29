# PARTIAL: UK: RAAC school put on the School Rebuilding Programme route (8 Feb 2024), then a DfE construction call-off award naming the school

**Idea.** On 8 Feb 2024 the Department for Education said which RAAC schools will be rebuilt through the School Rebuilding Programme; for those schools the department later publishes pre-construction and main works awards with the school name in the title.
**Rule.** If a RAAC school is put on the School Rebuilding Programme route, expect a Department for Education award notice (pre-construction services, main works, temporary works) that names the school within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Department for Education: list of education settings with confirmed RAAC (gov.uk, five dated editions 6 Sep 2023 to 8 Feb 2024)

**Verdict: PARTIAL.** fails: holds after the cut date (cut 2024-02-08: before 17% (20 of 119), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 119 in the file, 119 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 17%: 20 of 119 (95% interval 11% to 25%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0% (organisation level; after the signal: 0%; n=7) |
| Baseline 2: matched organisations without the signal | 0% (10 control organisations) |
| Same organisations, same length of time just before the signal | 0% |
| Lift over random days | 1.00 (95% interval 0.02 to 44.50) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.00 (95% interval 0.02 to 44.50) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 3 of 33 codes ever seen in a notice |
| Lead time (signal to tender) | median 456.0 days; middle half 233.2 to 545.2; 100% at least 30 days ahead (n=20) |
| Real tenders in scope | 421; caught 24 (5.7%); missed 397 |
| Of those in Viran's dataset | 9 in scope, 0 caught |

## What to tune: how long we wait for the notice that names the school
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 119 | 6.7% (8) | 2.1% (9 of 421) | 1.00 |
| balanced | 730 | 119 | 17% (20) | 5.7% (24 of 421) | 1.00 |
| wide | 1000 | 119 | 25% (30) | 8.8% (37 of 421) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 119 scoreable signals (need 30)
- PASS **hit rate**: 17%, 95% interval 11% to 25% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 3 of 33 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.02 to 44.50) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 6.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 456.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-02-08: before 17% (20 of 119), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 33. Tender on or before the signal (and none after): 2. Same procedure as the signal: 0. Share not ahead: 6.1%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 33; already in a notice on or before the signal date: 3; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2024-02-08: before 17% (20 of 119), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 119 organisations in the signals, 7 found as buyers in the corpus (5 exact name, 0 by name inside name, 2 by key words, 0 by national id); 112 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-02-08: King Ethelbert School, King Ethelbert School (Kent, Secondary; list of 6 Sep 2023 (settings confirmed by 30 Aug 2023)); confirmed RAAC; removal route named on 8 Feb 2024: School Rebuilding Programme (URN136584). [source](https://www.gov.uk/government/publications/reinforced-autoclaved-aerated-concrete-raac-management-information)  
  **Predicted** If a RAAC school is put on the School Rebuilding Programme route, expect a Department for Education award notice (pre-construction services, main works, temporary works) that names the school within 730 days. Window closes 2026-02-07.  
  **Happened** 2025-05-09, 456 days later: Department for Education, King Ethelbert School - PCSA (con_27607). [cf:ocds-b5fd17-4744f6f1-4b31-4cfa-a3da-2b6a0d6e51c7](https://www.contractsfinder.service.gov.uk/Published/OCDS/Record/ocds-b5fd17-4744f6f1-4b31-4cfa-a3da-2b6a0d6e51c7)
- **Saw** 2024-02-08: East Tilbury Primary School, East Tilbury Primary School (Thurrock, Primary; list of 6 Sep 2023 (settings confirmed by 30 Aug 2023)); confirmed RAAC; removal route named on 8 Feb 2024: School Rebuilding Programme (URN138065). [source](https://www.gov.uk/government/publications/reinforced-autoclaved-aerated-concrete-raac-management-information)  
  **Predicted** If a RAAC school is put on the School Rebuilding Programme route, expect a Department for Education award notice (pre-construction services, main works, temporary works) that names the school within 730 days. Window closes 2026-02-07.  
  **Happened** 2024-09-20, 225 days later: Department For Education, East Tilbury Primary School - Main Works (con_25961). [cf:ocds-b5fd17-71b8d06f-9782-4229-ba55-ee89cadbabb2](https://www.contractsfinder.service.gov.uk/Published/OCDS/Record/ocds-b5fd17-71b8d06f-9782-4229-ba55-ee89cadbabb2)
- **Saw** 2024-02-08: Stowupland High School, Stowupland High School (Suffolk, Secondary; list of 19 Oct 2023 (confirmed by 16 Oct 2023)); confirmed RAAC; removal route named on 8 Feb 2024: School Rebuilding Programme (URN143362). [source](https://www.gov.uk/government/publications/reinforced-autoclaved-aerated-concrete-raac-management-information)  
  **Predicted** If a RAAC school is put on the School Rebuilding Programme route, expect a Department for Education award notice (pre-construction services, main works, temporary works) that names the school within 730 days. Window closes 2026-02-07.  
  **Happened** 2025-08-01, 540 days later: Department for Education, Stowupland High School-Intermediate Works (con_28191). [cf:ocds-b5fd17-c0be9b65-ebe7-43ae-839f-0bbd405bf641](https://www.contractsfinder.service.gov.uk/Published/OCDS/Record/ocds-b5fd17-c0be9b65-ebe7-43ae-839f-0bbd405bf641)
- **Saw** 2024-02-08: Parks Primary School, Parks Primary School (Leicester, Primary; list of 6 Sep 2023 (settings confirmed by 30 Aug 2023)); confirmed RAAC; removal route named on 8 Feb 2024: School Rebuilding Programme (URN120088). [source](https://www.gov.uk/government/publications/reinforced-autoclaved-aerated-concrete-raac-management-information)  
  **Predicted** If a RAAC school is put on the School Rebuilding Programme route, expect a Department for Education award notice (pre-construction services, main works, temporary works) that names the school within 730 days. Window closes 2026-02-07.  
  **Happened** 2024-08-14, 188 days later: Department For Education, Parks Primary School - Main Works (con_25807). [cf:ocds-b5fd17-e6e53584-210c-4e7f-96dc-a88bf33d81b9](https://www.contractsfinder.service.gov.uk/Published/OCDS/Record/ocds-b5fd17-e6e53584-210c-4e7f-96dc-a88bf33d81b9)
- **Saw** 2024-02-08: Baskerville School, Baskerville School (Birmingham, Not applicable; list of 19 Sep 2023 (confirmed by 14 Sep 2023)); confirmed RAAC; removal route named on 8 Feb 2024: School Rebuilding Programme (URN103606). [source](https://www.gov.uk/government/publications/reinforced-autoclaved-aerated-concrete-raac-management-information)  
  **Predicted** If a RAAC school is put on the School Rebuilding Programme route, expect a Department for Education award notice (pre-construction services, main works, temporary works) that names the school within 730 days. Window closes 2026-02-07.  
  **Happened** 2025-11-21, 652 days later: Department for Education, Baskerville School -Main works (con_29013). [cf:ocds-b5fd17-83979942-605b-4392-83a2-2f38c517ab68](https://www.contractsfinder.service.gov.uk/Published/OCDS/Record/ocds-b5fd17-83979942-605b-4392-83a2-2f38c517ab68)

Signals with no tender (false alarms): 2024-02-08 Thornleigh Salesian College (URN105264); 2024-02-08 Bispham Endowed Church of England Primary School (URN119411); 2024-02-08 St Columba's Catholic Primary School, Wallsend (URN148816).
Tenders with no signal (misses): [fts:ocds-h6vhtk-07c375](https://www.find-tender.service.gov.uk/Notice/111595-2026) 2026-11-25; [fts:ocds-h6vhtk-07c414](https://www.find-tender.service.gov.uk/Notice/111870-2026) 2026-11-25; [v:public_contracts_scotland:GB:NOV569437](None) 2026-11-24.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-26; plus lab/corpus_extra/w4sa-uk-dfe-notices.jsonl (4280 tenders). Thresholds: lab/bench.py, top of file.

# PARTIAL: Ireland: a school building project first shown at 'Stage 2b (Detailed Design)' in the Department of Education's monthly status list, then a works tender of the school itself

**Idea.** The Department of Education publishes the design stage of every large school building project about once a month. Stage 2b (detailed design) is the last stage before tender, so the first list that shows a project at 2b should be followed by the main works tender.
**Rule.** If a school project is first shown at Stage 2b (Detailed Design) in the Department's list, expect a works tender (CPV 45) published by that school within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Department of Education (Ireland), 'Current status of large scale projects being delivered under the school building programme'

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.55 (95% interval 0.83 to 2.88) over a baseline of 32%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 0.79 (95% interval 0.52 to 1.21) over a baseline of 58%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 144 in the file, 39 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 46%: 18 of 39 (95% interval 32% to 61%) |
| Baseline 1: same organisations, random days away from the signal's own window | 32% (organisation level; after the signal: 50%; n=30) |
| Baseline 2: matched organisations without the signal | 58% (59 control organisations) |
| Same organisations, same length of time just before the signal | 9.5% |
| Lift over random days | 1.55 (95% interval 0.83 to 2.88) |
| Lift over matched organisations | 0.79 (95% interval 0.52 to 1.21) |
| Lead time (signal to tender) | median 257.0 days; middle half 100.8 to 410.5; 83% at least 30 days ahead (n=18) |
| Real tenders in scope | 109; caught 62 (57%); missed 47 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 45 | 27% (12) | 25% (27 of 109) | 1.23 |
| balanced | 730 | 39 | 46% (18) | 57% (62 of 109) | 1.55 |
| wide | 1095 | 34 | 56% (19) | 79% (86 of 109) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 39 scoreable signals (need 30)
- PASS **hit rate**: 46%, 95% interval 32% to 61% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.55 (95% interval 0.83 to 2.88) over a baseline of 32%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.79 (95% interval 0.52 to 1.21) over a baseline of 58%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 257.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-04-30: before 56% (10 of 18), after 38% (8 of 21)

## Leakage
- Signals with any linked tender: 25. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (5.6%). Signals dated by an archive copy or an estimate: 144. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2022-04-30: before 56% (10 of 18), after 38% (8 of 21). Holds.

## Organisations
- 144 organisations in the signals, 47 found as buyers in the corpus (29 exact name, 13 by name inside name, 5 by key words, 0 by national id); 97 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-05-01: Ballinspittle NS, Ballinspittle NS (Cork, roll number 00467B): status 'Stage 2b (Detailed Design)' in the Department of Education list 'Current status of large scale projects' (previous list: s2a) (IE-LSP-00467B-2021-05-01). [source](https://web.archive.org/web/20210501053334/https://assets.gov.ie/100106/550d327e-96e4-41e5-b990-262a39d4be7c.pdf)  
  **Predicted** If a school project is first shown at Stage 2b (Detailed Design) in the Department's list, expect a works tender (CPV 45) published by that school within 730 days. Window closes 2023-05-01.  
  **Happened** 2022-07-06, 431 days later: Ballinspittle National School, Demolition of the existing school and construction of a new two-storey school and all associated site works.. [ted:363386-2022](https://ted.europa.eu/en/notice/-/detail/363386-2022)
- **Saw** 2021-12-24: Scoil Mhuire Moycullen, Scoil Mhuire, Moycullen (Galway, roll number 19529C): status 'Stage 2b (Detailed Design)' in the Department of Education list 'Current status of large scale projects' (previous list: s2a) (IE-LSP-19529C-2021-12-24). [source](https://web.archive.org/web/20211224184536/https://assets.gov.ie/100106/550d327e-96e4-41e5-b990-262a39d4be7c.pdf)  
  **Predicted** If a school project is first shown at Stage 2b (Detailed Design) in the Department's list, expect a works tender (CPV 45) published by that school within 730 days. Window closes 2023-12-24.  
  **Happened** 2022-07-29, 217 days later: Scoil Mhuire PS (Ballymore Eustace), Building Services (M&E) Engineering Services for Additional Accommodation at Scoil Mhuire, Ballymore Eustace, Co Kildare.. [ted:414482-2022](https://ted.europa.eu/en/notice/-/detail/414482-2022)
- **Saw** 2023-03-06: Scoil Íosa Ballina, Scoil Íosa, Ballina, Convent Hill, Co. Mayo (Mayo, roll number 20275E): status 'Stage 2b (Detailed Design)' in the Department of Education list 'Current status of large scale projects' (previous list: s2a) (IE-LSP-20275E-2023-03-06). [source](https://web.archive.org/web/20230306172740/https://assets.gov.ie/236734/ba92fba1-2d82-4781-b226-fc4f640f0276.pdf)  
  **Predicted** If a school project is first shown at Stage 2b (Detailed Design) in the Department's list, expect a works tender (CPV 45) published by that school within 730 days. Window closes 2025-03-05.  
  **Happened** 2023-03-15, 9 days later: Scoil Iosa (Ballina), Scoil Iosa, Ballina - Pre-qualification of Main Contractor regarding a major construction project.. [ted:155625-2023](https://ted.europa.eu/en/notice/-/detail/155625-2023)
- **Saw** 2023-11-14: St. Ita'S Special School Drogheda, St. Ita'S Special School, Drogheda (Louth, roll number 18936K): status 'Stage 2b (Detailed Design)' in the Department of Education list 'Current status of large scale projects' (previous list: not on the list) (IE-LSP-18936K-2023-11-14). [source](https://web.archive.org/web/20231114155436/https://assets.gov.ie/236734/ba92fba1-2d82-4781-b226-fc4f640f0276.pdf)  
  **Predicted** If a school project is first shown at Stage 2b (Detailed Design) in the Department's list, expect a works tender (CPV 45) published by that school within 730 days. Window closes 2025-11-13.  
  **Happened** 2024-12-09, 391 days later: St.Ita's Special School, New First Floor Extension to St Ita’s School at Shamrock Lodge, Drogheda, Co. Louth.. [ted:751412-2024](https://ted.europa.eu/en/notice/-/detail/751412-2024)
- **Saw** 2024-03-31: Coláiste Choilm Ballincollig, Coláiste Choilm, Ballincollig (Cork, roll number 71103K): status 'Stage 2b (Detailed Design)' in the Department of Education list 'Current status of large scale projects' (previous list: s2a) (IE-LSP-71103K-2024-03-31). [source](https://web.archive.org/web/20240331111245/https://assets.gov.ie/236734/ba92fba1-2d82-4781-b226-fc4f640f0276.pdf)  
  **Predicted** If a school project is first shown at Stage 2b (Detailed Design) in the Department's list, expect a works tender (CPV 45) published by that school within 730 days. Window closes 2026-03-31.  
  **Happened** 2024-07-03, 94 days later: Coláiste Choilm, Colaiste Choilm, Tullamore - Modular Building 2024. [ted:394707-2024](https://ted.europa.eu/en/notice/-/detail/394707-2024)

Signals with no tender (false alarms): 2021-03-26 St. Canice's National School (IE-LSP-19626A-2021-03-26); 2022-04-30 St. Kieran's College Kilkenny City (IE-LSP-61560J-2022-04-30); 2023-03-06 St Joseph's Secondary School Rochfortbridge (IE-LSP-63310T-2023-03-06).
Tenders with no signal (misses): [ted:790343-2026](https://ted.europa.eu/en/notice/-/detail/790343-2026) 2026-11-13; [ted:661412-2026](https://ted.europa.eu/en/notice/-/detail/661412-2026) 2026-09-25; [ted:576830-2026](https://ted.europa.eu/en/notice/-/detail/576830-2026) 2026-08-20.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

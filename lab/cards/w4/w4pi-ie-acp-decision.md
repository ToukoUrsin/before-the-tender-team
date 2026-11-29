# PARTIAL: Ireland: planning board approves a public body project or confirms its purchase order

**Idea.** The board approves the application or confirms the purchase order; the works tender follows.
**Rule.** If the Irish planning board approves a public body application or confirms its compulsory purchase order, expect the works tender (CPV 45) naming two of the same place names within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** An Coimisiún Pleanála (Irish planning board): weekly lists of new strategic infrastructure and local-authority cases, 2019 to 2026

**Verdict: PARTIAL.** fails: hit rate (12%, 95% interval 8.1% to 18% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.47 (95% interval 0.79 to 2.76) over a baseline of 9.0%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 285 in the file, 183 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 12%: 22 of 183 (95% interval 8.1% to 18%) |
| Baseline 1: same organisations, random days away from the signal's own window | 9.0% (organisation level; after the signal: 13%; n=156) |
| Baseline 2: matched organisations without the signal | 0% (34 control organisations) |
| Same organisations, same length of time just before the signal | 9.3% |
| Lift over random days | 1.47 (95% interval 0.79 to 2.76) |
| Lift over matched organisations | 45.00 (95% interval 2.75 to 736.34) |
| Lead time (signal to tender) | median 309.5 days; middle half 192.5 to 517.5; 96% at least 30 days ahead (n=22) |
| Real tenders in scope | 1761; caught 39 (2.2%); missed 1722 |
| Of those in Viran's dataset | 9 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 233 | 6.0% (14) | 1.1% (19 of 1761) | 1.34 |
| balanced | 730 | 183 | 12% (22) | 2.2% (39 of 1761) | 1.47 |
| wide | 1095 | 93 | 24% (22) | 3.2% (57 of 1761) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 183 scoreable signals (need 30)
- FAIL **hit rate**: 12%, 95% interval 8.1% to 18% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.47 (95% interval 0.79 to 2.76) over a baseline of 9.0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 45.00 (95% interval 2.75 to 736.34) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 285 of 285 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 309.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-04-10: before 12% (16 of 128), after 11% (6 of 55)

## Leakage
- Signals with any linked tender: 46. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 285. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-04-10: before 12% (16 of 128), after 11% (6 of 55). Holds.

## Organisations
- 35 organisations in the signals, 35 found as buyers in the corpus (35 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-07-28: Meath County Council, Local Authority Road CPO - Application: Townlands of Moathill, Townparks, Abbeyland South, Abbeyland and Windtown, Navan, Co. Meath — Local Distributor Road 4 Abbeyland Navan Compulsory Purchase Order (307478-DECISION). [source](https://www.pleanala.ie/en-ie/case/307478)  
  **Predicted** If the Irish planning board approves a public body application or confirms its compulsory purchase order, expect the works tender (CPV 45) naming two of the same place names within 730 days. Window closes 2023-07-28.  
  **Happened** 2022-11-02, 462 days later: Meath County Council, Local Distributor Road 4 (LDR4) Abbeylands Navan - Main Works Contract (Stage1-Shortlisting). [ted:605957-2022](https://ted.europa.eu/en/notice/-/detail/605957-2022)
- **Saw** 2023-10-16: Donegal County Council, L.A. Dev. - AA Application: Along the L2843, Maghera, Ardara Co. Donegal. — Replacement of Assaranca Bridge. (317294-DECISION). [source](https://www.pleanala.ie/en-ie/case/317294)  
  **Predicted** If the Irish planning board approves a public body application or confirms its compulsory purchase order, expect the works tender (CPV 45) naming two of the same place names within 730 days. Window closes 2025-10-15.  
  **Happened** 2024-04-23, 190 days later: Donegal County Council_1193, Donegal Co. Co. Replacement of Assaranca Bridge, Maghera, Ardara (Contract 5.0, 2024). [ted:240152-2024](https://ted.europa.eu/en/notice/-/detail/240152-2024)
- **Saw** 2024-01-09: Leitrim County Council, L.A. Dev. - AA Application: Hartley, Carrick on Shannon, Co. Leitrim — Demolition of existing Hartley bridge, reconstruction of a new bridge, construction of re-aligned L3400 local road ... (311772-DECISION). [source](https://www.pleanala.ie/en-ie/case/311772)  
  **Predicted** If the Irish planning board approves a public body application or confirms its compulsory purchase order, expect the works tender (CPV 45) naming two of the same place names within 730 days. Window closes 2026-01-08.  
  **Happened** 2025-07-16, 554 days later: Leitrim County Council_2136, Refurbishment and fitout of an existing building into a Community and Youth Arts Facility. [ted:463597-2025](https://ted.europa.eu/en/notice/-/detail/463597-2025)
- **Saw** 2024-02-15: Kildare County Council, Compulsory Acquisition Housing Act: Maynooth, County Kildare — Maynooth Eastern Ring Road Compulsory Purchase Order 2022 (315313-DECISION). [source](https://www.pleanala.ie/en-ie/case/315313)  
  **Predicted** If the Irish planning board approves a public body application or confirms its compulsory purchase order, expect the works tender (CPV 45) naming two of the same place names within 730 days. Window closes 2026-02-14.  
  **Happened** 2024-12-13, 302 days later: Kildare County Council_385, Maynooth Eastern Ring Road for Kildare County Council in association with the Housing Infrastructure Services Company. [ted:765496-2024](https://ted.europa.eu/en/notice/-/detail/765496-2024)
- **Saw** 2024-03-08: Meath County Council, L.A. Dev. - AA Application: within the townland of Athlumney, Navan, Co. Meath — Development at the former Spicer's Bakery (Registered Protected Structure), the Ramparts car park and Andy Brennan ... (315410-DECISION). [source](https://www.pleanala.ie/en-ie/case/315410)  
  **Predicted** If the Irish planning board approves a public body application or confirms its compulsory purchase order, expect the works tender (CPV 45) naming two of the same place names within 730 days. Window closes 2026-03-08.  
  **Happened** 2024-04-23, 46 days later: Meath County Council, Meath Co Co - MH-TRA-24-05 - Navan Town Scheme - Navan 2030 - Contract No.5. [ted:241223-2024](https://ted.europa.eu/en/notice/-/detail/241223-2024)

Signals with no tender (false alarms): 2021-12-09 Cork County Council (305442-DECISION); 2022-05-30 Wexford County Council (311943-DECISION); 2024-09-19 National Transport Authority (314988-DECISION).
Tenders with no signal (misses): [ted:826130-2026](https://ted.europa.eu/en/notice/-/detail/826130-2026) 2026-11-27; [ted:821480-2026](https://ted.europa.eu/en/notice/-/detail/821480-2026) 2026-11-26; [ted:823694-2026](https://ted.europa.eu/en/notice/-/detail/823694-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

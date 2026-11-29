# PARTIAL: Ireland: public body applies to the planning board for its own project

**Idea.** A council or State body must get the planning board to approve its own road, bridge, flood scheme, housing or water project; the works tender follows the application.
**Rule.** If an Irish council or State body lodges an application for its own development with the planning board, expect its works tender (CPV 45) naming two of the same place names within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** An Coimisiún Pleanála (Irish planning board): weekly lists of new strategic infrastructure and local-authority cases, 2019 to 2026

**Verdict: PARTIAL.** fails: hit rate (10%, 95% interval 6.2% to 16% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.19 (95% interval 0.54 to 2.61) over a baseline of 7.5%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 236 in the file, 160 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 10%: 16 of 160 (95% interval 6.2% to 16%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.5% (organisation level; after the signal: 9.0%; n=133) |
| Baseline 2: matched organisations without the signal | 0% (33 control organisations) |
| Same organisations, same length of time just before the signal | 2.7% |
| Lift over random days | 1.19 (95% interval 0.54 to 2.61) |
| Lift over matched organisations | 33.00 (95% interval 2.00 to 545.42) |
| Lead time (signal to tender) | median 309.5 days; middle half 236.2 to 444.2; 100% at least 30 days ahead (n=16) |
| Real tenders in scope | 1904; caught 31 (1.6%); missed 1873 |
| Of those in Viran's dataset | 9 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 193 | 5.7% (11) | 0.8% (15 of 1904) | 1.34 |
| balanced | 730 | 160 | 10% (16) | 1.6% (31 of 1904) | 1.19 |
| wide | 1095 | 132 | 14% (19) | 2.2% (42 of 1904) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 160 scoreable signals (need 30)
- FAIL **hit rate**: 10%, 95% interval 6.2% to 16% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.19 (95% interval 0.54 to 2.61) over a baseline of 7.5%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 33.00 (95% interval 2.00 to 545.42) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 236 of 236 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 309.5 days (need 30)
- PASS **holds after the cut date**: cut 2023-08-19: before 11% (13 of 114), after 6.5% (3 of 46)

## Leakage
- Signals with any linked tender: 34. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 236. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-08-19: before 11% (13 of 114), after 6.5% (3 of 46). Holds.

## Organisations
- 37 organisations in the signals, 37 found as buyers in the corpus (37 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-05-21: National Transport Authority, LA Road Dev - Application: Co. Dublin — BusConnects Belfield/Blackrock to City Centre Core Bus Corridor Scheme (313509-APPLICATION). [source](https://www.pleanala.ie/en-ie/case/313509)  
  **Predicted** If an Irish council or State body lodges an application for its own development with the planning board, expect its works tender (CPV 45) naming two of the same place names within 730 days. Window closes 2024-05-20.  
  **Happened** 2023-03-24, 307 days later: National Transport Authority, Pavement Condition Survey Contract for BusConnects Infrastructure Dublin. [ted:179376-2023](https://ted.europa.eu/en/notice/-/detail/179376-2023)
- **Saw** 2022-06-25: Donegal County Council, L.A. Dev. - AA Application: Lifford Common, Lifford County Donegal. — Recreational facility to including 2 sports pitches with floodlighting and car parking and infrastructure works to ... (313755-APPLICATION). [source](https://www.pleanala.ie/en-ie/case/313755)  
  **Predicted** If an Irish council or State body lodges an application for its own development with the planning board, expect its works tender (CPV 45) naming two of the same place names within 730 days. Window closes 2024-06-24.  
  **Happened** 2023-09-04, 436 days later: Donegal County Council_1193, The Common, Lifford Multi-Use Park. [ted:531629-2023](https://ted.europa.eu/en/notice/-/detail/531629-2023)
- **Saw** 2022-11-26: Iarnród Éireann, Railway Order Application: Glounthaune to Midleton, Co. Cork — Railway (Glounthaune to Midleton Twin Track) Order 2022 (315087-APPLICATION). [source](https://www.pleanala.ie/en-ie/case/315087)  
  **Predicted** If an Irish council or State body lodges an application for its own development with the planning board, expect its works tender (CPV 45) naming two of the same place names within 730 days. Window closes 2024-11-25.  
  **Happened** 2023-02-17, 83 days later: Iarnród Eireann-Irish Rail, Glounthuane to Midleton Twin Track Construction. [ted:103270-2023](https://ted.europa.eu/en/notice/-/detail/103270-2023)
- **Saw** 2023-01-07: Meath County Council, L.A. Dev. - AA Application: within the townland of Athlumney, Navan, Co. Meath — Development at the former Spicer's Bakery (Registered Protected Structure), the Ramparts car park and Andy Brennan ... (315410-APPLICATION). [source](https://www.pleanala.ie/en-ie/case/315410)  
  **Predicted** If an Irish council or State body lodges an application for its own development with the planning board, expect its works tender (CPV 45) naming two of the same place names within 730 days. Window closes 2025-01-06.  
  **Happened** 2024-04-23, 472 days later: Meath County Council, Meath Co Co - MH-TRA-24-05 - Navan Town Scheme - Navan 2030 - Contract No.5. [ted:241223-2024](https://ted.europa.eu/en/notice/-/detail/241223-2024)
- **Saw** 2023-12-16: Land Development Agency, LA Non Road Dev - Application: Lands at Park West Avenue, Cherry Orchard Dublin 10. Bound by Cloverhill Road to the north, Ced... — Proposed construction of a residential led mixed use scheme across 16 blocks within 9 buildings ranging in height f... (318607-APPLICATION). [source](https://www.pleanala.ie/en-ie/case/318607)  
  **Predicted** If an Irish council or State body lodges an application for its own development with the planning board, expect its works tender (CPV 45) naming two of the same place names within 730 days. Window closes 2025-12-15.  
  **Happened** 2024-07-16, 213 days later: The Land Development Agency, Design and Construction of Cherry Orchard Point Phase 1A. [ted:424119-2024](https://ted.europa.eu/en/notice/-/detail/424119-2024)

Signals with no tender (false alarms): 2021-03-20 Mayo County Council (309603-APPLICATION); 2022-06-11 Mayo County Council (313681-APPLICATION); 2023-08-12 National Transport Authority (317679-APPLICATION).
Tenders with no signal (misses): [ted:826130-2026](https://ted.europa.eu/en/notice/-/detail/826130-2026) 2026-11-27; [ted:821480-2026](https://ted.europa.eu/en/notice/-/detail/821480-2026) 2026-11-26; [ted:823694-2026](https://ted.europa.eu/en/notice/-/detail/823694-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

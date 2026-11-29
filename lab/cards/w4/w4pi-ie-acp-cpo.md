# PARTIAL: Ireland: compulsory purchase order sent to the planning board

**Idea.** A council sends a compulsory purchase order for land to the planning board for confirmation; the works tender for the scheme follows.
**Rule.** If an Irish council or State body submits a compulsory purchase order to the planning board, expect its works tender (CPV 45) naming two of the same place names within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** An Coimisiún Pleanála (Irish planning board): weekly lists of new strategic infrastructure and local-authority cases, 2019 to 2026

**Verdict: PARTIAL.** fails: hit rate (7.6%, 95% interval 4.5% to 12% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.17 (95% interval 0.52 to 2.65) over a baseline of 7.1%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2023-08-19: before 9.8% (12 of 123), after 2.0% (1 of 49))

| | |
|---|---|
| Signals | 401 in the file, 172 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 7.6%: 13 of 172 (95% interval 4.5% to 12%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.1% (organisation level; after the signal: 8.4%; n=131) |
| Baseline 2: matched organisations without the signal | 0% (35 control organisations) |
| Same organisations, same length of time just before the signal | 1.3% |
| Lift over random days | 1.17 (95% interval 0.52 to 2.65) |
| Lift over matched organisations | 27.00 (95% interval 1.62 to 450.65) |
| Lead time (signal to tender) | median 395.0 days; middle half 312.0 to 557.0; 100% at least 30 days ahead (n=13) |
| Real tenders in scope | 1610; caught 23 (1.4%); missed 1587 |
| Of those in Viran's dataset | 8 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 220 | 2.3% (5) | 0.7% (11 of 1610) | 0.88 |
| balanced | 730 | 172 | 7.6% (13) | 1.4% (23 of 1610) | 1.17 |
| wide | 1095 | 132 | 11% (15) | 1.9% (31 of 1610) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 172 scoreable signals (need 30)
- FAIL **hit rate**: 7.6%, 95% interval 4.5% to 12% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.17 (95% interval 0.52 to 2.65) over a baseline of 7.1%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 27.00 (95% interval 1.62 to 450.65) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 401 of 401 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 395.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-08-19: before 9.8% (12 of 123), after 2.0% (1 of 49)

## Leakage
- Signals with any linked tender: 36. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 401. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-08-19: before 9.8% (12 of 123), after 2.0% (1 of 49). Does not hold.

## Organisations
- 31 organisations in the signals, 31 found as buyers in the corpus (31 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-04-24: Meath County Council, Compulsory Acquisition Housing Act: Abbeylands, Navan, Co. Meath. — Meath County Council Compulsory Purchase Order (No. 1) 2021 - Corporate Services - Pathway between L3409-58 Rathold... (309912-CPO). [source](https://www.pleanala.ie/en-ie/case/309912)  
  **Predicted** If an Irish council or State body submits a compulsory purchase order to the planning board, expect its works tender (CPV 45) naming two of the same place names within 730 days. Window closes 2023-04-24.  
  **Happened** 2022-11-02, 557 days later: Meath County Council, Local Distributor Road 4 (LDR4) Abbeylands Navan - Main Works Contract (Stage1-Shortlisting). [ted:605957-2022](https://ted.europa.eu/en/notice/-/detail/605957-2022)
- **Saw** 2021-06-05: Cork City Council, Compulsory Acquisition Housing Act: Grange Road to Tramore Valley Park, Cork. — Cork City Council - Grange Road to Tramore Valley Park Pedestrian and Cycle Link, Acquisition Order No. 2 of 2021. (310291-CPO). [source](https://www.pleanala.ie/en-ie/case/310291)  
  **Predicted** If an Irish council or State body submits a compulsory purchase order to the planning board, expect its works tender (CPV 45) naming two of the same place names within 730 days. Window closes 2023-06-05.  
  **Happened** 2021-10-08, 125 days later: Cork City Council, Grange Road to Tramore Valley Pedestrian and Cycle Link. [ted:507275-2021](https://ted.europa.eu/en/notice/-/detail/507275-2021)
- **Saw** 2021-10-02: Louth County Council, Compulsory Acquisition Housing Act: Carlingford, Co. Louth — Louth County Council, Carlingford Lough Greenway, Omeath to Border, Compulsory Purchase Order, 2021 (311409-CPO). [source](https://www.pleanala.ie/en-ie/case/311409)  
  **Predicted** If an Irish council or State body submits a compulsory purchase order to the planning board, expect its works tender (CPV 45) naming two of the same place names within 730 days. Window closes 2023-10-02.  
  **Happened** 2023-05-16, 591 days later: Louth County Council, Louth County Council Carlingford Lough Greenway Project - Section 1 & 2. [ted:290606-2023](https://ted.europa.eu/en/notice/-/detail/290606-2023)
- **Saw** 2023-05-06: Westmeath County Council, Compulsory Acquisition Housing Act: Saunders Bridge, Ballinderry, Mullingar, Co. Westmeath — Westmeath Compulsory Purchase Order (No.1) Order, 2023 Pedestrian and Cycle Bridge (316286-CPO). [source](https://www.pleanala.ie/en-ie/case/316286)  
  **Predicted** If an Irish council or State body submits a compulsory purchase order to the planning board, expect its works tender (CPV 45) naming two of the same place names within 730 days. Window closes 2025-05-05.  
  **Happened** 2024-06-04, 395 days later: Westmeath County Council, Saunders Pedestrian/Cycle Bridge , Mullingar. [ted:327975-2024](https://ted.europa.eu/en/notice/-/detail/327975-2024)
- **Saw** 2024-06-22: Waterford City and County Council, Compulsory Acquisition Housing Act: Dungarvan, County Waterford — Waterford City & County Council, Dungarvan Landfill, Co. Waterford, Waterford Compulsory Purchase Order 2024 No. 1 (319868-CPO). [source](https://www.pleanala.ie/en-ie/case/319868)  
  **Predicted** If an Irish council or State body submits a compulsory purchase order to the planning board, expect its works tender (CPV 45) naming two of the same place names within 730 days. Window closes 2026-06-22.  
  **Happened** 2025-04-30, 312 days later: Waterford City and County Council_103683, WCCC25 246 Environmental Consultancy Services WCCC closed landfills. [ted:279843-2025](https://ted.europa.eu/en/notice/-/detail/279843-2025)

Signals with no tender (false alarms): 2021-01-23 Donegal County Council (309123-CPO); 2022-05-07 Wicklow County Council (313373-CPO); 2023-08-12 National Transport Authority (317682-CPO).
Tenders with no signal (misses): [ted:826130-2026](https://ted.europa.eu/en/notice/-/detail/826130-2026) 2026-11-27; [ted:821480-2026](https://ted.europa.eu/en/notice/-/detail/821480-2026) 2026-11-26; [ted:823694-2026](https://ted.europa.eu/en/notice/-/detail/823694-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

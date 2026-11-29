# PARTIAL: Ireland: planning board approval, then the design and supervision tender

**Idea.** After approval the body buys detailed design, archaeology and supervision services.
**Rule.** If the Irish planning board approves a public body application or confirms its compulsory purchase order, expect an engineering or architectural services tender (CPV 71) naming two of the same place names within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** An Coimisiún Pleanála (Irish planning board): weekly lists of new strategic infrastructure and local-authority cases, 2019 to 2026

**Verdict: PARTIAL.** fails: hit rate (11%, 95% interval 7.2% to 16% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.91 (95% interval 0.91 to 4.03) over a baseline of 5.8%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 285 in the file, 183 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 11%: 20 of 183 (95% interval 7.2% to 16%) |
| Baseline 1: same organisations, random days away from the signal's own window | 5.8% (organisation level; after the signal: 11%; n=158) |
| Baseline 2: matched organisations without the signal | 0% (35 control organisations) |
| Same organisations, same length of time just before the signal | 7.6% |
| Lift over random days | 1.91 (95% interval 0.91 to 4.03) |
| Lift over matched organisations | 41.00 (95% interval 2.50 to 672.89) |
| Lead time (signal to tender) | median 251.0 days; middle half 174.5 to 351.0; 100% at least 30 days ahead (n=20) |
| Real tenders in scope | 1798; caught 34 (1.9%); missed 1764 |
| Of those in Viran's dataset | 4 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 233 | 8.2% (19) | 1.5% (26 of 1798) | 1.87 |
| balanced | 730 | 183 | 11% (20) | 1.9% (34 of 1798) | 1.91 |
| wide | 1095 | 93 | 17% (16) | 2.8% (50 of 1798) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 183 scoreable signals (need 30)
- FAIL **hit rate**: 11%, 95% interval 7.2% to 16% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.91 (95% interval 0.91 to 4.03) over a baseline of 5.8%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 41.00 (95% interval 2.50 to 672.89) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 285 of 285 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 251.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-04-10: before 10% (13 of 128), after 13% (7 of 55)

## Leakage
- Signals with any linked tender: 49. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 285. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-04-10: before 10% (13 of 128), after 13% (7 of 55). Holds.

## Organisations
- 35 organisations in the signals, 35 found as buyers in the corpus (35 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-06-09: EirGrid, Electricity Development Application: Townlands of Ballynanelagh, Ballyadam and other various townlands, County Cork. — Proposed development of that portion of an electricity transmission interconnector (Celtic Interconnector) to be co... (310798-DECISION). [source](https://www.pleanala.ie/en-ie/case/310798)  
  **Predicted** If the Irish planning board approves a public body application or confirms its compulsory purchase order, expect an engineering or architectural services tender (CPV 71) naming two of the same place names within 730 days. Window closes 2024-06-08.  
  **Happened** 2023-07-05, 391 days later: EirGrid plc, ENQEIR830 - Project Assurance Services for Celtic Interconnector Project. [ted:403986-2023](https://ted.europa.eu/en/notice/-/detail/403986-2023)
- **Saw** 2022-11-07: Galway County Council, L.A. Dev. - AA Application: Within the townlands of Milltown, Cartron, Gortnaloura, Clonacross, Drum, Curraghderry and Gort... — N17 Milltown to Gortnagunned Realignment Scheme (312379-DECISION). [source](https://www.pleanala.ie/en-ie/case/312379)  
  **Predicted** If the Irish planning board approves a public body application or confirms its compulsory purchase order, expect an engineering or architectural services tender (CPV 71) naming two of the same place names within 730 days. Window closes 2024-11-06.  
  **Happened** 2023-06-30, 235 days later: Galway County Council, Archaeological Consultancy Services Contract Stages (i) to (iv) on the N17 Milltown to Gortnagunned Road Scheme, Co. Galway and Role of Project Supervisor for Construction Stage (PSCS). [ted:389447-2023](https://ted.europa.eu/en/notice/-/detail/389447-2023)
- **Saw** 2024-01-29: National Transport Authority, LA Road Dev - Application: County Dublin — BusConnects Clongriffin to City Centre Core Bus Corridor Scheme (313182-DECISION). [source](https://www.pleanala.ie/en-ie/case/313182)  
  **Predicted** If the Irish planning board approves a public body application or confirms its compulsory purchase order, expect an engineering or architectural services tender (CPV 71) naming two of the same place names within 730 days. Window closes 2026-01-28.  
  **Happened** 2025-01-09, 346 days later: National Transport Authority_1149, Provision of Sound Baseline Surveys for BusConnects Infrastructure Dublin. [ted:11490-2025](https://ted.europa.eu/en/notice/-/detail/11490-2025)
- **Saw** 2024-03-05: Donegal County Council, L.A. Dev. - AA Application: In the townlands of Mully, Greenans, Lacklea, Edenfinreagh and Tangaveane between 6.5km and 9km... — Maintenance works to restore three bridges; Lacklea West Bridge (McDevitt’s), Lacklea East Bridge (Greenan’s) & Ede... (313274-DECISION). [source](https://www.pleanala.ie/en-ie/case/313274)  
  **Predicted** If the Irish planning board approves a public body application or confirms its compulsory purchase order, expect an engineering or architectural services tender (CPV 71) naming two of the same place names within 730 days. Window closes 2026-03-05.  
  **Happened** 2024-05-29, 85 days later: Donegal County Council_1193, Donegal Co. Co. Ecology Services required at two sites; for the proposed replacement of Assaranaca Bridge, Maghera, Ardara and for proposed restorative works of Lacklea Bridge, Greenans, Glenties. [ted:316825-2024](https://ted.europa.eu/en/notice/-/detail/316825-2024)
- **Saw** 2024-05-09: Sligo County Council, L.A. Dev. - AA Application: Rosses Point, Co. Sligo — Proposed development of a facility for water sports activities, requisite external works including provision of acc... (317534-DECISION). [source](https://www.pleanala.ie/en-ie/case/317534)  
  **Predicted** If the Irish planning board approves a public body application or confirms its compulsory purchase order, expect an engineering or architectural services tender (CPV 71) naming two of the same place names within 730 days. Window closes 2026-05-09.  
  **Happened** 2024-10-29, 173 days later: Sligo County Council, *Design Team Services for the delivery of 2 no. proposed Facility Centres for Water Sports Activities at Enniscrone and Rosses Point, Co. Sligo.. [ted:656057-2024](https://ted.europa.eu/en/notice/-/detail/656057-2024)

Signals with no tender (false alarms): 2021-12-09 Cork County Council (305442-DECISION); 2022-04-29 Sligo County Council (311863-DECISION); 2024-04-02 Kildare County Council (315229-DECISION).
Tenders with no signal (misses): [ted:823103-2026](https://ted.europa.eu/en/notice/-/detail/823103-2026) 2026-11-26; [ted:823694-2026](https://ted.europa.eu/en/notice/-/detail/823694-2026) 2026-11-26; [ted:823727-2026](https://ted.europa.eu/en/notice/-/detail/823727-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

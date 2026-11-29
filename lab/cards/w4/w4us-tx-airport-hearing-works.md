# PROVEN: Texas: hearing project list -> TxDOT Aviation Notice to Bidders (construction) (airport as buyer)

**Idea.** The state lists the money for each small airport in public, by name, before TxDOT Aviation advertises the construction job for that airport.
**Rule.** When the project list of the TxDOT Aviation public hearing notice (or, where that list cannot be dated, the commission minute order) names construction-type improvements at a general-aviation airport, expect TxDOT Aviation's Notice to Bidders (construction) for that airport on the Texas ESBD within 365 days; a weather-station row counts only with a weather-station notice (AW in the number), a layout-plan or master-plan row only with an AL or MP notice, an engineering row only with a district-numbered RFQ.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TxDOT Aviation public hearing project lists and Texas Transportation Commission minute orders, Aviation item, Exhibit A

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 189 in the file, 123 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 47%: 58 of 123 (95% interval 39% to 56%) |
| Baseline 1: same organisations, random days away from the signal's own window | 8.8% (organisation level; after the signal: 47%; n=123) |
| Baseline 2: matched organisations without the signal | 7.8% (11 control organisations) |
| Same organisations, same length of time just before the signal | 13% |
| Lift over random days | 5.15 (95% interval 2.87 to 9.25) |
| Lift over matched organisations | 5.79 (95% interval 3.12 to 10.76) |
| Lead time (signal to tender) | median 109.5 days; middle half 45.5 to 191.0; 88% at least 30 days ahead (n=58) |
| Real tenders in scope | 93; caught 72 (77%); missed 21 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 134 | 36% (48) | 56% (52 of 93) | 6.30 |
| balanced | 365 | 123 | 47% (58) | 77% (72 of 93) | 5.15 |
| wide | 540 | 113 | 54% (61) | 85% (79 of 93) | 5.59 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 123 scoreable signals (need 30)
- PASS **hit rate**: 47%, 95% interval 39% to 56% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 5.15 (95% interval 2.87 to 9.25) over a baseline of 8.8%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 5.79 (95% interval 3.12 to 10.76) over a baseline of 7.8%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 9 of 189 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 109.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-11-01: before 44% (39 of 88), after 54% (19 of 35)

## Leakage
- Signals with any linked tender: 87. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 3 (5.2%). Signals dated by an archive copy or an estimate: 9. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-11-01: before 44% (39 of 88), after 54% (19 of 35). Holds.

## Organisations
- 130 organisations in the signals, 94 found as buyers in the corpus (94 exact name, 0 by name inside name, 0 by key words, 0 by national id); 36 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-06-29: TXAVADDSN: Addison Municipal (airport sponsor; notice placed by TxDOT Aviation as agent), Addison: Taxiway/Road Addison Improvements (total USD 8350000); minute order 116494 of 2023-06-29 (MO116494-31). [source](https://ftp.txdot.gov/pub/txdot/commission/2023/0629/9.pdf)  
  **Predicted** When the project list of the TxDOT Aviation public hearing notice (or, where that list cannot be dated, the commission minute order) names construction-type improvements at a general-aviation airport, expect TxDOT Aviation's Notice to Bidders (construction) for that airport on the Texas ESBD within 365 days; a weather-station row counts only with a weather-station notice (AW in the number), a layout-plan or master-plan row only with an AL or MP notice, an engineering row only with a district-numbered RFQ. Window closes 2024-06-28.  
  **Happened** 2023-07-20, 21 days later: TXAVADDSN: Addison Municipal (airport sponsor; notice placed by TxDOT Aviation as agent), NTB2318ADDSN00030 TxDOT Aviation Division - Addenda: Addison Municipal Airport. [esbd:NTB2318ADDSN00030](https://www.txsmartbuy.gov/esbd/NTB2318ADDSN00030)
- **Saw** 2023-08-09: TXAVTAYLR: Taylor Municipal Airport (airport sponsor; notice placed by TxDOT Aviation as agent), Taylor Municipal / Taylor: Pavement Improvements (total USD 3000000); minute order 116557 of 2023-09-28; first listed in the project list of the public hearing of 2023-08-25 (MO116557-49). [source](https://ftp.txdot.gov/pub/txdot/get-involved/avn/082523/082523-funding.pdf)  
  **Predicted** When the project list of the TxDOT Aviation public hearing notice (or, where that list cannot be dated, the commission minute order) names construction-type improvements at a general-aviation airport, expect TxDOT Aviation's Notice to Bidders (construction) for that airport on the Texas ESBD within 365 days; a weather-station row counts only with a weather-station notice (AW in the number), a layout-plan or master-plan row only with an AL or MP notice, an engineering row only with a district-numbered RFQ. Window closes 2024-08-08.  
  **Happened** 2024-02-16, 191 days later: TXAVTAYLR: Taylor Municipal Airport (airport sponsor; notice placed by TxDOT Aviation as agent), NTB2414TAYLR00035 TxDOT Aviation Division - Addenda: Taylor Municipal Airport. [esbd:NTB2414TAYLR00035](https://www.txsmartbuy.gov/esbd/NTB2414TAYLR00035)
- **Saw** 2024-04-11: TXAVKILEN: Skylark Field Airport (airport sponsor; notice placed by TxDOT Aviation as agent), Skylark Field: Terminal Building Killeen Construction (total USD 2778947); minute order 116700 of 2024-05-23; first listed in the project list of the public hearing of 2024-04-30 (MO116700-90). [source](https://ftp.txdot.gov/pub/txdot/get-involved/avn/043024/043024-funding.pdf)  
  **Predicted** When the project list of the TxDOT Aviation public hearing notice (or, where that list cannot be dated, the commission minute order) names construction-type improvements at a general-aviation airport, expect TxDOT Aviation's Notice to Bidders (construction) for that airport on the Texas ESBD within 365 days; a weather-station row counts only with a weather-station notice (AW in the number), a layout-plan or master-plan row only with an AL or MP notice, an engineering row only with a district-numbered RFQ. Window closes 2025-04-11.  
  **Happened** 2025-01-15, 279 days later: TXAVKILEN: Skylark Field Airport (airport sponsor; notice placed by TxDOT Aviation as agent), NTB2409KILEN00037 TxDOT Aviation Division- Notice to Bidders: Skylark Field Airport. [esbd:NTB2409KILEN00037](https://www.txsmartbuy.gov/esbd/NTB2409KILEN00037)
- **Saw** 2025-05-13: TXAVYOKUM: Yoakum Municipal Airport (airport sponsor; notice placed by TxDOT Aviation as agent), Yoakum Municipal / Yoakum: Pavement Improvements (total USD 2420000); minute order 116957 of 2025-06-20; first listed in the project list of the public hearing of 2025-05-23 (MO116957-149). [source](https://ftp.txdot.gov/pub/txdot/get-involved/avn/052325/052325-funding-amounts.pdf)  
  **Predicted** When the project list of the TxDOT Aviation public hearing notice (or, where that list cannot be dated, the commission minute order) names construction-type improvements at a general-aviation airport, expect TxDOT Aviation's Notice to Bidders (construction) for that airport on the Texas ESBD within 365 days; a weather-station row counts only with a weather-station notice (AW in the number), a layout-plan or master-plan row only with an AL or MP notice, an engineering row only with a district-numbered RFQ. Window closes 2026-05-13.  
  **Happened** 2025-08-29, 108 days later: TXAVYOKUM: Yoakum Municipal Airport (airport sponsor; notice placed by TxDOT Aviation as agent), NTB2513YOKUM00051 TxDOT Aviation Division- Notice to Bidders: Yoakum Municipal Airport. [esbd:NTB2513YOKUM00051](https://www.txsmartbuy.gov/esbd/NTB2513YOKUM00051)
- **Saw** 2025-05-13: TXAVPRSDO: Presidio Lely International Airport (airport sponsor; notice placed by TxDOT Aviation as agent), Presidio Lely International / Presidio: Electrical Improvements (total USD 250000); minute order 116957 of 2025-06-20; first listed in the project list of the public hearing of 2025-05-23 (MO116957-145). [source](https://ftp.txdot.gov/pub/txdot/get-involved/avn/052325/052325-funding-amounts.pdf)  
  **Predicted** When the project list of the TxDOT Aviation public hearing notice (or, where that list cannot be dated, the commission minute order) names construction-type improvements at a general-aviation airport, expect TxDOT Aviation's Notice to Bidders (construction) for that airport on the Texas ESBD within 365 days; a weather-station row counts only with a weather-station notice (AW in the number), a layout-plan or master-plan row only with an AL or MP notice, an engineering row only with a district-numbered RFQ. Window closes 2026-05-13.  
  **Happened** 2025-06-26, 44 days later: TXAVPRSDO: Presidio Lely International Airport (airport sponsor; notice placed by TxDOT Aviation as agent), NTB2424PRSDO00040 TxDOT Aviation Division- Notice to Bidders: Presidio Lely International Airport. [esbd:NTB2424PRSDO00040](https://www.txsmartbuy.gov/esbd/NTB2424PRSDO00040)

Signals with no tender (false alarms): 2022-09-16 TXAVCLFTN: Clifton Municipal/Isenhower (airport sponsor; notice placed by TxDOT Aviation as agent) (MO116351-7); 2023-11-16 TXAVALNTA: Hall-Miller Municipal Airport (airport sponsor; notice placed by TxDOT Aviation as agent) (MO116600-59); 2024-07-03 TXAVENNIS: Ennis Municipal Airport (airport sponsor; notice placed by TxDOT Aviation as agent) (MO116758-100).
Tenders with no signal (misses): [esbd:NTB2425MEMPH00074](https://www.txsmartbuy.gov/esbd/NTB2425MEMPH00074) 2026-10-13; [esbd:NTB2517CALDW00071](https://www.txsmartbuy.gov/esbd/NTB2517CALDW00071) 2026-09-17; [esbd:NTB2521ZAPAT00053](https://www.txsmartbuy.gov/esbd/NTB2521ZAPAT00053) 2026-08-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-09-01 to 2026-11-24; plus lab/corpus_extra/w4us-tx-esbd-airport.jsonl (12711 tenders). Thresholds: lab/bench.py, top of file.

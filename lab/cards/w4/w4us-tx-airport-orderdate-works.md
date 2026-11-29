# PROVEN: Texas: commission minute order -> TxDOT Aviation Notice to Bidders (construction) (airport as buyer)

**Idea.** The state lists the money for each small airport in public, by name, before TxDOT Aviation advertises the construction job for that airport.
**Rule.** When the Texas Transportation Commission's monthly aviation minute order (Exhibit A) names construction-type improvements at a general-aviation airport, expect TxDOT Aviation's Notice to Bidders (construction) for that airport on the Texas ESBD within 365 days; a weather-station row counts only with a weather-station notice (AW in the number), a layout-plan or master-plan row only with an AL or MP notice, an engineering row only with a district-numbered RFQ.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Texas Transportation Commission minute orders, Aviation item, Exhibit A

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 189 in the file, 122 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 39%: 48 of 122 (95% interval 31% to 48%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.8% (organisation level; after the signal: 39%; n=122) |
| Baseline 2: matched organisations without the signal | 5.2% (11 control organisations) |
| Same organisations, same length of time just before the signal | 16% |
| Lift over random days | 5.55 (95% interval 2.82 to 10.90) |
| Lift over matched organisations | 7.03 (95% interval 3.30 to 14.99) |
| Lead time (signal to tender) | median 100.5 days; middle half 50.8 to 204.0; 83% at least 30 days ahead (n=48) |
| Real tenders in scope | 93; caught 60 (65%); missed 33 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 134 | 31% (41) | 46% (43 of 93) | 5.57 |
| balanced | 365 | 122 | 39% (48) | 65% (60 of 93) | 5.55 |
| wide | 540 | 104 | 44% (46) | 75% (70 of 93) | 4.41 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 122 scoreable signals (need 30)
- PASS **hit rate**: 39%, 95% interval 31% to 48% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 5.55 (95% interval 2.82 to 10.90) over a baseline of 6.8%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 7.03 (95% interval 3.30 to 14.99) over a baseline of 5.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 49 of 189 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 100.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-11-19: before 34% (29 of 85), after 51% (19 of 37)

## Leakage
- Signals with any linked tender: 76. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (4.2%). Signals dated by an archive copy or an estimate: 49. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-11-19: before 34% (29 of 85), after 51% (19 of 37). Holds.

## Organisations
- 130 organisations in the signals, 94 found as buyers in the corpus (94 exact name, 0 by name inside name, 0 by key words, 0 by national id); 36 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-04-28: TXAVWINKL: Winkler County Airport (airport sponsor; notice placed by TxDOT Aviation as agent), Winkler County / Winkler County: Electrical Improvements (total USD 1225000); minute order 116469 of 2023-04-27 (MO116469-30). [source](https://ftp.txdot.gov/pub/txdot/commission/2023/0427/5.pdf)  
  **Predicted** When the Texas Transportation Commission's monthly aviation minute order (Exhibit A) names construction-type improvements at a general-aviation airport, expect TxDOT Aviation's Notice to Bidders (construction) for that airport on the Texas ESBD within 365 days; a weather-station row counts only with a weather-station notice (AW in the number), a layout-plan or master-plan row only with an AL or MP notice, an engineering row only with a district-numbered RFQ. Window closes 2024-04-27.  
  **Happened** 2023-05-16, 18 days later: TXAVWINKL: Winkler County Airport (airport sponsor; notice placed by TxDOT Aviation as agent), NTB2306WINKL00024 TxDOT Aviation Division - Addenda: Winkler County Airport. [esbd:NTB2306WINKL00024](https://www.txsmartbuy.gov/esbd/NTB2306WINKL00024)
- **Saw** 2023-09-29: TXAVMCKNY: McKinney National Airport (airport sponsor; notice placed by TxDOT Aviation as agent), McKinney National: Design and Construction of a McKinney hangar facility (total USD 5555555); minute order 116557 of 2023-09-28 (MO116557-46). [source](https://ftp.txdot.gov/pub/txdot/commission/2023/0928/07c.pdf)  
  **Predicted** When the Texas Transportation Commission's monthly aviation minute order (Exhibit A) names construction-type improvements at a general-aviation airport, expect TxDOT Aviation's Notice to Bidders (construction) for that airport on the Texas ESBD within 365 days; a weather-station row counts only with a weather-station notice (AW in the number), a layout-plan or master-plan row only with an AL or MP notice, an engineering row only with a district-numbered RFQ. Window closes 2024-09-28.  
  **Happened** 2024-04-19, 203 days later: TXAVMCKNY: McKinney National Airport (airport sponsor; notice placed by TxDOT Aviation as agent), NTB2418MCKNY00009 TxDOT Aviation Division- Notice to Bidders: McKinney National Airport. [esbd:NTB2418MCKNY00009](https://www.txsmartbuy.gov/esbd/NTB2418MCKNY00009)
- **Saw** 2024-11-19: TXAVPLNVW: Hale County Airport (airport sponsor; notice placed by TxDOT Aviation as agent), Hale County: Replace Automated Weather Plainview System (total USD 150000); minute order 116813 of 2024-10-31 (MO116813-116). [source](https://www.txdot.gov/content/dam/docs/commission/2024/1031/5.pdf)  
  **Predicted** When the Texas Transportation Commission's monthly aviation minute order (Exhibit A) names construction-type improvements at a general-aviation airport, expect TxDOT Aviation's Notice to Bidders (construction) for that airport on the Texas ESBD within 365 days; a weather-station row counts only with a weather-station notice (AW in the number), a layout-plan or master-plan row only with an AL or MP notice, an engineering row only with a district-numbered RFQ. Window closes 2025-11-19.  
  **Happened** 2025-07-29, 252 days later: TXAVPLNVW: Hale County Airport (airport sponsor; notice placed by TxDOT Aviation as agent), NTB25AWPLNVW00011 TxDOT Aviation Division- Notice to Bidders: Hale County Airport. [esbd:NTB25AWPLNVW00011](https://www.txsmartbuy.gov/esbd/NTB25AWPLNVW00011)
- **Saw** 2024-12-18: TXAVUVALD: Garner Field Airport (airport sponsor; notice placed by TxDOT Aviation as agent), Garner Field: Replace an Automated Uvalde Weather Observing System (total USD 150000); minute order 116852 of 2024-12-17 (MO116852-124). [source](https://www.txdot.gov/content/dam/docs/commission/2024/1217/8.pdf)  
  **Predicted** When the Texas Transportation Commission's monthly aviation minute order (Exhibit A) names construction-type improvements at a general-aviation airport, expect TxDOT Aviation's Notice to Bidders (construction) for that airport on the Texas ESBD within 365 days; a weather-station row counts only with a weather-station notice (AW in the number), a layout-plan or master-plan row only with an AL or MP notice, an engineering row only with a district-numbered RFQ. Window closes 2025-12-18.  
  **Happened** 2025-03-28, 100 days later: TXAVUVALD: Garner Field Airport (airport sponsor; notice placed by TxDOT Aviation as agent), NTB25AWUVALD00022 TxDOT Aviation Division- Notice to Bidders: Garner Field Airport. [esbd:NTB25AWUVALD00022](https://www.txsmartbuy.gov/esbd/NTB25AWUVALD00022)
- **Saw** 2025-05-13: TXAVTEMPLE: Draughon Miller Central Texas Regional (airport sponsor; notice placed by TxDOT Aviation as agent), Draughon-Miller Central Texas Regional / Temple: Pavement Improvements (total USD 5230900); minute order 116929 of 2025-04-24 (MO116929-140). [source](https://www.txdot.gov/content/dam/docs/commission/2025/0424/5.pdf)  
  **Predicted** When the Texas Transportation Commission's monthly aviation minute order (Exhibit A) names construction-type improvements at a general-aviation airport, expect TxDOT Aviation's Notice to Bidders (construction) for that airport on the Texas ESBD within 365 days; a weather-station row counts only with a weather-station notice (AW in the number), a layout-plan or master-plan row only with an AL or MP notice, an engineering row only with a district-numbered RFQ. Window closes 2026-05-13.  
  **Happened** 2025-07-02, 50 days later: TXAVTEMPLE: Draughon Miller Central Texas Regional (airport sponsor; notice placed by TxDOT Aviation as agent), NTB2509TEMPLE00038 TxDOT Aviation Division- Notice to Bidders: Draughon Miller Central Texas Regional. [esbd:NTB2509TEMPLE00038](https://www.txsmartbuy.gov/esbd/NTB2509TEMPLE00038)

Signals with no tender (false alarms): 2022-10-31 TXAVCLFTN: Clifton Municipal/Isenhower (airport sponsor; notice placed by TxDOT Aviation as agent) (MO116351-7); 2023-10-26 TXAVKERRV: Kerrville Municipal/Louis Schreiner (airport sponsor; notice placed by TxDOT Aviation as agent) (MO116578-57); 2024-07-16 TXAVHILLS: Hillsboro Municipal Airport (airport sponsor; notice placed by TxDOT Aviation as agent) (MO116717-96).
Tenders with no signal (misses): [esbd:NTB2425MEMPH00074](https://www.txsmartbuy.gov/esbd/NTB2425MEMPH00074) 2026-10-13; [esbd:NTB2517CALDW00071](https://www.txsmartbuy.gov/esbd/NTB2517CALDW00071) 2026-09-17; [esbd:NTB2614LHART00034](https://www.txsmartbuy.gov/esbd/NTB2614LHART00034) 2026-08-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-09-01 to 2026-11-24; plus lab/corpus_extra/w4us-tx-esbd-airport.jsonl (12711 tenders). Thresholds: lab/bench.py, top of file.

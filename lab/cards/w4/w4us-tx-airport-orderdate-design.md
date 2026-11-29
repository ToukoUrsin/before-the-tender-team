# PROVEN: Texas: commission minute order -> TxDOT Aviation Notice to Consultants (RFQ for engineering services) (airport as buyer)

**Idea.** The state lists the money for each small airport in public, by name, before TxDOT Aviation advertises the engineering job for that airport.
**Rule.** When the Texas Transportation Commission's monthly aviation minute order (Exhibit A) names engineering/design or a planning study at a general-aviation airport, expect TxDOT Aviation's Notice to Consultants (RFQ for engineering services) for that airport on the Texas ESBD within 365 days; a weather-station row counts only with a weather-station notice (AW in the number), a layout-plan or master-plan row only with an AL or MP notice, an engineering row only with a district-numbered RFQ.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Texas Transportation Commission minute orders, Aviation item, Exhibit A

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 211 in the file, 136 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 57%: 78 of 136 (95% interval 49% to 65%) |
| Baseline 1: same organisations, random days away from the signal's own window | 5.5% (organisation level; after the signal: 57%; n=136) |
| Baseline 2: matched organisations without the signal | 16% (7 control organisations) |
| Same organisations, same length of time just before the signal | 16% |
| Lift over random days | 9.83 (95% interval 4.94 to 19.58) |
| Lift over matched organisations | 3.55 (95% interval 2.36 to 5.34) |
| Lead time (signal to tender) | median 71.0 days; middle half 50.0 to 142.2; 83% at least 30 days ahead (n=78) |
| Real tenders in scope | 118; caught 102 (86%); missed 16 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 145 | 48% (69) | 75% (88 of 118) | 12.69 |
| balanced | 365 | 136 | 57% (78) | 86% (102 of 118) | 9.83 |
| wide | 540 | 124 | 56% (70) | 88% (104 of 118) | 5.63 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 136 scoreable signals (need 30)
- PASS **hit rate**: 57%, 95% interval 49% to 65% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 9.83 (95% interval 4.94 to 19.58) over a baseline of 5.5%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.55 (95% interval 2.36 to 5.34) over a baseline of 16%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 58 of 211 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 71.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-10-15: before 55% (54 of 98), after 63% (24 of 38)

## Leakage
- Signals with any linked tender: 104. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (1.3%). Signals dated by an archive copy or an estimate: 58. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-10-15: before 55% (54 of 98), after 63% (24 of 38). Holds.

## Organisations
- 140 organisations in the signals, 111 found as buyers in the corpus (111 exact name, 0 by name inside name, 0 by key words, 0 by national id); 29 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-10-31: TXAVMNWLS: Mineral Wells Regional (airport sponsor; notice placed by TxDOT Aviation as agent), City of Mineral Wells / Mineral Wells: Prepare Airport Master Plan (total USD 333333); minute order 116351 of 2022-10-27 (MO116351-14). [source](https://ftp.txdot.gov/pub/txdot/commission/2022/1027/6.pdf)  
  **Predicted** When the Texas Transportation Commission's monthly aviation minute order (Exhibit A) names engineering/design or a planning study at a general-aviation airport, expect TxDOT Aviation's Notice to Consultants (RFQ for engineering services) for that airport on the Texas ESBD within 365 days; a weather-station row counts only with a weather-station notice (AW in the number), a layout-plan or master-plan row only with an AL or MP notice, an engineering row only with a district-numbered RFQ. Window closes 2023-10-31.  
  **Happened** 2022-12-20, 50 days later: TXAVMNWLS: Mineral Wells Regional (airport sponsor; notice placed by TxDOT Aviation as agent), RFQ23MPMNWLS00063 TxDOT Aviation Division- Notice to Consultants: Mineral Wells Regional. [esbd:RFQ23MPMNWLS00063](https://www.txsmartbuy.gov/esbd/RFQ23MPMNWLS00063)
- **Saw** 2023-09-29: TXAVCENTR: Center Municipal Airport (airport sponsor; notice placed by TxDOT Aviation as agent), Center Municipal: Center Plan (total USD 325000); minute order 116557 of 2023-09-28 (MO116557-39). [source](https://ftp.txdot.gov/pub/txdot/commission/2023/0928/07c.pdf)  
  **Predicted** When the Texas Transportation Commission's monthly aviation minute order (Exhibit A) names engineering/design or a planning study at a general-aviation airport, expect TxDOT Aviation's Notice to Consultants (RFQ for engineering services) for that airport on the Texas ESBD within 365 days; a weather-station row counts only with a weather-station notice (AW in the number), a layout-plan or master-plan row only with an AL or MP notice, an engineering row only with a district-numbered RFQ. Window closes 2024-09-28.  
  **Happened** 2023-12-07, 69 days later: TXAVCENTR: Center Municipal Airport (airport sponsor; notice placed by TxDOT Aviation as agent), RFQ24ALCENTR00028 TxDOT Aviation Division- Notice to Consultants: Center Municipal. [esbd:RFQ24ALCENTR00028](https://www.txsmartbuy.gov/esbd/RFQ24ALCENTR00028)
- **Saw** 2024-04-16: TXAVSEMNL: Gaines County (airport sponsor; notice placed by TxDOT Aviation as agent), Gaines County / Seminole: Engineering/Design (total USD 1000000); minute order 116659 of 2024-03-28 (MO116659-92). [source](https://www.txdot.gov/content/dam/docs/commission/2024/0328/5.pdf)  
  **Predicted** When the Texas Transportation Commission's monthly aviation minute order (Exhibit A) names engineering/design or a planning study at a general-aviation airport, expect TxDOT Aviation's Notice to Consultants (RFQ for engineering services) for that airport on the Texas ESBD within 365 days; a weather-station row counts only with a weather-station notice (AW in the number), a layout-plan or master-plan row only with an AL or MP notice, an engineering row only with a district-numbered RFQ. Window closes 2025-04-16.  
  **Happened** 2024-11-25, 223 days later: TXAVSEMNL: Gaines County (airport sponsor; notice placed by TxDOT Aviation as agent), RFQ2405SEMNL00081 TxDOT Aviation Division- Notice to Consultants: Gaines County. [esbd:RFQ2405SEMNL00081](https://www.txsmartbuy.gov/esbd/RFQ2405SEMNL00081)
- **Saw** 2024-07-16: TXAVALBNY: Albany Municipal Airport (airport sponsor; notice placed by TxDOT Aviation as agent), Albany Municipal / Albany: Engineering/Design (total USD 330000); minute order 116717 of 2024-06-27 (MO116717-105). [source](https://www.txdot.gov/content/dam/docs/commission/2024/0627/8.pdf)  
  **Predicted** When the Texas Transportation Commission's monthly aviation minute order (Exhibit A) names engineering/design or a planning study at a general-aviation airport, expect TxDOT Aviation's Notice to Consultants (RFQ for engineering services) for that airport on the Texas ESBD within 365 days; a weather-station row counts only with a weather-station notice (AW in the number), a layout-plan or master-plan row only with an AL or MP notice, an engineering row only with a district-numbered RFQ. Window closes 2025-07-16.  
  **Happened** 2024-12-03, 140 days later: TXAVALBNY: Albany Municipal Airport (airport sponsor; notice placed by TxDOT Aviation as agent), RFQ2408ALBNY00083 TxDOT Aviation Division- Notice to Consultants: Albany Municipal. [esbd:RFQ2408ALBNY00083](https://www.txsmartbuy.gov/esbd/RFQ2408ALBNY00083)
- **Saw** 2025-11-24: TXAVSEMNL: Gaines County (airport sponsor; notice placed by TxDOT Aviation as agent), Gaines County: Seminole Plan (total USD 350700); minute order 117074 of 2025-11-13 (MO117074-171). [source](https://www.txdot.gov/content/dam/docs/commission/2025/1113/6.pdf)  
  **Predicted** When the Texas Transportation Commission's monthly aviation minute order (Exhibit A) names engineering/design or a planning study at a general-aviation airport, expect TxDOT Aviation's Notice to Consultants (RFQ for engineering services) for that airport on the Texas ESBD within 365 days; a weather-station row counts only with a weather-station notice (AW in the number), a layout-plan or master-plan row only with an AL or MP notice, an engineering row only with a district-numbered RFQ. Window closes 2026-11-24.  
  **Happened** 2025-12-12, 18 days later: TXAVSEMNL: Gaines County (airport sponsor; notice placed by TxDOT Aviation as agent), RFQ26ALSEMNL00002 TxDOT Aviation Division- Notice to Consultants: Gaines County. [esbd:RFQ26ALSEMNL00002](https://www.txsmartbuy.gov/esbd/RFQ26ALSEMNL00002)

Signals with no tender (false alarms): 2022-10-31 TXAVSNYDR: Scurry Snyder Winston (airport sponsor; notice placed by TxDOT Aviation as agent) (MO116351-15); 2023-11-16 TXAVCMRCE: Commerce Municipal (airport sponsor; notice placed by TxDOT Aviation as agent) (MO116600-61); 2024-09-10 TXAVHUNTS: Huntsville Municipal Airport (airport sponsor; notice placed by TxDOT Aviation as agent) (MO116758-119).
Tenders with no signal (misses): [esbd:RFQ25ALWOODV00093](https://www.txsmartbuy.gov/esbd/RFQ25ALWOODV00093) 2026-03-24; [esbd:RFQ2610WLSPT00090](https://www.txsmartbuy.gov/esbd/RFQ2610WLSPT00090) 2026-02-19; [esbd:RFQ26ALBWNFD00082](https://www.txsmartbuy.gov/esbd/RFQ26ALBWNFD00082) 2025-12-09.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-09-01 to 2026-11-24; plus lab/corpus_extra/w4us-tx-esbd-airport.jsonl (12711 tenders). Thresholds: lab/bench.py, top of file.

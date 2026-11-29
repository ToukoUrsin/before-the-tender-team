# PROVEN: Texas: hearing project list -> TxDOT Aviation Notice to Consultants (RFQ for engineering services) (airport as buyer)

**Idea.** The state lists the money for each small airport in public, by name, before TxDOT Aviation advertises the engineering job for that airport.
**Rule.** When the project list of the TxDOT Aviation public hearing notice (or, where that list cannot be dated, the commission minute order) names engineering/design or a planning study at a general-aviation airport, expect TxDOT Aviation's Notice to Consultants (RFQ for engineering services) for that airport on the Texas ESBD within 365 days; a weather-station row counts only with a weather-station notice (AW in the number), a layout-plan or master-plan row only with an AL or MP notice, an engineering row only with a district-numbered RFQ.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TxDOT Aviation public hearing project lists and Texas Transportation Commission minute orders, Aviation item, Exhibit A

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 211 in the file, 140 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 61%: 85 of 140 (95% interval 52% to 68%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.1% (organisation level; after the signal: 61%; n=140) |
| Baseline 2: matched organisations without the signal | 16% (7 control organisations) |
| Same organisations, same length of time just before the signal | 10% |
| Lift over random days | 8.21 (95% interval 4.51 to 14.94) |
| Lift over matched organisations | 3.67 (95% interval 2.47 to 5.44) |
| Lead time (signal to tender) | median 108.0 days; middle half 73.0 to 170.0; 98% at least 30 days ahead (n=85) |
| Real tenders in scope | 118; caught 110 (93%); missed 8 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 149 | 46% (69) | 74% (87 of 118) | 9.39 |
| balanced | 365 | 140 | 61% (85) | 93% (110 of 118) | 8.21 |
| wide | 540 | 126 | 61% (77) | 96% (113 of 118) | 5.39 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 140 scoreable signals (need 30)
- PASS **hit rate**: 61%, 95% interval 52% to 68% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 8.21 (95% interval 4.51 to 14.94) over a baseline of 7.1%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.67 (95% interval 2.47 to 5.44) over a baseline of 16%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 9 of 211 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 108.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-09-10: before 58% (57 of 98), after 67% (28 of 42)

## Leakage
- Signals with any linked tender: 110. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 9. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-09-10: before 58% (57 of 98), after 67% (28 of 42). Holds.

## Organisations
- 140 organisations in the signals, 111 found as buyers in the corpus (111 exact name, 0 by name inside name, 0 by key words, 0 by national id); 29 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-09-16: TXAVMSQTE: Mesquite Metro Airport (airport sponsor; notice placed by TxDOT Aviation as agent), City of Mesquite: Mesquite Update (total USD 333333); minute order 116351 of 2022-10-27; first listed in the project list of the public hearing of 2022-09-30 (MO116351-12). [source](https://ftp.txdot.gov/pub/txdot/get-involved/avn/093022/093022-funding.pdf)  
  **Predicted** When the project list of the TxDOT Aviation public hearing notice (or, where that list cannot be dated, the commission minute order) names engineering/design or a planning study at a general-aviation airport, expect TxDOT Aviation's Notice to Consultants (RFQ for engineering services) for that airport on the Texas ESBD within 365 days; a weather-station row counts only with a weather-station notice (AW in the number), a layout-plan or master-plan row only with an AL or MP notice, an engineering row only with a district-numbered RFQ. Window closes 2023-09-16.  
  **Happened** 2023-01-02, 108 days later: TXAVMSQTE: Mesquite Metro Airport (airport sponsor; notice placed by TxDOT Aviation as agent), RFQ23MPMSQTE00065 TxDOT Aviation Division- Notice to Consultants: Mequite Metro. [esbd:RFQ23MPMSQTE00065](https://www.txsmartbuy.gov/esbd/RFQ23MPMSQTE00065)
- **Saw** 2023-10-04: TXAVCLBRN: Cleburne Regional Airport (airport sponsor; notice placed by TxDOT Aviation as agent), Cleburne Regional / Cleburne: Engineering/ Design (total USD 300000); minute order 116600 of 2023-11-16; first listed in the project list of the public hearing of 2023-10-20 (MO116600-60). [source](https://ftp.txdot.gov/pub/txdot/get-involved/avn/102023/102023-funding.pdf)  
  **Predicted** When the project list of the TxDOT Aviation public hearing notice (or, where that list cannot be dated, the commission minute order) names engineering/design or a planning study at a general-aviation airport, expect TxDOT Aviation's Notice to Consultants (RFQ for engineering services) for that airport on the Texas ESBD within 365 days; a weather-station row counts only with a weather-station notice (AW in the number), a layout-plan or master-plan row only with an AL or MP notice, an engineering row only with a district-numbered RFQ. Window closes 2024-10-03.  
  **Happened** 2024-03-22, 170 days later: TXAVCLBRN: Cleburne Regional Airport (airport sponsor; notice placed by TxDOT Aviation as agent), RFQ2402CLBRN00040 TxDOT Aviation Division- Notice to Consultants: Cleburne Regional. [esbd:RFQ2402CLBRN00040](https://www.txsmartbuy.gov/esbd/RFQ2402CLBRN00040)
- **Saw** 2024-02-12: TXAVANGLE: Tx Gulf Coast Regional Airport (airport sponsor; notice placed by TxDOT Aviation as agent), Texas Gulf Coast Regional / Angleton: Engineering/Design (total USD 1200000); minute order 116659 of 2024-03-28; first listed in the project list of the public hearing of 2024-03-01 (MO116659-86). [source](https://ftp.txdot.gov/pub/txdot/get-involved/avn/030124/030124-funding.pdf)  
  **Predicted** When the project list of the TxDOT Aviation public hearing notice (or, where that list cannot be dated, the commission minute order) names engineering/design or a planning study at a general-aviation airport, expect TxDOT Aviation's Notice to Consultants (RFQ for engineering services) for that airport on the Texas ESBD within 365 days; a weather-station row counts only with a weather-station notice (AW in the number), a layout-plan or master-plan row only with an AL or MP notice, an engineering row only with a district-numbered RFQ. Window closes 2025-02-11.  
  **Happened** 2024-03-28, 45 days later: TXAVANGLE: Tx Gulf Coast Regional Airport (airport sponsor; notice placed by TxDOT Aviation as agent), RFQ2412ANGLE00001 TxDOT Aviation Division- Notice to Consultants: Texas Gulf Coast Regional. [esbd:RFQ2412ANGLE00001](https://www.txsmartbuy.gov/esbd/RFQ2412ANGLE00001)
- **Saw** 2024-11-01: TXAVCROCK: Houston County (airport sponsor; notice placed by TxDOT Aviation as agent), Houston County / Crockett: Engineering/Design (total USD 90000); minute order 116852 of 2024-12-17; first listed in the project list of the public hearing of 2024-11-18 (MO116852-134). [source](https://ftp.txdot.gov/pub/txdot/get-involved/avn/111824/111824-funding.pdf)  
  **Predicted** When the project list of the TxDOT Aviation public hearing notice (or, where that list cannot be dated, the commission minute order) names engineering/design or a planning study at a general-aviation airport, expect TxDOT Aviation's Notice to Consultants (RFQ for engineering services) for that airport on the Texas ESBD within 365 days; a weather-station row counts only with a weather-station notice (AW in the number), a layout-plan or master-plan row only with an AL or MP notice, an engineering row only with a district-numbered RFQ. Window closes 2025-11-01.  
  **Happened** 2025-01-13, 73 days later: TXAVCROCK: Houston County (airport sponsor; notice placed by TxDOT Aviation as agent), RFQ2511CROCK00034 TxDOT Aviation Division- Notice to Consultants: Houston County. [esbd:RFQ2511CROCK00034](https://www.txsmartbuy.gov/esbd/RFQ2511CROCK00034)
- **Saw** 2025-07-09: TXAVHMTLN: Hamilton Municipal (airport sponsor; notice placed by TxDOT Aviation as agent), Hamilton Municipal: Hamilton Plan (total USD 350000); minute order 117004 of 2025-08-21; first listed in the project list of the public hearing of 2025-07-25 (MO117004-162). [source](https://ftp.txdot.gov/pub/txdot/get-involved/avn/072525/072525-funding.pdf)  
  **Predicted** When the project list of the TxDOT Aviation public hearing notice (or, where that list cannot be dated, the commission minute order) names engineering/design or a planning study at a general-aviation airport, expect TxDOT Aviation's Notice to Consultants (RFQ for engineering services) for that airport on the Texas ESBD within 365 days; a weather-station row counts only with a weather-station notice (AW in the number), a layout-plan or master-plan row only with an AL or MP notice, an engineering row only with a district-numbered RFQ. Window closes 2026-07-09.  
  **Happened** 2026-02-25, 231 days later: TXAVHMTLN: Hamilton Municipal (airport sponsor; notice placed by TxDOT Aviation as agent), RFQ25ALHMTLN00087 TxDOT Aviation Division- Notice to Consultants: Hamilton Municipal. [esbd:RFQ25ALHMTLN00087](https://www.txsmartbuy.gov/esbd/RFQ25ALHMTLN00087)

Signals with no tender (false alarms): 2023-01-13 TXAVHMTLN: Hamilton Municipal (airport sponsor; notice placed by TxDOT Aviation as agent) (MO116429-20); 2023-09-14 TXAVPRSDO: Presidio Lely International Airport (airport sponsor; notice placed by TxDOT Aviation as agent) (MO116578-57); 2024-05-17 TXAVTAYLR: Taylor Municipal Airport (airport sponsor; notice placed by TxDOT Aviation as agent) (MO116717-114).
Tenders with no signal (misses): [esbd:RFQ25ALWOODV00093](https://www.txsmartbuy.gov/esbd/RFQ25ALWOODV00093) 2026-03-24; [esbd:RFQ2511CROCK00079](https://www.txsmartbuy.gov/esbd/RFQ2511CROCK00079) 2025-12-01; [esbd:RFQ25ALKINGS00063](https://www.txsmartbuy.gov/esbd/RFQ25ALKINGS00063) 2025-04-14.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-09-01 to 2026-11-24; plus lab/corpus_extra/w4us-tx-esbd-airport.jsonl (12711 tenders). Thresholds: lab/bench.py, top of file.

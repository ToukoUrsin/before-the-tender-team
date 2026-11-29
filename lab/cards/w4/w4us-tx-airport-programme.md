# PROVEN: Texas: yearly Aviation Capital Improvement Programme -> TxDOT Aviation notice for the airport in the programmed year

**Idea.** Once a year the state adopts a three-year list of airport projects by airport and fiscal year; the notice for the airport should come in the fiscal year the list names.
**Rule.** When the adopted Aviation Capital Improvement Programme lists a design or construction project for an airport in a state fiscal year, expect TxDOT Aviation's notice of that kind (RFQ for design, Notice to Bidders for construction) for that airport within 365 days from the start of that fiscal year (1 September).
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Texas Transportation Commission, Aviation Capital Improvement Program (adopted each August or September)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 568 in the file, 210 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 27%: 56 of 210 (95% interval 21% to 33%) |
| Baseline 1: same organisations, random days away from the signal's own window | 10% (organisation level; after the signal: 27%; n=210) |
| Baseline 2: matched organisations without the signal | 4.4% (14 control organisations) |
| Same organisations, same length of time just before the signal | 8.1% |
| Lift over random days | 2.58 (95% interval 1.64 to 4.06) |
| Lift over matched organisations | 5.82 (95% interval 3.03 to 11.20) |
| Lead time (signal to tender) | median 218.0 days; middle half 144.0 to 339.5; 96% at least 30 days ahead (n=56) |
| Real tenders in scope | 201; caught 66 (33%); missed 135 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: which programme years we act on
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["year1"] | 141 | 31% (44) | 30% (61 of 201) | 2.65 |
| balanced | ["year1", "year2"] | 210 | 27% (56) | 33% (66 of 201) | 2.58 |
| wide | ["year1", "year2", "year3"] | 230 | 26% (60) | 34% (69 of 201) | 2.51 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 210 scoreable signals (need 30)
- PASS **hit rate**: 27%, 95% interval 21% to 33% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.58 (95% interval 1.64 to 4.06) over a baseline of 10%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 5.82 (95% interval 3.03 to 11.20) over a baseline of 4.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 130 of 568 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 218.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-09-10: before 24% (45 of 185), after 44% (11 of 25)

## Leakage
- Signals with any linked tender: 79. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 130. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-09-10: before 24% (45 of 185), after 44% (11 of 25). Holds.

## Organisations
- 171 organisations in the signals, 109 found as buyers in the corpus (109 exact name, 0 by name inside name, 0 by key words, 0 by national id); 62 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-09-29: TXAVCHLDR: Childress Municipal Airport ReBid (airport sponsor; notice placed by TxDOT Aviation as agent), CHILDRESS MUNI / Childress: Construction Administration and Contingency; Mark RW 18-36 (18,800 sf); Rehabilitate terminal apron (400 x 300); Rehabilitate Parallel and Cross Taxiways for RW 18-36 (3,200 SY); Rehabilitate RW 18-36 (5,950 x 75) (USD 2502500), programmed for state fiscal year 2024 in th (ACIP2023-161). [source](https://ftp.txdot.gov/pub/txdot/commission/2023/0928/07a.pdf)  
  **Predicted** When the adopted Aviation Capital Improvement Programme lists a design or construction project for an airport in a state fiscal year, expect TxDOT Aviation's notice of that kind (RFQ for design, Notice to Bidders for construction) for that airport within 365 days from the start of that fiscal year (1 September). Window closes 2024-08-31.  
  **Happened** 2024-02-20, 144 days later: TXAVCHLDR: Childress Municipal Airport ReBid (airport sponsor; notice placed by TxDOT Aviation as agent), NTB2425CHLDR00061 TxDOT Aviation Division - Addenda: Childress Municipal Airport. [esbd:NTB2425CHLDR00061](https://www.txsmartbuy.gov/esbd/NTB2425CHLDR00061)
- **Saw** 2024-09-10: TXAVMNWLS: Mineral Wells Regional (airport sponsor; notice placed by TxDOT Aviation as agent), Mineral Wells Rgnl / Mineral Wells: Drainage Study (IIJA 22-23) (USD 300000), programmed for state fiscal year 2025 in the programme adopted 2024-08-22 (ACIP2024-394). [source](https://www.txdot.gov/content/dam/docs/commission/2024/0822/9a.pdf)  
  **Predicted** When the adopted Aviation Capital Improvement Programme lists a design or construction project for an airport in a state fiscal year, expect TxDOT Aviation's notice of that kind (RFQ for design, Notice to Bidders for construction) for that airport within 365 days from the start of that fiscal year (1 September). Window closes 2025-09-01.  
  **Happened** 2025-04-14, 216 days later: TXAVMNWLS: Mineral Wells Regional (airport sponsor; notice placed by TxDOT Aviation as agent), RFQ2402MNWLS00056 TxDOT Aviation Division- Notice to Consultants: Mineral Wells Regional. [esbd:RFQ2402MNWLS00056](https://www.txsmartbuy.gov/esbd/RFQ2402MNWLS00056)
- **Saw** 2024-09-10: TXAVCARTH: Panola County-Sharpe Field (airport sponsor; notice placed by TxDOT Aviation as agent), Panola County-Sharpe Fld / Carthage: (Construct) Pavement Rehabilitation and Electrical Improvements (USD 4700000), programmed for state fiscal year 2026 in the programme adopted 2024-08-22 (ACIP2024-432). [source](https://www.txdot.gov/content/dam/docs/commission/2024/0822/9a.pdf)  
  **Predicted** When the adopted Aviation Capital Improvement Programme lists a design or construction project for an airport in a state fiscal year, expect TxDOT Aviation's notice of that kind (RFQ for design, Notice to Bidders for construction) for that airport within 365 days from the start of that fiscal year (1 September). Window closes 2026-09-01.  
  **Happened** 2026-03-25, 561 days later: TXAVCARTH: Panola County-Sharpe Field (airport sponsor; notice placed by TxDOT Aviation as agent), NTB2619CARTH00022 TxDOT Aviation Division - Addenda: Panola County Airport-Sharpe Field. [esbd:NTB2619CARTH00022](https://www.txsmartbuy.gov/esbd/NTB2619CARTH00022)
- **Saw** 2025-08-29: TXAVBRYAN: Coulter Field Airport (airport sponsor; notice placed by TxDOT Aviation as agent), Coulter Fld / Bryan: (Construct) Apron Expansion (IIJA) 69.00 (USD 2500000), programmed for state fiscal year 2026 in the programme adopted 2025-08-21 (ACIP2025-520). [source](https://www.txdot.gov/content/dam/docs/commission/2025/0821/8a.pdf)  
  **Predicted** When the adopted Aviation Capital Improvement Programme lists a design or construction project for an airport in a state fiscal year, expect TxDOT Aviation's notice of that kind (RFQ for design, Notice to Bidders for construction) for that airport within 365 days from the start of that fiscal year (1 September). Window closes 2026-09-01.  
  **Happened** 2026-07-30, 335 days later: TXAVBRYAN: Coulter Field Airport (airport sponsor; notice placed by TxDOT Aviation as agent), NTB2617BRYAN00035 TxDOT Aviation Division- Notice to Bidders: Bryan Coulter Airfield. [esbd:NTB2617BRYAN00035](https://www.txsmartbuy.gov/esbd/NTB2617BRYAN00035)
- **Saw** 2025-08-29: TXAVHEREF: Hereford Municipal Airport (airport sponsor; notice placed by TxDOT Aviation as agent), Hereford Muni / Hereford: ALP Update with Narrative and 18B Obstruction Survey (IIJA) 0.00 (USD 400000), programmed for state fiscal year 2026 in the programme adopted 2025-08-21 (ACIP2025-536). [source](https://www.txdot.gov/content/dam/docs/commission/2025/0821/8a.pdf)  
  **Predicted** When the adopted Aviation Capital Improvement Programme lists a design or construction project for an airport in a state fiscal year, expect TxDOT Aviation's notice of that kind (RFQ for design, Notice to Bidders for construction) for that airport within 365 days from the start of that fiscal year (1 September). Window closes 2026-09-01.  
  **Happened** 2025-11-03, 66 days later: TXAVHEREF: Hereford Municipal Airport (airport sponsor; notice placed by TxDOT Aviation as agent), RFQ26ALHEREF00077 TxDOT Aviation Division- Notice to Consultants: Hereford Municipal. [esbd:RFQ26ALHEREF00077](https://www.txsmartbuy.gov/esbd/RFQ26ALHEREF00077)

Signals with no tender (false alarms): 2023-09-29 TXAVALBNY: Albany Municipal Airport (airport sponsor; notice placed by TxDOT Aviation as agent) (ACIP2023-147); 2023-09-29 TXAVUVALD: Garner Field Airport (airport sponsor; notice placed by TxDOT Aviation as agent) (ACIP2023-246); 2024-09-10 TXAVHEREF: Hereford Municipal Airport (airport sponsor; notice placed by TxDOT Aviation as agent) (ACIP2024-380).
Tenders with no signal (misses): [esbd:NTB2421EDNBG00080](https://www.txsmartbuy.gov/esbd/NTB2421EDNBG00080) 2026-11-23; [esbd:NTB2605MULES00068](https://www.txsmartbuy.gov/esbd/NTB2605MULES00068) 2026-11-18; [esbd:NTB2605SLATN00073](https://www.txsmartbuy.gov/esbd/NTB2605SLATN00073) 2026-11-17.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-09-01 to 2026-11-24; plus lab/corpus_extra/w4us-tx-esbd-airport.jsonl (12711 tenders). Thresholds: lab/bench.py, top of file.

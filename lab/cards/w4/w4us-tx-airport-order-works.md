# PARTIAL: Texas: Transportation Commission aviation minute order -> TxDOT Aviation Notice to Bidders (construction)

**Idea.** The state commission votes the money for each small airport in public, by name, before TxDOT advertises the construction job for that airport.
**Rule.** When the Texas Transportation Commission's monthly aviation minute order (Exhibit A) funds construction-type improvements at a named general-aviation airport, expect TxDOT Aviation's Notice to Bidders (construction) naming that airport on the Texas ESBD within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Texas Transportation Commission minute orders, Aviation item, Exhibit A

**Verdict: PARTIAL.** fails: beats matched organisations without the signal (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window))

| | |
|---|---|
| Signals | 189 in the file, 154 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 33%: 51 of 154 (95% interval 26% to 41%) |
| Baseline 1: same organisations, random days away from the signal's own window | 8.7% (organisation level; after the signal: 33%; n=154) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | 15% |
| Lift over random days | 3.71 (95% interval 2.14 to 6.43) |
| Lift over matched organisations | n/a |
| Lead time (signal to tender) | median 101.0 days; middle half 50.5 to 206.5; 84% at least 30 days ahead (n=51) |
| Real tenders in scope | 111; caught 62 (56%); missed 49 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 169 | 25% (43) | 41% (46 of 111) | 3.93 |
| balanced | 365 | 154 | 33% (51) | 56% (62 of 111) | 3.71 |
| wide | 540 | 134 | 38% (51) | 64% (71 of 111) | 3.46 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 154 scoreable signals (need 30)
- PASS **hit rate**: 33%, 95% interval 26% to 41% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.71 (95% interval 2.14 to 6.43) over a baseline of 8.7%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: 49 of 189 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 101.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-11-19: before 29% (32 of 110), after 43% (19 of 44)

## Leakage
- Signals with any linked tender: 85. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (3.9%). Signals dated by an archive copy or an estimate: 49. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-11-19: before 29% (32 of 110), after 43% (19 of 44). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-06-29: Texas Department of Transportation, Addison: Taxiway/Road Addison Improvements (total USD 8350000); minute order 116494 of 2023-06-29 (MO116494-31). [source](https://ftp.txdot.gov/pub/txdot/commission/2023/0629/9.pdf)  
  **Predicted** When the Texas Transportation Commission's monthly aviation minute order (Exhibit A) funds construction-type improvements at a named general-aviation airport, expect TxDOT Aviation's Notice to Bidders (construction) naming that airport on the Texas ESBD within 365 days. Window closes 2024-06-28.  
  **Happened** 2023-07-20, 21 days later: Texas Department of Transportation, NTB2318ADDSN00030 TxDOT Aviation Division - Addenda: Addison Municipal Airport. [esbd:NTB2318ADDSN00030](https://www.txsmartbuy.gov/esbd/NTB2318ADDSN00030)
- **Saw** 2024-10-15: Texas Department of Transportation, North Texas Regional- Perrin Field / Sherman/Denison: Replace Automated Weather Observing System Replace Automated (total USD 150000); minute order 116789 of 2024-09-26 (MO116789-108). [source](https://www.txdot.gov/content/dam/docs/commission/2024/0926/10.pdf)  
  **Predicted** When the Texas Transportation Commission's monthly aviation minute order (Exhibit A) funds construction-type improvements at a named general-aviation airport, expect TxDOT Aviation's Notice to Bidders (construction) naming that airport on the Texas ESBD within 365 days. Window closes 2025-10-15.  
  **Happened** 2025-05-09, 206 days later: Texas Department of Transportation, NTB2501DENSN00031 TxDOT Aviation Division - Addenda: North Texas Rgnl/Perrin Field. [esbd:NTB2501DENSN00031](https://www.txsmartbuy.gov/esbd/NTB2501DENSN00031)
- **Saw** 2025-04-15: Texas Department of Transportation, Fort Worth Spinks Airport / Fort Worth: Road Improvements (total USD 300000); minute order 116911 of 2025-03-27 (MO116911-134). [source](https://www.txdot.gov/content/dam/docs/commission/2025/0327/7.pdf)  
  **Predicted** When the Texas Transportation Commission's monthly aviation minute order (Exhibit A) funds construction-type improvements at a named general-aviation airport, expect TxDOT Aviation's Notice to Bidders (construction) naming that airport on the Texas ESBD within 365 days. Window closes 2026-04-15.  
  **Happened** 2026-01-05, 265 days later: Texas Department of Transportation, NTB2602SPINK00054 TxDOT Aviation Division- Notice to Bidders: Fort Worth Spinks Airport. [esbd:NTB2602SPINK00054](https://www.txsmartbuy.gov/esbd/NTB2602SPINK00054)
- **Saw** 2025-05-13: Texas Department of Transportation, Draughon-Miller Central Texas Regional / Temple: Pavement Improvements (total USD 5230900); minute order 116929 of 2025-04-24 (MO116929-140). [source](https://www.txdot.gov/content/dam/docs/commission/2025/0424/5.pdf)  
  **Predicted** When the Texas Transportation Commission's monthly aviation minute order (Exhibit A) funds construction-type improvements at a named general-aviation airport, expect TxDOT Aviation's Notice to Bidders (construction) naming that airport on the Texas ESBD within 365 days. Window closes 2026-05-13.  
  **Happened** 2025-07-02, 50 days later: Texas Department of Transportation, NTB2509TEMPLE00038 TxDOT Aviation Division- Notice to Bidders: Draughon Miller Central Texas Regional. [esbd:NTB2509TEMPLE00038](https://www.txsmartbuy.gov/esbd/NTB2509TEMPLE00038)
- **Saw** 2025-09-26: Texas Department of Transportation, Fort Worth Spinks / Fort Worth: Taxiway Improvements (total USD 3598000); minute order 117034 of 2025-09-25 (MO117034-156). [source](https://www.txdot.gov/content/dam/docs/commission/2025/0925/5.pdf)  
  **Predicted** When the Texas Transportation Commission's monthly aviation minute order (Exhibit A) funds construction-type improvements at a named general-aviation airport, expect TxDOT Aviation's Notice to Bidders (construction) naming that airport on the Texas ESBD within 365 days. Window closes 2026-09-26.  
  **Happened** 2026-01-05, 101 days later: Texas Department of Transportation, NTB2602SPINK00054 TxDOT Aviation Division- Notice to Bidders: Fort Worth Spinks Airport. [esbd:NTB2602SPINK00054](https://www.txsmartbuy.gov/esbd/NTB2602SPINK00054)

Signals with no tender (false alarms): 2022-10-31 Texas Department of Transportation (MO116351-7); 2023-10-26 Texas Department of Transportation (MO116578-55); 2024-07-16 Texas Department of Transportation (MO116717-96).
Tenders with no signal (misses): [esbd:NTB2605MULES00068](https://www.txsmartbuy.gov/esbd/NTB2605MULES00068) 2026-11-18; [esbd:NTB2605SLATN00073](https://www.txsmartbuy.gov/esbd/NTB2605SLATN00073) 2026-11-17; [esbd:NTB2425MEMPH00074](https://www.txsmartbuy.gov/esbd/NTB2425MEMPH00074) 2026-10-13.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-09-01 to 2026-11-24; plus lab/corpus_extra/w4us-tx-esbd-txdot.jsonl (12711 tenders). Thresholds: lab/bench.py, top of file.

# PARTIAL: Texas: Transportation Commission aviation minute order -> TxDOT Aviation Notice to Consultants (RFQ for engineering services)

**Idea.** The state commission votes the money for each small airport in public, by name, before TxDOT advertises the engineering job for that airport.
**Rule.** When the Texas Transportation Commission's monthly aviation minute order (Exhibit A) funds engineering/design or a planning study at a named general-aviation airport, expect TxDOT Aviation's Notice to Consultants (RFQ for engineering services) naming that airport on the Texas ESBD within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Texas Transportation Commission minute orders, Aviation item, Exhibit A

**Verdict: PARTIAL.** fails: beats matched organisations without the signal (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window))

| | |
|---|---|
| Signals | 211 in the file, 162 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 50%: 81 of 162 (95% interval 42% to 58%) |
| Baseline 1: same organisations, random days away from the signal's own window | 10% (organisation level; after the signal: 50%; n=162) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | 16% |
| Lift over random days | 4.88 (95% interval 3.02 to 7.89) |
| Lift over matched organisations | n/a |
| Lead time (signal to tender) | median 73.0 days; middle half 50.0 to 143.0; 84% at least 30 days ahead (n=81) |
| Real tenders in scope | 129; caught 103 (80%); missed 26 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 172 | 41% (70) | 68% (88 of 129) | 6.85 |
| balanced | 365 | 162 | 50% (81) | 80% (103 of 129) | 4.88 |
| wide | 540 | 147 | 50% (73) | 82% (106 of 129) | 2.37 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 162 scoreable signals (need 30)
- PASS **hit rate**: 50%, 95% interval 42% to 58% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 4.88 (95% interval 3.02 to 7.89) over a baseline of 10%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: 58 of 211 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 73.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-09-10: before 49% (55 of 113), after 53% (26 of 49)

## Leakage
- Signals with any linked tender: 110. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (1.2%). Signals dated by an archive copy or an estimate: 58. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-09-10: before 49% (55 of 113), after 53% (26 of 49). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-10-31: Texas Department of Transportation, City of Mineral Wells / Mineral Wells: Prepare Airport Master Plan (total USD 333333); minute order 116351 of 2022-10-27 (MO116351-14). [source](https://ftp.txdot.gov/pub/txdot/commission/2022/1027/6.pdf)  
  **Predicted** When the Texas Transportation Commission's monthly aviation minute order (Exhibit A) funds engineering/design or a planning study at a named general-aviation airport, expect TxDOT Aviation's Notice to Consultants (RFQ for engineering services) naming that airport on the Texas ESBD within 365 days. Window closes 2023-10-31.  
  **Happened** 2022-12-20, 50 days later: Texas Department of Transportation, RFQ23MPMNWLS00063 TxDOT Aviation Division- Notice to Consultants: Mineral Wells Regional. [esbd:RFQ23MPMNWLS00063](https://www.txsmartbuy.gov/esbd/RFQ23MPMNWLS00063)
- **Saw** 2022-10-31: Texas Department of Transportation, Angelina County / Lufkin: Prepare Airport Layout Plan (total USD 250000); minute order 116351 of 2022-10-27 (MO116351-11). [source](https://ftp.txdot.gov/pub/txdot/commission/2022/1027/6.pdf)  
  **Predicted** When the Texas Transportation Commission's monthly aviation minute order (Exhibit A) funds engineering/design or a planning study at a named general-aviation airport, expect TxDOT Aviation's Notice to Consultants (RFQ for engineering services) naming that airport on the Texas ESBD within 365 days. Window closes 2023-10-31.  
  **Happened** 2022-11-22, 22 days later: Texas Department of Transportation, RFQ23ALLUFKN00004 TxDOT Aviation Division- Notice to Consultants: Angelina County. [esbd:RFQ23ALLUFKN00004](https://www.txsmartbuy.gov/esbd/RFQ23ALLUFKN00004)
- **Saw** 2024-04-16: Texas Department of Transportation, Edwards County / Rocksprings: Engineering/Design (total USD 300000); minute order 116659 of 2024-03-28 (MO116659-91). [source](https://www.txdot.gov/content/dam/docs/commission/2024/0328/5.pdf)  
  **Predicted** When the Texas Transportation Commission's monthly aviation minute order (Exhibit A) funds engineering/design or a planning study at a named general-aviation airport, expect TxDOT Aviation's Notice to Consultants (RFQ for engineering services) naming that airport on the Texas ESBD within 365 days. Window closes 2025-04-16.  
  **Happened** 2024-06-28, 73 days later: Texas Department of Transportation, RFQ2407RSPRG00073 TxDOT Aviation Division- Notice to Consultants: Edwards County. [esbd:RFQ2407RSPRG00073](https://www.txsmartbuy.gov/esbd/RFQ2407RSPRG00073)
- **Saw** 2024-11-19: Texas Department of Transportation, Dallas Executive: Dallas Plan (total USD 847778); minute order 116813 of 2024-10-31 (MO116813-128). [source](https://www.txdot.gov/content/dam/docs/commission/2024/1031/5.pdf)  
  **Predicted** When the Texas Transportation Commission's monthly aviation minute order (Exhibit A) funds engineering/design or a planning study at a named general-aviation airport, expect TxDOT Aviation's Notice to Consultants (RFQ for engineering services) naming that airport on the Texas ESBD within 365 days. Window closes 2025-11-19.  
  **Happened** 2025-04-11, 143 days later: Texas Department of Transportation, RFQ25ALDALAS00055 TxDOT Aviation Division- Notice to Consultants: Dallas Executive. [esbd:RFQ25ALDALAS00055](https://www.txsmartbuy.gov/esbd/RFQ25ALDALAS00055)
- **Saw** 2024-12-18: Texas Department of Transportation, TSTC Waco / Waco: Engineering/Design (total USD 100000); minute order 116852 of 2024-12-17 (MO116852-146). [source](https://www.txdot.gov/content/dam/docs/commission/2024/1217/8.pdf)  
  **Predicted** When the Texas Transportation Commission's monthly aviation minute order (Exhibit A) funds engineering/design or a planning study at a named general-aviation airport, expect TxDOT Aviation's Notice to Consultants (RFQ for engineering services) naming that airport on the Texas ESBD within 365 days. Window closes 2025-12-18.  
  **Happened** 2025-09-02, 258 days later: Texas Department of Transportation, RFQ2509TSTCW00041 TxDOT Aviation Division- Notice to Consultants: Texas State Technical College Airport. [esbd:RFQ2509TSTCW00041](https://www.txsmartbuy.gov/esbd/RFQ2509TSTCW00041)

Signals with no tender (false alarms): 2022-10-31 Texas Department of Transportation (MO116351-15); 2023-11-16 Texas Department of Transportation (MO116600-63); 2024-09-10 Texas Department of Transportation (MO116758-119).
Tenders with no signal (misses): [esbd:RFQ26ALGAVESRS00023](https://www.txsmartbuy.gov/esbd/RFQ26ALGAVESRS00023) 2026-09-02; [esbd:RFQ26ALPTLAV00012](https://www.txsmartbuy.gov/esbd/RFQ26ALPTLAV00012) 2026-06-08; [esbd:RFQ25ALWOODV00093](https://www.txsmartbuy.gov/esbd/RFQ25ALWOODV00093) 2026-03-24.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-09-01 to 2026-11-24; plus lab/corpus_extra/w4us-tx-esbd-txdot.jsonl (12711 tenders). Thresholds: lab/bench.py, top of file.

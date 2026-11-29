# PARTIAL: Norway: equipment, IT and vehicle lines of NOK 5 million or more in municipal investment budgets (Framsikt)

**Idea.** A Norwegian municipality or county names a vehicle, IT system or piece of equipment as its own line in the investment budget for next year; the tender for that item follows.
**Rule.** If a Norwegian municipality or county budget names a vehicle, IT system or equipment item as an investment line with at least NOK 5 million in the budget year, expect a call for tenders from that body for the same item within 540 days of the day the budget was published.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Framsikt published budget documents (pub.framsikt.net), investment graph JSON

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.42 (95% interval 1.02 to 1.98) over a baseline of 29%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 184 in the file, 135 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 41%: 55 of 135 (95% interval 33% to 49%) |
| Baseline 1: same organisations, random days away from the signal's own window | 29% (organisation level; after the signal: 41%; n=135) |
| Baseline 2: matched organisations without the signal | 18% (140 control organisations) |
| Same organisations, same length of time just before the signal | 36% |
| Lift over random days | 1.42 (95% interval 1.02 to 1.98) |
| Lift over matched organisations | 2.21 (95% interval 1.47 to 3.32) |
| Lead time (signal to tender) | median 145.0 days; middle half 83.5 to 313.5; 96% at least 30 days ahead (n=55) |
| Real tenders in scope | 18106; caught 109 (0.6%); missed 17997 |
| Of those in Viran's dataset | 271 in scope, 2 caught |

## What to tune: how many days after the budget was published we still wait (365 / 540 / 730)
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 173 | 34% (59) | 0.5% (97 of 18106) | 1.56 |
| balanced | 540 | 135 | 41% (55) | 0.6% (109 of 18106) | 1.42 |
| wide | 730 | 126 | 44% (56) | 0.7% (118 of 18106) | 1.28 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 135 scoreable signals (need 30)
- PASS **hit rate**: 41%, 95% interval 33% to 49% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.42 (95% interval 1.02 to 1.98) over a baseline of 29%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.21 (95% interval 1.47 to 3.32) over a baseline of 18%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 145.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-06-19: before 40% (38 of 95), after 42% (17 of 40)

## Leakage
- Signals with any linked tender: 87. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (1.8%). Signals dated by an archive copy or an estimate: 86. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-06-19: before 40% (38 of 95), after 42% (17 of 40). Holds.

## Organisations
- 71 organisations in the signals, 71 found as buyers in the corpus (71 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-09-21: Bergen kommune, Budget 2023, lading: Ladepunkter i boligsoneanlegg (NOK 5,000,000) | Ladeinfrastruktur for bil (NOK 6,200,000) | Mobilpunkter og ladepunkter (NOK 200,000). [source](https://pub.framsikt.net/2023/bergen/bm-2023-hop_23-26_1_brgn/content/data/investmentgraph/2023/s1/investering/0/0/08.json)  
  **Predicted** If a Norwegian municipality or county budget names a vehicle, IT system or equipment item as an investment line with at least NOK 5 million in the budget year, expect a call for tenders from that body for the same item within 540 days of the day the budget was published. Window closes 2024-03-14.  
  **Happened** 2023-09-26, 370 days later: Bergen kommune - Bymiljøetaten, BME EØS 2023-15 Drift av kommunale el-billadere. [doffin:2023-398002](https://doffin.no/notices/2023-398002)
- **Saw** 2023-12-06: Kristiansand kommune, Budget 2024, gatelys: Vei- og gatebelysning LED (NOK 9,300,000). [source](https://pub.framsikt.net/2024/kristiansand/bm-2024-kommunedirekt%C3%B8rens_forslag/content/data/investmentgraph/2024/s1/investering/0/5.json)  
  **Predicted** If a Norwegian municipality or county budget names a vehicle, IT system or equipment item as an investment line with at least NOK 5 million in the budget year, expect a call for tenders from that body for the same item within 540 days of the day the budget was published. Window closes 2025-05-29.  
  **Happened** 2024-04-29, 145 days later: KRISTIANSAND KOMMUNE, Rammeavtale - Drift og vedlikehold av veilys. [doffin:2024-106178](https://doffin.no/notices/2024-106178)
- **Saw** 2024-04-23: Nordre Follo kommune, Budget 2024, vannmaaler: VA, elektroniske vannmålere (NOK 6,000,000). [source](https://pub.framsikt.net/2024/nf/bm-2024-forslag_%C3%B8hp_2024-2027/content/data/investmentgraph/2024/s1/investering/0/75.json)  
  **Predicted** If a Norwegian municipality or county budget names a vehicle, IT system or equipment item as an investment line with at least NOK 5 million in the budget year, expect a call for tenders from that body for the same item within 540 days of the day the budget was published. Window closes 2025-10-15.  
  **Happened** 2025-02-18, 301 days later: NORDRE FOLLO KOMMUNE ; Nordre Follo kommune ; Nordre Follo kommune, Rørlegger og elektriker for bytte av vannmålere. [doffin:2025-102303](https://doffin.no/notices/2025-102303)
- **Saw** 2024-11-11: Bergen kommune, Budget 2025, lading: Ladepunkter i boligsoneanlegg (NOK 8,900,000) | Ladeinfrastruktur for bil (NOK 4,300,000) | Mobilpunkter og ladepunkter (NOK 3,000,000). [source](https://pub.framsikt.net/2025/bergen/bm-2025-hop28-28bg/content/data/investmentgraph/2025/s1/investering/0/0/08.json)  
  **Predicted** If a Norwegian municipality or county budget names a vehicle, IT system or equipment item as an investment line with at least NOK 5 million in the budget year, expect a call for tenders from that body for the same item within 540 days of the day the budget was published. Window closes 2026-05-05.  
  **Happened** 2024-12-20, 39 days later: Bergen kommune - Bymiljøetaten, BME EØS 2024-14 - Prosjektleder ladepunkter. [doffin:2024-118499](https://doffin.no/notices/2024-118499)
- **Saw** 2024-11-21: Narvik kommune, Budget 2025, aggregat: Oppgradering nødstrøm Furumoen sykehjem (inkl. mva) (NOK 4,375,000) | Oppgradering nødstrøm Furumoen sykehjem (NOK 4,375,000). [source](https://pub.framsikt.net/2025/narvik/bm-2025-budsjett_og_%C3%B8konomiplan_2025-2028/content/data/investmentgraph/2025/s1/investering/0/40.json)  
  **Predicted** If a Norwegian municipality or county budget names a vehicle, IT system or equipment item as an investment line with at least NOK 5 million in the budget year, expect a call for tenders from that body for the same item within 540 days of the day the budget was published. Window closes 2026-05-15.  
  **Happened** 2025-02-12, 83 days later: Narvik kommune, Nødstrøm Furumoen sykehjem. [doffin:2025-101947](https://doffin.no/notices/2025-101947)

Signals with no tender (false alarms): 2022-11-30 Asker kommune; 2022-11-30 Kragerø kommune; 2024-02-23 Sandefjord kommune.
Tenders with no signal (misses): [doffin:2026-118461](https://doffin.no/notices/2026-118461) 2026-11-28; [doffin:2026-118474](https://doffin.no/notices/2026-118474) 2026-11-28; [doffin:2026-118476](https://doffin.no/notices/2026-118476) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-28; plus lab/corpus_extra/w4-budget-lines-no-doffin.jsonl (62784 tenders). Thresholds: lab/bench.py, top of file.

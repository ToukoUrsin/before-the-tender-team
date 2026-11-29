# PARTIAL: Norway: vehicle lines of NOK 1 million or more in municipal investment budgets (Framsikt)

**Idea.** A Norwegian municipality or county names a vehicle, IT system or piece of equipment as its own line in the investment budget for next year; the tender for that item follows.
**Rule.** If a Norwegian municipality or county budget names a vehicle as an investment line with at least NOK 1 million in the budget year, expect a call for tenders from that body for the same item within 540 days of the day the budget was published.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Framsikt published budget documents (pub.framsikt.net), investment graph JSON

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.73 (95% interval 0.98 to 3.05) over a baseline of 19%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 94 in the file, 72 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 33%: 24 of 72 (95% interval 24% to 45%) |
| Baseline 1: same organisations, random days away from the signal's own window | 19% (organisation level; after the signal: 33%; n=72) |
| Baseline 2: matched organisations without the signal | 6.4% (185 control organisations) |
| Same organisations, same length of time just before the signal | 28% |
| Lift over random days | 1.73 (95% interval 0.98 to 3.05) |
| Lift over matched organisations | 4.80 (95% interval 1.96 to 11.78) |
| Lead time (signal to tender) | median 144.5 days; middle half 92.0 to 209.2; 96% at least 30 days ahead (n=24) |
| Real tenders in scope | 8146; caught 37 (0.4%); missed 8109 |
| Of those in Viran's dataset | 103 in scope, 0 caught |

## What to tune: how many days after the budget was published we still wait (365 / 540 / 730)
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 87 | 32% (28) | 0.4% (35 of 8146) | 2.13 |
| balanced | 540 | 72 | 33% (24) | 0.4% (37 of 8146) | 1.73 |
| wide | 730 | 62 | 37% (23) | 0.5% (38 of 8146) | 1.12 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 72 scoreable signals (need 30)
- PASS **hit rate**: 33%, 95% interval 24% to 45% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.73 (95% interval 0.98 to 3.05) over a baseline of 19%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 4.80 (95% interval 1.96 to 11.78) over a baseline of 6.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 144.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-05-15: before 34% (17 of 50), after 32% (7 of 22)

## Leakage
- Signals with any linked tender: 36. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (4.2%). Signals dated by an archive copy or an estimate: 47. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-05-15: before 34% (17 of 50), after 32% (7 of 22). Holds.

## Organisations
- 56 organisations in the signals, 56 found as buyers in the corpus (56 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-12-04: Larvik kommune, Budget 2022, hjullaster: Ny hjullaster (NOK 1,775,000). [source](https://pub.framsikt.net/2022/nye/bm-2022-hp%C3%B8p_2022-2025_-_kommunedirekt%C3%B8rens_forslag/content/data/investmentgraph/2022/s1/investering/0/6.json)  
  **Predicted** If a Norwegian municipality or county budget names a vehicle as an investment line with at least NOK 1 million in the budget year, expect a call for tenders from that body for the same item within 540 days of the day the budget was published. Window closes 2023-05-28.  
  **Happened** 2022-06-27, 205 days later: Larvik kommune, 22/1016 - Hjulaster. [doffin:2022-349684](https://doffin.no/notices/2022-349684)
- **Saw** 2021-12-04: Kvinnherad kommune, Budget 2022, brannbil: Utskifting brannbilar (NOK 4,000,000). [source](https://pub.framsikt.net/2022/kvinnherad/bm-2022-%C3%B8kkvin/content/data/investmentgraph/2022/s1/investering/0/55.json)  
  **Predicted** If a Norwegian municipality or county budget names a vehicle as an investment line with at least NOK 1 million in the budget year, expect a call for tenders from that body for the same item within 540 days of the day the budget was published. Window closes 2023-05-28.  
  **Happened** 2022-11-04, 335 days later: Kvinnherad kommune, Kjøp av brukt mannskapsbil. [doffin:2022-988882](https://doffin.no/notices/2022-988882)
- **Saw** 2022-11-30: Sunndal kommune, Budget 2023, feiebil: Elektrisk feiebil (NOK 5,300,000). [source](https://pub.framsikt.net/2023/sunndal/bm-2023-%C3%B8konomi-_og_handlingsplan_2023-2026/content/data/investmentgraph/2023/s1/investering/0/60.json)  
  **Predicted** If a Norwegian municipality or county budget names a vehicle as an investment line with at least NOK 1 million in the budget year, expect a call for tenders from that body for the same item within 540 days of the day the budget was published. Window closes 2024-05-23.  
  **Happened** 2023-01-23, 54 days later: Sunndal kommune, Innkjøp ny EL-feiebil. [doffin:2023-682799](https://doffin.no/notices/2023-682799)
- **Saw** 2023-12-06: Holmestrand kommune, Budget 2024, traktor: Traktor (NOK 2,500,000). [source](https://pub.framsikt.net/2024/nyeholmestrand/bm-2024-hp2024-2027/content/data/investmentgraph/2024/s1/investering/0/40.json)  
  **Predicted** If a Norwegian municipality or county budget names a vehicle as an investment line with at least NOK 1 million in the budget year, expect a call for tenders from that body for the same item within 540 days of the day the budget was published. Window closes 2025-05-29.  
  **Happened** 2024-02-21, 77 days later: Holmestrand kommune, 2024/1545 - Kjøp av ny traktor med innbytte. [doffin:2024-102516](https://doffin.no/notices/2024-102516)
- **Saw** 2024-11-16: Steinkjer kommune, Budget 2025, traktor: VTP - utskifting traktor (NOK 2,500,000). [source](https://pub.framsikt.net/2025/steinkjerny/bm-2025-steinkjer_kommune_budsjett_2025_-_%C3%B8kplan_25-28/content/data/investmentgraph/2025/s1/investering/0/40.json)  
  **Predicted** If a Norwegian municipality or county budget names a vehicle as an investment line with at least NOK 1 million in the budget year, expect a call for tenders from that body for the same item within 540 days of the day the budget was published. Window closes 2026-05-10.  
  **Happened** 2025-03-28, 132 days later: Steinkjer kommune, Traktor- Steinkjer kommune. [doffin:2025-104866](https://doffin.no/notices/2025-104866)

Signals with no tender (false alarms): 2024-11-22 Andøy kommune; 2024-01-03 Kongsberg kommune; 2024-11-01 Sandnes kommune.
Tenders with no signal (misses): [doffin:2026-118461](https://doffin.no/notices/2026-118461) 2026-11-28; [ted:825710-2026](https://ted.europa.eu/en/notice/-/detail/825710-2026) 2026-11-27; [ted:826440-2026](https://ted.europa.eu/en/notice/-/detail/826440-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-28; plus lab/corpus_extra/w4-budget-lines-no-doffin.jsonl (62784 tenders). Thresholds: lab/bench.py, top of file.

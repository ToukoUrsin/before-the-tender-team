# PROVEN: Norway: vehicle lines of NOK 1 million or more in municipal investment budgets (Framsikt), 365-day window (post hoc)

**Idea.** A Norwegian municipality or county names a vehicle, IT system or piece of equipment as its own line in the investment budget for next year; the tender for that item follows.
**Rule.** If a Norwegian municipality or county budget names a vehicle as an investment line with at least NOK 1 million in the budget year, expect a call for tenders from that body for the same item within 365 days of the day the budget was published.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Framsikt published budget documents (pub.framsikt.net), investment graph JSON

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 94 in the file, 87 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 32%: 28 of 87 (95% interval 23% to 43%) |
| Baseline 1: same organisations, random days away from the signal's own window | 12% (organisation level; after the signal: 32%; n=87) |
| Baseline 2: matched organisations without the signal | 6.0% (185 control organisations) |
| Same organisations, same length of time just before the signal | 22% |
| Lift over random days | 2.60 (95% interval 1.38 to 4.89) |
| Lift over matched organisations | 5.00 (95% interval 2.14 to 11.69) |
| Lead time (signal to tender) | median 121.0 days; middle half 91.0 to 201.5; 96% at least 30 days ahead (n=28) |
| Real tenders in scope | 8146; caught 35 (0.4%); missed 8111 |
| Of those in Viran's dataset | 103 in scope, 0 caught |

## What to tune: how many days after the budget was published we still wait (180 / 365 / 540)
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 94 | 22% (21) | 0.3% (22 of 8146) | 3.19 |
| balanced | 365 | 87 | 32% (28) | 0.4% (35 of 8146) | 2.60 |
| wide | 540 | 72 | 33% (24) | 0.4% (37 of 8146) | 1.73 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 87 scoreable signals (need 30)
- PASS **hit rate**: 32%, 95% interval 23% to 43% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.60 (95% interval 1.38 to 4.89) over a baseline of 12%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 5.00 (95% interval 2.14 to 11.69) over a baseline of 6.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 121.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-11-18: before 34% (21 of 61), after 27% (7 of 26)

## Leakage
- Signals with any linked tender: 34. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (3.6%). Signals dated by an archive copy or an estimate: 47. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-11-18: before 34% (21 of 61), after 27% (7 of 26). Holds.

## Organisations
- 56 organisations in the signals, 56 found as buyers in the corpus (56 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-11-02: Lillesand kommune, Budget 2023, traktor: Ny traktor (NOK 1,600,000). [source](https://pub.framsikt.net/2023/lillesand/bm-2023-budsjett-_og_%C3%B8konomiplan_2023-2026/content/data/investmentgraph/2023/s1/investering/0/7.json)  
  **Predicted** If a Norwegian municipality or county budget names a vehicle as an investment line with at least NOK 1 million in the budget year, expect a call for tenders from that body for the same item within 365 days of the day the budget was published. Window closes 2023-11-02.  
  **Happened** 2023-06-15, 225 days later: Lillesand kommune, Kjøp av traktor og innbytte av gammel traktor. [doffin:2023-677868](https://doffin.no/notices/2023-677868)
- **Saw** 2022-11-30: Sunndal kommune, Budget 2023, feiebil: Elektrisk feiebil (NOK 5,300,000). [source](https://pub.framsikt.net/2023/sunndal/bm-2023-%C3%B8konomi-_og_handlingsplan_2023-2026/content/data/investmentgraph/2023/s1/investering/0/60.json)  
  **Predicted** If a Norwegian municipality or county budget names a vehicle as an investment line with at least NOK 1 million in the budget year, expect a call for tenders from that body for the same item within 365 days of the day the budget was published. Window closes 2023-11-30.  
  **Happened** 2023-01-23, 54 days later: Sunndal kommune, Innkjøp ny EL-feiebil. [doffin:2023-682799](https://doffin.no/notices/2023-682799)
- **Saw** 2024-10-31: Tysvær kommune, Budget 2025, lastebil: Lastebil Scania (NOK 2,500,000). [source](https://pub.framsikt.net/2025/tysver/bm-2025-%C3%B8konomi-_og_handlingsplan_2025-2028/content/data/investmentgraph/2025/s1/investering/0/4.json)  
  **Predicted** If a Norwegian municipality or county budget names a vehicle as an investment line with at least NOK 1 million in the budget year, expect a call for tenders from that body for the same item within 365 days of the day the budget was published. Window closes 2025-10-31.  
  **Happened** 2025-05-20, 201 days later: Tysvær Kommune, Kjøp av ny lastebil med krokløft. [doffin:2025-107859](https://doffin.no/notices/2025-107859)
- **Saw** 2025-09-11: Asker kommune, Budget 2026, loypemaskin: Idrett - Isprepareringsmaskiner (NOK 1,500,000). [source](https://pub.framsikt.net/2026/nyeasker/bm-2026-forslag_til_handlingsprogram_2026-2029/content/data/investmentgraph/2026/s1/investering/0/6.json)  
  **Predicted** If a Norwegian municipality or county budget names a vehicle as an investment line with at least NOK 1 million in the budget year, expect a call for tenders from that body for the same item within 365 days of the day the budget was published. Window closes 2026-09-11.  
  **Happened** 2026-01-07, 118 days later: Asker kommune, Isprepareringsmaskiner. [doffin:2026-100220](https://doffin.no/notices/2026-100220)
- **Saw** 2025-11-24: Aurland kommune, Budget 2026, traktor: Ny traktor teknisk drift (NOK 2,500,000). [source](https://pub.framsikt.net/2026/aurland/bm-2026-hpau2026/content/data/investmentgraph/2026/s1/investering/0/40.json)  
  **Predicted** If a Norwegian municipality or county budget names a vehicle as an investment line with at least NOK 1 million in the budget year, expect a call for tenders from that body for the same item within 365 days of the day the budget was published. Window closes 2026-11-24.  
  **Happened** 2026-02-11, 79 days later: Aurland kommune, Anskaffing av traktor til Aurland kommune. [doffin:2026-102899](https://doffin.no/notices/2026-102899)

Signals with no tender (false alarms): 2024-11-22 Andøy kommune; 2023-01-30 Karmøy kommune; 2025-11-10 Sandefjord kommune.
Tenders with no signal (misses): [doffin:2026-118461](https://doffin.no/notices/2026-118461) 2026-11-28; [ted:825710-2026](https://ted.europa.eu/en/notice/-/detail/825710-2026) 2026-11-27; [ted:826440-2026](https://ted.europa.eu/en/notice/-/detail/826440-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-28; plus lab/corpus_extra/w4-budget-lines-no-doffin.jsonl (62784 tenders). Thresholds: lab/bench.py, top of file.

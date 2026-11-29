# PARTIAL: Norway: equipment, IT and vehicle lines of NOK 5 million or more in municipal investment budgets (Framsikt), 365-day window (post hoc)

**Idea.** A Norwegian municipality or county names a vehicle, IT system or piece of equipment as its own line in the investment budget for next year; the tender for that item follows.
**Rule.** If a Norwegian municipality or county budget names a vehicle, IT system or equipment item as an investment line with at least NOK 5 million in the budget year, expect a call for tenders from that body for the same item within 365 days of the day the budget was published.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Framsikt published budget documents (pub.framsikt.net), investment graph JSON

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.52 (95% interval 1.08 to 2.14) over a baseline of 22%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 184 in the file, 173 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 34%: 59 of 173 (95% interval 27% to 41%) |
| Baseline 1: same organisations, random days away from the signal's own window | 22% (organisation level; after the signal: 34%; n=173) |
| Baseline 2: matched organisations without the signal | 13% (140 control organisations) |
| Same organisations, same length of time just before the signal | 28% |
| Lift over random days | 1.52 (95% interval 1.08 to 2.14) |
| Lift over matched organisations | 2.58 (95% interval 1.67 to 3.97) |
| Lead time (signal to tender) | median 123.0 days; middle half 57.0 to 216.0; 92% at least 30 days ahead (n=59) |
| Real tenders in scope | 18106; caught 97 (0.5%); missed 18009 |
| Of those in Viran's dataset | 271 in scope, 2 caught |

## What to tune: how many days after the budget was published we still wait (180 / 365 / 540)
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 184 | 23% (43) | 0.4% (66 of 18106) | 1.77 |
| balanced | 365 | 173 | 34% (59) | 0.5% (97 of 18106) | 1.52 |
| wide | 540 | 135 | 41% (55) | 0.6% (109 of 18106) | 1.31 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 173 scoreable signals (need 30)
- PASS **hit rate**: 34%, 95% interval 27% to 41% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.52 (95% interval 1.08 to 2.14) over a baseline of 22%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.58 (95% interval 1.67 to 3.97) over a baseline of 13%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 123.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-11-13: before 36% (43 of 121), after 31% (16 of 52)

## Leakage
- Signals with any linked tender: 83. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (3.4%). Signals dated by an archive copy or an estimate: 86. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-11-13: before 36% (43 of 121), after 31% (16 of 52). Holds.

## Organisations
- 71 organisations in the signals, 71 found as buyers in the corpus (71 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-11-30: Øygarden kommune, Budget 2023, gatelys: Veglys, skifting til LED lys (NOK 5,000,000) | Veglys og intensivbelysning (NOK 1,100,000). [source](https://pub.framsikt.net/2023/oygarden/bm-2023-%C3%B8konomiplan_2023-2026/content/data/investmentgraph/2023/s1/investering/0/50.json)  
  **Predicted** If a Norwegian municipality or county budget names a vehicle, IT system or equipment item as an investment line with at least NOK 5 million in the budget year, expect a call for tenders from that body for the same item within 365 days of the day the budget was published. Window closes 2023-11-30.  
  **Happened** 2023-06-28, 210 days later: Øygarden kommune, Utbetring Grønamyrvegen - Straume. [doffin:2023-668360](https://doffin.no/notices/2023-668360)
- **Saw** 2023-01-30: Karmøy kommune, Budget 2023, takheis: Takheiser beboerrom sykehjem (NOK 8,000,000). [source](https://pub.framsikt.net/2023/karm%C3%B8y/bm-2023-%C3%B8konomiplan_2023-2026/content/data/investmentgraph/2023/s1/investering/0/0/08.json)  
  **Predicted** If a Norwegian municipality or county budget names a vehicle, IT system or equipment item as an investment line with at least NOK 5 million in the budget year, expect a call for tenders from that body for the same item within 365 days of the day the budget was published. Window closes 2024-01-30.  
  **Happened** 2023-06-02, 123 days later: Karmøy Kommune, Rammeavtale på kjøp og montering av pasientheiser (takheiser). [doffin:2023-662433](https://doffin.no/notices/2023-662433)
- **Saw** 2023-12-06: Kragerø kommune, Budget 2024, renovasjonsbil: Utskifting renovasjonsbiler (NOK 5,500,000). [source](https://pub.framsikt.net/2024/kragero/bm-2024-%C3%B8konomiplan_2024/content/data/investmentgraph/2024/s1/investering/0/70.json)  
  **Predicted** If a Norwegian municipality or county budget names a vehicle, IT system or equipment item as an investment line with at least NOK 5 million in the budget year, expect a call for tenders from that body for the same item within 365 days of the day the budget was published. Window closes 2024-12-05.  
  **Happened** 2024-02-01, 57 days later: Kragerø Kommune, Renovasjonsbiler. [doffin:2024-101416](https://doffin.no/notices/2024-101416)
- **Saw** 2023-12-06: Lørenskog kommune, Budget 2024, solcelle: Etablering av solceller på tak (NOK 15,000,000). [source](https://pub.framsikt.net/2024/lorenskog/bm-2024-budsjett_2024_og_handlingsplan_2024-2027/content/data/investmentgraph/2024/s1/investering/0/10.json)  
  **Predicted** If a Norwegian municipality or county budget names a vehicle, IT system or equipment item as an investment line with at least NOK 5 million in the budget year, expect a call for tenders from that body for the same item within 365 days of the day the budget was published. Window closes 2024-12-05.  
  **Happened** 2024-11-02, 332 days later: Lørenskog kommune, Solcelle. [doffin:2024-115639](https://doffin.no/notices/2024-115639)
- **Saw** 2024-12-18: Namsos kommune, Budget 2025, brannbil: Brannbil (NOK 3,500,000) | Anskaffelse av brannbil/framskutt enhet Leka (NOK 3,500,000) | Utskifting av kommunikasjonsenheter i brannbiler (NOK 700,000). [source](https://pub.framsikt.net/2025/nyenamsos/bm-2025-handlingsplan_og_%C3%B8konomiplan_2025_-_2028/content/data/investmentgraph/2025/s1/investering/0/6.json)  
  **Predicted** If a Norwegian municipality or county budget names a vehicle, IT system or equipment item as an investment line with at least NOK 5 million in the budget year, expect a call for tenders from that body for the same item within 365 days of the day the budget was published. Window closes 2025-12-18.  
  **Happened** 2025-01-17, 30 days later: Namsos Kommune, Brannbil/Framskutt enhet, stasjon Salsnes. [doffin:2025-100660](https://doffin.no/notices/2025-100660)

Signals with no tender (false alarms): 2022-11-30 Asker kommune; 2024-10-28 Klepp kommune; 2022-11-30 Sandefjord kommune.
Tenders with no signal (misses): [doffin:2026-118461](https://doffin.no/notices/2026-118461) 2026-11-28; [doffin:2026-118474](https://doffin.no/notices/2026-118474) 2026-11-28; [doffin:2026-118476](https://doffin.no/notices/2026-118476) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-28; plus lab/corpus_extra/w4-budget-lines-no-doffin.jsonl (62784 tenders). Thresholds: lab/bench.py, top of file.

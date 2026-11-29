# PROVEN: Norway: equipment, IT and vehicle lines in municipal investment budgets (Framsikt), by amount

**Idea.** A Norwegian municipality or county names a vehicle, IT system or piece of equipment as its own line in the investment budget for next year; the tender for that item follows.
**Rule.** If a Norwegian municipality or county budget names a vehicle, IT system or equipment item as an investment line with at least NOK 1 million in the budget year, expect a call for tenders from that body for the same item within 365 days of the day the budget was published.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Framsikt published budget documents (pub.framsikt.net), investment graph JSON

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1142 in the file, 636 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 23%: 147 of 636 (95% interval 20% to 27%) |
| Baseline 1: same organisations, random days away from the signal's own window | 15% (organisation level; after the signal: 23%; n=636) |
| Baseline 2: matched organisations without the signal | 9.4% (203 control organisations) |
| Same organisations, same length of time just before the signal | 20% |
| Lift over random days | 1.52 (95% interval 1.20 to 1.91) |
| Lift over matched organisations | 2.45 (95% interval 1.85 to 3.23) |
| Lead time (signal to tender) | median 165.0 days; middle half 84.5 to 263.5; 93% at least 30 days ahead (n=147) |
| Real tenders in scope | 24486; caught 214 (0.9%); missed 24272 |
| Of those in Viran's dataset | 317 in scope, 6 caught |

## What to tune: smallest budget amount of the line that we act on (EUR; NOK 5 million / NOK 1 million / any)
Fewer false alarms: raise the minimum value: keep only large signals. Fewer misses: lower the minimum value: let smaller signals through.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 427000 | 173 | 34% (59) | 0.4% (97 of 24486) | 1.65 |
| balanced | 85000 | 636 | 23% (147) | 0.9% (214 of 24486) | 1.52 |
| wide | 0 | 1066 | 17% (177) | 1.0% (249 of 24486) | 1.46 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 636 scoreable signals (need 30)
- PASS **hit rate**: 23%, 95% interval 20% to 27% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.52 (95% interval 1.20 to 1.91) over a baseline of 15%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.45 (95% interval 1.85 to 3.23) over a baseline of 9.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 165.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-11-29: before 24% (108 of 445), after 20% (39 of 191)

## Leakage
- Signals with any linked tender: 189. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 4 (2.7%). Signals dated by an archive copy or an estimate: 514. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-11-29: before 24% (108 of 445), after 20% (39 of 191). Holds.

## Organisations
- 163 organisations in the signals, 163 found as buyers in the corpus (163 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-02-14: Vestby kommune, Budget 2024, vannmaaler: Vannmålere (NOK 2,500,000). [source](https://pub.framsikt.net/2024/vestby/bm-2024-hp_24-27/content/data/investmentgraph/2024/s1/investering/0/62.json)  
  **Predicted** If a Norwegian municipality or county budget names a vehicle, IT system or equipment item as an investment line with at least NOK 1 million in the budget year, expect a call for tenders from that body for the same item within 365 days of the day the budget was published. Window closes 2025-02-13.  
  **Happened** 2024-11-02, 262 days later: VESTBY KOMMUNE, Leveranse av Vannmålere. [doffin:2024-115645](https://doffin.no/notices/2024-115645)
- **Saw** 2024-02-15: Sandnes kommune, Budget 2024, gatelys: Utskiftning av konvensjonelle gatelys til LED (NOK 18,539,000). [source](https://pub.framsikt.net/2024/sandnes/bm-2024-vhpsa/content/data/investmentgraph/2024/s1/investering/0/4.json)  
  **Predicted** If a Norwegian municipality or county budget names a vehicle, IT system or equipment item as an investment line with at least NOK 1 million in the budget year, expect a call for tenders from that body for the same item within 365 days of the day the budget was published. Window closes 2025-02-14.  
  **Happened** 2024-05-09, 84 days later: Sandnes kommune, Anleggsvei til ny barneskole på Hommersåk. [doffin:2024-106850](https://doffin.no/notices/2024-106850)
- **Saw** 2024-03-02: Kongsvinger kommune, Budget 2024, gatelys: Utbedring veilys (NOK 1,500,000). [source](https://pub.framsikt.net/2024/kongsvinger/bm-2024-handlingsprogram-%C3%B8konomiplan-budsjett_2024_-_2027/content/data/investmentgraph/2024/s1/investering/0/21.json)  
  **Predicted** If a Norwegian municipality or county budget names a vehicle, IT system or equipment item as an investment line with at least NOK 1 million in the budget year, expect a call for tenders from that body for the same item within 365 days of the day the budget was published. Window closes 2025-03-02.  
  **Happened** 2024-08-14, 165 days later: Kongsvinger Kommune, Utskifting av veglysarmatur 2024 - Kongsvinger kommune. [doffin:2024-111574](https://doffin.no/notices/2024-111574)
- **Saw** 2024-11-11: Bergen kommune, Budget 2025, lading: Ladepunkter i boligsoneanlegg (NOK 8,900,000) | Ladeinfrastruktur for bil (NOK 4,300,000) | Mobilpunkter og ladepunkter (NOK 3,000,000). [source](https://pub.framsikt.net/2025/bergen/bm-2025-hop28-28bg/content/data/investmentgraph/2025/s1/investering/0/0/08.json)  
  **Predicted** If a Norwegian municipality or county budget names a vehicle, IT system or equipment item as an investment line with at least NOK 1 million in the budget year, expect a call for tenders from that body for the same item within 365 days of the day the budget was published. Window closes 2025-11-11.  
  **Happened** 2024-12-20, 39 days later: Bergen kommune - Bymiljøetaten, BME EØS 2024-14 - Prosjektleder ladepunkter. [doffin:2024-118499](https://doffin.no/notices/2024-118499)
- **Saw** 2024-11-11: Bergen kommune, Budget 2025, erp: Nytt HR- og økonomisystem (NOK 3,500,000). [source](https://pub.framsikt.net/2025/bergen/bm-2025-hop28-28bg/content/data/investmentgraph/2025/s1/investering/0/0/16.json)  
  **Predicted** If a Norwegian municipality or county budget names a vehicle, IT system or equipment item as an investment line with at least NOK 1 million in the budget year, expect a call for tenders from that body for the same item within 365 days of the day the budget was published. Window closes 2025-11-11.  
  **Happened** 2025-09-30, 323 days later: Bergen kommune, IK-NOR 060-2025 Rammeavtale om levering av konsulentbistand til UNIT4 ERP. [doffin:2025-113970](https://doffin.no/notices/2025-113970)

Signals with no tender (false alarms): 2023-01-30 Alvdal kommune; 2024-10-28 Klepp kommune; 2022-11-30 Sandefjord kommune.
Tenders with no signal (misses): [doffin:2026-118461](https://doffin.no/notices/2026-118461) 2026-11-28; [doffin:2026-118474](https://doffin.no/notices/2026-118474) 2026-11-28; [doffin:2026-118476](https://doffin.no/notices/2026-118476) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-28; plus lab/corpus_extra/w4-budget-lines-no-doffin.jsonl (62784 tenders). Thresholds: lab/bench.py, top of file.

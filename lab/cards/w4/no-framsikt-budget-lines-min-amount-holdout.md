# PARTIAL: Norway: equipment, IT and vehicle lines of NOK 1 million or more in municipal investment budgets (Framsikt): holdout budget years 2022, 2023 and 2026

**Idea.** A Norwegian municipality or county names a vehicle, IT system or piece of equipment as its own line in the investment budget for next year; the tender for that item follows.
**Rule.** If a Norwegian municipality or county budget names a vehicle, IT system or equipment item as an investment line with at least NOK 1 million in the budget year, expect a call for tenders from that body for the same item within 365 days of the day the budget was published.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Framsikt published budget documents (pub.framsikt.net), investment graph JSON

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.32 (95% interval 0.97 to 1.81) over a baseline of 17%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 602 in the file, 325 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 22%: 73 of 325 (95% interval 18% to 27%) |
| Baseline 1: same organisations, random days away from the signal's own window | 17% (organisation level; after the signal: 22%; n=325) |
| Baseline 2: matched organisations without the signal | 11% (208 control organisations) |
| Same organisations, same length of time just before the signal | 24% |
| Lift over random days | 1.32 (95% interval 0.97 to 1.81) |
| Lift over matched organisations | 2.05 (95% interval 1.42 to 2.96) |
| Lead time (signal to tender) | median 133.0 days; middle half 68.0 to 222.0; 89% at least 30 days ahead (n=73) |
| Real tenders in scope | 21990; caught 125 (0.6%); missed 21865 |
| Of those in Viran's dataset | 283 in scope, 4 caught |

## What to tune: smallest budget amount of the line that we act on (EUR; NOK 5 million / NOK 1 million / any)
Fewer false alarms: raise the minimum value: keep only large signals. Fewer misses: lower the minimum value: let smaller signals through.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 427000 | 92 | 33% (30) | 0.3% (60 of 21990) | 1.30 |
| balanced | 85000 | 325 | 22% (73) | 0.6% (125 of 21990) | 1.32 |
| wide | 0 | 526 | 16% (82) | 0.6% (138 of 21990) | 1.22 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 325 scoreable signals (need 30)
- PASS **hit rate**: 22%, 95% interval 18% to 27% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.32 (95% interval 0.97 to 1.81) over a baseline of 17%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.05 (95% interval 1.42 to 2.96) over a baseline of 11%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 133.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-10-28: before 24% (55 of 228), after 19% (18 of 97)

## Leakage
- Signals with any linked tender: 94. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (2.7%). Signals dated by an archive copy or an estimate: 333. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-10-28: before 24% (55 of 228), after 19% (18 of 97). Holds.

## Organisations
- 140 organisations in the signals, 140 found as buyers in the corpus (140 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-11-30: Lillestrøm kommune, Budget 2023, solcelle: Solceller på kommunale bygg (NOK 30,000,000). [source](https://pub.framsikt.net/2023/lillestrom/bm-2023-%C3%B8kplan_til_web/content/data/investmentgraph/2023/s1/investering/0/4.json)  
  **Predicted** If a Norwegian municipality or county budget names a vehicle, IT system or equipment item as an investment line with at least NOK 1 million in the budget year, expect a call for tenders from that body for the same item within 365 days of the day the budget was published. Window closes 2023-11-30.  
  **Happened** 2023-07-10, 222 days later: Lillestrøm Kommune ; Nittedal kommune ; Enebakk kommune ; Romerike krisesenter, Rammeavtale for prosjektering, levering og montering av solcelleanlegg. [doffin:2023-688258](https://doffin.no/notices/2023-688258)
- **Saw** 2025-10-02: Bærum kommune, Budget 2026, erp: (NY) Nytt ERP-system (NOK 11,900,000). [source](https://pub.framsikt.net/2026/baerum/bm-2026-bop2026-2029/content/data/investmentgraph/2026/s1/investering/0/68.json)  
  **Predicted** If a Norwegian municipality or county budget names a vehicle, IT system or equipment item as an investment line with at least NOK 1 million in the budget year, expect a call for tenders from that body for the same item within 365 days of the day the budget was published. Window closes 2026-10-02.  
  **Happened** 2025-12-09, 68 days later: Bærum kommune, ERP-løsning - kvalifiseringsfase. [v:doffin:NO:2025-119709](https://doffin.no/en/Notice/Details/2025-119709) (in Viran's dataset)
- **Saw** 2025-10-24: Haugesund kommune, Budget 2026, pasientvarsling: Pasientvarslingssystem (NOK 10,000,000). [source](https://pub.framsikt.net/2026/haugesund/bm-2026-hkbud2026/content/data/investmentgraph/2026/s1/investering/0/3.json)  
  **Predicted** If a Norwegian municipality or county budget names a vehicle, IT system or equipment item as an investment line with at least NOK 1 million in the budget year, expect a call for tenders from that body for the same item within 365 days of the day the budget was published. Window closes 2026-10-24.  
  **Happened** 2025-11-17, 24 days later: Haugesund Kommune, Rammeavtale for kjøp og vedlikehold av velferdsteknologi. [doffin:2025-117109](https://doffin.no/notices/2025-117109)
- **Saw** 2025-10-28: Larvik kommune, Budget 2026, erp: ERP system (NOK 2,500,000). [source](https://pub.framsikt.net/2026/nye/bm-2026-hop_2026-2029_kdsforslag/content/data/investmentgraph/2026/s1/investering/0/09.json)  
  **Predicted** If a Norwegian municipality or county budget names a vehicle, IT system or equipment item as an investment line with at least NOK 1 million in the budget year, expect a call for tenders from that body for the same item within 365 days of the day the budget was published. Window closes 2026-10-28.  
  **Happened** 2026-09-12, 319 days later: Larvik kommune, Anskaffelse av innfordringssystem. [doffin:2026-114344](https://doffin.no/notices/2026-114344)
- **Saw** 2025-11-03: Gjesdal kommune, Budget 2026, velferdsteknologi: Velferdsteknologi og digitale løsninger helsetjenester (NOK 1,500,000). [source](https://pub.framsikt.net/2026/gjesdal/bm-2026-hp_2026-2029/content/data/investmentgraph/2026/s1/investering/0/10.json)  
  **Predicted** If a Norwegian municipality or county budget names a vehicle, IT system or equipment item as an investment line with at least NOK 1 million in the budget year, expect a call for tenders from that body for the same item within 365 days of the day the budget was published. Window closes 2026-11-03.  
  **Happened** 2026-03-16, 133 days later: Gjesdal Kommune, Velferdsteknologisk plattform (VTP), utstyr og tjenester. [doffin:2026-105113](https://doffin.no/notices/2026-105113)

Signals with no tender (false alarms): 2023-01-30 Alvdal kommune; 2022-11-30 Kragerø kommune; 2025-10-25 Sandnes kommune.
Tenders with no signal (misses): [doffin:2026-118461](https://doffin.no/notices/2026-118461) 2026-11-28; [doffin:2026-118474](https://doffin.no/notices/2026-118474) 2026-11-28; [doffin:2026-118476](https://doffin.no/notices/2026-118476) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-28; plus lab/corpus_extra/w4-budget-lines-no-doffin.jsonl (62784 tenders). Thresholds: lab/bench.py, top of file.

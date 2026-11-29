# PARTIAL: Norway: IT systems and equipment named in municipal investment budgets (Framsikt)

**Idea.** A Norwegian municipality or county names a vehicle, IT system or piece of equipment as its own line in the investment budget for next year; the tender for that item follows.
**Rule.** If a Norwegian municipality or county budget names an IT system or equipment item as an investment line with money in the budget year, expect a call for tenders from that body for the same item within 540 days of the day the budget was published.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Framsikt published budget documents (pub.framsikt.net), investment graph JSON

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.41 (95% interval 1.13 to 1.76) over a baseline of 15%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 992 in the file, 732 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 21%: 155 of 732 (95% interval 18% to 24%) |
| Baseline 1: same organisations, random days away from the signal's own window | 15% (organisation level; after the signal: 21%; n=732) |
| Baseline 2: matched organisations without the signal | 10% (203 control organisations) |
| Same organisations, same length of time just before the signal | 16% |
| Lift over random days | 1.41 (95% interval 1.13 to 1.76) |
| Lift over matched organisations | 2.08 (95% interval 1.61 to 2.69) |
| Lead time (signal to tender) | median 210.0 days; middle half 115.5 to 345.5; 96% at least 30 days ahead (n=155) |
| Real tenders in scope | 24315; caught 243 (1.0%); missed 24072 |
| Of those in Viran's dataset | 317 in scope, 6 caught |

## What to tune: how many days after the budget was published we still wait (365 / 540 / 730)
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 929 | 16% (147) | 0.9% (213 of 24315) | 1.33 |
| balanced | 540 | 732 | 21% (155) | 1.0% (243 of 24315) | 1.41 |
| wide | 730 | 627 | 27% (171) | 1.1% (275 of 24315) | 1.35 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 732 scoreable signals (need 30)
- PASS **hit rate**: 21%, 95% interval 18% to 24% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.41 (95% interval 1.13 to 1.76) over a baseline of 15%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.08 (95% interval 1.61 to 2.69) over a baseline of 10%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 210.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-11-01: before 22% (112 of 521), after 20% (43 of 211)

## Leakage
- Signals with any linked tender: 256. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 3 (1.9%). Signals dated by an archive copy or an estimate: 443. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-11-01: before 22% (112 of 521), after 20% (43 of 211). Holds.

## Organisations
- 158 organisations in the signals, 158 found as buyers in the corpus (158 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-11-08: Tromsø kommune, Budget 2022, velferdsteknologi: Velferdsteknologi (NOK 1,000,000). [source](https://pub.framsikt.net/2022/tromso/bm-2022-handlingsprogram_2022-2025/content/data/investmentgraph/2022/s1/investering/0/5000.json)  
  **Predicted** If a Norwegian municipality or county budget names an IT system or equipment item as an investment line with money in the budget year, expect a call for tenders from that body for the same item within 540 days of the day the budget was published. Window closes 2023-05-02.  
  **Happened** 2023-01-12, 430 days later: Tromsø kommune, Pasientvarsling Sør-Tromsøya sykehjem. [doffin:2023-699990](https://doffin.no/notices/2023-699990)
- **Saw** 2022-11-30: Øygarden kommune, Budget 2023, gatelys: Veglys, skifting til LED lys (NOK 5,000,000) | Veglys og intensivbelysning (NOK 1,100,000). [source](https://pub.framsikt.net/2023/oygarden/bm-2023-%C3%B8konomiplan_2023-2026/content/data/investmentgraph/2023/s1/investering/0/50.json)  
  **Predicted** If a Norwegian municipality or county budget names an IT system or equipment item as an investment line with money in the budget year, expect a call for tenders from that body for the same item within 540 days of the day the budget was published. Window closes 2024-05-23.  
  **Happened** 2023-06-28, 210 days later: Øygarden kommune, Utbetring Grønamyrvegen - Straume. [doffin:2023-668360](https://doffin.no/notices/2023-668360)
- **Saw** 2024-02-06: Sirdal kommune, Budget 2024, gatelys: Veilys ihht. regelverk (NOK 500,000). [source](https://pub.framsikt.net/2024/sirdal/bm-2024-kommunestyrets_vedtak/content/data/investmentgraph/2024/s1/investering/0/15.json)  
  **Predicted** If a Norwegian municipality or county budget names an IT system or equipment item as an investment line with money in the budget year, expect a call for tenders from that body for the same item within 540 days of the day the budget was published. Window closes 2025-07-30.  
  **Happened** 2024-04-10, 64 days later: Sirdal kommune, Knausane boligfelt - Tomt 17-19. [doffin:2024-105056](https://doffin.no/notices/2024-105056)
- **Saw** 2024-11-14: Kinn kommune, Budget 2025, gatelys: Oppgradering av veglys øyene til led (NOK 1,800,000). [source](https://pub.framsikt.net/2025/nyekinn/bm-2025-h%C3%B8p_kinn_2025-2028/content/data/investmentgraph/2025/s1/investering/0/0/70.json)  
  **Predicted** If a Norwegian municipality or county budget names an IT system or equipment item as an investment line with money in the budget year, expect a call for tenders from that body for the same item within 540 days of the day the budget was published. Window closes 2026-05-08.  
  **Happened** 2025-03-08, 114 days later: Kinn kommune, Oppgradering av gatelys på Askrova, Reksta, Skorpa og Hovden. [doffin:2025-103610](https://doffin.no/notices/2025-103610)
- **Saw** 2024-11-29: Karmøy kommune, Budget 2025, takheis: Takheiser beboerrom sykehjem (NOK 10,800,000). [source](https://pub.framsikt.net/2025/karm%C3%B8y/bm-2025-%C3%B8konomiplan_2025-2028_kommunedirekt%C3%B8rens_forslag/content/data/investmentgraph/2025/s1/investering/0/0/08.json)  
  **Predicted** If a Norwegian municipality or county budget names an IT system or equipment item as an investment line with money in the budget year, expect a call for tenders from that body for the same item within 540 days of the day the budget was published. Window closes 2026-05-23.  
  **Happened** 2025-11-08, 344 days later: Karmøy Kommune, Rammeavtale - Kontroll og reparasjon av løfteutstyr. [doffin:2025-116255](https://doffin.no/notices/2025-116255)

Signals with no tender (false alarms): 2023-01-30 Alvdal kommune; 2024-12-03 Innlandet fylkeskommune; 2021-11-25 Sandefjord kommune.
Tenders with no signal (misses): [doffin:2026-118461](https://doffin.no/notices/2026-118461) 2026-11-28; [doffin:2026-118474](https://doffin.no/notices/2026-118474) 2026-11-28; [doffin:2026-118476](https://doffin.no/notices/2026-118476) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-28; plus lab/corpus_extra/w4-budget-lines-no-doffin.jsonl (62784 tenders). Thresholds: lab/bench.py, top of file.

# PARTIAL: Norway: equipment, IT and vehicle lines of NOK 2 million or more in municipal investment budgets (Framsikt)

**Idea.** A Norwegian municipality or county names a vehicle, IT system or piece of equipment as its own line in the investment budget for next year; the tender for that item follows.
**Rule.** If a Norwegian municipality or county budget names a vehicle, IT system or equipment item as an investment line with at least NOK 2 million in the budget year, expect a call for tenders from that body for the same item within 540 days of the day the budget was published.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Framsikt published budget documents (pub.framsikt.net), investment graph JSON

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.35 (95% interval 1.05 to 1.72) over a baseline of 24%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 458 in the file, 340 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 32%: 108 of 340 (95% interval 27% to 37%) |
| Baseline 1: same organisations, random days away from the signal's own window | 24% (organisation level; after the signal: 32%; n=340) |
| Baseline 2: matched organisations without the signal | 14% (167 control organisations) |
| Same organisations, same length of time just before the signal | 27% |
| Lift over random days | 1.35 (95% interval 1.05 to 1.72) |
| Lift over matched organisations | 2.21 (95% interval 1.63 to 2.99) |
| Lead time (signal to tender) | median 189.0 days; middle half 97.0 to 327.5; 95% at least 30 days ahead (n=108) |
| Real tenders in scope | 22384; caught 193 (0.9%); missed 22191 |
| Of those in Viran's dataset | 296 in scope, 4 caught |

## What to tune: how many days after the budget was published we still wait (365 / 540 / 730)
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 433 | 26% (113) | 0.8% (169 of 22384) | 1.48 |
| balanced | 540 | 340 | 32% (108) | 0.9% (193 of 22384) | 1.35 |
| wide | 730 | 308 | 37% (114) | 0.9% (210 of 22384) | 1.30 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 340 scoreable signals (need 30)
- PASS **hit rate**: 32%, 95% interval 27% to 37% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.35 (95% interval 1.05 to 1.72) over a baseline of 24%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.21 (95% interval 1.63 to 2.99) over a baseline of 14%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 189.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-09-28: before 30% (71 of 238), after 36% (37 of 102)

## Leakage
- Signals with any linked tender: 179. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 3 (2.8%). Signals dated by an archive copy or an estimate: 215. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-09-28: before 30% (71 of 238), after 36% (37 of 102). Holds.

## Organisations
- 116 organisations in the signals, 116 found as buyers in the corpus (116 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-11-25: Skien kommune, Budget 2022, gatelys: EPC 2  - og gatelys (NOK 15,000,000) | Veg og gatelys i distriktene (NOK 500,000). [source](https://pub.framsikt.net/2022/skien/bm-2022-hp_22/content/data/investmentgraph/2022/s1/investering/0/7.json)  
  **Predicted** If a Norwegian municipality or county budget names a vehicle, IT system or equipment item as an investment line with at least NOK 2 million in the budget year, expect a call for tenders from that body for the same item within 540 days of the day the budget was published. Window closes 2023-05-19.  
  **Happened** 2022-10-17, 326 days later: Skien kommune, Utskifting av armaturer til LED-armaturer. [doffin:2022-961144](https://doffin.no/notices/2022-961144)
- **Saw** 2022-11-18: Harstad kommune, Budget 2023, feiebil: Sama: Feiebil (NOK 4,750,000). [source](https://pub.framsikt.net/2023/harstad/bm-2023-%C3%B8p23-26/content/data/investmentgraph/2023/s1/investering/0/10.json)  
  **Predicted** If a Norwegian municipality or county budget names a vehicle, IT system or equipment item as an investment line with at least NOK 2 million in the budget year, expect a call for tenders from that body for the same item within 540 days of the day the budget was published. Window closes 2024-05-11.  
  **Happened** 2023-02-23, 97 days later: Harstad kommune, Anskaffelse av feiebil. [doffin:2023-663229](https://doffin.no/notices/2023-663229)
- **Saw** 2024-02-15: Sandnes kommune, Budget 2024, pasientvarsling: Varslingsanlegg, skoler (NOK 2,375,000) | Oppgradering brannvarslingsanlegg, merking, tiltaksplaner for byggene (NOK 950,000). [source](https://pub.framsikt.net/2024/sandnes/bm-2024-vhpsa/content/data/investmentgraph/2024/s1/investering/0/4.json)  
  **Predicted** If a Norwegian municipality or county budget names a vehicle, IT system or equipment item as an investment line with at least NOK 2 million in the budget year, expect a call for tenders from that body for the same item within 540 days of the day the budget was published. Window closes 2025-08-08.  
  **Happened** 2025-03-22, 401 days later: Sandnes kommune, Rammeavtale for prosjektering, levering, montering og vedlikehold av talevarslingsanlegg. [doffin:2025-104511](https://doffin.no/notices/2025-104511)
- **Saw** 2024-09-13: Asker kommune, Budget 2025, loypemaskin: Idrett - ny prepareringsmaskin Vardåsen skisenter (NOK 5,000,000) | Idrett - Isprepareringsmaskiner (NOK 1,500,000). [source](https://pub.framsikt.net/2025/nyeasker/bm-2025-kommunedirekt%C3%B8rens_forslag_til_hp_2025-2028/content/data/investmentgraph/2025/s1/investering/0/6.json)  
  **Predicted** If a Norwegian municipality or county budget names a vehicle, IT system or equipment item as an investment line with at least NOK 2 million in the budget year, expect a call for tenders from that body for the same item within 540 days of the day the budget was published. Window closes 2026-03-07.  
  **Happened** 2025-03-19, 187 days later: Asker kommune, Anskaffelse av tråkkemaskin. [doffin:2025-104282](https://doffin.no/notices/2025-104282)
- **Saw** 2024-11-25: Vestfold fylkeskommune, Budget 2025, gatelys: ENØK LED veilys Vestfold (NOK 7,990,000). [source](https://pub.framsikt.net/2025/vestfold/bm-2025-fylkesdirekt%C3%B8rens_forslag/content/data/investmentgraph/2025/s1/investering/5.json)  
  **Predicted** If a Norwegian municipality or county budget names a vehicle, IT system or equipment item as an investment line with at least NOK 2 million in the budget year, expect a call for tenders from that body for the same item within 540 days of the day the budget was published. Window closes 2026-05-19.  
  **Happened** 2025-01-14, 50 days later: Vestfold fylkeskommune, 3920 Elektro Vestfold 2025-2030. [doffin:2025-100462](https://doffin.no/notices/2025-100462)

Signals with no tender (false alarms): 2025-01-24 Alver kommune; 2023-12-06 Innlandet fylkeskommune; 2023-11-06 Rogaland fylkeskommune.
Tenders with no signal (misses): [doffin:2026-118461](https://doffin.no/notices/2026-118461) 2026-11-28; [doffin:2026-118474](https://doffin.no/notices/2026-118474) 2026-11-28; [doffin:2026-118476](https://doffin.no/notices/2026-118476) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-28; plus lab/corpus_extra/w4-budget-lines-no-doffin.jsonl (62784 tenders). Thresholds: lab/bench.py, top of file.

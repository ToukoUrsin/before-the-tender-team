# PARTIAL: Norway: vehicles named in municipal investment budgets (Framsikt), 365-day window (post hoc)

**Idea.** A Norwegian municipality or county names a vehicle, IT system or piece of equipment as its own line in the investment budget for next year; the tender for that item follows.
**Rule.** If a Norwegian municipality or county budget names a vehicle as an investment line with money in the budget year, expect a call for tenders from that body for the same item within 365 days of the day the budget was published.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Framsikt published budget documents (pub.framsikt.net), investment graph JSON

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 2.06 (95% interval 1.16 to 3.65) over a baseline of 10%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 150 in the file, 137 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 22%: 30 of 137 (95% interval 16% to 30%) |
| Baseline 1: same organisations, random days away from the signal's own window | 10% (organisation level; after the signal: 22%; n=137) |
| Baseline 2: matched organisations without the signal | 4.7% (226 control organisations) |
| Same organisations, same length of time just before the signal | 17% |
| Lift over random days | 2.06 (95% interval 1.16 to 3.65) |
| Lift over matched organisations | 4.42 (95% interval 2.00 to 9.76) |
| Lead time (signal to tender) | median 128.0 days; middle half 95.5 to 202.5; 97% at least 30 days ahead (n=30) |
| Real tenders in scope | 10169; caught 37 (0.4%); missed 10132 |
| Of those in Viran's dataset | 114 in scope, 0 caught |

## What to tune: how many days after the budget was published we still wait (180 / 365 / 540)
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 150 | 15% (22) | 0.2% (23 of 10169) | 2.55 |
| balanced | 365 | 137 | 22% (30) | 0.4% (37 of 10169) | 2.06 |
| wide | 540 | 114 | 24% (27) | 0.4% (39 of 10169) | 1.82 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 137 scoreable signals (need 30)
- PASS **hit rate**: 22%, 95% interval 16% to 30% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 2.06 (95% interval 1.16 to 3.65) over a baseline of 10%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 4.42 (95% interval 2.00 to 9.76) over a baseline of 4.7%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 128.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-11-21: before 24% (23 of 96), after 17% (7 of 41)

## Leakage
- Signals with any linked tender: 37. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (3.3%). Signals dated by an archive copy or an estimate: 71. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-11-21: before 24% (23 of 96), after 17% (7 of 41). Holds.

## Organisations
- 82 organisations in the signals, 82 found as buyers in the corpus (82 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-11-30: Kragerø kommune, Budget 2023, renovasjonsbil: Utskifting renovasjonsbiler (NOK 5,300,000). [source](https://pub.framsikt.net/2023/kragero/bm-2023-%C3%B8konomi_og_handlingsplan/content/data/investmentgraph/2023/s1/investering/0/70.json)  
  **Predicted** If a Norwegian municipality or county budget names a vehicle as an investment line with money in the budget year, expect a call for tenders from that body for the same item within 365 days of the day the budget was published. Window closes 2023-11-30.  
  **Happened** 2023-04-03, 124 days later: Kragerø kommune, Anskaffelse renovasjonsbil/komprimatorbil. [doffin:2023-676674](https://doffin.no/notices/2023-676674)
- **Saw** 2022-11-30: Sunndal kommune, Budget 2023, feiebil: Elektrisk feiebil (NOK 5,300,000). [source](https://pub.framsikt.net/2023/sunndal/bm-2023-%C3%B8konomi-_og_handlingsplan_2023-2026/content/data/investmentgraph/2023/s1/investering/0/60.json)  
  **Predicted** If a Norwegian municipality or county budget names a vehicle as an investment line with money in the budget year, expect a call for tenders from that body for the same item within 365 days of the day the budget was published. Window closes 2023-11-30.  
  **Happened** 2023-01-23, 54 days later: Sunndal kommune, Innkjøp ny EL-feiebil. [doffin:2023-682799](https://doffin.no/notices/2023-682799)
- **Saw** 2024-10-31: Tysvær kommune, Budget 2025, lastebil: Lastebil Scania (NOK 2,500,000). [source](https://pub.framsikt.net/2025/tysver/bm-2025-%C3%B8konomi-_og_handlingsplan_2025-2028/content/data/investmentgraph/2025/s1/investering/0/4.json)  
  **Predicted** If a Norwegian municipality or county budget names a vehicle as an investment line with money in the budget year, expect a call for tenders from that body for the same item within 365 days of the day the budget was published. Window closes 2025-10-31.  
  **Happened** 2025-05-20, 201 days later: Tysvær Kommune, Kjøp av ny lastebil med krokløft. [doffin:2025-107859](https://doffin.no/notices/2025-107859)
- **Saw** 2025-11-04: Troms fylkeskommune, Budget 2026, buss: SAMF TENK - INV Hvilebu buss Kroken (Malmvegen) (NOK 3,800,000). [source](https://pub.framsikt.net/2026/tromsfk/bm-2026-okplan26-27/content/data/investmentgraph/2026/s1/investering/0/6.json)  
  **Predicted** If a Norwegian municipality or county budget names a vehicle as an investment line with money in the budget year, expect a call for tenders from that body for the same item within 365 days of the day the budget was published. Window closes 2026-11-04.  
  **Happened** 2026-02-07, 95 days later: Troms fylkeskommune, Evaluering av kollektivtilbudet i Tromsø. [doffin:2026-102655](https://doffin.no/notices/2026-102655)
- **Saw** 2025-11-05: Kinn kommune, Budget 2026, brannbil: Brannbil Florø (NOK 2,000,000). [source](https://pub.framsikt.net/2026/nyekinn/bm-2026-kinnhp20262029/content/data/investmentgraph/2026/s1/investering/0/0/85.json)  
  **Predicted** If a Norwegian municipality or county budget names a vehicle as an investment line with money in the budget year, expect a call for tenders from that body for the same item within 365 days of the day the budget was published. Window closes 2026-11-05.  
  **Happened** 2026-06-24, 231 days later: Kinn kommune, Brannbil Mannskapsbil Florø. [doffin:2026-111033](https://doffin.no/notices/2026-111033)

Signals with no tender (false alarms): 2024-11-22 Andøy kommune; 2024-11-11 Kongsvinger kommune; 2023-12-06 Sola kommune.
Tenders with no signal (misses): [doffin:2026-118461](https://doffin.no/notices/2026-118461) 2026-11-28; [doffin:2026-118474](https://doffin.no/notices/2026-118474) 2026-11-28; [doffin:2026-118476](https://doffin.no/notices/2026-118476) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-28; plus lab/corpus_extra/w4-budget-lines-no-doffin.jsonl (62784 tenders). Thresholds: lab/bench.py, top of file.

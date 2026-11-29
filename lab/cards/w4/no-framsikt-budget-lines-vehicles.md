# PARTIAL: Norway: vehicles named in municipal investment budgets (Framsikt)

**Idea.** A Norwegian municipality or county names a vehicle, IT system or piece of equipment as its own line in the investment budget for next year; the tender for that item follows.
**Rule.** If a Norwegian municipality or county budget names a vehicle as an investment line with money in the budget year, expect a call for tenders from that body for the same item within 540 days of the day the budget was published.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Framsikt published budget documents (pub.framsikt.net), investment graph JSON

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.66 (95% interval 0.96 to 2.89) over a baseline of 14%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2024-11-01: before 28% (23 of 82), after 12% (4 of 32))

| | |
|---|---|
| Signals | 150 in the file, 114 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 24%: 27 of 114 (95% interval 17% to 32%) |
| Baseline 1: same organisations, random days away from the signal's own window | 14% (organisation level; after the signal: 24%; n=114) |
| Baseline 2: matched organisations without the signal | 6.0% (226 control organisations) |
| Same organisations, same length of time just before the signal | 21% |
| Lift over random days | 1.66 (95% interval 0.96 to 2.89) |
| Lift over matched organisations | 3.77 (95% interval 1.74 to 8.17) |
| Lead time (signal to tender) | median 157.0 days; middle half 98.5 to 223.5; 96% at least 30 days ahead (n=27) |
| Real tenders in scope | 10169; caught 39 (0.4%); missed 10130 |
| Of those in Viran's dataset | 114 in scope, 0 caught |

## What to tune: how many days after the budget was published we still wait (365 / 540 / 730)
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 137 | 22% (30) | 0.4% (37 of 10169) | 2.37 |
| balanced | 540 | 114 | 24% (27) | 0.4% (39 of 10169) | 1.66 |
| wide | 730 | 98 | 27% (26) | 0.4% (40 of 10169) | 1.21 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 114 scoreable signals (need 30)
- PASS **hit rate**: 24%, 95% interval 17% to 32% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.66 (95% interval 0.96 to 2.89) over a baseline of 14%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.77 (95% interval 1.74 to 8.17) over a baseline of 6.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 157.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-11-01: before 28% (23 of 82), after 12% (4 of 32)

## Leakage
- Signals with any linked tender: 39. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (3.7%). Signals dated by an archive copy or an estimate: 71. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-11-01: before 28% (23 of 82), after 12% (4 of 32). Does not hold.

## Organisations
- 82 organisations in the signals, 82 found as buyers in the corpus (82 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-12-04: Bømlo kommune, Budget 2022, brannbil: Ny brannbil (NOK 1,000,000). [source](https://pub.framsikt.net/2022/bomlo/bm-2022-plan_22-25/content/data/investmentgraph/2022/s1/investering/8.json)  
  **Predicted** If a Norwegian municipality or county budget names a vehicle as an investment line with money in the budget year, expect a call for tenders from that body for the same item within 540 days of the day the budget was published. Window closes 2023-05-28.  
  **Happened** 2022-05-10, 157 days later: Bømlo kommune, Ny brannbil til Bømlo brann og redning med tilhørende service. [doffin:2022-340956](https://doffin.no/notices/2022-340956)
- **Saw** 2022-11-18: Harstad kommune, Budget 2023, feiebil: Sama: Feiebil (NOK 4,750,000). [source](https://pub.framsikt.net/2023/harstad/bm-2023-%C3%B8p23-26/content/data/investmentgraph/2023/s1/investering/0/10.json)  
  **Predicted** If a Norwegian municipality or county budget names a vehicle as an investment line with money in the budget year, expect a call for tenders from that body for the same item within 540 days of the day the budget was published. Window closes 2024-05-11.  
  **Happened** 2023-02-23, 97 days later: Harstad kommune, Anskaffelse av feiebil. [doffin:2023-663229](https://doffin.no/notices/2023-663229)
- **Saw** 2022-11-30: Sunndal kommune, Budget 2023, feiebil: Elektrisk feiebil (NOK 5,300,000). [source](https://pub.framsikt.net/2023/sunndal/bm-2023-%C3%B8konomi-_og_handlingsplan_2023-2026/content/data/investmentgraph/2023/s1/investering/0/60.json)  
  **Predicted** If a Norwegian municipality or county budget names a vehicle as an investment line with money in the budget year, expect a call for tenders from that body for the same item within 540 days of the day the budget was published. Window closes 2024-05-23.  
  **Happened** 2023-01-23, 54 days later: Sunndal kommune, Innkjøp ny EL-feiebil. [doffin:2023-682799](https://doffin.no/notices/2023-682799)
- **Saw** 2024-05-15: Trøndelag fylkeskommune, Budget 2024, baat: Ladeinfrastruktur hurtigbåtkaier Tr.heim og Brekstad (NOK 7,400,000). [source](https://pub.framsikt.net/2024/trondelag/bm-2024-%C3%B8konomiplankapitler_p%C3%A5_web_-_test/content/data/investmentgraph/2024/s1/investering/0/5.json)  
  **Predicted** If a Norwegian municipality or county budget names a vehicle as an investment line with money in the budget year, expect a call for tenders from that body for the same item within 540 days of the day the budget was published. Window closes 2025-11-06.  
  **Happened** 2025-05-05, 355 days later: Nordland fylkeskommune ; Vestland fylkeskommune ; Trøndelag fylkeskommune, Detaljprosjektering og verifikasjon av konsept for Fremtidens Hurtigbåt. [doffin:2025-106891](https://doffin.no/notices/2025-106891)
- **Saw** 2024-11-01: Sandnes kommune, Budget 2025, gressklipper: Robotgressklippere (NOK 1,099,400). [source](https://pub.framsikt.net/2025/sandnes/bm-2025-h%C3%B8p25/content/data/investmentgraph/2025/s1/investering/0/4.json)  
  **Predicted** If a Norwegian municipality or county budget names a vehicle as an investment line with money in the budget year, expect a call for tenders from that body for the same item within 540 days of the day the budget was published. Window closes 2026-04-25.  
  **Happened** 2025-06-11, 222 days later: Sandnes kommune, Robotklippere med flåtestyringssystem. [doffin:2025-109069](https://doffin.no/notices/2025-109069)

Signals with no tender (false alarms): 2024-11-22 Andøy kommune; 2022-11-30 Kragerø kommune; 2024-10-24 Sola kommune.
Tenders with no signal (misses): [doffin:2026-118461](https://doffin.no/notices/2026-118461) 2026-11-28; [doffin:2026-118474](https://doffin.no/notices/2026-118474) 2026-11-28; [doffin:2026-118476](https://doffin.no/notices/2026-118476) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-28; plus lab/corpus_extra/w4-budget-lines-no-doffin.jsonl (62784 tenders). Thresholds: lab/bench.py, top of file.

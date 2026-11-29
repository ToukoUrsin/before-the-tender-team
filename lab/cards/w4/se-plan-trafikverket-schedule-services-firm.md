# PROVEN: Sweden: Trafikverket procurement schedule, services (mostly design and engineering consultancy) marked decided

**Idea.** The Swedish Transport Administration publishes every month an Excel list of all procurements it plans: object, type, planned advertisement month, cost band.
**Rule.** If a services contract is marked decided in Trafikverket's procurement schedule, expect a TED contract notice from Trafikverket with the three most distinctive words of the line's name in one sentence, within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Trafikverket procurement schedule (inköpstidsplan), monthly Excel file; 10 archive copies March 2022 to October 2026

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 450 in the file, 314 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 37%: 115 of 314 (95% interval 31% to 42%) |
| Baseline 1: same organisations, random days away from the signal's own window | 5.3% (organisation level; after the signal: 37%; n=314) |
| Baseline 2: matched organisations without the signal | 0% (5 control organisations) |
| Same organisations, same length of time just before the signal | 11% |
| Lift over random days | 6.73 (95% interval 4.15 to 10.90) |
| Lift over matched organisations | 231.00 (95% interval 14.42 to 3699.21) |
| Lead time (signal to tender) | median 63.0 days; middle half 23.0 to 165.0; 72% at least 30 days ahead (n=115) |
| Real tenders in scope | 2911; caught 172 (5.9%); missed 2739 |
| Of those in Viran's dataset | 4 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 398 | 29% (117) | 4.5% (130 of 2911) | 9.19 |
| balanced | 365 | 314 | 37% (115) | 5.9% (172 of 2911) | 6.73 |
| wide | 540 | 314 | 38% (120) | 6.2% (181 of 2911) | 5.06 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 314 scoreable signals (need 30)
- PASS **hit rate**: 37%, 95% interval 31% to 42% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 6.73 (95% interval 4.15 to 10.90) over a baseline of 5.3%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 231.00 (95% interval 14.42 to 3699.21) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 63.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-05-03: before 32% (74 of 233), after 51% (41 of 81)

## Leakage
- Signals with any linked tender: 166. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 8 (7.0%). Signals dated by an archive copy or an estimate: 450. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-05-03: before 32% (74 of 233), after 51% (41 of 81). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-10-03: Trafikverket, Lokaliseringsutredning Rv 19 Härlöv-Karpalund förbifart 2+1 | Tjänst | planned advertisement 2022-11-01 | 5 - 10 Mkr | Säker (TRV-PLAN-9129). [source](http://web.archive.org/web/20221003184901/https://bransch.trafikverket.se/contentassets/ed80734abecc4d819894d2cdb6e42676/trafikverkets_inkopstidplan_221001.xlsx)  
  **Predicted** If a services contract is marked decided in Trafikverket's procurement schedule, expect a TED contract notice from Trafikverket with the three most distinctive words of the line's name in one sentence, within 365 days. Window closes 2023-10-03.  
  **Happened** 2022-12-05, 63 days later: Trafikverket Myndighet, Lokaliseringsutredning Rv 19 Härlöv-Karpalund förbifart 2+1. [ted:674111-2022](https://ted.europa.eu/en/notice/-/detail/674111-2022)
- **Saw** 2023-04-03: Trafikverket, Projektledare till produktion inom väg, Investering; enhet IVväv1 | Services | planned advertisement 2023-03-01 | 5 - 10 Mkr | Decided (TRV-PLAN-11207). [source](http://web.archive.org/web/20230403041333/https://bransch.trafikverket.se/contentassets/8f649f1f5a0e4ebfa2c5add9b63ed9a3/the_swedish_administration_procurement_plan_20230301.xlsx)  
  **Predicted** If a services contract is marked decided in Trafikverket's procurement schedule, expect a TED contract notice from Trafikverket with the three most distinctive words of the line's name in one sentence, within 365 days. Window closes 2024-04-02.  
  **Happened** 2023-04-11, 8 days later: Trafikverket Myndighet, Projektledare för projekt inom Investering, enhet: IVväv4. [ted:218696-2023](https://ted.europa.eu/en/notice/-/detail/218696-2023)
- **Saw** 2024-05-03: Trafikverket, P9997 Omgivningskontroll av sättningar, Program Mälarbanan | Services | planned advertisement 2024-05-01 | 10 - 25 Mkr | Decided (TRV-PLAN-14253). [source](http://web.archive.org/web/20240503051917/https://bransch.trafikverket.se/contentassets/8f649f1f5a0e4ebfa2c5add9b63ed9a3/the_swedish_administration_procurement_plan_20240501.xlsx)  
  **Predicted** If a services contract is marked decided in Trafikverket's procurement schedule, expect a TED contract notice from Trafikverket with the three most distinctive words of the line's name in one sentence, within 365 days. Window closes 2025-05-03.  
  **Happened** 2024-10-14, 164 days later: Trafikverket Myndighet, Kontroller av hydrogeologisk omgivningspåverkan  avseende grundvattenmätning och sättningskontroller inom Program Mälarbanan,. [ted:618624-2024](https://ted.europa.eu/en/notice/-/detail/618624-2024)
- **Saw** 2024-06-13: Trafikverket, Byggledning och projektering för underhållsbeläggning i region Södra | Tjänst | planned advertisement 2024-09-01 | 5 - 10 Mkr | Säker (TRV-PLAN-14442). [source](http://web.archive.org/web/20240613022705/https://bransch.trafikverket.se/contentassets/ed80734abecc4d819894d2cdb6e42676/inkopstidsplan-240601.xlsx)  
  **Predicted** If a services contract is marked decided in Trafikverket's procurement schedule, expect a TED contract notice from Trafikverket with the three most distinctive words of the line's name in one sentence, within 365 days. Window closes 2025-06-13.  
  **Happened** 2024-07-05, 22 days later: Trafikverket Myndighet, Byggledning och projektering för underhållsbeläggning i region Mellersta, S-län. [ted:402913-2024](https://ted.europa.eu/en/notice/-/detail/402913-2024)
- **Saw** 2024-06-13: Trafikverket, Väg 262 Danderyd-Rösjön GC-väg Vägplan | Tjänst | planned advertisement 2024-10-01 | 5 - 10 Mkr | Säker (TRV-PLAN-14507). [source](http://web.archive.org/web/20240613022705/https://bransch.trafikverket.se/contentassets/ed80734abecc4d819894d2cdb6e42676/inkopstidsplan-240601.xlsx)  
  **Predicted** If a services contract is marked decided in Trafikverket's procurement schedule, expect a TED contract notice from Trafikverket with the three most distinctive words of the line's name in one sentence, within 365 days. Window closes 2025-06-13.  
  **Happened** 2025-02-18, 250 days later: Trafikverket Myndighet, Väg 262 Danderyd-Rösjön GC-väg Vägplan. [ted:109543-2025](https://ted.europa.eu/en/notice/-/detail/109543-2025)

Signals with no tender (false alarms): 2022-04-06 Trafikverket (TRV-PLAN-7235); 2022-10-03 Trafikverket (TRV-PLAN-9777); 2024-05-03 Trafikverket (TRV-PLAN-14391).
Tenders with no signal (misses): [ted:824712-2026](https://ted.europa.eu/en/notice/-/detail/824712-2026) 2026-11-27; [ted:825653-2026](https://ted.europa.eu/en/notice/-/detail/825653-2026) 2026-11-27; [ted:826188-2026](https://ted.europa.eu/en/notice/-/detail/826188-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

# PROVEN: Sweden: Trafikverket procurement schedule lines (all kinds)

**Idea.** The Swedish Transport Administration publishes every month an Excel list of all procurements it plans: object, type, planned advertisement month, cost band.
**Rule.** If a line appears in Trafikverket's procurement schedule, expect a TED contract notice from Trafikverket with the three most distinctive words of the line's name close together, within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Trafikverket procurement schedule (inköpstidsplan), monthly Excel file; 10 archive copies March 2022 to October 2026

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 3457 in the file, 2549 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 15%: 370 of 2549 (95% interval 13% to 16%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.8% (organisation level; after the signal: 15%; n=2549) |
| Baseline 2: matched organisations without the signal | 0.0% (5 control organisations) |
| Same organisations, same length of time just before the signal | 5.2% |
| Lift over random days | 3.04 (95% interval 2.49 to 3.70) |
| Lift over matched organisations | 529.29 (95% interval 50.77 to 5517.86) |
| Lead time (signal to tender) | median 151.0 days; middle half 60.0 to 210.0; 87% at least 30 days ahead (n=370) |
| Real tenders in scope | 2911; caught 533 (18%); missed 2378 |
| Of those in Viran's dataset | 4 in scope, 3 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 3143 | 9.6% (302) | 11% (329 of 2911) | 3.44 |
| balanced | 365 | 2549 | 15% (370) | 18% (533 of 2911) | 3.04 |
| wide | 540 | 2549 | 17% (436) | 21% (611 of 2911) | 2.74 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2549 scoreable signals (need 30)
- PASS **hit rate**: 15%, 95% interval 13% to 16% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.04 (95% interval 2.49 to 3.70) over a baseline of 4.8%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 529.29 (95% interval 50.77 to 5517.86) over a baseline of 0.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 151.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-05-03: before 11% (224 of 1977), after 26% (146 of 572)

## Leakage
- Signals with any linked tender: 642. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 11 (3.0%). Signals dated by an archive copy or an estimate: 3457. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-05-03: before 11% (224 of 1977), after 26% (146 of 572). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-10-03: Trafikverket, För utförande av underhållsbeläggningar i Kronoberg och Blekinge län samt Distrikt Södra Skåne, Varm, Värme och Bär | Entreprenad | planned advertisement 2022-11-01 | 100 - 300 Mkr | Säker (TRV-PLAN-9888). [source](http://web.archive.org/web/20221003184901/https://bransch.trafikverket.se/contentassets/ed80734abecc4d819894d2cdb6e42676/trafikverkets_inkopstidplan_221001.xlsx)  
  **Predicted** If a line appears in Trafikverket's procurement schedule, expect a TED contract notice from Trafikverket with the three most distinctive words of the line's name close together, within 365 days. Window closes 2023-10-03.  
  **Happened** 2022-12-02, 60 days later: Trafikverket Myndighet, För utförande av underhållsbeläggningar i Kronoberg och Blekinge län samt Distrikt Södra Skåne, Varm, Värme och TSK. [ted:671581-2022](https://ted.europa.eu/en/notice/-/detail/671581-2022)
- **Saw** 2022-10-03: Trafikverket, Framtagning av VP, FU och BPU för Väg 1758 Holmared-Töllsjö | Tjänst | planned advertisement 2022-10-01 | 5 - 10 Mkr | Säker (TRV-PLAN-8768). [source](http://web.archive.org/web/20221003184901/https://bransch.trafikverket.se/contentassets/ed80734abecc4d819894d2cdb6e42676/trafikverkets_inkopstidplan_221001.xlsx)  
  **Predicted** If a line appears in Trafikverket's procurement schedule, expect a TED contract notice from Trafikverket with the three most distinctive words of the line's name close together, within 365 days. Window closes 2023-10-03.  
  **Happened** 2022-10-24, 21 days later: Trafikverket Myndighet, Framtagning av VP, FU och BPU för Väg 1758 Holmared-Töllsjö. [ted:585068-2022](https://ted.europa.eu/en/notice/-/detail/585068-2022)
- **Saw** 2024-05-03: Trafikverket, Drift och underhåll av VViS-stationer, trafiksignaler och övrig ITS-utrustning i norra regionen | Contract | planned advertisement 2024-11-01 | 25 - 50 Mkr | Preliminary (TRV-PLAN-13618). [source](http://web.archive.org/web/20240503051917/https://bransch.trafikverket.se/contentassets/8f649f1f5a0e4ebfa2c5add9b63ed9a3/the_swedish_administration_procurement_plan_20240501.xlsx)  
  **Predicted** If a line appears in Trafikverket's procurement schedule, expect a TED contract notice from Trafikverket with the three most distinctive words of the line's name close together, within 365 days. Window closes 2025-05-03.  
  **Happened** 2024-11-29, 210 days later: Trafikverket Myndighet, Drift och underhåll av VViS-stationer, trafiksignaler och övrig ITS-utrustning i Sydöstra Regionen. [ted:729302-2024](https://ted.europa.eu/en/notice/-/detail/729302-2024)
- **Saw** 2024-05-03: Trafikverket, VSB Paket 1 hallsberg örebro vingåker F (ca 126) | Contract | planned advertisement 2024-05-01 | 10 - 25 Mkr | Very Preliminary (TRV-PLAN-11844). [source](http://web.archive.org/web/20240503051917/https://bransch.trafikverket.se/contentassets/8f649f1f5a0e4ebfa2c5add9b63ed9a3/the_swedish_administration_procurement_plan_20240501.xlsx)  
  **Predicted** If a line appears in Trafikverket's procurement schedule, expect a TED contract notice from Trafikverket with the three most distinctive words of the line's name close together, within 365 days. Window closes 2025-05-03.  
  **Happened** 2025-02-10, 283 days later: Trafikverket Myndighet, Hallsberg – Sköldinge KTL-upprustning & spårbyte, framtagande av förfrågningsunderlag. [ted:88010-2025](https://ted.europa.eu/en/notice/-/detail/88010-2025)
- **Saw** 2024-07-05: Trafikverket, Handläggare för godkännandeprocessen och Teknisk säkerhetsstyrning Signal och Banöverbyggnad - Dynamiskt inköpssystem (DIS) | Services | planned advertisement 2025-01-01 | 25 - 50 Mkr | Preliminary (TRV-PLAN-14755). [source](http://web.archive.org/web/20240705174330/https://bransch.trafikverket.se/contentassets/8f649f1f5a0e4ebfa2c5add9b63ed9a3/inkopstidsplan-eng.xlsx)  
  **Predicted** If a line appears in Trafikverket's procurement schedule, expect a TED contract notice from Trafikverket with the three most distinctive words of the line's name close together, within 365 days. Window closes 2025-07-05.  
  **Happened** 2024-12-02, 150 days later: Trafikverket Myndighet, Ramavtal Handläggare för godkännandeprocessen och Teknisk säkerhetsstyrning – Signal och Banöverbyggnad (Uppdragskonsult). [ted:735223-2024](https://ted.europa.eu/en/notice/-/detail/735223-2024)

Signals with no tender (false alarms): 2022-04-06 Trafikverket (TRV-PLAN-6684); 2022-10-03 Trafikverket (TRV-PLAN-9494); 2024-05-03 Trafikverket (TRV-PLAN-13714).
Tenders with no signal (misses): [ted:825653-2026](https://ted.europa.eu/en/notice/-/detail/825653-2026) 2026-11-27; [ted:826421-2026](https://ted.europa.eu/en/notice/-/detail/826421-2026) 2026-11-27; [ted:826836-2026](https://ted.europa.eu/en/notice/-/detail/826836-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

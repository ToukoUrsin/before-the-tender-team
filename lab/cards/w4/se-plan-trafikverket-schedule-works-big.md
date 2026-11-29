# PROVEN: Sweden: Trafikverket procurement schedule, works contracts of 50 million SEK or more, any status

**Idea.** The Swedish Transport Administration publishes every month an Excel list of all procurements it plans: object, type, planned advertisement month, cost band.
**Rule.** If a works contract of 50 million SEK or more appears in Trafikverket's procurement schedule, expect a TED contract notice for works (CPV 45) from Trafikverket with the three most distinctive words of the line's name in one sentence, within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Trafikverket procurement schedule (inköpstidsplan), monthly Excel file; 10 archive copies March 2022 to October 2026

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 854 in the file, 621 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 21%: 128 of 621 (95% interval 18% to 24%) |
| Baseline 1: same organisations, random days away from the signal's own window | 8.5% (organisation level; after the signal: 21%; n=621) |
| Baseline 2: matched organisations without the signal | 0% (5 control organisations) |
| Same organisations, same length of time just before the signal | 5.8% |
| Lift over random days | 2.41 (95% interval 1.79 to 3.25) |
| Lift over matched organisations | 257.00 (95% interval 16.02 to 4122.02) |
| Lead time (signal to tender) | median 167.0 days; middle half 96.2 to 207.2; 94% at least 30 days ahead (n=128) |
| Real tenders in scope | 812; caught 192 (24%); missed 620 |
| Of those in Viran's dataset | 2 in scope, 2 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 757 | 12% (93) | 13% (108 of 812) | 2.81 |
| balanced | 365 | 621 | 21% (128) | 24% (192 of 812) | 2.41 |
| wide | 540 | 621 | 25% (155) | 28% (228 of 812) | 2.12 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 621 scoreable signals (need 30)
- PASS **hit rate**: 21%, 95% interval 18% to 24% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.41 (95% interval 1.79 to 3.25) over a baseline of 8.5%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 257.00 (95% interval 16.02 to 4122.02) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 167.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-05-03: before 17% (85 of 494), after 34% (43 of 127)

## Leakage
- Signals with any linked tender: 230. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (0.8%). Signals dated by an archive copy or an estimate: 854. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-05-03: before 17% (85 of 494), after 34% (43 of 127). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-04-06: Trafikverket, För utförande av projekt Holmfors-Sandträsk | Entreprenad | planned advertisement 2022-09-01 | 100 - 300 Mkr | Osäker (TRV-PLAN-8443). [source](http://web.archive.org/web/20220406161103/https://bransch.trafikverket.se/contentassets/ed80734abecc4d819894d2cdb6e42676/trafikverkets_inkopstidplan_220301.xlsx)  
  **Predicted** If a works contract of 50 million SEK or more appears in Trafikverket's procurement schedule, expect a TED contract notice for works (CPV 45) from Trafikverket with the three most distinctive words of the line's name in one sentence, within 365 days. Window closes 2023-04-06.  
  **Happened** 2022-12-27, 265 days later: Trafikverket Myndighet, För utförande av projekt Holmfors-Sandträsk. [ted:727066-2022](https://ted.europa.eu/en/notice/-/detail/727066-2022)
- **Saw** 2022-10-03: Trafikverket, E20 Trafikplats Marieberg norra - entreprenad | Entreprenad | planned advertisement 2023-03-01 | 100 - 300 Mkr | Säker (TRV-PLAN-9879). [source](http://web.archive.org/web/20221003184901/https://bransch.trafikverket.se/contentassets/ed80734abecc4d819894d2cdb6e42676/trafikverkets_inkopstidplan_221001.xlsx)  
  **Predicted** If a works contract of 50 million SEK or more appears in Trafikverket's procurement schedule, expect a TED contract notice for works (CPV 45) from Trafikverket with the three most distinctive words of the line's name in one sentence, within 365 days. Window closes 2023-10-03.  
  **Happened** 2023-04-28, 207 days later: Trafikverket Myndighet, E20 Trafikplats Marieberg norra - entreprenad. [ted:252713-2023](https://ted.europa.eu/en/notice/-/detail/252713-2023)
- **Saw** 2024-05-03: Trafikverket, Utförande av Vägmarkeringar inom Västernorrlands län (Y) | Contract | planned advertisement 2024-09-01 | 50 - 100 Mkr | Decided (TRV-PLAN-13634). [source](http://web.archive.org/web/20240503051917/https://bransch.trafikverket.se/contentassets/8f649f1f5a0e4ebfa2c5add9b63ed9a3/the_swedish_administration_procurement_plan_20240501.xlsx)  
  **Predicted** If a works contract of 50 million SEK or more appears in Trafikverket's procurement schedule, expect a TED contract notice for works (CPV 45) from Trafikverket with the three most distinctive words of the line's name in one sentence, within 365 days. Window closes 2025-05-03.  
  **Happened** 2024-10-17, 167 days later: Trafikverket Myndighet, Utförande av Vägmarkeringar inom Västernorrlands län (Y). [ted:628892-2024](https://ted.europa.eu/en/notice/-/detail/628892-2024)
- **Saw** 2025-05-28: Trafikverket, Avseende Drift och Underhåll av kraftförsörjningsanläggningar järnväg, Underhållsregion Mellersta | Contract | planned advertisement 2025-05-01 | 100 - 300 Mkr | Decided (TRV-PLAN-16447). [source](http://web.archive.org/web/20250528093758/https://bransch.trafikverket.se/contentassets/8f649f1f5a0e4ebfa2c5add9b63ed9a3/inkopstidsplan-eng-250501.xlsx)  
  **Predicted** If a works contract of 50 million SEK or more appears in Trafikverket's procurement schedule, expect a TED contract notice for works (CPV 45) from Trafikverket with the three most distinctive words of the line's name in one sentence, within 365 days. Window closes 2026-05-28.  
  **Happened** 2025-08-27, 91 days later: Trafikverket Myndighet, Avseende  Drift och Underhåll av kraftförsörjningsanläggningar järnväg, Underhållsregion Mellersta. [ted:559459-2025](https://ted.europa.eu/en/notice/-/detail/559459-2025)
- **Saw** 2025-05-28: Trafikverket, Utförandeentreprenad Lv 757 Ny infart/Förbifart Linghem, Östergötlands län | Contract | planned advertisement 2025-05-01 | 100 - 300 Mkr | Decided (TRV-PLAN-12163). [source](http://web.archive.org/web/20250528093758/https://bransch.trafikverket.se/contentassets/8f649f1f5a0e4ebfa2c5add9b63ed9a3/inkopstidsplan-eng-250501.xlsx)  
  **Predicted** If a works contract of 50 million SEK or more appears in Trafikverket's procurement schedule, expect a TED contract notice for works (CPV 45) from Trafikverket with the three most distinctive words of the line's name in one sentence, within 365 days. Window closes 2026-05-28.  
  **Happened** 2025-07-02, 35 days later: Trafikverket Myndighet, Utförandeentreprenad Lv 757 Ny infart/Förbifart Linghem, Östergötlands län. [ted:429260-2025](https://ted.europa.eu/en/notice/-/detail/429260-2025)

Signals with no tender (false alarms): 2022-04-06 Trafikverket (TRV-PLAN-8480); 2022-04-06 Trafikverket (TRV-PLAN-5966); 2024-05-03 Trafikverket (TRV-PLAN-12184).
Tenders with no signal (misses): [ted:826421-2026](https://ted.europa.eu/en/notice/-/detail/826421-2026) 2026-11-27; [ted:803631-2026](https://ted.europa.eu/en/notice/-/detail/803631-2026) 2026-11-18; [ted:796199-2026](https://ted.europa.eu/en/notice/-/detail/796199-2026) 2026-11-16.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

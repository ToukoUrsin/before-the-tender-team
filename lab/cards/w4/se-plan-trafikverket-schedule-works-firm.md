# PROVEN: Sweden: Trafikverket procurement schedule, works contracts marked decided, 50 million SEK or more

**Idea.** The Swedish Transport Administration publishes every month an Excel list of all procurements it plans: object, type, planned advertisement month, cost band.
**Rule.** If a works contract of 50 million SEK or more is marked decided in Trafikverket's procurement schedule, expect a TED contract notice for works (CPV 45) from Trafikverket with the three most distinctive words of the line's name in one sentence, within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Trafikverket procurement schedule (inköpstidsplan), monthly Excel file; 10 archive copies March 2022 to October 2026

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 325 in the file, 225 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 41%: 93 of 225 (95% interval 35% to 48%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.5% (organisation level; after the signal: 41%; n=225) |
| Baseline 2: matched organisations without the signal | 0% (5 control organisations) |
| Same organisations, same length of time just before the signal | 9.3% |
| Lift over random days | 6.16 (95% interval 3.70 to 10.26) |
| Lift over matched organisations | 187.00 (95% interval 11.68 to 2993.64) |
| Lead time (signal to tender) | median 154.0 days; middle half 79.0 to 197.0; 94% at least 30 days ahead (n=93) |
| Real tenders in scope | 812; caught 142 (17%); missed 670 |
| Of those in Viran's dataset | 2 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 287 | 23% (66) | 9.6% (78 of 812) | 4.50 |
| balanced | 365 | 225 | 41% (93) | 17% (142 of 812) | 6.16 |
| wide | 540 | 225 | 46% (103) | 20% (163 of 812) | 6.37 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 225 scoreable signals (need 30)
- PASS **hit rate**: 41%, 95% interval 35% to 48% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 6.16 (95% interval 3.70 to 10.26) over a baseline of 6.5%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 187.00 (95% interval 11.68 to 2993.64) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 154.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-05-03: before 37% (62 of 167), after 53% (31 of 58)

## Leakage
- Signals with any linked tender: 139. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (1.1%). Signals dated by an archive copy or an estimate: 325. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-05-03: before 37% (62 of 167), after 53% (31 of 58). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-04-06: Trafikverket, E22 Helge å, broar Kristianstad, Produktion | Entreprenad | planned advertisement 2022-06-01 | 100 - 300 Mkr | Säker (TRV-PLAN-6126). [source](http://web.archive.org/web/20220406161103/https://bransch.trafikverket.se/contentassets/ed80734abecc4d819894d2cdb6e42676/trafikverkets_inkopstidplan_220301.xlsx)  
  **Predicted** If a works contract of 50 million SEK or more is marked decided in Trafikverket's procurement schedule, expect a TED contract notice for works (CPV 45) from Trafikverket with the three most distinctive words of the line's name in one sentence, within 365 days. Window closes 2023-04-06.  
  **Happened** 2022-06-24, 79 days later: Trafikverket Myndighet, E22 Helge å, broar Kristianstad, Produktion. [ted:337190-2022](https://ted.europa.eu/en/notice/-/detail/337190-2022)
- **Saw** 2023-04-03: Trafikverket, Utförande av Basunderhåll väg på allmänna vägar inom område Malung inom Dalarnas län | Contract | planned advertisement 2023-10-01 | 100 - 300 Mkr | Decided (TRV-PLAN-10934). [source](http://web.archive.org/web/20230403041333/https://bransch.trafikverket.se/contentassets/8f649f1f5a0e4ebfa2c5add9b63ed9a3/the_swedish_administration_procurement_plan_20230301.xlsx)  
  **Predicted** If a works contract of 50 million SEK or more is marked decided in Trafikverket's procurement schedule, expect a TED contract notice for works (CPV 45) from Trafikverket with the three most distinctive words of the line's name in one sentence, within 365 days. Window closes 2024-04-02.  
  **Happened** 2023-10-17, 197 days later: Trafikverket Myndighet, Utförande av Basunderhåll väg på allmänna vägar inom område Malung inom Dalarnas län. [ted:627518-2023](https://ted.europa.eu/en/notice/-/detail/627518-2023)
- **Saw** 2023-04-03: Trafikverket, Ostlänken, Entreprenad Gerstaberg | Contract | planned advertisement 2023-11-01 | > 1000 Mkr | Decided (TRV-PLAN-11236). [source](http://web.archive.org/web/20230403041333/https://bransch.trafikverket.se/contentassets/8f649f1f5a0e4ebfa2c5add9b63ed9a3/the_swedish_administration_procurement_plan_20230301.xlsx)  
  **Predicted** If a works contract of 50 million SEK or more is marked decided in Trafikverket's procurement schedule, expect a TED contract notice for works (CPV 45) from Trafikverket with the three most distinctive words of the line's name in one sentence, within 365 days. Window closes 2024-04-02.  
  **Happened** 2023-11-03, 214 days later: Trafikverket Myndighet, Utförandeentreprenad OLE1110 Gerstaberg, Ostlänken. [ted:668888-2023](https://ted.europa.eu/en/notice/-/detail/668888-2023)
- **Saw** 2024-05-03: Trafikverket, Utförande av Vägmarkeringar inom Jämtlands län (Z) | Contract | planned advertisement 2024-09-01 | 50 - 100 Mkr | Decided (TRV-PLAN-13633). [source](http://web.archive.org/web/20240503051917/https://bransch.trafikverket.se/contentassets/8f649f1f5a0e4ebfa2c5add9b63ed9a3/the_swedish_administration_procurement_plan_20240501.xlsx)  
  **Predicted** If a works contract of 50 million SEK or more is marked decided in Trafikverket's procurement schedule, expect a TED contract notice for works (CPV 45) from Trafikverket with the three most distinctive words of the line's name in one sentence, within 365 days. Window closes 2025-05-03.  
  **Happened** 2024-10-04, 154 days later: Trafikverket Myndighet, Utförande av Vägmarkeringar inom Jämtlands län (Z). [ted:600055-2024](https://ted.europa.eu/en/notice/-/detail/600055-2024)
- **Saw** 2025-05-28: Trafikverket, NBE5402 Norrbotniabanan-Bangårdsombyggnad Luleå C, utförandeentreprenad | Contract | planned advertisement 2025-05-01 | 700 - 1000 Mkr | Decided (TRV-PLAN-15760). [source](http://web.archive.org/web/20250528093758/https://bransch.trafikverket.se/contentassets/8f649f1f5a0e4ebfa2c5add9b63ed9a3/inkopstidsplan-eng-250501.xlsx)  
  **Predicted** If a works contract of 50 million SEK or more is marked decided in Trafikverket's procurement schedule, expect a TED contract notice for works (CPV 45) from Trafikverket with the three most distinctive words of the line's name in one sentence, within 365 days. Window closes 2026-05-28.  
  **Happened** 2025-07-03, 36 days later: Trafikverket Myndighet, NBE5402 Norrbotniabanan-Bangårdsombyggnad Luleå C, utförandeentreprenad. [ted:432703-2025](https://ted.europa.eu/en/notice/-/detail/432703-2025)

Signals with no tender (false alarms): 2022-04-06 Trafikverket (TRV-PLAN-8480); 2022-04-06 Trafikverket (TRV-PLAN-6885); 2024-05-03 Trafikverket (TRV-PLAN-11339).
Tenders with no signal (misses): [ted:826421-2026](https://ted.europa.eu/en/notice/-/detail/826421-2026) 2026-11-27; [ted:821601-2026](https://ted.europa.eu/en/notice/-/detail/821601-2026) 2026-11-26; [ted:803631-2026](https://ted.europa.eu/en/notice/-/detail/803631-2026) 2026-11-18.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

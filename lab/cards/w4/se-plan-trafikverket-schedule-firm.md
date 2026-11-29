# PROVEN: Sweden: Trafikverket procurement schedule, lines marked decided and big enough for TED

**Idea.** The Swedish Transport Administration publishes every month an Excel list of all procurements it plans: object, type, planned advertisement month, cost band.
**Rule.** If a line marked decided, a service or a job of 50 million SEK or more, appears in Trafikverket's procurement schedule, expect a TED contract notice from Trafikverket with the three most distinctive words of the line's name close together, within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Trafikverket procurement schedule (inköpstidsplan), monthly Excel file; 10 archive copies March 2022 to October 2026

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 822 in the file, 579 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 36%: 211 of 579 (95% interval 33% to 40%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.9% (organisation level; after the signal: 36%; n=579) |
| Baseline 2: matched organisations without the signal | 0% (5 control organisations) |
| Same organisations, same length of time just before the signal | 11% |
| Lift over random days | 5.25 (95% interval 3.83 to 7.21) |
| Lift over matched organisations | 423.00 (95% interval 26.43 to 6769.06) |
| Lead time (signal to tender) | median 112.0 days; middle half 40.0 to 191.0; 81% at least 30 days ahead (n=211) |
| Real tenders in scope | 2911; caught 322 (11%); missed 2589 |
| Of those in Viran's dataset | 4 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 728 | 26% (188) | 7.4% (215 of 2911) | 5.84 |
| balanced | 365 | 579 | 36% (211) | 11% (322 of 2911) | 5.25 |
| wide | 540 | 579 | 40% (230) | 12% (354 of 2911) | 4.80 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 579 scoreable signals (need 30)
- PASS **hit rate**: 36%, 95% interval 33% to 40% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 5.25 (95% interval 3.83 to 7.21) over a baseline of 6.9%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 423.00 (95% interval 26.43 to 6769.06) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 112.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-05-03: before 32% (136 of 426), after 49% (75 of 153)

## Leakage
- Signals with any linked tender: 316. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 9 (4.3%). Signals dated by an archive copy or an estimate: 822. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-05-03: before 32% (136 of 426), after 49% (75 of 153). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-04-06: Trafikverket, Utförande av basunderhåll väg på allmänna vägar inom område Vimmerby inom Jönköpings län . #11807 | Entreprenad | planned advertisement 2022-11-01 | 100 - 300 Mkr | Säker (TRV-PLAN-6797). [source](http://web.archive.org/web/20220406161103/https://bransch.trafikverket.se/contentassets/ed80734abecc4d819894d2cdb6e42676/trafikverkets_inkopstidplan_220301.xlsx)  
  **Predicted** If a line marked decided, a service or a job of 50 million SEK or more, appears in Trafikverket's procurement schedule, expect a TED contract notice from Trafikverket with the three most distinctive words of the line's name close together, within 365 days. Window closes 2023-04-06.  
  **Happened** 2022-10-14, 191 days later: Trafikverket Myndighet, Utförande av basunderhåll väg på allmänna vägar inom område Vimmerby inom Jönköpings län. [ted:561319-2022](https://ted.europa.eu/en/notice/-/detail/561319-2022)
- **Saw** 2022-10-03: Trafikverket, Konsultuppdrag fackgranskning byggnadsverk, Västlänken | Tjänst | planned advertisement 2022-10-01 | 5 - 10 Mkr | Säker (TRV-PLAN-9927). [source](http://web.archive.org/web/20221003184901/https://bransch.trafikverket.se/contentassets/ed80734abecc4d819894d2cdb6e42676/trafikverkets_inkopstidplan_221001.xlsx)  
  **Predicted** If a line marked decided, a service or a job of 50 million SEK or more, appears in Trafikverket's procurement schedule, expect a TED contract notice from Trafikverket with the three most distinctive words of the line's name close together, within 365 days. Window closes 2023-10-03.  
  **Happened** 2022-10-21, 18 days later: Trafikverket Myndighet, Konsultuppdrag fackgranskning byggnadsverk, Västlänken, Västra Götalands län. [ted:582934-2022](https://ted.europa.eu/en/notice/-/detail/582934-2022)
- **Saw** 2023-04-03: Trafikverket, Ramavtal MTO-konsulter (Människa, Teknik och Organisation/Human Factor) | Services | planned advertisement 2023-04-01 | 50 - 100 Mkr | Decided (TRV-PLAN-11166). [source](http://web.archive.org/web/20230403041333/https://bransch.trafikverket.se/contentassets/8f649f1f5a0e4ebfa2c5add9b63ed9a3/the_swedish_administration_procurement_plan_20230301.xlsx)  
  **Predicted** If a line marked decided, a service or a job of 50 million SEK or more, appears in Trafikverket's procurement schedule, expect a TED contract notice from Trafikverket with the three most distinctive words of the line's name close together, within 365 days. Window closes 2024-04-02.  
  **Happened** 2023-11-24, 235 days later: Trafikverket Myndighet, Ramavtal resurskonsulter inom MTO-konsulter (Människa, Teknik  och Organisation/Human Factor). [ted:714572-2023](https://ted.europa.eu/en/notice/-/detail/714572-2023)
- **Saw** 2024-05-03: Trafikverket, För utförande av underhållsbeläggningar varmmassa i Region Södra, 2025-2027 | Contract | planned advertisement 2024-06-01 | 50 - 100 Mkr | Decided (TRV-PLAN-14193). [source](http://web.archive.org/web/20240503051917/https://bransch.trafikverket.se/contentassets/8f649f1f5a0e4ebfa2c5add9b63ed9a3/the_swedish_administration_procurement_plan_20240501.xlsx)  
  **Predicted** If a line marked decided, a service or a job of 50 million SEK or more, appears in Trafikverket's procurement schedule, expect a TED contract notice from Trafikverket with the three most distinctive words of the line's name close together, within 365 days. Window closes 2025-05-03.  
  **Happened** 2024-06-12, 40 days later: Trafikverket Myndighet, För utförande av underhållsbeläggningar varmmassa i Region Södra, 2025-2026. [ted:345939-2024](https://ted.europa.eu/en/notice/-/detail/345939-2024)
- **Saw** 2025-05-28: Trafikverket, Upprättande av förfrågningsunderlag och bygghandling Säffle mellanplattform | Services | planned advertisement 2025-09-01 | 5 - 10 Mkr | Decided (TRV-PLAN-16311). [source](http://web.archive.org/web/20250528093758/https://bransch.trafikverket.se/contentassets/8f649f1f5a0e4ebfa2c5add9b63ed9a3/inkopstidsplan-eng-250501.xlsx)  
  **Predicted** If a line marked decided, a service or a job of 50 million SEK or more, appears in Trafikverket's procurement schedule, expect a TED contract notice from Trafikverket with the three most distinctive words of the line's name close together, within 365 days. Window closes 2026-05-28.  
  **Happened** 2025-09-17, 112 days later: Trafikverket Myndighet, Upprättande av förfrågningsunderlag och bygghandling Säffle mellanplattform. [ted:607269-2025](https://ted.europa.eu/en/notice/-/detail/607269-2025)

Signals with no tender (false alarms): 2022-04-06 Trafikverket (TRV-PLAN-7235); 2022-10-03 Trafikverket (TRV-PLAN-9724); 2024-05-03 Trafikverket (TRV-PLAN-13848).
Tenders with no signal (misses): [ted:824712-2026](https://ted.europa.eu/en/notice/-/detail/824712-2026) 2026-11-27; [ted:825653-2026](https://ted.europa.eu/en/notice/-/detail/825653-2026) 2026-11-27; [ted:826188-2026](https://ted.europa.eu/en/notice/-/detail/826188-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

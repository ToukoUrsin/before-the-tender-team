# PARTIAL: Sweden: Trafikverket procurement schedule, construction works lines

**Idea.** The Swedish Transport Administration publishes every month an Excel list of all procurements it plans: object, type, planned advertisement month, cost band.
**Rule.** If a line for a works contract appears in Trafikverket's procurement schedule, expect a TED contract notice from Trafikverket with the three most distinctive words of the line's name close together, within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Trafikverket procurement schedule (inköpstidsplan), monthly Excel file; 10 archive copies March 2022 to October 2026

**Verdict: PARTIAL.** fails: hit rate (10%, 95% interval 8.7% to 12% (lower end must reach 10%))

| | |
|---|---|
| Signals | 2218 in the file, 1627 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 10%: 164 of 1627 (95% interval 8.7% to 12%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.0% (organisation level; after the signal: 10%; n=1627) |
| Baseline 2: matched organisations without the signal | 0% (5 control organisations) |
| Same organisations, same length of time just before the signal | 2.5% |
| Lift over random days | 2.52 (95% interval 1.91 to 3.32) |
| Lift over matched organisations | 329.00 (95% interval 20.51 to 5277.86) |
| Lead time (signal to tender) | median 167.5 days; middle half 108.0 to 208.2; 95% at least 30 days ahead (n=164) |
| Real tenders in scope | 812; caught 229 (28%); missed 583 |
| Of those in Viran's dataset | 2 in scope, 2 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 2015 | 5.9% (119) | 16% (133 of 812) | 2.76 |
| balanced | 365 | 1627 | 10% (164) | 28% (229 of 812) | 2.52 |
| wide | 540 | 1627 | 12% (196) | 33% (271 of 812) | 2.24 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1627 scoreable signals (need 30)
- FAIL **hit rate**: 10%, 95% interval 8.7% to 12% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.52 (95% interval 1.91 to 3.32) over a baseline of 4.0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 329.00 (95% interval 20.51 to 5277.86) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 167.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-05-03: before 8.1% (104 of 1287), after 18% (60 of 340)

## Leakage
- Signals with any linked tender: 292. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (0.6%). Signals dated by an archive copy or an estimate: 2218. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-05-03: before 8.1% (104 of 1287), after 18% (60 of 340). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-10-03: Trafikverket, Underhåll av bro 14-614 Älvsborgsbron i Göteborg | Entreprenad | planned advertisement 2022-11-01 | 50 - 100 Mkr | Säker (TRV-PLAN-8905). [source](http://web.archive.org/web/20221003184901/https://bransch.trafikverket.se/contentassets/ed80734abecc4d819894d2cdb6e42676/trafikverkets_inkopstidplan_221001.xlsx)  
  **Predicted** If a line for a works contract appears in Trafikverket's procurement schedule, expect a TED contract notice from Trafikverket with the three most distinctive words of the line's name close together, within 365 days. Window closes 2023-10-03.  
  **Happened** 2023-01-16, 105 days later: Trafikverket Myndighet, Underhåll av bro 14-614 Älvsborgsbron i Göteborg. [ted:26485-2023](https://ted.europa.eu/en/notice/-/detail/26485-2023)
- **Saw** 2023-04-03: Trafikverket, För utförande av tunnelunderhåll jvg Sthlm 2024 | Contract | planned advertisement 2023-12-01 | 25 - 50 Mkr | Decided (TRV-PLAN-10926). [source](http://web.archive.org/web/20230403041333/https://bransch.trafikverket.se/contentassets/8f649f1f5a0e4ebfa2c5add9b63ed9a3/the_swedish_administration_procurement_plan_20230301.xlsx)  
  **Predicted** If a line for a works contract appears in Trafikverket's procurement schedule, expect a TED contract notice from Trafikverket with the three most distinctive words of the line's name close together, within 365 days. Window closes 2024-04-02.  
  **Happened** 2023-12-26, 267 days later: Trafikverket Myndighet, För utförande av tunnelunderhåll väg Sthlm 2024-2026. [ted:789047-2023](https://ted.europa.eu/en/notice/-/detail/789047-2023)
- **Saw** 2025-05-28: Trafikverket, Basunderhåll av järnvägsanläggningar Mälarbanan | Contract | planned advertisement 2025-12-01 | 500 - 700 Mkr | Preliminary (TRV-PLAN-16109). [source](http://web.archive.org/web/20250528093758/https://bransch.trafikverket.se/contentassets/8f649f1f5a0e4ebfa2c5add9b63ed9a3/inkopstidsplan-eng-250501.xlsx)  
  **Predicted** If a line for a works contract appears in Trafikverket's procurement schedule, expect a TED contract notice from Trafikverket with the three most distinctive words of the line's name close together, within 365 days. Window closes 2026-05-28.  
  **Happened** 2025-11-11, 167 days later: Trafikverket Myndighet, Basunderhåll i form av linjeunderhåll på järnvägsanläggning Mälarbanan. [ted:746711-2025](https://ted.europa.eu/en/notice/-/detail/746711-2025)
- **Saw** 2025-05-28: Trafikverket, För utförande av underhållsbeläggningar tank i Region Södra (DNS) | Contract | planned advertisement 2025-06-01 | 25 - 50 Mkr | Decided (TRV-PLAN-16617). [source](http://web.archive.org/web/20250528093758/https://bransch.trafikverket.se/contentassets/8f649f1f5a0e4ebfa2c5add9b63ed9a3/inkopstidsplan-eng-250501.xlsx)  
  **Predicted** If a line for a works contract appears in Trafikverket's procurement schedule, expect a TED contract notice from Trafikverket with the three most distinctive words of the line's name close together, within 365 days. Window closes 2026-05-28.  
  **Happened** 2025-12-22, 208 days later: Trafikverket Myndighet, För utförande av underhållsbeläggning tank i Region Sydöstra, F-län. [ted:854140-2025](https://ted.europa.eu/en/notice/-/detail/854140-2025)
- **Saw** 2025-05-28: Trafikverket, NBE5402 Norrbotniabanan-Bangårdsombyggnad Luleå C, utförandeentreprenad | Contract | planned advertisement 2025-05-01 | 700 - 1000 Mkr | Decided (TRV-PLAN-15760). [source](http://web.archive.org/web/20250528093758/https://bransch.trafikverket.se/contentassets/8f649f1f5a0e4ebfa2c5add9b63ed9a3/inkopstidsplan-eng-250501.xlsx)  
  **Predicted** If a line for a works contract appears in Trafikverket's procurement schedule, expect a TED contract notice from Trafikverket with the three most distinctive words of the line's name close together, within 365 days. Window closes 2026-05-28.  
  **Happened** 2025-07-03, 36 days later: Trafikverket Myndighet, NBE5402 Norrbotniabanan-Bangårdsombyggnad Luleå C, utförandeentreprenad. [ted:432703-2025](https://ted.europa.eu/en/notice/-/detail/432703-2025)

Signals with no tender (false alarms): 2022-04-06 Trafikverket (TRV-PLAN-8480); 2022-10-03 Trafikverket (TRV-PLAN-8839); 2024-05-03 Trafikverket (TRV-PLAN-13585).
Tenders with no signal (misses): [ted:826421-2026](https://ted.europa.eu/en/notice/-/detail/826421-2026) 2026-11-27; [ted:803631-2026](https://ted.europa.eu/en/notice/-/detail/803631-2026) 2026-11-18; [ted:796199-2026](https://ted.europa.eu/en/notice/-/detail/796199-2026) 2026-11-16.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

# PARTIAL: Finland: municipal and wellbeing-county audit board assessment report (arviointikertomus) says a named system must be tendered

**Idea.** Each Finnish city and wellbeing county has an audit board that publishes a yearly assessment report in spring. When it says a named system or building has to be tendered, replaced or renewed, the body should tender it.
**Rule.** If the audit board (tarkastuslautakunta) of a Finnish city or wellbeing county writes in its yearly assessment report that a named system or building must be tendered, replaced or renewed, that body publishes a tender naming the same object within 730 days.
**Kind of demand.** not stated. **Join.** same organisation plus the rule. **Source.** 249 evaluation-report files (arviointikertomus of the audit board, and council papers that reproduce or answer one) of about 94 Finnish cities, municipalities and wellbeing counties, report years 2021-2025: a sample found by web search, not all Finnish bodies

**Verdict: PARTIAL.** fails: enough signals (11 scoreable signals (need 30)); fails: hit rate (27%, 95% interval 9.8% to 57% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.50 (95% interval 0.36 to 6.27) over a baseline of 18%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 7.00 (95% interval 0.40 to 121.40) over a baseline of 0%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2024-05-31: before 38% (3 of 8), after 0% (0 of 3); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 20 in the file, 11 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 27%: 3 of 11 (95% interval 9.8% to 57%) |
| Baseline 1: same organisations, random days away from the signal's own window | 18% (organisation level; after the signal: 30%; n=10) |
| Baseline 2: matched organisations without the signal | 0% (36 control organisations) |
| Same organisations, same length of time just before the signal | 38% |
| Lift over random days | 1.50 (95% interval 0.36 to 6.27) |
| Lift over matched organisations | 7.00 (95% interval 0.40 to 121.40) |
| Lead time (signal to tender) | median 230.0 days; middle half 146.0 to 345.5; 100% at least 30 days ahead (n=3) |
| Real tenders in scope | 5060; caught 16 (0.3%); missed 5044 |
| Of those in Viran's dataset | 254 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 16 | 19% (3) | 0.2% (9 of 5060) | 1.27 |
| balanced | 730 | 11 | 27% (3) | 0.3% (16 of 5060) | 1.50 |
| wide | 1095 | 5 | 40% (2) | 0.3% (17 of 5060) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 11 scoreable signals (need 30)
- FAIL **hit rate**: 27%, 95% interval 9.8% to 57% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.50 (95% interval 0.36 to 6.27) over a baseline of 18%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 7.00 (95% interval 0.40 to 121.40) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 230.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-05-31: before 38% (3 of 8), after 0% (0 of 3); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 7. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-05-31: before 38% (3 of 8), after 0% (0 of 3); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 14 organisations in the signals, 14 found as buyers in the corpus (14 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-06-30: Seinäjoen kaupunki, Kärki school to be replaced by a new building | korjattu ja mikäli Kärjen koulu korvataan uudisra­ (FI-ARV-SEI). [source](https://www.seinajoki.fi/wp-content/uploads/2022/06/Seinajoki_arviointikertomus_2022_low.pdf)  
  **Predicted** If the audit board (tarkastuslautakunta) of a Finnish city or wellbeing county writes in its yearly assessment report that a named system or building must be tendered, replaced or renewed, that body publishes a tender naming the same object within 730 days. Window closes 2024-06-29.  
  **Happened** 2023-02-15, 230 days later: KOY Seinäjoen palvelutalot, Kärjen uuden koulun rakentaminen, rakennusurakka. [ted:96916-2023](https://ted.europa.eu/en/notice/-/detail/96916-2023)
- **Saw** 2023-06-30: Pirkanmaan hyvinvointialue, No system for planning purchases, preparing tenders and managing contracts over their life; needs assessment starting, purchase should not be delayed | Hankinta- ja sopimusprosessin koko elinkaaren hallintaan soveltuvan tietojärjestelmän tarveselvitystä ollaankin käynnistämässä. (FI-ARV-PIRHA-2022). [source](https://pirha.cloudnc.fi/download/noname/{0554c9c2-d663-4538-8de5-5ce2b9c58f85}/41698)  
  **Predicted** If the audit board (tarkastuslautakunta) of a Finnish city or wellbeing county writes in its yearly assessment report that a named system or building must be tendered, replaced or renewed, that body publishes a tender naming the same object within 730 days. Window closes 2025-06-29.  
  **Happened** 2024-10-03, 461 days later: Tuomi Logistiikka Oy, Kutsu Markkinavuoropuheluun: Hankintojen toiminnanohjausjärjestelmän hankinta. [ted:594335-2024](https://ted.europa.eu/en/notice/-/detail/594335-2024)
- **Saw** 2024-05-31: Espoon kaupunki, Tapiola swimming hall renovation and extension (tender to be restarted) | Vuodesta 2016 alkaen suljettuna olleen Tapiolan uimahallin peruskorjauksen ja laajennuksen ai- (FI-ARV-ESP-TAP). [source](https://espoo.oncloudos.com/kokous/20241188-5-241262.PDF)  
  **Predicted** If the audit board (tarkastuslautakunta) of a Finnish city or wellbeing county writes in its yearly assessment report that a named system or building must be tendered, replaced or renewed, that body publishes a tender naming the same object within 730 days. Window closes 2026-05-31.  
  **Happened** 2024-08-01, 62 days later: Espoon kaupunki, Tapiolan uimahallin peruskorjaus ja laajennus, vedenkäsittelyurakka. [ted:463524-2024](https://ted.europa.eu/en/notice/-/detail/463524-2024)

Signals with no tender (false alarms): 2023-09-30 Espoon kaupunki (FI-ARV-ESP-SYS); 2022-06-30 Janakkalan kunta (FI-ARV-JAN); 2022-12-31 Helsingin kaupunki (FI-ARV-HEL).
Tenders with no signal (misses): [ted:824677-2026](https://ted.europa.eu/en/notice/-/detail/824677-2026) 2026-11-27; [ted:824930-2026](https://ted.europa.eu/en/notice/-/detail/824930-2026) 2026-11-27; [ted:825213-2026](https://ted.europa.eu/en/notice/-/detail/825213-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

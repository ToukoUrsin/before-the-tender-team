# PARTIAL: Poland: the appeals chamber (KIO) orders a whole procedure annulled

**Idea.** When the Polish appeals chamber orders the buyer to annul the procedure, the purchase is still needed, so the same buyer publishes a new call for the same object.
**Rule.** If KIO upholds an appeal and orders the buyer to annul the procedure (above-threshold, published on TED), expect a new competition notice from the same buyer for the same object (a different procedure) within 240 days of the ruling becoming public.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Krajowa Izba Odwoławcza rulings, UZP search (orzeczenia.uzp.gov.pl)

**Verdict: PARTIAL.** fails: enough signals (7 scoreable signals (need 30)); fails: beats the same organisations on random days (lift 1.19 (95% interval 0.36 to 3.97) over a baseline of 35%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 5.00 (95% interval 0.47 to 53.58) over a baseline of 2.9%; need 1.5 with the lower end above 1.2); fails: lead time (median 25.0 days (need 30)); fails: holds after the cut date (cut 2025-09-04: before 60% (3 of 5), after 0% (0 of 2); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 9 in the file, 7 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 43%: 3 of 7 (95% interval 16% to 75%) |
| Baseline 1: same organisations, random days away from the signal's own window | 35% (organisation level; after the signal: 43%; n=7) |
| Baseline 2: matched organisations without the signal | 2.9% (45 control organisations) |
| Same organisations, same length of time just before the signal | 43% |
| Lift over random days | 1.19 (95% interval 0.36 to 3.97) |
| Lift over matched organisations | 5.00 (95% interval 0.47 to 53.58) |
| Lead time (signal to tender) | median 25.0 days; middle half 23.5 to 53.5; 33% at least 30 days ahead (n=3) |
| Real tenders in scope | 3928; caught 7 (0.2%); missed 3921 |
| Of those in Viran's dataset | 16 in scope, 0 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 8 | 38% (3) | 0.1% (6 of 3928) | 1.35 |
| balanced | 240 | 7 | 43% (3) | 0.2% (7 of 3928) | 1.19 |
| wide | 365 | 6 | 67% (4) | 0.2% (9 of 3928) | 1.53 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 7 scoreable signals (need 30)
- PASS **hit rate**: 43%, 95% interval 16% to 75% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.19 (95% interval 0.36 to 3.97) over a baseline of 35%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 5.00 (95% interval 0.47 to 53.58) over a baseline of 2.9%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 9 of 9 dates are estimates; scored 5 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 25.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-09-04: before 60% (3 of 5), after 0% (0 of 2); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 6. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 9. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-09-04: before 60% (3 of 5), after 0% (0 of 2); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 9 organisations in the signals, 9 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 8 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-03-31: Wielospecjalistyczny Szpital Powiatowy S.A., KIO orders the procedure annulled | challenged notice 693134-2022: KOMPLEKSOWA USŁUGA SPRZĄTANIA  W WIELOSPECJALISTYCZNYM SZPITALU POWIATOWYM S.A. W TARNOWSKICH GÓRACH (KIO 264/23). [source](https://orzeczenia.uzp.gov.pl/Home/Details/19069)  
  **Predicted** If KIO upholds an appeal and orders the buyer to annul the procedure (above-threshold, published on TED), expect a new competition notice from the same buyer for the same object (a different procedure) within 240 days of the ruling becoming public. Window closes 2023-11-26.  
  **Happened** 2023-06-21, 82 days later: Wielospecjalistyczny Szpital Powiatowy S.A., KOMPLEKSOWA USŁUGA SPRZĄTANIA  W WIELOSPECJALISTYCZNYM SZPITALU POWIATOWYM S.A. W TARNOWSKICH GÓRACH II. [ted:369160-2023](https://ted.europa.eu/en/notice/-/detail/369160-2023)
- **Saw** 2024-11-04: MIASTO WĘGRÓW, KIO orders the procedure annulled | challenged notice 357684-2024: Odbiór i zagospodarowanie odpadów komunalnych od właścicieli nieruchomości zamieszkałych z terenu Miasta Węgrowa w latach 2025-2026 (KIO 3006/24). [source](https://orzeczenia.uzp.gov.pl/Home/Details/20291)  
  **Predicted** If KIO upholds an appeal and orders the buyer to annul the procedure (above-threshold, published on TED), expect a new competition notice from the same buyer for the same object (a different procedure) within 240 days of the ruling becoming public. Window closes 2025-07-02.  
  **Happened** 2024-11-29, 25 days later: Miasto Węgrów, Odbiór i zagospodarowanie odpadów komunalnych od właścicieli nieruchomości zamieszkałych z terenu Miasta Węgrowa w latach 2025-2026 (II podejście). [ted:729438-2024](https://ted.europa.eu/en/notice/-/detail/729438-2024)
- **Saw** 2025-08-18: Państwowe Gospodarstwo Wodne Wody Polskie, KIO orders the procedure annulled | challenged notice 100571-2025: Platforma zakupowa jako usługa udostępnienia oprogramowania do obsługi procesów zakupowych poprzez sieć Internet dla Państwowego Gospodarstwa Wodnego Wody Polskie (KIO 2239/25). [source](https://orzeczenia.uzp.gov.pl/Home/Details/29634)  
  **Predicted** If KIO upholds an appeal and orders the buyer to annul the procedure (above-threshold, published on TED), expect a new competition notice from the same buyer for the same object (a different procedure) within 240 days of the ruling becoming public. Window closes 2026-04-15.  
  **Happened** 2025-09-09, 22 days later: Państwowe Gospodarstwo Wodne Wody Polskie, Platforma zakupowa jako usługa udostępnienia oprogramowania do obsługi procesów zakupowych poprzez sieć Internet dla Państwowego Gospodarstwa Wodnego Wody Polskie. [ted:587372-2025](https://ted.europa.eu/en/notice/-/detail/587372-2025)

Signals with no tender (false alarms): 2025-02-06 Gmina Stężyca (KIO 4503/24); 2025-09-04 3 Regionalna Baza Logistyczna (KIO 2448/25); 2025-10-13 Gmina Miejska Tczew (KIO 2871/25).
Tenders with no signal (misses): [ted:826798-2026](https://ted.europa.eu/en/notice/-/detail/826798-2026) 2026-11-27; [ted:820924-2026](https://ted.europa.eu/en/notice/-/detail/820924-2026) 2026-11-26; [ted:821414-2026](https://ted.europa.eu/en/notice/-/detail/821414-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

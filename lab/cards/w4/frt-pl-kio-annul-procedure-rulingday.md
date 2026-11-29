# PARTIAL: Poland: KIO orders a whole procedure annulled, dated by the ruling day (timing test)

**Idea.** Same rule as frt-pl-kio-annul-procedure, but dated the day after the ruling is read out instead of the day the text goes online about 40 days later.
**Rule.** If KIO upholds an appeal and orders the buyer to annul the procedure, expect a new competition notice from the same buyer for the same object (a different procedure) within 240 days of the ruling day.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** KIO case-progress pages (wokanda.uzp.gov.pl/odwolania) for the day and outcome; KIO rulings (orzeczenia.uzp.gov.pl) for the order itself

**Verdict: PARTIAL.** fails: enough signals (12 scoreable signals (need 30)); fails: beats the same organisations on random days (lift 1.70 (95% interval 0.77 to 3.76) over a baseline of 37%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 17.00 (95% interval 1.09 to 265.04) over a baseline of 0%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2024-12-25: before 75% (6 of 8), after 50% (2 of 4); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 14 in the file, 12 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 67%: 8 of 12 (95% interval 39% to 86%) |
| Baseline 1: same organisations, random days away from the signal's own window | 37% (organisation level; after the signal: 67%; n=12) |
| Baseline 2: matched organisations without the signal | 0% (65 control organisations) |
| Same organisations, same length of time just before the signal | 67% |
| Lift over random days | 1.70 (95% interval 0.77 to 3.76) |
| Lift over matched organisations | 17.00 (95% interval 1.09 to 265.04) |
| Lead time (signal to tender) | median 39.5 days; middle half 28.0 to 85.0; 75% at least 30 days ahead (n=8) |
| Real tenders in scope | 7639; caught 37 (0.5%); missed 7602 |
| Of those in Viran's dataset | 19 in scope, 0 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 13 | 54% (7) | 0.2% (18 of 7639) | 1.80 |
| balanced | 240 | 12 | 67% (8) | 0.5% (37 of 7639) | 1.70 |
| wide | 365 | 11 | 73% (8) | 0.7% (53 of 7639) | 1.49 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 12 scoreable signals (need 30)
- PASS **hit rate**: 67%, 95% interval 39% to 86% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.70 (95% interval 0.77 to 3.76) over a baseline of 37%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 17.00 (95% interval 1.09 to 265.04) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 14 of 14 dates are estimates; scored 1 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 39.5 days (need 30)
- FAIL **holds after the cut date**: cut 2024-12-25: before 75% (6 of 8), after 50% (2 of 4); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 11. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 14. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-12-25: before 75% (6 of 8), after 50% (2 of 4); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 14 organisations in the signals, 14 found as buyers in the corpus (4 exact name, 0 by name inside name, 0 by key words, 10 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-02-16: Wielospecjalistyczny Szpital Powiatowy S.A., KIO orders the procedure annulled | challenged notice 693134-2022: KOMPLEKSOWA USŁUGA SPRZĄTANIA  W WIELOSPECJALISTYCZNYM SZPITALU POWIATOWYM S.A. W TARNOWSKICH GÓRACH (KIO 264/23). [source](https://orzeczenia.uzp.gov.pl/Home/Details/19069)  
  **Predicted** If KIO upholds an appeal and orders the buyer to annul the procedure, expect a new competition notice from the same buyer for the same object (a different procedure) within 240 days of the ruling day. Window closes 2023-10-14.  
  **Happened** 2023-03-24, 36 days later: Wielospecjalistyczny Szpital Powiatowy S.A., KOMPLEKSOWA USŁUGA SPRZĄTANIA  W WIELOSPECJALISTYCZNYM SZPITALU POWIATOWYM S.A. W TARNOWSKICH GÓRACH. [ted:175232-2023](https://ted.europa.eu/en/notice/-/detail/175232-2023)
- **Saw** 2023-07-23: Skarb Państwa Generalny Dyrektor Dróg Krajowych i Autostrad ul. Wronia 53 00-874 Warszawa Prowadzący postępowanie:  Generalna Dyrekcja Dróg Krajowych i Autostrad Oddział w Rzeszowie 35-959 Rzeszów, ul. Legionów 20, KIO orders the procedure annulled | challenged notice 629152-2022: Całoroczne (bieżące i zimowe) utrzymanie dróg krajowych będących w administracji Generalnej Dyrekcji Dróg Krajowych i Autostrad Oddział w Rzeszowie, w podziale na 4 części (KIO 1899/23). [source](https://orzeczenia.uzp.gov.pl/Home/Details/28078)  
  **Predicted** If KIO upholds an appeal and orders the buyer to annul the procedure, expect a new competition notice from the same buyer for the same object (a different procedure) within 240 days of the ruling day. Window closes 2024-03-19.  
  **Happened** 2023-12-15, 145 days later: Generalna Dyrekcja Dróg Krajowych i Autostrad, Całoroczne utrzymanie dróg krajowych zarządzanych przez Generalną Dyrekcję Dróg Krajowych i Autostrad Oddział w Kielcach z podziałem na 3 części. [ted:761553-2023](https://ted.europa.eu/en/notice/-/detail/761553-2023)
- **Saw** 2023-10-26: Miasto Stołeczne Warszawa, KIO orders the procedure annulled | challenged notice 480195-2023: Usługa wynajmu włókien światłowodowych (KIO 2939/23). [source](https://orzeczenia.uzp.gov.pl/Home/Details/28455)  
  **Predicted** If KIO upholds an appeal and orders the buyer to annul the procedure, expect a new competition notice from the same buyer for the same object (a different procedure) within 240 days of the ruling day. Window closes 2024-06-22.  
  **Happened** 2023-11-07, 12 days later: Miasto Stołeczne Warszawa, Usługa wynajmu włókien światłowodowych. [ted:676067-2023](https://ted.europa.eu/en/notice/-/detail/676067-2023)
- **Saw** 2025-07-06: Państwowe Gospodarstwo Wodne Wody Polskie, KIO orders the procedure annulled | challenged notice 100571-2025: Platforma zakupowa jako usługa udostępnienia oprogramowania do obsługi procesów zakupowych poprzez sieć Internet dla Państwowego Gospodarstwa Wodnego Wody Polskie (KIO 2239/25). [source](https://orzeczenia.uzp.gov.pl/Home/Details/29634)  
  **Predicted** If KIO upholds an appeal and orders the buyer to annul the procedure, expect a new competition notice from the same buyer for the same object (a different procedure) within 240 days of the ruling day. Window closes 2026-03-03.  
  **Happened** 2025-09-09, 65 days later: Państwowe Gospodarstwo Wodne Wody Polskie, Platforma zakupowa jako usługa udostępnienia oprogramowania do obsługi procesów zakupowych poprzez sieć Internet dla Państwowego Gospodarstwa Wodnego Wody Polskie. [ted:587372-2025](https://ted.europa.eu/en/notice/-/detail/587372-2025)
- **Saw** 2025-12-21: Akademia Bialska im. Jana Pawła II, KIO orders the procedure annulled | challenged notice 701850-2025: Dostawa i wdrożenie systemu informatycznego wspomagającego zarządzanie uczelnią oraz świadczenie usług serwisu i rozbudowy (KIO 4865/25). [source](https://orzeczenia.uzp.gov.pl/Home/Details/32083)  
  **Predicted** If KIO upholds an appeal and orders the buyer to annul the procedure, expect a new competition notice from the same buyer for the same object (a different procedure) within 240 days of the ruling day. Window closes 2026-08-18.  
  **Happened** 2026-01-09, 19 days later: Akademia Bialska im. Jana Pawła II, Dostawa i wdrożenie systemu informatycznego wspomagającego zarządzanie uczelnią oraz świadczenie usług serwisu i rozbudowy. [ted:11335-2026](https://ted.europa.eu/en/notice/-/detail/11335-2026)

Signals with no tender (false alarms): 2024-12-25 Gmina Stężyca (KIO 4503/24); 2023-07-09 Zespół Opieki Zdrowotnej w Ropczycach (KIO 1836/23); 2025-07-23 3 Regionalna Baza Logistyczna (KIO 2448/25).
Tenders with no signal (misses): [ted:824566-2026](https://ted.europa.eu/en/notice/-/detail/824566-2026) 2026-11-27; [ted:824705-2026](https://ted.europa.eu/en/notice/-/detail/824705-2026) 2026-11-27; [ted:824807-2026](https://ted.europa.eu/en/notice/-/detail/824807-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

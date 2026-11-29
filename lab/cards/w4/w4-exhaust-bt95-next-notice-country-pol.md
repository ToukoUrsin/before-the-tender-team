# PROVEN: TED next-notice field, buyers in POL

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 11920 in the file, 11228 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 74%: 8279 of 11228 (95% interval 73% to 75%) |
| Baseline 1: same organisations, random days away from the signal's own window | 47% (organisation level; after the signal: 74%; n=11228) |
| Baseline 2: matched organisations without the signal | 18% (1038 control organisations) |
| Same organisations, same length of time just before the signal | 45% |
| Lift over random days | 1.58 (95% interval 1.55 to 1.62) |
| Lift over matched organisations | 4.05 (95% interval 3.89 to 4.22) |
| Lead time (signal to tender) | median 365.0 days; middle half 308.0 to 630.0; 99% at least 30 days ahead (n=8279) |
| Real tenders in scope | 137842; caught 16137 (12%); missed 121705 |
| Of those in Viran's dataset | 366 in scope, 13 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 11315 | 62% (7008) | 8.8% (12147 of 137842) | 1.64 |
| balanced | 90 | 11228 | 74% (8279) | 12% (16137 of 137842) | 1.58 |
| wide | 270 | 10846 | 82% (8877) | 16% (22167 of 137842) | 1.24 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 11228 scoreable signals (need 30)
- PASS **hit rate**: 74%, 95% interval 73% to 75% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.58 (95% interval 1.55 to 1.62) over a baseline of 47%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 4.05 (95% interval 3.89 to 4.22) over a baseline of 18%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 365.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-03-29: before 74% (5852 of 7871), after 72% (2427 of 3357)

## Leakage
- Signals with any linked tender: 9638. Tender on or before the signal (and none after): 5. Same procedure as the signal: 16. Share not ahead: 0.1%.
- Hits inside 7 days: 15 (0.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 11920.

## Out of time
- cut 2023-03-29: before 74% (5852 of 7871), after 72% (2427 of 3357). Holds.

## Organisations
- 3655 organisations in the signals, 3655 found as buyers in the corpus (1539 exact name, 8 by name inside name, 1 by key words, 2107 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-08-10: Samodzielny Publiczny Zakład Opieki Zdrowonej MSWiA w Krakowie, Przetarg nieograniczony ZP-04/21 na dostawę implantów do chirurgii urazowej wraz z instrumentarium dla SP ZOZ MSWiA w Krakowie | Estimated timing for further notices: lipiec 2023 | parsed window 2023-07-01..2023-07-31 (month) (406293-2021). [source](https://ted.europa.eu/en/notice/-/detail/406293-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-10-14.  
  **Happened** 2023-05-02, 630 days later: Samodzielny Publiczny Zakład Opieki Zdrowonej MSWiA w Krakowie, Dostawa sprzętu i urządzeń medycznych dla SP ZOZ MSWiA w Krakowie w ramach Projektu REACT-EU "Przebudowa pomieszczeń OAiIT wraz z wyposażeniem med. z uwzględnieniem wymagań dla pacjentów z COVID-19". [ted:260030-2023](https://ted.europa.eu/en/notice/-/detail/260030-2023)
- **Saw** 2022-09-27: Gmina Kamienica, Odbiór i zagospodarowanie stałych odpadów komunalnych od właścicieli nieruchomości zamieszkałych na terenie Gminy Kamienica w 2023 roku | Estimated timing for further notices: III kwartał 2023 | parsed window 2023-07-01..2023-09-30 (quarter) (527129-2022). [source](https://ted.europa.eu/en/notice/-/detail/527129-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-11-13.  
  **Happened** 2023-09-27, 365 days later: Gmina Kamienica, Odbiór i zagospodarowanie stałych odpadów komunalnych z  terenu Gminy Kamienica w 2024 roku. [ted:580723-2023](https://ted.europa.eu/en/notice/-/detail/580723-2023)
- **Saw** 2022-12-02: Szpitale Pomorskie Sp. z o.o., ŚWIADCZENIE USŁUG SERWISOWYCH W ZAKRESIE NAPRAW I PRZEGLĄDÓW APARATURY MEDYCZNEJ FIRMY OLYMPUS W SZPITALACH POMORSKICH SP. Z O.O. | Estimated timing for further notices: Listopad 2024 | parsed window 2024-11-01..2024-11-30 (month) (670929-2022). [source](https://ted.europa.eu/en/notice/-/detail/670929-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-02-13.  
  **Happened** 2024-12-31, 760 days later: Szpitale Pomorskie Sp. z o.o., ŚWIADCZENIE USŁUG SERWISOWYCH W ZAKRESIE NAPRAW I PRZEGLĄDÓW APARATURY MEDYCZNEJ FIRMY OLYMPUS DLA SZPITALI POMORSKICH SP. Z O.O.. [ted:800355-2024](https://ted.europa.eu/en/notice/-/detail/800355-2024)
- **Saw** 2023-07-21: Miejskie Przedsiębiorstwo Wodociągów i Kanalizacji w m.st. Warszawie S. A. zarejestrowane w Krajowym Rejestrze Sądowym w Sądzie Rejonowym dla m.st. Warszawy w Warszawie, XII Wydział Gospodarczy Krajow, Dostawa tlenu na potrzeby prowadzenia procesu ozonowania z podziałem na zadania | Estimated timing for further notices: III kwartał 2024 | parsed window 2024-07-01..2024-09-30 (quarter) (442782-2023). [source](https://ted.europa.eu/en/notice/-/detail/442782-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-11-13.  
  **Happened** 2024-05-24, 308 days later: Miejskie Przedsiębiorstwo Wodociągów i Kanalizacji w m. st. Warszawie S.A., Przebudowa istniejących obiektów Zakładu Centralnego położonych na terenie SUW „Filtry” przy ul. Koszykowej 81 w Warszawie, Dzielnica Ochota, z podziałem na zadania.. [ted:308182-2024](https://ted.europa.eu/en/notice/-/detail/308182-2024)
- **Saw** 2023-09-22: Samodzielny Publiczny Zakład Opieki Zdrowotnej REPTY Górnośląskie Centrum Rehabilitacji im. gen. Jerzego Ziętka, Dostawa leków | Estimated timing for further notices: 2024 | parsed window 2024-01-01..2024-12-31 (year) (571720-2023). [source](https://ted.europa.eu/en/notice/-/detail/571720-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-09-29.  
  **Happened** 2024-04-25, 216 days later: Samodzielny Publiczny Zakład Opieki Zdrowotnej, Dostawa produktów leczniczych dla Samodzielnego Publicznego Zakładu Opieki Zdrowotnej  w Radziejowie. [ted:247540-2024](https://ted.europa.eu/en/notice/-/detail/247540-2024)

Signals with no tender (false alarms): 2023-01-30 Zakład Karny w Wołowie (60624-2023); 2023-11-07 Gmina Chociwel (674557-2023); 2022-02-14 SP ZOZ Szpital Psychiatryczny (78877-2022).
Tenders with no signal (misses): [ted:824553-2026](https://ted.europa.eu/en/notice/-/detail/824553-2026) 2026-11-27; [ted:824566-2026](https://ted.europa.eu/en/notice/-/detail/824566-2026) 2026-11-27; [ted:824569-2026](https://ted.europa.eu/en/notice/-/detail/824569-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

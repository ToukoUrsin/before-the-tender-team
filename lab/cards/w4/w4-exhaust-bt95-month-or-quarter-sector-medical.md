# DEAD: TED next-notice field (day, month or quarter stated), sector medical

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: DEAD.** these organisations publish such a tender anyway: 69% of random days are followed by one inside the window, so the best possible lift is 1.46 and the measured one is 1.13

| | |
|---|---|
| Signals | 2536 in the file, 2258 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 77%: 1745 of 2258 (95% interval 76% to 79%) |
| Baseline 1: same organisations, random days away from the signal's own window | 69% (organisation level; after the signal: 77%; n=2258) |
| Baseline 2: matched organisations without the signal | 38% (1361 control organisations) |
| Same organisations, same length of time just before the signal | 73% |
| Lift over random days | 1.13 (95% interval 1.09 to 1.17) |
| Lift over matched organisations | 2.05 (95% interval 1.93 to 2.17) |
| Lead time (signal to tender) | median 390.0 days; middle half 300.0 to 660.0; 99% at least 30 days ahead (n=1745) |
| Real tenders in scope | 64035; caught 5054 (7.9%); missed 58981 |
| Of those in Viran's dataset | 476 in scope, 4 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 2295 | 68% (1559) | 6.1% (3934 of 64035) | 1.11 |
| balanced | 90 | 2258 | 77% (1745) | 7.9% (5054 of 64035) | 1.13 |
| wide | 270 | 2148 | 84% (1812) | 11% (7073 of 64035) | 1.05 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2258 scoreable signals (need 30)
- PASS **hit rate**: 77%, 95% interval 76% to 79% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.13 (95% interval 1.09 to 1.17) over a baseline of 69%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.05 (95% interval 1.93 to 2.17) over a baseline of 38%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 390.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-03-13: before 79% (1244 of 1581), after 74% (501 of 677)

## Leakage
- Signals with any linked tender: 1977. Tender on or before the signal (and none after): 1. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 5 (0.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 2536.

## Out of time
- cut 2023-03-13: before 79% (1244 of 1581), after 74% (501 of 677). Holds.

## Organisations
- 599 organisations in the signals, 599 found as buyers in the corpus (284 exact name, 0 by name inside name, 0 by key words, 315 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-10-13: SPZZOZ w Gryficach, „Dostawa materiałów opatrunkowych dla SPZZOZ w Gryficach” | Estimated timing for further notices: październik 2022r. | parsed window 2022-10-01..2022-10-31 (month) (518468-2021). [source](https://ted.europa.eu/en/notice/-/detail/518468-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-01-14.  
  **Happened** 2022-08-09, 300 days later: SPZZOZ w Gryficach, Dostawa opatrunków oraz ostrzy do dermatomu dla SPZZOZ w Gryficach. [ted:434200-2022](https://ted.europa.eu/en/notice/-/detail/434200-2022)
- **Saw** 2021-11-26: INSTITUTUL NATIONAL DE HEMATOLOGIE TRANSFUZIONALA Prof.Dr.C.T.Nicolau, Acord cadru de furnizare Teste pentru detecţia simultană a anticorpilor anti-HTLV-I şi anti-HTLV-II ,compatibile cu liniile semiautomate si automate E | Estimated timing for further notices: incepand cu 01.02.2024 | parsed window 2024-02-01..2024-02-01 (date) (603147-2021). [source](https://ted.europa.eu/en/notice/-/detail/603147-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-05-01.  
  **Happened** 2024-04-03, 859 days later: INSTITUTUL NATIONAL DE TRANSFUZIE SANGUINA Prof.Dr.C.T.Nicolau, REACTIVI PENTRU DETERMINAREA ALANIN AMINOTRANSFERAZEI (ALT) PE MICROPLACĂ. [ted:195938-2024](https://ted.europa.eu/en/notice/-/detail/195938-2024)
- **Saw** 2022-12-23: Многопрофилна болница за активно лечение "Национална кардиологична болница" ЕАД, Доставка на лекарствени продукти (допълваща) | Estimated timing for further notices: м. август 2023г. | parsed window 2023-08-01..2023-08-31 (month) (723184-2022). [source](https://ted.europa.eu/en/notice/-/detail/723184-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-11-14.  
  **Happened** 2023-09-01, 252 days later: Многопрофилна болница за активно лечение "Национална кардиологична болница" ЕАД, Доставка на лекарствени продукти. [ted:525609-2023](https://ted.europa.eu/en/notice/-/detail/525609-2023)
- **Saw** 2023-01-09: Szpital Uniwersytecki im. K.Marcinkowskiego w Zielonej Górze sp. z o.o., NZ.280.31.2022 Sukcesywne dostawy sprzętu jednorazowego użytku. | Estimated timing for further notices: styczeń 2025 | parsed window 2025-01-01..2025-01-31 (month) (14502-2023). [source](https://ted.europa.eu/en/notice/-/detail/14502-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-04-16.  
  **Happened** 2024-10-30, 660 days later: Szpital Uniwersytecki im. K.Marcinkowskiego w Zielonej Górze sp. z o.o., Sukcesywne dostawy jednorazowego sprzętu medycznego. Zamówienie obejmuje 9 części.. [ted:658972-2024](https://ted.europa.eu/en/notice/-/detail/658972-2024)
- **Saw** 2025-02-21: „Uzdrowisko Busko-Zdrój” S.A., Dostawa środków farmaceutycznych | BT-95: Kolejne postępowanie przewidziane jest do ogłoszenia w lutym 2026 roku. | parsed window 2026-02-01..2026-02-28 (month) (116849-2025). [source](https://ted.europa.eu/en/notice/-/detail/116849-2025)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-05-15.  
  **Happened** 2026-03-18, 390 days later: „Uzdrowisko Busko-Zdrój” S.A., DOSTAWA ŚRODKÓW FARMACEUTYCZNYCH ORAZ LEKÓW W RAMACH PROGRAMU LEKOWEGO. [ted:186828-2026](https://ted.europa.eu/en/notice/-/detail/186828-2026)

Signals with no tender (false alarms): 2023-01-09 ctre hospitalier univers pontchaillou (13561-2023); 2023-10-27 МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ - Д-Р БРАТАН ШУКЕРОВ АД (654830-2023); 2021-12-08 ctre hospitalier univers pontchaillou (626603-2021).
Tenders with no signal (misses): [ted:824574-2026](https://ted.europa.eu/en/notice/-/detail/824574-2026) 2026-11-27; [ted:824618-2026](https://ted.europa.eu/en/notice/-/detail/824618-2026) 2026-11-27; [ted:824677-2026](https://ted.europa.eu/en/notice/-/detail/824677-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

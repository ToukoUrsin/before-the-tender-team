# PARTIAL: TED next-notice field (day, month or quarter stated), sector medical (same 8-digit CPV)

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 8-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.23 (95% interval 1.18 to 1.29) over a baseline of 57%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 2536 in the file, 2258 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 70%: 1582 of 2258 (95% interval 68% to 72%) |
| Baseline 1: same organisations, random days away from the signal's own window | 57% (organisation level; after the signal: 70%; n=2258) |
| Baseline 2: matched organisations without the signal | 25% (1361 control organisations) |
| Same organisations, same length of time just before the signal | 60% |
| Lift over random days | 1.23 (95% interval 1.18 to 1.29) |
| Lift over matched organisations | 2.82 (95% interval 2.61 to 3.04) |
| Lead time (signal to tender) | median 390.5 days; middle half 306.0 to 670.0; 99% at least 30 days ahead (n=1582) |
| Real tenders in scope | 64035; caught 3936 (6.2%); missed 60099 |
| Of those in Viran's dataset | 476 in scope, 3 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 2295 | 58% (1342) | 4.7% (3002 of 64035) | 1.20 |
| balanced | 90 | 2258 | 70% (1582) | 6.2% (3936 of 64035) | 1.23 |
| wide | 270 | 2148 | 78% (1678) | 8.6% (5517 of 64035) | 1.09 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2258 scoreable signals (need 30)
- PASS **hit rate**: 70%, 95% interval 68% to 72% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.23 (95% interval 1.18 to 1.29) over a baseline of 57%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.82 (95% interval 2.61 to 3.04) over a baseline of 25%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 390.5 days (need 30)
- PASS **holds after the cut date**: cut 2023-03-13: before 71% (1121 of 1581), after 68% (461 of 677)

## Leakage
- Signals with any linked tender: 1850. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 4 (0.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 2536.

## Out of time
- cut 2023-03-13: before 71% (1121 of 1581), after 68% (461 of 677). Holds.

## Organisations
- 599 organisations in the signals, 599 found as buyers in the corpus (284 exact name, 0 by name inside name, 0 by key words, 315 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-06-14: Wojewódzki Zespół Zakładów Opieki Zdrowotnej Centrum Leczenia Chorób Płuc i Rehabilitacji w Łodzi, Sukcesywna dostawa leków stosowanych w chemioterapii w leczeniu nowotworów płuc oraz leków dostępnych w ramach programu lekowego w leczeniu nowotworów | Estimated timing for further notices: Przewidywany termin publikacji kolejnych ogłoszeń: II kwartał 2022 | parsed window 2022-04-01..2022-06-30 (qu (296354-2021). [source](https://ted.europa.eu/en/notice/-/detail/296354-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 8-digit CPV within 90 days either side of the stated date. Window closes 2022-08-14.  
  **Happened** 2022-02-25, 256 days later: Wojewódzki Zespół Zakładów Opieki Zdrowotnej Centrum Leczenia Chorób Płuc i Rehabilitacji w Łodzi, Sukcesywne dostawy tlenu medycznego wraz z dzierżawą zbiorników, parownic, rozprężalni i butli  do Wojewódzkiego Zespołu Zakładów Opieki Zdrowotnej Centrum Leczenia Chorób Płuc i Rehabilitacji w Łodzi. [ted:101016-2022](https://ted.europa.eu/en/notice/-/detail/101016-2022)
- **Saw** 2022-04-13: Samodzielny Publiczny Zakład Opieki Zdrowotnej w Hajnówce, Zakup i dostawę produktów leczniczych na potrzeby SP ZOZ w Hajnówce | Estimated timing for further notices: kwiecień 2023r. | parsed window 2023-04-01..2023-04-30 (month) (194707-2022). [source](https://ted.europa.eu/en/notice/-/detail/194707-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 8-digit CPV within 90 days either side of the stated date. Window closes 2023-07-14.  
  **Happened** 2023-02-13, 306 days later: SAMODZIELNY PUBLICZNY ZAKŁAD OPIEKI ZDROWOTNEJ, DOSTAWA LEKÓW Z PODZIAŁEM NA 15 ZADAŃ. [ted:90359-2023](https://ted.europa.eu/en/notice/-/detail/90359-2023)
- **Saw** 2022-07-04: Regionalne Centrum Krwiodawstwa i Krwiolecznictwa w Gdańsku Samodzielny Publiczny Zakład Opieki Zdrowotnej, Dostawy filtrów do otrzymania UKKP i UKKCz według 2 zadań | Estimated timing for further notices: sierpień/wrzesień 2024 | parsed window 2024-09-01..2024-09-30 (month) (357895-2022). [source](https://ted.europa.eu/en/notice/-/detail/357895-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 8-digit CPV within 90 days either side of the stated date. Window closes 2024-12-14.  
  **Happened** 2024-09-26, 815 days later: Regionalne Centrum Krwiodawstwa i Krwiolecznictwa w Gdańsku samodzielny publiczny zakład opieki zdrowotnej, Sukcesywne dostawy filtrów laboratoryjnych najnowszej generacji z pojemnikiem odbiorczym przeznaczonych do otrzymywania 1 jednostki ubogoleukocytarnego koncentratu krwinek czerwonych (UKKCz) z jednej jednostki KKCz w ilości 24000 sztuk na okres 24 miesięcy. [ted:580672-2024](https://ted.europa.eu/en/notice/-/detail/580672-2024)
- **Saw** 2022-09-30: КОМПЛЕКСЕН ОНКОЛОГИЧЕН ЦЕНТЪР - РУСЕ ЕООД, Доставка на лекарствени продукти за нуждите на КОЦ-Русе ЕООД | Estimated timing for further notices: м. Октомври 2023 г. | parsed window 2023-10-01..2023-10-31 (month) (532228-2022). [source](https://ted.europa.eu/en/notice/-/detail/532228-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 8-digit CPV within 90 days either side of the stated date. Window closes 2024-01-14.  
  **Happened** 2023-10-25, 390 days later: КОМПЛЕКСЕН ОНКОЛОГИЧЕН ЦЕНТЪР - РУСЕ ЕООД, Доставка на лекарствени продукти за нуждите на КОЦ-Русе ЕООД. [ted:649460-2023](https://ted.europa.eu/en/notice/-/detail/649460-2023)
- **Saw** 2023-10-18: Samodzielny Publiczny Zakład Opieki Zdrowotnej MSWiA we Wrocławiu, Dostawa implantów do chirurgii urazowej, traumatologii narządu ruchu dla Oddziału Urazowo – Ortopedycznego | Estimated timing for further notices: październik 2025 | parsed window 2025-10-01..2025-10-31 (month) (631049-2023). [source](https://ted.europa.eu/en/notice/-/detail/631049-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 8-digit CPV within 90 days either side of the stated date. Window closes 2026-01-14.  
  **Happened** 2025-08-18, 670 days later: Samodzielny Publiczny Zakład Opieki Zdrowotnej, Dostawa implantów ortopedycznych na potrzeby Samodzielnego Publicznego Zakładu Opieki Zdrowotnej w Radziejowie. [ted:535864-2025](https://ted.europa.eu/en/notice/-/detail/535864-2025)

Signals with no tender (false alarms): 2023-01-09 ctre hospitalier univers pontchaillou (13561-2023); 2023-12-04 Szpital Ogólny im. dr. Witolda Ginela (732728-2023); 2021-12-22 Areszt Śledczy w Lublinie (655683-2021).
Tenders with no signal (misses): [ted:824574-2026](https://ted.europa.eu/en/notice/-/detail/824574-2026) 2026-11-27; [ted:824618-2026](https://ted.europa.eu/en/notice/-/detail/824618-2026) 2026-11-27; [ted:824677-2026](https://ted.europa.eu/en/notice/-/detail/824677-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

# PARTIAL: Nobody bid: the result notice says no tenders were received, and the buyer calls again

**Idea.** When nobody bids, the buyer still needs the thing and has to rework the terms before calling again, which takes longer than a plain re-run.
**Rule.** If a buyer's result notice reports no winner in any lot because no tenders were received, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED result notices (eForms), no winner in any lot, stated reason 'no tenders, requests to participate or projects were received'

**Verdict: PARTIAL.** fails: lead time (median 27.0 days (need 30))

| | |
|---|---|
| Signals | 6000 in the file, 6000 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 31%: 1850 of 6000 (95% interval 30% to 32%) |
| Baseline 1: same organisations, random days away from the signal's own window | 10% (organisation level; after the signal: 31%; n=6000) |
| Baseline 2: matched organisations without the signal | 0.5% (7085 control organisations) |
| Same organisations, same length of time just before the signal | 29% |
| Lift over random days | 3.00 (95% interval 2.76 to 3.27) |
| Lift over matched organisations | 65.85 (95% interval 45.45 to 95.42) |
| Lead time (signal to tender) | median 27.0 days; middle half 9.0 to 70.0; 47% at least 30 days ahead (n=1850) |
| Real tenders in scope | 370313; caught 4391 (1.2%); missed 365922 |
| Of those in Viran's dataset | 2941 in scope, 30 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 6000 | 26% (1532) | 0.8% (2956 of 370313) | 3.52 |
| balanced | 180 | 6000 | 31% (1850) | 1.2% (4391 of 370313) | 3.00 |
| wide | 365 | 4751 | 36% (1693) | 1.7% (6393 of 370313) | 2.51 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 6000 scoreable signals (need 30)
- PASS **hit rate**: 31%, 95% interval 30% to 32% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.00 (95% interval 2.76 to 3.27) over a baseline of 10%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 65.85 (95% interval 45.45 to 95.42) over a baseline of 0.5%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.8% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 27.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-09-25: before 30% (1258 of 4203), after 33% (592 of 1797)

## Leakage
- Signals with any linked tender: 2253. Tender on or before the signal (and none after): 0. Same procedure as the signal: 25. Share not ahead: 0.8%.
- Hits inside 7 days: 343 (18%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 6000.

## Out of time
- cut 2025-09-25: before 30% (1258 of 4203), after 33% (592 of 1797). Holds.

## Organisations
- 3535 organisations in the signals, 3535 found as buyers in the corpus (3535 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-09-16: European Parliament, INLO - Directorate-General for Infrastructure and Logistics, Result notice, no winner in any lot (no tenders received): Réparations d’autocars de service. [source](https://ted.europa.eu/en/notice/-/detail/552782-2024)  
  **Predicted** If a buyer's result notice reports no winner in any lot because no tenders were received, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2025-03-15.  
  **Happened** 2024-09-25, 9 days later: European Parliament, INLO - Directorate-General for Infrastructure and Logistics, Réparations d’autocars de service. [ted:575613-2024](https://ted.europa.eu/en/notice/-/detail/575613-2024)
- **Saw** 2024-10-16: МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ - СВИЛЕНГРАД ЕООД, Result notice, no winner in any lot (no tenders received): „Доставка на лекарствени продукти включени в Приложение № 2 на Позитивния лекарствен списък за нуждите на „МБАЛ-Свиленград“ ЕООД - 5”. [source](https://ted.europa.eu/en/notice/-/detail/626058-2024)  
  **Predicted** If a buyer's result notice reports no winner in any lot because no tenders were received, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2025-04-14.  
  **Happened** 2025-02-14, 121 days later: МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ - СВИЛЕНГРАД ЕООД, „Доставка на лекарствени продукти включени в Приложение № 2 на Позитивния лекарствен списък за нуждите на „МБАЛ-Свиленград“ ЕООД по три обособени позиции”. [ted:100576-2025](https://ted.europa.eu/en/notice/-/detail/100576-2025)
- **Saw** 2025-08-01: УНИВЕРСИТЕТСКА МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ "КАНЕВ" АД, Result notice, no winner in any lot (no tenders received): „Абонаментно сервизно обслужване на медицинска апаратура за образна диагностика на УМБАЛ „Канев“ АД“. [source](https://ted.europa.eu/en/notice/-/detail/506606-2025)  
  **Predicted** If a buyer's result notice reports no winner in any lot because no tenders were received, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2026-01-28.  
  **Happened** 2025-10-10, 70 days later: УНИВЕРСИТЕТСКА МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ "КАНЕВ" АД, „Абонаментно сервизно обслужване на обща, друга и образно-диагностична медицинска апаратура на УМБАЛ „Канев“ АД“. [ted:665473-2025](https://ted.europa.eu/en/notice/-/detail/665473-2025)
- **Saw** 2025-09-24: Honvédelmi Sportszövetség, Result notice, no winner in any lot (no tenders received): Önjáró vitorlázó-repülő csörlőberendezés. [source](https://ted.europa.eu/en/notice/-/detail/624397-2025)  
  **Predicted** If a buyer's result notice reports no winner in any lot because no tenders were received, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2026-03-23.  
  **Happened** 2025-10-21, 27 days later: Honvédelmi Sportszövetség, Önjáró vitorlázó-repülő csörlőberendezés 2.. [ted:692545-2025](https://ted.europa.eu/en/notice/-/detail/692545-2025)
- **Saw** 2025-11-07: Fraunhofer-Gesellschaft - Einkauf B12, Result notice, no winner in any lot (no tenders received): Durchführung eines  Führungskräfte-Qualifizierungsprogramms - PR1066795-2800-I. [source](https://ted.europa.eu/en/notice/-/detail/741081-2025)  
  **Predicted** If a buyer's result notice reports no winner in any lot because no tenders were received, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2026-05-06.  
  **Happened** 2025-11-10, 3 days later: Fraunhofer-Gesellschaft - Einkauf B12, Durchführung eines Führungskräfte-Qualifizierungsprogramms - PR1066795-2800-V2-I. [ted:743681-2025](https://ted.europa.eu/en/notice/-/detail/743681-2025)

Signals with no tender (false alarms): 2024-01-02 Bundesagentur für Arbeit (BA), vertreten durch den Vorstand, hier vertreten durch den Leiter des Geschäftsbereiches Einkauf im BA-Service-Haus; 2024-11-21 Gharghur Local Council; 2025-08-25 Javno podjetje Ljubljanska parkirišča in tržnice, d.o.o..
Tenders with no signal (misses): [ted:824558-2026](https://ted.europa.eu/en/notice/-/detail/824558-2026) 2026-11-27; [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:824566-2026](https://ted.europa.eu/en/notice/-/detail/824566-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

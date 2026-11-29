# PARTIAL: A tender ends with no winner, and the same object comes back (stricter: first 80 characters of the title must match)

**Idea.** A tender that ends without a winner (cancelled, no offers, all offers rejected, budget too small) leaves the need in place, so the buyer comes back with a new call.
**Rule.** If a buyer's result notice reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) whose text contains the first 80 characters of the earlier notice's title within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED result notices (eForms) in which no lot got a winner

**Verdict: PARTIAL.** fails: lead time (median 22.0 days (need 30))

| | |
|---|---|
| Signals | 86504 in the file, 86504 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 22%: 18791 of 86504 (95% interval 21% to 22%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.5% (organisation level; after the signal: 22%; n=85499) |
| Baseline 2: matched organisations without the signal | 0.1% (10598 control organisations) |
| Same organisations, same length of time just before the signal | 18% |
| Lift over random days | 4.85 (95% interval 4.69 to 5.01) |
| Lift over matched organisations | 413.00 (95% interval 308.80 to 552.37) |
| Lead time (signal to tender) | median 22.0 days; middle half 7.0 to 57.0; 42% at least 30 days ahead (n=18791) |
| Real tenders in scope | 918066; caught 28008 (3.0%); missed 890058 |
| Of those in Viran's dataset | 8710 in scope, 233 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 86504 | 19% (16009) | 2.4% (22122 of 918066) | 6.44 |
| balanced | 180 | 86504 | 22% (18791) | 3.0% (28008 of 918066) | 4.85 |
| wide | 365 | 69641 | 25% (17123) | 3.7% (34128 of 918066) | 3.15 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 86504 scoreable signals (need 30)
- PASS **hit rate**: 22%, 95% interval 21% to 22% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 4.85 (95% interval 4.69 to 5.01) over a baseline of 4.5%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 413.00 (95% interval 308.80 to 552.37) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 1.4% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 22.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-08-20: before 21% (12475 of 60553), after 24% (6316 of 25951)

## Leakage
- Signals with any linked tender: 22423. Tender on or before the signal (and none after): 0. Same procedure as the signal: 411. Share not ahead: 1.4%.
- Hits inside 7 days: 4099 (22%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 86504.

## Out of time
- cut 2025-08-20: before 21% (12475 of 60553), after 24% (6316 of 25951). Holds.

## Organisations
- 23921 organisations in the signals, 23921 found as buyers in the corpus (23921 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-06-14: УНИВЕРСИТЕТСКА МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ "СВЕТИ ГЕОРГИ" ЕАД, Result notice with no winner: Доставка на медицински изделия - консумативи за нуждите на УМБАЛ "Свети Георги" ЕАД. [source](https://ted.europa.eu/en/notice/-/detail/353621-2024)  
  **Predicted** If a buyer's result notice reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) whose text contains the first 80 characters of the earlier notice's title within 180 days. Window closes 2024-12-11.  
  **Happened** 2024-06-17, 3 days later: УНИВЕРСИТЕТСКА МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ "СВЕТИ ГЕОРГИ" ЕАД, Доставка на медицински изделия - консумативи за нуждите на УМБАЛ "Свети Георги" ЕАД. [ted:356463-2024](https://ted.europa.eu/en/notice/-/detail/356463-2024)
- **Saw** 2025-06-03: Ayuntamiento de Barakaldo - Ayuntamiento de Barakaldo, Result notice with no winner: Servicio de inhumaciones y exhumaciones, así como el mantenimiento de los cementerios municipales de San Vicente y El Regato en Barakaldo.. [source](https://ted.europa.eu/en/notice/-/detail/357177-2025)  
  **Predicted** If a buyer's result notice reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) whose text contains the first 80 characters of the earlier notice's title within 180 days. Window closes 2025-11-30.  
  **Happened** 2025-06-25, 22 days later: Ayuntamiento de Barakaldo - Ayuntamiento de Barakaldo, Servicio de inhumaciones y exhumaciones, así como el mantenimiento de los cementerios municipales de San Vicente y El Regato en Barakaldo.. [ted:407426-2025](https://ted.europa.eu/en/notice/-/detail/407426-2025)
- **Saw** 2025-09-10: ПРОФЕСИОНАЛНА ГИМНАЗИЯ ПО ЗЕМЕДЕЛИЕ "СТЕФАН ЦАНОВ", Result notice with no winner: „Доставка, монтаж и въвеждане в експлоатация на лабораторно оборудване по проект: „Изграждане на център за високи постижения в професионалното образование и обу. [source](https://ted.europa.eu/en/notice/-/detail/589377-2025)  
  **Predicted** If a buyer's result notice reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) whose text contains the first 80 characters of the earlier notice's title within 180 days. Window closes 2026-03-09.  
  **Happened** 2025-11-06, 57 days later: ПРОФЕСИОНАЛНА ГИМНАЗИЯ ПО ЗЕМЕДЕЛИЕ "СТЕФАН ЦАНОВ", „Доставка, монтаж и въвеждане в експлоатация на лабораторно оборудване по проект: „Изграждане на център за високи постижения в професионалното образование и обучение в Професионална гимназия по земеделие „Стефан Цанов“ – град Кнежа по три обособени позиции". [ted:734411-2025](https://ted.europa.eu/en/notice/-/detail/734411-2025)
- **Saw** 2025-12-17: Akcinė bendrovė „Oro navigacija“ (PV), Result notice with no winner: Radijo ryšio įranga / Radio Equipment. [source](https://ted.europa.eu/en/notice/-/detail/837537-2025)  
  **Predicted** If a buyer's result notice reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) whose text contains the first 80 characters of the earlier notice's title within 180 days. Window closes 2026-06-15.  
  **Happened** 2026-04-07, 111 days later: Akcinė bendrovė „Oro navigacija“ (PV), Radijo ryšio įranga / Radio Equipment. [ted:234059-2026](https://ted.europa.eu/en/notice/-/detail/234059-2026)
- **Saw** 2026-03-20: Zakład Utylizacji Odpadów Stałych sp. z o.o., Result notice with no winner: Odbiór i zagospodarowanie odpadów o kodzie 20 02 01 – odpady ulegające biodegradacji, w ilości do 8 000 Mg. [source](https://ted.europa.eu/en/notice/-/detail/193765-2026)  
  **Predicted** If a buyer's result notice reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) whose text contains the first 80 characters of the earlier notice's title within 180 days. Window closes 2026-09-16.  
  **Happened** 2026-03-27, 7 days later: Zakład Utylizacji Odpadów Stałych sp. z o.o., Odbiór i zagospodarowanie odpadów o kodzie  20 02 01 – odpady ulegające biodegradacji.. [ted:214425-2026](https://ted.europa.eu/en/notice/-/detail/214425-2026)

Signals with no tender (false alarms): 2024-01-02 Gulbenes novada pašvaldība; 2024-09-13 Bau- und Liegenschaftsbetrieb NRW Zentrale; 2025-07-04 ВТОРА СПЕЦИАЛИЗИРАНА АКУШЕРО-ГИНЕКОЛОГИЧНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ-ШЕЙНОВО ЕАД.
Tenders with no signal (misses): [ted:824546-2026](https://ted.europa.eu/en/notice/-/detail/824546-2026) 2026-11-27; [ted:824547-2026](https://ted.europa.eu/en/notice/-/detail/824547-2026) 2026-11-27; [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

# PARTIAL: A medical tender ends with no winner in Poland, Bulgaria or Romania

**Idea.** Hospitals in Poland, Bulgaria and Romania re-run a failed medical tender, and take a month or more to do it.
**Rule.** If a medical result notice (CPV 33) of a buyer in Poland, Bulgaria or Romania reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED result notices (eForms), medical equipment and supplies (CPV 33), Poland, Bulgaria, Romania, no lot got a winner

**Verdict: PARTIAL.** fails: lead time (median 24.0 days (need 30))

| | |
|---|---|
| Signals | 3421 in the file, 3421 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 45%: 1528 of 3421 (95% interval 43% to 46%) |
| Baseline 1: same organisations, random days away from the signal's own window | 27% (organisation level; after the signal: 45%; n=3421) |
| Baseline 2: matched organisations without the signal | 1.7% (1016 control organisations) |
| Same organisations, same length of time just before the signal | 46% |
| Lift over random days | 1.63 (95% interval 1.53 to 1.74) |
| Lift over matched organisations | 26.58 (95% interval 20.52 to 34.44) |
| Lead time (signal to tender) | median 24.0 days; middle half 8.0 to 73.0; 46% at least 30 days ahead (n=1528) |
| Real tenders in scope | 76734; caught 3762 (4.9%); missed 72972 |
| Of those in Viran's dataset | 393 in scope, 32 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 3421 | 36% (1248) | 3.4% (2600 of 76734) | 1.89 |
| balanced | 180 | 3421 | 45% (1528) | 4.9% (3762 of 76734) | 1.63 |
| wide | 365 | 2632 | 54% (1434) | 7.0% (5334 of 76734) | 1.44 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3421 scoreable signals (need 30)
- PASS **hit rate**: 45%, 95% interval 43% to 46% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.63 (95% interval 1.53 to 1.74) over a baseline of 27%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 26.58 (95% interval 20.52 to 34.44) over a baseline of 1.7%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.3% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 24.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-10-02: before 45% (1073 of 2397), after 44% (455 of 1024)

## Leakage
- Signals with any linked tender: 1899. Tender on or before the signal (and none after): 0. Same procedure as the signal: 11. Share not ahead: 0.3%.
- Hits inside 7 days: 308 (20%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 3421.

## Out of time
- cut 2025-10-02: before 45% (1073 of 2397), after 44% (455 of 1024). Holds.

## Organisations
- 653 organisations in the signals, 653 found as buyers in the corpus (653 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-05-28: МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ - ПРОФ.Д-Р ПАРАСКЕВ СТОЯНОВ АД, Result notice, no winner in any lot (no-signed): Доставка на медицински изделия и консумативи за нуждите на отделенията на МБАЛ"Проф. д-р П.Стоянов" АД Лч, чрез периодично повтарящи се доставки. [source](https://ted.europa.eu/en/notice/-/detail/314039-2024)  
  **Predicted** If a medical result notice (CPV 33) of a buyer in Poland, Bulgaria or Romania reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2024-11-24.  
  **Happened** 2024-08-09, 73 days later: МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ - ПРОФ.Д-Р ПАРАСКЕВ СТОЯНОВ АД, Доставка на медицински изделия и разтвори за пациенти с терминална бъбречна недостатъчност на диализа за нуждите на МБАЛ "Проф. д-р Параскев Стоянов" АД гр. Ловеч. [ted:480822-2024](https://ted.europa.eu/en/notice/-/detail/480822-2024)
- **Saw** 2025-03-26: MUNICIPIUL VULCAN, Result notice, no winner in any lot (all tenders rejected): Dotari cu echipamente pentru ambulatoriu din municipiul Vulcan in cadrul proiectului: MODERNIZAREA AMBULATORIULUI DIN MUNICIPIUL VULCAN. [source](https://ted.europa.eu/en/notice/-/detail/195346-2025)  
  **Predicted** If a medical result notice (CPV 33) of a buyer in Poland, Bulgaria or Romania reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2025-09-22.  
  **Happened** 2025-07-23, 119 days later: MUNICIPIUL VULCAN, Dotari cu echipamente pentru ambulatoriu din municipiul Vulcan in cadrul proiectului: MODERNIZAREA AMBULATORIULUI DIN MUNICIPIUL VULCAN. [ted:482075-2025](https://ted.europa.eu/en/notice/-/detail/482075-2025)
- **Saw** 2025-09-17: JUDETUL MARAMURES (CONSILIUL JUDETEAN MARAMURES), Result notice, no winner in any lot (all tenders rejected): FURNIZARE ECHIPAMENTE ȘI DOTĂRI în cadrul proiectului „Dotarea compartimentului de terapie intensivă neonatală din cadrul Spitalului Județean de Urgență Dr. Con. [source](https://ted.europa.eu/en/notice/-/detail/608030-2025)  
  **Predicted** If a medical result notice (CPV 33) of a buyer in Poland, Bulgaria or Romania reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2026-03-16.  
  **Happened** 2025-09-25, 8 days later: JUDETUL MARAMURES (CONSILIUL JUDETEAN MARAMURES), FURNIZARE ECHIPAMENTE ȘI DOTĂRI în cadrul proiectului „Dotarea compartimentului de terapie intensivă neonatală din cadrul Spitalului Județean de Urgență Dr. Constantin Opriș cu aparatură medicală de înaltă performanță” - LOT 1 și LOT 2 - procedură reluată. [ted:626324-2025](https://ted.europa.eu/en/notice/-/detail/626324-2025)
- **Saw** 2025-11-21: УНИВЕРСИТЕТСКА МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ И СПЕШНА МЕДИЦИНА Н.И. ПИРОГОВ ЕАД, Result notice, no winner in any lot (all tenders rejected): Доставка на медицински изделия за анестезиология, електрохирургия и други специфични медицински изделия/консумативи за нуждите на УМБАЛСМ „Н. И. Пирогов“ ЕАД – . [source](https://ted.europa.eu/en/notice/-/detail/775401-2025)  
  **Predicted** If a medical result notice (CPV 33) of a buyer in Poland, Bulgaria or Romania reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2026-05-20.  
  **Happened** 2025-12-15, 24 days later: УНИВЕРСИТЕТСКА МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ И СПЕШНА МЕДИЦИНА Н.И. ПИРОГОВ ЕАД, „Доставка на медицински изделия за ентерално хранене , медицински консумативи за флексибилни ендоскопи и други специфични медицински изделия за нуждите на Клиника по детска хирургия на УМБАЛСМ "Н.И.Пирогов" ЕАД. [ted:830301-2025](https://ted.europa.eu/en/notice/-/detail/830301-2025)
- **Saw** 2025-12-08: Uniwersytecki Dziecięcy Szpital Kliniczny im. L. Zamenhofa w Białymstoku, Result notice, no winner in any lot (change of needs): Dostawa materiałów do przeszczepów. [source](https://ted.europa.eu/en/notice/-/detail/814417-2025)  
  **Predicted** If a medical result notice (CPV 33) of a buyer in Poland, Bulgaria or Romania reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2026-06-06.  
  **Happened** 2025-12-10, 2 days later: Uniwersytecki Dziecięcy Szpital Kliniczny im. L. Zamenhofa w Białymstoku, DOSTAWA MATERIAŁÓW DO PRZESZCZEPÓW. [ted:819926-2025](https://ted.europa.eu/en/notice/-/detail/819926-2025)

Signals with no tender (false alarms): 2024-01-04 Mazowiecki Szpital Bródnowski Spółka z ograniczoną odpowiedzialnością; 2024-11-26 Ministerul Apararii - U.M 02175 Constanta; 2025-09-11 МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ "КНЯГИНЯ КЛЕМЕНТИНА" - СОФИЯ ЕАД.
Tenders with no signal (misses): [ted:824547-2026](https://ted.europa.eu/en/notice/-/detail/824547-2026) 2026-11-27; [ted:824618-2026](https://ted.europa.eu/en/notice/-/detail/824618-2026) 2026-11-27; [ted:824620-2026](https://ted.europa.eu/en/notice/-/detail/824620-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

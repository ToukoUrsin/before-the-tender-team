# PROVEN: TED next-notice field (day, month or quarter stated), buyers in BGR (same title start)

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1140 in the file, 994 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 48%: 479 of 994 (95% interval 45% to 51%) |
| Baseline 1: same organisations, random days away from the signal's own window | 26% (organisation level; after the signal: 48%; n=994) |
| Baseline 2: matched organisations without the signal | 5.3% (363 control organisations) |
| Same organisations, same length of time just before the signal | 23% |
| Lift over random days | 1.88 (95% interval 1.66 to 2.13) |
| Lift over matched organisations | 9.06 (95% interval 6.92 to 11.87) |
| Lead time (signal to tender) | median 387.0 days; middle half 346.0 to 682.5; 100% at least 30 days ahead (n=479) |
| Real tenders in scope | 12343; caught 533 (4.3%); missed 11810 |
| Of those in Viran's dataset | 23 in scope, 0 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 1018 | 30% (307) | 2.5% (315 of 12343) | 1.56 |
| balanced | 90 | 994 | 48% (479) | 4.3% (533 of 12343) | 1.88 |
| wide | 270 | 946 | 62% (590) | 5.8% (720 of 12343) | 1.46 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 994 scoreable signals (need 30)
- PASS **hit rate**: 48%, 95% interval 45% to 51% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.88 (95% interval 1.66 to 2.13) over a baseline of 26%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 9.06 (95% interval 6.92 to 11.87) over a baseline of 5.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 387.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-04-17: before 48% (334 of 696), after 49% (145 of 298)

## Leakage
- Signals with any linked tender: 657. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1140.

## Out of time
- cut 2023-04-17: before 48% (334 of 696), after 49% (145 of 298). Holds.

## Organisations
- 260 organisations in the signals, 260 found as buyers in the corpus (7 exact name, 0 by name inside name, 0 by key words, 253 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-10-15: МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ-Д-Р АТАНАС ДАФОВСКИ АД, "Доставка на лекарствени продукти извън Приложение №2 на Позитивния лекарствен списък за нуждите на МБАЛ "Д-р Атанас Дафовски" АД гр.Кърджали – III ча | Estimated timing for further notices: м. септември 2022г. - м. октомври 2022г. | parsed window 2022-09-01..2022-09-30 (month) (522354-2021). [source](https://ted.europa.eu/en/notice/-/detail/522354-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2022-12-14.  
  **Happened** 2022-09-26, 346 days later: МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ-Д-Р АТАНАС ДАФОВСКИ АД, "Доставка на лекарствени продукти по Приложение №2 от Позитивния лекарствен списък за нуждите на МБАЛ "Д-р Атанас Дафовски" АД гр.Кърджали". [ted:522986-2022](https://ted.europa.eu/en/notice/-/detail/522986-2022)
- **Saw** 2021-12-14: МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ - Д-Р БРАТАН ШУКЕРОВ АД, „Доставка на лекарствени продукти за нуждите на МБАЛ “Д-р Братан Шукеров”АД по обособени позиции – III част“ | Estimated timing for further notices: ноември 2023 | parsed window 2023-11-01..2023-11-30 (month) (637227-2021). [source](https://ted.europa.eu/en/notice/-/detail/637227-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2024-02-13.  
  **Happened** 2023-10-27, 682 days later: МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ - Д-Р БРАТАН ШУКЕРОВ АД, „Доставка на лекарствени продукти за нуждите на МБАЛ “Д-р Братан Шукеров”АД по обособени позиции – II част“. [ted:654830-2023](https://ted.europa.eu/en/notice/-/detail/654830-2023)
- **Saw** 2023-03-13: МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ "СВ.ПАНТЕЛЕЙМОН" - ЯМБОЛ АД, „Доставка на лабораторни реактиви и консумативи и рентгенови филми за нуждите на МБАЛ „Св. Пантелеймон-Ямбол” АД“ | Estimated timing for further notices: м. март 2024г. | parsed window 2024-03-01..2024-03-31 (month) (151394-2023). [source](https://ted.europa.eu/en/notice/-/detail/151394-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2024-06-14.  
  **Happened** 2024-04-03, 387 days later: МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ "СВ.ПАНТЕЛЕЙМОН" - ЯМБОЛ АД, „Доставка на лабораторни реактиви и консумативи и рентгенови филми за нуждите на МБАЛ „Св. Пантелеймон-Ямбол” АД“. [ted:193779-2024](https://ted.europa.eu/en/notice/-/detail/193779-2024)
- **Saw** 2023-04-26: Многопрофилна болница за активно лечение "Национална кардиологична болница" ЕАД, Абонаментна поддръжка и сервизно обслужване на медицинска апаратура | Estimated timing for further notices: м. април 2025г. | parsed window 2025-04-01..2025-04-30 (month) (247566-2023). [source](https://ted.europa.eu/en/notice/-/detail/247566-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2025-07-14.  
  **Happened** 2025-06-16, 782 days later: Многопрофилна болница за активно лечение "Национална кардиологична болница" ЕАД, Абонаментна поддръжка и сервизно обслужване на медицинска апаратура. [ted:385995-2025](https://ted.europa.eu/en/notice/-/detail/385995-2025)
- **Saw** 2023-11-27: Многопрофилна болница за активно лечение "Национална кардиологична болница" ЕАД, Доставка на медицински изделия – консумативи за ендоваскуларно лечение | Estimated timing for further notices: м. ноември 2024г | parsed window 2024-11-01..2024-11-30 (month) (717340-2023). [source](https://ted.europa.eu/en/notice/-/detail/717340-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2025-02-13.  
  **Happened** 2024-09-03, 281 days later: Многопрофилна болница за активно лечение "Национална кардиологична болница" ЕАД, Доставка на медицински изделия – консумативи за кардиостимулация. [ted:526331-2024](https://ted.europa.eu/en/notice/-/detail/526331-2024)

Signals with no tender (false alarms): 2023-01-30 СПЕЦИАЛИЗИРАНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ НА ОНКОЛОГИЧНИ ЗАБОЛЯВАНИЯ Д-Р МАРКО АНТОНОВ МАРКОВ-ВАРНА ЕООД (60270-2023); 2023-12-15 Многопрофилна болница за активно лечение "Национална кардиологична болница" ЕАД (760145-2023); 2022-01-04 МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ - ХАСКОВО АД (2342-2022).
Tenders with no signal (misses): [ted:824905-2026](https://ted.europa.eu/en/notice/-/detail/824905-2026) 2026-11-27; [ted:825499-2026](https://ted.europa.eu/en/notice/-/detail/825499-2026) 2026-11-27; [ted:825595-2026](https://ted.europa.eu/en/notice/-/detail/825595-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

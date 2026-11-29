# PROVEN: TED next-notice field, buyers in BGR

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1373 in the file, 1174 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 60%: 702 of 1174 (95% interval 57% to 63%) |
| Baseline 1: same organisations, random days away from the signal's own window | 39% (organisation level; after the signal: 60%; n=1174) |
| Baseline 2: matched organisations without the signal | 21% (371 control organisations) |
| Same organisations, same length of time just before the signal | 36% |
| Lift over random days | 1.54 (95% interval 1.41 to 1.68) |
| Lift over matched organisations | 2.83 (95% interval 2.51 to 3.20) |
| Lead time (signal to tender) | median 404.0 days; middle half 346.2 to 726.0; 100% at least 30 days ahead (n=702) |
| Real tenders in scope | 14248; caught 890 (6.2%); missed 13358 |
| Of those in Viran's dataset | 33 in scope, 0 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 1198 | 41% (493) | 4.0% (572 of 14248) | 1.37 |
| balanced | 90 | 1174 | 60% (702) | 6.2% (890 of 14248) | 1.54 |
| wide | 270 | 1100 | 77% (850) | 9.0% (1286 of 14248) | 1.30 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1174 scoreable signals (need 30)
- PASS **hit rate**: 60%, 95% interval 57% to 63% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.54 (95% interval 1.41 to 1.68) over a baseline of 39%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.83 (95% interval 2.51 to 3.20) over a baseline of 21%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 404.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-04-14: before 59% (482 of 822), after 62% (220 of 352)

## Leakage
- Signals with any linked tender: 957. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1373.

## Out of time
- cut 2023-04-14: before 59% (482 of 822), after 62% (220 of 352). Holds.

## Organisations
- 309 organisations in the signals, 309 found as buyers in the corpus (9 exact name, 0 by name inside name, 0 by key words, 300 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-11-26: ОБЩИНА ТУНДЖА, „Периодична доставка на яйца, риба и други хранителни продукти за нуждите на Социално предприятие „Домашен социален патронаж” - с. Победа, Община „Тун | Estimated timing for further notices: Септември/Октомври 2022г. | parsed window 2022-10-01..2022-10-31 (month) (602985-2021). [source](https://ted.europa.eu/en/notice/-/detail/602985-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-01-14.  
  **Happened** 2022-09-02, 280 days later: ОБЩИНА ТУНДЖА, „Периодична доставка на хляб и хранителни продукти за нуждите на „ДСХ” и „ДСП” - с. Болярско, СП „ДСП” - с. Победа, Община „Тунджа” по 10 обособени позиции.. [ted:476207-2022](https://ted.europa.eu/en/notice/-/detail/476207-2022)
- **Saw** 2022-12-09: ВОДОСНАБДЯВАНЕ И КАНАЛИЗАЦИЯ - ВАРНА ООД, Доставка на ферихлорид за нуждите на пречиствателните станции в район „Пречистване“ на „Водоснабдяване и канализация - Варна“ ООД | Estimated timing for further notices: м. 10.2023 г. | parsed window 2023-10-01..2023-10-31 (month) (682424-2022). [source](https://ted.europa.eu/en/notice/-/detail/682424-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-01-14.  
  **Happened** 2023-11-20, 346 days later: ВОДОСНАБДЯВАНЕ И КАНАЛИЗАЦИЯ - ВАРНА ООД, Доставка на ферихлорид за нуждите на пречиствателните станции в район „Пречистване“ на „Водоснабдяване и канализация - Варна“ ООД. [ted:701804-2023](https://ted.europa.eu/en/notice/-/detail/701804-2023)
- **Saw** 2023-02-17: ВОДОСНАБДЯВАНЕ И КАНАЛИЗАЦИЯ ЕАД - Бургас, Доставка на разтвор на железен трихлорид (ферихлорид) за нуждите на ПСОВ и на натриев хипохлорит за дезинфекция на питейни води в системата на „Водосн | Estimated timing for further notices: 2025 г. | parsed window 2025-01-01..2025-12-31 (year) (101864-2023). [source](https://ted.europa.eu/en/notice/-/detail/101864-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-09-30.  
  **Happened** 2025-09-01, 927 days later: ВОДОСНАБДЯВАНЕ И КАНАЛИЗАЦИЯ ЕАД, Доставка на алуминиев хлорид хидроксид – течен за пречистване на питейни води в Пречиствателните станции за питейни води във „Водоснабдяване и канализация” ЕАД, гр. Бургас. [ted:566996-2025](https://ted.europa.eu/en/notice/-/detail/566996-2025)
- **Saw** 2023-03-10: СПЕЦИАЛИЗИРАНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ НА ОНКОЛОГИЧНИ ЗАБОЛЯВАНИЯ Д-Р МАРКО АНТОНОВ МАРКОВ-ВАРНА ЕООД, “Доставка чрез периодични заявки на медицински изделия,които НЗОК не заплаща,за нуждите на ОХООЗ към „СБАЛОЗ д-р М.Марков - Варна“ЕООД,по обособени по | Estimated timing for further notices: февруари 2025г. | parsed window 2025-02-01..2025-02-28 (month) (143489-2023). [source](https://ted.europa.eu/en/notice/-/detail/143489-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-05-15.  
  **Happened** 2025-03-05, 726 days later: СПЕЦИАЛИЗИРАНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ НА ОНКОЛОГИЧНИ ЗАБОЛЯВАНИЯ Д-Р МАРКО АНТОНОВ МАРКОВ-ВАРНА ЕООД, „Доставка чрез периодични заявки на медицински изделия за нуждите на „СБАЛОЗ д-р Марко Антонов Марков - Варна“ ЕООД“. [ted:143625-2025](https://ted.europa.eu/en/notice/-/detail/143625-2025)
- **Saw** 2023-09-01: Многопрофилна болница за активно лечение "Национална кардиологична болница" ЕАД, Доставка на лекарствени продукти | Estimated timing for further notices: м. август 2024г. | parsed window 2024-08-01..2024-08-31 (month) (525609-2023). [source](https://ted.europa.eu/en/notice/-/detail/525609-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-11-14.  
  **Happened** 2024-10-09, 404 days later: Многопрофилна болница за активно лечение "Национална кардиологична болница" ЕАД, Доставка на лекарствени продукти - Втора част. [ted:606798-2024](https://ted.europa.eu/en/notice/-/detail/606798-2024)

Signals with no tender (false alarms): 2023-01-30 ОБЩИНА КНЕЖА (58625-2023); 2024-08-12 ДЪРЖАВНА ПСИХИАТРИЧНА БОЛНИЦА "Д-Р ГЕОРГИ КИСЬОВ" (485579-2024); 2022-01-19 ВОДОСНАБДЯВАНЕ И КАНАЛИЗАЦИЯ ЕООД (30560-2022).
Tenders with no signal (misses): [ted:824905-2026](https://ted.europa.eu/en/notice/-/detail/824905-2026) 2026-11-27; [ted:825499-2026](https://ted.europa.eu/en/notice/-/detail/825499-2026) 2026-11-27; [ted:825595-2026](https://ted.europa.eu/en/notice/-/detail/825595-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

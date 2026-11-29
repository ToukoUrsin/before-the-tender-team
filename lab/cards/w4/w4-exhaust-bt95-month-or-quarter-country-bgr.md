# PROVEN: TED next-notice field (day, month or quarter stated), buyers in BGR

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1140 in the file, 994 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 63%: 630 of 994 (95% interval 60% to 66%) |
| Baseline 1: same organisations, random days away from the signal's own window | 40% (organisation level; after the signal: 63%; n=994) |
| Baseline 2: matched organisations without the signal | 23% (363 control organisations) |
| Same organisations, same length of time just before the signal | 37% |
| Lift over random days | 1.57 (95% interval 1.44 to 1.72) |
| Lift over matched organisations | 2.76 (95% interval 2.44 to 3.12) |
| Lead time (signal to tender) | median 397.0 days; middle half 343.0 to 707.8; 100% at least 30 days ahead (n=630) |
| Real tenders in scope | 12343; caught 806 (6.5%); missed 11537 |
| Of those in Viran's dataset | 23 in scope, 0 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 1018 | 43% (442) | 4.2% (520 of 12343) | 1.40 |
| balanced | 90 | 994 | 63% (630) | 6.5% (806 of 12343) | 1.57 |
| wide | 270 | 946 | 80% (754) | 9.1% (1126 of 12343) | 1.31 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 994 scoreable signals (need 30)
- PASS **hit rate**: 63%, 95% interval 60% to 66% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.57 (95% interval 1.44 to 1.72) over a baseline of 40%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.76 (95% interval 2.44 to 3.12) over a baseline of 23%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 397.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-04-17: before 63% (437 of 696), after 65% (193 of 298)

## Leakage
- Signals with any linked tender: 834. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1140.

## Out of time
- cut 2023-04-17: before 63% (437 of 696), after 65% (193 of 298). Holds.

## Organisations
- 260 organisations in the signals, 260 found as buyers in the corpus (7 exact name, 0 by name inside name, 0 by key words, 253 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-05-12: „Специализирана болница за активно лечение по акушерство и гинекология „Майчин дом“ ЕАД, Доставка на медицински консумативи | Estimated timing for further notices: м. март 2022 г. | parsed window 2022-03-01..2022-03-31 (month) (237868-2021). [source](https://ted.europa.eu/en/notice/-/detail/237868-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2022-06-14.  
  **Happened** 2022-06-13, 397 days later: Специализирана болница за активно лечение по акушерство и гинекология - Майчин дом ЕАД, Доставка на медицински консумативи. [ted:314874-2022](https://ted.europa.eu/en/notice/-/detail/314874-2022)
- **Saw** 2022-01-14: Многопрофилна болница за активно лечение "Национална кардиологична болница" ЕАД, Приготвяне и доставяне на болнична храна за пациентите на МБАЛ „НКБ” ЕАД | Estimated timing for further notices: м. януари 2024г. | parsed window 2024-01-01..2024-01-31 (month) (19617-2022). [source](https://ted.europa.eu/en/notice/-/detail/19617-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-04-15.  
  **Happened** 2023-12-22, 707 days later: Многопрофилна болница за активно лечение "Национална кардиологична болница" ЕАД, Приготвяне и доставяне на болнична храна за пациентите на МБАЛ „НКБ” ЕАД. [ted:781015-2023](https://ted.europa.eu/en/notice/-/detail/781015-2023)
- **Saw** 2023-08-25: Многопрофилна болница за активно лечение "Национална кардиологична болница" ЕАД, Доставка на медицински изделия - консумативи за кардиостимулация | Estimated timing for further notices: м. август 2024г. | parsed window 2024-08-01..2024-08-31 (month) (516315-2023). [source](https://ted.europa.eu/en/notice/-/detail/516315-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-11-14.  
  **Happened** 2024-05-29, 278 days later: Многопрофилна болница за активно лечение "Национална кардиологична болница" ЕАД, Доставка на медицински изделия – консумативи за инвазивна кардиология за възрастни, инвазивни процедури при деца, ендоваскуларно лечение и електрофизиология в кардиологията. [ted:318161-2024](https://ted.europa.eu/en/notice/-/detail/318161-2024)
- **Saw** 2023-09-26: ОБЩИНА ИВАНОВО, „Зимно поддържане - снегопочистване и опесъчаване на уличната мрежа на територията на oбщина Иваново по обособени позиции за зимен период 2023/2024 г. | Estimated timing for further notices: 15.09.2024г. | parsed window 2024-09-15..2024-09-15 (date) (578227-2023). [source](https://ted.europa.eu/en/notice/-/detail/578227-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-12-14.  
  **Happened** 2024-09-03, 343 days later: ОБЩИНА ИВАНОВО, „Зимно поддържане - снегопочистване и опесъчаване на уличната мрежа на територията на oбщина Иваново по обособени позиции за зимен период 2024/2025 г.“. [ted:528300-2024](https://ted.europa.eu/en/notice/-/detail/528300-2024)
- **Saw** 2023-10-10: ДЪРЖАВНО ПРЕДПРИЯТИЕ "РЪКОВОДСТВО НА ВЪЗДУШНОТО ДВИЖЕНИЕ" ТПП, Електронни съобщителни услуги, свързани с ползването на GSM/UMTS мрежи | Estimated timing for further notices: 01.12.2025 г. | parsed window 2025-12-01..2025-12-01 (date) (609727-2023). [source](https://ted.europa.eu/en/notice/-/detail/609727-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-03-01.  
  **Happened** 2025-12-24, 806 days later: ДЪРЖАВНО ПРЕДПРИЯТИЕ "РЪКОВОДСТВО НА ВЪЗДУШНОТО ДВИЖЕНИЕ" ТПП, Електронни съобщителни услуги, свързани с ползването на GSM/UMTS мрежи. [ted:862881-2025](https://ted.europa.eu/en/notice/-/detail/862881-2025)

Signals with no tender (false alarms): 2023-01-30 ОБЩИНА КНЕЖА (58625-2023); 2024-02-05 МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ "Д-Р СТОЙЧО ХРИСТОВ" ЕООД (73317-2024); 2022-01-19 ВОДОСНАБДЯВАНЕ И КАНАЛИЗАЦИЯ ЕООД (30560-2022).
Tenders with no signal (misses): [ted:824905-2026](https://ted.europa.eu/en/notice/-/detail/824905-2026) 2026-11-27; [ted:825499-2026](https://ted.europa.eu/en/notice/-/detail/825499-2026) 2026-11-27; [ted:825595-2026](https://ted.europa.eu/en/notice/-/detail/825595-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

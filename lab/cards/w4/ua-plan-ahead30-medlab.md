# PARTIAL: Ukraine: plans 30+ days ahead, medical and laboratory (CPV 33, 38)

**Idea.** The buyer must publish a plan line before it can open the tender; the question is how long before.
**Rule.** If a Ukrainian buyer publishes a Prozorro plan with a competitive procedure type for medical or laboratory supplies (CPV 33, 38) whose planned start month begins 30 days or more after the publication day, expect the tender that cites this plan within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Prozorro plans (public API)

**Verdict: PARTIAL.** fails: enough signals (21 scoreable signals (need 30)); fails: holds after the cut date (cut 2025-01-23: before 71% (12 of 17), after 100% (4 of 4); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 21 in the file, 21 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 76%: 16 of 21 (95% interval 55% to 89%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 14% (30 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 4.71 (95% interval 1.75 to 12.69) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 16 codes ever seen in a notice |
| Lead time (signal to tender) | median 122.0 days; middle half 84.0 to 151.2; 100% at least 30 days ahead (n=16) |
| Real tenders in scope | 1641; caught 16 (1.0%); missed 1625 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 21 | 38% (8) | 0.5% (8 of 1641) | 3.11 |
| balanced | 365 | 21 | 76% (16) | 1.0% (16 of 1641) | n/a |
| wide | 540 | 17 | 71% (12) | 1.0% (16 of 1641) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 21 scoreable signals (need 30)
- PASS **hit rate**: 76%, 95% interval 55% to 89% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 16 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 122.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-01-23: before 71% (12 of 17), after 100% (4 of 4); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 16. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 16; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-01-23: before 71% (12 of 17), after 100% (4 of 4); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 6 organisations in the signals, 6 found as buyers in the corpus (6 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-23: Український науково-дослідний інститут спеціальної техніки та судових експертиз Служби безпеки України [EDR 20001993], Пристрої дистанційного керування Пристрої дистанційного керування в асортименті  (38820000-9) (Пристрої дистанційного керування; 97300.0 UAH; planned start 2025-06; aboveThreshold) (77C1C0B9B4BD490FA77950DCB006B7D1). [source](https://prozorro.gov.ua/plan/UA-P-2025-01-23-005515-a)  
  **Predicted** If a Ukrainian buyer publishes a Prozorro plan with a competitive procedure type for medical or laboratory supplies (CPV 33, 38) whose planned start month begins 30 days or more after the publication day, expect the tender that cites this plan within 365 days. Window closes 2026-01-23.  
  **Happened** 2025-05-15, 112 days later: Український науково-дослідний інститут спеціальної техніки та судових експертиз Служби безпеки України [EDR 20001993], Пристрої дистанційного керування Пристрої дистанційного керування в асортименті  (38820000-9). [prozorro:UA-2025-05-15-010608-a](https://prozorro.gov.ua/tender/UA-2025-05-15-010608-a)
- **Saw** 2025-01-23: ДЕРЖАВНА УСТАНОВА "НАУКОВО-ПРАКТИЧНИЙ МЕДИЧНИЙ ЦЕНТР ДИТЯЧОЇ КАРДІОЛОГІЇ ТА КАРДІОХІРУРГІЇ МІНІСТЕРСТВА ОХОРОНИ ЗДОРОВ'Я УКРАЇНИ" [EDR 26385055], Код ДК 021:2015 - 33600000-6 Фармацевтична продукція (Антитромбін ІІІ людини; Барбітурати в комбінації з препаратами інших груп; Ертапенем; Каспофунгін; Вітаміни Д2, К, А, Е; Кангрелор; Комбінований розчин; Ептифібатид) 8 лотів (Фармацевтична продукція; 1077967.0 UAH; planned start 2025-04 (70C0750AD0AC4DBCA0E9BDF2AB8A4B03). [source](https://prozorro.gov.ua/plan/UA-P-2025-01-23-016690-a)  
  **Predicted** If a Ukrainian buyer publishes a Prozorro plan with a competitive procedure type for medical or laboratory supplies (CPV 33, 38) whose planned start month begins 30 days or more after the publication day, expect the tender that cites this plan within 365 days. Window closes 2026-01-23.  
  **Happened** 2025-04-14, 81 days later: ДЕРЖАВНА УСТАНОВА "НАУКОВО-ПРАКТИЧНИЙ МЕДИЧНИЙ ЦЕНТР ДИТЯЧОЇ КАРДІОЛОГІЇ ТА КАРДІОХІРУРГІЇ МІНІСТЕРСТВА ОХОРОНИ ЗДОРОВ'Я УКРАЇНИ" [EDR 26385055], Код ДК 021:2015 - 33600000-6 Фармацевтична продукція (Антитромбін ІІІ людини; Барбітурати в комбінації з препаратами інших груп; Ертапенем; Каспофунгін; Вітаміни Д2, К, А, Е; Кангрелор; Комбінований розчин; Ептифібатид) 8 лотів. [prozorro:UA-2025-04-14-005762-a](https://prozorro.gov.ua/tender/UA-2025-04-14-005762-a)
- **Saw** 2025-01-23: ДЕРЖАВНА УСТАНОВА "НАУКОВО-ПРАКТИЧНИЙ МЕДИЧНИЙ ЦЕНТР ДИТЯЧОЇ КАРДІОЛОГІЇ ТА КАРДІОХІРУРГІЇ МІНІСТЕРСТВА ОХОРОНИ ЗДОРОВ'Я УКРАЇНИ" [EDR 26385055], Код ДК 021:2015 - 33710000-0 Парфуми, засоби гігієни та презервативи (33711500-2 Засоби для догляду за шкірою), 7 найменувань (Парфуми, засоби гігієни та презервативи; 111323.33 UAH; planned start 2025-06; aboveThreshold) (CB4E0699A5724936A2E75718F8AC4F9A). [source](https://prozorro.gov.ua/plan/UA-P-2025-01-23-016681-a)  
  **Predicted** If a Ukrainian buyer publishes a Prozorro plan with a competitive procedure type for medical or laboratory supplies (CPV 33, 38) whose planned start month begins 30 days or more after the publication day, expect the tender that cites this plan within 365 days. Window closes 2026-01-23.  
  **Happened** 2025-06-20, 148 days later: ДЕРЖАВНА УСТАНОВА "НАУКОВО-ПРАКТИЧНИЙ МЕДИЧНИЙ ЦЕНТР ДИТЯЧОЇ КАРДІОЛОГІЇ ТА КАРДІОХІРУРГІЇ МІНІСТЕРСТВА ОХОРОНИ ЗДОРОВ'Я УКРАЇНИ" [EDR 26385055], Код ДК 021:2015 - 33710000-0 Парфуми, засоби гігієни та презервативи  (33711500-2 Засоби для догляду за шкірою), 7 найменувань. [prozorro:UA-2025-06-20-009963-a](https://prozorro.gov.ua/tender/UA-2025-06-20-009963-a)
- **Saw** 2025-01-23: ДЕРЖАВНА УСТАНОВА "НАУКОВО-ПРАКТИЧНИЙ МЕДИЧНИЙ ЦЕНТР ДИТЯЧОЇ КАРДІОЛОГІЇ ТА КАРДІОХІРУРГІЇ МІНІСТЕРСТВА ОХОРОНИ ЗДОРОВ'Я УКРАЇНИ" [EDR 26385055], Код ДК 021:2015 - 33690000-3 Лікарські засоби різні (Витратні матеріали та реагенти для автоматичних коагулометрів ACL ELITE Pro Instrumentation Laboratory,  ACL TOP 350 CTS Instrumentation Laboratory, напівавтоматичних   коагулометрів Helena C 4X Helena Biosciences Europe та для газових а (7BFDD76D91194C348D758C1C7E8F87B0). [source](https://prozorro.gov.ua/plan/UA-P-2025-01-23-016695-a)  
  **Predicted** If a Ukrainian buyer publishes a Prozorro plan with a competitive procedure type for medical or laboratory supplies (CPV 33, 38) whose planned start month begins 30 days or more after the publication day, expect the tender that cites this plan within 365 days. Window closes 2026-01-23.  
  **Happened** 2025-03-07, 43 days later: ДЕРЖАВНА УСТАНОВА "НАУКОВО-ПРАКТИЧНИЙ МЕДИЧНИЙ ЦЕНТР ДИТЯЧОЇ КАРДІОЛОГІЇ ТА КАРДІОХІРУРГІЇ МІНІСТЕРСТВА ОХОРОНИ ЗДОРОВ'Я УКРАЇНИ" [EDR 26385055], Код ДК 021:2015 - 33690000-3 Лікарські засоби різні (Витратні матеріали та реагенти для автоматичних коагулометрів ACL ELITE Pro Instrumentation Laboratory,  ACL TOP 350 CTS Instrumentation Laboratory, напівавтоматичних   коагулометрів Helena C 4X Helena Biosciences Europe та для газових аналізаторів GEM Premier 3000 Instrumentation Laboratory,  GEM Premier 3500 Instrumentation Laboratory, агрегометра HELENA AggRAM), 2 лоти

. [prozorro:UA-2025-03-07-003087-a](https://prozorro.gov.ua/tender/UA-2025-03-07-003087-a)
- **Saw** 2025-01-23: Український науково-дослідний інститут спеціальної техніки та судових експертиз Служби безпеки України [EDR 20001993], Скляний посуд лабораторного, санітарно-гігієнічного чи фармацевтичного призначення Лот-1 Віали хроматографічні в асортименті (33793000-5) Лот-2 Капіляри для проведення досліджень методом ТШХ в асортименті (33793000-5) Лот-3 Лайнер для хроматографа Shimadzu (33793000-5) (Скляний посуд лабор (DF63E5E2EA8D4E7DBD33BA8A4F439FA5). [source](https://prozorro.gov.ua/plan/UA-P-2025-01-23-005480-a)  
  **Predicted** If a Ukrainian buyer publishes a Prozorro plan with a competitive procedure type for medical or laboratory supplies (CPV 33, 38) whose planned start month begins 30 days or more after the publication day, expect the tender that cites this plan within 365 days. Window closes 2026-01-23.  
  **Happened** 2025-08-14, 203 days later: Український науково-дослідний інститут спеціальної техніки та судових експертиз Служби безпеки України [EDR 20001993], Скляний посуд лабораторного, санітарно-гігієнічного чи фармацевтичного призначення Лот-1 Віали хроматографічні в асортименті (33793000-5) Лот-2 Капіляри для проведення досліджень методом ТШХ в асортименті (33793000-5) Лот-3 Лайнер для хроматографа Shimadzu (33793000-5). [prozorro:UA-2025-08-14-010510-a](https://prozorro.gov.ua/tender/UA-2025-08-14-010510-a)

Signals with no tender (false alarms): 2025-01-23 Західно-Донбаський професійний ліцей [EDR 02541355] (0864B8881869403097C89FBECAF44DDA); 2025-01-23 ВОЛИНСЬКА МИТНИЦЯ [EDR 43958385] (54DDA7015F324D9FAD5C02C206B78CC1); 2025-01-23 військова частина А0666 [EDR 07805221] (75B817BD297C4008BB4CADA42378C6A5).
Tenders with no signal (misses): [prozorro:UA-2026-11-28-001100-a](https://prozorro.gov.ua/tender/UA-2026-11-28-001100-a) 2026-11-28; [prozorro:UA-2026-11-27-006490-a](https://prozorro.gov.ua/tender/UA-2026-11-27-006490-a) 2026-11-27; [prozorro:UA-2026-11-27-006986-a](https://prozorro.gov.ua/tender/UA-2026-11-27-006986-a) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-28; plus lab/corpus_extra/w4pe-ua-prozorro-tenders.jsonl (716174 tenders). Thresholds: lab/bench.py, top of file.

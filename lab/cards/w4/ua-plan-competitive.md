# DEAD: Ukraine: every Prozorro plan with a competitive procedure

**Idea.** The buyer must publish a plan line before it can open the tender; the question is how long before.
**Rule.** If a Ukrainian buyer publishes a Prozorro plan with a competitive procedure type, expect the tender that cites this plan within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Prozorro plans (public API)

**Verdict: DEAD.** not ahead of the tender: 89% of linked signals have the tender on or before the signal or in the same procedure

| | |
|---|---|
| Signals | 9293 in the file, 9293 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 10%: 929 of 9293 (95% interval 9.4% to 11%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.6% (organisation level; after the signal: 15%; n=8861) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | 5.2% |
| Lift over random days | 5.62 (95% interval 4.90 to 6.44) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | n/a |
| Placebo: the code in a notice on or before the signal date | 7960 of 8943 codes ever seen in a notice |
| Lead time (signal to tender) | median 6.0 days; middle half 1.0 to 20.0; 20% at least 30 days ahead (n=929) |
| Real tenders in scope | 685098; caught 929 (0.1%); missed 684169 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 9293 | 9.0% (840) | 0.1% (840 of 685098) | 8.90 |
| balanced | 180 | 9293 | 10% (929) | 0.1% (929 of 685098) | 5.62 |
| wide | 365 | 9293 | 11% (982) | 0.1% (982 of 685098) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 9293 scoreable signals (need 30)
- FAIL **hit rate**: 10%, 95% interval 9.4% to 11% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 7960 of 8943 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 5.62 (95% interval 4.90 to 6.44) over a baseline of 2.6%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 89% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 6.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-09-24: before 9.6% (667 of 6939), after 11% (262 of 2354)

## Leakage
- Signals with any linked tender: 8943. Tender on or before the signal (and none after): 7960. Same procedure as the signal: 0. Share not ahead: 89%.
- Hits inside 7 days: 486 (52%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 8943; already in a notice on or before the signal date: 7960; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-09-24: before 9.6% (667 of 6939), after 11% (262 of 2354). Holds.

## Organisations
- 4059 organisations in the signals, 4048 found as buyers in the corpus (4030 exact name, 0 by name inside name, 4 by key words, 14 by national id); 11 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-23: Київська філія Товариства з обмеженою відповідальністю «Газорозподільні мережі України» [EDR 45385755], Бензин, дизпаливо, скраплений газ (Нафта і дистиляти; 480148.93 UAH; planned start 2025-01; priceQuotation) (6D46B70C422E4B24A583BFCAB14C011F). [source](https://prozorro.gov.ua/plan/UA-P-2025-01-23-023713-a)  
  **Predicted** If a Ukrainian buyer publishes a Prozorro plan with a competitive procedure type, expect the tender that cites this plan within 365 days. Window closes 2025-07-22.  
  **Happened** 2025-01-29, 6 days later: Київська філія Товариства з обмеженою відповідальністю «Газорозподільні мережі України» [EDR 45385755], Бензин А-95 (Євро 5), картка; Дизельне паливо (Євро 5), картка; Газ нафтовий скраплений, картка. [prozorro:UA-2025-01-29-016257-a](https://prozorro.gov.ua/tender/UA-2025-01-29-016257-a)
- **Saw** 2025-01-23: ФІЛІЯ «ВІДОКРЕМЛЕНИЙ ПІДРОЗДІЛ «АТОМЕНЕРГОМАШ» АКЦІОНЕРНОГО ТОВАРИСТВА «НАЦІОНАЛЬНА АТОМНА ЕНЕРГОГЕНЕРУЮЧА КОМПАНІЯ «ЕНЕРГОАТОМ» [EDR 26444970], «Нове будівництво. Встановлення дизельної електростанції для резервного електропостачання заводу спеціальних технічних засобів. Дніпропетровська область, м. Жовті Води» (Інженерні та будівельні роботи; 7730534.57 UAH; planned start 2025-02; aboveThreshold) (9257FD9CAA73460FB015CB50B9CC02AD). [source](https://prozorro.gov.ua/plan/UA-P-2025-01-23-019494-a)  
  **Predicted** If a Ukrainian buyer publishes a Prozorro plan with a competitive procedure type, expect the tender that cites this plan within 365 days. Window closes 2025-07-22.  
  **Happened** 2025-02-12, 20 days later: ФІЛІЯ «ВІДОКРЕМЛЕНИЙ ПІДРОЗДІЛ «АТОМЕНЕРГОМАШ» АКЦІОНЕРНОГО ТОВАРИСТВА «НАЦІОНАЛЬНА АТОМНА ЕНЕРГОГЕНЕРУЮЧА КОМПАНІЯ «ЕНЕРГОАТОМ» [EDR 26444970], «Нове будівництво. Встановлення дизельної електростанції для резервного електропостачання заводу спеціальних технічних засобів. Дніпропетровська область, м. Жовті Води». [prozorro:UA-2025-02-12-003748-a](https://prozorro.gov.ua/tender/UA-2025-02-12-003748-a)
- **Saw** 2025-09-24: Комунальне некомерційне підприємство "Бердичівська  міська лікарня" Бердичівської міської ради [EDR 01992015], ДК 021:2015 «33140000-3 Медичні матеріали» (Пластини та гвинти для проведення остеосинтезу) (Медичні матеріали; 420000.0 UAH; planned start 2025-09; priceQuotation) (F0A35E2558644631AE9C17C47FFFCF30). [source](https://prozorro.gov.ua/plan/UA-P-2025-09-24-012632-a)  
  **Predicted** If a Ukrainian buyer publishes a Prozorro plan with a competitive procedure type, expect the tender that cites this plan within 365 days. Window closes 2026-03-23.  
  **Happened** 2025-09-25, 1 days later: Комунальне некомерційне підприємство "Бердичівська  міська лікарня" Бердичівської міської ради [EDR 01992015], ДК 021:2015 «33140000-3 Медичні матеріали» (Пластини та гвинти для проведення остеосинтезу). [prozorro:UA-2025-09-25-014312-a](https://prozorro.gov.ua/tender/UA-2025-09-25-014312-a)
- **Saw** 2025-09-24: ХУСТСЬКА ФІЛІЯ ДЕРЖАВНОЇ УСТАНОВИ "ЗАКАРПАТСЬКИЙ ОБЛАСНИЙ ЦЕНТР КОНТРОЛЮ ТА ПРОФІЛАКТИКИ ХВОРОБ МІНІСТЕРСТВА ОХОРОНИ ЗДОРОВ'Я УКРАЇНИ" [EDR 38533555], Електрична енергія без розподілу (Електрична енергія; 98000.0 UAH; planned start 2025-09; priceQuotation) (C336462E15714FEC8A4F619FCEDB77B5). [source](https://prozorro.gov.ua/plan/UA-P-2025-09-24-017095-a)  
  **Predicted** If a Ukrainian buyer publishes a Prozorro plan with a competitive procedure type, expect the tender that cites this plan within 365 days. Window closes 2026-03-23.  
  **Happened** 2025-09-25, 1 days later: ХУСТСЬКА ФІЛІЯ ДЕРЖАВНОЇ УСТАНОВИ "ЗАКАРПАТСЬКИЙ ОБЛАСНИЙ ЦЕНТР КОНТРОЛЮ ТА ПРОФІЛАКТИКИ ХВОРОБ МІНІСТЕРСТВА ОХОРОНИ ЗДОРОВ'Я УКРАЇНИ" [EDR 38533555], Електрична енергія. [prozorro:UA-2025-09-25-010623-a](https://prozorro.gov.ua/tender/UA-2025-09-25-010623-a)
- **Saw** 2025-10-31: АКЦІОНЕРНЕ ТОВАРИСТВО "ЖИТОМИРОБЛЕНЕРГО" [EDR 22048622], код 72250000-2 за ДК 021:2015 «Послуги пов’язані із системами та підтримкою» (послуги з технічного обслуговування оперативних інформаційних  комплексів (ОІК) «СКАТ Енерго») (Послуги, пов’язані із системами та підтримкою; 276000.0 UAH; planned start 2026-01; aboveThreshold) (F078A05FDD484733A93534CCFCF9084A). [source](https://prozorro.gov.ua/plan/UA-P-2025-10-31-012754-a)  
  **Predicted** If a Ukrainian buyer publishes a Prozorro plan with a competitive procedure type, expect the tender that cites this plan within 365 days. Window closes 2026-04-29.  
  **Happened** 2026-01-28, 89 days later: АКЦІОНЕРНЕ ТОВАРИСТВО "ЖИТОМИРОБЛЕНЕРГО" [EDR 22048622], код 72250000-2 за ДК 021:2015 «Послуги пов’язані із системами та підтримкою» (послуги з технічного обслуговування оперативних інформаційних  комплексів (ОІК) «СКАТ Енерго»). [prozorro:UA-2026-01-28-017494-a](https://prozorro.gov.ua/tender/UA-2026-01-28-017494-a)

Signals with no tender (false alarms): 2025-10-31 ДЕРЖАВНЕ ПІДПРИЄМСТВО "МЕДИЧНІ ЗАКУПІВЛІ УКРАЇНИ" [EDR 42574629] (0009F73BBDDE45B592DF116557005407); 2025-09-24 Заклад дошкільної освіти( ясла-садок) №1 "Дзвіночок" Сарненської міської ради [EDR 37261350] (AC12464C55894BFDA94B768743EDA7CA); 2025-01-23 Горностайпільський геріатричний пансіонат для осіб похилого віку та осіб з інвалідністю [EDR 24886770] (533DD1B4A75C4A24812BF1424337C573).
Tenders with no signal (misses): [prozorro:UA-2026-11-28-000005-a](https://prozorro.gov.ua/tender/UA-2026-11-28-000005-a) 2026-11-28; [prozorro:UA-2026-11-28-000010-a](https://prozorro.gov.ua/tender/UA-2026-11-28-000010-a) 2026-11-28; [prozorro:UA-2026-11-28-000037-a](https://prozorro.gov.ua/tender/UA-2026-11-28-000037-a) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-28; plus lab/corpus_extra/w4pe-ua-prozorro-tenders.jsonl (716174 tenders). Thresholds: lab/bench.py, top of file.

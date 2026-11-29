# PROVEN: Serbia: plan lines for medical and laboratory supplies (CPV 33, 38)

**Idea.** A medical or lab line in the plan announces the tender.
**Rule.** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type and CPV 33/38, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Portal javnih nabavki (Serbia), published procurement plans (planovi javnih nabavki), public grids

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 6022 in the file, 5738 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 59%: 3396 of 5738 (95% interval 58% to 60%) |
| Baseline 1: same organisations, random days away from the signal's own window | 86% (organisation level; after the signal: 94%; n=852) |
| Baseline 2: matched organisations without the signal | 13% (17 control organisations) |
| Same organisations, same length of time just before the signal | 86% |
| Lift over random days | 1.09 (95% interval 1.05 to 1.12) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 7.11 (95% interval 6.64 to 7.61) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 2 of 3586 codes ever seen in a notice |
| Lead time (signal to tender) | median 42.0 days; middle half 11.0 to 122.0; 58% at least 30 days ahead (n=3396) |
| Real tenders in scope | 11516; caught 5727 (50%); missed 5789 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 6022 | 50% (2999) | 36% (4153 of 11516) | 1.10 |
| balanced | 365 | 5738 | 59% (3396) | 50% (5727 of 11516) | 1.09 |
| wide | 540 | 4661 | 57% (2634) | 50% (5740 of 11516) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 5738 scoreable signals (need 30)
- PASS **hit rate**: 59%, 95% interval 58% to 60% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 2 of 3582 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.09 (95% interval 1.05 to 1.12) over a baseline of 86%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 42.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-03-28: before 54% (2177 of 4025), after 71% (1219 of 1713)

## Leakage
- Signals with any linked tender: 3582. Tender on or before the signal (and none after): 2. Same procedure as the signal: 0. Share not ahead: 0.1%.
- Hits inside 7 days: 544 (16%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 3586; already in a notice on or before the signal date: 2; only ever in awards, direct awards or prior notices (no call): 4.

## Out of time
- cut 2025-03-28: before 54% (2177 of 4025), after 71% (1219 of 1713). Holds.

## Organisations
- 705 organisations in the signals, 701 found as buyers in the corpus (693 exact name, 2 by name inside name, 3 by key words, 3 by national id); 4 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-21: ИНСТИТУТ ЗА НУКЛЕАРНЕ НАУКЕ ВИНЧА - ИНСТИТУТ ОД НАЦИОНАЛНОГ ЗНАЧАЈА ЗА РЕПУБЛИКУ СРБИЈУ-УНИВЕРЗИТЕТ У БЕОГРАДУ, ГРОЦКА, ПИБ: 101877940, ЛАБОРАТОРИЈСКИ ПОТРОШНИ МАТЕРИЈАЛ - ИНН (stavka 0069; Отворени поступак; planned quarter 2 of 2025) (RSPLAN-257326). [source](https://jnportal.ujn.gov.rs/plan-eo/18654)  
  **Predicted** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type and CPV 33/38, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 365 days. Window closes 2026-01-21.  
  **Happened** 2025-01-25, 4 days later: ИНСТИТУТ ЗА НУКЛЕАРНЕ НАУКЕ ВИНЧА - ИНСТИТУТ ОД НАЦИОНАЛНОГ ЗНАЧАЈА ЗА РЕПУБЛИКУ СРБИЈУ-УНИВЕРЗИТЕТ У БЕОГРАДУ, ГРОЦКА, ПИБ: 101877940, ЛАБОРАТОРИЈСКИ ПОТРОШНИ МАТЕРИЈАЛ ЛАБ 030 за пројекат "ГРЕЕН СИЛВЕР". [rsjn:277719](https://jnportal.ujn.gov.rs/tender-eo/277719)
- **Saw** 2025-02-20: ЗДРАВСТВЕНИ ЦЕНТАР ВАЉЕВО, ВАЉЕВО, ПИБ: 113738145, Медицински материјал за лапараскопске операције (stavka 0064; Отворени поступак; planned quarter 3 of 2025) (RSPLAN-274091). [source](https://jnportal.ujn.gov.rs/plan-eo/19901)  
  **Predicted** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type and CPV 33/38, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 365 days. Window closes 2026-02-20.  
  **Happened** 2025-10-25, 247 days later: ЗДРАВСТВЕНИ ЦЕНТАР ВАЉЕВО, ВАЉЕВО, ПИБ: 113738145, Медицински материјал за лапараскопске операције. [rsjn:329057](https://jnportal.ujn.gov.rs/tender-eo/329057)
- **Saw** 2025-03-25: ДОМ ЗДРАВЉА " ДР ЈАНОШ ХАЏИ" БАЧКА ТОПОЛА, БАЧКА ТОПОЛА, ПИБ: 101443979, Стоматолошки материјал (stavka 0019; Отворени поступак; planned quarter 2 of 2025) (RSPLAN-282586). [source](https://jnportal.ujn.gov.rs/plan-eo/19153)  
  **Predicted** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type and CPV 33/38, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 365 days. Window closes 2026-03-25.  
  **Happened** 2025-07-25, 122 days later: ДОМ ЗДРАВЉА " ДР ЈАНОШ ХАЏИ" БАЧКА ТОПОЛА, БАЧКА ТОПОЛА, ПИБ: 101443979, Стоматолошки материјал. [rsjn:312422](https://jnportal.ujn.gov.rs/tender-eo/312422)
- **Saw** 2025-03-28: Завод за јавно здравље Краљево, КРАЉЕВО, ПИБ: 100240226, Тестови за идентификацију и испитивање осетљивости бактерија - панели и пратећи реагенси за аутоматизовани систем "Пхоениx 50" (stavka 0003; Отворени поступак; planned quarter 2 of 2025) (RSPLAN-282908). [source](https://jnportal.ujn.gov.rs/plan-eo/20657)  
  **Predicted** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type and CPV 33/38, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 365 days. Window closes 2026-03-28.  
  **Happened** 2025-05-09, 42 days later: Завод за јавно здравље Краљево, КРАЉЕВО, ПИБ: 100240226, Тестови за идентификацију и испитивање осетљивости бактерија - панели и пратећи реагенси за аутоматизовани систем "Пхоениx 50". [rsjn:297480](https://jnportal.ujn.gov.rs/tender-eo/297480)
- **Saw** 2025-10-31: УНИВЕРЗИТЕТСКИ КЛИНИЧКИ ЦЕНТАР СРБИЈЕ, БЕОГРАД, ПИБ: 100118429, Лекови ван листе лекова  (stavka 0688; Отворени поступак; planned quarter 4 of 2025) (RSPLAN-294306). [source](https://jnportal.ujn.gov.rs/plan-eo/17734)  
  **Predicted** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type and CPV 33/38, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 365 days. Window closes 2026-10-31.  
  **Happened** 2025-11-11, 11 days later: УНИВЕРЗИТЕТСКИ КЛИНИЧКИ ЦЕНТАР СРБИЈЕ, БЕОГРАД, ПИБ: 100118429, Лекови ван листе лекова . [rsjn:332176](https://jnportal.ujn.gov.rs/tender-eo/332176)

Signals with no tender (false alarms): 2024-11-28 ЗАВОД ЗА СУДСКУ МЕДИЦИНУ НИШ, НИШ, ПИБ: 100666181 (RSPLAN-239838); 2025-02-04 ОПШТА БОЛНИЦА "СВЕТИ ЛУКА", СМЕДЕРЕВО, ПИБ: 107163198 (RSPLAN-267673); 2025-02-22 ДОМ ЗДРАВЉА СУБОТИЦА, СУБОТИЦА, ПИБ: 105303985 (RSPLAN-275614).
Tenders with no signal (misses): [rsjn:406117](https://jnportal.ujn.gov.rs/tender-eo/406117) 2026-11-28; [rsjn:407270](https://jnportal.ujn.gov.rs/tender-eo/407270) 2026-11-28; [rsjn:407407](https://jnportal.ujn.gov.rs/tender-eo/407407) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2024-06-01 to 2026-11-28; plus lab/corpus_extra/w4pe-rs-portal-tenders.jsonl (117748 tenders). Thresholds: lab/bench.py, top of file.

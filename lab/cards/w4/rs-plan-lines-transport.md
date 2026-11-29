# PROVEN: Serbia: plan lines for transport (CPV 34, 60)

**Idea.** A plan line in this sector announces the tender.
**Rule.** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type and CPV 34/60, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Portal javnih nabavki (Serbia), published procurement plans (planovi javnih nabavki), public grids

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 3252 in the file, 3164 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 69%: 2189 of 3164 (95% interval 68% to 71%) |
| Baseline 1: same organisations, random days away from the signal's own window | 61% (organisation level; after the signal: 91%; n=600) |
| Baseline 2: matched organisations without the signal | 7.5% (27 control organisations) |
| Same organisations, same length of time just before the signal | 62% |
| Lift over random days | 1.49 (95% interval 1.39 to 1.59) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 11.61 (95% interval 10.26 to 13.14) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 1 of 2248 codes ever seen in a notice |
| Lead time (signal to tender) | median 60.0 days; middle half 14.0 to 158.0; 63% at least 30 days ahead (n=2189) |
| Real tenders in scope | 5281; caught 2779 (53%); missed 2502 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 3252 | 55% (1784) | 39% (2048 of 5281) | 1.41 |
| balanced | 365 | 3164 | 69% (2189) | 53% (2779 of 5281) | 1.49 |
| wide | 540 | 2419 | 69% (1674) | 53% (2784 of 5281) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3164 scoreable signals (need 30)
- PASS **hit rate**: 69%, 95% interval 68% to 71% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 1 of 2248 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.49 (95% interval 1.39 to 1.59) over a baseline of 61%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 60.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-04-10: before 69% (1532 of 2227), after 70% (657 of 937)

## Leakage
- Signals with any linked tender: 2248. Tender on or before the signal (and none after): 1. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 376 (17%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 2248; already in a notice on or before the signal date: 1; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-04-10: before 69% (1532 of 2227), after 70% (657 of 937). Holds.

## Organisations
- 1107 organisations in the signals, 1095 found as buyers in the corpus (1078 exact name, 2 by name inside name, 8 by key words, 7 by national id); 12 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-12-28: ЈП Стандард Јагодина, Јагодина, ПИБ: 101322413, Гуме (stavka 0013; Отворени поступак; planned quarter 2 of 2025) (RSPLAN-242858). [source](https://jnportal.ujn.gov.rs/plan-eo/17598)  
  **Predicted** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type and CPV 34/60, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 365 days. Window closes 2025-12-28.  
  **Happened** 2025-09-27, 273 days later: ЈП Стандард Јагодина, Јагодина, ПИБ: 101322413, Гуме. [rsjn:323461](https://jnportal.ujn.gov.rs/tender-eo/323461)
- **Saw** 2025-01-14: ЈАВНО ПРЕДУЗЕЋЕ ЗА ИЗГРАДЊУ ОПШТИНЕ ГОРЊИ МИЛАНОВАЦ, ГОРЊИ МИЛАНОВАЦ, ПИБ: 101152844, Набавка материјала - јавна расвета (stavka 0009; Отворени поступак; planned quarter 2 of 2025) (RSPLAN-253775). [source](https://jnportal.ujn.gov.rs/plan-eo/18142)  
  **Predicted** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type and CPV 34/60, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 365 days. Window closes 2026-01-14.  
  **Happened** 2025-06-21, 158 days later: ЈАВНО ПРЕДУЗЕЋЕ ЗА ИЗГРАДЊУ ОПШТИНЕ ГОРЊИ МИЛАНОВАЦ, ГОРЊИ МИЛАНОВАЦ, ПИБ: 101152844, Набавка материјала - јавна расвета. [rsjn:305898](https://jnportal.ujn.gov.rs/tender-eo/305898)
- **Saw** 2025-06-17: УНИВЕРЗИТЕТ У НОВОМ САДУ - ТЕХНОЛОШКИ ФАКУЛТЕТ, НОВИ САД, ПИБ: 100721916, Набавка резервног дела за лабораторијски уређај са услугом уградње ЈВ (stavka 0052; Отворени поступак; planned quarter 3 of 2025) (RSPLAN-287882). [source](https://jnportal.ujn.gov.rs/plan-eo/17546)  
  **Predicted** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type and CPV 34/60, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 365 days. Window closes 2026-06-17.  
  **Happened** 2025-06-20, 3 days later: УНИВЕРЗИТЕТ У НОВОМ САДУ - ТЕХНОЛОШКИ ФАКУЛТЕТ, НОВИ САД, ПИБ: 100721916, Набавка резервног дела за лабораторијски уређај са услугом уградње ЈВ. [rsjn:306026](https://jnportal.ujn.gov.rs/tender-eo/306026)
- **Saw** 2025-07-18: Министарство одбране Републике Србије, Београд, ПИБ: 102116082, Транспортна средства за превоз лица и терета за потребе ВТИ (stavka 0390; Отворени поступак; planned quarter 3 of 2025) (RSPLAN-289590). [source](https://jnportal.ujn.gov.rs/plan-eo/17421)  
  **Predicted** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type and CPV 34/60, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 365 days. Window closes 2026-07-18.  
  **Happened** 2025-09-16, 60 days later: Министарство одбране Републике Србије, Београд, ПИБ: 102116082, Транспортна средства за превоз лица и терета за потребе ВТИ. [rsjn:321043](https://jnportal.ujn.gov.rs/tender-eo/321043)
- **Saw** 2025-08-27: Општинска управа општине Бела Паланка, Бела Паланка, ПИБ: 100822027, Набавка надградње специјализованог возила за чишћење , усисавање и пробијање канализационе мреже у Белој Паланци (stavka 0015; Отворени поступак; planned quarter 3 of 2025) (RSPLAN-291137). [source](https://jnportal.ujn.gov.rs/plan-eo/19371)  
  **Predicted** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type and CPV 34/60, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 365 days. Window closes 2026-08-27.  
  **Happened** 2025-09-10, 14 days later: Општинска управа општине Бела Паланка, Бела Паланка, ПИБ: 100822027, Набавка надградње специјализованог возила за чишћење , усисавање и пробијање канализационе мреже у Белој Паланци. [rsjn:319086](https://jnportal.ujn.gov.rs/tender-eo/319086)

Signals with no tender (false alarms): 2024-11-26 ТЕХНИЧКА ШКОЛА ГСП, БЕОГРАД, ПИБ: 100157484 (RSPLAN-239715); 2025-01-14 ЈКП ГРАДСКА ЧИСТОЋА НОВИ ПАЗАР, Нови Пазар, ПИБ: 101784267 (RSPLAN-254007); 2025-03-29 ЈАВНО КОМУНАЛНО ПРЕДУЗЕЋЕ "БЕОГРАД-ПУТ", БЕОГРАД, ПИБ: 102209952 (RSPLAN-269924).
Tenders with no signal (misses): [rsjn:405957](https://jnportal.ujn.gov.rs/tender-eo/405957) 2026-11-28; [rsjn:406501](https://jnportal.ujn.gov.rs/tender-eo/406501) 2026-11-28; [rsjn:407312](https://jnportal.ujn.gov.rs/tender-eo/407312) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2024-06-01 to 2026-11-28; plus lab/corpus_extra/w4pe-rs-portal-tenders.jsonl (117748 tenders). Thresholds: lab/bench.py, top of file.

# PROVEN: Serbia: procurement plan lines with a public procedure (Portal javnih nabavki), whole country

**Idea.** The buyer must publish what it will buy; each plan line is a tender announced in advance, and the portal links the tender to the line.
**Rule.** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Portal javnih nabavki (Serbia), published procurement plans (planovi javnih nabavki), public grids

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 53066 in the file, 51519 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 69%: 35346 of 51519 (95% interval 68% to 69%) |
| Baseline 1: same organisations, random days away from the signal's own window | 71% (organisation level; after the signal: 92%; n=3385) |
| Baseline 2: matched organisations without the signal | 8.1% (41 control organisations) |
| Same organisations, same length of time just before the signal | 68% |
| Lift over random days | 1.30 (95% interval 1.27 to 1.33) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 10.71 (95% interval 10.39 to 11.03) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 25 of 36386 codes ever seen in a notice |
| Lead time (signal to tender) | median 67.0 days; middle half 18.0 to 172.0; 67% at least 30 days ahead (n=35346) |
| Real tenders in scope | 111172; caught 44875 (40%); missed 66297 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 53065 | 53% (27928) | 29% (32370 of 111172) | 1.30 |
| balanced | 365 | 51519 | 69% (35346) | 40% (44875 of 111172) | 1.30 |
| wide | 540 | 40621 | 68% (27798) | 40% (44934 of 111172) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 51519 scoreable signals (need 30)
- PASS **hit rate**: 69%, 95% interval 68% to 69% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 23 of 36332 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.30 (95% interval 1.27 to 1.33) over a baseline of 71%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 67.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-04-01: before 68% (24516 of 36081), after 70% (10830 of 15438)

## Leakage
- Signals with any linked tender: 36332. Tender on or before the signal (and none after): 21. Same procedure as the signal: 0. Share not ahead: 0.1%.
- Hits inside 7 days: 4873 (14%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 36386; already in a notice on or before the signal date: 25; only ever in awards, direct awards or prior notices (no call): 54.

## Out of time
- cut 2025-04-01: before 68% (24516 of 36081), after 70% (10830 of 15438). Holds.

## Organisations
- 3913 organisations in the signals, 3734 found as buyers in the corpus (3677 exact name, 10 by name inside name, 37 by key words, 10 by national id); 179 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-15: ОСНОВНА ШКОЛА "ТАНАСКО РАЈИЋ", ЧАЧАК, ПИБ: 101886055, Екскурзија и настава у природи (stavka 0004; Отворени поступак; planned quarter 3 of 2025) (RSPLAN-254329). [source](https://jnportal.ujn.gov.rs/plan-eo/18182)  
  **Predicted** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 365 days. Window closes 2026-01-15.  
  **Happened** 2025-10-18, 276 days later: ОСНОВНА ШКОЛА "ТАНАСКО РАЈИЋ", ЧАЧАК, ПИБ: 101886055, Екскурзија и настава у природи. [rsjn:327394](https://jnportal.ujn.gov.rs/tender-eo/327394)
- **Saw** 2025-02-08: Градска управа за заједничке послове и информационо комуникационе технологије, Ниш, ПИБ: 100232752, Набавка материјала за саобраћај, бензин и дизел (stavka 0005; Отворени поступак; planned quarter 2 of 2025) (RSPLAN-270186). [source](https://jnportal.ujn.gov.rs/plan-eo/19801)  
  **Predicted** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 365 days. Window closes 2026-02-08.  
  **Happened** 2025-07-30, 172 days later: Градска управа за заједничке послове и информационо комуникационе технологије, Ниш, ПИБ: 100232752, Набавка материјала за саобраћај, бензин и дизел. [rsjn:312395](https://jnportal.ujn.gov.rs/tender-eo/312395)
- **Saw** 2025-03-28: НАЦИОНАЛНА АКАДЕМИЈА ЗА ЈАВНУ УПРАВУ, БЕОГРАД-НОВИ БЕОГРАД, ПИБ: 110464012, Информационо комуникациона опрема за рачунарске учионице (stavka 0012; Отворени поступак; planned quarter 2 of 2025) (RSPLAN-260751). [source](https://jnportal.ujn.gov.rs/plan-eo/17505)  
  **Predicted** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 365 days. Window closes 2026-03-28.  
  **Happened** 2025-06-03, 67 days later: НАЦИОНАЛНА АКАДЕМИЈА ЗА ЈАВНУ УПРАВУ, БЕОГРАД-НОВИ БЕОГРАД, ПИБ: 110464012, Информационо комуникациона опрема за рачунарске учионице. [rsjn:302592](https://jnportal.ujn.gov.rs/tender-eo/302592)
- **Saw** 2025-06-03: САВЕЗ ЗА ШКОЛСКИ СПОРТ СРБИЈЕ, БЕОГРАД - НОВИ БЕОГРАД, ПИБ: 100209283, Спортска роба и опрема  (stavka 0011; Отворени поступак; planned quarter 2 of 2025) (RSPLAN-287334). [source](https://jnportal.ujn.gov.rs/plan-eo/19653)  
  **Predicted** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 365 days. Window closes 2026-06-03.  
  **Happened** 2025-06-07, 4 days later: САВЕЗ ЗА ШКОЛСКИ СПОРТ СРБИЈЕ, БЕОГРАД - НОВИ БЕОГРАД, ПИБ: 100209283, Спортска роба и опрема . [rsjn:303745](https://jnportal.ujn.gov.rs/tender-eo/303745)
- **Saw** 2025-09-12: општина Мали Иђош, Мали Иђош, ПИБ: 101434697, Набавка електричне енергије за јавну расвету (stavka 0002; Отворени поступак; planned quarter 3 of 2025) (RSPLAN-253342). [source](https://jnportal.ujn.gov.rs/plan-eo/18177)  
  **Predicted** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 365 days. Window closes 2026-09-12.  
  **Happened** 2025-09-30, 18 days later: општина Мали Иђош, Мали Иђош, ПИБ: 101434697, Набавка електричне енергије за јавну расвету. [rsjn:323660](https://jnportal.ujn.gov.rs/tender-eo/323660)

Signals with no tender (false alarms): 2024-08-08 ОСНОВНА ШКОЛА "ДРУГИ ШУМАДИЈСКИ ОДРЕД", МАРКОВАЦ, ПИБ: 101179873 (RSPLAN-214666); 2025-01-21 Општинска управа општине Врбас, Врбас, ПИБ: 100636230 (RSPLAN-257491); 2025-02-21 ВИШИ СУД У СРЕМСКОЈ МИТРОВИЦИ, СРЕМСКА МИТРОВИЦА, ПИБ: 106400468 (RSPLAN-275000).
Tenders with no signal (misses): [rsjn:400694](https://jnportal.ujn.gov.rs/tender-eo/400694) 2026-11-28; [rsjn:404782](https://jnportal.ujn.gov.rs/tender-eo/404782) 2026-11-28; [rsjn:404826](https://jnportal.ujn.gov.rs/tender-eo/404826) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2024-06-01 to 2026-11-28; plus lab/corpus_extra/w4pe-rs-portal-tenders.jsonl (117748 tenders). Thresholds: lab/bench.py, top of file.

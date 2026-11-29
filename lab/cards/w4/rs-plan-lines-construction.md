# PROVEN: Serbia: plan lines for construction works (CPV 45)

**Idea.** A works line in the plan announces the works tender.
**Rule.** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type and CPV 45, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Portal javnih nabavki (Serbia), published procurement plans (planovi javnih nabavki), public grids

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 5353 in the file, 5157 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 61%: 3170 of 5157 (95% interval 60% to 63%) |
| Baseline 1: same organisations, random days away from the signal's own window | 69% (organisation level; after the signal: 92%; n=1508) |
| Baseline 2: matched organisations without the signal | 32% (30 control organisations) |
| Same organisations, same length of time just before the signal | 69% |
| Lift over random days | 1.34 (95% interval 1.29 to 1.39) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 2.66 (95% interval 2.55 to 2.77) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 5 of 3264 codes ever seen in a notice |
| Lead time (signal to tender) | median 38.0 days; middle half 10.0 to 108.0; 56% at least 30 days ahead (n=3170) |
| Real tenders in scope | 6829; caught 3573 (52%); missed 3256 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 5353 | 53% (2844) | 44% (3034 of 6829) | 1.31 |
| balanced | 365 | 5157 | 61% (3170) | 52% (3573 of 6829) | 1.34 |
| wide | 540 | 3255 | 58% (1889) | 52% (3574 of 6829) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 5157 scoreable signals (need 30)
- PASS **hit rate**: 61%, 95% interval 60% to 63% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 4 of 3261 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.34 (95% interval 1.29 to 1.39) over a baseline of 69%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 38.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-07-09: before 59% (2144 of 3612), after 66% (1026 of 1545)

## Leakage
- Signals with any linked tender: 3261. Tender on or before the signal (and none after): 3. Same procedure as the signal: 0. Share not ahead: 0.1%.
- Hits inside 7 days: 575 (18%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 3264; already in a notice on or before the signal date: 5; only ever in awards, direct awards or prior notices (no call): 3.

## Out of time
- cut 2025-07-09: before 59% (2144 of 3612), after 66% (1026 of 1545). Holds.

## Organisations
- 1061 organisations in the signals, 1051 found as buyers in the corpus (1036 exact name, 0 by name inside name, 6 by key words, 9 by national id); 10 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-02-04: Град Ужице - Градска управа за инфраструктуру и развој, Ужице, ПИБ: 101503055, Ужички програм локалног партнерства (stavka 0062; Отворени поступак; planned quarter 1 of 2025) (RSPLAN-266451). [source](https://jnportal.ujn.gov.rs/plan-eo/19344)  
  **Predicted** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type and CPV 45, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 365 days. Window closes 2026-02-04.  
  **Happened** 2025-03-14, 38 days later: Град Ужице - Градска управа за инфраструктуру и развој, Ужице, ПИБ: 101503055, Ужички програм локалног партнерства. [rsjn:286244](https://jnportal.ujn.gov.rs/tender-eo/286244)
- **Saw** 2025-02-04: Град Ужице - Градска управа за инфраструктуру и развој, Ужице, ПИБ: 101503055, Изградња путне инфраструктуре у МЗ Луново Село (stavka 0032; Отворени поступак; planned quarter 2 of 2025) (RSPLAN-266421). [source](https://jnportal.ujn.gov.rs/plan-eo/19344)  
  **Predicted** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type and CPV 45, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 365 days. Window closes 2026-02-04.  
  **Happened** 2025-05-23, 108 days later: Град Ужице - Градска управа за инфраструктуру и развој, Ужице, ПИБ: 101503055, Изградња путне инфраструктуре у МЗ Луново Село. [rsjn:300464](https://jnportal.ujn.gov.rs/tender-eo/300464)
- **Saw** 2025-02-19: СРЕДЊА ПОЉОПРИВРЕДНА ШКОЛА СА ДОМОМ УЧЕНИКА - ШАБАЦ, ШАБАЦ, ПИБ: 100084274, Изградња спортске сале (5. фаза) (stavka 0010; Отворени поступак; planned quarter 2 of 2025) (RSPLAN-273654). [source](https://jnportal.ujn.gov.rs/plan-eo/18145)  
  **Predicted** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type and CPV 45, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 365 days. Window closes 2026-02-19.  
  **Happened** 2025-03-01, 10 days later: СРЕДЊА ПОЉОПРИВРЕДНА ШКОЛА СА ДОМОМ УЧЕНИКА - ШАБАЦ, ШАБАЦ, ПИБ: 100084274, Изградња спортске сале (5. фаза). [rsjn:281860](https://jnportal.ujn.gov.rs/tender-eo/281860)
- **Saw** 2025-05-29: Друштво са ограниченом одговорношћу "Путеви Србије" Београд, БЕОГРАД, ПИБ: 104260456, Изградња управног објекта Национални ИТС Центар (stavka 0241; Отворени поступак; planned quarter 3 of 2025) (RSPLAN-287172). [source](https://jnportal.ujn.gov.rs/plan-eo/20983)  
  **Predicted** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type and CPV 45, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 365 days. Window closes 2026-05-29.  
  **Happened** 2025-12-31, 216 days later: Друштво са ограниченом одговорношћу "Путеви Србије" Београд, БЕОГРАД, ПИБ: 104260456, Изградња управног објекта Национални ИТС Центар. [rsjn:345013](https://jnportal.ujn.gov.rs/tender-eo/345013)
- **Saw** 2025-06-03: Управа Градске општине Костолац, Костолац, ПИБ: 106522087, Демонтажа и монтажа косих вентила  у Петки (stavka 0010; Отворени поступак; planned quarter 2 of 2025) (RSPLAN-287350). [source](https://jnportal.ujn.gov.rs/plan-eo/18985)  
  **Predicted** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type and CPV 45, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 365 days. Window closes 2026-06-03.  
  **Happened** 2025-06-06, 3 days later: Управа Градске општине Костолац, Костолац, ПИБ: 106522087, Демонтажа и монтажа косих вентила  у Петки. [rsjn:303448](https://jnportal.ujn.gov.rs/tender-eo/303448)

Signals with no tender (false alarms): 2025-02-12 ОСНОВНА ШКОЛА "ДРУГИ ШУМАДИЈСКИ ОДРЕД", МАРКОВАЦ, ПИБ: 101179873 (RSPLAN-214667); 2025-06-25 Јавно комунално предузеће "Букуља", Аранђеловац, ПИБ: 100900371 (RSPLAN-260255); 2025-03-05 "Специјална лука" д.о.о. Панчево, Панчево, ПИБ: 109088981 (RSPLAN-278200).
Tenders with no signal (misses): [rsjn:400694](https://jnportal.ujn.gov.rs/tender-eo/400694) 2026-11-28; [rsjn:406816](https://jnportal.ujn.gov.rs/tender-eo/406816) 2026-11-28; [rsjn:406939](https://jnportal.ujn.gov.rs/tender-eo/406939) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2024-06-01 to 2026-11-28; plus lab/corpus_extra/w4pe-rs-portal-tenders.jsonl (117748 tenders). Thresholds: lab/bench.py, top of file.

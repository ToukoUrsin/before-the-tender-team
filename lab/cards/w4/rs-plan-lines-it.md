# PROVEN: Serbia: plan lines for IT (CPV 48, 72, 30)

**Idea.** A plan line in this sector announces the tender.
**Rule.** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type and CPV 48/72/30, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Portal javnih nabavki (Serbia), published procurement plans (planovi javnih nabavki), public grids

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 4730 in the file, 4612 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 66%: 3052 of 4612 (95% interval 65% to 68%) |
| Baseline 1: same organisations, random days away from the signal's own window | 73% (organisation level; after the signal: 91%; n=708) |
| Baseline 2: matched organisations without the signal | 11% (22 control organisations) |
| Same organisations, same length of time just before the signal | 71% |
| Lift over random days | 1.25 (95% interval 1.19 to 1.32) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 7.89 (95% interval 7.24 to 8.58) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 3157 codes ever seen in a notice |
| Lead time (signal to tender) | median 94.0 days; middle half 34.0 to 197.0; 77% at least 30 days ahead (n=3052) |
| Real tenders in scope | 7166; caught 3630 (51%); missed 3536 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 4730 | 48% (2255) | 35% (2494 of 7166) | 1.21 |
| balanced | 365 | 4612 | 66% (3052) | 51% (3630 of 7166) | 1.25 |
| wide | 540 | 3783 | 66% (2491) | 51% (3635 of 7166) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 4612 scoreable signals (need 30)
- PASS **hit rate**: 66%, 95% interval 65% to 68% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 3136 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.25 (95% interval 1.19 to 1.32) over a baseline of 73%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 94.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-03-25: before 66% (2146 of 3260), after 67% (906 of 1352)

## Leakage
- Signals with any linked tender: 3136. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 231 (7.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 3157; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 21.

## Out of time
- cut 2025-03-25: before 66% (2146 of 3260), after 67% (906 of 1352). Holds.

## Organisations
- 1069 organisations in the signals, 990 found as buyers in the corpus (960 exact name, 7 by name inside name, 15 by key words, 8 by national id); 79 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-12-31: УНИВЕРЗИТЕТ У НОВОМ САДУ - ПОЉОПРИВРЕДНИ ФАКУЛТЕТ, НОВИ САД, ПИБ: 100239025, Рачунарска опрема 1 (stavka 0056; Отворени поступак; planned quarter 1 of 2025) (RSPLAN-244660). [source](https://jnportal.ujn.gov.rs/plan-eo/13479)  
  **Predicted** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type and CPV 48/72/30, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 365 days. Window closes 2025-12-31.  
  **Happened** 2025-01-10, 10 days later: УНИВЕРЗИТЕТ У НОВОМ САДУ - ПОЉОПРИВРЕДНИ ФАКУЛТЕТ, НОВИ САД, ПИБ: 100239025, Рачунарска опрема 1. [rsjn:276243](https://jnportal.ujn.gov.rs/tender-eo/276243)
- **Saw** 2025-01-28: ДИРЕКТОРАТ ЦИВИЛНОГ ВАЗДУХОПЛОВСТВА РЕПУБЛИКЕ СРБИЈЕ, БЕОГРАД-СТАРИ ГРАД, ПИБ: 103191841, Надоградња уписника ваздухопловног особља (stavka 0037; Отворени поступак; planned quarter 1 of 2025) (RSPLAN-260707). [source](https://jnportal.ujn.gov.rs/plan-eo/19017)  
  **Predicted** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type and CPV 48/72/30, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 365 days. Window closes 2026-01-28.  
  **Happened** 2025-11-07, 283 days later: ДИРЕКТОРАТ ЦИВИЛНОГ ВАЗДУХОПЛОВСТВА РЕПУБЛИКЕ СРБИЈЕ, БЕОГРАД-СТАРИ ГРАД, ПИБ: 103191841, Надоградња уписника ваздухопловног особља. [rsjn:331224](https://jnportal.ujn.gov.rs/tender-eo/331224)
- **Saw** 2025-02-06: Министарство одбране Републике Србије, Београд, ПИБ: 102116082, Рачунарска и мрежна опрема за потребе УО (stavka 0286; Отворени поступак; planned quarter 1 of 2025) (RSPLAN-268462). [source](https://jnportal.ujn.gov.rs/plan-eo/17421)  
  **Predicted** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type and CPV 48/72/30, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 365 days. Window closes 2026-02-06.  
  **Happened** 2025-08-22, 197 days later: Министарство одбране Републике Србије, Београд, ПИБ: 102116082, Рачунарска и мрежна опрема за потребе УО. [rsjn:316994](https://jnportal.ujn.gov.rs/tender-eo/316994)
- **Saw** 2025-03-05: ТРАНСНАФТА АД Панчево, Панчево, ПИБ: 104061151, Софтверско решење за филтрирање маил саобраћаја (stavka 0011; Отворени поступак; planned quarter 2 of 2025) (RSPLAN-278218). [source](https://jnportal.ujn.gov.rs/plan-eo/20384)  
  **Predicted** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type and CPV 48/72/30, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 365 days. Window closes 2026-03-05.  
  **Happened** 2025-04-08, 34 days later: ТРАНСНАФТА АД Панчево, Панчево, ПИБ: 104061151, Софтверско решење за филтрирање маил саобраћаја. [rsjn:291799](https://jnportal.ujn.gov.rs/tender-eo/291799)
- **Saw** 2025-03-25: ЈАВНО КОМУНАЛНО ПРЕДУЗЕЋЕ ГРАДСКО САОБРАЋАЈНО ПРЕДУЗЕЋЕ БЕОГРАД, БЕОГРАД, БЕОГРАД, ПИБ: 100049398, Изнајмљивање оптичког интернета (stavka 0225; Отворени поступак; planned quarter 1 of 2025) (RSPLAN-247058). [source](https://jnportal.ujn.gov.rs/plan-eo/17694)  
  **Predicted** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type and CPV 48/72/30, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 365 days. Window closes 2026-03-25.  
  **Happened** 2025-06-27, 94 days later: ЈАВНО КОМУНАЛНО ПРЕДУЗЕЋЕ ГРАДСКО САОБРАЋАЈНО ПРЕДУЗЕЋЕ БЕОГРАД, БЕОГРАД, БЕОГРАД, ПИБ: 100049398, ИЗНАЈМЉИВАЊЕ ОПТИЧКОГ ИНТЕРНЕТА, број ВНУ-104/25. [rsjn:307055](https://jnportal.ujn.gov.rs/tender-eo/307055)

Signals with no tender (false alarms): 2024-12-05 ПРО ТЕНТ Д.О.О. ОБРЕНОВАЦ, Обреновац, ПИБ: 103205500 (RSPLAN-240327); 2025-07-19 УНИВЕРЗИТЕТ У НИШУ - МЕДИЦИНСКИ ФАКУЛТЕТ , НИШ, ПИБ: 100664516 (RSPLAN-259833); 2025-07-01 КЛИНИКА ЗА   ДЕНТАЛНУ  МЕДИЦИНУ  НИШ, НИШ, ПИБ: 100621196 (RSPLAN-276326).
Tenders with no signal (misses): [rsjn:405682](https://jnportal.ujn.gov.rs/tender-eo/405682) 2026-11-28; [rsjn:406523](https://jnportal.ujn.gov.rs/tender-eo/406523) 2026-11-28; [rsjn:406617](https://jnportal.ujn.gov.rs/tender-eo/406617) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2024-06-01 to 2026-11-28; plus lab/corpus_extra/w4pe-rs-portal-tenders.jsonl (117748 tenders). Thresholds: lab/bench.py, top of file.

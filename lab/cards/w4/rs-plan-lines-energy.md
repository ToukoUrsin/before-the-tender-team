# PROVEN: Serbia: plan lines for energy (CPV 09, 31, 65)

**Idea.** A plan line in this sector announces the tender.
**Rule.** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type and CPV 09/31/65, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Portal javnih nabavki (Serbia), published procurement plans (planovi javnih nabavki), public grids

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 5601 in the file, 5493 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 78%: 4259 of 5493 (95% interval 76% to 79%) |
| Baseline 1: same organisations, random days away from the signal's own window | 63% (organisation level; after the signal: 87%; n=550) |
| Baseline 2: matched organisations without the signal | 12% (20 control organisations) |
| Same organisations, same length of time just before the signal | 56% |
| Lift over random days | 1.37 (95% interval 1.28 to 1.47) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 7.07 (95% interval 6.57 to 7.60) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 3 of 4339 codes ever seen in a notice |
| Lead time (signal to tender) | median 58.0 days; middle half 12.0 to 163.0; 63% at least 30 days ahead (n=4259) |
| Real tenders in scope | 9306; caught 4600 (49%); missed 4706 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 5601 | 61% (3390) | 38% (3514 of 9306) | 1.56 |
| balanced | 365 | 5493 | 78% (4259) | 49% (4600 of 9306) | 1.37 |
| wide | 540 | 4778 | 78% (3745) | 49% (4604 of 9306) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 5493 scoreable signals (need 30)
- PASS **hit rate**: 78%, 95% interval 76% to 79% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 3 of 4339 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.37 (95% interval 1.28 to 1.47) over a baseline of 63%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 58.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-03-05: before 79% (3040 of 3869), after 75% (1219 of 1624)

## Leakage
- Signals with any linked tender: 4339. Tender on or before the signal (and none after): 3. Same procedure as the signal: 0. Share not ahead: 0.1%.
- Hits inside 7 days: 796 (19%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 4339; already in a notice on or before the signal date: 3; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-03-05: before 79% (3040 of 3869), after 75% (1219 of 1624). Holds.

## Organisations
- 2856 organisations in the signals, 2731 found as buyers in the corpus (2703 exact name, 5 by name inside name, 19 by key words, 4 by national id); 125 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-01: ОСНОВНА ШКОЛА "ЗМАЈ ЈОВА ЈОВАНОВИЋ", БЕОГРАД, ПИБ: 101739170, Електрична енергија (stavka 0001; Отворени поступак; planned quarter 1 of 2025) (RSPLAN-246185). [source](https://jnportal.ujn.gov.rs/plan-eo/17821)  
  **Predicted** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type and CPV 09/31/65, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 365 days. Window closes 2026-01-01.  
  **Happened** 2025-01-04, 3 days later: ОСНОВНА ШКОЛА "ЗМАЈ ЈОВА ЈОВАНОВИЋ", БЕОГРАД, ПИБ: 101739170, Електрична енергија. [rsjn:276057](https://jnportal.ujn.gov.rs/tender-eo/276057)
- **Saw** 2025-01-17: ЈАВНО КОМУНАЛНО ПРЕДУЗЕЋЕ "ПУТЕВИ" ОПШТИНЕ ПЕЋИНЦИ, ПЕЋИНЦИ, ПИБ: 110508598, Електрична енергија (stavka 0001; Отворени поступак; planned quarter 3 of 2025) (RSPLAN-255865). [source](https://jnportal.ujn.gov.rs/plan-eo/18306)  
  **Predicted** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type and CPV 09/31/65, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 365 days. Window closes 2026-01-17.  
  **Happened** 2025-09-26, 252 days later: ЈАВНО КОМУНАЛНО ПРЕДУЗЕЋЕ "ПУТЕВИ" ОПШТИНЕ ПЕЋИНЦИ, ПЕЋИНЦИ, ПИБ: 110508598, Електрична енергија. [rsjn:323216](https://jnportal.ujn.gov.rs/tender-eo/323216)
- **Saw** 2025-01-30: ЈАВНО КОМУНАЛНО ПРЕДУЗЕЋЕ "КОМУНАЛАЦ", ИНЂИЈА, ПИБ: 101613376, Гориво (stavka 0001; Отворени поступак; planned quarter 1 of 2025) (RSPLAN-262000). [source](https://jnportal.ujn.gov.rs/plan-eo/19243)  
  **Predicted** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type and CPV 09/31/65, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 365 days. Window closes 2026-01-30.  
  **Happened** 2025-03-29, 58 days later: ЈАВНО КОМУНАЛНО ПРЕДУЗЕЋЕ "КОМУНАЛАЦ", ИНЂИЈА, ПИБ: 101613376, Гориво. [rsjn:290018](https://jnportal.ujn.gov.rs/tender-eo/290018)
- **Saw** 2025-01-30: ОСНОВНА ШКОЛА "БОРИВОЈЕ Ж. МИЛОЈЕВИЋ", КРУПАЊ, ПИБ: 101394997, Угаљ (stavka 0003; Отворени поступак; planned quarter 2 of 2025) (RSPLAN-262581). [source](https://jnportal.ujn.gov.rs/plan-eo/19205)  
  **Predicted** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type and CPV 09/31/65, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 365 days. Window closes 2026-01-30.  
  **Happened** 2025-07-12, 163 days later: ОСНОВНА ШКОЛА "БОРИВОЈЕ Ж. МИЛОЈЕВИЋ", КРУПАЊ, ПИБ: 101394997, Угаљ. [rsjn:310068](https://jnportal.ujn.gov.rs/tender-eo/310068)
- **Saw** 2025-03-15: ОСНОВНА ШКОЛА "ДОСИТЕЈ ОБРАДОВИЋ"ВОЛУЈАЦ, МЕТЛИЋ, ПИБ: 100086102, угаљ (stavka 0001; Отворени поступак; planned quarter 1 of 2025) (RSPLAN-277108). [source](https://jnportal.ujn.gov.rs/plan-eo/20279)  
  **Predicted** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type and CPV 09/31/65, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 365 days. Window closes 2026-03-15.  
  **Happened** 2025-03-27, 12 days later: ОСНОВНА ШКОЛА "ДОСИТЕЈ ОБРАДОВИЋ"ВОЛУЈАЦ, МЕТЛИЋ, ПИБ: 100086102, угаљ. [rsjn:289225](https://jnportal.ujn.gov.rs/tender-eo/289225)

Signals with no tender (false alarms): 2024-11-26 ТЕХНИЧКА ШКОЛА ГСП, БЕОГРАД, ПИБ: 100157484 (RSPLAN-239711); 2025-01-18 ОСНОВНА ШКОЛА "СТАНИСЛАВ СРЕМЧЕВИЋ", КРАГУЈЕВАЦ, ПИБ: 100563616 (RSPLAN-256662); 2025-02-12 ОСНОВНА ШКОЛА "РИФАТ БУРЏЕВИЋ-ТРШО", НОВИ ПАЗАР, ПИБ: 102012682 (RSPLAN-271972).
Tenders with no signal (misses): [rsjn:405552](https://jnportal.ujn.gov.rs/tender-eo/405552) 2026-11-28; [rsjn:407302](https://jnportal.ujn.gov.rs/tender-eo/407302) 2026-11-28; [rsjn:407369](https://jnportal.ujn.gov.rs/tender-eo/407369) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2024-06-01 to 2026-11-28; plus lab/corpus_extra/w4pe-rs-portal-tenders.jsonl (117748 tenders). Thresholds: lab/bench.py, top of file.

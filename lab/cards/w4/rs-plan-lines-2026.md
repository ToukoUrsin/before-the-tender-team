# PROVEN: Serbia: procurement plan lines with a public procedure (Portal javnih nabavki), whole country, plan year 2026

**Idea.** The buyer must publish what it will buy; each plan line is a tender announced in advance, and the portal links the tender to the line.
**Rule.** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 180 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Portal javnih nabavki (Serbia), published procurement plans (planovi javnih nabavki), public grids

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 51704 in the file, 41307 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 49%: 20110 of 41307 (95% interval 48% to 49%) |
| Baseline 1: same organisations, random days away from the signal's own window | 58% (organisation level; after the signal: 73%; n=35916) |
| Baseline 2: matched organisations without the signal | 1.8% (48 control organisations) |
| Same organisations, same length of time just before the signal | 54% |
| Lift over random days | 1.27 (95% interval 1.25 to 1.28) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 40.09 (95% interval 37.33 to 43.06) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 22 of 31525 codes ever seen in a notice |
| Lead time (signal to tender) | median 54.0 days; middle half 19.0 to 106.0; 66% at least 30 days ahead (n=20110) |
| Real tenders in scope | 72810; caught 30246 (42%); missed 42564 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 46307 | 36% (16520) | 29% (21137 of 72810) | 1.40 |
| balanced | 180 | 41307 | 49% (20110) | 42% (30246 of 72810) | 1.27 |
| wide | 270 | 32024 | 58% (18620) | 50% (36697 of 72810) | 1.14 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 41307 scoreable signals (need 30)
- PASS **hit rate**: 49%, 95% interval 48% to 49% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 16 of 31476 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.27 (95% interval 1.25 to 1.28) over a baseline of 58%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 54.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-02-27: before 48% (14081 of 29300), after 50% (6029 of 12007)

## Leakage
- Signals with any linked tender: 31476. Tender on or before the signal (and none after): 12. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2483 (12%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 31525; already in a notice on or before the signal date: 22; only ever in awards, direct awards or prior notices (no call): 49.

## Out of time
- cut 2026-02-27: before 48% (14081 of 29300), after 50% (6029 of 12007). Holds.

## Organisations
- 3904 organisations in the signals, 3768 found as buyers in the corpus (3714 exact name, 10 by name inside name, 35 by key words, 9 by national id); 136 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-01-01: Привредно друштво за газдовање шумама "Србијашуме" д.о.о., НОВИ БЕОГРАД, ПИБ: 100002820, Електроматеријал за Генералну дирекцију 731 (stavka 0200; Отворени поступак; planned quarter 3 of 2026) (RSPLAN-306231). [source](https://jnportal.ujn.gov.rs/plan-eo/21757)  
  **Predicted** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 180 days. Window closes 2026-06-30.  
  **Happened** 2026-05-28, 147 days later: Привредно друштво за газдовање шумама "Србијашуме" д.о.о., НОВИ БЕОГРАД, ПИБ: 100002820, Електроматеријал за Генералну дирекцију ПД "Србијашуме" д.о.о.. [rsjn:371433](https://jnportal.ujn.gov.rs/tender-eo/371433)
- **Saw** 2026-01-16: ПРЕДШКОЛСКА УСТАНОВА "МИЛИЦА НОЖИЦА", ВАЉЕВО, ПИБ: 101499241, Услуге одржавања и поправке возила (остала возила) (stavka 0006; Отворени поступак; planned quarter 2 of 2026) (RSPLAN-315141). [source](https://jnportal.ujn.gov.rs/plan-eo/21654)  
  **Predicted** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 180 days. Window closes 2026-07-15.  
  **Happened** 2026-02-04, 19 days later: ПРЕДШКОЛСКА УСТАНОВА "МИЛИЦА НОЖИЦА", ВАЉЕВО, ПИБ: 101499241, Услуге одржавања и поправке возила (остала возила). [rsjn:349079](https://jnportal.ujn.gov.rs/tender-eo/349079)
- **Saw** 2026-01-22: ФОНД ЗА СОЦИЈАЛНО ОСИГУРАЊЕ ВОЈНИХ ОСИГУРАНИКА, БЕОГРАД, ПИБ: 106070529, Уређаји, инструменти и материјал за инфузију, трансфузију и Кесе за прикупљање крви, комплети и филтери и Медицински потрошни материјал за централизовану припрему цитотоксичне терапије  (stavka 0025; Отворени поступак; planned quarter 2 of 2026) (RSPLAN-318742). [source](https://jnportal.ujn.gov.rs/plan-eo/22909)  
  **Predicted** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 180 days. Window closes 2026-07-21.  
  **Happened** 2026-05-08, 106 days later: ФОНД ЗА СОЦИЈАЛНО ОСИГУРАЊЕ ВОЈНИХ ОСИГУРАНИКА, БЕОГРАД, ПИБ: 106070529, Уређаји, инструменти и материјал за инфузију, трансфузију и Кесе за прикупљање крви, комплети и филтери и Медицински потрошни материјал за централизовану припрему цитотоксичне терапије . [rsjn:368245](https://jnportal.ujn.gov.rs/tender-eo/368245)
- **Saw** 2026-02-07: ПОКРАЈИНСКИ СЕКРЕТАРИЈАТ ЗА ЗДРАВСТВО, НОВИ САД, ПИБ: 105700713, Услуге продукције и емитовања радио програма по спецификацији услуга (stavka 0003; Отворени поступак; planned quarter 1 of 2026) (RSPLAN-328147). [source](https://jnportal.ujn.gov.rs/plan-eo/23864)  
  **Predicted** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 180 days. Window closes 2026-08-06.  
  **Happened** 2026-04-02, 54 days later: ПОКРАЈИНСКИ СЕКРЕТАРИЈАТ ЗА ЗДРАВСТВО, НОВИ САД, ПИБ: 105700713, Услуге продукције и емитовања радио програма по спецификацији услуга-ПО ПАРТИЈАМА. [rsjn:360005](https://jnportal.ujn.gov.rs/tender-eo/360005)
- **Saw** 2026-02-21: СПЕЦИЈАЛНА БОЛНИЦА ЗА ПСИХИЈАТРИЈСКЕ БОЛЕСТИ "КОВИН", КОВИН, ПИБ: 101406360, Прибављање права на коришћење и одржавање интегрисаног здравствено-пословног информационог система (stavka 0030; Отворени поступак; planned quarter 1 of 2026) (RSPLAN-328899). [source](https://jnportal.ujn.gov.rs/plan-eo/23953)  
  **Predicted** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 180 days. Window closes 2026-08-20.  
  **Happened** 2026-02-26, 5 days later: СПЕЦИЈАЛНА БОЛНИЦА ЗА ПСИХИЈАТРИЈСКЕ БОЛЕСТИ "КОВИН", КОВИН, ПИБ: 101406360, Прибављање права на коришћење и одржавање интегрисаног здравствено-пословног информационог система. [rsjn:352760](https://jnportal.ujn.gov.rs/tender-eo/352760)

Signals with no tender (false alarms): 2026-03-10 ПРЕДШКОЛСКА УСТАНОВА "НАША РАДОСТ", АЛЕКСАНДРОВАЦ, ПИБ: 100364177 (RSPLAN-279151); 2026-01-10 ЈАВНО КОМУНАЛНО ПРЕДУЗЕЋЕ ВОДОВОД И КАНАЛИЗАЦИЈА ЈП, ЗРЕЊАНИН, Зрењанин, ПИБ: 101162753 (RSPLAN-311922); 2026-02-07 Институт за испитивање материјала ад, Београд, ПИБ: 100223617 (RSPLAN-328559).
Tenders with no signal (misses): [rsjn:405552](https://jnportal.ujn.gov.rs/tender-eo/405552) 2026-11-28; [rsjn:405682](https://jnportal.ujn.gov.rs/tender-eo/405682) 2026-11-28; [rsjn:405957](https://jnportal.ujn.gov.rs/tender-eo/405957) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2024-06-01 to 2026-11-28; plus lab/corpus_extra/w4pe-rs-portal-tenders.jsonl (117748 tenders). Thresholds: lab/bench.py, top of file.

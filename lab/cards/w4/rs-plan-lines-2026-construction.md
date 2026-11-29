# PROVEN: Serbia: plan lines for construction works (CPV 45), plan year 2026

**Idea.** A works line in the plan announces the works tender.
**Rule.** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type and CPV 45, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 180 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Portal javnih nabavki (Serbia), published procurement plans (planovi javnih nabavki), public grids

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 5057 in the file, 3387 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 48%: 1618 of 3387 (95% interval 46% to 49%) |
| Baseline 1: same organisations, random days away from the signal's own window | 60% (organisation level; after the signal: 74%; n=3370) |
| Baseline 2: matched organisations without the signal | 15% (33 control organisations) |
| Same organisations, same length of time just before the signal | 60% |
| Lift over random days | 1.24 (95% interval 1.20 to 1.28) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 4.83 (95% interval 4.45 to 5.24) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 1 of 2794 codes ever seen in a notice |
| Lead time (signal to tender) | median 42.0 days; middle half 14.2 to 94.0; 59% at least 30 days ahead (n=1618) |
| Real tenders in scope | 3704; caught 2707 (73%); missed 997 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 4298 | 40% (1739) | 57% (2110 of 3704) | 1.41 |
| balanced | 180 | 3387 | 48% (1618) | 73% (2707 of 3704) | 1.24 |
| wide | 270 | 2423 | 49% (1179) | 81% (2992 of 3704) | 1.11 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3387 scoreable signals (need 30)
- PASS **hit rate**: 48%, 95% interval 46% to 49% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 1 of 2793 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.24 (95% interval 1.20 to 1.28) over a baseline of 60%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 42.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-02-28: before 40% (966 of 2407), after 67% (652 of 980)

## Leakage
- Signals with any linked tender: 2793. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 223 (14%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 2794; already in a notice on or before the signal date: 1; only ever in awards, direct awards or prior notices (no call): 1.

## Out of time
- cut 2026-02-28: before 40% (966 of 2407), after 67% (652 of 980). Holds.

## Organisations
- 1055 organisations in the signals, 1041 found as buyers in the corpus (1024 exact name, 1 by name inside name, 8 by key words, 8 by national id); 14 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-12-31: ЈАВНО КОМУНАЛНО ПРЕДУЗЕЋЕ ЗА ПРОИЗВОДЊУ И ДИСТРИБУЦИЈУ ТОПЛОТНЕ ЕНЕРГИЈЕ ТОПЛИФИКАЦИЈА, СРЕМСКА МИТРОВИЦА, Сремска Митровица, ПИБ: 100791738, Реконструкција секундарног топловода у примарне топловодне прикључке за објекте Трг Војвођанских бригада 12 и 16-22 (stavka 0010; Отворени поступак; planned quarter 1 of 2026) (RSPLAN-305509). [source](https://jnportal.ujn.gov.rs/plan-eo/21839)  
  **Predicted** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type and CPV 45, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 180 days. Window closes 2026-06-29.  
  **Happened** 2026-04-04, 94 days later: ЈАВНО КОМУНАЛНО ПРЕДУЗЕЋЕ ЗА ПРОИЗВОДЊУ И ДИСТРИБУЦИЈУ ТОПЛОТНЕ ЕНЕРГИЈЕ ТОПЛИФИКАЦИЈА, СРЕМСКА МИТРОВИЦА, Сремска Митровица, ПИБ: 100791738, Реконструкција секундарног топловода у примарне топловодне прикључке за објекте Трг Војвођанских бригада 12 и 16-22. [rsjn:361281](https://jnportal.ujn.gov.rs/tender-eo/361281)
- **Saw** 2026-02-20: УПРАВА ЗА ЗАЈЕДНИЧКЕ ПОСЛОВЕ ПОКРАЈИНСКИХ ОРГАНА, НОВИ САД, ПИБ: 100716377, Радови на замени декоративне расвете (stavka 0040; Отворени поступак; planned quarter 2 of 2026) (RSPLAN-331892). [source](https://jnportal.ujn.gov.rs/plan-eo/24208)  
  **Predicted** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type and CPV 45, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 180 days. Window closes 2026-08-19.  
  **Happened** 2026-07-10, 140 days later: УПРАВА ЗА ЗАЈЕДНИЧКЕ ПОСЛОВЕ ПОКРАЈИНСКИХ ОРГАНА, НОВИ САД, ПИБ: 100716377, Радови на замени декоративне расвете. [rsjn:381173](https://jnportal.ujn.gov.rs/tender-eo/381173)
- **Saw** 2026-04-25: Друштво с ограниченом одговорношћу "Србијаводе" Београд, Београд, ПИБ: 100283824, Заштита ширег подручја Власотинца од великих вода Власнине и Пушкине Долине - фаза ИБ (stavka 0145; Отворени поступак; planned quarter 2 of 2026) (RSPLAN-342819). [source](https://jnportal.ujn.gov.rs/plan-eo/23193)  
  **Predicted** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type and CPV 45, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 180 days. Window closes 2026-10-22.  
  **Happened** 2026-06-06, 42 days later: Друштво с ограниченом одговорношћу "Србијаводе" Београд, Београд, ПИБ: 100283824, Заштита ширег подручја Власотинца од великих вода Власнине и Пушкине Долине - фаза ИБ. [rsjn:374419](https://jnportal.ujn.gov.rs/tender-eo/374419)
- **Saw** 2026-05-18: ЗАВОД ЗА ЗАШТИТУ СПОМЕНИКА КУЛТУРЕ ГРАДА НОВОГ САДА, НОВИ САД, ПИБ: 100713383, Набавка конзерваторско-рестаураторских радова на објекту у улици Скерлићева број 21 (фаза 1) у оквиру просторно културно историјске целине Алмашки крај у Новом Саду (stavka 0012; Отворени поступак; planned quarter 2 of 2026) (RSPLAN-344104). [source](https://jnportal.ujn.gov.rs/plan-eo/24211)  
  **Predicted** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type and CPV 45, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 180 days. Window closes 2026-11-14.  
  **Happened** 2026-05-22, 4 days later: ЗАВОД ЗА ЗАШТИТУ СПОМЕНИКА КУЛТУРЕ ГРАДА НОВОГ САДА, НОВИ САД, ПИБ: 100713383, Набавке конзерваторско рестаураторских радова на објекту у улици Скерлићева број 21 (фаза 1)  у оквиру просторно културно историјске целине Алмашки крај у Новом Саду. [rsjn:371422](https://jnportal.ujn.gov.rs/tender-eo/371422)
- **Saw** 2026-05-23: УЧЕНИЧКИ ЦЕНТАР БЕОГРАД, БЕОГРАД, ПИБ: 100131901,  ХИДРОИЗОЛАЦИОНИ  РАДОВИ НА ДЕЛУ КРОВНОГ ПОКРИВАЧА И ИНСТАЛАЦИОНИ И ЕЛЕКТРО РАДОВИ НА УГРАДЊИ ВРФ КЛИМАТИЗАЦИОНОГ СИСТЕМА У ОБЈЕКТУ Р.Ј."ПЕТАР ДРАПШИН" (stavka 0023; Отворени поступак; planned quarter 2 of 2026) (RSPLAN-344336). [source](https://jnportal.ujn.gov.rs/plan-eo/21607)  
  **Predicted** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type and CPV 45, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 180 days. Window closes 2026-11-19.  
  **Happened** 2026-06-06, 14 days later: УЧЕНИЧКИ ЦЕНТАР БЕОГРАД, БЕОГРАД, ПИБ: 100131901,  Хидроизолациони радови на делу кровног покривача и инсталациони и електро радови на уградњи ВРФ климатизационог система у објекту Р.Ј."Петар Драпшин". [rsjn:373974](https://jnportal.ujn.gov.rs/tender-eo/373974)

Signals with no tender (false alarms): 2025-11-13 ВИСОКА ТЕХНИЧКА ШКОЛА СТРУКОВНИХ СТУДИЈА У НОВОМ САДУ, НОВИ САД, ПИБ: 100452579 (RSPLAN-294826); 2026-01-13 ФАРМАЦЕУТСКО-ФИЗИОТЕРАПЕУТСКА ШКОЛА, БЕОГРАД, ПИБ: 102830030 (RSPLAN-312873); 2026-02-06 ЈАВНО КОМУНАЛНО ПРЕДУЗЕЋЕ ВОДОВОД И КАНАЛИЗАЦИЈА, СУБОТИЦА, ПИБ: 100838486 (RSPLAN-327821).
Tenders with no signal (misses): [rsjn:406816](https://jnportal.ujn.gov.rs/tender-eo/406816) 2026-11-28; [rsjn:407257](https://jnportal.ujn.gov.rs/tender-eo/407257) 2026-11-28; [rsjn:407437](https://jnportal.ujn.gov.rs/tender-eo/407437) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2024-06-01 to 2026-11-28; plus lab/corpus_extra/w4pe-rs-portal-tenders.jsonl (117748 tenders). Thresholds: lab/bench.py, top of file.

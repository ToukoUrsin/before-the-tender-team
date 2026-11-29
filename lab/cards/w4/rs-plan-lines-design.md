# PROVEN: Serbia: plan lines for design and engineering services (CPV 71)

**Idea.** A design or supervision line in the plan announces that tender.
**Rule.** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type and CPV 71, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Portal javnih nabavki (Serbia), published procurement plans (planovi javnih nabavki), public grids

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 3403 in the file, 3276 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 55%: 1791 of 3276 (95% interval 53% to 56%) |
| Baseline 1: same organisations, random days away from the signal's own window | 72% (organisation level; after the signal: 90%; n=832) |
| Baseline 2: matched organisations without the signal | 19% (27 control organisations) |
| Same organisations, same length of time just before the signal | 72% |
| Lift over random days | 1.24 (95% interval 1.18 to 1.30) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 4.41 (95% interval 4.10 to 4.74) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 1 of 1854 codes ever seen in a notice |
| Lead time (signal to tender) | median 62.0 days; middle half 21.0 to 153.0; 68% at least 30 days ahead (n=1791) |
| Real tenders in scope | 3656; caught 2024 (55%); missed 1632 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 3403 | 44% (1493) | 43% (1585 of 3656) | 1.27 |
| balanced | 365 | 3276 | 55% (1791) | 55% (2024 of 3656) | 1.24 |
| wide | 540 | 2284 | 54% (1239) | 55% (2026 of 3656) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3276 scoreable signals (need 30)
- PASS **hit rate**: 55%, 95% interval 53% to 56% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 1 of 1850 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.24 (95% interval 1.18 to 1.30) over a baseline of 72%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 62.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-06-11: before 54% (1245 of 2297), after 56% (546 of 979)

## Leakage
- Signals with any linked tender: 1850. Tender on or before the signal (and none after): 1. Same procedure as the signal: 0. Share not ahead: 0.1%.
- Hits inside 7 days: 184 (10%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 1854; already in a notice on or before the signal date: 1; only ever in awards, direct awards or prior notices (no call): 4.

## Out of time
- cut 2025-06-11: before 54% (1245 of 2297), after 56% (546 of 979). Holds.

## Organisations
- 596 organisations in the signals, 588 found as buyers in the corpus (575 exact name, 1 by name inside name, 4 by key words, 8 by national id); 8 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-02: Привредно друштво за газдовање шумама "Србијашуме" д.о.о., НОВИ БЕОГРАД, ПИБ: 100002820, Услуге техничког прегледа ШГ"Северни Кучај" Кучево 900 (stavka 0456; Отворени поступак; planned quarter 1 of 2025) (RSPLAN-245193). [source](https://jnportal.ujn.gov.rs/plan-eo/17751)  
  **Predicted** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type and CPV 71, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 365 days. Window closes 2026-01-02.  
  **Happened** 2025-03-05, 62 days later: Привредно друштво за газдовање шумама "Србијашуме" д.о.о., НОВИ БЕОГРАД, ПИБ: 100002820, Услуге техничког прегледа за ШГ "Северни Кучај" Кучево . [rsjn:284241](https://jnportal.ujn.gov.rs/tender-eo/284241)
- **Saw** 2025-02-07: ЈАВНО КОМУНАЛНО ПРЕДУЗЕЋЕ "БЕОГРАД-ПУТ", БЕОГРАД, ПИБ: 102209952, УСЛУГА ПРУЖАЊА ТЕХНИЧКЕ ПОДРШКЕ ЗА ОДРЖАВАЊЕ СЕМАФОРСКИХ УРЕЂАЈА И ОПРЕМЕ  ПРОИЗВОДЊЕ "СИЕМЕНС" (stavka 0200; Отворени поступак; planned quarter 2 of 2025) (RSPLAN-269957). [source](https://jnportal.ujn.gov.rs/plan-eo/19530)  
  **Predicted** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type and CPV 71, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 365 days. Window closes 2026-02-07.  
  **Happened** 2025-10-24, 259 days later: ЈАВНО КОМУНАЛНО ПРЕДУЗЕЋЕ "БЕОГРАД-ПУТ", БЕОГРАД, ПИБ: 102209952, Услуга пружања техничке подршке за одржавање семафорских уређаја и опреме  производње "СИЕМЕНС". [rsjn:326401](https://jnportal.ujn.gov.rs/tender-eo/326401)
- **Saw** 2025-05-31: Општинска управа општине Дољевац, Дољевац, ПИБ: 100491448, Надзор над грађевинским радовима на изградњи, доградњи, реконструкцији и санацији јавних објеката  (stavka 0014; Отворени поступак; planned quarter 2 of 2025) (RSPLAN-287303). [source](https://jnportal.ujn.gov.rs/plan-eo/17931)  
  **Predicted** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type and CPV 71, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 365 days. Window closes 2026-05-31.  
  **Happened** 2025-06-21, 21 days later: Општинска управа општине Дољевац, Дољевац, ПИБ: 100491448, Надзор над грађевинским радовима на изградњи, доградњи, реконструкцији и санацији јавних објеката . [rsjn:305967](https://jnportal.ujn.gov.rs/tender-eo/305967)
- **Saw** 2025-06-27: ЈП ВОДОВОД И КАНАЛИЗАЦИЈА ЛОЗНИЦА, Лозница, ПИБ: 101188448, Израда пројектно-техничке документације (stavka 0014; Отворени поступак; planned quarter 3 of 2025) (RSPLAN-239892). [source](https://jnportal.ujn.gov.rs/plan-eo/17403)  
  **Predicted** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type and CPV 71, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 365 days. Window closes 2026-06-27.  
  **Happened** 2025-11-27, 153 days later: ЈП ВОДОВОД И КАНАЛИЗАЦИЈА ЛОЗНИЦА, Лозница, ПИБ: 101188448, Израда пројектно-техничке документације. [rsjn:335892](https://jnportal.ujn.gov.rs/tender-eo/335892)
- **Saw** 2025-08-30: ГРАДСКА УПРАВА ГРАДА ПРОКУПЉА, Прокупље, ПИБ: 100506227, Услуге измене и допуне  постојеће техничке документације (stavka 0016; Отворени поступак; planned quarter 3 of 2025) (RSPLAN-291276). [source](https://jnportal.ujn.gov.rs/plan-eo/18217)  
  **Predicted** If a Serbian buyer's published procurement plan (plan javnih nabavki) gains or changes a line with a public procedure type and CPV 71, expect that buyer's procedure on the Portal javnih nabavki linked to that plan line within 365 days. Window closes 2026-08-30.  
  **Happened** 2025-09-05, 6 days later: ГРАДСКА УПРАВА ГРАДА ПРОКУПЉА, Прокупље, ПИБ: 100506227, Услуге измене и допуне  постојеће техничке документације. [rsjn:319132](https://jnportal.ujn.gov.rs/tender-eo/319132)

Signals with no tender (false alarms): 2024-12-14 АГЕНЦИЈА ЗА ЛЕКОВЕ И МЕДИЦИНСКА СРЕДСТВА СРБИЈЕ, БЕОГРАД, ПИБ: 103605344 (RSPLAN-240725); 2025-10-14 ОПШТИНА МАЈДАНПЕК, МАЈДАНПЕК, ПИБ: 100987089 (RSPLAN-261351); 2025-03-13 ЈАВНО КОМУНАЛНО ПРЕДУЗЕЋЕ ЗА ЈАВНЕ ГАРАЖЕ И ПАРКИРАЛИШТА ПАРКИНГ СЕРВИС, БЕОГРАД, НОВИ БЕОГРАД, ПИБ: 100214228 (RSPLAN-280599).
Tenders with no signal (misses): [rsjn:404826](https://jnportal.ujn.gov.rs/tender-eo/404826) 2026-11-28; [rsjn:407191](https://jnportal.ujn.gov.rs/tender-eo/407191) 2026-11-28; [rsjn:407203](https://jnportal.ujn.gov.rs/tender-eo/407203) 2026-11-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2024-06-01 to 2026-11-28; plus lab/corpus_extra/w4pe-rs-portal-tenders.jsonl (117748 tenders). Thresholds: lab/bench.py, top of file.

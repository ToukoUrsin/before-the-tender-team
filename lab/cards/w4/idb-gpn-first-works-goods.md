# PARTIAL: IDB: general procurement notice, then the first works or goods tender of the project

**Idea.** A project says in one general notice what it will buy; the first works or goods tender quoting the project number follows within a year.
**Rule.** If an IDB-financed project publishes its general procurement notice, expect a specific procurement notice for works or goods quoting the project number within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** IDB procurement notices dataset (IDB open data, CC BY 4.0), notices of type GENERAL

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (75 of 575 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.79 (95% interval 1.56 to 2.04) over a baseline of 24%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 967 in the file, 929 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 33%: 310 of 929 (95% interval 30% to 36%) |
| Baseline 1: same organisations, random days away from the signal's own window | 24% (organisation level; after the signal: 44%; n=925) |
| Baseline 2: matched organisations without the signal | 12% (175 control organisations) |
| Same organisations, same length of time just before the signal | 24% |
| Lift over random days | 1.79 (95% interval 1.56 to 2.04) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 3.62 (95% interval 2.99 to 4.37) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 277 of 867 codes ever seen in a notice |
| Lead time (signal to tender) | median 125.0 days; middle half 49.0 to 236.8; 85% at least 30 days ahead (n=310) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the first works or goods tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 946 | 21% (201) | n/a (0 of 0) | 1.82 |
| balanced | 365 | 929 | 33% (310) | n/a (0 of 0) | 1.79 |
| wide | 730 | 861 | 46% (399) | n/a (0 of 0) | 1.77 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 929 scoreable signals (need 30)
- PASS **hit rate**: 33%, 95% interval 30% to 36% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 75 of 575 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.79 (95% interval 1.56 to 2.04) over a baseline of 24%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 4.0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 125.0 days (need 30)
- PASS **holds after the cut date**: cut 2020-10-20: before 33% (213 of 650), after 35% (97 of 279)

## Leakage
- Signals with any linked tender: 575. Tender on or before the signal (and none after): 23. Same procedure as the signal: 0. Share not ahead: 4.0%.
- Hits inside 7 days: 16 (5.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 867; already in a notice on or before the signal date: 277; only ever in awards, direct awards or prior notices (no call): 292.

## Out of time
- cut 2020-10-20: before 33% (213 of 650), after 35% (97 of 279). Holds.

## Organisations
- 640 organisations in the signals, 636 found as buyers in the corpus (636 exact name, 0 by name inside name, 0 by key words, 0 by national id); 4 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2015-10-02: EMPRESA NICARAGUENSE DE ACUEDUCTOS Y ALCANTARILLADOS, General procurement notice: Drinking Water Project in the City of Bilwi (Puerto Cabezas) (NI-G1002). [source](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%227333%22%7D)  
  **Predicted** If an IDB-financed project publishes its general procurement notice, expect a specific procurement notice for works or goods quoting the project number within 365 days. Window closes 2016-10-01.  
  **Happened** 2016-02-03, 124 days later: EMPRESA NICARAGUENSE DE ACUEDUCTOS Y ALCANTARILLADOS, Construcción de Tanques de Almacenamiento (02) para el Mejoramiento y Ampliaci. [idb:6672](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%226672%22%7D)
- **Saw** 2017-04-04: DEPARTAMENTO DE EDIFICAÇÕES E RODOVIAS DO ESTADO DO CEARÁ, General procurement notice: Road Program for Logistic and Integration Ceará IV-B (BR-L1363). [source](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%224330%22%7D)  
  **Predicted** If an IDB-financed project publishes its general procurement notice, expect a specific procurement notice for works or goods quoting the project number within 365 days. Window closes 2018-04-04.  
  **Happened** 2017-05-23, 49 days later: DEPARTAMENTO DE EDIFICAÇÕES E RODOVIAS DO ESTADO DO CEARÁ, Contratação de Obras (Pequenos Contratos) de Restauração . [idb:4088](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%224088%22%7D)
- **Saw** 2019-09-12: MINISTRY OF INFRASTRUCTURE DEVELOPMENT AND HOUSING, General procurement notice: Climate Vulnerability Reduction Program (BL-L1028). [source](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%22468%22%7D)  
  **Predicted** If an IDB-financed project publishes its general procurement notice, expect a specific procurement notice for works or goods quoting the project number within 365 days. Window closes 2020-09-11.  
  **Happened** 2019-09-27, 15 days later: MINISTRY OF INFRASTRUCTURE DEVELOPMENT AND HOUSING, Protective Works Package 2 - Pumping Station and Breakwater. [idb:373](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%22373%22%7D)
- **Saw** 2023-01-19: SECRETARIA DE INNOVACION DE LA PRESIDENCIA, General procurement notice: Social Digital Connectivity Program (ES-L1145). [source](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%2230037%22%7D)  
  **Predicted** If an IDB-financed project publishes its general procurement notice, expect a specific procurement notice for works or goods quoting the project number within 365 days. Window closes 2024-01-19.  
  **Happened** 2023-11-14, 299 days later: SECRETARIA DE INNOVACION DE LA PRESIDENCIA, Adquisición de Equipamiento para la conectividad de sitios públicos. [idb:31837](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%2231837%22%7D)
- **Saw** 2025-09-10: SECRETARIA DE GESTION DE RIESGOS, General procurement notice: Strengthening the Multi-Hazard National Early Warning System (EC-L1285). [source](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%2236028%22%7D)  
  **Predicted** If an IDB-financed project publishes its general procurement notice, expect a specific procurement notice for works or goods quoting the project number within 365 days. Window closes 2026-09-10.  
  **Happened** 2026-05-04, 236 days later: SECRETARIA DE GESTION DE RIESGOS, Adquisición de estaciones  sísmicas de banda ancha con sensor, estaciones acelerográficas para la detección de movimientos sísmicos  fuertes y radios modem digitales de espectro disperso. [idb:37607](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%2237607%22%7D)

Signals with no tender (false alarms): 2012-01-04 CORPORACIÓN ADMINISTRATIVA DEL PODER JUDICIAL (CH-L1058); 2015-05-11 SECRETARÍA DE MOVILIDAD URBANA, OBRAS Y SERVICIOS PÚBLICOS (BR-L1402); 2020-06-19 WORLD WILDLIFE FUND INC (PE-T1355).

Corpus: 4,720,359 notices (2,120,847 calls), 2010-02-26 to 2026-11-26; plus lab/corpus_extra/w4df-idb-notices.jsonl (29624 tenders). Thresholds: lab/bench.py, top of file.

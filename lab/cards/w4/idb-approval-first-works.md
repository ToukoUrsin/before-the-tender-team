# PROVEN: IDB: investment loan approved, then the first works tender quoting the project number

**Idea.** When the Inter-American Development Bank approves an investment loan, the first works tender quoting that project number follows within three years, mostly in transport and water.
**Rule.** If the IDB approves a sovereign investment operation, expect a specific procurement notice for works quoting the project number within 1,095 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** IDB Projects Dataset (IDB open data, CC BY 4.0)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1420 in the file, 596 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 33%: 195 of 596 (95% interval 29% to 37%) |
| Baseline 1: same organisations, random days away from the signal's own window | 35% (organisation level; after the signal: 55%; n=497) |
| Baseline 2: matched organisations without the signal | 24% (92 control organisations) |
| Same organisations, same length of time just before the signal | 34% |
| Lift over random days | 1.56 (95% interval 1.35 to 1.80) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 2.28 (95% interval 1.91 to 2.73) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 100 of 901 codes ever seen in a notice |
| Lead time (signal to tender) | median 522.0 days; middle half 310.0 to 752.0; 99% at least 30 days ahead (n=195) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: which IDB sectors we follow
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["TRANSPORT", "WATER AND SANITATION"] | 219 | 53% (117) | n/a (0 of 0) | 1.42 |
| balanced | ["TRANSPORT", "WATER AND SANITATION", "ENERGY", "EDUCATION", "URBAN DEVELOPMENT AND HOUSING", "HEALTH", "AGRICULTURE AND RURAL DEVELOPMENT", "REGIONAL INTEGRATION", "SUSTAINABLE TOURISM"] | 596 | 33% (195) | n/a (0 of 0) | 1.56 |
| wide | ["AGRICULTURE AND RURAL DEVELOPMENT", "EDUCATION", "ENERGY", "ENVIRONMENT AND NATURAL DISASTERS", "FINANCIAL MARKETS", "HEALTH", "NONE", "OTHER", "PRIVATE FIRMS AND SME DEVELOPMENT", "REFORM / MODERNIZATION OF THE STATE", "REGIONAL INTEGRATION", "SCIENCE AND TECHNOLOGY", "SOCIAL INVESTMENT", "SUSTAINABLE TOURISM", "TRADE", "TRANSPORT", "URBAN DEVELOPMENT AND HOUSING", "WATER AND SANITATION"] | 1091 | 20% (215) | n/a (0 of 0) | 1.51 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 596 scoreable signals (need 30)
- PASS **hit rate**: 33%, 95% interval 29% to 37% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 20 of 352 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.56 (95% interval 1.35 to 1.80) over a baseline of 35%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 1420 of 1420 dates are estimates; scored 30 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 2.6% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 522.0 days (need 30)
- PASS **holds after the cut date**: cut 2019-10-25: before 35% (146 of 418), after 28% (49 of 178)

## Leakage
- Signals with any linked tender: 352. Tender on or before the signal (and none after): 9. Same procedure as the signal: 0. Share not ahead: 2.6%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 1420. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 901; already in a notice on or before the signal date: 100; only ever in awards, direct awards or prior notices (no call): 549.

## Out of time
- cut 2019-10-25: before 35% (146 of 418), after 28% (49 of 178). Holds.

## Organisations
- 1053 organisations in the signals, 577 found as buyers in the corpus (576 exact name, 1 by name inside name, 0 by key words, 0 by national id); 476 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2016-12-23: MINISTERIO DE TRANSPORTE E INFRAESTRUCTURA (M.T.I.), IDB approves loan operation: Road Integration Program II (Transport, USD 87m) (NI-L1097). [source](https://data.iadb.org/api/3/action/datastore_search?resource_id=814b7b54-477a-4c25-b3bf-6be05412069d&filters=%7B%22oper_num%22%3A%22NI-L1097%22%7D)  
  **Predicted** If the IDB approves a sovereign investment operation, expect a specific procurement notice for works quoting the project number within 1,095 days. Window closes 2019-12-23.  
  **Happened** 2017-05-05, 133 days later: MINISTERIO DE TRANSPORTE E INFRAESTRUCTURA (M.T.I.), Mejoramiento del Camino El Comején – Waslala . [idb:4191](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%224191%22%7D)
- **Saw** 2018-05-25: AUTORIDAD NACIONAL DE ADUANAS, IDB approves loan operation: Customs Logistics Integration Program (Transport, USD 75m) (PN-L1107). [source](https://data.iadb.org/api/3/action/datastore_search?resource_id=814b7b54-477a-4c25-b3bf-6be05412069d&filters=%7B%22oper_num%22%3A%22PN-L1107%22%7D)  
  **Predicted** If the IDB approves a sovereign investment operation, expect a specific procurement notice for works quoting the project number within 1,095 days. Window closes 2021-05-24.  
  **Happened** 2020-06-12, 749 days later: AUTORIDAD NACIONAL DE ADUANAS, Diseño y Construcción del Centro de Control Nacional de Frontera de Paso Canoas. [idb:20955](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%2220955%22%7D)
- **Saw** 2018-08-09: MINISTERIO DE EDUCACION, IDB approves loan operation: Program for the Improvement of the Quality and Relevance of University and Technical Higher Education Services at the National Level (Education, USD 75m) (PE-L1227). [source](https://data.iadb.org/api/3/action/datastore_search?resource_id=814b7b54-477a-4c25-b3bf-6be05412069d&filters=%7B%22oper_num%22%3A%22PE-L1227%22%7D)  
  **Predicted** If the IDB approves a sovereign investment operation, expect a specific procurement notice for works quoting the project number within 1,095 days. Window closes 2021-08-08.  
  **Happened** 2020-01-13, 522 days later: MINISTERIO DE EDUCACION, Construcción y Equipamiento del Instituto de Medicina Tropical de la Universidad Nacional Toribio Rodríguez de Mendoza de Amazonas. [idb:20349](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%2220349%22%7D)
- **Saw** 2018-10-19: MINISTERE DE L'ECONOMIE ET DES FINANCES, IDB approves grant financing product: Solid Waste Management in Northern Haiti (Water And Sanitation, USD 34m) (HA-L1106). [source](https://data.iadb.org/api/3/action/datastore_search?resource_id=814b7b54-477a-4c25-b3bf-6be05412069d&filters=%7B%22oper_num%22%3A%22HA-L1106%22%7D)  
  **Predicted** If the IDB approves a sovereign investment operation, expect a specific procurement notice for works quoting the project number within 1,095 days. Window closes 2021-10-18.  
  **Happened** 2021-05-21, 945 days later: MINISTERE DE L'ECONOMIE ET DES FINANCES, CONSTRUCTEUR-EXPLOITANT POUR LA CONCEPTION, LA CONSTRUCTION, L’EXPLOITATION ET L’ENTRETIEN DU CENTRE DE GESTION INTEGREE DES DECHETS SOLIDES DE MOUCHINETTE ET DE LA STATION DE TRANSFERT DE PETITE ANSE AU CAP-HAÏTIEN. [idb:26455](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%2226455%22%7D)
- **Saw** 2022-11-04: MINISTERIO DE OBRAS PÚBLICAS, SERVICIOS Y VIVIENDA, IDB approves loan operation: Air Infrastructure Program – Stage II (Transport, USD 60m) (BO-L1209). [source](https://data.iadb.org/api/3/action/datastore_search?resource_id=814b7b54-477a-4c25-b3bf-6be05412069d&filters=%7B%22oper_num%22%3A%22BO-L1209%22%7D)  
  **Predicted** If the IDB approves a sovereign investment operation, expect a specific procurement notice for works quoting the project number within 1,095 days. Window closes 2025-11-03.  
  **Happened** 2023-09-08, 308 days later: MINISTERIO DE OBRAS PÚBLICAS, SERVICIOS Y VIVIENDA, CONSTRUCCION Y AMPLIACIÓN DE LA TERMINAL DE PASAJEROS Y DE CARGA DEL AEROPUERTO DE TARIJA (LADO TIERRA). [idb:31446](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%2231446%22%7D)

Signals with no tender (false alarms): 2015-08-28 MINISTERIO DE AMBIENTE Y DESARROLLO SOSTENIBLE (AR-G1002); 2019-04-17 IDB project CO-G1011 (Colombia) (CO-G1011); 2018-12-30 EMPRESA NACIONAL DE ENERGIA ELECTRICA (HO-G1247).

Corpus: 4,720,359 notices (2,120,847 calls), 2010-02-26 to 2026-11-26; plus lab/corpus_extra/w4df-idb-notices.jsonl (29624 tenders). Thresholds: lab/bench.py, top of file.

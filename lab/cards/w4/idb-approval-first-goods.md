# PROVEN: IDB: investment loan approved, then the first goods tender quoting the project number

**Idea.** When the Inter-American Development Bank approves an investment loan, the first goods tender (equipment, vehicles, IT, medical) quoting that project number follows within three years.
**Rule.** If the IDB approves a sovereign investment operation, expect a specific procurement notice for goods quoting the project number within 1,095 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** IDB Projects Dataset (IDB open data, CC BY 4.0)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1420 in the file, 1091 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 20%: 219 of 1091 (95% interval 18% to 23%) |
| Baseline 1: same organisations, random days away from the signal's own window | 30% (organisation level; after the signal: 42%; n=827) |
| Baseline 2: matched organisations without the signal | 18% (129 control organisations) |
| Same organisations, same length of time just before the signal | 28% |
| Lift over random days | 1.38 (95% interval 1.21 to 1.57) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 2.33 (95% interval 1.96 to 2.76) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 100 of 901 codes ever seen in a notice |
| Lead time (signal to tender) | median 599.0 days; middle half 379.0 to 859.0; 99% at least 30 days ahead (n=219) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the first goods tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 730 | 1186 | 12% (144) | n/a (0 of 0) | 1.23 |
| balanced | 1095 | 1091 | 20% (219) | n/a (0 of 0) | 1.38 |
| wide | 1460 | 986 | 26% (257) | n/a (0 of 0) | 1.44 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1091 scoreable signals (need 30)
- PASS **hit rate**: 20%, 95% interval 18% to 23% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 5 of 375 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.38 (95% interval 1.21 to 1.57) over a baseline of 30%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 1420 of 1420 dates are estimates; scored 30 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0.5% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 599.0 days (need 30)
- PASS **holds after the cut date**: cut 2020-02-28: before 21% (164 of 765), after 17% (55 of 326)

## Leakage
- Signals with any linked tender: 375. Tender on or before the signal (and none after): 2. Same procedure as the signal: 0. Share not ahead: 0.5%.
- Hits inside 7 days: 1 (0.5%). Signals dated by an archive copy or an estimate: 1420. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 901; already in a notice on or before the signal date: 100; only ever in awards, direct awards or prior notices (no call): 526.

## Out of time
- cut 2020-02-28: before 21% (164 of 765), after 17% (55 of 326). Holds.

## Organisations
- 1053 organisations in the signals, 577 found as buyers in the corpus (576 exact name, 1 by name inside name, 0 by key words, 0 by national id); 476 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2015-07-25: MINISTERIO DE CIENCIA TECNOLOGIA E INNOVACION, IDB approves loan operation: Technological Innovation Program IV (Science And Technology, USD 150m) (AR-L1181). [source](https://data.iadb.org/api/3/action/datastore_search?resource_id=814b7b54-477a-4c25-b3bf-6be05412069d&filters=%7B%22oper_num%22%3A%22AR-L1181%22%7D)  
  **Predicted** If the IDB approves a sovereign investment operation, expect a specific procurement notice for goods quoting the project number within 1,095 days. Window closes 2018-07-24.  
  **Happened** 2018-03-12, 961 days later: MINISTERIO DE CIENCIA TECNOLOGIA E INNOVACION, ADQUISICION DE UN (1) SISTEMA AMS DESTINADO AL INSTITUTO DE DATACION Y ARQUEOMETRIA . [idb:2787](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%222787%22%7D)
- **Saw** 2016-12-16: MINISTERIO DE GANADERIA, AGRICULTURA Y PESCA, IDB approves loan operation: Program to Support Agricultural Public Management II (Agriculture And Rural Development, USD 8m) (UR-L1135). [source](https://data.iadb.org/api/3/action/datastore_search?resource_id=814b7b54-477a-4c25-b3bf-6be05412069d&filters=%7B%22oper_num%22%3A%22UR-L1135%22%7D)  
  **Predicted** If the IDB approves a sovereign investment operation, expect a specific procurement notice for goods quoting the project number within 1,095 days. Window closes 2019-12-16.  
  **Happened** 2018-08-07, 599 days later: MINISTERIO DE GANADERIA, AGRICULTURA Y PESCA, Adquisición de cromatógrafo y plataforma de automatización de manejo de líquidos . [idb:2208](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%222208%22%7D)
- **Saw** 2021-03-19: INSTITUTO NACIONAL DE ESTADISTICA, IDB approves loan operation: Program to Strengthen Paraguay’s National Statistics System (Reform / Modernization Of The State, USD 43m) (PR-L1176). [source](https://data.iadb.org/api/3/action/datastore_search?resource_id=814b7b54-477a-4c25-b3bf-6be05412069d&filters=%7B%22oper_num%22%3A%22PR-L1176%22%7D)  
  **Predicted** If the IDB approves a sovereign investment operation, expect a specific procurement notice for goods quoting the project number within 1,095 days. Window closes 2024-03-18.  
  **Happened** 2023-07-21, 854 days later: INSTITUTO NACIONAL DE ESTADISTICA, ADQUISICIÓN DE VEHICULOS PARA EL PROGRAMA DE FORTALECIMIENTO DEL SISTEMA  ESTADISTICO NACIONAL DEL PARAGUAY. [idb:31120](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%2231120%22%7D)
- **Saw** 2022-03-27: MINISTERIO DE OBRAS PUBLICAS, IDB approves loan operation: Multisectoral Program to Strengthen the Public Investment Cycle (Reform / Modernization Of The State, USD 37m) (AR-L1332). [source](https://data.iadb.org/api/3/action/datastore_search?resource_id=814b7b54-477a-4c25-b3bf-6be05412069d&filters=%7B%22oper_num%22%3A%22AR-L1332%22%7D)  
  **Predicted** If the IDB approves a sovereign investment operation, expect a specific procurement notice for goods quoting the project number within 1,095 days. Window closes 2025-03-26.  
  **Happened** 2022-11-23, 241 days later: MINISTERIO DE OBRAS PUBLICAS, PMFCIP-13-CP-B COMPARACIÓN DE PRECIOS  ADQUISICIÓN DE PC&#039;S DE ESCRITORIO. [idb:29801](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%2229801%22%7D)
- **Saw** 2022-05-12: INSTITUTO NACIONAL DE ESTADISTICA, IDB approves loan operation: Program to Strengthen the Statistics System in the Plurinational State of Bolivia (Reform / Modernization Of The State, USD 100m) (BO-L1220). [source](https://data.iadb.org/api/3/action/datastore_search?resource_id=814b7b54-477a-4c25-b3bf-6be05412069d&filters=%7B%22oper_num%22%3A%22BO-L1220%22%7D)  
  **Predicted** If the IDB approves a sovereign investment operation, expect a specific procurement notice for goods quoting the project number within 1,095 days. Window closes 2025-05-11.  
  **Happened** 2023-05-24, 377 days later: INSTITUTO NACIONAL DE ESTADISTICA, ADQUISICIÓN DE SERVIDORES DE APLICACIÓN Y ALMACENAMIENTO. [idb:30758](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%2230758%22%7D)

Signals with no tender (false alarms): 2015-08-28 MINISTERIO DE AMBIENTE Y DESARROLLO SOSTENIBLE (AR-G1002); 2023-11-12 IDB project BR-L1605 (Brazil) (BR-L1605); 2013-06-28 PROGRAMA DE ASIGNACION FAMILIAR (HO-L1087).

Corpus: 4,720,359 notices (2,120,847 calls), 2010-02-26 to 2026-11-26; plus lab/corpus_extra/w4df-idb-notices.jsonl (29624 tenders). Thresholds: lab/bench.py, top of file.

# PROVEN: IDB: health or science operation approved, then the first tender for medical or laboratory equipment quoting the project number

**Idea.** When the Inter-American Development Bank approves a health or science-and-technology investment operation, the first goods tender for medical or laboratory equipment quoting that project number follows within three years.
**Rule.** If the IDB approves a sovereign investment operation in the Health or Science and Technology sector, expect a goods notice for medical or laboratory equipment quoting the project number within 1,095 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** IDB Projects Dataset (IDB open data, CC BY 4.0)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 133 in the file, 111 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 19%: 21 of 111 (95% interval 13% to 27%) |
| Baseline 1: same organisations, random days away from the signal's own window | 46% (organisation level; after the signal: 54%; n=61) |
| Baseline 2: matched organisations without the signal | 36% (43 control organisations) |
| Same organisations, same length of time just before the signal | 52% |
| Lift over random days | 1.17 (95% interval 0.82 to 1.66) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.48 (95% interval 0.95 to 2.33) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 36 codes ever seen in a notice |
| Lead time (signal to tender) | median 665.0 days; middle half 493.0 to 886.0; 100% at least 30 days ahead (n=21) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the first medical or laboratory equipment tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 730 | 119 | 11% (13) | n/a (0 of 0) | 1.03 |
| balanced | 1095 | 111 | 19% (21) | n/a (0 of 0) | 1.17 |
| wide | 1460 | 102 | 26% (27) | n/a (0 of 0) | 1.24 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 111 scoreable signals (need 30)
- PASS **hit rate**: 19%, 95% interval 13% to 27% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 36 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.17 (95% interval 0.82 to 1.66) over a baseline of 46%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 133 of 133 dates are estimates; scored 30 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 665.0 days (need 30)
- PASS **holds after the cut date**: cut 2020-01-15: before 21% (16 of 78), after 15% (5 of 33)

## Leakage
- Signals with any linked tender: 36. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 133. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 36; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2020-01-15: before 21% (16 of 78), after 15% (5 of 33). Holds.

## Organisations
- 97 organisations in the signals, 31 found as buyers in the corpus (28 exact name, 0 by name inside name, 3 by key words, 0 by national id); 66 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2012-10-26: MINISTERIO DE SALUD, IDB approves loan operation: Multiphase Primary Health Care Program for Managing Chronic Non-communicable Dis (Health, USD 150m) (AR-L1142). [source](https://data.iadb.org/api/3/action/datastore_search?resource_id=814b7b54-477a-4c25-b3bf-6be05412069d&filters=%7B%22oper_num%22%3A%22AR-L1142%22%7D)  
  **Predicted** If the IDB approves a sovereign investment operation in the Health or Science and Technology sector, expect a goods notice for medical or laboratory equipment quoting the project number within 1,095 days. Window closes 2015-10-26.  
  **Happened** 2015-03-31, 886 days later: MINISTERIO DE SALUD, Adquisición de Insumos Médicos. [idb:8439](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%228439%22%7D)
- **Saw** 2016-01-15: MINISTERIO DE SALUD PUBLICA Y ASISTENCIA SOCIAL, IDB approves investment grants: Mesoamerican Health Facility 2015 - Guatemala Second Individual Operation (Health, USD 7m) (GU-G1002). [source](https://data.iadb.org/api/3/action/datastore_search?resource_id=814b7b54-477a-4c25-b3bf-6be05412069d&filters=%7B%22oper_num%22%3A%22GU-G1002%22%7D)  
  **Predicted** If the IDB approves a sovereign investment operation in the Health or Science and Technology sector, expect a goods notice for medical or laboratory equipment quoting the project number within 1,095 days. Window closes 2019-01-14.  
  **Happened** 2017-11-10, 665 days later: MINISTERIO DE SALUD PUBLICA Y ASISTENCIA SOCIAL, Adquisición de Equipo Médico e Insumos para Atención de Emergencias Obstétricas, Neonatales y Pruebas Rápidas; Atención Infantil y Prenatal, El Parto, CAPs; En Huehuetenango, San Marcos, El Quiche y Sololá . [idb:3338](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%223338%22%7D)
- **Saw** 2016-07-23: MINISTERIO DE SALUD, IDB approves loan operation: Community Health Program for Rural Municipios (Health, USD 45m) (NI-L1095). [source](https://data.iadb.org/api/3/action/datastore_search?resource_id=814b7b54-477a-4c25-b3bf-6be05412069d&filters=%7B%22oper_num%22%3A%22NI-L1095%22%7D)  
  **Predicted** If the IDB approves a sovereign investment operation in the Health or Science and Technology sector, expect a goods notice for medical or laboratory equipment quoting the project number within 1,095 days. Window closes 2019-07-23.  
  **Happened** 2019-04-12, 993 days later: MINISTERIO DE SALUD, Equipamiento del Hospital Primario San José Matiguás . [idb:1316](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%221316%22%7D)
- **Saw** 2020-06-17: MINISTERIO DE SALUD, IDB approves loan operation: Immediate Public Health Response Project en the context of the COVID-19 Pandemic to contain, control and mitigate its effect in health service provision in Argentina (Health, USD 470m) (AR-L1326). [source](https://data.iadb.org/api/3/action/datastore_search?resource_id=814b7b54-477a-4c25-b3bf-6be05412069d&filters=%7B%22oper_num%22%3A%22AR-L1326%22%7D)  
  **Predicted** If the IDB approves a sovereign investment operation in the Health or Science and Technology sector, expect a goods notice for medical or laboratory equipment quoting the project number within 1,095 days. Window closes 2023-06-17.  
  **Happened** 2021-03-26, 282 days later: MINISTERIO DE SALUD, Adquisición Kit PCR SARS - CoV-2. [idb:26042](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%2226042%22%7D)
- **Saw** 2020-07-03: MINISTERIO DE SALUD, IDB approves loan operation: Immediate Public Health Response to Contain and Control Coronavirus and Mitigate its Effect on Service Delivery in El Salvador (Health, USD 50m) (ES-L1144). [source](https://data.iadb.org/api/3/action/datastore_search?resource_id=814b7b54-477a-4c25-b3bf-6be05412069d&filters=%7B%22oper_num%22%3A%22ES-L1144%22%7D)  
  **Predicted** If the IDB approves a sovereign investment operation in the Health or Science and Technology sector, expect a goods notice for medical or laboratory equipment quoting the project number within 1,095 days. Window closes 2023-07-03.  
  **Happened** 2021-11-08, 493 days later: MINISTERIO DE SALUD, ADQUISICIÓN DE EQUIPO MÉDICO ESPECIALIZADO Y DE IMAGENOLOGÍA PARA FORTALECER LA RED HOSPITALARIA NACIONAL. [idb:27525](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%2227525%22%7D)

Signals with no tender (false alarms): 2012-10-13 IDB project AR-L1141 (Argentina) (AR-L1141); 2021-01-01 IDB project CO-G1019 (Colombia) (CO-G1019); 2013-07-05 SECRETARIA DE ESTADO EN EL DESPACHO DE SALUD (HO-L1090).

Corpus: 4,720,359 notices (2,120,847 calls), 2010-08-23 to 2026-11-05; plus lab/corpus_extra/w4df-idb-medlab-notices.jsonl (396 tenders). Thresholds: lab/bench.py, top of file.

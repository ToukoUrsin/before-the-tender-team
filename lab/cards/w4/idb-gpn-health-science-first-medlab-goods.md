# PARTIAL: IDB: general procurement notice of a health or science project with no tender yet, then the first tender for medical or laboratory equipment

**Idea.** A health or science project publishes its general procurement notice before any works or goods tender; the first goods tender for medical or laboratory equipment quoting the project number follows within a year.
**Rule.** If an IDB-financed Health or Science and Technology project publishes its first general procurement notice and no works or goods notice quoting the project number exists yet, expect a goods notice for medical or laboratory equipment quoting the project number within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** IDB procurement notices dataset (IDB open data, CC BY 4.0), notices of type GENERAL

**Verdict: PARTIAL.** fails: hit rate (14%, 95% interval 7.8% to 23% (lower end must reach 10%))

| | |
|---|---|
| Signals | 84 in the file, 81 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 14%: 11 of 81 (95% interval 7.8% to 23%) |
| Baseline 1: same organisations, random days away from the signal's own window | 30% (organisation level; after the signal: 39%; n=49) |
| Baseline 2: matched organisations without the signal | 10% (33 control organisations) |
| Same organisations, same length of time just before the signal | 22% |
| Lift over random days | 1.29 (95% interval 0.75 to 2.22) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 3.33 (95% interval 1.26 to 8.82) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 27 codes ever seen in a notice |
| Lead time (signal to tender) | median 179.0 days; middle half 104.0 to 240.5; 91% at least 30 days ahead (n=11) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the first medical or laboratory equipment tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 81 | 7.4% (6) | n/a (0 of 0) | 1.47 |
| balanced | 365 | 81 | 14% (11) | n/a (0 of 0) | 1.29 |
| wide | 730 | 73 | 18% (13) | n/a (0 of 0) | 1.06 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 81 scoreable signals (need 30)
- FAIL **hit rate**: 14%, 95% interval 7.8% to 23% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 27 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.29 (95% interval 0.75 to 2.22) over a baseline of 30%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 179.0 days (need 30)
- PASS **holds after the cut date**: cut 2021-10-21: before 14% (8 of 57), after 12% (3 of 24)

## Leakage
- Signals with any linked tender: 27. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (9.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 27; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2021-10-21: before 14% (8 of 57), after 12% (3 of 24). Holds.

## Organisations
- 57 organisations in the signals, 24 found as buyers in the corpus (23 exact name, 0 by name inside name, 1 by key words, 0 by national id); 33 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2012-09-28: SECRETARIA DE SALUD, General procurement notice, no works or goods call yet: Iniciativa Salud Mesoamerica 2015 - Honduras (HO-G1001). [source](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%2224389%22%7D)  
  **Predicted** If an IDB-financed Health or Science and Technology project publishes its first general procurement notice and no works or goods notice quoting the project number exists yet, expect a goods notice for medical or laboratory equipment quoting the project number within 365 days. Window closes 2013-09-28.  
  **Happened** 2012-11-15, 48 days later: SECRETARIA DE SALUD, Adquisición de equipamiento para clínicas beneficiadas con el Proyecto Salud Mesoamérica 2015. [idb:24390](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%2224390%22%7D)
- **Saw** 2013-06-04: MINISTERIO DE SALUD, General procurement notice, no works or goods call yet: Improved access to health services in Bolivia (BO-L1078). [source](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%2216986%22%7D)  
  **Predicted** If an IDB-financed Health or Science and Technology project publishes its first general procurement notice and no works or goods notice quoting the project number exists yet, expect a goods notice for medical or laboratory equipment quoting the project number within 365 days. Window closes 2014-06-04.  
  **Happened** 2013-09-12, 100 days later: MINISTERIO DE SALUD, Provisión de Central de Gases Medicinales para el Hospital El Alto Norte. [idb:16470](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%2216470%22%7D)
- **Saw** 2017-04-04: MINISTERIO DE SALUD PUBLICA Y ASISTENCIA SOCIAL, General procurement notice, no works or goods call yet: Mesoamerican Health Facility 2015 - Guatemala Second Individual Operation (GU-G1002). [source](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%224332%22%7D)  
  **Predicted** If an IDB-financed Health or Science and Technology project publishes its first general procurement notice and no works or goods notice quoting the project number exists yet, expect a goods notice for medical or laboratory equipment quoting the project number within 365 days. Window closes 2018-04-04.  
  **Happened** 2017-11-10, 220 days later: MINISTERIO DE SALUD PUBLICA Y ASISTENCIA SOCIAL, Adquisición de Equipo Médico e Insumos para Atención de Emergencias Obstétricas, Neonatales y Pruebas Rápidas; Atención Infantil y Prenatal, El Parto, CAPs; En Huehuetenango, San Marcos, El Quiche y Sololá . [idb:3338](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%223338%22%7D)
- **Saw** 2018-09-13: MINISTERIO DE SALUD, General procurement notice, no works or goods call yet: Integrated Health Program II (ES-L1095). [source](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%222039%22%7D)  
  **Predicted** If an IDB-financed Health or Science and Technology project publishes its first general procurement notice and no works or goods notice quoting the project number exists yet, expect a goods notice for medical or laboratory equipment quoting the project number within 365 days. Window closes 2019-09-13.  
  **Happened** 2019-06-25, 285 days later: MINISTERIO DE SALUD, ADQUISICIÓN DE SUMINISTRO E INSTALACIÓN DE EQUIPOS ODONTOLÓGICOS PARA ESTABLECIMIENTOS DE SALUD BENEFICIADOS CON PRIDES II. [idb:909](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%22909%22%7D)
- **Saw** 2020-09-28: MINISTERIO DE SALUD, General procurement notice, no works or goods call yet: Immediate Public Health Response Project en the context of the COVID-19 Pandemic to contain, control and mitigate its effect in health service provision in Argentina (AR-L1326). [source](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%2221525%22%7D)  
  **Predicted** If an IDB-financed Health or Science and Technology project publishes its first general procurement notice and no works or goods notice quoting the project number exists yet, expect a goods notice for medical or laboratory equipment quoting the project number within 365 days. Window closes 2021-09-28.  
  **Happened** 2021-03-26, 179 days later: MINISTERIO DE SALUD, Adquisición Kit PCR SARS - CoV-2. [idb:26042](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%2226042%22%7D)

Signals with no tender (false alarms): 2013-11-26 MINISTERIO DE CIENCIA TECNOLOGIA E INNOVACION (AR-L1252); 2014-05-27 SECRETARIA DE ESTADO EN EL DESPACHO DE SALUD (HO-L1090); 2015-11-13 IDB project RG-T2530 (Regional) (RG-T2530).

Corpus: 4,720,359 notices (2,120,847 calls), 2010-08-23 to 2026-11-05; plus lab/corpus_extra/w4df-idb-medlab-notices.jsonl (396 tenders). Thresholds: lab/bench.py, top of file.

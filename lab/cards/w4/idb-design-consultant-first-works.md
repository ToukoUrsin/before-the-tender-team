# PROVEN: IDB: the project hires a design or studies consultant, then the first works tender of the project

**Idea.** When an IDB-financed project advertises a consulting assignment for design, feasibility or engineering studies and has not tendered works yet, the first works tender quoting the project number follows within two years.
**Rule.** If an IDB-financed project publishes its first consulting notice for design, feasibility or engineering studies and no works notice quoting the project number exists yet, expect a specific procurement notice for works quoting the project number within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** IDB procurement notices dataset (IDB open data, CC BY 4.0), consulting notices

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 427 in the file, 390 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 15%: 57 of 390 (95% interval 11% to 18%) |
| Baseline 1: same organisations, random days away from the signal's own window | 12% (organisation level; after the signal: 23%; n=387) |
| Baseline 2: matched organisations without the signal | 20% (160 control organisations) |
| Same organisations, same length of time just before the signal | 10% |
| Lift over random days | 1.92 (95% interval 1.38 to 2.66) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.15 (95% interval 0.86 to 1.53) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 293 of 390 codes ever seen in a notice |
| Lead time (signal to tender) | median 278.0 days; middle half 175.0 to 465.0; 93% at least 30 days ahead (n=57) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the first works tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 412 | 9.2% (38) | n/a (0 of 0) | 1.40 |
| balanced | 730 | 390 | 15% (57) | n/a (0 of 0) | 1.92 |
| wide | 1095 | 369 | 19% (70) | n/a (0 of 0) | 2.05 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 390 scoreable signals (need 30)
- PASS **hit rate**: 15%, 95% interval 11% to 18% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 93 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.92 (95% interval 1.38 to 2.66) over a baseline of 12%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 278.0 days (need 30)
- PASS **holds after the cut date**: cut 2020-04-28: before 14% (39 of 273), after 15% (18 of 117)

## Leakage
- Signals with any linked tender: 93. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 390; already in a notice on or before the signal date: 293; only ever in awards, direct awards or prior notices (no call): 297.

## Out of time
- cut 2020-04-28: before 14% (39 of 273), after 15% (18 of 117). Holds.

## Organisations
- 347 organisations in the signals, 344 found as buyers in the corpus (344 exact name, 0 by name inside name, 0 by key words, 0 by national id); 3 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2012-09-07: BARBADOS WATER AUTHORITY, Consulting notice for design or studies, no works call yet: Design/ Build of Seventy- five (75) “Non-Moving” Parts Production Meter Installations (BA-L1015). [source](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%2222377%22%7D)  
  **Predicted** If an IDB-financed project publishes its first consulting notice for design, feasibility or engineering studies and no works notice quoting the project number exists yet, expect a specific procurement notice for works quoting the project number within 730 days. Window closes 2014-09-07.  
  **Happened** 2013-12-16, 465 days later: BARBADOS WATER AUTHORITY, The Replacement of approximately 37 Kilometres of Water Mains. [idb:22390](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%2222390%22%7D)
- **Saw** 2013-03-06: SECRETARIA DE ESTADO EN EL DESPACHO DE SEGURIDAD, Consulting notice for design or studies, no works call yet: Elaboración de diseños de las instalaciones del Instituto Tecnológico Policial (ITP) (HO-L1063). [source](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%2224483%22%7D)  
  **Predicted** If an IDB-financed project publishes its first consulting notice for design, feasibility or engineering studies and no works notice quoting the project number exists yet, expect a specific procurement notice for works quoting the project number within 730 days. Window closes 2015-03-06.  
  **Happened** 2014-08-15, 527 days later: SECRETARIA DE ESTADO EN EL DESPACHO DE SEGURIDAD, Contratación de Obras de Construcción y Remodelación de las Instalaciones del. [idb:9599](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%229599%22%7D)
- **Saw** 2014-12-08: ADMINISTRADORA BOLIVIANA DE CARRETERAS, Consulting notice for design or studies, no works call yet: REVISIÓN, COMPLEMENTACIÓN Y VALIDACIÓN DEL DISEÑO FINAL Y SUPERVISIÓN TÉCNICA (BO-L1095). [source](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%228917%22%7D)  
  **Predicted** If an IDB-financed project publishes its first consulting notice for design, feasibility or engineering studies and no works notice quoting the project number exists yet, expect a specific procurement notice for works quoting the project number within 730 days. Window closes 2016-12-07.  
  **Happened** 2015-03-09, 91 days later: ADMINISTRADORA BOLIVIANA DE CARRETERAS, Construcción Carretera Nazacara – Hito IV, Tramo II:San Andrés de Machaca – Sa. [idb:8560](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%228560%22%7D)
- **Saw** 2022-02-28: MINISTERIO DE VIVIENDA, CIUDAD Y TERRITORIO, Consulting notice for design or studies, no works call yet: REALIZAR LA INTERVENTORÍA TÉCNICA, JURÍDICA, FINANCIERA, AMBIENTAL, SOCIAL Y ADMINISTRATIVA DEL PROYECTO: DISEÑOS DE INGENIERÍA DE DETALLE Y LA CONSTRUCCIÓN DE LAS OBRAS CONTEMPLADAS EN EL PLAN DE CHOQUE (FASE III) DEL P (CO-L1242). [source](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%2228123%22%7D)  
  **Predicted** If an IDB-financed project publishes its first consulting notice for design, feasibility or engineering studies and no works notice quoting the project number exists yet, expect a specific procurement notice for works quoting the project number within 730 days. Window closes 2024-02-28.  
  **Happened** 2022-08-22, 175 days later: MINISTERIO DE VIVIENDA, CIUDAD Y TERRITORIO, CONTRATO DE OBRA PARA LA AMPLIACIÓN Y OPTIMIZACIÓN DE LOS SISTEMAS DE AGUA POTABLE DE FONSECA. [idb:29212](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%2229212%22%7D)
- **Saw** 2024-04-13: SECRETARIA DESARROLLO COMUNITARIO AGUA Y SANAMIENTO, Consulting notice for design or studies, no works call yet: Diseño de obras nuevas y mejoras de los sistemas de agua potable de Cayo Bonacca, más nueve comunidades y de los sistemas de saneamiento en Cayo Bonacca más dos comunidades, del Municipio de Guanaja, Departamento de Isla (HO-L1213). [source](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%2232776%22%7D)  
  **Predicted** If an IDB-financed project publishes its first consulting notice for design, feasibility or engineering studies and no works notice quoting the project number exists yet, expect a specific procurement notice for works quoting the project number within 730 days. Window closes 2026-04-13.  
  **Happened** 2025-01-16, 278 days later: SECRETARIA DESARROLLO COMUNITARIO AGUA Y SANAMIENTO, Solicitud de Ofertas (SDO) para la contratación de la Obra de la Línea de Impulsión SANAA Barrios. . [idb:34684](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%2234684%22%7D)

Signals with no tender (false alarms): 2015-09-19 INSTITUTO NACIONAL DE ELECTRICIDAD Y ENERGIAS LIMPIAS (ME-X1011); 2012-05-21 SECRETARIA DE SALUD (HO-L1059); 2017-05-19 IDB project ES-T1247 (El Salvador) (ES-T1247).

Corpus: 4,720,359 notices (2,120,847 calls), 2010-02-26 to 2026-11-26; plus lab/corpus_extra/w4df-idb-notices.jsonl (29624 tenders). Thresholds: lab/bench.py, top of file.

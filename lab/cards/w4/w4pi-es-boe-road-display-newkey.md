# PROVEN: Spain: state road project put on public display in the official gazette (project key not yet seen in any tender)

**Idea.** When the road directorate puts a project design on public display in the BOE, the works tender that quotes the same project key follows, typically one to three years later.
**Rule.** If a BOE section V-B notice puts a state road project on public display (información pública / aprobación provisional) and prints its project key (Clave), and no tender notice quoting that key has been published before the notice day (TED or BOE section V-A, 2021 onwards), expect a tender quoting the same key (the works contract or its supervision contract) within 1095 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Boletín Oficial del Estado, section V-B (open data API, daily summaries)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 246 in the file, 144 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 35%: 51 of 144 (95% interval 28% to 44%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 100% (5 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 1.00 (95% interval 0.99 to 1.01) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 66 codes ever seen in a notice |
| Lead time (signal to tender) | median 471.0 days; middle half 300.5 to 782.5; 100% at least 30 days ahead (n=51) |
| Real tenders in scope | 2036; caught 122 (6.0%); missed 1914 |
| Of those in Viran's dataset | 2 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 730 | 184 | 22% (41) | 3.9% (80 of 2036) | 1.00 |
| balanced | 1095 | 144 | 35% (51) | 6.0% (122 of 2036) | n/a |
| wide | 1460 | 89 | 39% (35) | 6.3% (128 of 2036) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 144 scoreable signals (need 30)
- PASS **hit rate**: 35%, 95% interval 28% to 44% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 65 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 471.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-02-21: before 37% (37 of 101), after 33% (14 of 43)

## Leakage
- Signals with any linked tender: 65. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 66; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 1.

## Out of time
- cut 2023-02-21: before 37% (37 of 101), after 33% (14 of 43). Holds.

## Organisations
- 19 organisations in the signals, 19 found as buyers in the corpus (0 exact name, 0 by name inside name, 0 by key words, 19 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-06-01: Dirección General de Carreteras, Anuncio de la Demarcación de Carreteras del Estado en Castilla y León Occidental sobre resolución de la Dirección General de Carreteras por la que se aprueba provisionalmente el proyecto de construcción "Autovia del Duero A-11. Conexión de la Autovía con la Carretera N-122 en las (12-BU-4300.A). [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2022-17448)  
  **Predicted** If a BOE section V-B notice puts a state road project on public display (información pública / aprobación provisional) and prints its project key (Clave), and no tender notice quoting that key has been published before the notice day (TED or BOE section V-A, 2021 onwards), expect a tender quoting the same key (the works contract or its supervision contract) within 1095 days. Window closes 2025-05-31.  
  **Happened** 2023-01-04, 217 days later: Dirección General de Carreteras, 12-BU-4300.A; 54.1015/22 Autovía del Duero (A-11). Conexión de la Autovía con la Carretera N-122 en las proximidades de Castrillo de la Vega.. Provincia de Burgos. Expediente: 654220943000.. [boe:BOE-B-2023-274](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2023-274)
- **Saw** 2022-07-20: Dirección General de Carreteras, Anuncio de la Demarcación de Carreteras del Estado en la Comunidad Valenciana sobre aprobación provisional del proyecto de trazado y orden de incoación del expediente de información pública del proyecto: "Proyecto Complementario Nº 1 de la obra Terminación de las obras de la carr (23-A-3500.TF.1). [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2022-23405)  
  **Predicted** If a BOE section V-B notice puts a state road project on public display (información pública / aprobación provisional) and prints its project key (Clave), and no tender notice quoting that key has been published before the notice day (TED or BOE section V-A, 2021 onwards), expect a tender quoting the same key (the works contract or its supervision contract) within 1095 days. Window closes 2025-07-19.  
  **Happened** 2023-11-03, 471 days later: Dirección General de Carreteras, 23-A-3500.TF.1; 54.584/23 Proyecto de Construcción del Complementario nº 1 de la Obra: Terminación de las Obras de la Carretera N-332. Tramo: Variante de Benissa. Provincia de Alicante.. [ted:667049-2023](https://ted.europa.eu/en/notice/-/detail/667049-2023)
- **Saw** 2022-07-30: Dirección General de Carreteras, Anuncio de la Demarcación de Carreteras del Estado en Cantabria por el que se publica la aprobación provisional y se ordena la incoación del expediente de Información Pública del Proyecto de Construcción: AUTOVÍA A-67. AMPLIACIÓN DE CAPACIDAD. TRAMO POLANCO-SANTANDER. Clave del P (14-S-6050). [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2022-24060)  
  **Predicted** If a BOE section V-B notice puts a state road project on public display (información pública / aprobación provisional) and prints its project key (Clave), and no tender notice quoting that key has been published before the notice day (TED or BOE section V-A, 2021 onwards), expect a tender quoting the same key (the works contract or its supervision contract) within 1095 days. Window closes 2025-07-29.  
  **Happened** 2023-05-26, 300 days later: Dirección General de Carreteras, 14-S-6050; 54.317/23 Autovía A-67. Ampliación de capacidad. Tramos: Polanco-Santander. Provincia Cantabria.. [ted:313819-2023](https://ted.europa.eu/en/notice/-/detail/313819-2023)
- **Saw** 2023-07-13: Dirección General de Carreteras, Anuncio de la Demarcación de Carreteras del Estado en Cataluña sobre sometimiento a Información Pública del Proyecto de Trazado: "Mejora de la seguridad vial. Carril de peatones y bicicletas en las carreteras N-340 y N-340a y apantallamiento acústico en la autovía A-7. Tramo: Tar (33-T-3990). [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2023-21529)  
  **Predicted** If a BOE section V-B notice puts a state road project on public display (información pública / aprobación provisional) and prints its project key (Clave), and no tender notice quoting that key has been published before the notice day (TED or BOE section V-A, 2021 onwards), expect a tender quoting the same key (the works contract or its supervision contract) within 1095 days. Window closes 2026-07-12.  
  **Happened** 2025-08-29, 778 days later: Dirección General de Carreteras, 30.689/25; AC-506/25 Consultoría y asistencia técnica para el control y vigilancia de la obra: 33-T-3990. Provincia de Tarragona.. [ted:565833-2025](https://ted.europa.eu/en/notice/-/detail/565833-2025)
- **Saw** 2023-11-23: Dirección General de Carreteras, Anuncio de la Demarcación de Carreteras del Estado en Galicia por el que se publica la Resolución del Ministerio de Transportes, Movilidad y Agenda Urbana por la que se aprueba provisionalmente y se ordena la incoación del expediente de Información Pública del proyecto de constru (39-LC-7710). [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2023-34927)  
  **Predicted** If a BOE section V-B notice puts a state road project on public display (información pública / aprobación provisional) and prints its project key (Clave), and no tender notice quoting that key has been published before the notice day (TED or BOE section V-A, 2021 onwards), expect a tender quoting the same key (the works contract or its supervision contract) within 1095 days. Window closes 2026-11-22.  
  **Happened** 2026-05-07, 896 days later: Dirección General de Carreteras, OB-LC-26004 (39-LC-7710); 54.338/26 Integración ambiental de la Avenida Alfonso Molina Provincia A Coruña. Expediente: B54261526004.. [boe:BOE-B-2026-14419](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2026-14419)

Signals with no tender (false alarms): 2021-02-16 Dirección General de Carreteras (43-GR-3750.M2); 2022-03-17 Dirección General de Carreteras (T2/12-CU-4060); 2023-01-19 Dirección General de Carreteras (39-L-3800).
Tenders with no signal (misses): [ted:820739-2026](https://ted.europa.eu/en/notice/-/detail/820739-2026) 2026-11-26; [boe:BOE-B-2026-38158](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2026-38158) 2026-11-20; [ted:801582-2026](https://ted.europa.eu/en/notice/-/detail/801582-2026) 2026-11-18.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4pi-es-boe-va-infra.jsonl (16372 tenders). Thresholds: lab/bench.py, top of file.

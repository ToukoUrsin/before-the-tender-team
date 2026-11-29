# PARTIAL: Spain: state road project put on public display in the official gazette (project key) (tender side: TED + national platform PLACSP)

**Idea.** When the road directorate puts a project design on public display in the BOE, the works tender that quotes the same project key follows, typically one to three years later.
**Rule.** If a BOE section V-B notice puts a state road project on public display (información pública / aprobación provisional) and prints its project key (Clave), expect a tender quoting the same key (the works contract or its supervision contract) within 1095 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Boletín Oficial del Estado, section V-B (open data API, daily summaries)

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (12 of 78 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)); fails: signal really ahead of the tender (15% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 259 in the file, 146 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 36%: 52 of 146 (95% interval 28% to 44%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 100% (5 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 1.00 (95% interval 0.99 to 1.01) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 13 of 79 codes ever seen in a notice |
| Lead time (signal to tender) | median 446.5 days; middle half 298.8 to 780.2; 100% at least 30 days ahead (n=52) |
| Real tenders in scope | 2346; caught 150 (6.4%); missed 2196 |
| Of those in Viran's dataset | 2 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 730 | 190 | 22% (42) | 4.4% (103 of 2346) | 1.00 |
| balanced | 1095 | 146 | 36% (52) | 6.4% (150 of 2346) | n/a |
| wide | 1460 | 89 | 40% (36) | 6.7% (158 of 2346) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 146 scoreable signals (need 30)
- PASS **hit rate**: 36%, 95% interval 28% to 44% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 12 of 78 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 15% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 446.5 days (need 30)
- PASS **holds after the cut date**: cut 2023-02-23: before 37% (38 of 102), after 32% (14 of 44)

## Leakage
- Signals with any linked tender: 78. Tender on or before the signal (and none after): 12. Same procedure as the signal: 0. Share not ahead: 15%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 79; already in a notice on or before the signal date: 13; only ever in awards, direct awards or prior notices (no call): 1.

## Out of time
- cut 2023-02-23: before 37% (38 of 102), after 32% (14 of 44). Holds.

## Organisations
- 19 organisations in the signals, 19 found as buyers in the corpus (0 exact name, 0 by name inside name, 0 by key words, 19 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-06-01: Dirección General de Carreteras, Anuncio de la Demarcación de Carreteras del Estado en Castilla y León Occidental sobre resolución de la Dirección General de Carreteras por la que se aprueba provisionalmente el proyecto de construcción "Autovia del Duero A-11. Conexión de la Autovía con la Carretera N-122 en las (12-BU-4300.A). [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2022-17448)  
  **Predicted** If a BOE section V-B notice puts a state road project on public display (información pública / aprobación provisional) and prints its project key (Clave), expect a tender quoting the same key (the works contract or its supervision contract) within 1095 days. Window closes 2025-05-31.  
  **Happened** 2023-01-04, 217 days later: Dirección General de Carreteras, 12-BU-4300.A; 54.1015/22 Autovía del Duero (A-11). Conexión de la Autovía con la Carretera N-122 en las proximidades de Castrillo de la Vega.. Provincia de Burgos.. [ted:6636-2023](https://ted.europa.eu/en/notice/-/detail/6636-2023)
- **Saw** 2022-08-04: Dirección General de Carreteras, Anuncio de la Demarcación de Carreteras del Estado en Andalucía Occidental por el que somete a información pública a los efectos de expropiaciones la aprobación provisional del Proyecto de Construcción "Reforma del Enlace de la Autovía del Sur (A 4) con la SE-20 (P.K. 0)". Clave: (25-SE-5100). [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2022-24426)  
  **Predicted** If a BOE section V-B notice puts a state road project on public display (información pública / aprobación provisional) and prints its project key (Clave), expect a tender quoting the same key (the works contract or its supervision contract) within 1095 days. Window closes 2025-08-03.  
  **Happened** 2023-10-02, 424 days later: Dirección General de Carreteras, 25-SE-5100; 54.517/23 Reforma del enlace de la Autovía del Sur(A-4) con la SE-20 (P.K. 0). Provincia Sevilla. [ted:590292-2023](https://ted.europa.eu/en/notice/-/detail/590292-2023)
- **Saw** 2023-03-06: Dirección General de Carreteras, Anuncio de la Demarcación de Carreteras del Estado en Andalucía Oriental por el que se publica la resolución de la Dirección General de Carreteras por la que se aprueba provisionalmente, y se ordena la incoación de un trámite de información pública del Proyecto de Trazado "Humani (33-AL-4870). [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2023-6597)  
  **Predicted** If a BOE section V-B notice puts a state road project on public display (información pública / aprobación provisional) and prints its project key (Clave), expect a tender quoting the same key (the works contract or its supervision contract) within 1095 days. Window closes 2026-03-05.  
  **Happened** 2023-12-26, 295 days later: Dirección General de Carreteras, 33-AL-4870; 54.958/23. Ejecución de las obras del proyecto: “Humanización de la Travesía de Balanegra. N-340a. PP.KK. 398+350 al 399+800. Provincia de Almería. Plan de Recuperación, Transformación y Resiliencia, Next Generation EU.. [placsp:S2817015G:C54230448700](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=qvU8%2Flt2ULB4zIRvjBVCSw%3D%3D)
- **Saw** 2023-07-13: Dirección General de Carreteras, Anuncio de la Demarcación de Carreteras del Estado en Cataluña sobre sometimiento a Información Pública del Proyecto de Trazado: "Mejora de la seguridad vial. Carril de peatones y bicicletas en las carreteras N-340 y N-340a y apantallamiento acústico en la autovía A-7. Tramo: Tar (33-T-3990). [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2023-21529)  
  **Predicted** If a BOE section V-B notice puts a state road project on public display (información pública / aprobación provisional) and prints its project key (Clave), expect a tender quoting the same key (the works contract or its supervision contract) within 1095 days. Window closes 2026-07-12.  
  **Happened** 2025-08-29, 778 days later: Dirección General de Carreteras, 30.689/25; AC-506/25 Consultoría y asistencia técnica para el control y vigilancia de la obra: 33-T-3990. Provincia de Tarragona.. [ted:565833-2025](https://ted.europa.eu/en/notice/-/detail/565833-2025)
- **Saw** 2023-07-19: Dirección General de Carreteras, Anuncio de la Demarcación de Carreteras del Estado en Cataluña sobre sometimiento a Información Pública del Proyecto de Trazado: "Pasarela peatonal sobe Autovía A-2, p.k. 487+000, entre los términos municipales de El Palau d’Anglesola y Mollerusa. Provincia de Lleida" de clave: 3 (33-L-4340). [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2023-22025)  
  **Predicted** If a BOE section V-B notice puts a state road project on public display (información pública / aprobación provisional) and prints its project key (Clave), expect a tender quoting the same key (the works contract or its supervision contract) within 1095 days. Window closes 2026-07-18.  
  **Happened** 2025-12-18, 883 days later: Dirección General de Carreteras, 33-L-4340; 54.1083/25 Pasarela peatonal sobre Autovía A-2, p.k. 487+000, entre los términos municipales de El Palau D’Anglesola y Mollerusa. Provincia de Lleida. [placsp:S2817015G:C54252543400](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=CnDKuT0xN59rSd8H4b2soA%3D%3D)

Signals with no tender (false alarms): 2021-02-16 Dirección General de Carreteras (43-GR-3750.M2); 2022-03-17 Dirección General de Carreteras (T2/12-CU-4060); 2023-01-26 Dirección General de Carreteras (33-OR-5350).
Tenders with no signal (misses): [ted:820739-2026](https://ted.europa.eu/en/notice/-/detail/820739-2026) 2026-11-26; [placsp:S2817015G:C51260826003](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=9c1b%2F3Vuj6jua%2Fi14w%2FPLA%3D%3D) 2026-11-24; [boe:BOE-B-2026-38158](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2026-38158) 2026-11-20.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4pi-es-boe-va-placsp-infra.jsonl (21407 tenders). Thresholds: lab/bench.py, top of file.

# PROVEN: Spain: rail expropriation notices (owners called, payments) for a named project (tender side: TED + national platform PLACSP)

**Idea.** Before ADIF can build, it must publish the project and the list of land it needs in the BOE; the works tender for the same named project follows.
**Rule.** If a BOE notice calls owners for expropriation records or payment for a named ADIF construction project, expect its works tender naming the same project within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Boletín Oficial del Estado, section V-B (open data API, daily summaries)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 214 in the file, 193 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 21%: 40 of 193 (95% interval 16% to 27%) |
| Baseline 1: same organisations, random days away from the signal's own window | 5.7% (organisation level; after the signal: 21%; n=193) |
| Baseline 2: matched organisations without the signal | 0% (5 control organisations) |
| Same organisations, same length of time just before the signal | 39% |
| Lift over random days | 3.54 (95% interval 1.89 to 6.61) |
| Lift over matched organisations | 81.00 (95% interval 5.02 to 1308.00) |
| Lead time (signal to tender) | median 87.0 days; middle half 55.5 to 191.0; 85% at least 30 days ahead (n=40) |
| Real tenders in scope | 1582; caught 54 (3.4%); missed 1528 |
| Of those in Viran's dataset | 1 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 214 | 14% (30) | 2.3% (37 of 1582) | 3.40 |
| balanced | 365 | 193 | 21% (40) | 3.4% (54 of 1582) | 3.54 |
| wide | 730 | 104 | 18% (19) | 4.3% (68 of 1582) | 0.89 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 193 scoreable signals (need 30)
- PASS **hit rate**: 21%, 95% interval 16% to 27% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.54 (95% interval 1.89 to 6.61) over a baseline of 5.7%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 81.00 (95% interval 5.02 to 1308.00) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 87.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-03-21: before 21% (29 of 135), after 19% (11 of 58)

## Leakage
- Signals with any linked tender: 50. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-03-21: before 21% (29 of 135), after 19% (11 of 58). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-07-06: Administrador de Infraestructuras Ferroviarias, Adaptación del Proyecto de ejecución de un apeadero de cercanías en La Tenería (Pinto). [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2023-20644)  
  **Predicted** If a BOE notice calls owners for expropriation records or payment for a named ADIF construction project, expect its works tender naming the same project within 365 days. Window closes 2024-07-05.  
  **Happened** 2023-07-28, 22 days later: ADMINISTRADOR DE INFRAESTRUCTURAS FERROVIARIAS, OBRAS DE EJECUCIÓN DEL PROYECTO: ADAPTACIÓN DEL PROYECTO DE EJECUCIÓN DE UN APEADERO DE CERCANÍAS EN LA TENERÍA (PINTO).. [ted:459411-2023](https://ted.europa.eu/en/notice/-/detail/459411-2023)
- **Saw** 2023-09-25: Administrador de Infraestructuras Ferroviarias, Proyecto de Construcción de Plataforma de Alta Velocidad. Conexión Murcia-Cartagena. Tramo: Torre Pacheco-Cartagena. [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2023-27591)  
  **Predicted** If a BOE notice calls owners for expropriation records or payment for a named ADIF construction project, expect its works tender naming the same project within 365 days. Window closes 2024-09-24.  
  **Happened** 2024-07-15, 294 days later: ADIF-AltaVelocidad, Ejecución de las obras del Proyecto de construcción de plataforma de Alta Velocidad. Conexión Murcia-Cartagena. Tramo: Torre Pacheco-Cartagena.. [ted:420715-2024](https://ted.europa.eu/en/notice/-/detail/420715-2024)
- **Saw** 2024-08-26: Administrador de Infraestructuras Ferroviarias, Proyecto de tratamiento de la plataforma en la estación de San Juan del Puerto PP.KK. 96+400 - 96+800 de la línea Bif. Naranjos - Huelva (Línea 440). [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2024-30119)  
  **Predicted** If a BOE notice calls owners for expropriation records or payment for a named ADIF construction project, expect its works tender naming the same project within 365 days. Window closes 2025-08-26.  
  **Happened** 2024-11-19, 85 days later: ADIF, Ejecución de las obras del proyecto de tratamiento de la plataforma en la estación de San Juan del Puerto pp.kk. 96+400 - 96+800 de la línea bifurcación. Naranjos – Huelva (línea 440). [placsp:Q2801660H:3.24/27507.0264](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=Pc%2FqU5q2nC99PLkba5eRog%3D%3D)
- **Saw** 2025-01-13: Administrador de Infraestructuras Ferroviarias, Proyecto Constructivo de supresión del paso a nivel del P.K. 395/420 de la línea Palencia - A Coruña. T.M. de Sarria (Lugo). [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2025-772)  
  **Predicted** If a BOE notice calls owners for expropriation records or payment for a named ADIF construction project, expect its works tender naming the same project within 365 days. Window closes 2026-01-13.  
  **Happened** 2025-07-23, 191 days later: ADIF, Ejecución de las obras de los proyectos constructivos de supresión de los pasos a nivel de los puntos kilométricos 393/072, 393/993, 394/849 y 395/420 de la línea Palencia-A Coruña. Término municipal de Sarria ( Lugo).. [placsp:Q2801660H:3.25/27507.0049](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=B83SvP%2BTo5qopEMYCmrbmw%3D%3D)
- **Saw** 2025-01-16: Administrador de Infraestructuras Ferroviarias, Proyecto de Tratamiento y Consolidación de la Trinchera situada entre los PP.KK. 7+040 a 8+492. Línea Castellbisbal - Agujas Rubí – Mollet-Sant Fost. [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2025-1091)  
  **Predicted** If a BOE notice calls owners for expropriation records or payment for a named ADIF construction project, expect its works tender naming the same project within 365 days. Window closes 2026-01-16.  
  **Happened** 2025-03-11, 54 days later: ADIF, Obras de ejecución del proyecto de tratamiento y consolidación de la trinchera situada entre los PP.KK. 7+040 a 8+492. Línea: Castellbisbal- Agujas Rubí-Mollet-Sant Fost. [placsp:Q2801660H:3.24/27108.0201](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=VIrcXgezLMEzjChw4z%2FXvw%3D%3D)

Signals with no tender (false alarms): 2021-01-27 Administrador de Infraestructuras Ferroviarias; 2024-04-15 Administrador de Infraestructuras Ferroviarias; 2025-02-27 Administrador de Infraestructuras Ferroviarias.
Tenders with no signal (misses): [ted:827832-2026](https://ted.europa.eu/en/notice/-/detail/827832-2026) 2026-11-27; [placsp:Q2802152E:3.26/20810.0115](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=kxl%2Bb8ZvbyMXhk1FZxEyvw%3D%3D) 2026-11-27; [placsp:Q2802152E:3.26/20810.0065](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=0eotL2mdXm5rSd8H4b2soA%3D%3D) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-12 to 2026-11-27; plus lab/corpus_extra/w4pi-es-placsp-works.jsonl (1851 tenders). Thresholds: lab/bench.py, top of file.

# PROVEN: Spain: rail project put on public display for land occupation in the official gazette (named project) (tender side: TED + national platform PLACSP)

**Idea.** Before ADIF can build, it must publish the project and the list of land it needs in the BOE; the works tender for the same named project follows.
**Rule.** If ADIF or ADIF Alta Velocidad puts a named construction project on public display in the BOE for the declaration of need of occupation, expect its works tender naming the same project (the distinctive words of the project name, in the same order and the same section, in the tender title) within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Boletín Oficial del Estado, section V-B (open data API, daily summaries)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 530 in the file, 436 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 41%: 177 of 436 (95% interval 36% to 45%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.4% (organisation level; after the signal: 40%; n=357) |
| Baseline 2: matched organisations without the signal | 0% (5 control organisations) |
| Same organisations, same length of time just before the signal | 2.3% |
| Lift over random days | 5.30 (95% interval 3.61 to 7.77) |
| Lift over matched organisations | 355.00 (95% interval 22.19 to 5680.01) |
| Lead time (signal to tender) | median 311.0 days; middle half 169.0 to 478.0; 97% at least 30 days ahead (n=177) |
| Real tenders in scope | 1589; caught 228 (14%); missed 1361 |
| Of those in Viran's dataset | 1 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 513 | 23% (116) | 8.2% (131 of 1589) | 4.16 |
| balanced | 730 | 436 | 41% (177) | 14% (228 of 1589) | 5.30 |
| wide | 1095 | 359 | 48% (171) | 17% (268 of 1589) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 436 scoreable signals (need 30)
- PASS **hit rate**: 41%, 95% interval 36% to 45% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 5.30 (95% interval 3.61 to 7.77) over a baseline of 7.4%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 355.00 (95% interval 22.19 to 5680.01) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 311.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-05-05: before 41% (126 of 305), after 39% (51 of 131)

## Leakage
- Signals with any linked tender: 236. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (1.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-05-05: before 41% (126 of 305), after 39% (51 of 131). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-07-03: Administrador de Infraestructuras Ferroviarias, Proyecto Básico de Plataforma de la Línea de Alta Velocidad Palencia-Aguilar de Campoo. Tramo: Osorno-Calahorra de Boedo. [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2021-32074)  
  **Predicted** If ADIF or ADIF Alta Velocidad puts a named construction project on public display in the BOE for the declaration of need of occupation, expect its works tender naming the same project (the distinctive words of the project name, in the same order and the same section, in the tender title) within 730 days. Window closes 2023-07-03.  
  **Happened** 2022-10-24, 478 days later: ADIF-ALTA VELOCIDAD, EJECUCIÓN DE LAS OBRAS DEL PROYECTO DE CONSTRUCCIÓN PLATAFORMA LÍNEA DE ALTA VELOCIDAD PALENCIA – AGUILAR DE CAMPOO. TRAMO: OSORNO - CALAHORRA DE BOEDO.. [ted:585988-2022](https://ted.europa.eu/en/notice/-/detail/585988-2022)
- **Saw** 2021-08-31: Administrador de Infraestructuras Ferroviarias, Proyecto Básico de la Ampliación de la Red de Cercanías de Madrid hasta Soto del Real. Fase 1. Infraestructura, Vía y Línea Aérea de Contacto. [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2021-36754)  
  **Predicted** If ADIF or ADIF Alta Velocidad puts a named construction project on public display in the BOE for the declaration of need of occupation, expect its works tender naming the same project (the distinctive words of the project name, in the same order and the same section, in the tender title) within 730 days. Window closes 2023-08-31.  
  **Happened** 2022-07-08, 311 days later: ADMINISTRADOR DE INFRAESTRUCTURAS FERROVIARIAS, EJECUCIÓN DE LAS OBRAS DEL PROYECTO DE CONSTRUCCIÓN DE LA AMPLIACIÓN DE LA RED DE CERCANÍAS DE MADRID HASTA SOTO DEL REAL. FASE 1. INFRAESTRUCTURA, VÍA Y LÍNEA AÉREA DE CONTACTO. [ted:366672-2022](https://ted.europa.eu/en/notice/-/detail/366672-2022)
- **Saw** 2022-01-18: Administrador de Infraestructuras Ferroviarias, Proyecto de Construcción para el incremento de capacidad del tramo: Nudo de Pinar de Las Rozas-Estación de Las Matas, en la línea Madrid-Hendaya. Vía y electrificación. [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2022-1349)  
  **Predicted** If ADIF or ADIF Alta Velocidad puts a named construction project on public display in the BOE for the declaration of need of occupation, expect its works tender naming the same project (the distinctive words of the project name, in the same order and the same section, in the tender title) within 730 days. Window closes 2024-01-18.  
  **Happened** 2022-07-06, 169 days later: ADMINISTRADOR DE INFRAESTRUCTURAS FERROVIARIAS, EJECUCION DE LAS OBRAS DEL PROYECTO DE CONSTRUCCION PARA EL INCREMENTO DE CAPACIDAD DEL TRAMO: NUDO PINAR DE LAS ROZAS-ESTACION DE LAS MATAS, EN LA LINEA MADRID-HENDAYA. VIA Y ELECTRIFICACION. [ted:363260-2022](https://ted.europa.eu/en/notice/-/detail/363260-2022)
- **Saw** 2022-05-19: Administrador de Infraestructuras Ferroviarias, Proyecto de Construcción de renovación integral de infraestructura y vía en el Tramo: Jabugo – PK 96+430, de la línea Zafra - Huelva.. [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2022-15654)  
  **Predicted** If ADIF or ADIF Alta Velocidad puts a named construction project on public display in the BOE for the declaration of need of occupation, expect its works tender naming the same project (the distinctive words of the project name, in the same order and the same section, in the tender title) within 730 days. Window closes 2024-05-18.  
  **Happened** 2022-08-02, 75 days later: ADMINISTRADOR DE INFRAESTRUCTURAS FERROVIARIAS, EJECUCIÓN DE LAS OBRAS DE RENOVACIÓN INTEGRAL DE INFRAESTRUCTURA Y VÍA. TRAMO: JABUGO-96+430. LÍNEA ZAFRA-HUELVA. [ted:419471-2022](https://ted.europa.eu/en/notice/-/detail/419471-2022)
- **Saw** 2024-09-10: Administrador de Infraestructuras Ferroviarias, Proyecto Constructivo de la Subestación Eléctrica de Tracción y Centros de Autotransformación Asociados del Tramo Ronda - Algeciras de la Línea Bobadilla - Algeciras. [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2024-31810)  
  **Predicted** If ADIF or ADIF Alta Velocidad puts a named construction project on public display in the BOE for the declaration of need of occupation, expect its works tender naming the same project (the distinctive words of the project name, in the same order and the same section, in the tender title) within 730 days. Window closes 2026-09-10.  
  **Happened** 2026-04-23, 590 days later: Administrador de Infraestructuras Ferroviarias, EJECUCIÓN DE LAS OBRAS Y REALIZACIÓN DEL MANTENIMIENTO DEL PROYECTO CONSTRUCTIVO DE LA SUBESTACIÓN ELÉCTRICA DE TRACCIÓN Y CENTROS DE AUTOTRANSFORMACIÓN ASOCIADOS DEL TRAMO RONDA-ALGECIRAS DE LA LÍNEA BOBADILLA-ALGECIRAS. [ted:278854-2026](https://ted.europa.eu/en/notice/-/detail/278854-2026)

Signals with no tender (false alarms): 2021-02-11 Administrador de Infraestructuras Ferroviarias; 2022-02-17 Administrador de Infraestructuras Ferroviarias; 2023-03-27 Administrador de Infraestructuras Ferroviarias.
Tenders with no signal (misses): [ted:827832-2026](https://ted.europa.eu/en/notice/-/detail/827832-2026) 2026-11-27; [placsp:Q2802152E:3.26/20810.0115](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=kxl%2Bb8ZvbyMXhk1FZxEyvw%3D%3D) 2026-11-27; [placsp:Q2802152E:3.26/20810.0065](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=0eotL2mdXm5rSd8H4b2soA%3D%3D) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-12 to 2026-11-27; plus lab/corpus_extra/w4pi-es-placsp-works.jsonl (1851 tenders). Thresholds: lab/bench.py, top of file.

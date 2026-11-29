# PARTIAL: Spain: preliminary market consultations on PLACSP, then a call on PLACSP or TED (same CPV group) (other only)

**Idea.** A Spanish contracting body that opens a preliminary market consultation on the national platform is writing a specification; its contract notice in the same CPV group follows. The consultation is not on TED.
**Rule.** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) in the same CPV group (first three digits) within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** PLACSP open data, syndication 1403 "Consultas preliminares de mercado" (ATOM, yearly zip files; reuse allowed with attribution)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.42 (95% interval 1.28 to 1.58) over a baseline of 49%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 1870 in the file, 541 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 70%: 376 of 541 (95% interval 66% to 73%) |
| Baseline 1: same organisations, random days away from the signal's own window | 49% (organisation level; after the signal: 70%; n=541) |
| Baseline 2: matched organisations without the signal | 32% (939 control organisations) |
| Same organisations, same length of time just before the signal | 48% |
| Lift over random days | 1.42 (95% interval 1.28 to 1.58) |
| Lift over matched organisations | 2.19 (95% interval 1.91 to 2.51) |
| Lead time (signal to tender) | median 106.0 days; middle half 46.8 to 193.8; 82% at least 30 days ahead (n=376) |
| Real tenders in scope | 174850; caught 2191 (1.2%); missed 172659 |
| Of those in Viran's dataset | 66 in scope, 1 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 634 | 51% (324) | 0.7% (1267 of 174850) | 1.36 |
| balanced | 365 | 541 | 70% (376) | 1.2% (2191 of 174850) | 1.42 |
| wide | 540 | 480 | 76% (366) | 1.6% (2824 of 174850) | 1.38 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 541 scoreable signals (need 30)
- PASS **hit rate**: 70%, 95% interval 66% to 73% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.42 (95% interval 1.28 to 1.58) over a baseline of 49%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.19 (95% interval 1.91 to 2.51) over a baseline of 32%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 106.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-09-24: before 72% (274 of 379), after 63% (102 of 162)

## Leakage
- Signals with any linked tender: 513. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 19 (5.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-09-24: before 72% (274 of 379), after 63% (102 of 162). Holds.

## Organisations
- 391 organisations in the signals, 391 found as buyers in the corpus (76 exact name, 0 by name inside name, 0 by key words, 315 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-05-26: Concejalía Delegada de Contratación del Ayuntamiento de Puerto del Rosario, SS 30/22 | I TRIATLÓN PUERTO DEL ROSARIO. El objeto de esta Consulta Preliminar del Mercado es recopilar la información necesaria para preparar una contratación pública en los próximos meses y que, a partir de los resultados de la consulta, La Concejalía de Deportes pueda contar con el conocimiento  (PLACSP-CPM-11932355). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=Bw6X0ahHceamq21uxhbaVQ%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) in the same CPV group (first three digits) within 365 days. Window closes 2023-05-26.  
  **Happened** 2022-07-11, 46 days later: Concejalía Delegada de Contratación del Ayuntamiento de Puerto del Rosario, Contrato administrativo especial para la autorización y explotación de varios sectores de surf en Playa Blanca. [placsp:10722709](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=1grFAM8Pu4%2FnSoTX3z%2F7wA%3D%3D)
- **Saw** 2023-07-20: Vicepresidencia de Institución Ferial de Cádiz IFECA, CPM 4/2023 | Preparación del contrato de servicios destinados a la organización y ejecución de las distintas ferias organizadas por C-IFECA (PLACSP-CPM-13114876). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=U0SBvlINJQ%2BopEMYCmrbmw%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) in the same CPV group (first three digits) within 365 days. Window closes 2024-07-19.  
  **Happened** 2023-11-03, 106 days later: Vicepresidencia de Institución Ferial de Cádiz IFECA, prestación del servicio de circo. [placsp:13645716](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=Q6kd7gEHfWcQyBAnWzHfCg%3D%3D)
- **Saw** 2023-09-26: Rectorado de la Universidad Rey Juan Carlos, 2023102 REPROGRAFÍA | Convocatoria de consultas preliminares del mercado para la contratación del Servicio integral de impresión y digitalización en la Universidad Rey Juan Carlos. (PLACSP-CPM-13413489). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=3g4yTEn8L30zjChw4z%2FXvw%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) in the same CPV group (first three digits) within 365 days. Window closes 2024-09-25.  
  **Happened** 2024-07-08, 286 days later: Rectorado de la Universidad Rey Juan Carlos, Suministro de dos impresoras 3D de resina, dos impresoras 3D de deposición de filamento, el material y piezas de repuesto correspondientes para cada tipo de impresora, así como un escáner 3D para el desarrollo de las piezas a imprimir para la Escuela de Ingeniería de Fuenlabrada de la Universidad Re. [placsp:15276554](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=25A41hj8bpKdkQsA7ROvsg%3D%3D)
- **Saw** 2024-05-08: Junta de Gobierno del Ayuntamiento de La Oliva, Consulta Servicios de recogida de RSU y Limpieza | El objetivo de la consulta es promover la participación de los operadores económicos activos en el Servicios de Recogida de Residuos Sólidos Urbanos, Limpieza Viaria y Limpieza de Playas, para recabar información que permita al Ayuntamiento de La Ol (PLACSP-CPM-14882686). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=aMEAxQ8hB%2FacTfjQf3USOg%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) in the same CPV group (first three digits) within 365 days. Window closes 2025-05-08.  
  **Happened** 2024-05-22, 14 days later: Junta de Gobierno, Prestación del servicio de gestión de residuos de construcción y demolición (RCD). [placspagg:14977595](https://www.contratacion.euskadi.eus/webkpe00-kpeperfi/es/contenidos/anuncio_contratacion/expjaso520093/es_doc/index.html)
- **Saw** 2025-05-09: Presidencia del Instituto de Empleo y Desarrollo Socioeconómico y Tecnológico de la Diputación Provincial de Cádiz, 2025_COCPM_00008 | Consulta Preliminar de Mercado servicio para la realización de 12 acciones de sensibilización-formación dirigidas a jóvenes de formación profesional y universitaria que se encuentren en itinerarios formativos vinculados al sector agroalimentario o al sector empresarial, dentro del (PLACSP-CPM-17251364). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=mOeNvbxTQmg2wEhQbcAqug%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) in the same CPV group (first three digits) within 365 days. Window closes 2026-05-09.  
  **Happened** 2025-11-18, 193 days later: Diputación Provincial de Cádiz, Servicio para el desarrollo y la prestación de formación de 211 Itinerarios formativos del Proyecto "Edad Digital", distribuidos en un total de 30 municipios y 10 Entidades Locales Autónomas (ELAs) de la provincia de Cádiz, actuaciones éstas que se enmarcan en el Plan de Recuperación, Transformación. [placsp:18412139](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=NoIf9yipuvmFlFRHfEzEaw%3D%3D)

Signals with no tender (false alarms): 2022-05-06 Dirección General de la Fundación General de la Universidad de Málaga (PLACSP-CPM-11932511); 2023-07-13 Junta de Contratación del Ministerio de Defensa (PLACSP-CPM-13080479); 2024-11-12 Pleno del Ayuntamiento de Villanueva del Ariscal (PLACSP-CPM-16046359).
Tenders with no signal (misses): [ted:824622-2026](https://ted.europa.eu/en/notice/-/detail/824622-2026) 2026-11-27; [ted:824843-2026](https://ted.europa.eu/en/notice/-/detail/824843-2026) 2026-11-27; [ted:824933-2026](https://ted.europa.eu/en/notice/-/detail/824933-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-04-01 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-mkt-es-placsp-tenders.jsonl (678593 tenders). Thresholds: lab/bench.py, top of file.

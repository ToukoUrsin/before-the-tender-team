# PROVEN: Spain: preliminary market consultations on PLACSP, then a call on PLACSP or TED (same five CPV digits) (other only)

**Idea.** A Spanish contracting body that opens a preliminary market consultation on the national platform is writing a specification; its contract notice in the same CPV group follows. The consultation is not on TED.
**Rule.** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) with the same first five CPV digits within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** PLACSP open data, syndication 1403 "Consultas preliminares de mercado" (ATOM, yearly zip files; reuse allowed with attribution)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1870 in the file, 541 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 53%: 289 of 541 (95% interval 49% to 58%) |
| Baseline 1: same organisations, random days away from the signal's own window | 29% (organisation level; after the signal: 53%; n=541) |
| Baseline 2: matched organisations without the signal | 12% (939 control organisations) |
| Same organisations, same length of time just before the signal | 31% |
| Lift over random days | 1.82 (95% interval 1.57 to 2.12) |
| Lift over matched organisations | 4.37 (95% interval 3.44 to 5.54) |
| Lead time (signal to tender) | median 123.0 days; middle half 59.0 to 211.0; 87% at least 30 days ahead (n=289) |
| Real tenders in scope | 174850; caught 957 (0.5%); missed 173893 |
| Of those in Viran's dataset | 66 in scope, 1 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 634 | 37% (233) | 0.3% (556 of 174850) | 1.79 |
| balanced | 365 | 541 | 53% (289) | 0.5% (957 of 174850) | 1.82 |
| wide | 540 | 480 | 61% (295) | 0.7% (1227 of 174850) | 1.82 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 541 scoreable signals (need 30)
- PASS **hit rate**: 53%, 95% interval 49% to 58% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.82 (95% interval 1.57 to 2.12) over a baseline of 29%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 4.37 (95% interval 3.44 to 5.54) over a baseline of 12%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 123.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-09-24: before 55% (208 of 379), after 50% (81 of 162)

## Leakage
- Signals with any linked tender: 400. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 9 (3.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-09-24: before 55% (208 of 379), after 50% (81 of 162). Holds.

## Organisations
- 391 organisations in the signals, 391 found as buyers in the corpus (76 exact name, 0 by name inside name, 0 by key words, 315 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-10-18: Oficina Andaluza contra el Fraude y la Corrupción, Consulta OAAF 2022-1 | El Departamento de TI desea precisa conocer los precios y otras características de los productos y servicios en el ámbito de las telecomunicaciones. (PLACSP-CPM-11935444). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=qWCUJcTvQfjnSoTX3z%2F7wA%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) with the same first five CPV digits within 365 days. Window closes 2023-10-18.  
  **Happened** 2023-05-17, 211 days later: Oficina Andaluza contra el Fraude y la Corrupción, La presente licitación tiene por objeto la contratación de servicios y suministros en el ámbito de TI por parte de la OAAF, como soporte al conjunto de los procesos de negocio de la Institución.. [placsp:12751536](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=5cqoLNpIqVCXQV0WE7lYPw%3D%3D)
- **Saw** 2023-12-04: Presidencia de la Diputación Provincial de Málaga, CPM.- 027/2023 | Obtener información para poder definir las prescripciones técnicas de una futura licitación del servicio de elaboración y servicio de comidas para atender las necesidades de alimentación en régimen de pensión completa de las personas atendidas en la Residencia de Mayores "San Carlos (PLACSP-CPM-13858777). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=YTrzQgRM56wmMOlAXxDEjw%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) with the same first five CPV digits within 365 days. Window closes 2024-12-03.  
  **Happened** 2024-04-05, 123 days later: Presidencia de la Diputación Provincial de Málaga, Elaboración y servicio de comidas para atender las necesidades de alimentación en régimen de media pensión o pensión completa de las personas atendidas en el Centro Virgen de la Esperanza (Residencia para Gravemente Afectados y Unidad de Día). . [placsp:14672881](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=g%2BLIxR%2BYUfWP%2Bo96UAV7cQ%3D%3D)
- **Saw** 2024-07-02: Dirección General Económico-Financiera de la Entidad Pública Empresarial RENFE-Operadora, 2024-CONS-001 | Preparación de la licitación del servicio de agencia de viajes corporativos para el Grupo Renfe (PLACSP-CPM-15235921). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=2LEGfpAklz4eC9GJQOEBkQ%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) with the same first five CPV digits within 365 days. Window closes 2025-07-02.  
  **Happened** 2024-07-24, 22 days later: Dirección General Económico-Financiera de la Entidad Pública Empresarial RENFE-Operadora, Servicio de agencia de viajes corporativos para el Grupo RENFE . [placsp:15380636](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=gFzKVEeFDgD9pbnDwlaUlg%3D%3D)
- **Saw** 2024-12-18: Rectorado de la Universidad de Córdoba, 2024-CPM-03_bis | RELATIVO AL SERVICIO DE JARDINERÍA EN CAMPUS CENTRO Y CAMPUS MENÉNDEZ PIDAL EN LA UNIVERSIDAD DE CÓRDOBA. El propósito de esta consulta es recabar información sobre soluciones existentes en el mercado en tanto a la capacidad de los equipos humanos como otros elementos complementari (PLACSP-CPM-16321067). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=nXXCOoy99i7%2B3JAijKO%2Bkg%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) with the same first five CPV digits within 365 days. Window closes 2025-12-18.  
  **Happened** 2025-10-09, 295 days later: Rectorado de la Universidad de Córdoba, Servicio de Gestión y  Mantenimiento Sostenible de Jardinería en los Campus Belmez, Campus Centro y Campus Menéndez Pidal. [ted:663630-2025](https://ted.europa.eu/en/notice/-/detail/663630-2025)
- **Saw** 2025-09-15: Diputada delegada de Presidencia, Gobierno Interior y Vivienda, 362/2025 CPM | Consulta preliminar al mercado sobre el contrato de servicio de mantenimiento de la filmadora térmica de planchas offset (CTP) del Departamento de Ediciones, Publicaciones y B.O.P. (PLACSP-CPM-17989372). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=GZLIAplmtl9%2BF6L2uCfUWg%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) with the same first five CPV digits within 365 days. Window closes 2026-09-15.  
  **Happened** 2025-11-13, 59 days later: Diputada delegada de Presidencia, Gobierno Interior y Vivienda, Contrato de servicio de mantenimiento correctivo de la filmadora térmica de planchas offset (CTP) del Departamento de Ediciones, Publicaciones y B.O.P.. [placsp:18385088](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=lYMh4ihSasDLIx6q1oPaMg%3D%3D)

Signals with no tender (false alarms): 2022-04-12 Presidencia de la Federació D'Entitats Locals de les Illes Balears (PLACSP-CPM-11932268); 2023-07-13 Junta de Contratación del Ministerio de Defensa (PLACSP-CPM-13079481); 2024-09-13 15ª Zona Guardia Civil Galicia (PLACSP-CPM-15652414).
Tenders with no signal (misses): [ted:824622-2026](https://ted.europa.eu/en/notice/-/detail/824622-2026) 2026-11-27; [ted:824843-2026](https://ted.europa.eu/en/notice/-/detail/824843-2026) 2026-11-27; [ted:824933-2026](https://ted.europa.eu/en/notice/-/detail/824933-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-04-01 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-mkt-es-placsp-tenders.jsonl (678593 tenders). Thresholds: lab/bench.py, top of file.

# DEAD: Spain: preliminary market consultations on PLACSP, then a call on PLACSP or TED (same CPV group) (transport only)

**Idea.** A Spanish contracting body that opens a preliminary market consultation on the national platform is writing a specification; its contract notice in the same CPV group follows. The consultation is not on TED.
**Rule.** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) in the same CPV group (first three digits) within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** PLACSP open data, syndication 1403 "Consultas preliminares de mercado" (ATOM, yearly zip files; reuse allowed with attribution)

**Verdict: DEAD.** these organisations publish such a tender anyway: 68% of random days are followed by one inside the window, so the best possible lift is 1.48 and the measured one is 1.22

| | |
|---|---|
| Signals | 72 in the file, 57 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 82%: 47 of 57 (95% interval 71% to 90%) |
| Baseline 1: same organisations, random days away from the signal's own window | 68% (organisation level; after the signal: 82%; n=57) |
| Baseline 2: matched organisations without the signal | 43% (181 control organisations) |
| Same organisations, same length of time just before the signal | 82% |
| Lift over random days | 1.22 (95% interval 0.98 to 1.51) |
| Lift over matched organisations | 1.89 (95% interval 1.38 to 2.60) |
| Lead time (signal to tender) | median 92.0 days; middle half 25.5 to 172.5; 70% at least 30 days ahead (n=47) |
| Real tenders in scope | 26733; caught 210 (0.8%); missed 26523 |
| Of those in Viran's dataset | 13 in scope, 0 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 65 | 58% (38) | 0.4% (119 of 26733) | 1.18 |
| balanced | 365 | 57 | 82% (47) | 0.8% (210 of 26733) | 1.22 |
| wide | 540 | 54 | 93% (50) | 0.9% (251 of 26733) | 1.25 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 57 scoreable signals (need 30)
- PASS **hit rate**: 82%, 95% interval 71% to 90% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.22 (95% interval 0.98 to 1.51) over a baseline of 68%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 1.89 (95% interval 1.38 to 2.60) over a baseline of 43%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 92.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-07-07: before 80% (32 of 40), after 88% (15 of 17)

## Leakage
- Signals with any linked tender: 63. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 5 (11%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-07-07: before 80% (32 of 40), after 88% (15 of 17). Holds.

## Organisations
- 40 organisations in the signals, 40 found as buyers in the corpus (10 exact name, 0 by name inside name, 0 by key words, 30 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-02-05: Diputación Provincial de Cádiz, 2024_COCPM_00003 | Servicio de recogida y transporte de muestras clínicas y mensajería en los Centros de Tratamiento Ambulatorio de las adicciones dependientes del servicio provincial de drogodependencias de la Diputación Provincial de Cádiz. (PLACSP-CPM-14282730). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=%2BBRLBYw1Bu43vLk2DU2Ddg%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) in the same CPV group (first three digits) within 365 days. Window closes 2025-02-04.  
  **Happened** 2024-05-07, 92 days later: Diputación Provincial de Cádiz, Prestación del servicio de recogida y transporte de muestras clínicas y mensajería en los Centros de Tratamiento Ambulatorio de las adicciones dependientes del del Servicio Provincial de Drogodependencias de la Diputación Provincial de Cádiz. [placsp:14870579](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=CWxKfJxiIn9J8Trn0ZPzLw%3D%3D)
- **Saw** 2024-06-03: Diputación Provincial de Cádiz, 2024_COCPM_00015 | Suministro mediante la modalidad de renting de vehículos sin conductor para su utilización por el personal del Área de Cooperación de la Excma. Diputación Provincial de Cádiz. (PLACSP-CPM-15043149). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=FMvojWL%2Bx4I4NavIWzMcHA%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) in the same CPV group (first three digits) within 365 days. Window closes 2025-06-03.  
  **Happened** 2025-01-26, 237 days later: Diputación Provincial de Cádiz, Suministro mediante la modalidad de renting, de vehículos sin conductor para su utilización por el personal del Área de Cooperación y del Área de Desarrollo Local, Asistencia a Municipios y Servicio de Recaudación Tributaria de la Diputación Provincial de Cádiz.. [placsp:16551318](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=O74O%2BZWKJmVSYrkJkLlFdw%3D%3D)
- **Saw** 2024-07-07: Viceconsejería de Derechos Sociales, CP-02-COSTE VEHICULOS EMER | Consulta acerca de qué diferentes tipos de vehículos pueden ser destinados a coordinación de emergencias y apoyo logístico y técnico para la Dirección General de Emergencias del Gobierno de Canarias. No es necesario valorar todos y cada uno de los equipos detallados en l (PLACSP-CPM-15270442). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=J%2FaaMlDyoLeHCIsjvJ3rhQ%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) in the same CPV group (first three digits) within 365 days. Window closes 2025-07-07.  
  **Happened** 2024-08-01, 25 days later: Viceconsejería de Derechos Sociales, Suministro de vehículos a través de la modalidad de arrendamiento (renting) con financiación “Next Generation” con cargo al Mecanismo de Recuperación y Resiliencia (MRR), para la Dirección General de Patrimonio y Contratación del Gobierno de Canarias.. [placsp:15431680](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=MaeQyR2yqYH10HRJw8TEnQ%3D%3D)
- **Saw** 2024-08-28: Presidencia de la Diputación Provincial de A Coruña, PCO.001.2024.00086 Vehículos servicios sociales | SUMINISTRO DE VEHÍCULOS CON DESTINO A LA DIPUTACIÓN PROVINCIAL DE A CORUÑA, para su cesión a las entidades sin ánimo de lucro de la provincia de A Coruña en materia de servicios sociales y/o sociosanitarios (PLACSP-CPM-15567854). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=PlqgFAAmGQ6dkQsA7ROvsg%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) in the same CPV group (first three digits) within 365 days. Window closes 2025-08-28.  
  **Happened** 2024-09-03, 6 days later: Presidencia de la Diputación Provincial de A Coruña, Suministro de vehículos con destino al Parque Móvil de la Diputación provincial de A Coruña, mediante arrendamiento con mantenimiento "renting". [ted:526559-2024](https://ted.europa.eu/en/notice/-/detail/526559-2024)
- **Saw** 2025-01-08: Consejo Ejecutivo de la Sociedad Valenciana de Gestión Integral de Servicios de Emergencia, CPM/CMAYOR/2025/SGISE/0001 | El objeto del contrato es el servicio de diseño, fabricación y montaje del hardtop (carrozado) de 12 vehículos de emergencia, para la Sociedad Valenciana de Gestión Integral de los Servicios de Emergencias (SGISE) La presente Consulta Preliminar de Mercado se realiza con (PLACSP-CPM-16432601). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=neoCoyjlfLoZDGvgaZEVxQ%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) in the same CPV group (first three digits) within 365 days. Window closes 2026-01-08.  
  **Happened** 2025-06-17, 160 days later: Consejo Ejecutivo de la Sociedad Valenciana de Gestión Integral de Servicios de Emergencia, Suministro de 5 camiones autobomba.. [placsp:17493815](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=4XykYAKjr6fmnwcj%2BxbdTg%3D%3D)

Signals with no tender (false alarms): 2022-09-06 Diputación Provincial de Cádiz (PLACSP-CPM-11935062); 2023-07-07 Viceconsejería de Derechos Sociales (PLACSP-CPM-13073054); 2024-01-11 Jefatura de Intendencia de Asuntos Económicos de Operaciones (PLACSP-CPM-14119879).
Tenders with no signal (misses): [ted:824933-2026](https://ted.europa.eu/en/notice/-/detail/824933-2026) 2026-11-27; [ted:827384-2026](https://ted.europa.eu/en/notice/-/detail/827384-2026) 2026-11-27; [ted:827653-2026](https://ted.europa.eu/en/notice/-/detail/827653-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-04-01 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-mkt-es-placsp-tenders.jsonl (678593 tenders). Thresholds: lab/bench.py, top of file.

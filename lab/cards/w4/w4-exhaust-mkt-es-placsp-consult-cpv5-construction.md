# PARTIAL: Spain: preliminary market consultations on PLACSP, then a call on PLACSP or TED (same five CPV digits) (construction only)

**Idea.** A Spanish contracting body that opens a preliminary market consultation on the national platform is writing a specification; its contract notice in the same CPV group follows. The consultation is not on TED.
**Rule.** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) with the same first five CPV digits within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** PLACSP open data, syndication 1403 "Consultas preliminares de mercado" (ATOM, yearly zip files; reuse allowed with attribution)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.27 (95% interval 1.01 to 1.60) over a baseline of 52%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 131 in the file, 101 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 66%: 67 of 101 (95% interval 57% to 75%) |
| Baseline 1: same organisations, random days away from the signal's own window | 52% (organisation level; after the signal: 66%; n=101) |
| Baseline 2: matched organisations without the signal | 33% (262 control organisations) |
| Same organisations, same length of time just before the signal | 53% |
| Lift over random days | 1.27 (95% interval 1.01 to 1.60) |
| Lift over matched organisations | 2.00 (95% interval 1.47 to 2.73) |
| Lead time (signal to tender) | median 44.0 days; middle half 10.5 to 173.5; 60% at least 30 days ahead (n=67) |
| Real tenders in scope | 37877; caught 614 (1.6%); missed 37263 |
| Of those in Viran's dataset | 19 in scope, 4 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 120 | 48% (58) | 0.9% (361 of 37877) | 1.17 |
| balanced | 365 | 101 | 66% (67) | 1.6% (614 of 37877) | 1.27 |
| wide | 540 | 84 | 69% (58) | 2.1% (793 of 37877) | 1.25 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 101 scoreable signals (need 30)
- PASS **hit rate**: 66%, 95% interval 57% to 75% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.27 (95% interval 1.01 to 1.60) over a baseline of 52%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.00 (95% interval 1.47 to 2.73) over a baseline of 33%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 44.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-10-29: before 66% (47 of 71), after 67% (20 of 30)

## Leakage
- Signals with any linked tender: 83. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 13 (19%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-10-29: before 66% (47 of 71), after 67% (20 of 30). Holds.

## Organisations
- 72 organisations in the signals, 72 found as buyers in the corpus (17 exact name, 0 by name inside name, 0 by key words, 55 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-06-13: Junta de Gobierno Ayuntamiento de Benicàssim, 2385/2022 | Calculo valor estimado/presupuesto y duración del futuro contrato de servicios para reparcelación inversa (PLACSP-CPM-11932774). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=kbghYM7NQa17h85%2Fpmmsfw%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) with the same first five CPV digits within 365 days. Window closes 2023-06-13.  
  **Happened** 2022-11-25, 165 days later: Junta de Gobierno, Contrato de servicio de asesoramiento urbanistico y arquitectonico para el ayuntamiento. [placspagg:11633767](https://www.contratacion.euskadi.eus/w32-kpeperfi/es/contenidos/anuncio_contratacion/expgebizkaia1864584/es_doc/index.html)
- **Saw** 2023-06-20: Empresa de Transformación Agraria S.A.,S.M.E., M.P., (TRAGSA), CPTSA00009 | Reposición de firme, suministro, extendido y compactado de aglomerado asfáltico en caminos pertenecientes a la actuación "Adecuación de la red de riego mayor de RELLEU. FASE II EMBALSE REGULADOR DE RIEGO” (ALICANTE) (PLACSP-CPM-12951791). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=ebYwZCo43NzzAq95uGTrDQ%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) with the same first five CPV digits within 365 days. Window closes 2024-06-19.  
  **Happened** 2023-06-28, 8 days later: Empresa de Transformación Agraria S.A.,S.M.E., M.P., (TRAGSA), Contratación de la ejecución de emulsiones bituminosas y mezclas bituminosas en caliente para la obra “proyecto de acondicionamiento de caminos rurales en las comarcas de Alto Mijares, Alto Palancia, l'Alcalatén y la Plana Alta (Castellón)”.. [placsp:12996353](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=d9JactsRWFq8ebB%2FXTwy0A%3D%3D)
- **Saw** 2023-07-04: Empresa de Transformación Agraria S.A.,S.M.E., M.P., (TRAGSA), CPTSA00011 | Consulta preliminar de mercado sobre la ejecución de elementos de hormigón armado en cimentaciones, pilares y forjados de la obra reforma del aeródromo restringido en el término municipal de Benagéber (VALENCIA) (PLACSP-CPM-13067953). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=i7Rsu8byoRiOUi78BmzhOQ%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) with the same first five CPV digits within 365 days. Window closes 2024-07-03.  
  **Happened** 2023-07-07, 3 days later: Empresa de Transformación Agraria S.A.,S.M.E., M.P., (TRAGSA), Suministro, transporte a pie de obra y montaje de pasarela metálica en Liédena” dentro de la actuación: Poyecto de recuperación del Camino Natural de la vertiente Sur del Pirineo (tramo del tren Irati) (Navarra), a adjudicar por el procedimiento abierto simplificado.. [placsp:13050169](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=WvjxMYh9f1nL1rX3q%2FMAPA%3D%3D)
- **Saw** 2023-10-31: Viceconsejería de Derechos Sociales, CP1-2023 | Contratación del servicio de consultoría y asistencia técnica en materia medioambiental para la correcta gestión, además de sus fases de autoevaluación, validación, verificación y justificación del principio DNSH de los programas financiados en el marco del Plan de Recuperación, Transform (PLACSP-CPM-13633089). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=gwwTVMT9%2BgzVGIpKDxgsAQ%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) with the same first five CPV digits within 365 days. Window closes 2024-10-30.  
  **Happened** 2024-06-21, 234 days later: Viceconsejería de Derechos Sociales, Dirección facultativa, coordinación de seguridad y salud y seguimiento ambiental de las obras 1ª separata de la 2ª fase de la modernización y mejora de los regadíos de la zona nordeste de Tenerife, TT.MM. de San Cristóbal de la Laguna, Tacoronte y Tegueste: Red de Distribución de Aguas Regeneradas e. [placsp:15168963](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=CIgEVECaGuHE6P%2FuLemXRw%3D%3D)
- **Saw** 2024-10-29: Dirección General del Instituto Geográfico Nacional, 2024-CP-001 | El objetivo de esta consulta pública es conocer los precios de mercado para la realización de los vuelos fotogramétricos a resoluciones mejores o iguales de GSD de 22 cm. Se pretende promover la participación de operadores económicos activos en el mercado en la presentación de propuest (PLACSP-CPM-15949941). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=Ba4MkMKUM3V%2BF6L2uCfUWg%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) with the same first five CPV digits within 365 days. Window closes 2025-10-29.  
  **Happened** 2024-12-12, 44 days later: Dirección General del Instituto Geográfico Nacional, Servicio técnico para la realización de vuelos fotogramétricos para la producción de ortofotos incluidas en el Plan Nacional de Ortofotografía Aérea en el ámbito de Andalucía, Ceuta y Melilla (PNOA 2025) (2 lotes).. [placsp:15857490](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=uvKyJ%2FSaFcP9pbnDwlaUlg%3D%3D)

Signals with no tender (false alarms): 2022-04-27 Dirección General de Servicios (PLACSP-CPM-11932149); 2023-08-31 Diputación Provincial de Cádiz (PLACSP-CPM-13297698); 2024-10-10 Junta de Gobierno del Ayuntamiento de Palma de Mallorca (PLACSP-CPM-15843320).
Tenders with no signal (misses): [ted:824969-2026](https://ted.europa.eu/en/notice/-/detail/824969-2026) 2026-11-27; [ted:825551-2026](https://ted.europa.eu/en/notice/-/detail/825551-2026) 2026-11-27; [ted:825934-2026](https://ted.europa.eu/en/notice/-/detail/825934-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-04-01 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-mkt-es-placsp-tenders.jsonl (678593 tenders). Thresholds: lab/bench.py, top of file.

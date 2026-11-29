# PROVEN: Spain: preliminary market consultations on PLACSP, then a call on PLACSP or TED (same five CPV digits)

**Idea.** A Spanish contracting body that opens a preliminary market consultation on the national platform is writing a specification; its contract notice in the same CPV group follows. The consultation is not on TED.
**Rule.** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) with the same first five CPV digits within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** PLACSP open data, syndication 1403 "Consultas preliminares de mercado" (ATOM, yearly zip files; reuse allowed with attribution)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 2341 in the file, 907 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 58%: 522 of 907 (95% interval 54% to 61%) |
| Baseline 1: same organisations, random days away from the signal's own window | 38% (organisation level; after the signal: 58%; n=907) |
| Baseline 2: matched organisations without the signal | 17% (1089 control organisations) |
| Same organisations, same length of time just before the signal | 40% |
| Lift over random days | 1.51 (95% interval 1.37 to 1.67) |
| Lift over matched organisations | 3.33 (95% interval 2.85 to 3.87) |
| Lead time (signal to tender) | median 115.0 days; middle half 41.2 to 197.0; 82% at least 30 days ahead (n=522) |
| Real tenders in scope | 193126; caught 2300 (1.2%); missed 190826 |
| Of those in Viran's dataset | 77 in scope, 5 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1057 | 40% (423) | 0.7% (1294 of 193126) | 1.43 |
| balanced | 365 | 907 | 58% (522) | 1.2% (2300 of 193126) | 1.51 |
| wide | 540 | 798 | 65% (522) | 1.5% (2955 of 193126) | 1.54 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 907 scoreable signals (need 30)
- PASS **hit rate**: 58%, 95% interval 54% to 61% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.51 (95% interval 1.37 to 1.67) over a baseline of 38%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.33 (95% interval 2.85 to 3.87) over a baseline of 17%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 115.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-09-24: before 60% (378 of 635), after 53% (144 of 272)

## Leakage
- Signals with any linked tender: 709. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 27 (5.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-09-24: before 60% (378 of 635), after 53% (144 of 272). Holds.

## Organisations
- 472 organisations in the signals, 472 found as buyers in the corpus (95 exact name, 0 by name inside name, 0 by key words, 377 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-11-15: Empresa de Transformación Agraria S.A.,S.M.E., M.P., (TRAGSA), CPTSA00002 | Consulta preliminar de mercado sobre la ejecución de revestimiento con lámina PEAD y Geotextil de balsa de materiales sueltos en la obra "Actuaciones de mejora en la red de captación y transporte de la Comunidad de regantes de Lliría, desde la toma VII del canal principal del Campo del  (PLACSP-CPM-11935702). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=b86haItywjeiEJrVRqloyA%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) with the same first five CPV digits within 365 days. Window closes 2023-11-15.  
  **Happened** 2022-11-29, 14 days later: Empresa de Transformación Agraria S.A.,S.M.E., M.P., (TRAGSA), Ejecución de los trabajos de reparación de la impermeabilización de las cubiertas de los edificios de control de los depósitos de tormenta.. [placsp:11659043](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=MmxuFm3yO6Gmq21uxhbaVQ%3D%3D)
- **Saw** 2024-03-06: Secretaría General de la Consejería de Educación, Cultura y Deportes de la Junta de Comunidades de Castilla-La Mancha, EDU01 | Aspectos relacionadas con la contratación del suministro de gasóleo C para los centros de Educación Secundaria dependientes de la Consejería de Educación, Cultura y Deportes de Castilla-La Mancha. (PLACSP-CPM-14497560). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=EsVnrhoQJetxseVhcqrkhw%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) with the same first five CPV digits within 365 days. Window closes 2025-03-06.  
  **Happened** 2024-09-19, 197 days later: Secretaría General de la Consejería de Educación, Cultura y Deportes de la Junta de Comunidades de Castilla-La Mancha, Suministro gasóleo para calefacción edificio EASM Ciudad Real. [placsp:15681917](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=3i2T%2F2tmnKc3vLk2DU2Ddg%3D%3D)
- **Saw** 2024-06-06: Alcaldia del Ayuntamiento de Conil de la Frontera, 7305/2024 | Servicio para el control de la calidad de las aguas de consumo y el servicio de ejecución de los planes de vigilancia y control de las normas de emisión, del medio receptor afectado por el vertido y control estructural de las conducciones de vertido en el municipio de Conil de la Fronter (PLACSP-CPM-15073796). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=zOW4%2BwRmqBiKeVWTb9Scog%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) with the same first five CPV digits within 365 days. Window closes 2025-06-06.  
  **Happened** 2025-03-05, 272 days later: Alcaldia del Ayuntamiento de Conil de la Frontera, Servicio para el control de la calidad de las aguas de consumo y el servicio de ejecución de los planes de vigilancia y control de las normas de emisión, del medio receptor afectado por el vertido y control estructural de las condiciones de vertido en Conil de la Frontera. [placsp:16838648](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=DA7TDGMd674QyBAnWzHfCg%3D%3D)
- **Saw** 2025-06-13: Empresa de Transformación Agraria S.A.,S.M.E., M.P., (TRAGSA), CPTSA000046 | Realización de servicio de análisis de laboratorio de valorar las concentraciones de orina de cuatro tipos de metablitos para us investigativo (PLACSP-CPM-17478027). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=fjoATaEOj0szjChw4z%2FXvw%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) with the same first five CPV digits within 365 days. Window closes 2026-06-13.  
  **Happened** 2025-07-24, 41 days later: Empresa de Transformación Agraria S.A.,S.M.E., M.P., (TRAGSA), Contratación del servicio de análisis de muestras de contaminantes químicos presentes en humo de incendios forestales y quemas controladas. [placsp:17731995](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=uNd%2BtqUNptg%2FbjW6njtWLw%3D%3D)
- **Saw** 2025-07-16: Rectorado de la Universidad de Cádiz, CON001/2025/19 | Servicio de transporte de mobiliario y enseres entre las diversas dependencias de cada uno de los Campus de Cádiz, Jerez, Algeciras y Puerto Real (incluye la localidad de San Fernando) y entre los distintos campus de la Universidad de Cádiz, de forma sostenible. (PLACSP-CPM-17683499). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=YTmWeJtGUx436J9Lctlsuw%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) with the same first five CPV digits within 365 days. Window closes 2026-07-16.  
  **Happened** 2025-11-07, 114 days later: Rectorado de la Universidad de Cádiz, Servicio de transporte de mobiliario y enseres entre las diversas dependencias de cada uno de los Campus de Cádiz, Jerez, Algeciras y Puerto Real (incluye la localidad de San Fernando) y entre los distintos campus de la Universidad de Cádiz.. [placsp:18359808](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=2YYz%2B44bkiI36J9Lctlsuw%3D%3D)

Signals with no tender (false alarms): 2022-04-08 Consejería de Economía, Hacienda, Fondos Europeos y Transformación Digital de la Región de Murcia (PLACSP-CPM-11932272); 2023-07-11 Diputación Provincial de Cádiz (PLACSP-CPM-13073051); 2024-09-24 Consejería de Economía, Hacienda, Fondos Europeos y Transformación Digital de la Región de Murcia (PLACSP-CPM-15711515).
Tenders with no signal (misses): [ted:824622-2026](https://ted.europa.eu/en/notice/-/detail/824622-2026) 2026-11-27; [ted:824626-2026](https://ted.europa.eu/en/notice/-/detail/824626-2026) 2026-11-27; [ted:824843-2026](https://ted.europa.eu/en/notice/-/detail/824843-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-04-01 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-mkt-es-placsp-tenders.jsonl (678593 tenders). Thresholds: lab/bench.py, top of file.

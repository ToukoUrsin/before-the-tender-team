# DEAD: Spain: preliminary market consultations on PLACSP, then a call on PLACSP or TED (same CPV group) (construction only)

**Idea.** A Spanish contracting body that opens a preliminary market consultation on the national platform is writing a specification; its contract notice in the same CPV group follows. The consultation is not on TED.
**Rule.** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) in the same CPV group (first three digits) within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** PLACSP open data, syndication 1403 "Consultas preliminares de mercado" (ATOM, yearly zip files; reuse allowed with attribution)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.14, interval 0.98 to 1.33, a lift of 1.5 is ruled out; these organisations publish such a tender anyway: 71% of random days are followed by one inside the window, so the best possible lift is 1.41 and the measured one is 1.14

| | |
|---|---|
| Signals | 131 in the file, 101 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 81%: 82 of 101 (95% interval 72% to 88%) |
| Baseline 1: same organisations, random days away from the signal's own window | 71% (organisation level; after the signal: 81%; n=101) |
| Baseline 2: matched organisations without the signal | 66% (262 control organisations) |
| Same organisations, same length of time just before the signal | 79% |
| Lift over random days | 1.14 (95% interval 0.98 to 1.33) |
| Lift over matched organisations | 1.23 (95% interval 1.04 to 1.45) |
| Lead time (signal to tender) | median 25.0 days; middle half 3.2 to 125.8; 45% at least 30 days ahead (n=82) |
| Real tenders in scope | 37877; caught 2164 (5.7%); missed 35713 |
| Of those in Viran's dataset | 19 in scope, 4 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 120 | 67% (80) | 3.9% (1473 of 37877) | 1.06 |
| balanced | 365 | 101 | 81% (82) | 5.7% (2164 of 37877) | 1.14 |
| wide | 540 | 84 | 81% (68) | 6.6% (2507 of 37877) | 1.07 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 101 scoreable signals (need 30)
- PASS **hit rate**: 81%, 95% interval 72% to 88% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.14 (95% interval 0.98 to 1.33) over a baseline of 71%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.23 (95% interval 1.04 to 1.45) over a baseline of 66%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 25.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-10-29: before 77% (55 of 71), after 90% (27 of 30)

## Leakage
- Signals with any linked tender: 105. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 26 (32%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-10-29: before 77% (55 of 71), after 90% (27 of 30). Holds.

## Organisations
- 72 organisations in the signals, 72 found as buyers in the corpus (17 exact name, 0 by name inside name, 0 by key words, 55 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-06-13: Junta de Gobierno Ayuntamiento de Benicàssim, 2385/2022 | Calculo valor estimado/presupuesto y duración del futuro contrato de servicios para reparcelación inversa (PLACSP-CPM-11932774). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=kbghYM7NQa17h85%2Fpmmsfw%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) in the same CPV group (first three digits) within 365 days. Window closes 2023-06-13.  
  **Happened** 2022-07-08, 25 days later: Junta de Gobierno, Servicio de redacción de proyecto de ejecución, proyecto de actividad y plan de autoprotección, dirección de obra y coordinación de seguridad y salud de la obra en el pabellón polideportivo.. [placspagg:10692054](https://www.contratacion.euskadi.eus/w32-kpeperfi/es/contenidos/anuncio_contratacion/expgebizkaia1699309/es_doc/index.html)
- **Saw** 2023-09-21: Diputación Provincial de Cádiz, 23-2023 | Consulta Preliminar del Mercado sobre contratación del Acuerdo Marco de servicio de prevención de riesgos laborales ajeno complementario al propio (Seguridad en el trabajo, Higiene industrial y Ergonomía y Psicosociología aplicada) y de vigilancia de la salud de los trabajadores del Progra (PLACSP-CPM-13391187). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=rdB1wJA67%2FhWhbmkna2nXQ%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) in the same CPV group (first three digits) within 365 days. Window closes 2024-09-20.  
  **Happened** 2024-01-09, 110 days later: Diputación Provincial de Cádiz, Prestación del servicio de prevención ajeno del personal de la Diputación Provincial de Cádiz y sus entidades instrumentales. [placsp:14101347](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=83ReOK60DhJrSd8H4b2soA%3D%3D)
- **Saw** 2024-04-15: Consejo de Gobierno Insular del Cabildo Insular de Tenerife, consulta proyecto Faro de Teno | Conocer si existen empresas que estarían interesadas en formular oferta en el correspondiente procedimiento de licitación de las obras contenidas en el proyecto de rehabilitación del antiguo faro de la punta de Teno, en el término municipal de Buenavista del Norte, i (PLACSP-CPM-14729623). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=f1YVRk6nN6NPpzdqOdhuWg%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) in the same CPV group (first three digits) within 365 days. Window closes 2025-04-15.  
  **Happened** 2024-04-18, 3 days later: Consejo de Gobierno Insular del Cabildo Insular de Tenerife, “Proyecto de rehabilitación de firme de la C.I.R. TF-1. FASE IVa: TRAMO PP.KK. 37+900-44+700”, “Proyecto de rehabilitación de firme de la C.I.R. TF-1. FASE IVb: TRAMO PP.KK. 32+300-38+200”, “Proyecto de rehabilitación de firme de la C.I.R. TF-1. FASE IVc: TRAMO PP.KK. 26+345-32+300”, “Proyecto de rehabilitación de firme de la C.I.R. TF-1. FASE IVd: TRAMO PP.KK. 20+400-27+100”.. [ted:231684-2024](https://ted.europa.eu/en/notice/-/detail/231684-2024)
- **Saw** 2025-01-14: Empresa de Transformación Agraria S.A.,S.M.E., M.P., (TRAGSA), CPTSAC000042 | Reposición de firme, suministro, extendido y compactado de aglomerado asfáltico en caliente en caminos pertenecientes a la actuación "Proyecto de acondicionamiento y mejora de las infraestructuras hidráulicas de regadío en los municipios de SAN FULGENCIO, CREVILLENTE, CATRAL Y ORIHUEL (PLACSP-CPM-16463585). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=DInxQqMTyhOExvMJXBMHHQ%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) in the same CPV group (first three digits) within 365 days. Window closes 2026-01-14.  
  **Happened** 2025-01-15, 1 days later: Empresa de Transformación Agraria S.A.,S.M.E., M.P., (TRAGSA), Alquiler, montaje y desmontaje de andamio tubular normalizado en la obra "Construcción del Centro de Coordinación Operativa (CECOP) en la Aldea del Rocío” en Almonte (Huelva), financiada con Fondos FEADER. [placsp:16471686](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=2niXt4KLAv%2Bzz8fXU2i3eQ%3D%3D)
- **Saw** 2025-09-12: Dirección General del Circuito del Motor y Promoción Deportiva S.A., CTDM/0001 | El órgano de contratación tiene la intención de iniciar un procedimiento de contratación para la prestación de servicios de entrenamientos técnicos dirigidos a pilotos del CETDM (Centro de Tecnificación del Deporte del Motor). Con el fin de definir adecuadamente el presupuesto base de li (PLACSP-CPM-17980873). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=bZ5Np5TlHVx4zIRvjBVCSw%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) in the same CPV group (first three digits) within 365 days. Window closes 2026-09-12.  
  **Happened** 2026-04-10, 210 days later: Dirección General del Circuito del Motor y Promoción Deportiva S.A., Asistencia tecnica en materia de contratacion y compras. [placsp:19429543](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=JfbJ4kTTj7kIYE3ZiZ%2BxmQ%3D%3D)

Signals with no tender (false alarms): 2022-04-27 Dirección General de Servicios (PLACSP-CPM-11932149); 2023-07-13 Tecnologías y Servicios Agrarios S.A.,S.M.E., M.P., (TRAGSATEC) (PLACSP-CPM-13081007); 2024-08-29 Instituto Canario de Igualdad (PLACSP-CPM-15574807).
Tenders with no signal (misses): [ted:824969-2026](https://ted.europa.eu/en/notice/-/detail/824969-2026) 2026-11-27; [ted:825551-2026](https://ted.europa.eu/en/notice/-/detail/825551-2026) 2026-11-27; [ted:825934-2026](https://ted.europa.eu/en/notice/-/detail/825934-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-04-01 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-mkt-es-placsp-tenders.jsonl (678593 tenders). Thresholds: lab/bench.py, top of file.

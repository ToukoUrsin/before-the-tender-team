# PARTIAL: Spain: preliminary market consultations on PLACSP, then a call on PLACSP or TED (same five CPV digits) (transport only)

**Idea.** A Spanish contracting body that opens a preliminary market consultation on the national platform is writing a specification; its contract notice in the same CPV group follows. The consultation is not on TED.
**Rule.** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) with the same first five CPV digits within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** PLACSP open data, syndication 1403 "Consultas preliminares de mercado" (ATOM, yearly zip files; reuse allowed with attribution)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.27 (95% interval 0.90 to 1.79) over a baseline of 47%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 72 in the file, 57 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 60%: 34 of 57 (95% interval 47% to 71%) |
| Baseline 1: same organisations, random days away from the signal's own window | 47% (organisation level; after the signal: 60%; n=57) |
| Baseline 2: matched organisations without the signal | 15% (181 control organisations) |
| Same organisations, same length of time just before the signal | 64% |
| Lift over random days | 1.27 (95% interval 0.90 to 1.79) |
| Lift over matched organisations | 3.79 (95% interval 2.01 to 7.14) |
| Lead time (signal to tender) | median 125.5 days; middle half 51.2 to 184.5; 79% at least 30 days ahead (n=34) |
| Real tenders in scope | 26733; caught 99 (0.4%); missed 26634 |
| Of those in Viran's dataset | 13 in scope, 0 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 65 | 40% (26) | 0.2% (54 of 26733) | 1.31 |
| balanced | 365 | 57 | 60% (34) | 0.4% (99 of 26733) | 1.27 |
| wide | 540 | 54 | 72% (39) | 0.5% (130 of 26733) | 1.34 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 57 scoreable signals (need 30)
- PASS **hit rate**: 60%, 95% interval 47% to 71% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.27 (95% interval 0.90 to 1.79) over a baseline of 47%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.79 (95% interval 2.01 to 7.14) over a baseline of 15%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 125.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-07-07: before 57% (23 of 40), after 65% (11 of 17)

## Leakage
- Signals with any linked tender: 50. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (2.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-07-07: before 57% (23 of 40), after 65% (11 of 17). Holds.

## Organisations
- 40 organisations in the signals, 40 found as buyers in the corpus (10 exact name, 0 by name inside name, 0 by key words, 30 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-04-05: Consejería de Infraestructuras, Transporte y Vivienda, CPM 2023-1 | Consulta preliminar de mercado para la contratación de un Servicio de 8 helicópteros ligeros de transporte y extinción para la lucha contra incendios forestales en la Comunidad Autónoma de Extremadura (PLACSP-CPM-12498628). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=Fbf%2BArbDtymmq21uxhbaVQ%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) with the same first five CPV digits within 365 days. Window closes 2024-04-04.  
  **Happened** 2023-10-05, 183 days later: Consejería de Infraestructuras, Transporte y Vivienda, Servicio de ocho helicópteros ligeros de transporte y extinción para la lucha contra incendios forestales en la Comunidad Autónoma de Extremadura.. [placsp:13472681](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=9h6RcdzIF587u6%2B%2FR7DUoA%3D%3D)
- **Saw** 2024-04-25: Diputación Provincial de Cádiz, 2024_COCPM_00010 | Contratación del servicio de transporte de personas a actividades del Servicio de Igualdad de la Diputación Provincial de Cádiz (PLACSP-CPM-14802812). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=FrrOUkl0y7zIGlsa0Wad%2Bw%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) with the same first five CPV digits within 365 days. Window closes 2025-04-25.  
  **Happened** 2024-05-07, 12 days later: Diputación Provincial de Cádiz, Prestación del servicio de recogida y transporte de muestras clínicas y mensajería en los Centros de Tratamiento Ambulatorio de las adicciones dependientes del del Servicio Provincial de Drogodependencias de la Diputación Provincial de Cádiz. [placsp:14870579](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=CWxKfJxiIn9J8Trn0ZPzLw%3D%3D)
- **Saw** 2024-06-03: Diputación Provincial de Cádiz, 2024_COCPM_00015 | Suministro mediante la modalidad de renting de vehículos sin conductor para su utilización por el personal del Área de Cooperación de la Excma. Diputación Provincial de Cádiz. (PLACSP-CPM-15043149). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=FMvojWL%2Bx4I4NavIWzMcHA%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) with the same first five CPV digits within 365 days. Window closes 2025-06-03.  
  **Happened** 2025-01-26, 237 days later: Diputación Provincial de Cádiz, Suministro mediante la modalidad de renting, de vehículos sin conductor para su utilización por el personal del Área de Cooperación y del Área de Desarrollo Local, Asistencia a Municipios y Servicio de Recaudación Tributaria de la Diputación Provincial de Cádiz.. [placsp:16551318](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=O74O%2BZWKJmVSYrkJkLlFdw%3D%3D)
- **Saw** 2024-10-01: Dirección General de Servicios, 24CPM_001 | El objeto de la presente Consulta Preliminar de Mercado es promover la participación de operadores económicos activos en el mercado en la prestación del servicio de lucha contra incendios forestales con medios aéreos por parte del Ministerio para la Transición Ecológica y el Reto Demográ (PLACSP-CPM-15756240). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=kd72%2BJxBMDEaF6cS8TCh%2FA%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) with the same first five CPV digits within 365 days. Window closes 2025-10-01.  
  **Happened** 2024-11-14, 44 days later: Dirección General de Servicios, Servicio con medios aéreos de apoyo a las Comunidades Autónomas en la extinción de incendios forestales. Campaña de invierno-primavera de 2025.. [placsp:16085687](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=q3c19wWTwQVQFSeKCRun4Q%3D%3D)
- **Saw** 2025-02-20: Diputación Provincial de Cádiz, 2025_COCPM_00002 | Contratación mediante un contrato mixto para el suministro en régimen de alquiler y prestación del servicio para la instalación, mantenimiento y desmontaje de iluminación ornamental navideña para el Palacio Provincial la Excma. Diputación Provincial de Cádiz (PLACSP-CPM-16735954). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=u5NbHQdmZyq7JOCXkOhcDg%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) with the same first five CPV digits within 365 days. Window closes 2026-02-20.  
  **Happened** 2025-06-17, 117 days later: Diputación Provincial de Cádiz, Contrato mixto para el suministro en régimen de alquiler y prestación del servicio para la instalación, mantenimiento y desmontaje de iluminación ornamental navideña para el Palacio Provincial de la Excma. Diputación de Cádiz. [placsp:17494072](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=HTNuCDtk8vweIBJRHQiPkQ%3D%3D)

Signals with no tender (false alarms): 2022-04-08 Consejería de Economía, Hacienda, Fondos Europeos y Transformación Digital de la Región de Murcia (PLACSP-CPM-11932272); 2023-05-17 Junta de Gobierno del Ayuntamiento de Murcia (PLACSP-CPM-12751485); 2024-03-05 Consejería de Economía, Hacienda e Innovación de las Illes Balears (PLACSP-CPM-14490068).
Tenders with no signal (misses): [ted:824933-2026](https://ted.europa.eu/en/notice/-/detail/824933-2026) 2026-11-27; [ted:827384-2026](https://ted.europa.eu/en/notice/-/detail/827384-2026) 2026-11-27; [ted:827653-2026](https://ted.europa.eu/en/notice/-/detail/827653-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-04-01 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-mkt-es-placsp-tenders.jsonl (678593 tenders). Thresholds: lab/bench.py, top of file.

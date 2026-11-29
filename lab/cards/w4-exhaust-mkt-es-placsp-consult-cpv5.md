# PROVEN: Spain: preliminary market consultations on the national platform (PLACSP), then the tender on TED (same five CPV digits)

**Idea.** A Spanish contracting body that opens a preliminary market consultation on the national platform is writing a specification; its contract notice in the same CPV group follows. The consultation is not on TED.
**Rule.** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its contract notice on TED in the same CPV group (first five digits) within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** PLACSP open data, syndication 1403 "Consultas preliminares de mercado" (ATOM, yearly zip files; reuse allowed with attribution)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1178 in the file, 885 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 28%: 250 of 885 (95% interval 25% to 31%) |
| Baseline 1: same organisations, random days away from the signal's own window | 17% (organisation level; after the signal: 28%; n=885) |
| Baseline 2: matched organisations without the signal | 5.7% (723 control organisations) |
| Same organisations, same length of time just before the signal | 17% |
| Lift over random days | 1.70 (95% interval 1.42 to 2.04) |
| Lift over matched organisations | 4.96 (95% interval 3.72 to 6.61) |
| Lead time (signal to tender) | median 160.0 days; middle half 94.2 to 238.0; 92% at least 30 days ahead (n=250) |
| Real tenders in scope | 22459; caught 476 (2.1%); missed 21983 |
| Of those in Viran's dataset | 58 in scope, 5 caught |

## What to tune: how long we wait for the contract notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1025 | 16% (164) | 1.1% (255 of 22459) | 1.45 |
| balanced | 365 | 885 | 28% (250) | 2.1% (476 of 22459) | 1.70 |
| wide | 540 | 779 | 34% (265) | 2.7% (600 of 22459) | 1.71 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 885 scoreable signals (need 30)
- PASS **hit rate**: 28%, 95% interval 25% to 31% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.70 (95% interval 1.42 to 2.04) over a baseline of 17%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 4.96 (95% interval 3.72 to 6.61) over a baseline of 5.7%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 160.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-09-26: before 30% (188 of 619), after 23% (62 of 266)

## Leakage
- Signals with any linked tender: 367. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (0.8%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-09-26: before 30% (188 of 619), after 23% (62 of 266). Holds.

## Organisations
- 396 organisations in the signals, 371 found as buyers in the corpus (76 exact name, 5 by name inside name, 9 by key words, 281 by national id); 25 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-11-21: Junta de Gobierno del Ayuntamiento de Pozuelo de Alarcón, UNI/2022/226 | El objeto de la presente consulta preliminar es conocer los modelos existentes de prestación de servicios de administración y operación de los activos hardware, software y de comunicaciones que componen los sistemas de información y así garantizar la viabilidad de su prestación en el  (PLACSP-CPM-11935744). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=8kA0T5WnaHerz3GQd5r6SQ%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its contract notice on TED in the same CPV group (first five digits) within 365 days. Window closes 2023-11-21.  
  **Happened** 2022-12-23, 32 days later: Ayuntamiento de Pozuelo de Alarcón. Junta de Gobierno Local, Despliegue de un centro de operaciones de seguridad (SOC). [ted:717406-2022](https://ted.europa.eu/en/notice/-/detail/717406-2022)
- **Saw** 2023-05-17: Dirección de la Sociedad de Salvamento y Seguridad Marítima, CPM23-1 | Consulta preliminar al mercado para preparar la licitación relativa al contrato negociado para la prestación del servicio aéreo de la Sociedad de Salvamento y Seguridad Marítima (SASEMAR) (PLACSP-CPM-12751486). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=8EuYvfmCsGo4NavIWzMcHA%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its contract notice on TED in the same CPV group (first five digits) within 365 days. Window closes 2024-05-16.  
  **Happened** 2024-01-10, 238 days later: Presidencia de la Sociedad de Salvamento y Seguridad Marítima, Prestación del servicio aéreo de salvamento marítimo (2 lotes).. [ted:16750-2024](https://ted.europa.eu/en/notice/-/detail/16750-2024)
- **Saw** 2023-05-26: Diputación Provincial de Cádiz, 9/2023 | Consulta Preliminar del Mercado sobre contratación del suministro de alimentos, productos específicos de hostelería y productos de limpieza para la Institución Provincial Fernando Quiñones (PLACSP-CPM-12810351). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=c59ALQH%2BJMomMOlAXxDEjw%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its contract notice on TED in the same CPV group (first five digits) within 365 days. Window closes 2024-05-25.  
  **Happened** 2024-03-19, 298 days later: Diputación Provincial de Cádiz, Suministro de productos de limpieza e higiene personal a los centros de personas mayores de Cádiz -José Matía Calvo- y El Puerto de Santa María -El Madrugador-.. [ted:163711-2024](https://ted.europa.eu/en/notice/-/detail/163711-2024)
- **Saw** 2024-01-08: Presidencia de la Diputación Provincial de Valencia, CPM_Expte 47/23/CSI | Acuerdo marco para el suministro de mobiliario de oficina y sillería a la Diputación Provincial de Valencia y a las entidades adheridas a la Central de compras, en su caso (PLACSP-CPM-14095362). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=2JsLiaW3hVbE6P%2FuLemXRw%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its contract notice on TED in the same CPV group (first five digits) within 365 days. Window closes 2025-01-07.  
  **Happened** 2024-04-11, 94 days later: Presidencia de la Diputación Provincial de Valencia, Acuerdo marco para el suministro de mobiliario de oficina operativo y de dirección y silleria a los los organismos adheridos a la Centra de compras y a la propia Diputación Provincial de Valencia , en su caso.. [ted:212940-2024](https://ted.europa.eu/en/notice/-/detail/212940-2024)
- **Saw** 2024-02-08: Empresa de Transformación Agraria S.A.,S.M.E., M.P., (TRAGSA), CPTSA00027 | Ejecución de estructura metálica y cubierta de panel sandwich (Provincia de Alicante) (PLACSP-CPM-14307837). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=vm5T0Ap5BWZQFSeKCRun4Q%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its contract notice on TED in the same CPV group (first five digits) within 365 days. Window closes 2025-02-07.  
  **Happened** 2024-07-17, 160 days later: Empresa de Transformación Agraria S.A.,S.M.E., M.P., (TRAGSA), Contratación de los trabajos de revestimiento de acequias y obra civil de las balsas de Penelles, Castellserá y Juneda para el proyecto "Mejora de la eficiencia hídrica y automatización en la Comunitat General de Regants dels Canals D'Urgell (Lleida)", en el marco del Plan de Recuperación, Transformación y Resiliencia financiado por la Unión Europea - NextgenerationEU (PRTR). [ted:430179-2024](https://ted.europa.eu/en/notice/-/detail/430179-2024)

Signals with no tender (false alarms): 2022-04-08 Consejería de Fomento e Infraestructuras de la Región de Murcia (PLACSP-CPM-11932272); 2023-07-04 Diputación Provincial de Cádiz (PLACSP-CPM-13067951); 2024-09-13 15ª Zona Guardia Civil Galicia (PLACSP-CPM-15652414).
Tenders with no signal (misses): [ted:824622-2026](https://ted.europa.eu/en/notice/-/detail/824622-2026) 2026-11-27; [ted:824626-2026](https://ted.europa.eu/en/notice/-/detail/824626-2026) 2026-11-27; [ted:824933-2026](https://ted.europa.eu/en/notice/-/detail/824933-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

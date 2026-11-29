# PROVEN: Spain: prior information notices on the national platform (PLACSP) that were not sent to the EU journal, same object

**Idea.** A Spanish buyer publishes an anuncio de informacion previa on its buyer profile on the national platform without sending it to the EU journal, so it is not on TED; the contract notice for the same thing follows on the platform.
**Rule.** If a Spanish buyer publishes a prior information notice on its PLACSP buyer profile, ahead of any contract notice and without sending it to the EU journal, expect its contract notice whose title contains the two rarest words of the prior notice's title within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** PLACSP open data, feed 643 (licitaciones de perfiles del contratante), notices of type DOC_PIN

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 4781 in the file, 3374 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 29%: 984 of 3374 (95% interval 28% to 31%) |
| Baseline 1: same organisations, random days away from the signal's own window | 11% (organisation level; after the signal: 29%; n=3374) |
| Baseline 2: matched organisations without the signal | 1.0% (1486 control organisations) |
| Same organisations, same length of time just before the signal | 12% |
| Lift over random days | 2.72 (95% interval 2.44 to 3.04) |
| Lift over matched organisations | 27.89 (95% interval 20.00 to 38.88) |
| Lead time (signal to tender) | median 46.0 days; middle half 6.0 to 122.2; 58% at least 30 days ahead (n=984) |
| Real tenders in scope | 121769; caught 1864 (1.5%); missed 119905 |
| Of those in Viran's dataset | 66 in scope, 4 caught |

## What to tune: how long we wait for the contract notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 4243 | 21% (908) | 1.1% (1395 of 121769) | 3.59 |
| balanced | 365 | 3374 | 29% (984) | 1.5% (1864 of 121769) | 2.72 |
| wide | 540 | 2777 | 33% (917) | 1.8% (2196 of 121769) | 2.35 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3374 scoreable signals (need 30)
- PASS **hit rate**: 29%, 95% interval 28% to 31% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.72 (95% interval 2.44 to 3.04) over a baseline of 11%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 27.89 (95% interval 20.00 to 38.88) over a baseline of 1.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 46.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-02-18: before 29% (697 of 2367), after 28% (287 of 1007)

## Leakage
- Signals with any linked tender: 1376. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 254 (26%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-02-18: before 29% (697 of 2367), after 28% (287 of 1007). Holds.

## Organisations
- 1471 organisations in the signals, 1458 found as buyers in the corpus (1445 exact name, 7 by name inside name, 6 by key words, 0 by national id); 13 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-01-13: Fundación Comarcas Mineras para la Formación y Promoción del Empleo (FUCOMI), Servicios de impartición del curso de Calderero Tubero de 710 horas en las instalaciones de FUCOMI en Turón Mieres. (ESPIN-11925339). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=WQJKWDvaszKrz3GQd5r6SQ%3D%3D)  
  **Predicted** If a Spanish buyer publishes a prior information notice on its PLACSP buyer profile, ahead of any contract notice and without sending it to the EU journal, expect its contract notice whose title contains the two rarest words of the prior notice's title within 365 days. Window closes 2024-01-13.  
  **Happened** 2023-01-16, 3 days later: Fundación Comarcas Mineras para la Formación y Promoción del Empleo (FUCOMI), Contratar servicios de profesional para la impartición de curso de Calderero Tubero. [placsp:11943817](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=aGpLa1MetZqiEJrVRqloyA%3D%3D)
- **Saw** 2023-05-23: Alcaldía del Concello de Foz, El objeto del presente contrato es la adquisición de un furgón , destinado al servicio de obras (ESPIN-12787383). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=JR5JCYRzCFctm4eBPtV6eQ%3D%3D)  
  **Predicted** If a Spanish buyer publishes a prior information notice on its PLACSP buyer profile, ahead of any contract notice and without sending it to the EU journal, expect its contract notice whose title contains the two rarest words of the prior notice's title within 365 days. Window closes 2024-05-22.  
  **Happened** 2023-05-29, 6 days later: Alcaldía del Concello de Foz, El objeto del presente contrato es la adquisición de dos furgonetas , destinado al servicio de obras. [placsp:12787381](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=V9JEi%2BTHG2tLAIVZdUs8KA%3D%3D)
- **Saw** 2023-11-16: Junta de Gobierno Local del Ayuntamiento de Sayalonga, Contrato de suministros para la ejecución de la actuación "Conectando Sayalonga: Proyecto smartvillage para la digitalización y sostenibilidad del comercio rural", en el marco del PRTR por procedimien (ESPIN-13728279). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=1ytG0HNeaxfIGlsa0Wad%2Bw%3D%3D)  
  **Predicted** If a Spanish buyer publishes a prior information notice on its PLACSP buyer profile, ahead of any contract notice and without sending it to the EU journal, expect its contract notice whose title contains the two rarest words of the prior notice's title within 365 days. Window closes 2024-11-15.  
  **Happened** 2024-01-01, 46 days later: Junta de Gobierno Local del Ayuntamiento de Sayalonga, Contrato de suministros para la ejecución de la actuación "Conectando Sayalonga: Proyecto smartvillage para la digitalización y sostenibilidad del comercio rural", en el marco del PRTR por procedimiento abierto para los Lotes 5, 7, 8, 9, 10 y 12”. [placsp:14057316](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=1s3Yu%2Beqi0uS81gZFETWmA%3D%3D)
- **Saw** 2025-03-27: Rectorado de la Universidad de Salamanca, Suministro, entrega e instalación de seis servidores para la infraestructura de virtualización de la Universidad de Salamanca (ESPIN-17008420). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=H8B7QrNb9DUS7pcxhTeWOg%3D%3D)  
  **Predicted** If a Spanish buyer publishes a prior information notice on its PLACSP buyer profile, ahead of any contract notice and without sending it to the EU journal, expect its contract notice whose title contains the two rarest words of the prior notice's title within 365 days. Window closes 2026-03-27.  
  **Happened** 2025-12-19, 267 days later: Rectorado de la Universidad de Salamanca, Suministro, entrega, instalación y despliegue de un sistema de altas prestaciones basado en la arquitectura lustre para la Usal: lote 1: 4 servidores de metadatos y datos, 1 cabina de almacenamiento de objetos, y 1 cabina de almacenamiento de metadatos. Lote 2: 2 servidores de cabecera y acceso. Lote 3:1 cabina de discos para virtualización. [ted:848709-2025](https://ted.europa.eu/en/notice/-/detail/848709-2025)
- **Saw** 2025-09-22: Jefatura de Asuntos Económicos del Mando de Apoyo Logístico, Mantenimiento de coches de viajeros de ferrocarril del ET (ESPIN-18024841). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=T7HQQWQiWolq1DdmE7eaXg%3D%3D)  
  **Predicted** If a Spanish buyer publishes a prior information notice on its PLACSP buyer profile, ahead of any contract notice and without sending it to the EU journal, expect its contract notice whose title contains the two rarest words of the prior notice's title within 365 days. Window closes 2026-09-22.  
  **Happened** 2026-01-22, 122 days later: Jefatura de Asuntos Económicos del Mando de Apoyo Logístico, Mantenimiento de coches de viajeros de ferrocarril del ET. [ted:46469-2026](https://ted.europa.eu/en/notice/-/detail/46469-2026)

Signals with no tender (false alarms): 2023-01-03 Junta de Gobierno del Ayuntamiento de Lepe (ESPIN-11856493); 2024-03-08 Alcaldía del Ayuntamiento de Cuevas Bajas (ESPIN-14510289); 2025-01-17 Ineco-Comité de Dirección (ESPIN-16492236).
Tenders with no signal (misses): [ted:824622-2026](https://ted.europa.eu/en/notice/-/detail/824622-2026) 2026-11-27; [ted:824697-2026](https://ted.europa.eu/en/notice/-/detail/824697-2026) 2026-11-27; [ted:824726-2026](https://ted.europa.eu/en/notice/-/detail/824726-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-01 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-portal-es-placsp-all-calls.jsonl (424873 tenders). Thresholds: lab/bench.py, top of file.

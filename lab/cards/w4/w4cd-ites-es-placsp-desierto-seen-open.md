# PROVEN: Spain: a PLACSP tender that was open in the feed ends deserted (no valid bid) and the same object comes back

**Idea.** When a Spanish tender on the national platform ends deserted (desierto: nobody bid or no bid was valid), the need stays and the same buyer opens a new file for the same object, later than after a withdrawal by the buyer.
**Rule.** If a PLACSP tender file is recorded as deserted (desierto) with no lot awarded, expect a new tender file from the same buyer whose title starts with the same words within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** PLACSP open data, feed 643 (licitaciones publicadas en perfiles del contratante de la Plataforma), monthly zip files

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 13692 in the file, 13691 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 35%: 4841 of 13691 (95% interval 35% to 36%) |
| Baseline 1: same organisations, random days away from the signal's own window | 12% (organisation level; after the signal: 35%; n=13606) |
| Baseline 2: matched organisations without the signal | 0.0% (866 control organisations) |
| Same organisations, same length of time just before the signal | 20% |
| Lift over random days | 3.07 (95% interval 2.92 to 3.24) |
| Lift over matched organisations | 849.39 (95% interval 373.69 to 1930.64) |
| Lead time (signal to tender) | median 31.0 days; middle half 12.0 to 71.0; 51% at least 30 days ahead (n=4841) |
| Real tenders in scope | 276110; caught 7206 (2.6%); missed 268904 |
| Of those in Viran's dataset | 167 in scope, 0 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 13691 | 29% (3975) | 2.0% (5407 of 276110) | 3.67 |
| balanced | 180 | 13691 | 35% (4841) | 2.6% (7206 of 276110) | 3.07 |
| wide | 365 | 13691 | 43% (5824) | 3.7% (10258 of 276110) | 2.56 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 13691 scoreable signals (need 30)
- PASS **hit rate**: 35%, 95% interval 35% to 36% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.07 (95% interval 2.92 to 3.24) over a baseline of 12%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 849.39 (95% interval 373.69 to 1930.64) over a baseline of 0.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 31.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-05-29: before 36% (3476 of 9609), after 33% (1365 of 4082)

## Leakage
- Signals with any linked tender: 6074. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 725 (15%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-05-29: before 36% (3476 of 9609), after 33% (1365 of 4082). Holds.

## Organisations
- 3724 organisations in the signals, 3723 found as buyers in the corpus (1785 exact name, 0 by name inside name, 1 by key words, 1937 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-03-21: Pleno del Ayuntamiento de Camarena de la Sierra, Expediente 13/2024 ended "desierto": Aprovechamiento forestal de maderas del monte nº 218, denominado “Alto de los Poyales” Lote 45/2024. [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=yrLkQcLfJYzua%2Fi14w%2FPLA%3D%3D)  
  **Predicted** If a PLACSP tender file is recorded as deserted (desierto) with no lot awarded, expect a new tender file from the same buyer whose title starts with the same words within 365 days. Window closes 2024-09-17.  
  **Happened** 2024-04-02, 12 days later: Pleno del Ayuntamiento de Camarena de la Sierra, Aprovechamiento forestal de maderas del monte nº 218, denominado “Alto de los Poyales” Lote 45/2024. [placsp:14640808](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=E%2BLIjzcpM2P%2B3JAijKO%2Bkg%3D%3D)
- **Saw** 2025-03-27: Aena. Dirección de Contratación, Expediente DEA-41/2025 ended "desierto": Servicio De Jardineria En Los Aeropuertos De Lpa, Ace, Fue, Tfs Y Tfn. [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=qRusEUJ466e7JOCXkOhcDg%3D%3D)  
  **Predicted** If a PLACSP tender file is recorded as deserted (desierto) with no lot awarded, expect a new tender file from the same buyer whose title starts with the same words within 365 days. Window closes 2025-09-23.  
  **Happened** 2025-07-23, 118 days later: Aena. Dirección de Contratación, Servicio De Jardineria En Los Aeropuertos De Lpa, Ace, Fue, Tfs Y Tfn. [placsp:17724290](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=TzUyOdy%2BMEHyoM4us5k4vw%3D%3D)
- **Saw** 2025-04-11: Alcaldía del Ayuntamiento de El Ejido, Expediente 72 2025 ended "desierto": Uso común especial de espacios públicos, concretamente, en el recinto ferial de Venta Carmona, titularidad del Excmo.
Ayuntamiento de El Ejido, con ocasión de . [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=2Bal0h5IrzekU02jNGj1Fw%3D%3D)  
  **Predicted** If a PLACSP tender file is recorded as deserted (desierto) with no lot awarded, expect a new tender file from the same buyer whose title starts with the same words within 365 days. Window closes 2025-10-08.  
  **Happened** 2025-04-15, 4 days later: Alcaldía del Ayuntamiento de El Ejido, Autorizar el uso común especial de espacios públicos, concretamente, en el recinto ferial de Las Norias de Daza, titularidad del
Excmo. Ayuntamiento de El Ejido, con ocasión de la celebración de las Fiestas de San Francisco y San Indalecio 2025, que tendrá lugar durante el día 3 al 6 de julio de 20. [placsp:17132478](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=USDCTzwzPX2sNfRW6APEDw%3D%3D)
- **Saw** 2025-09-11: Alcaldía del Ayuntamiento de Lorqui, Expediente 23/2025 ended "desierto": Mejora de la accesibilidad física y sensorial del auditorio Enrique Tierno Galván de Lorquí. [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=br5ui4TBdEZrSd8H4b2soA%3D%3D)  
  **Predicted** If a PLACSP tender file is recorded as deserted (desierto) with no lot awarded, expect a new tender file from the same buyer whose title starts with the same words within 365 days. Window closes 2026-03-10.  
  **Happened** 2025-11-21, 71 days later: Alcaldía del Ayuntamiento de Lorqui, Mejora de la accesibilidad física y sensorial del Auditorio Enrique Tierno Galván (Albañilería). [placsp:18431832](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=nGMdoPAVdad9Zh%2FyRJgM8w%3D%3D)
- **Saw** 2025-09-22: Presidencia de la Autoridad Portuaria de la Bahía de Algeciras, Expediente 2025-061 ended "desierto": Suministro e instalación de un sistema de control de accesos en los carriles de salida de Acceso Norte. [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=rax2z%2Be5Mha9Hd5zqvq9cg%3D%3D)  
  **Predicted** If a PLACSP tender file is recorded as deserted (desierto) with no lot awarded, expect a new tender file from the same buyer whose title starts with the same words within 365 days. Window closes 2026-03-21.  
  **Happened** 2025-10-23, 31 days later: Presidencia de la Autoridad Portuaria de la Bahía de Algeciras, Suministro e instalación de un sistema de control de accesos en los carriles de salida de Acceso Norte. [placsp:18183873](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=HBxldjbnzpO7JOCXkOhcDg%3D%3D)

Signals with no tender (false alarms): 2024-02-01 Gerencia de Ferrocarrils de la Generalitat Valenciana; 2024-10-07 Alcaldía del Ayuntamiento de Estepona; 2025-05-14 Valenciana d'Estrategies i Recursos per a la Sostenibilitat Ambiental, Sociedad Anónima.
Tenders with no signal (misses): [ted:824626-2026](https://ted.europa.eu/en/notice/-/detail/824626-2026) 2026-11-27; [ted:824697-2026](https://ted.europa.eu/en/notice/-/detail/824697-2026) 2026-11-27; [ted:824726-2026](https://ted.europa.eu/en/notice/-/detail/824726-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2024-01-08 to 2026-11-27; plus lab/corpus_extra/w4cd-ites-es-placsp-calls.jsonl (260058 tenders). Thresholds: lab/bench.py, top of file.

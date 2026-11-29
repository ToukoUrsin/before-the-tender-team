# PARTIAL: Spain: state road project finally approved in the official gazette (project key) (tender side: TED + national platform PLACSP)

**Idea.** When the road directorate publishes the final approval of a project design in the BOE, the works tender quoting the same project key follows, typically within two years.
**Rule.** If a BOE section V-B notice publishes the approval of the public-display file and the final approval of a state road project and prints its project key (Clave), expect a tender quoting the same key (the works contract or its supervision contract) within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Boletín Oficial del Estado, section V-B (open data API, daily summaries)

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (13 of 82 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.99 to 1.02) over a baseline of 100%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (13% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 218 in the file, 147 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 38%: 56 of 147 (95% interval 31% to 46%) |
| Baseline 1: same organisations, random days away from the signal's own window | 100% (organisation level; after the signal: 100%; n=129) |
| Baseline 2: matched organisations without the signal | 100% (5 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.00 (95% interval 0.99 to 1.02) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.00 (95% interval 0.99 to 1.01) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 14 of 84 codes ever seen in a notice |
| Lead time (signal to tender) | median 271.5 days; middle half 111.8 to 514.8; 96% at least 30 days ahead (n=56) |
| Real tenders in scope | 2346; caught 163 (7.0%); missed 2183 |
| Of those in Viran's dataset | 2 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 193 | 22% (42) | 4.6% (108 of 2346) | 1.00 |
| balanced | 730 | 147 | 38% (56) | 7.0% (163 of 2346) | 1.00 |
| wide | 1095 | 94 | 45% (42) | 7.5% (176 of 2346) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 147 scoreable signals (need 30)
- PASS **hit rate**: 38%, 95% interval 31% to 46% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 13 of 82 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.99 to 1.02) over a baseline of 100%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 13% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 271.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-01-16: before 41% (42 of 103), after 32% (14 of 44)

## Leakage
- Signals with any linked tender: 82. Tender on or before the signal (and none after): 11. Same procedure as the signal: 0. Share not ahead: 13%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 84; already in a notice on or before the signal date: 14; only ever in awards, direct awards or prior notices (no call): 2.

## Out of time
- cut 2024-01-16: before 41% (42 of 103), after 32% (14 of 44). Holds.

## Organisations
- 21 organisations in the signals, 21 found as buyers in the corpus (0 exact name, 0 by name inside name, 0 by key words, 21 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-07-28: Dirección General de Carreteras, Anuncio de la Demarcación de Carreteras del Estado en Castilla y León Oriental sobre Resolución del Ministerio de Transportes, Movilidad y Agenda Urbana por la que se Aprueba el Expediente de Información Pública y Definitivamente el Proyecto de Trazado: ""Autovía del Duero, A-11. (12-BU-4690). [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2022-23888)  
  **Predicted** If a BOE section V-B notice publishes the approval of the public-display file and the final approval of a state road project and prints its project key (Clave), expect a tender quoting the same key (the works contract or its supervision contract) within 730 days. Window closes 2024-07-27.  
  **Happened** 2024-03-13, 594 days later: Dirección General de Carreteras, 12-BU-4690; 54.1001/23 Autovía del Duero, A-11. Tramo: Variante de Langa de Duero-Variante de Aranda de Duero. Provincia de Burgos.. [ted:153063-2024](https://ted.europa.eu/en/notice/-/detail/153063-2024)
- **Saw** 2022-12-19: Dirección General de Carreteras, Anuncio de la Demarcación de Carreteras del Estado en Cataluña sobre resolución del Ministerio de Transportes, Movilidad y Agenda Urbana de aprobación del expediente de información pública y, definitiva del proyecto de trazado: "Mejora de intersecciones y reordenación de accesos  (33-L-4320). [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2022-39664)  
  **Predicted** If a BOE section V-B notice publishes the approval of the public-display file and the final approval of a state road project and prints its project key (Clave), expect a tender quoting the same key (the works contract or its supervision contract) within 730 days. Window closes 2024-12-18.  
  **Happened** 2023-09-11, 266 days later: Dirección General de Carreteras, 33-L-4320; 54.642/23. Mejora de intersecciones y reordenación de accesos en la Carretera N-II, Travesía de Vilagrassa, del P.K. 503+470 Al 504+840. Provincia de Lleida. Plan de Recuperación, Transformación y Resiliencia, Next Generation EU. [placsp:S2817015G:C54232543200](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=5tOEXrk9Wwx%2FR5QFTlaM4A%3D%3D)
- **Saw** 2023-01-12: Dirección General de Carreteras, Anuncio de la Demarcación de Carreteras del Estado en Murcia de la Resolución del Ministerio de Transportes, Movilidad y Agenda Urbana por la que se aprueba el expediente de Información Pública y definitivamente el Proyecto de Trazado "Mejora de la seguridad vial del enlace en la (33-MU-6250). [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2023-919)  
  **Predicted** If a BOE section V-B notice publishes the approval of the public-display file and the final approval of a state road project and prints its project key (Clave), expect a tender quoting the same key (the works contract or its supervision contract) within 730 days. Window closes 2025-01-11.  
  **Happened** 2023-03-27, 74 days later: Dirección General de Carreteras, 33-MU-6250; 54.16/23. Mejora de la Seguridad Vial del enlace en la A-7 en el PK 575+000 y la N-344. T.M. Murcia. Provincia de Murcia.. Plan de Recuperación, Transformación y Resiliencia, Next Generation EU.. [ted:181684-2023](https://ted.europa.eu/en/notice/-/detail/181684-2023)
- **Saw** 2024-04-19: Dirección General de Carreteras, Anuncio de la Demarcación de Carreteras del Estado en la Comunidad Valenciana sobre la aprobación del expediente de información pública y definitiva del proyecto de trazado "Humanización de las travesías de las carreteras del estado en Vinaròs. Provincia de Castellón". Clave 33-C (33-CS-6010). [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2024-14195)  
  **Predicted** If a BOE section V-B notice publishes the approval of the public-display file and the final approval of a state road project and prints its project key (Clave), expect a tender quoting the same key (the works contract or its supervision contract) within 730 days. Window closes 2026-04-19.  
  **Happened** 2024-08-08, 111 days later: Dirección General de Carreteras, 33-CS-6010; 54.571/24. Ejecución de las obras del proyecto: “mejora de las travesías de las carreteras del estado en Vinaròs. Provincia Castellón”. Plan de Recuperación, Transformación y Resiliencia, Next Generation EU.. [ted:477920-2024](https://ted.europa.eu/en/notice/-/detail/477920-2024)
- **Saw** 2024-07-03: Dirección General de Carreteras, Anuncio de la Demarcación de Carreteras del Estado en Castilla y León Oriental por el que se publica la aprobación del expediente de información pública y definitivamente el Proyecto de Trazado: "Mejora de una intersección en la carretera N-234 de Sagunto a Burgos en el pp.kk. 38 (33-SO-3430). [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2024-24930)  
  **Predicted** If a BOE section V-B notice publishes the approval of the public-display file and the final approval of a state road project and prints its project key (Clave), expect a tender quoting the same key (the works contract or its supervision contract) within 730 days. Window closes 2026-07-03.  
  **Happened** 2025-11-27, 512 days later: Dirección General de Carreteras, 33-SO-3430; 54.944/25 Proyecto de mejora de una intersección en la carretera N-234 de Sagunto a Burgos en el PP.KK. 385,060 T.M. Cabrejas del Pinar. Provincia Soria. [placsp:S2817015G:C54254234300](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=xTep5jTI7RDN3k3tjedSGw%3D%3D)

Signals with no tender (false alarms): 2021-03-10 Dirección General de Carreteras (19-PO-4920); 2023-03-14 Dirección General de Carreteras (33-PO-4910); 2024-01-16 Dirección General de Carreteras (33-ZA-3720).
Tenders with no signal (misses): [ted:820739-2026](https://ted.europa.eu/en/notice/-/detail/820739-2026) 2026-11-26; [placsp:S2817015G:C51260826003](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=9c1b%2F3Vuj6jua%2Fi14w%2FPLA%3D%3D) 2026-11-24; [boe:BOE-B-2026-38158](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2026-38158) 2026-11-20.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4pi-es-boe-va-placsp-infra.jsonl (21407 tenders). Thresholds: lab/bench.py, top of file.

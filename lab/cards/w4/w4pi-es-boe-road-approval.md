# PARTIAL: Spain: state road project finally approved in the official gazette (project key)

**Idea.** When the road directorate publishes the final approval of a project design in the BOE, the works tender quoting the same project key follows, typically within two years.
**Rule.** If a BOE section V-B notice publishes the approval of the public-display file and the final approval of a state road project and prints its project key (Clave), expect a tender quoting the same key (the works contract or its supervision contract) within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Boletín Oficial del Estado, section V-B (open data API, daily summaries)

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (13 of 81 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.98 to 1.02) over a baseline of 100%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (15% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 218 in the file, 147 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 36%: 53 of 147 (95% interval 29% to 44%) |
| Baseline 1: same organisations, random days away from the signal's own window | 100% (organisation level; after the signal: 100%; n=128) |
| Baseline 2: matched organisations without the signal | 100% (5 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.00 (95% interval 0.98 to 1.02) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.00 (95% interval 0.99 to 1.01) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 14 of 84 codes ever seen in a notice |
| Lead time (signal to tender) | median 272.0 days; middle half 112.0 to 517.0; 98% at least 30 days ahead (n=53) |
| Real tenders in scope | 2036; caught 135 (6.6%); missed 1901 |
| Of those in Viran's dataset | 2 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 193 | 21% (40) | 4.3% (88 of 2036) | 1.00 |
| balanced | 730 | 147 | 36% (53) | 6.6% (135 of 2036) | 1.00 |
| wide | 1095 | 94 | 44% (41) | 7.2% (147 of 2036) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 147 scoreable signals (need 30)
- PASS **hit rate**: 36%, 95% interval 29% to 44% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 13 of 81 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.98 to 1.02) over a baseline of 100%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 15% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 272.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-01-16: before 39% (40 of 103), after 30% (13 of 44)

## Leakage
- Signals with any linked tender: 81. Tender on or before the signal (and none after): 12. Same procedure as the signal: 0. Share not ahead: 15%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 84; already in a notice on or before the signal date: 14; only ever in awards, direct awards or prior notices (no call): 3.

## Out of time
- cut 2024-01-16: before 39% (40 of 103), after 30% (13 of 44). Holds.

## Organisations
- 21 organisations in the signals, 21 found as buyers in the corpus (0 exact name, 0 by name inside name, 0 by key words, 21 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-04-09: Dirección General de Carreteras, Anuncio de la Demarcación de Carreteras del Estado en Andalucía Oriental sobre aprobación del expediente de Información Pública y Oficial y la aprobación definitiva del Proyecto de Trazado "Actuaciones de Mejora en los Enlaces AP-46 con MA- 20 y AP-46 con MA-3404" redactado con f (15-MA-4950). [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2021-16965)  
  **Predicted** If a BOE section V-B notice publishes the approval of the public-display file and the final approval of a state road project and prints its project key (Clave), expect a tender quoting the same key (the works contract or its supervision contract) within 730 days. Window closes 2023-04-09.  
  **Happened** 2021-07-30, 112 days later: Dirección General de Carreteras, 30.339/21-6; AT-MA-4950 — Inspección y control durante la ejecución de las obras en régimen de concesión: 15-MA-4950 — Actuaciones de mejora en los enlaces AP-46 con MA-20 y AP-46 con MA-3404. Provincia de Málaga. [ted:387435-2021](https://ted.europa.eu/en/notice/-/detail/387435-2021)
- **Saw** 2022-07-12: Dirección General de Carreteras, Anuncio de la Demarcación de Carreteras del Estado en Extremadura por el que se publica la Resolución del Ministerio de Transportes, Movilidad y Agenda Urbana en la que se aprueba el expediente de Información Pública y Definitiva del Proyecto de Trazado: "Seguridad vial. Reordena (33-CC-3650). [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2022-22719)  
  **Predicted** If a BOE section V-B notice publishes the approval of the public-display file and the final approval of a state road project and prints its project key (Clave), expect a tender quoting the same key (the works contract or its supervision contract) within 730 days. Window closes 2024-07-11.  
  **Happened** 2023-04-10, 272 days later: Dirección General de Carreteras, 33-CC-3650; 54.111/23. Ejecución de las obras del proyecto: Reordenación de accesos y mejora de la movilidad y accesibilidad peatonal en las carreteras N-5, PP.KK. 253+445 al 254+860, y N-521, PP.KK. 0+000 al 1+650. T.M. de Trujillo. Provincia de Cáceres. Plan de Recuperación, Transformación y Resiliencia, Next Generation EU. Expediente: 254231036500.. [boe:BOE-B-2023-10292](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2023-10292)
- **Saw** 2022-07-28: Dirección General de Carreteras, Anuncio de la Demarcación de Carreteras del Estado en Castilla y León Oriental sobre Resolución del Ministerio de Transportes, Movilidad y Agenda Urbana por la que se Aprueba el Expediente de Información Pública y Definitivamente el Proyecto de Trazado: ""Autovía del Duero, A-11. (12-BU-4690). [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2022-23888)  
  **Predicted** If a BOE section V-B notice publishes the approval of the public-display file and the final approval of a state road project and prints its project key (Clave), expect a tender quoting the same key (the works contract or its supervision contract) within 730 days. Window closes 2024-07-27.  
  **Happened** 2024-03-13, 594 days later: Dirección General de Carreteras, 12-BU-4690; 54.1001/23 Autovía del Duero, A-11. Tramo: Variante de Langa de Duero-Variante de Aranda de Duero. Provincia de Burgos.. [ted:153063-2024](https://ted.europa.eu/en/notice/-/detail/153063-2024)
- **Saw** 2023-03-24: Dirección General de Carreteras, Anuncio de la Demarcación de Carreteras del Estado en Extremadura por el que se publica la Resolución de la Dirección General de Carreteras en la que se aprueba el expediente de Información Pública y Definitiva del proyecto de Trazado: "Mejora de la movilidad y de la seguridad vi (33-BA-4390). [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2023-8419)  
  **Predicted** If a BOE section V-B notice publishes the approval of the public-display file and the final approval of a state road project and prints its project key (Clave), expect a tender quoting the same key (the works contract or its supervision contract) within 730 days. Window closes 2025-03-23.  
  **Happened** 2023-06-13, 81 days later: Dirección General de Carreteras, 30.368/22; AC 507/23 Control y vigilancia de las obras 33-BA-4350; 33-BA-4360; 33-BA-4390 y 33-BA-4370. Provincia de Badajoz. Plan de Recuperación, Transformación y Resiliencia, Next Generation EU. [ted:352027-2023](https://ted.europa.eu/en/notice/-/detail/352027-2023)
- **Saw** 2024-07-03: Dirección General de Carreteras, Anuncio de la Demarcación de Carreteras del Estado en Castilla y León Oriental por el que se publica la aprobación del expediente de información pública y definitivamente el Proyecto de Trazado: "Mejora de una intersección en la carretera N-234 de Sagunto a Burgos en el pp.kk. 38 (33-SO-3430). [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2024-24930)  
  **Predicted** If a BOE section V-B notice publishes the approval of the public-display file and the final approval of a state road project and prints its project key (Clave), expect a tender quoting the same key (the works contract or its supervision contract) within 730 days. Window closes 2026-07-03.  
  **Happened** 2025-12-02, 517 days later: Dirección General de Carreteras, 33-SO-3430; 54.944/25 Proyecto de mejora de una intersección en la carretera N-234 de Sagunto a Burgos en el PP.KK. 385,060 T.M. Cabrejas del Pinar. Provincia Soria. Expediente: C54254234300.. [boe:BOE-B-2025-44631](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2025-44631)

Signals with no tender (false alarms): 2021-03-10 Dirección General de Carreteras (19-PO-4920); 2023-03-14 Dirección General de Carreteras (33-PO-4910); 2024-01-16 Dirección General de Carreteras (33-ZA-3720).
Tenders with no signal (misses): [ted:820739-2026](https://ted.europa.eu/en/notice/-/detail/820739-2026) 2026-11-26; [boe:BOE-B-2026-38158](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2026-38158) 2026-11-20; [ted:801582-2026](https://ted.europa.eu/en/notice/-/detail/801582-2026) 2026-11-18.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4pi-es-boe-va-infra.jsonl (16372 tenders). Thresholds: lab/bench.py, top of file.

# PARTIAL: Andalusia: regional water directorate puts a construction project on public display (BOJA)

**Idea.** A regional water or road project must be put on public display (project, list of affected land) and approved before its works can be tendered; the notices are in the regional gazette months to years before the works call.
**Rule.** If the Andalusian water directorate puts a construction project on public display in the BOJA (información pública of the project, usually with the list of affected land), expect a works tender from the regional water bodies that names the same town(s) within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Boletín Oficial de la Junta de Andalucía (BOJA), section 5.2 (other official notices), every issue read from the public issue pages

**Verdict: PARTIAL.** fails: holds after the cut date (cut 2023-02-13: before 53% (26 of 49), after 14% (3 of 21))

| | |
|---|---|
| Signals | 92 in the file, 70 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 41%: 29 of 70 (95% interval 31% to 53%) |
| Baseline 1: same organisations, random days away from the signal's own window | 3.9% (organisation level; after the signal: 41%; n=70) |
| Baseline 2: matched organisations without the signal | 0.3% (5 control organisations) |
| Same organisations, same length of time just before the signal | 13% |
| Lift over random days | 9.22 (95% interval 3.05 to 27.86) |
| Lift over matched organisations | 42.14 (95% interval 4.03 to 440.72) |
| Lead time (signal to tender) | median 342.0 days; middle half 235.0 to 525.0; 100% at least 30 days ahead (n=29) |
| Real tenders in scope | 275; caught 26 (9.4%); missed 249 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 79 | 20% (16) | 4.7% (13 of 275) | 4.32 |
| balanced | 730 | 70 | 41% (29) | 9.4% (26 of 275) | 9.22 |
| wide | 1095 | 65 | 48% (31) | 11% (31 of 275) | 9.71 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 70 scoreable signals (need 30)
- PASS **hit rate**: 41%, 95% interval 31% to 53% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 9.22 (95% interval 3.05 to 27.86) over a baseline of 3.9%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 42.14 (95% interval 4.03 to 440.72) over a baseline of 0.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 342.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-02-13: before 53% (26 of 49), after 14% (3 of 21)

## Leakage
- Signals with any linked tender: 41. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-02-13: before 53% (26 of 49), after 14% (3 of 21). Does not hold.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-02-02: Junta de Andalucía: administración del agua (Dirección General de Infraestructuras del Agua y organismos de la consejería de agua), Anuncio de 26 de enero de 2022, de la Delegación Territorial de Agricultura, Ganadería y Pesca en Jaén, por el que se publica el acuerdo de la Dirección General de Infraestructuras del Agua, por el que se abre un periodo de inform | Proyecto: proyecto de ampliación de la EDAR de Los Villares (Jaén) (BOJA-2022-22-99). [source](https://www.juntadeandalucia.es/boja/2022/22/99)  
  **Predicted** If the Andalusian water directorate puts a construction project on public display in the BOJA (información pública of the project, usually with the list of affected land), expect a works tender from the regional water bodies that names the same town(s) within 730 days. Window closes 2024-02-02.  
  **Happened** 2023-07-12, 525 days later: Junta de Andalucía: administración del agua (Dirección General de Infraestructuras del Agua y organismos de la consejería de agua), obras de depuración en castillo de locubín y los villares (jaén). [junta-and:CONTR-2023-0000236891](https://www.juntadeandalucia.es/haciendayadministracionpublica/apl/pdc_sirec/perfiles-licitaciones/detalle-licitacion.jsf?idExpediente=570712)
- **Saw** 2022-05-30: Junta de Andalucía: administración del agua (Dirección General de Infraestructuras del Agua y organismos de la consejería de agua), Anuncio de 24 de mayo de 2022, de la Delegación Territorial de Agricultura, Ganadería y Pesca en Sevilla, por el que se publica el Acuerdo de la Dirección General de Infraestructuras del Agua, por el que se abre un periodo de info | Proyecto: Proyecto de Mejora del Eje Écija-Osuna del Sistema de Aba (BOJA-2022-101-75). [source](https://www.juntadeandalucia.es/boja/2022/101/75)  
  **Predicted** If the Andalusian water directorate puts a construction project on public display in the BOJA (información pública of the project, usually with the list of affected land), expect a works tender from the regional water bodies that names the same town(s) within 730 days. Window closes 2024-05-29.  
  **Happened** 2023-01-20, 235 days later: Junta de Andalucía: administración del agua (Dirección General de Infraestructuras del Agua y organismos de la consejería de agua), Obras Mejora de Abastecimiento en Alta del Eje Écija ¿ Osuna. [junta-and:CONTR-2022-0000923330](https://www.juntadeandalucia.es/haciendayadministracionpublica/apl/pdc_sirec/perfiles-licitaciones/detalle-licitacion.jsf?idExpediente=504806)
- **Saw** 2022-06-20: Junta de Andalucía: administración del agua (Dirección General de Infraestructuras del Agua y organismos de la consejería de agua), Anuncio de 10 de junio de 2022, de la Delegación Territorial de Agricultura, Ganadería y Pesca en Almería, por el que se publica el Acuerdo de 22 de marzo de 2022, de la Dirección General de Infraestructura del Agua, por el que se | Proyecto: Proyecto de garantía de abastecimiento en alta de agua de (BOJA-2022-116-56). [source](https://www.juntadeandalucia.es/boja/2022/116/56)  
  **Predicted** If the Andalusian water directorate puts a construction project on public display in the BOJA (información pública of the project, usually with the list of affected land), expect a works tender from the regional water bodies that names the same town(s) within 730 days. Window closes 2024-06-19.  
  **Happened** 2023-01-02, 196 days later: Consejería de Agricultura, Pesca, Agua y Desarrollo Rural. Dirección General de Infraestructuras del Agua., GARANTÍA DE ABASTECIMIENTO EN ALTA DE AGUA DESALADA EN EL TÉRMINO MUNICIPAL DE EL EJIDO (ALMERÍA). [ted:303-2023](https://ted.europa.eu/en/notice/-/detail/303-2023)
- **Saw** 2022-12-16: Junta de Andalucía: administración del agua (Dirección General de Infraestructuras del Agua y organismos de la consejería de agua), Anuncio de 12 de diciembre de 2022, de la Delegación Territorial de Agricultura, Pesca, Agua y Desarrollo Rural en Granada, por el que se somete a información pública el proyecto de acondicionamiento y mejora de la EDAR de Montejí | Proyecto: proyecto de acondicionamiento y mejora de la EDAR de Mont (BOJA-2022-240-58). [source](https://www.juntadeandalucia.es/boja/2022/240/58)  
  **Predicted** If the Andalusian water directorate puts a construction project on public display in the BOJA (información pública of the project, usually with the list of affected land), expect a works tender from the regional water bodies that names the same town(s) within 730 days. Window closes 2024-12-15.  
  **Happened** 2024-08-29, 622 days later: Junta de Andalucía: administración del agua (Dirección General de Infraestructuras del Agua y organismos de la consejería de agua), obras de depuración en montejícar (granada) y torres (jaén ). [junta-and:CONTR-2023-0000896908](https://www.juntadeandalucia.es/haciendayadministracionpublica/apl/pdc_sirec/perfiles-licitaciones/detalle-licitacion.jsf?idExpediente=711596)
- **Saw** 2024-03-27: Junta de Andalucía: administración del agua (Dirección General de Infraestructuras del Agua y organismos de la consejería de agua), Anuncio de 21 de marzo de 2024, de la Delegación Territorial de Agricultura, Pesca, Agua y Desarrollo Rural en Cádiz, por el que se da publicidad al acuerdo de la Dirección General de Infraestructuras del Agua, por el que se abre  | Proyecto: proyecto «Renaturalización del río Palmones, en las proxi (BOJA-2024-61-67). [source](https://www.juntadeandalucia.es/boja/2024/61/67)  
  **Predicted** If the Andalusian water directorate puts a construction project on public display in the BOJA (información pública of the project, usually with the list of affected land), expect a works tender from the regional water bodies that names the same town(s) within 730 days. Window closes 2026-03-27.  
  **Happened** 2025-03-04, 342 days later: Junta de Andalucía: administración del agua (Dirección General de Infraestructuras del Agua y organismos de la consejería de agua), obra renaturalización río palmones núcleo urban los barrios. [junta-and:CONTR-2024-0000665442](https://www.juntadeandalucia.es/haciendayadministracionpublica/apl/pdc_sirec/perfiles-licitaciones/detalle-licitacion.jsf?idExpediente=785377)

Signals with no tender (false alarms): 2022-01-25 Junta de Andalucía: administración del agua (Dirección General de Infraestructuras del Agua y organismos de la consejería de agua) (BOJA-2022-16-85); 2022-06-16 Junta de Andalucía: administración del agua (Dirección General de Infraestructuras del Agua y organismos de la consejería de agua) (BOJA-2022-114-55); 2023-04-03 Junta de Andalucía: administración del agua (Dirección General de Infraestructuras del Agua y organismos de la consejería de agua) (BOJA-2023-63-75).
Tenders with no signal (misses): [ted:814673-2026](https://ted.europa.eu/en/notice/-/detail/814673-2026) 2026-11-24; [junta-and:CONTR-2026-0000344225](https://www.juntadeandalucia.es/haciendayadministracionpublica/apl/pdc_sirec/perfiles-licitaciones/detalle-licitacion.jsf?idExpediente=1039175) 2026-11-24; [ted:808167-2026](https://ted.europa.eu/en/notice/-/detail/808167-2026) 2026-11-20.

Corpus: 4,720,359 notices (2,120,847 calls), 2017-04-17 to 2026-11-26; plus lab/corpus_extra/w4pi-es-and-junta-works.jsonl (696 tenders). Thresholds: lab/bench.py, top of file.

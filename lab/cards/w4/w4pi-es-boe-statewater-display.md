# PROVEN: Spain: state water body puts a construction project on public display (BOE)

**Idea.** A state water project must be put on public display (project, environmental study, list of affected land) and approved before its works can be tendered; the notices are in the state gazette months to years before the works call.
**Rule.** If a Spanish state water body puts a construction project on public display in the BOE (información pública of the project, usually with the list of affected land), expect a works tender for the same project from a state water body within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Boletín Oficial del Estado (BOE), section V-B (other official notices), daily summaries from the BOE open-data API

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 352 in the file, 252 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 42%: 105 of 252 (95% interval 36% to 48%) |
| Baseline 1: same organisations, random days away from the signal's own window | 1.7% (organisation level; after the signal: 42%; n=252) |
| Baseline 2: matched organisations without the signal | 0% (5 control organisations) |
| Same organisations, same length of time just before the signal | 5.2% |
| Lift over random days | 21.60 (95% interval 8.87 to 52.62) |
| Lift over matched organisations | 211.00 (95% interval 13.18 to 3377.22) |
| Lead time (signal to tender) | median 205.0 days; middle half 132.0 to 353.0; 100% at least 30 days ahead (n=105) |
| Real tenders in scope | 1003; caught 180 (18%); missed 823 |
| Of those in Viran's dataset | 1 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 298 | 35% (104) | 13% (130 of 1003) | 20.68 |
| balanced | 730 | 252 | 42% (105) | 18% (180 of 1003) | 21.60 |
| wide | 1095 | 197 | 46% (91) | 20% (199 of 1003) | 21.11 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 252 scoreable signals (need 30)
- PASS **hit rate**: 42%, 95% interval 36% to 48% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 21.60 (95% interval 8.87 to 52.62) over a baseline of 1.7%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 211.00 (95% interval 13.18 to 3377.22) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 205.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-08-14: before 43% (76 of 176), after 38% (29 of 76)

## Leakage
- Signals with any linked tender: 162. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-08-14: before 43% (76 of 176), after 38% (29 of 76). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-09-28: Organismos estatales del agua (España), Dirección General del Agua: Anuncio de la Subdirección General de Dominio Público Hidráulico e Infraestructuras de la Dirección General del Agua del Ministerio para la Transición Ecológica y el Reto Demográfico, relativo a la información pública de la relación de bienes y derechos afectados y el "Pr (BOE-B-2021-40196). [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2021-40196)  
  **Predicted** If a Spanish state water body puts a construction project on public display in the BOE (información pública of the project, usually with the list of affected land), expect a works tender for the same project from a state water body within 730 days. Window closes 2023-09-28.  
  **Happened** 2022-09-16, 353 days later: Organismos estatales del agua (España), Ejecución de las obras y puesta en marcha/explotación en pruebas del Proyecto de construcción “Adecuación de la EDAR de Beas- San Juan del Puerto- Trigueros (Huelva)”, Fase 1. [placsp:A50736784:ACE/421.02/22/OBRA/01](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=Bsfu1M%2F3gB2rz3GQd5r6SQ%3D%3D)
- **Saw** 2022-07-05: Organismos estatales del agua (España), Confederación Hidrográfica del Miño-Sil: Anuncio de la Confederación Hidrográfica del Miño-Sil O.A., por el que se somete a información pública el "Proyecto de mejora y ampliación de la Senda da Covicha en el T.M. de Mondariz (Pontevedra). PdM MIÑO-SIL ES010_3_CHCH0XCET29WP2537". Clave M1.444-255/21 (BOE-B-2022-21983). [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2022-21983)  
  **Predicted** If a Spanish state water body puts a construction project on public display in the BOE (información pública of the project, usually with the list of affected land), expect a works tender for the same project from a state water body within 730 days. Window closes 2024-07-04.  
  **Happened** 2022-09-30, 87 days later: Organismos estatales del agua (España), Proyecto de mejora y ampliación de la senda da Covicha en el T.M de Mondariz (Pontevedra). PDM Miño-Sil ES010_3_CHCH0XCET29WP2537.. [placsp:Q3200109A:152/22/DT/PA/OB](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=VUxQgJs5fWAuf4aBO%2BvQlQ%3D%3D)
- **Saw** 2023-08-22: Organismos estatales del agua (España), DG Desarrollo Rural (regadíos): Resolución de la Dirección General de Desarrollo Rural, Innovación y Formación Agroalimentaria del Ministerio de Agricultura, Pesca y Alimentación, por la que se acuerda someter a información pública el Estudio de Impacto Ambiental y el "Proyecto de consolidación de l (BOE-B-2023-24293). [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2023-24293)  
  **Predicted** If a Spanish state water body puts a construction project on public display in the BOE (información pública of the project, usually with the list of affected land), expect a works tender for the same project from a state water body within 730 days. Window closes 2025-08-21.  
  **Happened** 2024-03-14, 205 days later: Organismos estatales del agua (España), Contrato de ejecución de obra correspondiente al “Proyecto de consolidación de la zona regable con la mejora del aprovechamiento y gestión de los recursos de aguas no convencionales para la Comunidad de Regantes trasvase Tajo‐Segura de Totana (Murcia)”. [placsp:A82535303:C-300403-EO-MU24](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=L%2B%2BkQbJlPjJSYrkJkLlFdw%3D%3D)
- **Saw** 2024-01-18: Organismos estatales del agua (España), Dirección General del Agua: Anuncio de la Subdirección General de Dominio Público Hidráulico e Infraestructuras de la Dirección General del Agua del Ministerio para la Transición Ecológica y el Reto Demográfico, relativo a la información pública del "Proyecto de la Nueva EDAR de A Illa de Arousa (Po (BOE-B-2024-1473). [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2024-1473)  
  **Predicted** If a Spanish state water body puts a construction project on public display in the BOE (información pública of the project, usually with the list of affected land), expect a works tender for the same project from a state water body within 730 days. Window closes 2026-01-17.  
  **Happened** 2024-05-29, 132 days later: Organismos estatales del agua (España), Ejecución de las obras y puesta en marcha del “Proyecto de la nueva EDAR de A Illa de Arousa (Pontevedra)” y su Adenda 04/24. Este contrato se encuentra en el marco de los contemplados en el Plan de Recuperación, Transformación y Resiliencia (PRTR) aprobado por el Consejo Europeo en Julio de 2020 y está cofinanciado por el Fondo de Reconstrucción de la UE (Next Generation EU).. [placsp:A50736784:ACE/807.01/24/OBRA/01](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=xrm%2FpniT17fs%2BnLj3vAg5A%3D%3D)
- **Saw** 2024-02-19: Organismos estatales del agua (España), Confederación Hidrográfica del Miño-Sil: Anuncio de la Confederación Hidrográfica del Miño-Sil, O.A., por el que se somete a información pública el "Proyecto de actuaciones de mejora en la red de saneamiento y en la E.D.A.R. de O Barco de Valdeorras (Ourense), PdM Miño-Sil ES010_3_CHCH0SET29SP2498". (BOE-B-2024-5741). [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2024-5741)  
  **Predicted** If a Spanish state water body puts a construction project on public display in the BOE (información pública of the project, usually with the list of affected land), expect a works tender for the same project from a state water body within 730 days. Window closes 2026-02-18.  
  **Happened** 2025-06-03, 470 days later: Organismos estatales del agua (España), Proyecto de mejora de la red de saneamiento en O Barco de Valdeorras (Ourense). Fase 1. Actuaciones en A Pobra, Mariñan, Avda. Portugal y Forcadela. PDM MIÑO-SIL CHCH0SBET29SP2498. [placsp:Q3200109A:88/25/DT/PAS/OB](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=iWNg8gqfGdt%2FR5QFTlaM4A%3D%3D)

Signals with no tender (false alarms): 2021-01-25 Organismos estatales del agua (España) (BOE-B-2021-3039); 2022-10-27 Organismos estatales del agua (España) (BOE-B-2022-33192); 2023-07-17 Organismos estatales del agua (España) (BOE-B-2023-21819).
Tenders with no signal (misses): [placsp:Q3017002A:O-12/24-08](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=tQFGILHe0x6AAM7L03kM8A%3D%3D) 2026-11-27; [placsp:Q3200109A:178/26/DT/PAS/OB](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=ez34SOL3qEhSYrkJkLlFdw%3D%3D) 2026-11-26; [ted:817554-2026](https://ted.europa.eu/en/notice/-/detail/817554-2026) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2014-05-23 to 2026-11-27; plus lab/corpus_extra/w4pi-es-placsp-statewater.jsonl (3640 tenders). Thresholds: lab/bench.py, top of file.

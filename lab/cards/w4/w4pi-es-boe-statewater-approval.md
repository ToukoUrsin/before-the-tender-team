# PROVEN: Spain: state water project approved after public display (BOE notice)

**Idea.** A state water project must be put on public display (project, environmental study, list of affected land) and approved before its works can be tendered; the notices are in the state gazette months to years before the works call.
**Rule.** If the BOE publishes the notice that a Spanish state water body has approved a construction project (approval of the public-display file or of the project), expect a works tender for the same project from a state water body within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Boletín Oficial del Estado (BOE), section V-B (other official notices), daily summaries from the BOE open-data API

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 69 in the file, 45 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 33%: 15 of 45 (95% interval 21% to 48%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0.3% (organisation level; after the signal: 33%; n=45) |
| Baseline 2: matched organisations without the signal | 0% (5 control organisations) |
| Same organisations, same length of time just before the signal | 13% |
| Lift over random days | 24.11 (95% interval 2.06 to 282.51) |
| Lift over matched organisations | 31.00 (95% interval 1.91 to 502.90) |
| Lead time (signal to tender) | median 90.0 days; middle half 44.0 to 121.0; 73% at least 30 days ahead (n=15) |
| Real tenders in scope | 1002; caught 35 (3.5%); missed 967 |
| Of those in Viran's dataset | 1 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 62 | 32% (20) | 3.5% (35 of 1002) | 30.45 |
| balanced | 730 | 45 | 33% (15) | 3.5% (35 of 1002) | 24.11 |
| wide | 1095 | 38 | 37% (14) | 3.6% (36 of 1002) | 21.75 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 45 scoreable signals (need 30)
- PASS **hit rate**: 33%, 95% interval 21% to 48% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 24.11 (95% interval 2.06 to 282.51) over a baseline of 0.3%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 31.00 (95% interval 1.91 to 502.90) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 90.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-05-12: before 34% (11 of 32), after 31% (4 of 13)

## Leakage
- Signals with any linked tender: 21. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (6.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-05-12: before 34% (11 of 32), after 31% (4 of 13). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-01-29: Organismos estatales del agua (España), Dirección General del Agua: Anuncio de la Subdirección General de Dominio Público Hidráulico e Infraestructuras de la Dirección General del Agua del Ministerio para la Transición Ecológica y el Reto Demográfico, relativo a la aprobación del Expediente de Información Pública y del Proyecto y Adenda d (BOE-B-2021-3691). [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2021-3691)  
  **Predicted** If the BOE publishes the notice that a Spanish state water body has approved a construction project (approval of the public-display file or of the project), expect a works tender for the same project from a state water body within 730 days. Window closes 2023-01-29.  
  **Happened** 2021-06-23, 145 days later: Organismos estatales del agua (España), Ejecución de las obras del proyecto constructivo, y su adenda, para la ampliación de las obras de protección de la planta desaladora del Bajo Almanzora (T.M. Cuevas del Almanzora, Almería).. [placsp:A83174524:OB/04/21](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=iTRhjZs2rBcSugstABGr5A%3D%3D)
- **Saw** 2022-06-16: Organismos estatales del agua (España), Dirección General del Agua: Anuncio de la Subdirección General de Dominio Público Hidráulico e Infraestructuras de la Dirección General del Agua del Ministerio para la Transición Ecológica y el Reto Demográfico, relativo a la aprobación técnica del proyecto de construcción del "Saneamiento y Depurac (BOE-B-2022-19287). [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2022-19287)  
  **Predicted** If the BOE publishes the notice that a Spanish state water body has approved a construction project (approval of the public-display file or of the project), expect a works tender for the same project from a state water body within 730 days. Window closes 2024-06-15.  
  **Happened** 2022-07-15, 29 days later: Organismos estatales del agua (España), Ejecución de las obras y puesta en marcha del “Proyecto de construcción de Saneamiento y depuración de los municipios de la cuenca alta del Río Guadiaro. EDAR y Colectores en Cortes de la Frontera (Málaga)” y “Proyecto de construcción de Saneamiento y depuración de los municipios de la cuenca alta del Río Guadiaro. EDAR y Colectores en Colmenar (Málaga)”,. [placsp:A50736784:ACE/314.04-05/22/OBRA/01](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=G1LaUUqgwbHnSoTX3z%2F7wA%3D%3D)
- **Saw** 2023-02-09: Organismos estatales del agua (España), Dirección General del Agua: Anuncio de la Subdirección General de Dominio Público Hidráulico e Infraestructuras de la Dirección General del Agua del Ministerio para la Transición Ecológica y el Reto Demográfico, relativo a la aprobación técnica del proyecto de ADECUACIÓN DE LA EDAR DE LUCENA DEL PUE (BOE-B-2023-4064). [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2023-4064)  
  **Predicted** If the BOE publishes the notice that a Spanish state water body has approved a construction project (approval of the public-display file or of the project), expect a works tender for the same project from a state water body within 730 days. Window closes 2025-02-08.  
  **Happened** 2023-06-08, 119 days later: Organismos estatales del agua (España), Contratación de obra para proyecto de adecuación de la estación depuradora de aguas residuales en Lucena del Puerto (Huelva).. [placsp:S2817039G:05.321-0207/2111](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=RE8WlbMUnwtQFSeKCRun4Q%3D%3D)
- **Saw** 2023-03-30: Organismos estatales del agua (España), Dirección General del Agua: Anuncio de la Subdirección General de Dominio Público Hidráulico e Infraestructuras de la Dirección General del Agua del Ministerio para la Transición Ecológica y el Reto Demográfico, relativo a la aprobación técnica del proyecto de "PROYECTO DE CONSTRUCCIÓN DEL EMISARIO  (BOE-B-2023-9294). [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2023-9294)  
  **Predicted** If the BOE publishes the notice that a Spanish state water body has approved a construction project (approval of the public-display file or of the project), expect a works tender for the same project from a state water body within 730 days. Window closes 2025-03-29.  
  **Happened** 2023-04-18, 19 days later: Organismos estatales del agua (España), Ejecución de las obras del “Proyecto de mejora de la depuración de Sanxenxo y saneamiento de Raxó (Pontevedra). Emisario submarino de Montalvo”, cofinanciado por el Fondo Europeo de Desarrollo Regional (FEDER).. [placsp:A50736784:ACE/806.02/23/OBRA/01](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=syhy1FEUZleXQV0WE7lYPw%3D%3D)
- **Saw** 2023-04-24: Organismos estatales del agua (España), Dirección General del Agua: Anuncio de la Subdirección General de Dominio Público Hidráulico e Infraestructuras de la Dirección General del Agua del Ministerio para la Transición Ecológica y el Reto Demográfico, relativo a la aprobación técnica del PROYECTO DE COLECTORES GENERALES, ESTACIÓN DE BOMBE (BOE-B-2023-12057). [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2023-12057)  
  **Predicted** If the BOE publishes the notice that a Spanish state water body has approved a construction project (approval of the public-display file or of the project), expect a works tender for the same project from a state water body within 730 days. Window closes 2025-04-23.  
  **Happened** 2023-07-23, 90 days later: Organismos estatales del agua (España), Ejecución de las obras y puesta en marcha del “Proyecto de colectores generales, Estación de Bombeo y EDAR de Barbate – Zahara de los Atunes. Saneamiento de la Janda (Cádiz)”. [placsp:A50736784:ACE/313.01/23/OBRA/01](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=EoUlEwJb4SGLAncw3qdZkA%3D%3D)

Signals with no tender (false alarms): 2021-03-09 Organismos estatales del agua (España) (BOE-B-2021-11636); 2022-06-21 Organismos estatales del agua (España) (BOE-B-2022-20054); 2023-05-12 Organismos estatales del agua (España) (BOE-B-2023-13972).
Tenders with no signal (misses): [placsp:Q3017002A:O-12/24-08](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=tQFGILHe0x6AAM7L03kM8A%3D%3D) 2026-11-27; [placsp:A50736784:ACE/108.05/26/OBRA/01.](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=nwFnp%2FpIfRjL1rX3q%2FMAPA%3D%3D) 2026-11-26; [placsp:Q3200109A:178/26/DT/PAS/OB](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=ez34SOL3qEhSYrkJkLlFdw%3D%3D) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2014-05-23 to 2026-11-27; plus lab/corpus_extra/w4pi-es-placsp-statewater.jsonl (3640 tenders). Thresholds: lab/bench.py, top of file.

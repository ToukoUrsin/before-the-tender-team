# PARTIAL: Spain: research agency equipment grants (EQC code), 2019 call, TED and national platform

**Idea.** When the Spanish State Research Agency lists a research body for an equipment grant, that body will tender the instrument and quote the grant code in the notice.
**Rule.** If a research body is on the AEI equipment grant list, expect its tender (contract notice on TED or on the national platform PLACSP, regional platforms included) quoting the same EQC code within 540 days of the list.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** AEI "Adquisición de equipamiento científico-técnico" 2019: proposal PDFs on aei.gob.es

**Verdict: PARTIAL.** fails: complete tender list (only matched tenders exist for this source: no baseline); fails: holds after the cut date (cut 2019-10-30: before 42% (231 of 552), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 552 in the file, 552 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 42%: 231 of 552 (95% interval 38% to 46%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Placebo: the code in a notice on or before the signal date | 0 of 315 codes ever seen in a notice |
| Lead time (signal to tender) | median 272.0 days; middle half 215.5 to 381.0; 100% at least 30 days ahead (n=231) |
| Real tenders in scope | 3116; caught 254 (8.2%); missed 2862 |
| Of those in Viran's dataset | 14 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 552 | 30% (166) | 5.3% (165 of 3116) | n/a |
| balanced | 540 | 552 | 42% (231) | 8.2% (254 of 3116) | n/a |
| wide | 730 | 552 | 52% (289) | 11% (350 of 3116) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- FAIL **complete tender list**: only matched tenders exist for this source: no baseline
- PASS **enough signals**: 552 scoreable signals (need 30)
- PASS **hit rate**: 42%, 95% interval 38% to 46% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 304 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: 552 of 552 dates are estimates; scored 14 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 272.0 days (need 30)
- FAIL **holds after the cut date**: cut 2019-10-30: before 42% (231 of 552), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 304. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 552. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 315; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 11.

## Out of time
- cut 2019-10-30: before 42% (231 of 552), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 84 organisations in the signals, 79 found as buyers in the corpus (2 exact name, 1 by name inside name, 1 by key words, 75 by national id); 5 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2019-10-30: UNIVERSIDAD DE SEVILLA, centre / instrument as printed: UNIVERSIDAD DE CENTRO DE Mejora de los microscopios y el equipamiento del SEVILLA INVESTIGACIÓN, laboratorio de preparación de muestras biológicas TECNOLOGÍA E del Servicio General de Microscopía de la INNOVACIÓN Univers (EQC2019-005656-P). [source](https://www.aei.gob.es/sites/default/files/convocatory_info/assistants/2025-10/RPRP_EQC2019_f.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (contract notice on TED or on the national platform PLACSP, regional platforms included) quoting the same EQC code within 540 days of the list. Window closes 2021-04-22.  
  **Happened** 2020-07-28, 272 days later: Rectorado de la Universidad de Sevilla, Mejora de los microscopios y el equipamiento del laboratorio de preparación de muestras biológicas del Servicio General de Microscopía de la Universidad de Sevilla.. [placsp:6188920](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=AvVbH5G5oUSmq21uxhbaVQ%3D%3D)
- **Saw** 2019-10-30: UNIVERSIDAD DE MALAGA, centre / instrument as printed: UNIVERSIDAD DE DPTO. FISIOLOGIA COMPOSICIÓN CORPORAL, CONDICIÓN FÍSICA, MALAGA HUMANA Y DE LA RENDIMIENTO Y SALUD CARDIOVASCULAR EN EDUCACION FISICA NIÑOS, ADULTOS, MAYORES Y ATLETAS. Y DEPORTIVA (EQC2019-005901-P). [source](https://www.aei.gob.es/sites/default/files/convocatory_info/assistants/2025-10/RPRP_EQC2019_f.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (contract notice on TED or on the national platform PLACSP, regional platforms included) quoting the same EQC code within 540 days of the list. Window closes 2021-04-22.  
  **Happened** 2020-06-01, 215 days later: Rectorado de la Universidad de Málaga, Suministro, instalación y puesta en marcha de un Densitómetro (absorción de Rayos X de energía dual) con destino Laboratorio de Fisiología del Ejercicio y composición corporal. Cofinanciado con fondos FEDER convocatoria 2019 en el marco del Plan Estatal de Investigación Científica y Técnica y de Innovación 2017-2020, EQC2019-005901-P. [placsp:5947679](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=sKuMQmUFm0LnSoTX3z%2F7wA%3D%3D)
- **Saw** 2019-10-30: UNIVERSIDAD DE MALAGA, centre / instrument as printed: UNIVERSIDAD DE DPTO. DERECHO INSTALACIÓN DE LABORATORIO DE ENCUESTAS MALAGA DEL ESTADO Y MULTICANAL-BIG DATA (SURVEY LAB) DEL CENTRO SOCIOLOGIA DE INVESTIGACIÓN SOCIAL APLICADA DE LA UNIVERSIDAD DE MÁLAGA (EQC2019-005991-P). [source](https://www.aei.gob.es/sites/default/files/convocatory_info/assistants/2025-10/RPRP_EQC2019_f.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (contract notice on TED or on the national platform PLACSP, regional platforms included) quoting the same EQC code within 540 days of the list. Window closes 2021-04-22.  
  **Happened** 2020-11-12, 379 days later: Rectorado de la Universidad de Málaga, Suministro de laboratorio de encuestas multicanal-big data (Survey Lab) del Centro de Investigación Social Aplicada de la Universidad de Málaga. Cofinanciación FEDER convocatoria 2019, Proyecto I+D+ì Plan 2017-2020, EQC2019-005991-P (3 lotes). [placsp:6603809](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=YAJBTF3n%2FikBPRBxZ4nJ%2Fg%3D%3D)
- **Saw** 2019-10-30: UNIVERSIDAD DE ALMERIA, centre / instrument as printed: UNIVERSIDAD DE CENTRO ANDALUZ Adquisición de un sistema de análisis mediante ALMERIA DE EVALUACIÓN Y técnicas de espectroscopía láser de la SEGUIMIENTO DEL concentración, isótopos estables e isotopómeros CAMBIO GLOBAL de (EQC2019-006673-P). [source](https://www.aei.gob.es/sites/default/files/convocatory_info/assistants/2025-10/RPRP_EQC2019_f.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (contract notice on TED or on the national platform PLACSP, regional platforms included) quoting the same EQC code within 540 days of the list. Window closes 2021-04-22.  
  **Happened** 2020-05-07, 190 days later: Rectorado de la Universidad de Almería, sistema de analisis espectrometría. [placsp:5761022](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=HoDbrpQ1cEt7h85%2Fpmmsfw%3D%3D)
- **Saw** 2019-10-30: UNIVERSIDAD DE CADIZ, centre / instrument as printed: UNIVERSIDAD DE INSTITUTO DE Equipamiento para la fabricación y caracterización CADIZ INVESTIGACIÓN EN avanzada de superficies micro-estructuradas INGENIERÍA Y (FACASUME) TECNOLOGÍAS AVANZADAS PARA LA INDUSTRIA DIGITAL DE (EQC2019-005674-P). [source](https://www.aei.gob.es/sites/default/files/convocatory_info/assistants/2025-10/RPRP_EQC2019_f.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (contract notice on TED or on the national platform PLACSP, regional platforms included) quoting the same EQC code within 540 days of the list. Window closes 2021-04-22.  
  **Happened** 2021-03-18, 505 days later: Rectorado de la Universidad de Cádiz, Equipamiento para la fabricación y caracterización avanzada de superficies micro-estructuradas, con destino en el Instituto de Investigación e Ingeniería y Tecnologías Avanzadas para la Industria Digital de Cádiz, de la Universidad de Cádiz . Cofinanciado por FEDER 80%, EQC2019-005674-P. Tres lotes: láser femtosegundo, tribómetro y difractómetro. [placsp:7057146](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=XcuJV6hCYSKiEJrVRqloyA%3D%3D)

Signals with no tender (false alarms): 2019-10-30 UNIVERSIDAD DE CADIZ (EQC2019-005447-P); 2019-10-30 UNIVERSIDAD DE VALENCIA (EQC2019-005585-P); 2019-10-30 INSTITUTO DE CIENCIAS FOTONICAS (EQC2019-005706-P).
Tenders with no signal (misses): [ted:826219-2026](https://ted.europa.eu/en/notice/-/detail/826219-2026) 2026-11-27; [ted:823753-2026](https://ted.europa.eu/en/notice/-/detail/823753-2026) 2026-11-26; [placsp:21008664](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=Yoww4V%2FcVYp70UvEyYJSGw%3D%3D) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2018-10-02 to 2026-11-27; plus lab/corpus_extra/w4-near-miss-es-eqc-notices-placsp.jsonl (37150 tenders). Thresholds: lab/bench.py, top of file.

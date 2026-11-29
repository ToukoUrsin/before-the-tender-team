# PARTIAL: Spain: research agency equipment grants (EQC code), calls of 2018, 2019, 2021, 2024 and 2025 together, TED and national platform

**Idea.** When the Spanish State Research Agency lists a research body for an equipment grant, that body will tender the instrument and quote the grant code in the notice.
**Rule.** If a research body is on the AEI equipment grant list, expect its tender (contract notice on TED or on the national platform PLACSP, regional platforms included) quoting the same EQC code within 540 days of the list.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** AEI "Adquisición de equipamiento científico-técnico" proposal and resolution PDFs (2018, 2019: aei.gob.es; 2021, 2024, 2025: copies hosted by Universidad de Málaga)

**Verdict: PARTIAL.** fails: complete tender list (only matched tenders exist for this source: no baseline)

| | |
|---|---|
| Signals | 1887 in the file, 1621 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 46%: 747 of 1621 (95% interval 44% to 49%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Placebo: the code in a notice on or before the signal date | 3 of 976 codes ever seen in a notice |
| Lead time (signal to tender) | median 287.0 days; middle half 215.5 to 378.5; 100% at least 30 days ahead (n=747) |
| Real tenders in scope | 4011; caught 865 (22%); missed 3146 |
| Of those in Viran's dataset | 16 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 1621 | 33% (533) | 14% (573 of 4011) | n/a |
| balanced | 540 | 1621 | 46% (747) | 22% (865 of 4011) | n/a |
| wide | 730 | 1602 | 55% (877) | 27% (1088 of 4011) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- FAIL **complete tender list**: only matched tenders exist for this source: no baseline
- PASS **enough signals**: 1621 scoreable signals (need 30)
- PASS **hit rate**: 46%, 95% interval 44% to 49% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 2 of 932 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: 1868 of 1887 dates are estimates; scored 14 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 287.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-12-31: before 45% (574 of 1287), after 52% (173 of 334)

## Leakage
- Signals with any linked tender: 932. Tender on or before the signal (and none after): 1. Same procedure as the signal: 0. Share not ahead: 0.1%.
- Hits inside 7 days: 1 (0.1%). Signals dated by an archive copy or an estimate: 1868. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 976; already in a notice on or before the signal date: 3; only ever in awards, direct awards or prior notices (no call): 44.

## Out of time
- cut 2022-12-31: before 45% (574 of 1287), after 52% (173 of 334). Holds.

## Organisations
- 131 organisations in the signals, 125 found as buyers in the corpus (3 exact name, 2 by name inside name, 2 by key words, 118 by national id); 6 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2018-10-29: UNIVERSIDAD PABLO DE OLAVIDE, DE SEVILLA, centre / instrument as printed: UNIVERSIDAD PABLO DE DE ANÁLISIS AGRO-ALIMENTARIOS, OLAVIDE, DE SEVILLA BIOMÉDICOS Y AMBIENTALES (ISABA) Unidad de cultivos celulares y citometría (EQC2018-005220-P). [source](https://www.aei.gob.es/sites/default/files/stfls/MICINN/Ayudas/PE_2017_2020/PE_Generacion_Conocimiento_Fortalecimiento_Cientifico_Tecnologico/Subprograma_Infraestructuras_Investigacion_Equipamiento/FICHEROS/AECT/RPRP_DECA_EQC2018_F.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (contract notice on TED or on the national platform PLACSP, regional platforms included) quoting the same EQC code within 540 days of the list. Window closes 2020-04-21.  
  **Happened** 2019-11-11, 378 days later: Rectorado de la Universidad Pablo de Olavide, Adquisición de un Sistema de Cromatografía de Gases Acoplado a Espectrómetro de Masas de Triple Cuadrupolo (GC/MS) en la Universidad Pablo de Olavide, de Sevilla, cofinanciado por el Fondo Europeo de Desarrollo Regional en el marco del Plan Estatal de Investigación Científica y Técnica y de Innovación 2017-2020 (EQC2018-005220-P). [placsp:4253154](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=NFO%2BHvhNys0uf4aBO%2BvQlQ%3D%3D)
- **Saw** 2018-10-29: UNIVERSIDAD DE CORDOBA, centre / instrument as printed: UNIVERSIDAD DE para el Servicio Central de Apoyo a la CORDOBA Investigación de la UCO FUNDACIÓN PARA LA Configuración de Plataforma de (EQC2018-005221-P). [source](https://www.aei.gob.es/sites/default/files/stfls/MICINN/Ayudas/PE_2017_2020/PE_Generacion_Conocimiento_Fortalecimiento_Cientifico_Tecnologico/Subprograma_Infraestructuras_Investigacion_Equipamiento/FICHEROS/AECT/RPRP_DECA_EQC2018_F.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (contract notice on TED or on the national platform PLACSP, regional platforms included) quoting the same EQC code within 540 days of the list. Window closes 2020-04-21.  
  **Happened** 2020-02-20, 479 days later: Rectorado de la Universidad de Córdoba, España-Córdoba: Equipo de laboratorio, óptico y de precisión (excepto gafas). [ted:84450-2020](https://ted.europa.eu/en/notice/-/detail/84450-2020)
- **Saw** 2019-10-30: AGENCIA ESTATAL CONSEJO SUPERIOR DE INVESTIGACIONES CIENTIFICAS (CSIC), centre / instrument as printed: AGENCIA ESTATAL DPTO. DE Solicitud de equipamiento que permita implantar CONSEJO SUPERIOR PROTECCION un Plan de Gestión de Calidad en los laboratorios DE AMBIENTAL del Departamento de Protección Ambiental (DPA) INVESTIGA (EQC2019-005523-P). [source](https://www.aei.gob.es/sites/default/files/convocatory_info/assistants/2025-10/RPRP_EQC2019_f.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (contract notice on TED or on the national platform PLACSP, regional platforms included) quoting the same EQC code within 540 days of the list. Window closes 2021-04-22.  
  **Happened** 2020-08-12, 287 days later: Presidencia de la Agencia Estatal Consejo Superior de Investigaciones Científicas, M.P., Suministro e instalación por lotes de equipamiento de laboratorio destinado a varios Centros e Institutos del Consejo.. [placsp:6249437](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=iwCXZ74Akr3nSoTX3z%2F7wA%3D%3D)
- **Saw** 2019-10-30: UNIVERSIDAD DE MALAGA, centre / instrument as printed: UNIVERSIDAD DE DPTO. FISIOLOGIA COMPOSICIÓN CORPORAL, CONDICIÓN FÍSICA, MALAGA HUMANA Y DE LA RENDIMIENTO Y SALUD CARDIOVASCULAR EN EDUCACION FISICA NIÑOS, ADULTOS, MAYORES Y ATLETAS. Y DEPORTIVA (EQC2019-005901-P). [source](https://www.aei.gob.es/sites/default/files/convocatory_info/assistants/2025-10/RPRP_EQC2019_f.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (contract notice on TED or on the national platform PLACSP, regional platforms included) quoting the same EQC code within 540 days of the list. Window closes 2021-04-22.  
  **Happened** 2020-06-01, 215 days later: Rectorado de la Universidad de Málaga, Suministro, instalación y puesta en marcha de un Densitómetro (absorción de Rayos X de energía dual) con destino Laboratorio de Fisiología del Ejercicio y composición corporal. Cofinanciado con fondos FEDER convocatoria 2019 en el marco del Plan Estatal de Investigación Científica y Técnica y de Innovación 2017-2020, EQC2019-005901-P. [placsp:5947679](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=sKuMQmUFm0LnSoTX3z%2F7wA%3D%3D)
- **Saw** 2021-11-08: Consorcio para el Diseño, Construcción, Equipamiento y Explotación del Sistema de Observación Costero de las Illes Balears, centre / instrument as printed: EQUIPAMIENTO Y GLIDER FACILITY GLIDER FACILITY monitorización del océano y el estudio del EXPLOTACION (EQC2021-007698-P). [source](https://www.uma.es/media/files/RD_EQC2021_vf_fda.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (contract notice on TED or on the national platform PLACSP, regional platforms included) quoting the same EQC code within 540 days of the list. Window closes 2023-05-02.  
  **Happened** 2022-04-24, 167 days later: Consorcio para el Diseño, Construcción, Equipamiento y Explotación del Sistema de Observación Costero de las Illes Balears, Suministro e instalación de dos plataforma robóticas autónomas de muestro oceanográfico (GLIDERS), cuatro bahías científicas de repuesto para GLIDER y seis packs de baterías de litio primario para la alimentación de los GLIDERS.. [placsp:9837755](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=pU9kzonTxbPnSoTX3z%2F7wA%3D%3D)

Signals with no tender (false alarms): 2018-10-29 UNIVERSIDAD DE GRANADA (EQC2018-004024-P); 2019-10-30 UNIVERSIDAD DE CADIZ (EQC2019-005447-P); 2019-10-30 UNIVERSIDAD POLITECNICA DE MADRID (EQC2019-005701-P).
Tenders with no signal (misses): [ted:826219-2026](https://ted.europa.eu/en/notice/-/detail/826219-2026) 2026-11-27; [ted:823753-2026](https://ted.europa.eu/en/notice/-/detail/823753-2026) 2026-11-26; [ted:816330-2026](https://ted.europa.eu/en/notice/-/detail/816330-2026) 2026-11-24.

Corpus: 4,720,359 notices (2,120,847 calls), 2018-10-02 to 2026-11-27; plus lab/corpus_extra/w4-near-miss-es-eqc-notices-placsp.jsonl (37150 tenders). Thresholds: lab/bench.py, top of file.

# PARTIAL: Spain: research agency equipment grants (EQC code), calls of 2018, 2019, 2021, 2024 and 2025 together

**Idea.** When the Spanish State Research Agency lists a research body for an equipment grant, that body will tender the instrument and quote the grant code in the notice.
**Rule.** If a research body is on the AEI equipment grant list, expect its tender (TED contract notice) quoting the same EQC code within 540 days of the list.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** AEI "Adquisición de equipamiento científico-técnico" proposal and resolution PDFs (2018, 2019: aei.gob.es; 2021, 2024, 2025: copies hosted by Universidad de Málaga)

**Verdict: PARTIAL.** fails: complete tender list (only matched tenders exist for this source: no baseline)

| | |
|---|---|
| Signals | 1887 in the file, 1621 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 24%: 389 of 1621 (95% interval 22% to 26%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Placebo: the code in a notice on or before the signal date | 1 of 539 codes ever seen in a notice |
| Lead time (signal to tender) | median 315.0 days; middle half 225.0 to 406.0; 100% at least 30 days ahead (n=389) |
| Real tenders in scope | 3299; caught 326 (9.9%); missed 2973 |
| Of those in Viran's dataset | 16 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 1621 | 16% (258) | 6.2% (205 of 3299) | n/a |
| balanced | 540 | 1621 | 24% (389) | 9.9% (326 of 3299) | n/a |
| wide | 730 | 1602 | 30% (473) | 12% (408 of 3299) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- FAIL **complete tender list**: only matched tenders exist for this source: no baseline
- PASS **enough signals**: 1621 scoreable signals (need 30)
- PASS **hit rate**: 24%, 95% interval 22% to 26% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 1 of 497 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: 1868 of 1887 dates are estimates; scored 14 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 315.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-12-31: before 25% (323 of 1287), after 20% (66 of 334)

## Leakage
- Signals with any linked tender: 497. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 1868. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 539; already in a notice on or before the signal date: 1; only ever in awards, direct awards or prior notices (no call): 42.

## Out of time
- cut 2022-12-31: before 25% (323 of 1287), after 20% (66 of 334). Holds.

## Organisations
- 131 organisations in the signals, 124 found as buyers in the corpus (3 exact name, 2 by name inside name, 1 by key words, 118 by national id); 7 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2018-10-29: UNIVERSIDAD DE MALAGA, centre / instrument as printed: UNIVERSIDAD DE MALAGA Equipo de RMN (EQC2018-004551-P). [source](https://www.aei.gob.es/sites/default/files/stfls/MICINN/Ayudas/PE_2017_2020/PE_Generacion_Conocimiento_Fortalecimiento_Cientifico_Tecnologico/Subprograma_Infraestructuras_Investigacion_Equipamiento/FICHEROS/AECT/RPRP_DECA_EQC2018_F.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (TED contract notice) quoting the same EQC code within 540 days of the list. Window closes 2020-04-21.  
  **Happened** 2019-09-09, 315 days later: Rectorado de la Universidad de Málaga, España-Málaga: Equipo de laboratorio, óptico y de precisión (excepto gafas). [ted:421585-2019](https://ted.europa.eu/en/notice/-/detail/421585-2019)
- **Saw** 2019-10-30: UNIVERSIDAD MIGUEL HERNANDEZ DE ELCHE, centre / instrument as printed: UNIVERSIDAD INSTITUTO DE Adquisición de un equipo de Resonancia Magnética MIGUEL BIOINGENIERIA Nuclear de 400 MHz. HERNANDEZ DE ELCHE 29 Lugar Prefinanciación Ref. Coste total Financiación CONCEDIDO Realización NIF Entid (EQC2019-006578-P). [source](https://www.aei.gob.es/sites/default/files/convocatory_info/assistants/2025-10/RPRP_EQC2019_f.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (TED contract notice) quoting the same EQC code within 540 days of the list. Window closes 2021-04-22.  
  **Happened** 2021-03-02, 489 days later: Rectorado de la Universidad Miguel Hernández de Elche, Suministro de un equipamiento de resonancia magnética nuclear de 400 MHz para el proyecto de investigación EQC2019-006578-P de la Universidad Miguel Hernández de Elche. [ted:104494-2021](https://ted.europa.eu/en/notice/-/detail/104494-2021)
- **Saw** 2021-11-08: AGENCIA ESTATAL CONSEJO SUPERIOR DE INVESTIGACIONES CIENTIFICAS (CSIC), centre / instrument as printed: MICRO Y con resolución inferior a 10 nm y capacidad SUPERIOR DE NANOTECNOLOGIA NANOTECNOLOGIA de escritura continua para patrones tanto (EQC2021-006944-P). [source](https://www.uma.es/media/files/RD_EQC2021_vf_fda.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (TED contract notice) quoting the same EQC code within 540 days of the list. Window closes 2023-05-02.  
  **Happened** 2022-06-21, 225 days later: Presidencia de la Agencia Estatal Consejo Superior de Investigaciones Científicas, M.P., Suministro e instalación de un sistema de litografía por haz de electrones con resolución nanométrica y capacidad de escritura continua en áreas grandes, destinado al Instituto de Micro y Nanotecnología, de la Agencia Estatal Consejo Superior de Investigaciones Científicas, M.P.. [ted:332373-2022](https://ted.europa.eu/en/notice/-/detail/332373-2022)
- **Saw** 2021-11-08: UNIVERSIDAD DE BARCELONA, centre / instrument as printed: UNIVERSIDAD DE CENTROS CIENTIFICOS Y Espectroscopio de Fotoelectrones (XPS) con CIENTIFICOS Y BARCELONA TECNOLOGICOS microsonda de escaneado (ESFOSCAN) (EQC2021-006905-P). [source](https://www.uma.es/media/files/RD_EQC2021_vf_fda.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (TED contract notice) quoting the same EQC code within 540 days of the list. Window closes 2023-05-02.  
  **Happened** 2022-12-19, 406 days later: Universitat de Barcelona - Oficina de Contratación Administrativa, Suministro, instalación y puesta en funcionamiento de un equipamiento de espectroscopia de fotoelectrones (XPS) con microsonda de escaneo (ESFOSCAN). [ted:704524-2022](https://ted.europa.eu/en/notice/-/detail/704524-2022)
- **Saw** 2024-11-21: UNIVERSIDAD DE MALAGA, centre as printed: CENTRO DE SUPERCOMPUTACIÓN Y UNIVERSIDAD DE MALAGA SUPERCOMPUTACIÓN Y 0 BIOINNOVACIÓN (EQC2024-007941-P). [source](https://www.uma.es/media/files/Propuesta_Resolucion_provisional_EQC2024_vf.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (TED contract notice) quoting the same EQC code within 540 days of the list. Window closes 2026-05-15.  
  **Happened** 2025-05-27, 187 days later: Rectorado de la Universidad de Málaga, Suministro, instalacion y puesta en marcha para actualizacion Sistema de Almacenamiento y Proteccion de Datos del Supercomputador Picasso, cofinanciado por Union Europea- FEDER, Programa Plurirregional España FEDER 2021-2027, convocatoria 2024, concesion ayudas adquisicion equipamiento cientifico-tecnico marco Plan Estatal de Investigacion Cientifica y Tec. e Innovacion 2021-2023-EQC2024-007941-P. [ted:341894-2025](https://ted.europa.eu/en/notice/-/detail/341894-2025)

Signals with no tender (false alarms): 2018-10-29 UNIVERSIDAD DE SEVILLA (EQC2018-004018-P); 2018-10-29 UNIVERSIDAD PUBLICA DE NAVARRA (EQC2018-005202-P); 2019-10-30 UNIVERSIDAD POLITÉCNICA DE CARTAGENA (EQC2019-005594-P).
Tenders with no signal (misses): [ted:826219-2026](https://ted.europa.eu/en/notice/-/detail/826219-2026) 2026-11-27; [ted:823753-2026](https://ted.europa.eu/en/notice/-/detail/823753-2026) 2026-11-26; [ted:816330-2026](https://ted.europa.eu/en/notice/-/detail/816330-2026) 2026-11-24.

Corpus: 4,720,359 notices (2,120,847 calls), 2018-10-02 to 2026-11-27; plus lab/corpus_extra/w4-near-miss-es-eqc-notices.jsonl (35963 tenders). Thresholds: lab/bench.py, top of file.

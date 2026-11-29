# PARTIAL: Spain: research agency equipment grants (EQC code), 2018 call, TED and national platform

**Idea.** When the Spanish State Research Agency lists a research body for an equipment grant, that body will tender the instrument and quote the grant code in the notice.
**Rule.** If a research body is on the AEI equipment grant list, expect its tender (contract notice on TED or on the national platform PLACSP, regional platforms included) quoting the same EQC code within 540 days of the list.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** AEI "Adquisición de equipamiento científico-técnico" 2018: proposal PDFs on aei.gob.es

**Verdict: PARTIAL.** fails: complete tender list (only matched tenders exist for this source: no baseline); fails: holds after the cut date (cut 2018-10-29: before 44% (225 of 515), after 67% (2 of 3); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 518 in the file, 518 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 44%: 227 of 518 (95% interval 40% to 48%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Placebo: the code in a notice on or before the signal date | 1 of 283 codes ever seen in a notice |
| Lead time (signal to tender) | median 265.0 days; middle half 191.0 to 372.5; 100% at least 30 days ahead (n=227) |
| Real tenders in scope | 3334; caught 231 (6.9%); missed 3103 |
| Of those in Viran's dataset | 13 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 518 | 31% (163) | 4.3% (145 of 3334) | n/a |
| balanced | 540 | 518 | 44% (227) | 6.9% (231 of 3334) | n/a |
| wide | 730 | 518 | 53% (276) | 9.2% (307 of 3334) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- FAIL **complete tender list**: only matched tenders exist for this source: no baseline
- PASS **enough signals**: 518 scoreable signals (need 30)
- PASS **hit rate**: 44%, 95% interval 40% to 48% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 1 of 278 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: 518 of 518 dates are estimates; scored 14 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0.4% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 265.0 days (need 30)
- FAIL **holds after the cut date**: cut 2018-10-29: before 44% (225 of 515), after 67% (2 of 3); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 278. Tender on or before the signal (and none after): 1. Same procedure as the signal: 0. Share not ahead: 0.4%.
- Hits inside 7 days: 1 (0.4%). Signals dated by an archive copy or an estimate: 518. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 283; already in a notice on or before the signal date: 1; only ever in awards, direct awards or prior notices (no call): 5.

## Out of time
- cut 2018-10-29: before 44% (225 of 515), after 67% (2 of 3); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 87 organisations in the signals, 85 found as buyers in the corpus (2 exact name, 1 by name inside name, 0 by key words, 82 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2018-10-29: AGENCIA ESTATAL CONSEJO SUPERIOR DE INVESTIGACIONES CIENTIFICAS (CSIC), centre / instrument as printed: CONSEJO SUPERIOR DE investigación y servicio científico-técnico INVESTIGACIONES del IRNAS CIENTIFICAS (CSIC) EQUIPAMIENTO PARA REALIZAR MEDIDAS (EQC2018-004100-P). [source](https://www.aei.gob.es/sites/default/files/stfls/MICINN/Ayudas/PE_2017_2020/PE_Generacion_Conocimiento_Fortalecimiento_Cientifico_Tecnologico/Subprograma_Infraestructuras_Investigacion_Equipamiento/FICHEROS/AECT/RPRP_DECA_EQC2018_F.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (contract notice on TED or on the national platform PLACSP, regional platforms included) quoting the same EQC code within 540 days of the list. Window closes 2020-04-21.  
  **Happened** 2019-07-21, 265 days later: Presidencia de la Agencia Estatal Consejo Superior de Investigaciones Científicas, M.P., Suministro e instalación de vitrinas de extracción de gases, capotaje y campana, destinadas a varios Centros e Institutos del Consejo.. [placsp:3869853](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=NpeSpAJfRyCXQV0WE7lYPw%3D%3D)
- **Saw** 2018-10-29: UNIVERSIDAD DE HUELVA, centre / instrument as printed: UNIVERSIDAD DE HUELVA CENTRO CIENTIFICO-TECNOLOGICO DE HUELVA 7 Lugar Prefinanciación Ref. Coste Total (EQC2018-004306-P). [source](https://www.aei.gob.es/sites/default/files/stfls/MICINN/Ayudas/PE_2017_2020/PE_Generacion_Conocimiento_Fortalecimiento_Cientifico_Tecnologico/Subprograma_Infraestructuras_Investigacion_Equipamiento/FICHEROS/AECT/RPRP_DECA_EQC2018_F.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (contract notice on TED or on the national platform PLACSP, regional platforms included) quoting the same EQC code within 540 days of the list. Window closes 2020-04-21.  
  **Happened** 2019-05-07, 190 days later: Rectorado de la Universidad de Huelva, Suministro e instalación de laboratorio interdisciplinar del Centro Científico-Tecnológico de Huelva. Referencia proyecto: EQC2018-004306-P.. [placsp:3571307](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=6HtO9KpY%2F3Omq21uxhbaVQ%3D%3D)
- **Saw** 2018-10-29: UNIVERSIDAD DE MALAGA, centre / instrument as printed: Detección y cuantificación de metabolitos UNIVERSIDAD DE MALAGA en tejido, tipo celular y/o compartimiento subcelular específicos. (EQC2018-005193-P). [source](https://www.aei.gob.es/sites/default/files/stfls/MICINN/Ayudas/PE_2017_2020/PE_Generacion_Conocimiento_Fortalecimiento_Cientifico_Tecnologico/Subprograma_Infraestructuras_Investigacion_Equipamiento/FICHEROS/AECT/RPRP_DECA_EQC2018_F.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (contract notice on TED or on the national platform PLACSP, regional platforms included) quoting the same EQC code within 540 days of the list. Window closes 2020-04-21.  
  **Happened** 2019-11-05, 372 days later: Rectorado de la Universidad de Málaga, Cromatógrafo Líq. acoplado Espectrómetro Masas UHPLC-MS/MS.FEDER 2018.Progr. Est.Generación Conocimiento y Fortalecimiento Científico-Tecnológico.Sistema I+D+I Plan Estatal 2017-2020,EQC2018-005193-P.. [placsp:4240566](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=4Hgbi0QL1Q8uf4aBO%2BvQlQ%3D%3D)
- **Saw** 2018-10-29: UNIVERSIDAD DE MALAGA, centre / instrument as printed: UNIVERSIDAD DE MALAGA para ensayos de materiales y prototipos estructurales ACTUALIZACION DE LA MICROSONDA (EQC2018-004317-P). [source](https://www.aei.gob.es/sites/default/files/stfls/MICINN/Ayudas/PE_2017_2020/PE_Generacion_Conocimiento_Fortalecimiento_Cientifico_Tecnologico/Subprograma_Infraestructuras_Investigacion_Equipamiento/FICHEROS/AECT/RPRP_DECA_EQC2018_F.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (contract notice on TED or on the national platform PLACSP, regional platforms included) quoting the same EQC code within 540 days of the list. Window closes 2020-04-21.  
  **Happened** 2019-04-02, 155 days later: Rectorado de la Universidad de Málaga, Adquisición de máquina para ensayos de tracción con una capacidad de carga de, al menos, 600 kN, máquina de compresión con una capacidad de carga de, al menos, 2000 kN y actualización del sistema de control un pórtico de carga. Cofinanciación FEDER convocatoria 2018, Proyecto I+D+I Plan 2017-2020, EQC2018- 004317-P.. [placsp:3401598](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=9tp5PSfbQtcuf4aBO%2BvQlQ%3D%3D)
- **Saw** 2018-10-29: UNIVERSIDAD MIGUEL HERNANDEZ DE ELCHE, centre / instrument as printed: UNIVERSIDAD MIGUEL Laboratorio Reconfigurable de HERNANDEZ DE ELCHE Comunicaciones y Redes 5G and Beyond AGENCIA ESTATAL Equipo de computación-almacenamiento- (EQC2018-004288-P). [source](https://www.aei.gob.es/sites/default/files/stfls/MICINN/Ayudas/PE_2017_2020/PE_Generacion_Conocimiento_Fortalecimiento_Cientifico_Tecnologico/Subprograma_Infraestructuras_Investigacion_Equipamiento/FICHEROS/AECT/RPRP_DECA_EQC2018_F.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (contract notice on TED or on the national platform PLACSP, regional platforms included) quoting the same EQC code within 540 days of the list. Window closes 2020-04-21.  
  **Happened** 2020-02-07, 466 days later: Rectorado de la Universidad Miguel Hernández de Elche, Suministro de equipamiento del proyecto EQC2018-004288-P, “Laboratorio reconfigurable de comunicaciones y redes 5G and Beyond” de la Universidad Miguel Hernández de Elche. [placsp:5457848](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=b7sqFtAkqUASugstABGr5A%3D%3D)

Signals with no tender (false alarms): 2018-10-29 UNIVERSIDAD DE GRANADA (EQC2018-004024-P); 2018-10-29 UNIVERSIDAD DE GRANADA (EQC2018-005163-P); 2018-10-29 NIF S0800099D (EQC2018-004257-P).
Tenders with no signal (misses): [ted:816330-2026](https://ted.europa.eu/en/notice/-/detail/816330-2026) 2026-11-24; [ted:811586-2026](https://ted.europa.eu/en/notice/-/detail/811586-2026) 2026-11-23; [ted:804670-2026](https://ted.europa.eu/en/notice/-/detail/804670-2026) 2026-11-19.

Corpus: 4,720,359 notices (2,120,847 calls), 2018-10-02 to 2026-11-27; plus lab/corpus_extra/w4-near-miss-es-eqc-notices-placsp.jsonl (37150 tenders). Thresholds: lab/bench.py, top of file.

# PARTIAL: Spain: research agency equipment grants (EQC code), 2018 call

**Idea.** When the Spanish State Research Agency lists a research body for an equipment grant, that body will tender the instrument and quote the grant code in the notice.
**Rule.** If a research body is on the AEI equipment grant list, expect its tender (TED contract notice) quoting the same EQC code within 540 days of the list.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** AEI "Adquisición de equipamiento científico-técnico" 2018: proposal PDFs on aei.gob.es

**Verdict: PARTIAL.** fails: holds after the cut date (cut 2018-10-29: before 19% (96 of 515), after 33% (1 of 3); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 518 in the file, 518 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 19%: 97 of 518 (95% interval 16% to 22%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 14% (228 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 4.99 (95% interval 3.98 to 6.24) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 125 codes ever seen in a notice |
| Lead time (signal to tender) | median 275.0 days; middle half 204.0 to 417.0; 100% at least 30 days ahead (n=97) |
| Real tenders in scope | 567; caught 60 (11%); missed 507 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 518 | 12% (63) | 5.3% (30 of 567) | 0.98 |
| balanced | 540 | 518 | 19% (97) | 11% (60 of 567) | n/a |
| wide | 730 | 518 | 23% (120) | 14% (78 of 567) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 518 scoreable signals (need 30)
- PASS **hit rate**: 19%, 95% interval 16% to 22% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 121 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: 518 of 518 dates are estimates; scored 14 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 275.0 days (need 30)
- FAIL **holds after the cut date**: cut 2018-10-29: before 19% (96 of 515), after 33% (1 of 3); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 121. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 518. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 125; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 4.

## Out of time
- cut 2018-10-29: before 19% (96 of 515), after 33% (1 of 3); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 87 organisations in the signals, 85 found as buyers in the corpus (2 exact name, 1 by name inside name, 0 by key words, 82 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2018-10-29: UNIVERSIDADE DA CORUÑA, centre / instrument as printed: UNIVERSIDADE DA resolución acoplada a cromatografía CORUÑA ubicada en los Servizos de Apoio á Investigación de la Universidade da Coruña UNIVERSIDADE DE (EQC2018-005318-P). [source](https://www.aei.gob.es/sites/default/files/stfls/MICINN/Ayudas/PE_2017_2020/PE_Generacion_Conocimiento_Fortalecimiento_Cientifico_Tecnologico/Subprograma_Infraestructuras_Investigacion_Equipamiento/FICHEROS/AECT/RPRP_DECA_EQC2018_F.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (TED contract notice) quoting the same EQC code within 540 days of the list. Window closes 2020-04-21.  
  **Happened** 2019-07-31, 275 days later: Universidade da Coruña, España-A Coruña: Aparatos de detección y análisis. [ted:359261-2019](https://ted.europa.eu/en/notice/-/detail/359261-2019)
- **Saw** 2018-10-29: UNIVERSIDADE DE SANTIAGO DE COMPOSTELA, centre / instrument as printed: multidimensional 2D-LC con detección por SANTIAGO DE espectrometría de masas de alta precisión COMPOSTELA y sensibilidad Renovación de la infraestructura de espectrometría de masas de baja (EQC2018-005299-P). [source](https://www.aei.gob.es/sites/default/files/stfls/MICINN/Ayudas/PE_2017_2020/PE_Generacion_Conocimiento_Fortalecimiento_Cientifico_Tecnologico/Subprograma_Infraestructuras_Investigacion_Equipamiento/FICHEROS/AECT/RPRP_DECA_EQC2018_F.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (TED contract notice) quoting the same EQC code within 540 days of the list. Window closes 2020-04-21.  
  **Happened** 2019-05-21, 204 days later: Universidad de Santiago de Compostela, España-Santiago de Compostela: Espectrómetros de masas. [ted:234116-2019](https://ted.europa.eu/en/notice/-/detail/234116-2019)
- **Saw** 2018-10-29: UNIVERSIDAD POLITÉCNICA DE CARTAGENA, centre / instrument as printed: Microscopio electrónico de barrido de POLITÉCNICA DE emisión de campo CARTAGENA UNIVERSIDAD (EQC2018-005243-P). [source](https://www.aei.gob.es/sites/default/files/stfls/MICINN/Ayudas/PE_2017_2020/PE_Generacion_Conocimiento_Fortalecimiento_Cientifico_Tecnologico/Subprograma_Infraestructuras_Investigacion_Equipamiento/FICHEROS/AECT/RPRP_DECA_EQC2018_F.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (TED contract notice) quoting the same EQC code within 540 days of the list. Window closes 2020-04-21.  
  **Happened** 2019-12-20, 417 days later: Rectorado de la Universidad Politécnica de Cartagena, España-Cartagena: Microscopios electrónicos de barrido. [ted:605188-2019](https://ted.europa.eu/en/notice/-/detail/605188-2019)
- **Saw** 2018-10-29: UNIVERSIDAD DE LAS ISLAS BALEARES, centre / instrument as printed: UNIVERSIDAD DE LAS X de Monocristal para la resolución ISLAS BALEARES atómica de moléculas pequeñas y macromoléculas Cámaras de cultivo habitables para el (EQC2018-004265-P). [source](https://www.aei.gob.es/sites/default/files/stfls/MICINN/Ayudas/PE_2017_2020/PE_Generacion_Conocimiento_Fortalecimiento_Cientifico_Tecnologico/Subprograma_Infraestructuras_Investigacion_Equipamiento/FICHEROS/AECT/RPRP_DECA_EQC2018_F.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (TED contract notice) quoting the same EQC code within 540 days of the list. Window closes 2020-04-21.  
  **Happened** 2019-04-19, 172 days later: Rectorado de la Universidad de les Illes Balears, España-Palma de Mallorca: Difractógrafos. [ted:185711-2019](https://ted.europa.eu/en/notice/-/detail/185711-2019)
- **Saw** 2018-10-29: UNIVERSIDAD DE CORDOBA, centre / instrument as printed: UNIVERSIDAD DE para el Servicio Central de Apoyo a la CORDOBA Investigación de la UCO FUNDACIÓN PARA LA Configuración de Plataforma de (EQC2018-005221-P). [source](https://www.aei.gob.es/sites/default/files/stfls/MICINN/Ayudas/PE_2017_2020/PE_Generacion_Conocimiento_Fortalecimiento_Cientifico_Tecnologico/Subprograma_Infraestructuras_Investigacion_Equipamiento/FICHEROS/AECT/RPRP_DECA_EQC2018_F.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (TED contract notice) quoting the same EQC code within 540 days of the list. Window closes 2020-04-21.  
  **Happened** 2020-02-20, 479 days later: Rectorado de la Universidad de Córdoba, España-Córdoba: Equipo de laboratorio, óptico y de precisión (excepto gafas). [ted:84450-2020](https://ted.europa.eu/en/notice/-/detail/84450-2020)

Signals with no tender (false alarms): 2018-10-29 UNIVERSIDAD DE SEVILLA (EQC2018-004018-P); 2018-10-29 UNIVERSIDAD DE GRANADA (EQC2018-004963-P); 2018-10-29 UNIVERSITAT POMPEU FABRA CCT (EQC2018-004236-P).
Tenders with no signal (misses): [ted:640142-2020](https://ted.europa.eu/en/notice/-/detail/640142-2020) 2020-12-31; [ted:634902-2020](https://ted.europa.eu/en/notice/-/detail/634902-2020) 2020-12-28; [ted:634920-2020](https://ted.europa.eu/en/notice/-/detail/634920-2020) 2020-12-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2018-10-02 to 2020-12-31; plus lab/corpus_extra/w4-near-miss-es-eqc-notices.jsonl (35963 tenders). Thresholds: lab/bench.py, top of file.

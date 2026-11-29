# PROVEN: Spain: research agency equipment grants (EQC code), lists of 2018 and 2019, TED notice within one year, complete TED list

**Idea.** When the Spanish State Research Agency lists a research body for an equipment grant, that body will tender the instrument and quote the grant code in the notice.
**Rule.** If a research body is on the AEI equipment grant list, expect its tender (TED contract notice) quoting the same EQC code within 365 days of the list.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** AEI "Adquisición de equipamiento científico-técnico" proposal and resolution PDFs (2018, 2019: aei.gob.es; 2021, 2024, 2025: copies hosted by Universidad de Málaga)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1070 in the file, 1070 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 14%: 148 of 1070 (95% interval 12% to 16%) |
| Baseline 1: same organisations, random days away from the signal's own window | 67% (organisation level; after the signal: 67%; n=758) |
| Baseline 2: matched organisations without the signal | 13% (247 control organisations) |
| Same organisations, same length of time just before the signal | 65% |
| Lift over random days | 1.00 (95% interval 0.93 to 1.07) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 5.20 (95% interval 4.42 to 6.11) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 306 codes ever seen in a notice |
| Lead time (signal to tender) | median 243.5 days; middle half 198.0 to 295.8; 100% at least 30 days ahead (n=148) |
| Real tenders in scope | 632; caught 80 (13%); missed 552 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 270 | 1070 | 8.8% (94) | 8.7% (55 of 632) | 1.00 |
| balanced | 365 | 1070 | 14% (148) | 13% (80 of 632) | 1.00 |
| wide | 425 | 1070 | 17% (178) | 16% (99 of 632) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1070 scoreable signals (need 30)
- PASS **hit rate**: 14%, 95% interval 12% to 16% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 291 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.93 to 1.07) over a baseline of 67%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 1070 of 1070 dates are estimates; scored 14 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 243.5 days (need 30)
- PASS **holds after the cut date**: cut 2019-06-30: before 12% (63 of 518), after 15% (85 of 552)

## Leakage
- Signals with any linked tender: 291. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 1070. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 306; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 15.

## Out of time
- cut 2019-06-30: before 12% (63 of 518), after 15% (85 of 552). Holds.

## Organisations
- 110 organisations in the signals, 103 found as buyers in the corpus (2 exact name, 1 by name inside name, 0 by key words, 100 by national id); 7 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2018-10-29: AGENCIA ESTATAL CONSEJO SUPERIOR DE INVESTIGACIONES CIENTIFICAS (CSIC), centre / instrument as printed: CONSEJO SUPERIOR DE caracterización química de aerosoles con INVESTIGACIONES alta resolución temporal y con resolución CIENTIFICAS (CSIC) granulométrica AGENCIA ESTATAL (EQC2018-004598-P). [source](https://www.aei.gob.es/sites/default/files/stfls/MICINN/Ayudas/PE_2017_2020/PE_Generacion_Conocimiento_Fortalecimiento_Cientifico_Tecnologico/Subprograma_Infraestructuras_Investigacion_Equipamiento/FICHEROS/AECT/RPRP_DECA_EQC2018_F.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (TED contract notice) quoting the same EQC code within 365 days of the list. Window closes 2019-10-29.  
  **Happened** 2019-04-17, 170 days later: Secretaría General de la Agencia Estatal Consejo Superior de Investigaciones Científicas, M. P., España-Madrid: Espectrómetros de masas. [ted:180169-2019](https://ted.europa.eu/en/notice/-/detail/180169-2019)
- **Saw** 2019-10-30: NIF Q2821013F, centre / instrument as printed: INSTITUTO INSTALACION DE Autoclave para el Centro de Investigación en NACIONAL DE ALTA SEGURIDAD Sanidad Animal (INIA-CISA) INVESTIGACIÓN Y BIOLOGICA EN EL TECNOLOGÍA CISA AGRARIA Y ALIMENTARIA (INIA) 49 Lugar Prefinanci (EQC2019-006640-P). [source](https://www.aei.gob.es/sites/default/files/convocatory_info/assistants/2025-10/RPRP_EQC2019_f.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (TED contract notice) quoting the same EQC code within 365 days of the list. Window closes 2020-10-29.  
  **Happened** 2020-06-29, 243 days later: Dirección del Instituto Nacional de Investigación y Tecnología Agraria y Alimentaria (INIA), España-Madrid: Autoclaves. [ted:301128-2020](https://ted.europa.eu/en/notice/-/detail/301128-2020)
- **Saw** 2019-10-30: UNIVERSIDAD DE SEVILLA, centre / instrument as printed: UNIVERSIDAD DE DPTO. CIENCIAS INVESTIGACIÓN EN SISTEMAS AGRARIOS SEVILLA AGROFORESTALES SOSTENIBLES: MEJORA DE LAS INFRAESTRUCTURAS EN LA ETSIA DE LA UNIVERSIDAD DE SEVILLA (EQC2019-006237-P). [source](https://www.aei.gob.es/sites/default/files/convocatory_info/assistants/2025-10/RPRP_EQC2019_f.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (TED contract notice) quoting the same EQC code within 365 days of the list. Window closes 2020-10-29.  
  **Happened** 2020-05-15, 198 days later: Rectorado de la Universidad de Sevilla, España-Sevilla: Invernaderos. [ted:226479-2020](https://ted.europa.eu/en/notice/-/detail/226479-2020)
- **Saw** 2019-10-30: AGENCIA ESTATAL CONSEJO SUPERIOR DE INVESTIGACIONES CIENTIFICAS (CSIC), centre / instrument as printed: AGENCIA ESTATAL INSTITUTO DE Plataforma tecnológica para el cribado de alto CONSEJO SUPERIOR BIOMEDICINA Y rendimiento en condiciones de contención biológica DE BIOTECNOLOGIA INVESTIGACIONES DE CANTABRIA CIENTIFICAS (CSI (EQC2019-005738-P). [source](https://www.aei.gob.es/sites/default/files/convocatory_info/assistants/2025-10/RPRP_EQC2019_f.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (TED contract notice) quoting the same EQC code within 365 days of the list. Window closes 2020-10-29.  
  **Happened** 2020-08-17, 292 days later: Presidencia de la Agencia Estatal Consejo Superior de Investigaciones Científicas, M. P., España-Madrid: Instrumentos de evaluación o ensayo diversos. [ted:385131-2020](https://ted.europa.eu/en/notice/-/detail/385131-2020)
- **Saw** 2019-10-30: UNIVERSIDAD DE MALAGA, centre / instrument as printed: UNIVERSIDAD DE SERVICIOS Adquisión de un nuevo Microscopio Confocal para MALAGA CENTRALES DE los Servicios Centrales de Apoyo a la Investigación APOYO A LA (SCAI-UMA) INVESTIGACION (EQC2019-006130-P). [source](https://www.aei.gob.es/sites/default/files/convocatory_info/assistants/2025-10/RPRP_EQC2019_f.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (TED contract notice) quoting the same EQC code within 365 days of the list. Window closes 2020-10-29.  
  **Happened** 2020-10-06, 342 days later: Rectorado de la Universidad de Málaga, España-Málaga: Microscopios. [ted:468518-2020](https://ted.europa.eu/en/notice/-/detail/468518-2020)

Signals with no tender (false alarms): 2018-10-29 UNIVERSIDAD DE SEVILLA (EQC2018-004018-P); 2018-10-29 UNIVERSIDAD DE BARCELONA (EQC2018-004353-P); 2019-10-30 UNIVERSIDAD DE GRANADA (EQC2019-006444-P).
Tenders with no signal (misses): [ted:640142-2020](https://ted.europa.eu/en/notice/-/detail/640142-2020) 2020-12-31; [ted:634902-2020](https://ted.europa.eu/en/notice/-/detail/634902-2020) 2020-12-28; [ted:634920-2020](https://ted.europa.eu/en/notice/-/detail/634920-2020) 2020-12-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2018-10-02 to 2020-12-31; plus lab/corpus_extra/w4-near-miss-es-eqc-notices.jsonl (35963 tenders). Thresholds: lab/bench.py, top of file.

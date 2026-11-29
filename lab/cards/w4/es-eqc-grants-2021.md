# PARTIAL: Spain: research agency equipment grants (EQC code), 2021 call

**Idea.** When the Spanish State Research Agency lists a research body for an equipment grant, that body will tender the instrument and quote the grant code in the notice.
**Rule.** If a research body is on the AEI equipment grant list, expect its tender (TED contract notice) quoting the same EQC code within 730 days of the list.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** AEI "Adquisición de equipamiento científico-técnico" resolution PDFs (copies hosted by Universidad de Málaga)

**Verdict: PARTIAL.** fails: complete tender list (only matched tenders exist for this source: no baseline); fails: holds after the cut date (cut 2021-11-08: before 57% (124 of 217), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 217 in the file, 217 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 57%: 124 of 217 (95% interval 50% to 64%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Placebo: the code in a notice on or before the signal date | 1 of 147 codes ever seen in a notice |
| Lead time (signal to tender) | median 348.5 days; middle half 249.0 to 466.8; 100% at least 30 days ahead (n=124) |
| Real tenders in scope | 1794; caught 125 (7.0%); missed 1669 |
| Of those in Viran's dataset | 13 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 540 | 217 | 47% (103) | 5.7% (103 of 1794) | n/a |
| balanced | 730 | 217 | 57% (124) | 7.0% (125 of 1794) | n/a |
| wide | 1825 | 217 | 60% (130) | 7.4% (132 of 1794) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- FAIL **complete tender list**: only matched tenders exist for this source: no baseline
- PASS **enough signals**: 217 scoreable signals (need 30)
- PASS **hit rate**: 57%, 95% interval 50% to 64% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 1 of 130 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: 217 of 217 dates are estimates; scored 14 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 348.5 days (need 30)
- FAIL **holds after the cut date**: cut 2021-11-08: before 57% (124 of 217), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 130. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 217. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 147; already in a notice on or before the signal date: 1; only ever in awards, direct awards or prior notices (no call): 17.

## Out of time
- cut 2021-11-08: before 57% (124 of 217), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 68 organisations in the signals, 67 found as buyers in the corpus (3 exact name, 0 by name inside name, 0 by key words, 64 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-11-08: UNIVERSIDAD DE MALAGA, centre / instrument as printed: UNIVERSIDAD DE CENTRALES DE DE APOYO A LA automatizado para medidas rápidas y de MALAGA APOYO A LA (EQC2021-007315-P). [source](https://www.uma.es/media/files/RD_EQC2021_vf_fda.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (TED contract notice) quoting the same EQC code within 730 days of the list. Window closes 2023-11-08.  
  **Happened** 2022-10-14, 340 days later: Rectorado de la Universidad de Málaga, Suministro, instalación y puesta en marcha de un difractómetro monocromático automatizado para medidas rápidas y de alta resolución en el marco del Plan de Recuperación, Transformación y Resiliencia. Financiado por la Unión Europea- NextgenerationEU (EQC2021-007315-P). [ted:562580-2022](https://ted.europa.eu/en/notice/-/detail/562580-2022)
- **Saw** 2021-11-08: AGENCIA ESTATAL CONSEJO SUPERIOR DE INVESTIGACIONES CIENTIFICAS (CSIC), centre / instrument as printed: DPTO.INMUNOLOGIA Y SUPERIOR DE DE BIOTECNOLOGIA Citometría de flujo de alta definición ONCOLOGIA (EQC2021-007300-P). [source](https://www.uma.es/media/files/RD_EQC2021_vf_fda.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (TED contract notice) quoting the same EQC code within 730 days of the list. Window closes 2023-11-08.  
  **Happened** 2022-07-15, 249 days later: Presidencia de la Agencia Estatal Consejo Superior de Investigaciones Científicas, M.P., Suministro e instalación de un citómetro de flujo espectral destinado al Centro Nacional de Biotecnología de la Agencia Estatal Consejo Superior de Investigaciones Científicas, M.P.. [ted:382782-2022](https://ted.europa.eu/en/notice/-/detail/382782-2022)
- **Saw** 2021-11-08: UNIVERSIDAD DE ZARAGOZA, centre / instrument as printed: UNIVERSIDAD DE SERVICIOS DE APOYO A componentes metálicos y equipo de A LA INVESTIGACION ZARAGOZA LA INVESTIGACION - SAI Tomografía Computarizada por rayos X para (EQC2021-007097-P). [source](https://www.uma.es/media/files/RD_EQC2021_vf_fda.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (TED contract notice) quoting the same EQC code within 730 days of the list. Window closes 2023-11-08.  
  **Happened** 2023-02-17, 466 days later: Rectorado de la Universidad de Zaragoza, Suministro de equipamiento: Lote1: Máquina de fabricación aditiva de componentes metálicos, Lote 2: Equipo de tomografía computarizada por rayos X como parte del proyecto EQC2021-007097-P financiado por MCIN/AEI/10.13039/501100011033 y por la Unión Europea NextGenerationEU/PRTR, en el marco del Plan de Recuperación, Transformación y Resiliencia - Financiado por la Unión Europea- NextGenerationEU.. [ted:99076-2023](https://ted.europa.eu/en/notice/-/detail/99076-2023)
- **Saw** 2021-11-08: AGENCIA ESTATAL CONSEJO SUPERIOR DE INVESTIGACIONES CIENTIFICAS (CSIC), centre / instrument as printed: INVESTIGACIONES Escáner hibrido MRI/PET para pequeños SUPERIOR DE ENDOCRINA Y DEL BIOMEDICAS animales (EQC2021-006909-P). [source](https://www.uma.es/media/files/RD_EQC2021_vf_fda.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (TED contract notice) quoting the same EQC code within 730 days of the list. Window closes 2023-11-08.  
  **Happened** 2022-05-23, 196 days later: Presidencia de la Agencia Estatal Consejo Superior de Investigaciones Científicas, M.P., Suministro e instalación de un escáner híbrido PET/MRI (Positron Emission Tomography/Magnetic Resonance Imaging) para pequeños animales destinado al Instituto de Investigaciones Biomédicas “Alberto Sols” de la Agencia Estatal Consejo Superior de Investigaciones Científicas, M.P.. [ted:273354-2022](https://ted.europa.eu/en/notice/-/detail/273354-2022)
- **Saw** 2021-11-08: AGENCIA ESTATAL CONSEJO SUPERIOR DE INVESTIGACIONES CIENTIFICAS (CSIC), centre / instrument as printed: SUPERIOR DE INVESTIGACIONES INVESTIGACIONES ALTA RESOLUCION PARA UN SERVICIO DE - (EQC2021-007375-P). [source](https://www.uma.es/media/files/RD_EQC2021_vf_fda.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (TED contract notice) quoting the same EQC code within 730 days of the list. Window closes 2023-11-08.  
  **Happened** 2023-06-27, 596 days later: Presidencia de la Agencia Estatal Consejo Superior de Investigaciones Científicas, M.P., Suministro e instalación de un espectrómetro de masas híbrido de alta resolución para un servicio de ómicas avanzadas destinado al Instituto de Investigaciones Marinas, de la Agencia Estatal Consejo Superior de Investigaciones Científicas.. [ted:381844-2023](https://ted.europa.eu/en/notice/-/detail/381844-2023)

Signals with no tender (false alarms): 2021-11-08 INSTITUTO DE CIENCIAS FOTONICAS (EQC2021-006782-P); 2021-11-08 INSTITUTO ANDALUZ DE INVESTIG. Y FORMACION AGRARIA PESQUERA ALIMENTARIA Y DE LA PRODUCCION ECOLOGICA (EQC2021-007191-P); 2021-11-08 UNIVERSIDAD DE BARCELONA (EQC2021-007445-P).
Tenders with no signal (misses): [ted:816330-2026](https://ted.europa.eu/en/notice/-/detail/816330-2026) 2026-11-24; [ted:804670-2026](https://ted.europa.eu/en/notice/-/detail/804670-2026) 2026-11-19; [ted:805865-2026](https://ted.europa.eu/en/notice/-/detail/805865-2026) 2026-11-19.

## Earlier claim
- {"where": "signals_summary.csv row es-aei-equipment; WRITEUP.md section 2 row Spain; AUDIT.md sections 0, 2, 3", "n_signals": 217, "hit_rate": 0.68, "median_lead_days": 371, "baseline": null, "verdict": "PROVEN", "text": "2021 call: 148 of 217 granted codes appear on TED (68%); 129 of 217 in a competition or prior notice (59%), median 371 days (WRITEUP section 2 row Spain; AUDIT section 2). Proof file also says 137 of 217 (63%) within 5 years."}

Corpus: 4,720,359 notices (2,120,847 calls), 2018-10-02 to 2026-11-27; plus lab/corpus_extra/w4-near-miss-es-eqc-notices.jsonl (35963 tenders). Thresholds: lab/bench.py, top of file.

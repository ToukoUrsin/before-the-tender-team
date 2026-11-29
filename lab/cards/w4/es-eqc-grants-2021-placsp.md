# PARTIAL: Spain: research agency equipment grants (EQC code), 2021 call, TED and national platform

**Idea.** When the Spanish State Research Agency lists a research body for an equipment grant, that body will tender the instrument and quote the grant code in the notice.
**Rule.** If a research body is on the AEI equipment grant list, expect its tender (contract notice on TED or on the national platform PLACSP, regional platforms included) quoting the same EQC code within 730 days of the list.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** AEI "Adquisición de equipamiento científico-técnico" resolution PDFs (copies hosted by Universidad de Málaga)

**Verdict: PARTIAL.** fails: complete tender list (only matched tenders exist for this source: no baseline); fails: holds after the cut date (cut 2021-11-08: before 64% (139 of 217), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 217 in the file, 217 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 64%: 139 of 217 (95% interval 57% to 70%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Placebo: the code in a notice on or before the signal date | 1 of 169 codes ever seen in a notice |
| Lead time (signal to tender) | median 335.0 days; middle half 249.0 to 458.0; 100% at least 30 days ahead (n=139) |
| Real tenders in scope | 2023; caught 213 (11%); missed 1810 |
| Of those in Viran's dataset | 13 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 540 | 217 | 53% (116) | 8.8% (179 of 2023) | n/a |
| balanced | 730 | 217 | 64% (139) | 11% (213 of 2023) | n/a |
| wide | 1825 | 217 | 70% (152) | 11% (229 of 2023) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- FAIL **complete tender list**: only matched tenders exist for this source: no baseline
- PASS **enough signals**: 217 scoreable signals (need 30)
- PASS **hit rate**: 64%, 95% interval 57% to 70% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 1 of 152 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: 217 of 217 dates are estimates; scored 14 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 335.0 days (need 30)
- FAIL **holds after the cut date**: cut 2021-11-08: before 64% (139 of 217), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 152. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 217. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 169; already in a notice on or before the signal date: 1; only ever in awards, direct awards or prior notices (no call): 17.

## Out of time
- cut 2021-11-08: before 64% (139 of 217), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 68 organisations in the signals, 68 found as buyers in the corpus (3 exact name, 0 by name inside name, 1 by key words, 64 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-11-08: AGENCIA ESTATAL CONSEJO SUPERIOR DE INVESTIGACIONES CIENTIFICAS (CSIC), centre / instrument as printed: BIOLOGIA Alta Sensibilidad y Reducido Ruído SUPERIOR DE MOLECULAR SEVERO MOLECULAR SEVERO Electrónico para Identificación de Tipos (EQC2021-007209-P). [source](https://www.uma.es/media/files/RD_EQC2021_vf_fda.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (contract notice on TED or on the national platform PLACSP, regional platforms included) quoting the same EQC code within 730 days of the list. Window closes 2023-11-08.  
  **Happened** 2022-10-09, 335 days later: Presidencia de la Agencia Estatal Consejo Superior de Investigaciones Científicas, M.P., Suministro e instalación de un citómetro de flujo multiparamétrico destinado al Centro de Biología Molecular Severo Ochoa de la Agencia Estatal Consejo Superior de Investigaciones Científicas.. [placsp:11319630](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=S%2F7%2Bl2Bh0FmiEJrVRqloyA%3D%3D)
- **Saw** 2021-11-08: FUNDACIO INSTITUT CATALA D INVESTIGACIO QUIMICA (ICIQ), centre / instrument as printed: INSTITUT CATALA D PRIVADA INSTITUT CATALA D Determinación Estructural de Materia INVESTIGACIO CATALA D INVESTIGACIO (EQC2021-006956-P). [source](https://www.uma.es/media/files/RD_EQC2021_vf_fda.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (contract notice on TED or on the national platform PLACSP, regional platforms included) quoting the same EQC code within 730 days of the list. Window closes 2023-11-08.  
  **Happened** 2022-07-15, 249 days later: Fundació Institut Català d'Investigació Química, Suministro e instalación de un difractómetro de electrones para la determinación estructural de materia nanocristalina para el ICIQ financiado con Fondos Next Generation. [ted:382806-2022](https://ted.europa.eu/en/notice/-/detail/382806-2022)
- **Saw** 2021-11-08: AGENCIA ESTATAL CONSEJO SUPERIOR DE INVESTIGACIONES CIENTIFICAS (CSIC), centre / instrument as printed: SUPERIOR DE QUIMICA AVANZADA AVANZADA DE complejas por estectrometría de masas con (EQC2021-007058-P). [source](https://www.uma.es/media/files/RD_EQC2021_vf_fda.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (contract notice on TED or on the national platform PLACSP, regional platforms included) quoting the same EQC code within 730 days of the list. Window closes 2023-11-08.  
  **Happened** 2023-02-09, 458 days later: Presidencia de la Agencia Estatal Consejo Superior de Investigaciones Científicas, M.P., Suministro e instalación de un equipo para la caracterización de mezclas complejas por espectrometría de masas con movilidad iónica cíclica, destinado al Instituto de Química Avanzada de Cataluña de la Agencia Estatal Consejo Superior de Investigaciones Científicas.. [placsp:12092961](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=tg%2BNmoSw0zYuf4aBO%2BvQlQ%3D%3D)
- **Saw** 2021-11-08: AGENCIA ESTATAL CONSEJO SUPERIOR DE INVESTIGACIONES CIENTIFICAS (CSIC), centre / instrument as printed: INVESTIGACIONES Escáner hibrido MRI/PET para pequeños SUPERIOR DE ENDOCRINA Y DEL BIOMEDICAS animales (EQC2021-006909-P). [source](https://www.uma.es/media/files/RD_EQC2021_vf_fda.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (contract notice on TED or on the national platform PLACSP, regional platforms included) quoting the same EQC code within 730 days of the list. Window closes 2023-11-08.  
  **Happened** 2022-05-20, 193 days later: Presidencia de la Agencia Estatal Consejo Superior de Investigaciones Científicas, M.P., Suministro e instalación de un escáner híbrido PET/MRI (Positron Emission Tomography/Magnetic Resonance Imaging) para pequeños animales destinado al Instituto de Investigaciones Biomédicas “Alberto Sols” de la Agencia Estatal Consejo Superior de Investigaciones Científicas, M.P.. [placsp:10126968](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=3jWJpvDbemcSugstABGr5A%3D%3D)
- **Saw** 2021-11-08: AGENCIA ESTATAL CONSEJO SUPERIOR DE INVESTIGACIONES CIENTIFICAS (CSIC), centre / instrument as printed: SUPERIOR DE INVESTIGACIONES INVESTIGACIONES ALTA RESOLUCION PARA UN SERVICIO DE - (EQC2021-007375-P). [source](https://www.uma.es/media/files/RD_EQC2021_vf_fda.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (contract notice on TED or on the national platform PLACSP, regional platforms included) quoting the same EQC code within 730 days of the list. Window closes 2023-11-08.  
  **Happened** 2023-06-24, 593 days later: Presidencia de la Agencia Estatal Consejo Superior de Investigaciones Científicas, M.P., Suministro e instalación de un espectrómetro de masas híbrido de alta resolución para un servicio de ómicas avanzadas destinado al Instituto de Investigaciones Marinas, de la Agencia Estatal Consejo Superior de Investigaciones Científicas.. [placsp:12975979](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=39C27iNdJGhq1DdmE7eaXg%3D%3D)

Signals with no tender (false alarms): 2021-11-08 INSTITUTO DE CIENCIAS FOTONICAS (EQC2021-006782-P); 2021-11-08 AGENCIA ESTATAL CONSEJO SUPERIOR DE INVESTIGACIONES CIENTIFICAS (CSIC) (EQC2021-007142-P); 2021-11-08 UNIVERSIDAD POLITECNICA DE MADRID (EQC2021-007487-P).
Tenders with no signal (misses): [placsp:21008664](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=Yoww4V%2FcVYp70UvEyYJSGw%3D%3D) 2026-11-25; [ted:816330-2026](https://ted.europa.eu/en/notice/-/detail/816330-2026) 2026-11-24; [ted:804670-2026](https://ted.europa.eu/en/notice/-/detail/804670-2026) 2026-11-19.

Corpus: 4,720,359 notices (2,120,847 calls), 2018-10-02 to 2026-11-27; plus lab/corpus_extra/w4-near-miss-es-eqc-notices-placsp.jsonl (37150 tenders). Thresholds: lab/bench.py, top of file.

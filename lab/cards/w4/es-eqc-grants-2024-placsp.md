# PARTIAL: Spain: research agency equipment grants (EQC code), 2024 call, TED and national platform

**Idea.** When the Spanish State Research Agency lists a research body for an equipment grant, that body will tender the instrument and quote the grant code in the notice.
**Rule.** If a research body is on the AEI equipment grant list, expect its tender (contract notice on TED or on the national platform PLACSP, regional platforms included) quoting the same EQC code within 540 days of the list.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** AEI "Adquisición de equipamiento científico-técnico" resolution PDFs (copies hosted by Universidad de Málaga)

**Verdict: PARTIAL.** fails: complete tender list (only matched tenders exist for this source: no baseline)

| | |
|---|---|
| Signals | 334 in the file, 334 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 52%: 173 of 334 (95% interval 46% to 57%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Placebo: the code in a notice on or before the signal date | 1 of 188 codes ever seen in a notice |
| Lead time (signal to tender) | median 301.0 days; middle half 224.0 to 368.0; 100% at least 30 days ahead (n=173) |
| Real tenders in scope | 914; caught 188 (21%); missed 726 |
| Of those in Viran's dataset | 14 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 334 | 38% (127) | 14% (132 of 914) | n/a |
| balanced | 540 | 334 | 52% (173) | 21% (188 of 914) | n/a |
| wide | 730 | 315 | 55% (173) | 22% (205 of 914) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- FAIL **complete tender list**: only matched tenders exist for this source: no baseline
- PASS **enough signals**: 334 scoreable signals (need 30)
- PASS **hit rate**: 52%, 95% interval 46% to 57% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 181 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: 315 of 334 dates are estimates; scored 14 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 301.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-11-21: before 52% (165 of 315), after 42% (8 of 19)

## Leakage
- Signals with any linked tender: 181. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 315. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 188; already in a notice on or before the signal date: 1; only ever in awards, direct awards or prior notices (no call): 7.

## Out of time
- cut 2024-11-21: before 52% (165 of 315), after 42% (8 of 19). Holds.

## Organisations
- 76 organisations in the signals, 76 found as buyers in the corpus (2 exact name, 2 by name inside name, 0 by key words, 72 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-11-21: FUNDACIO CENTRE DE REGULACIO GENOMICA, centre as printed: FUNDACIO CENTRE DE AGR-FUNDACIO PRIVADA CENTRE AGR-FUNDACIO PRIVADA CENTRE DE 0 REGULACIO GENOMICA DE REGULACIO GENOMICA REGULACIO GENOMICA (EQC2024-008613-P). [source](https://www.uma.es/media/files/Propuesta_Resolucion_provisional_EQC2024_vf.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (contract notice on TED or on the national platform PLACSP, regional platforms included) quoting the same EQC code within 540 days of the list. Window closes 2026-05-15.  
  **Happened** 2025-09-18, 301 days later: FUNDACIÓN CENTRO DE REGULACIÓN GENÓMICA, SUMINISTRO E INSTALACIÓN DE UN SECUENCIADOR DE NUEVA GENERACIÓN (NGS) DE LECTURAS CORTAS Y CAPACIDAD DE PRODUCCIÓN MEDIA, ALTA Y SÚPER ALTA PARA LA UNIDAD DE GENÓMICA DE LA FUNDACIÓN CENTRO DE REGULACIÓN GENÓMICA (CRG). [ted:608954-2025](https://ted.europa.eu/en/notice/-/detail/608954-2025)
- **Saw** 2024-11-21: UNIVERSIDAD DE SEVILLA, centre as printed: VICERRECTORADO DE CENTRO DE INVESTIGACIÓN, UNIVERSIDAD DE SEVILLA 0 INVESTIGACION TECNOLOGÍA E INNOVACIÓN (CITIUS) (EQC2024-008566-P). [source](https://www.uma.es/media/files/Propuesta_Resolucion_provisional_EQC2024_vf.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (contract notice on TED or on the national platform PLACSP, regional platforms included) quoting the same EQC code within 540 days of the list. Window closes 2026-05-15.  
  **Happened** 2025-07-03, 224 days later: Rectorado de la Universidad de Sevilla, Suministro de un equipo de tomografía de altas prestaciones con tubo de alta energía. [placsp:17603923](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=9jERmWZq7ACFQ%2FlhRK79lA%3D%3D)
- **Saw** 2024-11-21: UNIVERSIDAD DE BARCELONA, centre as printed: UNIVERSIDAD DE BARCELONA FACULTAD DE BIOLOGIA FACULTAD DE BIOLOGIA 0 (EQC2024-008053-P). [source](https://www.uma.es/media/files/Propuesta_Resolucion_provisional_EQC2024_vf.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (contract notice on TED or on the national platform PLACSP, regional platforms included) quoting the same EQC code within 540 days of the list. Window closes 2026-05-15.  
  **Happened** 2025-11-24, 368 days later: Universitat de Barcelona, Instal·lació i posada en marxa d’un laboratori de bioseguretat P2 per a l’estudi de plantes infectades amb patògens de quarantena.
L’objecte del contracte compren:
- Instal·lació del laboratori P2,
- Una cambra de cultiu per a plantes de mida gran,
- Una cambra de cultiu de plantes de mida petita.
La instal·lació del laboratori comportarà l’adequació de l’espai a tots els estàndards propis d’aques. [placsp:18453667](https://contractaciopublica.cat/ca/detall-publicacio/5b5c2c39-6715-4a3f-b774-cdca218ed8b3/300689805)
- **Saw** 2024-11-21: CENTRE DE RECERCA EN AGRIGENOMICA CSIC-IRTA-UAB-UB (CRAG), centre as printed: AGRIGENOMICA CSIC-IRTA-UAB- AGRIGENOMICA CSIC-IRTA-UAB- AGRIGENOMICA CSIC-IRTA-UAB-UB 0 (EQC2024-008651-P). [source](https://www.uma.es/media/files/Propuesta_Resolucion_provisional_EQC2024_vf.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (contract notice on TED or on the national platform PLACSP, regional platforms included) quoting the same EQC code within 540 days of the list. Window closes 2026-05-15.  
  **Happened** 2025-05-27, 187 days later: Centre de Recerca Agrigenòmica (CRAG), subministrament d’un sistema BD Rhapsody per a la preparació de biblioteques de genòmica de cèl·lula única per al Centre de Recerca en Agrigenòmica CSIC IRTA UAB UB CRAG Projecte EQC2024-008651-P finançat per MICIU/AEI /10.13039/501100011033 y por FEDER, UE.. [placsp:17667767](https://contractaciopublica.cat/ca/detall-publicacio/e5e145db-7b90-43b0-8feb-9c71f9b17933/300511584)
- **Saw** 2024-11-21: AGENCIA ESTATAL CONSEJO SUPERIOR DE INVESTIGACIONES CIENTIFICAS (CSIC), centre as printed: INSTITUTO DE NEUROCIENCIAS UNIDAD DE NEUROBIOLOGIA DEL SUPERIOR DE INVESTIGACIONES 0 0 (IN) DESARROLLO (EQC2024-008324-P). [source](https://www.uma.es/media/files/Propuesta_Resolucion_provisional_EQC2024_vf.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (contract notice on TED or on the national platform PLACSP, regional platforms included) quoting the same EQC code within 540 days of the list. Window closes 2026-05-15.  
  **Happened** 2026-03-18, 482 days later: Secretaría General de la Agencia Estatal Consejo Superior de Investigaciones Científicas, Suministro e instalación de un equipo para el registro y análisis de la actividad eléctrica de tejidos excitables basado en la tecnología de matrices de microelectrodos planares de alta densidad, destinado al Instituto de Neurociencias de la Agencia Estatal Consejo Superior de Investigaciones Científicas.
. [placsp:19265887](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=yQQd9alPHgY2wEhQbcAqug%3D%3D)

Signals with no tender (false alarms): 2024-11-21 UNIVERSIDAD DE ALMERIA (EQC2024-007927-P); 2024-11-21 FUNDACIÓ INSTITUT CATALÀ DE NANOCIÈNCIA I NANOTECNOLOGIA (EQC2024-007952-P); 2024-11-21 UNIVERSIDADE DE SANTIAGO DE COMPOSTELA (EQC2024-008888-P).
Tenders with no signal (misses): [ted:816330-2026](https://ted.europa.eu/en/notice/-/detail/816330-2026) 2026-11-24; [ted:811586-2026](https://ted.europa.eu/en/notice/-/detail/811586-2026) 2026-11-23; [ted:804670-2026](https://ted.europa.eu/en/notice/-/detail/804670-2026) 2026-11-19.

Corpus: 4,720,359 notices (2,120,847 calls), 2018-10-02 to 2026-11-27; plus lab/corpus_extra/w4-near-miss-es-eqc-notices-placsp.jsonl (37150 tenders). Thresholds: lab/bench.py, top of file.

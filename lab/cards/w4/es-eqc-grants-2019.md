# PARTIAL: Spain: research agency equipment grants (EQC code), 2019 call

**Idea.** When the Spanish State Research Agency lists a research body for an equipment grant, that body will tender the instrument and quote the grant code in the notice.
**Rule.** If a research body is on the AEI equipment grant list, expect its tender (TED contract notice) quoting the same EQC code within 540 days of the list.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** AEI "Adquisición de equipamiento científico-técnico" 2019: proposal PDFs on aei.gob.es

**Verdict: PARTIAL.** fails: complete tender list (only matched tenders exist for this source: no baseline); fails: holds after the cut date (cut 2019-10-30: before 22% (123 of 552), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 552 in the file, 552 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 22%: 123 of 552 (95% interval 19% to 26%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Placebo: the code in a notice on or before the signal date | 0 of 181 codes ever seen in a notice |
| Lead time (signal to tender) | median 310.0 days; middle half 225.0 to 392.0; 100% at least 30 days ahead (n=123) |
| Real tenders in scope | 2556; caught 78 (3.0%); missed 2478 |
| Of those in Viran's dataset | 14 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 552 | 15% (85) | 2.0% (50 of 2556) | n/a |
| balanced | 540 | 552 | 22% (123) | 3.0% (78 of 2556) | n/a |
| wide | 730 | 552 | 29% (160) | 4.5% (115 of 2556) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- FAIL **complete tender list**: only matched tenders exist for this source: no baseline
- PASS **enough signals**: 552 scoreable signals (need 30)
- PASS **hit rate**: 22%, 95% interval 19% to 26% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 170 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: 552 of 552 dates are estimates; scored 14 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 310.0 days (need 30)
- FAIL **holds after the cut date**: cut 2019-10-30: before 22% (123 of 552), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 170. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 552. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 181; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 11.

## Out of time
- cut 2019-10-30: before 22% (123 of 552), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 84 organisations in the signals, 78 found as buyers in the corpus (2 exact name, 1 by name inside name, 0 by key words, 75 by national id); 6 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2019-10-30: NIF G41825811, centre / instrument as printed: FUNDACION DPTO. TERAPIA Adquisición de nuevo equipamiento de citometría PUBLICA CELULAR Y analítica para la Unidad de Citometría de CABIMER. ANDALUZA MEDICINA PROGRESO Y REGENERATIVA SALUD (EQC2019-005836-P). [source](https://www.aei.gob.es/sites/default/files/convocatory_info/assistants/2025-10/RPRP_EQC2019_f.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (TED contract notice) quoting the same EQC code within 540 days of the list. Window closes 2021-04-22.  
  **Happened** 2020-09-04, 310 days later: Fundación Pública Andaluza Progreso y Salud, España-Sevilla: Equipo de laboratorio, óptico y de precisión (excepto gafas). [ted:413801-2020](https://ted.europa.eu/en/notice/-/detail/413801-2020)
- **Saw** 2019-10-30: AGENCIA ESTATAL CONSEJO SUPERIOR DE INVESTIGACIONES CIENTIFICAS (CSIC), centre / instrument as printed: AGENCIA ESTATAL INSTITUTO DE Equipo de difracción de rayos X para muestras de CONSEJO SUPERIOR CARBOQUIMICA polvo policristalino como soporte a la investigación DE (ICB) en el ICB INVESTIGACIONES CIENTIFICAS (CSIC) (EQC2019-005389-P). [source](https://www.aei.gob.es/sites/default/files/convocatory_info/assistants/2025-10/RPRP_EQC2019_f.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (TED contract notice) quoting the same EQC code within 540 days of the list. Window closes 2021-04-22.  
  **Happened** 2020-06-10, 224 days later: Presidencia de la Agencia Estatal Consejo Superior de Investigaciones Científicas, M. P., España-Madrid: Difractógrafos. [ted:269277-2020](https://ted.europa.eu/en/notice/-/detail/269277-2020)
- **Saw** 2019-10-30: UNIVERSIDAD DE VIGO, centre / instrument as printed: UNIVERSIDAD DE VICERRECTORADO Renovación de un espectrómetro de fotoelectrones VIGO DE INVESTIGACION de rayos X (XPS), que integre espectroscopia de fotoelectrones de ultravioleta (UPS) y espectroscopia de ángulo resuelt (EQC2019-006555-P). [source](https://www.aei.gob.es/sites/default/files/convocatory_info/assistants/2025-10/RPRP_EQC2019_f.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (TED contract notice) quoting the same EQC code within 540 days of the list. Window closes 2021-04-22.  
  **Happened** 2020-11-23, 390 days later: Universidad de Vigo, España-Vigo: Analizador de espectro. [ted:561201-2020](https://ted.europa.eu/en/notice/-/detail/561201-2020)
- **Saw** 2019-10-30: UNIVERSITAT JAUME I DE CASTELLO, centre / instrument as printed: UNIVERSITAT SERVICIO CENTRAL Consolidación del Clúster de Computación JAUME I DE DE Científica: servidores, almacenamiento y CASTELLO INSTRUMENTACIO equipamiento de red. N CIENTIFICA (EQC2019-006018-P). [source](https://www.aei.gob.es/sites/default/files/convocatory_info/assistants/2025-10/RPRP_EQC2019_f.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (TED contract notice) quoting the same EQC code within 540 days of the list. Window closes 2021-04-22.  
  **Happened** 2020-05-14, 197 days later: Rectorado de la Universidad Jaume I, España-Castellón de la Plana: Servidores de red. [ted:223813-2020](https://ted.europa.eu/en/notice/-/detail/223813-2020)
- **Saw** 2019-10-30: UNIVERSIDAD DE CADIZ, centre / instrument as printed: UNIVERSIDAD DE INSTITUTO DE Laboratorio de fabricación aditiva de metales para CADIZ INVESTIGACIÓN EN el desarrollo de la industria 4.0 en el Campo de MICROSCOPÍA Gibraltar ELECTRÓNICA Y MATERIALES (IMEYMAT) (EQC2019-006374-P). [source](https://www.aei.gob.es/sites/default/files/convocatory_info/assistants/2025-10/RPRP_EQC2019_f.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (TED contract notice) quoting the same EQC code within 540 days of the list. Window closes 2021-04-22.  
  **Happened** 2021-03-12, 499 days later: Rectorado de la Universidad de Cádiz, Equipamiento científico del Laboratorio de Fabricación Aditiva de Metales para el desarrollo de la industria 4.0 en el Campo de Gibraltar y destino en edificio de Talleres de la Escuela Politécnica Superior en el Campus Bahía de Algeciras de la Universidad de Cádiz. Cofinanciado por FEDER 80 %. EQC2019-006374-P. Dos lotes (escáner 3D y equipo fabricación aditiva de piezas metálicas con tecnología). [ted:123457-2021](https://ted.europa.eu/en/notice/-/detail/123457-2021)

Signals with no tender (false alarms): 2019-10-30 UNIVERSIDAD DE SEVILLA (EQC2019-005391-P); 2019-10-30 NIF G41918830 (EQC2019-006475-P); 2019-10-30 UNIVERSIDAD DE CASTILLA-LA MANCHA (EQC2019-006280-P).
Tenders with no signal (misses): [ted:826219-2026](https://ted.europa.eu/en/notice/-/detail/826219-2026) 2026-11-27; [ted:823753-2026](https://ted.europa.eu/en/notice/-/detail/823753-2026) 2026-11-26; [ted:816330-2026](https://ted.europa.eu/en/notice/-/detail/816330-2026) 2026-11-24.

Corpus: 4,720,359 notices (2,120,847 calls), 2018-10-02 to 2026-11-27; plus lab/corpus_extra/w4-near-miss-es-eqc-notices.jsonl (35963 tenders). Thresholds: lab/bench.py, top of file.

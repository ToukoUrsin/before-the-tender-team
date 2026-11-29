# PARTIAL: Spain: research agency equipment grants (EQC code), 2024 call

**Idea.** When the Spanish State Research Agency lists a research body for an equipment grant, that body will tender the instrument and quote the grant code in the notice.
**Rule.** If a research body is on the AEI equipment grant list, expect its tender (TED contract notice) quoting the same EQC code within 540 days of the list.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** AEI "Adquisición de equipamiento científico-técnico" resolution PDFs (copies hosted by Universidad de Málaga)

**Verdict: PARTIAL.** fails: complete tender list (only matched tenders exist for this source: no baseline); fails: holds after the cut date (cut 2024-11-21: before 21% (65 of 315), after 5.3% (1 of 19))

| | |
|---|---|
| Signals | 334 in the file, 334 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 20%: 66 of 334 (95% interval 16% to 24%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Placebo: the code in a notice on or before the signal date | 0 of 78 codes ever seen in a notice |
| Lead time (signal to tender) | median 329.0 days; middle half 233.2 to 427.0; 100% at least 30 days ahead (n=66) |
| Real tenders in scope | 788; caught 78 (9.9%); missed 710 |
| Of those in Viran's dataset | 14 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 334 | 13% (43) | 6.3% (50 of 788) | n/a |
| balanced | 540 | 334 | 20% (66) | 9.9% (78 of 788) | n/a |
| wide | 730 | 315 | 22% (69) | 11% (83 of 788) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- FAIL **complete tender list**: only matched tenders exist for this source: no baseline
- PASS **enough signals**: 334 scoreable signals (need 30)
- PASS **hit rate**: 20%, 95% interval 16% to 24% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 70 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: 315 of 334 dates are estimates; scored 14 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 329.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-11-21: before 21% (65 of 315), after 5.3% (1 of 19)

## Leakage
- Signals with any linked tender: 70. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 315. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 78; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 8.

## Out of time
- cut 2024-11-21: before 21% (65 of 315), after 5.3% (1 of 19). Does not hold.

## Organisations
- 76 organisations in the signals, 76 found as buyers in the corpus (2 exact name, 2 by name inside name, 0 by key words, 72 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-11-21: UNIVERSIDAD DE MALAGA, centre as printed: SERVICIOS CENTRALES DE APOYO SERVICIOS CENTRALES DE APOYO A LA UNIVERSIDAD DE MALAGA 0 A LA INVESTIGACION INVESTIGACION (EQC2024-008610-P). [source](https://www.uma.es/media/files/Propuesta_Resolucion_provisional_EQC2024_vf.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (TED contract notice) quoting the same EQC code within 540 days of the list. Window closes 2026-05-15.  
  **Happened** 2025-10-10, 323 days later: Rectorado de la Universidad de Málaga, Suministro de equipamiento científico para la Unidad de Arqueometría de los Servicios Centrales de Apoyo a la Investigación correspondiente a la Ayuda EQC2024-008610-P, financiado por MCIU/ AEI / 10.13039/501100011033 /UE,FEDER.2 LOTES. [ted:664960-2025](https://ted.europa.eu/en/notice/-/detail/664960-2025)
- **Saw** 2024-11-21: UNIVERSIDAD DE ZARAGOZA, centre as printed: INSTITUTO DE BIOCOMPUTACION Y UNIVERSIDAD DE ZARAGOZA Y FISICA DE SISTEMAS 0 FISICA DE SISTEMAS COMPLEJOS (EQC2024-008019-P). [source](https://www.uma.es/media/files/Propuesta_Resolucion_provisional_EQC2024_vf.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (TED contract notice) quoting the same EQC code within 540 days of the list. Window closes 2026-05-15.  
  **Happened** 2025-07-11, 232 days later: Rectorado de la Universidad de Zaragoza, Adquisicion de equipamiento desglosado en 3 lotes: Lote 1: Equipo semi-automatico de calorimetria isotermica de titulacion; Lote 2: Robot de cristalizacion y Lote 3: Analizador metabolico para la caracterizacion molecular y funcional de sistemas biologicos. Proyecto EQC2024-008019-P, financiado 50% Gobierno de Aragon, y 40% FEDER y 10% Agencia Estatal de Investigacion.. [ted:453391-2025](https://ted.europa.eu/en/notice/-/detail/453391-2025)
- **Saw** 2024-11-21: FUNDACIO INSTITUT CATALA D INVESTIGACIO QUIMICA (ICIQ), centre as printed: FUNDACIO INSTITUT CATALA D INSTITUT CATALA D CATALA D INVESTIGACIO QUIMICA 0 INVESTIGACIO QUIMICA (ICIQ) (EQC2024-007935-P). [source](https://www.uma.es/media/files/Propuesta_Resolucion_provisional_EQC2024_vf.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (TED contract notice) quoting the same EQC code within 540 days of the list. Window closes 2026-05-15.  
  **Happened** 2026-01-22, 427 days later: Fundació Institut Català d'Investigació Química, SUMINISTRO E INSTALACIÓN DE UN DIFRACTÓMETRO DE RAYOS X DE MONOCRISTAL PARA EL INSTITUT CATALÀ D’INVESTIGACIÓ QUÍMICA. [ted:46578-2026](https://ted.europa.eu/en/notice/-/detail/46578-2026)
- **Saw** 2024-11-21: UNIVERSIDAD DE GRANADA, centre as printed: INSTITUTO INTERUNIVERSITARIO DE UNIVERSIDAD DE GRANADA DE INVESTIGACION DEL SISTEMA 0 INVESTIGACION DEL SISTEMA TIERRA (EQC2024-008321-P). [source](https://www.uma.es/media/files/Propuesta_Resolucion_provisional_EQC2024_vf.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (TED contract notice) quoting the same EQC code within 540 days of the list. Window closes 2026-05-15.  
  **Happened** 2025-06-05, 196 days later: Rectorado de la Universidad de Granada, FEDER-EQC2024-008321-P: Canal hidrodinámico de baja intensidad turbulenta y componentes auxiliares que lo acompañan. [ted:362385-2025](https://ted.europa.eu/en/notice/-/detail/362385-2025)
- **Saw** 2024-11-21: UNIVERSIDAD DE HUELVA, centre as printed: FACULTAD DE CIENCIAS DEPARTAMENTO DE QUÍMICA JOSÉ UNIVERSIDAD DE HUELVA 0 0 EXPERIMENTALES CARLOS VÍLCHEZ MARTÍN (EQC2024-008871-P). [source](https://www.uma.es/media/files/Propuesta_Resolucion_provisional_EQC2024_vf.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (TED contract notice) quoting the same EQC code within 540 days of the list. Window closes 2026-05-15.  
  **Happened** 2026-03-30, 494 days later: Rectorado de la Universidad de Huelva, Suministro de microscopio invertido láser confocal con cámara de incubación y sistema de inteligencia artificial para equipamiento científico-tecnológico EQC2024-008871-P de la Universidad de Huelva, cofinanciado por la Unión Europea (FEDER). [ted:216162-2026](https://ted.europa.eu/en/notice/-/detail/216162-2026)

Signals with no tender (false alarms): 2024-11-21 UNIVERSIDAD DE SEVILLA (EQC2024-007888-P); 2024-11-21 UNIVERSIDAD DE BURGOS (EQC2024-008047-P); 2024-11-21 UNIVERSIDADE DA CORUÑA (EQC2024-008831-P).
Tenders with no signal (misses): [ted:816330-2026](https://ted.europa.eu/en/notice/-/detail/816330-2026) 2026-11-24; [ted:811586-2026](https://ted.europa.eu/en/notice/-/detail/811586-2026) 2026-11-23; [ted:804670-2026](https://ted.europa.eu/en/notice/-/detail/804670-2026) 2026-11-19.

## Earlier claim
- {"where": "signals_summary.csv row es-aei-equipment; WRITEUP.md section 2 row Spain; AUDIT.md sections 0, 2, 3", "n_signals": 315, "hit_rate": 0.24, "median_lead_days": 337, "baseline": null, "verdict": "PROVEN", "text": "2024 cohort 75 of 315 (24%) within 2 years so far (proof file); AUDIT: 73 of 315 (23%), 66 in a competition or prior notice (21%); median 337 days from 2024-11-07"}

Corpus: 4,720,359 notices (2,120,847 calls), 2018-10-02 to 2026-11-27; plus lab/corpus_extra/w4-near-miss-es-eqc-notices.jsonl (35963 tenders). Thresholds: lab/bench.py, top of file.

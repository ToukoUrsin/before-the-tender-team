# PARTIAL: Spain: research agency equipment grants (EQC code), 2024 call

**Idea.** When the Spanish State Research Agency lists a research body for an equipment grant, that body will tender the instrument and quote the grant code in the notice.
**Rule.** If a research body is on the AEI equipment grant list, expect its tender (TED contract notice) quoting the same EQC code within 540 days of the list.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** AEI "Adquisición de equipamiento científico-técnico" resolution PDFs (copies hosted by Universidad de Málaga)

**Verdict: PARTIAL.** fails: holds after the cut date (cut 2024-11-21: before 19% (60 of 315), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 315 in the file, 315 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 19%: 60 of 315 (95% interval 15% to 24%) |
| Baseline 1: same organisations, random days away from the signal's own window | 96% (organisation level; after the signal: 95%; n=315) |
| Baseline 2: matched organisations without the signal | 85% (207 control organisations) |
| Same organisations, same length of time just before the signal | 95% |
| Lift over random days | 0.99 (95% interval 0.96 to 1.03) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.12 (95% interval 1.07 to 1.18) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 69 codes ever seen in a notice |
| Lead time (signal to tender) | median 329.0 days; middle half 231.0 to 427.0; 100% at least 30 days ahead (n=60) |
| Real tenders in scope | 788; caught 67 (8.5%); missed 721 |
| Of those in Viran's dataset | 14 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 315 | 12% (39) | 5.5% (43 of 788) | 0.98 |
| balanced | 540 | 315 | 19% (60) | 8.5% (67 of 788) | 0.99 |
| wide | 730 | 315 | 20% (64) | 9.1% (72 of 788) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 315 scoreable signals (need 30)
- PASS **hit rate**: 19%, 95% interval 15% to 24% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 64 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 0.99 (95% interval 0.96 to 1.03) over a baseline of 96%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 315 of 315 dates are estimates; scored 14 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 329.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-11-21: before 19% (60 of 315), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 64. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 315. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 69; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 5.

## Out of time
- cut 2024-11-21: before 19% (60 of 315), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 75 organisations in the signals, 75 found as buyers in the corpus (2 exact name, 2 by name inside name, 0 by key words, 71 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-11-21: UNIVERSIDAD DE MALAGA, centre as printed: SERVICIOS CENTRALES DE APOYO SERVICIOS CENTRALES DE APOYO A LA UNIVERSIDAD DE MALAGA 0 A LA INVESTIGACION INVESTIGACION (EQC2024-008610-P). [source](https://www.uma.es/media/files/Propuesta_Resolucion_provisional_EQC2024_vf.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (TED contract notice) quoting the same EQC code within 540 days of the list. Window closes 2026-05-15.  
  **Happened** 2025-10-10, 323 days later: Rectorado de la Universidad de Málaga, Suministro de equipamiento científico para la Unidad de Arqueometría de los Servicios Centrales de Apoyo a la Investigación correspondiente a la Ayuda EQC2024-008610-P, financiado por MCIU/ AEI / 10.13039/501100011033 /UE,FEDER.2 LOTES. [ted:664960-2025](https://ted.europa.eu/en/notice/-/detail/664960-2025)
- **Saw** 2024-11-21: UNIVERSIDAD MIGUEL HERNANDEZ DE ELCHE, centre as printed: UNIVERSIDAD MIGUEL UNIVERSIDAD MIGUEL UNIVERSIDAD MIGUEL HERNANDEZ DE 0 0 HERNANDEZ DE ELCHE HERNANDEZ DE ELCHE ELCHE (EQC2024-008827-P). [source](https://www.uma.es/media/files/Propuesta_Resolucion_provisional_EQC2024_vf.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (TED contract notice) quoting the same EQC code within 540 days of the list. Window closes 2026-05-15.  
  **Happened** 2025-07-07, 228 days later: Rectorado de la Universidad Miguel Hernández de Elche, Suministro de renovación y mejora de los equipamientos de limpieza, desinfección y esterilización ( (PROYECTO EQC2024-008827-P financiada por MICIU/AEI /10.13039/501100011033 y por “FEDER, UE”) para el Servicio de Experimentación Animal de la Universidad Miguel Hernández de Elche.. [ted:440555-2025](https://ted.europa.eu/en/notice/-/detail/440555-2025)
- **Saw** 2024-11-21: FUNDACIO INSTITUT CATALA D INVESTIGACIO QUIMICA (ICIQ), centre as printed: FUNDACIO INSTITUT CATALA D INSTITUT CATALA D CATALA D INVESTIGACIO QUIMICA 0 INVESTIGACIO QUIMICA (ICIQ) (EQC2024-007935-P). [source](https://www.uma.es/media/files/Propuesta_Resolucion_provisional_EQC2024_vf.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (TED contract notice) quoting the same EQC code within 540 days of the list. Window closes 2026-05-15.  
  **Happened** 2026-01-22, 427 days later: Fundació Institut Català d'Investigació Química, SUMINISTRO E INSTALACIÓN DE UN DIFRACTÓMETRO DE RAYOS X DE MONOCRISTAL PARA EL INSTITUT CATALÀ D’INVESTIGACIÓ QUÍMICA. [ted:46578-2026](https://ted.europa.eu/en/notice/-/detail/46578-2026)
- **Saw** 2024-11-21: CENTRO NACIONAL DE EXPERIMENTACIÓN EN TECNOLOGÍAS DEL HIDRÓGENO Y LAS PILAS DE COMBUSTIBLE, centre as printed: EXPERIMENTACIÓN EN EXPERIMENTACIÓN EN EXPERIMENTACIÓN EN TECNOLOGÍAS 0 0 TECNOLOGÍAS DEL HIDRÓGENO Y TECNOLOGÍAS DEL HIDRÓGENO Y DEL HIDRÓGENO Y LAS PILAS DE (EQC2024-009001-P). [source](https://www.uma.es/media/files/Propuesta_Resolucion_provisional_EQC2024_vf.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (TED contract notice) quoting the same EQC code within 540 days of the list. Window closes 2026-05-15.  
  **Happened** 2025-05-30, 190 days later: Comisión Ejecutiva del Centro Nacional de Experimentación de Tecnologías de Hidrógeno y Pilas de Combustible, Suministro llave en mano de una planta de producción de hidrógeno líquido para el Centro Nacional del Hidrógeno. Actuación EQC2024-009001P, ayuda concedida en convocatoria de adquisición de equipamiento científico técnico del año 2024; en el marco del Plan Estatal Investigación Científica Técnica e Innovación 2021-2023. 
Ayuda cofinanciada por la Unión Europea, Fondo FEDER, EU.. [ted:348553-2025](https://ted.europa.eu/en/notice/-/detail/348553-2025)
- **Saw** 2024-11-21: UNIVERSIDAD DE CADIZ, centre as printed: SERVICIO CENTRAL DE INVESTIGACIÓN UNIVERSIDAD DE CADIZ INVESTIGACIÓN EN CULTIVOS 0 EN CULTIVOS MARINOS (EQC2024-008761-P). [source](https://www.uma.es/media/files/Propuesta_Resolucion_provisional_EQC2024_vf.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (TED contract notice) quoting the same EQC code within 540 days of the list. Window closes 2026-05-15.  
  **Happened** 2026-03-31, 495 days later: Rectorado de la Universidad de Cádiz, Suministro con instalación de Sistemas de la optimización de condiciones ambientales y digitalización de los sistemas de control en Cultivos Marinos para la mejora de la sostenibilidad ambiental y del bienestar animaL Referencia EQC2024-008761-P, financiado por MCIU/AEI/10.13039/501100011033/UE, FEDER. Desglosado en 7 lotes.. [ted:221909-2026](https://ted.europa.eu/en/notice/-/detail/221909-2026)

Signals with no tender (false alarms): 2024-11-21 UNIVERSIDAD DE SEVILLA (EQC2024-007888-P); 2024-11-21 INSTITUTO DE ASTROFISICA DE CANARIAS (IAC) (EQC2024-008755-P); 2024-11-21 CENTRO DE INVESTIGACIONES CIENTÍFICAS Y TECNOLÓGICAS DE EXTREMADURA (EQC2024-008992-P).
Tenders with no signal (misses): [ted:816330-2026](https://ted.europa.eu/en/notice/-/detail/816330-2026) 2026-11-24; [ted:811586-2026](https://ted.europa.eu/en/notice/-/detail/811586-2026) 2026-11-23; [ted:804670-2026](https://ted.europa.eu/en/notice/-/detail/804670-2026) 2026-11-19.

## Earlier claim
- {"where": "signals_summary.csv row es-aei-equipment; WRITEUP.md section 2 row Spain; AUDIT.md sections 0, 2, 3", "n_signals": 315, "hit_rate": 0.24, "median_lead_days": 337, "baseline": null, "verdict": "PROVEN", "text": "2024 cohort 75 of 315 (24%) within 2 years so far (proof file); AUDIT: 73 of 315 (23%), 66 in a competition or prior notice (21%); median 337 days from 2024-11-07"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

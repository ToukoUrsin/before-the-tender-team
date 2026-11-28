# PARTIAL: Spain: research agency equipment grants (EQC code), calls of 2021, 2024 and 2025 together

**Idea.** When the Spanish State Research Agency lists a research body for an equipment grant, that body will tender the instrument and quote the grant code in the notice.
**Rule.** If a research body is on the AEI equipment grant list, expect its tender (TED contract notice) quoting the same EQC code within 540 days of the list.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** AEI "Adquisición de equipamiento científico-técnico" resolution PDFs (copies hosted by Universidad de Málaga)

**Verdict: PARTIAL.** fails: holds after the cut date (cut 2022-12-31: before 44% (96 of 217), after 19% (60 of 315))

| | |
|---|---|
| Signals | 798 in the file, 532 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 29%: 156 of 532 (95% interval 26% to 33%) |
| Baseline 1: same organisations, random days away from the signal's own window | 96% (organisation level; after the signal: 97%; n=531) |
| Baseline 2: matched organisations without the signal | 82% (230 control organisations) |
| Same organisations, same length of time just before the signal | 95% |
| Lift over random days | 1.01 (95% interval 0.99 to 1.03) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.18 (95% interval 1.13 to 1.24) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 211 codes ever seen in a notice |
| Lead time (signal to tender) | median 319.0 days; middle half 244.2 to 428.8; 100% at least 30 days ahead (n=156) |
| Real tenders in scope | 1980; caught 167 (8.4%); missed 1813 |
| Of those in Viran's dataset | 14 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 532 | 19% (100) | 5.5% (109 of 1980) | 1.01 |
| balanced | 540 | 532 | 29% (156) | 8.4% (167 of 1980) | 1.01 |
| wide | 730 | 532 | 34% (181) | 9.8% (194 of 1980) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 532 scoreable signals (need 30)
- PASS **hit rate**: 29%, 95% interval 26% to 33% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 189 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.01 (95% interval 0.99 to 1.03) over a baseline of 96%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 798 of 798 dates are estimates; scored 14 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 319.0 days (need 30)
- FAIL **holds after the cut date**: cut 2022-12-31: before 44% (96 of 217), after 19% (60 of 315)

## Leakage
- Signals with any linked tender: 189. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 798. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 211; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 22.

## Out of time
- cut 2022-12-31: before 44% (96 of 217), after 19% (60 of 315). Does not hold.

## Organisations
- 96 organisations in the signals, 95 found as buyers in the corpus (3 exact name, 2 by name inside name, 1 by key words, 89 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-11-08: AGENCIA ESTATAL CONSEJO SUPERIOR DE INVESTIGACIONES CIENTIFICAS (CSIC), centre / instrument as printed: DPTO. DE ESTRUCTURA SISTEMA INTEGRADO DE IMAGEN ÓPTICA SUPERIOR DE DE BIOTECNOLOGIA DE MACROMOLECULAS NANOSCÓPICA Y MESOSCÓPICA (EQC2021-007293-P). [source](https://www.uma.es/media/files/RD_EQC2021_vf_fda.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (TED contract notice) quoting the same EQC code within 540 days of the list. Window closes 2023-05-02.  
  **Happened** 2022-09-23, 319 days later: Presidencia de la Agencia Estatal Consejo Superior de Investigaciones Científicas, M.P., Suministro e instalación de equipos de microscopía confocal avanzada destinados a varios centros de la Agencia Estatal Consejo Superior de Investigaciones Científicas, M.P.. [ted:517654-2022](https://ted.europa.eu/en/notice/-/detail/517654-2022)
- **Saw** 2021-11-08: UNIVERSIDAD DE ZARAGOZA, centre / instrument as printed: UNIVERSIDAD DE SERVICIOS DE APOYO A A LA INVESTIGACION Magnetómetro SQUID Sub-K ZARAGOZA LA INVESTIGACION - SAI (EQC2021-007030-P). [source](https://www.uma.es/media/files/RD_EQC2021_vf_fda.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (TED contract notice) quoting the same EQC code within 540 days of the list. Window closes 2023-05-02.  
  **Happened** 2022-07-08, 242 days later: Rectorado de la Universidad de Zaragoza, Suministro de un Magnetómetro SQUID Sub-K del proyecto EQC2021-007030-P, financiado por MCIN/AEI/10.13039/501100011033 y por la Unión Europea NextGenerationEU/PRTR, en el marco del Plan de Recuperación, Transformación y Resiliencia  Financiado por la Unión Europea- NextGenerationEU. [ted:367942-2022](https://ted.europa.eu/en/notice/-/detail/367942-2022)
- **Saw** 2021-11-08: UNIVERSIDAD AUTONOMA DE MADRID, centre / instrument as printed: INTERDEPARTAMENTAL emisión de campo de ultra alta resolución AUTONOMA DE AL DE DE INVESTIGACION para aplicaciones en nanolitografía, imagen, (EQC2021-007091-P). [source](https://www.uma.es/media/files/RD_EQC2021_vf_fda.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (TED contract notice) quoting the same EQC code within 540 days of the list. Window closes 2023-05-02.  
  **Happened** 2022-05-18, 191 days later: Universidad Autónoma de Madrid, Suministro e instalación de un Equipo de Litografía por Haz de Electrones de Ultra-Alta Resolución, Imagen y Nanoingeniería con accesorio de Análisis Químico en la Universidad Autónoma de Madrid. [ted:264488-2022](https://ted.europa.eu/en/notice/-/detail/264488-2022)
- **Saw** 2021-11-08: UNIVERSIDADE DE SANTIAGO DE COMPOSTELA, centre / instrument as printed: SANTIAGO DE DE INVESTIGACION E INVESTIGACION E la versatilidad experimental de los (EQC2021-007028-P). [source](https://www.uma.es/media/files/RD_EQC2021_vf_fda.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (TED contract notice) quoting the same EQC code within 540 days of the list. Window closes 2023-05-02.  
  **Happened** 2023-02-27, 476 days later: Universidad de Santiago de Compostela, Suministro de un difractómetro de R-X de monocristal con doble fuente de radiación (Cu y Mo) y sistema automático de carga de las muestras. [ted:120946-2023](https://ted.europa.eu/en/notice/-/detail/120946-2023)
- **Saw** 2024-11-21: FUNDACIO INSTITUT CATALA D INVESTIGACIO QUIMICA (ICIQ), centre as printed: FUNDACIO INSTITUT CATALA D INSTITUT CATALA D CATALA D INVESTIGACIO QUIMICA 0 INVESTIGACIO QUIMICA (ICIQ) (EQC2024-008939-P). [source](https://www.uma.es/media/files/Propuesta_Resolucion_provisional_EQC2024_vf.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (TED contract notice) quoting the same EQC code within 540 days of the list. Window closes 2026-05-15.  
  **Happened** 2026-01-23, 428 days later: Fundació Institut Català d'Investigació Química, SUMINISTRO E INSTALACIÓN DE UN ANALIZADOR DINAMOMECÁNICO PARA EL INSTITUT CATALÀ D’INVESTIGACIÓ QUÍMICA. [ted:51549-2026](https://ted.europa.eu/en/notice/-/detail/51549-2026)

Signals with no tender (false alarms): 2021-11-08 INSTITUTO DE CIENCIAS FOTONICAS (EQC2021-006782-P); 2024-11-21 UNIVERSIDAD DE SEVILLA (EQC2024-007934-P); 2024-11-21 AGENCIA ESTATAL CONSEJO SUPERIOR DE INVESTIGACIONES CIENTIFICAS (CSIC) (EQC2024-008306-P).
Tenders with no signal (misses): [ted:816330-2026](https://ted.europa.eu/en/notice/-/detail/816330-2026) 2026-11-24; [ted:804670-2026](https://ted.europa.eu/en/notice/-/detail/804670-2026) 2026-11-19; [ted:805865-2026](https://ted.europa.eu/en/notice/-/detail/805865-2026) 2026-11-19.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

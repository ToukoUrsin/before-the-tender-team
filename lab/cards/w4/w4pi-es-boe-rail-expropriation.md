# PARTIAL: Spain: rail expropriation notices (owners called, payments) for a named project

**Idea.** Before ADIF can build, it must publish the project and the list of land it needs in the BOE; the works tender for the same named project follows.
**Rule.** If a BOE notice calls owners for expropriation records or payment for a named ADIF construction project, expect its works tender naming the same project within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Boletín Oficial del Estado, section V-B (open data API, daily summaries)

**Verdict: PARTIAL.** fails: hit rate (11%, 95% interval 7.6% to 17% (lower end must reach 10%))

| | |
|---|---|
| Signals | 214 in the file, 193 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 11%: 22 of 193 (95% interval 7.6% to 17%) |
| Baseline 1: same organisations, random days away from the signal's own window | 3.1% (organisation level; after the signal: 11%; n=193) |
| Baseline 2: matched organisations without the signal | 0% (5 control organisations) |
| Same organisations, same length of time just before the signal | 23% |
| Lift over random days | 3.48 (95% interval 1.48 to 8.15) |
| Lift over matched organisations | 45.00 (95% interval 2.75 to 736.62) |
| Lead time (signal to tender) | median 95.5 days; middle half 68.8 to 243.8; 86% at least 30 days ahead (n=22) |
| Real tenders in scope | 636; caught 32 (5.0%); missed 604 |
| Of those in Viran's dataset | 1 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 214 | 7.0% (15) | 3.1% (20 of 636) | 3.18 |
| balanced | 365 | 193 | 11% (22) | 5.0% (32 of 636) | 3.48 |
| wide | 730 | 104 | 14% (15) | 7.1% (45 of 636) | 1.23 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 193 scoreable signals (need 30)
- FAIL **hit rate**: 11%, 95% interval 7.6% to 17% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.48 (95% interval 1.48 to 8.15) over a baseline of 3.1%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 45.00 (95% interval 2.75 to 736.62) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 95.5 days (need 30)
- PASS **holds after the cut date**: cut 2025-03-21: before 12% (16 of 135), after 10% (6 of 58)

## Leakage
- Signals with any linked tender: 29. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-03-21: before 12% (16 of 135), after 10% (6 of 58). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-04-26: Administrador de Infraestructuras Ferroviarias, Proyecto de Construcción de renovación integral de infraestructura y vía. L/Monforte de Lemos – Bif. Chapela. Tramo: Estación de Redondela - Estación de Vigo - Guixar. [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2024-15133)  
  **Predicted** If a BOE notice calls owners for expropriation records or payment for a named ADIF construction project, expect its works tender naming the same project within 365 days. Window closes 2025-04-26.  
  **Happened** 2024-07-02, 67 days later: Adif-Alta Velocidad, Obras de ejecución del proyecto de construcción de renovación integral de infraestructura y vía. L/ Monforte de Lemos - bif. Chapela. Tramo: estación de Redondela - estación de Vigo-Guixar.. [ted:393341-2024](https://ted.europa.eu/en/notice/-/detail/393341-2024)
- **Saw** 2024-06-05: Administrador de Infraestructuras Ferroviarias, Proyecto de Construcción de Renovación Integral de los túneles de Villabona (90 I y 90 II). Línea León -Gijón. [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2024-20599)  
  **Predicted** If a BOE notice calls owners for expropriation records or payment for a named ADIF construction project, expect its works tender naming the same project within 365 days. Window closes 2025-06-05.  
  **Happened** 2025-02-03, 243 days later: Administrador de Infraestructuras Ferroviarias, Ejecución de las obras del proyecto de construcción de renovación integral de los túneles de Villabona (90i y 90ii). línea león-Gijón. [ted:73579-2025](https://ted.europa.eu/en/notice/-/detail/73579-2025)
- **Saw** 2024-10-10: Administrador de Infraestructuras Ferroviarias, Proyecto de construcción de ampliación de apartaderos a 750 m en la Red Ferroviaria de Interés General del Estado. Subdirección de Operaciones Norte. Línea Palencia - Santander. Estaciones de Cobejo y de Los Corrales de Buelna. [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2024-36268)  
  **Predicted** If a BOE notice calls owners for expropriation records or payment for a named ADIF construction project, expect its works tender naming the same project within 365 days. Window closes 2025-10-10.  
  **Happened** 2024-11-06, 27 days later: Administrador de Infraestructuras Ferroviarias, Ampliación de apartaderos a 750 m en la red ferroviaria de interés general del estado. Subdirección de Operaciones Norte. Línea Palencia-Santander. Estaciones de Cobejo y de Los Corrales de Buelna. (provincia de Cantabria).. [ted:675450-2024](https://ted.europa.eu/en/notice/-/detail/675450-2024)
- **Saw** 2024-11-22: Administrador de Infraestructuras Ferroviarias, Proyecto de Construcción para la estabilización de la ladera de Almargen en la línea Bobadilla - Algeciras, P.K. 35+000 - 42+000. Cañete la Real (Málaga). [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2024-42608)  
  **Predicted** If a BOE notice calls owners for expropriation records or payment for a named ADIF construction project, expect its works tender naming the same project within 365 days. Window closes 2025-11-22.  
  **Happened** 2025-02-14, 84 days later: Administrador de Infraestructuras Ferroviarias, EJECUCIÓN DE LAS OBRAS DE LOS PROYECTOS DE CONSTRUCCIÓN DE:
- OBRAS DE EJECUCIÓN DEL PROYECTO DE CONSTRUCCIÓN PARA LA ESTABILIZACIÓN DE LA LADERA DE ALMARGEN EN LA LÍNEA BOBADILLA-ALGECIRAS. P.K: 35+000 – 42+000. CAÑETE LA REAL (MÁLAGA)
- OBRAS DE EJECUCIÓN DEL PROYECTO DE CONSTRUCCIÓN PARA LA AMPLIACIÓN DE GÁLIBO DE LOS TÚNELES DE LA LÍNEA 420 "BOBADILLA-ALGECIRAS". [ted:100685-2025](https://ted.europa.eu/en/notice/-/detail/100685-2025)
- **Saw** 2025-05-06: Administrador de Infraestructuras Ferroviarias, Proyecto de Construcción de actuaciones de mejora del drenaje frente a inundaciones en la Línea Madrid - Valencia a su paso por el T.M. de Benifaió (Valencia). [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2025-16121)  
  **Predicted** If a BOE notice calls owners for expropriation records or payment for a named ADIF construction project, expect its works tender naming the same project within 365 days. Window closes 2026-05-06.  
  **Happened** 2026-03-05, 303 days later: Administrador de Infraestructuras Ferroviarias, Obras de ejecución del proyecto de construcción de actuaciones de mejora del drenaje frente a inundaciones en la Línea Madrid-Valencia a su paso por el Término Municipal de Benifaió (Valencia).. [ted:152777-2026](https://ted.europa.eu/en/notice/-/detail/152777-2026)

Signals with no tender (false alarms): 2021-01-27 Administrador de Infraestructuras Ferroviarias; 2024-04-19 Administrador de Infraestructuras Ferroviarias; 2025-02-27 Administrador de Infraestructuras Ferroviarias.
Tenders with no signal (misses): [ted:827832-2026](https://ted.europa.eu/en/notice/-/detail/827832-2026) 2026-11-27; [ted:807702-2026](https://ted.europa.eu/en/notice/-/detail/807702-2026) 2026-11-20; [ted:800525-2026](https://ted.europa.eu/en/notice/-/detail/800525-2026) 2026-11-18.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

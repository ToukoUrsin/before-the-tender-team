# DEAD: Spain: appeal against the award or an exclusion dismissed or not admitted (control class)

**Idea.** Control: the award stands.
**Rule.** If a Spanish review tribunal dismisses or does not admit an appeal against an award or an exclusion, a new call from the same buyer for the same object 30 to 365 days later is not expected (control).
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Spanish regional procurement review tribunals: TARCJA (Andalusia), TACP (Community of Madrid), TCCSP (Catalonia): published resolutions

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.55, interval 0.42 to 0.71, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 2056 in the file, 1472 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 5.6%: 83 of 1472 (95% interval 4.6% to 6.9%) |
| Baseline 1: same organisations, random days away from the signal's own window | 10% (organisation level; after the signal: 5.6%; n=1472) |
| Baseline 2: matched organisations without the signal | 0.1% (798 control organisations) |
| Same organisations, same length of time just before the signal | 35% |
| Lift over random days | 0.55 (95% interval 0.42 to 0.71) |
| Lift over matched organisations | 30.93 (95% interval 9.22 to 103.69) |
| Lead time (signal to tender) | median 167.0 days; middle half 116.5 to 245.0; 100% at least 30 days ahead (n=83) |
| Real tenders in scope | 38722; caught 182 (0.5%); missed 38540 |
| Of those in Viran's dataset | 142 in scope, 5 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1645 | 3.3% (55) | 0.2% (89 of 38722) | 0.60 |
| balanced | 365 | 1472 | 5.6% (83) | 0.5% (182 of 38722) | 0.55 |
| wide | 540 | 1273 | 7.3% (93) | 0.6% (235 of 38722) | 0.51 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1472 scoreable signals (need 30)
- FAIL **hit rate**: 5.6%, 95% interval 4.6% to 6.9% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.55 (95% interval 0.42 to 0.71) over a baseline of 10%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 30.93 (95% interval 9.22 to 103.69) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 167.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-08-20: before 5.4% (56 of 1030), after 6.1% (27 of 442)

## Leakage
- Signals with any linked tender: 157. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-08-20: before 5.4% (56 of 1030), after 6.1% (27 of 442). Does not hold.

## Organisations
- 1086 organisations in the signals, 943 found as buyers in the corpus (104 exact name, 334 by name inside name, 100 by key words, 405 by national id); 143 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-12-21: Agencia Pública Andaluza de Educación, appeal against the award or an exclusion dismissed: “Servicio de apoyo y asistencia escolar para alumnado con necesidades educativas especiales en los centros docentes públicos de la provincia de Huelva, dependientes de la Consejería de Desarrollo Educativo y Formación Profesiona (TARCJA 601/2022). [source](https://www.juntadeandalucia.es/sites/default/files/2023-01/Resolucion_601_22_Recurso_487_22.pdf)  
  **Predicted** If a Spanish review tribunal dismisses or does not admit an appeal against an award or an exclusion, a new call from the same buyer for the same object 30 to 365 days later is not expected (control). Window closes 2023-12-21.  
  **Happened** 2023-06-06, 167 days later: AGENCIA PÚBLICA ANDALUZA DE EDUCACIÓN - GERENCIA PROVINCIAL DE CÓRDOBA, 00046/ISE/2023/CO SERVICIO DE APOYO Y ASISTENCIA ESCOLAR PARA ALUMNADO CON NECESIDADES EDUCATIVAS ESPECIALES EN LOS CENTROS DOCENTES PÚBLICOS DE LA PROVINCIA DE CÓRDOBA. [ted:336410-2023](https://ted.europa.eu/en/notice/-/detail/336410-2023)
- **Saw** 2024-09-06: Universidad de Sevilla, appeal against the award or an exclusion dismissed: Acuerdo marco para el suministro, instalación y servicios asociados de equipamiento informático-multimedia de la Universidad de Sevilla (TARCJA 345/2024). [source](https://www.juntadeandalucia.es/sites/default/files/2024-10/Resolucion_345_24_Recurso_298_24.pdf)  
  **Predicted** If a Spanish review tribunal dismisses or does not admit an appeal against an award or an exclusion, a new call from the same buyer for the same object 30 to 365 days later is not expected (control). Window closes 2025-09-06.  
  **Happened** 2024-10-25, 49 days later: Rectorado de la Universidad de Sevilla, Acuerdo Marco para la contratación de servicios de mantenimiento preventivo y correctivo, reparación y servicios asociados de los equipos físicos (hardware) y lógicos (software de fabricante para la gestión de dichos equipos) relacionados con las Tecnologías de la Información (TI) en la US.. [ted:650614-2024](https://ted.europa.eu/en/notice/-/detail/650614-2024)
- **Saw** 2024-09-27: Agencia de Medio Ambiente y Agua de Andalucía, appeal against the award or an exclusion dismissed: Aprovechamiento cinegético en montes públicos de la provincia de Huelva para el periodo 2024-2029, mediante adjudicación a terceros (TARCJA 399/2024). [source](https://www.juntadeandalucia.es/sites/default/files/2024-10/Resolucion_399_24_Recurso_375_24.pdf)  
  **Predicted** If a Spanish review tribunal dismisses or does not admit an appeal against an award or an exclusion, a new call from the same buyer for the same object 30 to 365 days later is not expected (control). Window closes 2025-09-27.  
  **Happened** 2025-05-23, 238 days later: AGENCIA DE MEDIO AMBIENTE Y AGUA DE ANDALUCIA, M.P., CONTR 2025 134630 APROVECHAMIENTO CINEGÉTICO EN MONTES PÚBLICOS DE LA PROVINCIA DE SEVILLA MEDIANTE LA ADJUDICACIÓN A TERCEROS PARA EL PERÍODO 2025-2030.. [ted:333684-2025](https://ted.europa.eu/en/notice/-/detail/333684-2025)
- **Saw** 2025-03-20: Universidad Carlos III de Madrid, appeal against the award or an exclusion dismissed: Servicio de mantenimiento higiénico sanitario de riesgo frente a la legionela de la Universidad Carlos III de Madrid (TACP MADRID 108/2025). [source](https://www.comunidad.madrid/tacp/sites/default/files/resolucion_108-2025_expediente_061-2025.pdf)  
  **Predicted** If a Spanish review tribunal dismisses or does not admit an appeal against an award or an exclusion, a new call from the same buyer for the same object 30 to 365 days later is not expected (control). Window closes 2026-03-20.  
  **Happened** 2026-01-27, 313 days later: Rector de la Universidad Carlos III de Madrid, Servicio de Mantenimiento Higienico-Sanitario de instalaciones de riesgo frente a la legionella de la universidad Carlos IIIde Madrid.. [ted:57249-2026](https://ted.europa.eu/en/notice/-/detail/57249-2026)
- **Saw** 2025-07-15: Servicio Andaluz de Salud, appeal against the award or an exclusion dismissed: Acuerdo marco con va- rias empresas por el que se fijan las condiciones para la contratación del servicio de asistencia sanitaria comple- mentaria para procedimientos quirúrgicos a usuarios del Servicio Andaluz de Salud (SAS) en (TARCJA 421/2025). [source](https://www.juntadeandalucia.es/sites/default/files/2025-08/Resolucion_421_25_Recurso_346_25.pdf)  
  **Predicted** If a Spanish review tribunal dismisses or does not admit an appeal against an award or an exclusion, a new call from the same buyer for the same object 30 to 365 days later is not expected (control). Window closes 2026-07-15.  
  **Happened** 2025-11-07, 115 days later: Servicio Andaluz de Salud. Servicios Centrales, Acuerdo Marco de Servicio CCA. IW1GKTX. [ted:740994-2025](https://ted.europa.eu/en/notice/-/detail/740994-2025)

Signals with no tender (false alarms): 2021-01-08 Ayuntamiento de Fuengirola (Málaga) (TARCJA 1/2021); 2022-10-05 AJUNTAMENT DE VILANOVA I LA GELTRÚ (TCCSP 236/2022); 2024-05-06 Consejería de Fomento, Articulación del Territorio y Vivienda (TARCJA 197/2024).
Tenders with no signal (misses): [ted:824608-2026](https://ted.europa.eu/en/notice/-/detail/824608-2026) 2026-11-27; [ted:824626-2026](https://ted.europa.eu/en/notice/-/detail/824626-2026) 2026-11-27; [ted:824639-2026](https://ted.europa.eu/en/notice/-/detail/824639-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

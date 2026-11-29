# PARTIAL: Spain: Plan INVEAT assigns devices of a type to a region (old devices to renew, extra units) -> a call for that device type by the region's health service or one of its hospitals

**Idea.** The hospital-by-hospital INVEAT cards are dead because the regions bought. Same list, read at region level: if the plan gives a region devices of a type, some public health buyer of that region has to tender for that type.
**Rule.** If Plan INVEAT assigns a region devices of type X, expect a call for tenders on TED (CPV 331) naming that device type by the region's health service or one of its hospitals within 365 days of the list.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Plan INVEAT (Plan de inversiones en equipos de alta tecnologia), Ministerio de Sanidad, annexes 2 and 3

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.16 (95% interval 0.73 to 1.83) over a baseline of 21%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2022-03-01: before 24% (30 of 126), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 126 in the file, 126 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 24%: 30 of 126 (95% interval 17% to 32%) |
| Baseline 1: same organisations, random days away from the signal's own window | 21% (organisation level; after the signal: 24%; n=126) |
| Baseline 2: matched organisations without the signal | 2.4% (17 control organisations) |
| Same organisations, same length of time just before the signal | 20% |
| Lift over random days | 1.16 (95% interval 0.73 to 1.83) |
| Lift over matched organisations | 8.71 (95% interval 2.96 to 25.62) |
| Lead time (signal to tender) | median 101.0 days; middle half 29.5 to 165.2; 73% at least 30 days ahead (n=30) |
| Real tenders in scope | 5948; caught 40 (0.7%); missed 5908 |
| Of those in Viran's dataset | 28 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 126 | 18% (23) | 0.4% (25 of 5948) | 1.49 |
| balanced | 365 | 126 | 24% (30) | 0.7% (40 of 5948) | 1.16 |
| wide | 730 | 126 | 36% (45) | 1.3% (75 of 5948) | 1.16 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 126 scoreable signals (need 30)
- PASS **hit rate**: 24%, 95% interval 17% to 32% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.16 (95% interval 0.73 to 1.83) over a baseline of 21%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 8.71 (95% interval 2.96 to 25.62) over a baseline of 2.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 101.0 days (need 30)
- FAIL **holds after the cut date**: cut 2022-03-01: before 24% (30 of 126), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 54. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2022-03-01: before 24% (30 of 126), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 18 organisations in the signals, 18 found as buyers in the corpus (18 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-03-01: Servicio Murciano de Salud, Plan INVEAT assigns Murcia 6 MRI scanner (1 to renew, 5 additional) in 6 centres; annex pages 111 123 (INVEAT-REG-040). [source](https://www.sanidad.gob.es/profesionales/prestacionesSanitarias/PlanINVEAT/pdf/Plan_INVEAT.pdf)  
  **Predicted** If Plan INVEAT assigns a region devices of type X, expect a call for tenders on TED (CPV 331) naming that device type by the region's health service or one of its hospitals within 365 days of the list. Window closes 2023-03-01.  
  **Happened** 2022-05-27, 87 days later: SERVICIO MURCIANO DE SALUD, ADQUISICIÓN, INSTALACIÓN Y PUESTA EN MARCHA DE MONITORES COMPATIBLES CON RMN Y UN RESPIRADOR CONDICIONADO PARA USO EN SALA DE RESONANCIA MAGNÉTICA. [ted:282735-2022](https://ted.europa.eu/en/notice/-/detail/282735-2022)
- **Saw** 2022-03-01: Servicio Navarro de Salud-Osasunbidea, Plan INVEAT assigns Navarra 1 PET-CT scanner (0 to renew, 1 additional) in 1 centres; annex pages 122 (INVEAT-REG-112). [source](https://www.sanidad.gob.es/profesionales/prestacionesSanitarias/PlanINVEAT/pdf/Plan_INVEAT.pdf)  
  **Predicted** If Plan INVEAT assigns a region devices of type X, expect a call for tenders on TED (CPV 331) naming that device type by the region's health service or one of its hospitals within 365 days of the list. Window closes 2023-03-01.  
  **Happened** 2022-03-30, 29 days later: Servicio Navarro de Salud-Osasunbidea, OB5/2022 Suministro de un PET-CT y un SPECT-CT junto con la obra necesaria de adaptación de los locales (incluyendo proyecto y Dirección de obra). [ted:165103-2022](https://ted.europa.eu/en/notice/-/detail/165103-2022)
- **Saw** 2022-03-01: Servicio Riojano de Salud, Plan INVEAT assigns La Rioja 2 MRI scanner (1 to renew, 1 additional) in 2 centres; annex pages 111 132 (INVEAT-REG-038). [source](https://www.sanidad.gob.es/profesionales/prestacionesSanitarias/PlanINVEAT/pdf/Plan_INVEAT.pdf)  
  **Predicted** If Plan INVEAT assigns a region devices of type X, expect a call for tenders on TED (CPV 331) naming that device type by the region's health service or one of its hospitals within 365 days of the list. Window closes 2023-03-01.  
  **Happened** 2022-08-05, 157 days later: Servicio Riojano de Salud, Suministro de marcapasos, desfibriladores, resincronizadores y otro material fungible para el Servicio de Cardiología del Hospital San Pedro del SERIS.. [ted:426750-2022](https://ted.europa.eu/en/notice/-/detail/426750-2022)
- **Saw** 2022-03-01: Gerencia Regional de Salud de Castilla y León, Plan INVEAT assigns Castilla y León 3 MRI scanner (2 to renew, 1 additional) in 3 centres; annex pages 110 123 (INVEAT-REG-034). [source](https://www.sanidad.gob.es/profesionales/prestacionesSanitarias/PlanINVEAT/pdf/Plan_INVEAT.pdf)  
  **Predicted** If Plan INVEAT assigns a region devices of type X, expect a call for tenders on TED (CPV 331) naming that device type by the region's health service or one of its hospitals within 365 days of the list. Window closes 2023-03-01.  
  **Happened** 2022-03-22, 21 days later: Gerencia de Asistencia Sanitaria de Ávila, Contrato mixto de suministro y obra necesaria para la instalación y puesta en funcionamiento de una resonancia magnética para el complejo asistencial de Ávila, y retirada del equipo actual, financiado como parte de la respuesta de la unión a la pandemia del COVID-19, fondo europeo OE REACT-UE 5. [ted:148555-2022](https://ted.europa.eu/en/notice/-/detail/148555-2022)
- **Saw** 2022-03-01: Conselleria de Sanidad (Comunidad Valenciana), Plan INVEAT assigns Comunidad Valenciana 2 haemodynamics (cardiac catheterisation) room (2 to renew, 0 additional) in 2 centres; annex pages 118 (INVEAT-REG-098). [source](https://www.sanidad.gob.es/profesionales/prestacionesSanitarias/PlanINVEAT/pdf/Plan_INVEAT.pdf)  
  **Predicted** If Plan INVEAT assigns a region devices of type X, expect a call for tenders on TED (CPV 331) naming that device type by the region's health service or one of its hospitals within 365 days of the list. Window closes 2023-03-01.  
  **Happened** 2022-12-02, 276 days later: Departamento de Salud Valencia - Arnau de Vilanova - Llíria. Dirección Económica-Gerencia, Suministro e instalación de la sala de Hemodinámica para el Hospital Arnau de Vilanova del Departamento de Salud Valencia Arnau de Vilanova-Llíria.. [ted:671430-2022](https://ted.europa.eu/en/notice/-/detail/671430-2022)

Signals with no tender (false alarms): 2022-03-01 Servicio Cántabro de Salud (INVEAT-REG-001); 2022-03-01 Servicio Andaluz de Salud (INVEAT-REG-041); 2022-03-01 Servicio Madrileño de Salud (INVEAT-REG-083).
Tenders with no signal (misses): [ted:825403-2026](https://ted.europa.eu/en/notice/-/detail/825403-2026) 2026-11-27; [ted:825482-2026](https://ted.europa.eu/en/notice/-/detail/825482-2026) 2026-11-27; [ted:825743-2026](https://ted.europa.eu/en/notice/-/detail/825743-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

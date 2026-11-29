# PROVEN: Spain: rail project put on public display for land occupation in the official gazette (named project)

**Idea.** Before ADIF can build, it must publish the project and the list of land it needs in the BOE; the works tender for the same named project follows.
**Rule.** If ADIF or ADIF Alta Velocidad puts a named construction project on public display in the BOE for the declaration of need of occupation, expect its works tender naming the same project (the distinctive words of the project name, in the same order and the same section, in the tender title) within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Boletín Oficial del Estado, section V-B (open data API, daily summaries)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 530 in the file, 437 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 26%: 115 of 437 (95% interval 22% to 31%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.5% (organisation level; after the signal: 24%; n=361) |
| Baseline 2: matched organisations without the signal | 0% (5 control organisations) |
| Same organisations, same length of time just before the signal | 1.2% |
| Lift over random days | 9.03 (95% interval 4.71 to 17.33) |
| Lift over matched organisations | 231.00 (95% interval 14.41 to 3703.78) |
| Lead time (signal to tender) | median 253.0 days; middle half 152.5 to 426.0; 98% at least 30 days ahead (n=115) |
| Real tenders in scope | 640; caught 150 (23%); missed 490 |
| Of those in Viran's dataset | 1 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 514 | 17% (87) | 15% (97 of 640) | 6.03 |
| balanced | 730 | 437 | 26% (115) | 23% (150 of 640) | 9.03 |
| wide | 1095 | 360 | 30% (107) | 27% (173 of 640) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 437 scoreable signals (need 30)
- PASS **hit rate**: 26%, 95% interval 22% to 31% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 9.03 (95% interval 4.71 to 17.33) over a baseline of 2.5%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 231.00 (95% interval 14.41 to 3703.78) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 253.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-05-05: before 27% (84 of 306), after 24% (31 of 131)

## Leakage
- Signals with any linked tender: 142. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-05-05: before 27% (84 of 306), after 24% (31 of 131). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-02-11: Administrador de Infraestructuras Ferroviarias, Proyecto de protección acústica del Eje Atlántico de Alta Velocidad. Tramo: Padrón - A Coruña. [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2021-6286)  
  **Predicted** If ADIF or ADIF Alta Velocidad puts a named construction project on public display in the BOE for the declaration of need of occupation, expect its works tender naming the same project (the distinctive words of the project name, in the same order and the same section, in the tender title) within 730 days. Window closes 2023-02-11.  
  **Happened** 2022-04-05, 418 days later: ADIF-ALTA VELOCIDAD, EJECUCIÓN DE LAS OBRAS DEL PROYECTO DE PROTECCIÓN ACÚSTICA DEL EJE ATLÁNTICO DE ALTA VELOCIDAD. TRAMO: PADRÓN-A CORUÑA.. [ted:178419-2022](https://ted.europa.eu/en/notice/-/detail/178419-2022)
- **Saw** 2021-04-24: Administrador de Infraestructuras Ferroviarias, Proyecto Constructivo de Renovación de Vía del Tramo Ourense-Monforte de Lemos. Línea 810. [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2021-19989)  
  **Predicted** If ADIF or ADIF Alta Velocidad puts a named construction project on public display in the BOE for the declaration of need of occupation, expect its works tender naming the same project (the distinctive words of the project name, in the same order and the same section, in the tender title) within 730 days. Window closes 2023-04-24.  
  **Happened** 2021-07-05, 72 days later: Administrador de Infraestructuras Ferroviarias, Obras de ejecución del proyecto constructivo de renovación de vía del tramo Ourense-Monforte de Lemos. Línea 810. [ted:335658-2021](https://ted.europa.eu/en/notice/-/detail/335658-2021)
- **Saw** 2021-12-17: Administrador de Infraestructuras Ferroviarias, Proyecto Constructivo de renovación, cambio de ancho y adaptaciones de Xátiva - Nudo de la Teja. Nuevo acceso ferroviario de alta velocidad de Levante. Madrid - Castilla-La Mancha - Comunidad Valenciana - Región de Murcia. [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2021-50813)  
  **Predicted** If ADIF or ADIF Alta Velocidad puts a named construction project on public display in the BOE for the declaration of need of occupation, expect its works tender naming the same project (the distinctive words of the project name, in the same order and the same section, in the tender title) within 730 days. Window closes 2023-12-17.  
  **Happened** 2022-05-18, 152 days later: ADIF ALTA VELOCIDAD, Ejecución de las obras del proyecto constructivo de renovación, cambio de ancho y adaptaciones de Xátiva - Nudo de La Teja. Nuevo acceso ferroviario de Alta Velocidad de Levante. Madrid - Castilla La. [ted:264078-2022](https://ted.europa.eu/en/notice/-/detail/264078-2022)
- **Saw** 2022-11-17: Administrador de Infraestructuras Ferroviarias, Adaptación del Proyecto de ejecución de un apeadero de cercanías en La Tenería (Pinto). [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2022-35851)  
  **Predicted** If ADIF or ADIF Alta Velocidad puts a named construction project on public display in the BOE for the declaration of need of occupation, expect its works tender naming the same project (the distinctive words of the project name, in the same order and the same section, in the tender title) within 730 days. Window closes 2024-11-16.  
  **Happened** 2023-07-28, 253 days later: ADMINISTRADOR DE INFRAESTRUCTURAS FERROVIARIAS, OBRAS DE EJECUCIÓN DEL PROYECTO: ADAPTACIÓN DEL PROYECTO DE EJECUCIÓN DE UN APEADERO DE CERCANÍAS EN LA TENERÍA (PINTO).. [ted:459411-2023](https://ted.europa.eu/en/notice/-/detail/459411-2023)
- **Saw** 2022-12-01: Administrador de Infraestructuras Ferroviarias, Proyecto Básico para la mejora de las condiciones de accesibilidad, evacuación y ventilación en caso de incendio de la estación subterránea de cercanías de Puente Alcocer. [source](https://www.boe.es/diario_boe/txt.php?id=BOE-B-2022-37754)  
  **Predicted** If ADIF or ADIF Alta Velocidad puts a named construction project on public display in the BOE for the declaration of need of occupation, expect its works tender naming the same project (the distinctive words of the project name, in the same order and the same section, in the tender title) within 730 days. Window closes 2024-11-30.  
  **Happened** 2024-06-19, 566 days later: Administrador de Infraestructuras Ferroviarias, EJECUCIÓN DE LAS OBRAS DE LOS PROYECTOS DE CONSTRUCCIÓN PARA LA MEJORA DE LAS CONDICIONES DE ACCESIBILIDAD, EVACUACIÓN Y VENTILACIÓN EN CASO DE INCENDIO DE LAS ESTACIONES SUBTERRÁNEAS DE CERCANÍAS DE DOCE DE OCTUBRE Y DE PUENTE ALCOCER. [ted:362282-2024](https://ted.europa.eu/en/notice/-/detail/362282-2024)

Signals with no tender (false alarms): 2021-01-09 Administrador de Infraestructuras Ferroviarias; 2022-02-26 Administrador de Infraestructuras Ferroviarias; 2023-03-30 Administrador de Infraestructuras Ferroviarias.
Tenders with no signal (misses): [ted:827832-2026](https://ted.europa.eu/en/notice/-/detail/827832-2026) 2026-11-27; [ted:807702-2026](https://ted.europa.eu/en/notice/-/detail/807702-2026) 2026-11-20; [ted:791731-2026](https://ted.europa.eu/en/notice/-/detail/791731-2026) 2026-11-13.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

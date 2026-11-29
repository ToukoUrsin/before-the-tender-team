# PARTIAL: TED next-notice field, buyers in ESP

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.41 (95% interval 1.19 to 1.66) over a baseline of 20%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 1498 in the file, 881 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 29%: 252 of 881 (95% interval 26% to 32%) |
| Baseline 1: same organisations, random days away from the signal's own window | 20% (organisation level; after the signal: 29%; n=881) |
| Baseline 2: matched organisations without the signal | 8.4% (729 control organisations) |
| Same organisations, same length of time just before the signal | 25% |
| Lift over random days | 1.41 (95% interval 1.19 to 1.66) |
| Lift over matched organisations | 3.40 (95% interval 2.67 to 4.33) |
| Lead time (signal to tender) | median 1059.0 days; middle half 694.0 to 1413.8; 99% at least 30 days ahead (n=252) |
| Real tenders in scope | 21787; caught 454 (2.1%); missed 21333 |
| Of those in Viran's dataset | 69 in scope, 2 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 926 | 21% (192) | 1.5% (333 of 21787) | 1.29 |
| balanced | 90 | 881 | 29% (252) | 2.1% (454 of 21787) | 1.41 |
| wide | 270 | 659 | 43% (285) | 3.3% (717 of 21787) | 1.36 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 881 scoreable signals (need 30)
- PASS **hit rate**: 29%, 95% interval 26% to 32% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.41 (95% interval 1.19 to 1.66) over a baseline of 20%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.40 (95% interval 2.67 to 4.33) over a baseline of 8.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 1059.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-09-23: before 27% (168 of 620), after 32% (84 of 261)

## Leakage
- Signals with any linked tender: 403. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (0.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1498.

## Out of time
- cut 2022-09-23: before 27% (168 of 620), after 32% (84 of 261). Holds.

## Organisations
- 440 organisations in the signals, 440 found as buyers in the corpus (135 exact name, 0 by name inside name, 0 by key words, 305 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-04-23: Ajuntament de Pineda de Mar, Servicio de gestión de la Escuela Municipal de Música de Pineda de Mar | Estimated timing for further notices: 2025. | parsed window 2025-01-01..2025-12-31 (year) (202387-2021). [source](https://ted.europa.eu/en/notice/-/detail/202387-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-09-30.  
  **Happened** 2025-06-19, 1518 days later: Ajuntament Pineda de Mar, Servicio de gestión de la escuela municipal de música de Pineda de Mar. [ted:397275-2025](https://ted.europa.eu/en/notice/-/detail/397275-2025)
- **Saw** 2021-08-05: AYUNTAMIENTO DE BADALONA, Contrato de servicios de control de accesos y educación viaria en el entorno de los centros escolares del municipio de Badalona | Estimated timing for further notices: 2024 | parsed window 2024-01-01..2024-12-31 (year) (398559-2021). [source](https://ted.europa.eu/en/notice/-/detail/398559-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-09-29.  
  **Happened** 2024-06-28, 1058 days later: Ajuntament de Badalona, Suministro mediante arrendamiento sin opción de compra de elementos luminosos y decorativos para la campaña navideña, así como los servicios de transporte, instalación, mantenimiento y retirada. [ted:385115-2024](https://ted.europa.eu/en/notice/-/detail/385115-2024)
- **Saw** 2022-08-09: Transports de Barcelona, SA, Seguros patrimonio TMB | Estimated timing for further notices: 4 años | parsed window 2026-05-09..2026-11-09 (relative) (435909-2022). [source](https://ted.europa.eu/en/notice/-/detail/435909-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-11-07.  
  **Happened** 2026-06-22, 1413 days later: Transports de Barcelona, SA, Servicio de Seguros de daños materiales del patrimonio. [ted:427430-2026](https://ted.europa.eu/en/notice/-/detail/427430-2026)
- **Saw** 2023-02-01: DEPARTAMENTO DE ACCIÓN CLIMÁTICA, ALIMENTACIÓN Y AGENDA RURAL DE LA GENERALIDAD DE CATALUÑA, Suministro y distribución de frutas y hortalizas y de leche líquida UHT a centros educativos de la comunidad autónoma de Cataluña durante el curso 202 | Estimated timing for further notices: Septiembre 2023 | parsed window 2023-09-01..2023-09-30 (month) (67088-2023). [source](https://ted.europa.eu/en/notice/-/detail/67088-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-12-14.  
  **Happened** 2023-11-10, 282 days later: DEPARTAMENTO DE ACCIÓN CLIMÁTICA, ALIMENTACIÓN Y AGENDA RURAL DE LA GENERALIDAD DE CATALUÑA, Suministro y distribución de frutas y hortalizas y de leche líquida UHT a centros educativos de la comunidad autónoma de Cataluña, en el marco de los Programas Escolares de la Unión Europea.. [ted:681355-2023](https://ted.europa.eu/en/notice/-/detail/681355-2023)
- **Saw** 2023-12-29: INSTITUTO ANDALUZ DE LA MUJER, Servicio de limpieza Sedes de los Servicios Centrales del Instituto Andaluz de la Mujer y de los Centros Provinciales de la Mujer en Almería y Córdoba | Estimated timing for further notices: 2 años en caso de no prorrogarse 5 años en caso de agotar todas las prórrogas admisibles | parsed window 2025 (793658-2023). [source](https://ted.europa.eu/en/notice/-/detail/793658-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-03-28.  
  **Happened** 2025-11-19, 691 days later: INSTITUTO ANDALUZ DE LA MUJER, SERVICIO DE LIMPIEZA DE LAS SEDES DE LOS CENTROS PROVINCIALES DE CÁDIZ Y HUELVA DEL INSTITUTO ANDALUZ DE LA MUJER. [ted:765442-2025](https://ted.europa.eu/en/notice/-/detail/765442-2025)

Signals with no tender (false alarms): 2023-01-30 Renfe Fabricación y Mantenimiento Sociedad Mercantil Estatal S.A. - GERENCIA DE ÁREA DE APROVISIONAMIENTO, CONTRATACION Y LOGISTICA (58457-2023); 2021-04-02 Servicio Vasco de Empleo (Landbide) (166803-2021); 2022-01-12 Consell Comarcal de la Selva (15639-2022).
Tenders with no signal (misses): [ted:824608-2026](https://ted.europa.eu/en/notice/-/detail/824608-2026) 2026-11-27; [ted:824639-2026](https://ted.europa.eu/en/notice/-/detail/824639-2026) 2026-11-27; [ted:824701-2026](https://ted.europa.eu/en/notice/-/detail/824701-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

# DEAD: A donor signs a dated equipment donation agreement (matched pairs)

**Idea.** A published donation agreement with a public health service is followed by a cascade of equipment tenders.
**Rule.** If a donor signs an equipment donation agreement with a health service, expect that service's equipment competitions within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Fundación Amancio Ortega agreements (Spain, Portugal); Polish foundation donation contracts quoted in tenders

**Verdict: DEAD.** these organisations publish such a tender anyway: 100% of random days are followed by one inside the window, so the best possible lift is 1.00 and the measured one is 0.93

| | |
|---|---|
| Signals | 19 in the file, 14 can be scored (window closed, source link present, inside the corpus) **matched pairs only: no hit rate** |
| A matching tender followed | 93%: 13 of 14 (95% interval 69% to 99%) |
| Baseline 1: same organisations, random days away from the signal's own window | 100% (organisation level; after the signal: 93%; n=14) |
| Baseline 2: matched organisations without the signal | 90% (70 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 0.93 (95% interval 0.77 to 1.13) |
| Lift over matched organisations | 1.03 (95% interval 0.80 to 1.33) |
| Lead time (signal to tender) | median 66.0 days; middle half 16.0 to 112.0; 54% at least 30 days ahead (n=13) |
| Real tenders in scope | 2028; caught 772 (38%); missed 1256 |
| Of those in Viran's dataset | 11 in scope, 5 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 17 | 88% (15) | 23% (458 of 2028) | 1.04 |
| balanced | 730 | 14 | 93% (13) | 38% (772 of 2028) | 0.93 |
| wide | 1460 | 9 | 100% (9) | 61% (1247 of 2028) | n/a |

## Checks
- FAIL **complete signal list**: only signals already matched to a tender: no hit rate can be computed
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 14 scoreable signals (need 30)
- FAIL **hit rate**: 93%, 95% interval 69% to 99% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched
- FAIL **beats the same organisations on random days**: lift 0.93 (95% interval 0.77 to 1.13) over a baseline of 100%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.03 (95% interval 0.80 to 1.33) over a baseline of 90%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 66.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-06-12: before 90% (9 of 10), after 100% (4 of 4); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 19. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (7.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-06-12: before 90% (9 of 10), after 100% (4 of 4); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 18 organisations in the signals, 18 found as buyers in the corpus (18 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-11-08: ENTE PÚBLICO HOSPITAL UNIVERSITARIO DE FUENLABRADA, ES FAO proton | 2021-11-08 | object: Spain-Fuenlabrada: Project and design preparation, estimation of costs. [source](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2021-18259)  
  **Predicted** If a donor signs an equipment donation agreement with a health service, expect that service's equipment competitions within 730 days. Window closes 2023-11-08.  
  **Happened** 2021-11-24, 16 days later: ENTE PÚBLICO HOSPITAL UNIVERSITARIO DE FUENLABRADA, SUMINISTRO DEL MATERIAL NECESARIO (REACTIVOS, CONTROLES, CALIBRADORES, FUNGIBLES, ETC.)  Y CESIÓN DE EQUIPOS PARA PRUEBAS DE ORINAS CON SEDIMENTOS PARA EL LABORATORIO DE ANÁLISIS CLÍNICOS DEL HOSPITAL. [ted:599601-2021](https://ted.europa.eu/en/notice/-/detail/599601-2021)
- **Saw** 2021-11-08: SERVICIO ANDALUZ DE SALUD. SERVICIOS CENTRALES, ES FAO proton | 2021-11-08 | object: Contrato de Servicio (CONTR 2022 0000138163). [source](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2021-18259)  
  **Predicted** If a donor signs an equipment donation agreement with a health service, expect that service's equipment competitions within 730 days. Window closes 2023-11-08.  
  **Happened** 2022-02-28, 112 days later: SERVICIO ANDALUZ DE SALUD. SERVICIOS CENTRALES, Suministro (CCA. 6K997HW). [ted:105633-2022](https://ted.europa.eu/en/notice/-/detail/105633-2022)
- **Saw** 2021-11-08: Servicio Madrileno de Salud, Hospital Universitario La Paz, ES FAO proton | 2021-11-08 | object: P.A. 1/2023 Servicios de redacción proyecto, dirección facultativa y coordinación de seguridad y salud para la instalación de unidad de protonterapia en el Hospital Universitario La Paz. [source](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2021-18259)  
  **Predicted** If a donor signs an equipment donation agreement with a health service, expect that service's equipment competitions within 730 days. Window closes 2023-11-08.  
  **Happened** 2021-11-15, 7 days later: Servicio Madrileño de Salud, 2021000041 SUMINISTRO DE MICRO TAPONES VASCULARES PARA EL SERVICIO DE RADIOLOGIA VASCULAR DEL  HOSPITAL UNIVERSITARIO RAMÓN Y CAJAL. [ted:581749-2021](https://ted.europa.eu/en/notice/-/detail/581749-2021)
- **Saw** 2021-11-08: Dirección del Servicio Canario de Salud, ES FAO proton | 2021-11-08 | object: Servicio de redacción de proyecto básico y dirección facultativa, dirección de ejecución y coordinación de seguridad y salud para la construcción de un edificio que albergue un equipo de protonterapia en el Hospital Universitario de Gran Canaria Dr. Negrín. [source](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2021-18259)  
  **Predicted** If a donor signs an equipment donation agreement with a health service, expect that service's equipment competitions within 730 days. Window closes 2023-11-08.  
  **Happened** 2022-04-27, 170 days later: Dirección del Servicio Canario de Salud, Suministro de sistemas de estimulación coclear de preservación con electrodos rectos (adultos) y sistemas de estimulación coclear modiolar flexible y de preservación (pediátricos).. [ted:220442-2022](https://ted.europa.eu/en/notice/-/detail/220442-2022)
- **Saw** 2024-10-25: Instituto Português de Oncologia do Porto Francisco Gentil, E. P. E., PT FAO proton | 2024-10-25 | object: CPI 4647/25 Aquisição de Equipamento de Protonterapia para Duas Salas de Tratamento. [source](https://www.acss.min-saude.pt/2024/10/25/inovacao-ipo-do-porto-vai-ter-centro-nacional-de-protonterapia/)  
  **Predicted** If a donor signs an equipment donation agreement with a health service, expect that service's equipment competitions within 730 days. Window closes 2026-10-25.  
  **Happened** 2024-12-30, 66 days later: Instituto Português de Oncologia do Porto Francisco Gentil, E.P.E., CPI 3118/24 - Aquisição de Ressonância Magnética 1,5 Tesla. [ted:798455-2024](https://ted.europa.eu/en/notice/-/detail/798455-2024)

Signals with no tender (false alarms): 2021-11-08 SERGAS. SERVIZO GALEGO DE SAÚDE. Dirección General de Recursos Económicos – Subdirección General de Inversiones.
Tenders with no signal (misses): [ted:827157-2026](https://ted.europa.eu/en/notice/-/detail/827157-2026) 2026-11-27; [ted:823703-2026](https://ted.europa.eu/en/notice/-/detail/823703-2026) 2026-11-26; [ted:817835-2026](https://ted.europa.eu/en/notice/-/detail/817835-2026) 2026-11-25.

## Earlier claim
- {"where": "signals/proof/donor-funded-equipment.md", "n_signals": null, "hit_rate": null, "median_lead_days": null, "baseline": null, "verdict": "PARTIAL", "text": "22 dated pairs in Spain and Portugal (7 regions + Portugal); Poland: 4 exact-identifier pairs (tender quotes the donation contract number), lead 40 to 93 days, median 90; generic charity appeals almost never surface in tenders"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

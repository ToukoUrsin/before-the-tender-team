# PROVEN: Colombia: royalties project approved under a BPIN code, then a competitive SECOP II process tied to the same BPIN (dates scored 0 days later)

**Idea.** The royalties boards (OCAD) approve each project by a published agreement that names its BPIN code; SECOP II processes paid from the project are tied to the same BPIN in the open BPIN-per-process table.
**Rule.** If a royalties OCAD (regional or OCAD Paz) approves a project by agreement under a BPIN code, expect a competitive SECOP II process tied to that BPIN within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Colombia, General Royalties System (SGR): approval agreements of the six regional OCADs and OCAD Paz, and the DNP base of approved projects

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 997 in the file, 634 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 21%: 131 of 634 (95% interval 18% to 24%) |
| Baseline 1: same organisations, random days away from the signal's own window | 41% (organisation level; after the signal: 66%; n=144) |
| Baseline 2: matched organisations without the signal | 39% (42 control organisations) |
| Same organisations, same length of time just before the signal | 32% |
| Lift over random days | 1.62 (95% interval 1.29 to 2.03) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.68 (95% interval 1.33 to 2.13) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 9 of 193 codes ever seen in a notice |
| Lead time (signal to tender) | median 94.0 days; middle half 43.5 to 140.5; 79% at least 30 days ahead (n=131) |
| Real tenders in scope | 299; caught 191 (64%); missed 108 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 796 | 18% (142) | 46% (139 of 299) | 2.18 |
| balanced | 365 | 634 | 21% (131) | 64% (191 of 299) | 1.62 |
| wide | 730 | 373 | 18% (69) | 79% (236 of 299) | 1.12 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 634 scoreable signals (need 30)
- PASS **hit rate**: 21%, 95% interval 18% to 24% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 9 of 193 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.62 (95% interval 1.29 to 2.03) over a baseline of 41%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 997 of 997 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 2.6% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 94.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-12-23: before 20% (91 of 462), after 23% (40 of 172)

## Leakage
- Signals with any linked tender: 193. Tender on or before the signal (and none after): 5. Same procedure as the signal: 0. Share not ahead: 2.6%.
- Hits inside 7 days: 4 (3.1%). Signals dated by an archive copy or an estimate: 997. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 193; already in a notice on or before the signal date: 9; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2024-12-23: before 20% (91 of 462), after 23% (40 of 172). Holds.

## Organisations
- 437 organisations in the signals, 91 found as buyers in the corpus (20 exact name, 24 by name inside name, 47 by key words, 0 by national id); 346 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-12-09: Departamento del Valle del Cauca, Mejoramiento de vías terciarias para el desarrollo social y económico del campo Grupo 1 departamento del Valle del Cauca (Valle del Cauca, Transporte) (CO-SGR-2021000030072). [source](https://2025.sgr.gov.co/LinkClick.aspx?fileticket=Or1nRQY3N08%3d&tabid=527#bpin=2021000030072)  
  **Predicted** If a royalties OCAD (regional or OCAD Paz) approves a project by agreement under a BPIN code, expect a competitive SECOP II process tied to that BPIN within 365 days. Window closes 2023-12-09.  
  **Happened** 2023-03-13, 94 days later: SECRETARIA DE INFRAESTRUCTURA - GOBERNACION DEL VALLE, GRUPO 1 VIAS PARA EL CAMPO - VIAS TERCIARIAS. [secop2:CO1.REQ.4244185](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.4162480)
- **Saw** 2023-10-02: DEPARTAMENTO DEL MAGDALENA, Implementación Del Programa De Alimentación Escolar PAE PARA EL CAMBIO En El Departamento Del Magdalena (Magdalena, Educación) (CO-SGR-2022000020037). [source](https://2025.sgr.gov.co/LinkClick.aspx?fileticket=82V7Nyo9bNM%3d&tabid=522#bpin=2022000020037)  
  **Predicted** If a royalties OCAD (regional or OCAD Paz) approves a project by agreement under a BPIN code, expect a competitive SECOP II process tied to that BPIN within 365 days. Window closes 2024-10-01.  
  **Happened** 2024-02-19, 140 days later: GOBERNACION DEL MAGDALENA, SA-SI-001-2024. [secop2:CO1.REQ.5760330](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.5691106)
- **Saw** 2024-07-23: MUNICIPIO DE SAN DIEGO - CESAR, Optimización del sistema de acueducto y construcción del sistema de alcantarillado sanitario para el corregimiento Los Brasiles en el municipio de San Diego departamento del Cesar (Cesar, Vivienda, Ci (CO-SGR-20211301011707). [source](https://colaboracion.dnp.gov.co/CDT/Sistema%20General%20de%20las%20Regalas%20SGR/Convocatorias/base-proyectos-aprobados-sesion-ocad-paz-12-08-2026.xlsx#bpin=20211301011707)  
  **Predicted** If a royalties OCAD (regional or OCAD Paz) approves a project by agreement under a BPIN code, expect a competitive SECOP II process tied to that BPIN within 365 days. Window closes 2025-07-23.  
  **Happened** 2024-09-03, 42 days later: EMPRESA DE SERVICIOS PUBLICOS DE SAN DIEGO EMPOSANDIEGO ESP, OPTIMIZACIÓN DEL SISTEMA DE ACUEDUCTO Y CONSTRUCCIÓN DEL SISTEMA DE ALCANTARILLADO SANITARIO PARA EL CORREGIMIENTO LOS BRASILES EN EL MUNICIPIO DE SAN DIEGO DEPARTAMENTO DEL CESAR. [secop2:CO1.REQ.6776146](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.6657663)
- **Saw** 2025-07-14: Departamento del Cauca, Implementación del Programa de Alimentación Escolar - PAE Durante el Calendario Escolar 2025 en los 41 Municipios no Certificados en Educación del Departamento del Cauca (Cauca, Educación) (CO-SGR-2025000030006). [source](https://colaboracion.dnp.gov.co/CDT/Sistema%20General%20de%20las%20Regalas%20SGR/OCAD-Regional/Pacifico/base-proyectos-aprobados-ocad-regional-pacifico-2026-10-08.xlsx#bpin=2025000030006)  
  **Predicted** If a royalties OCAD (regional or OCAD Paz) approves a project by agreement under a BPIN code, expect a competitive SECOP II process tied to that BPIN within 365 days. Window closes 2026-07-14.  
  **Happened** 2025-07-31, 17 days later: GOBERNACIÓN DEL CAUCA, EL CONTRATISTA SE COMPROMETE CON EL DEPARTAMENTO DEL CAUCA - SECRETARÍA DE EDUCACIÓN Y CULTURA A PRESTAR EL SERVICIO DE ALIMENTACIÓN ESCOLAR; PARA LOS NIÑOS; NIÑAS; ADOLESCENTES Y JÓVENES REGISTRADOS;. [secop2:CO1.REQ.8630112](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.8534665)
- **Saw** 2025-10-24: REGIÓN ADMINISTRATIVA Y DE PLANIFICACIÓN PARA LA AMAZONÍA – RAP Amazonía, Construcción De Unidades Sanitarias Con Sistema de Tratamiento De Aguas Residuales Para El Área Rural Dispersa Del Municipio De San Miguel Departamento Del Putumayo (Putumayo, Vivienda, Ciudad y Terri (CO-SGR-20251301010104). [source](https://colaboracion.dnp.gov.co/CDT/Sistema%20General%20de%20las%20Regalas%20SGR/Convocatorias/base-proyectos-aprobados-sesion-ocad-paz-12-08-2026.xlsx#bpin=20251301010104)  
  **Predicted** If a royalties OCAD (regional or OCAD Paz) approves a project by agreement under a BPIN code, expect a competitive SECOP II process tied to that BPIN within 365 days. Window closes 2026-10-24.  
  **Happened** 2026-04-12, 170 days later: MUNICIPIO DE SAN MIGUEL PUTUMAYO, INTERVENTORIA TECNICA; ADMINSITRATIVA; LEGAL; FINANCIERA; AMBIENTAL Y SOCIAL PARA EL PROYECTO: CONSTRUCCIÓN DE UNIDADES SANITARIAS CON SISTEMA DE TRATAMIENTO DE AGUAS RESIDUALES PARA EL ÁREA RURAL DIS. [secop2:CO1.REQ.10342713](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10199911)

Signals with no tender (false alarms): 2022-07-01 DEPARTAMENTO DEL GUAINÍA (CO-SGR-2022000070002); 2023-09-15 MUNICIPIO DE ALBANIA - LA GUAJIRA - LA GUAJIRA (CO-SGR-20211301012026); 2024-12-23 FONDO MIXTO PARA LA PROMOCIÓN DEL DEPORTE Y LA GESTIÓN SOCIAL (CO-SGR-20211301012325).
Tenders with no signal (misses): [secop2:CO1.REQ.11421172](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11275923) 2026-11-24; [secop2:CO1.REQ.11350314](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11206859) 2026-11-10; [secop2:CO1.REQ.11091903](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10947395) 2026-09-23.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-06-16 to 2026-11-25; plus lab/corpus_extra/w4ca-co-bpin-sgr-late0.jsonl (551 tenders). Thresholds: lab/bench.py, top of file.

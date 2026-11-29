# PROVEN: Colombia: royalties project approved under a BPIN code, then a competitive SECOP II process tied to the same BPIN

**Idea.** The royalties boards (OCAD) approve each project by a published agreement that names its BPIN code; SECOP II processes paid from the project are tied to the same BPIN in the open BPIN-per-process table.
**Rule.** If a royalties OCAD (regional or OCAD Paz) approves a project by agreement under a BPIN code, expect a competitive SECOP II process tied to that BPIN within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Colombia, General Royalties System (SGR): approval agreements of the six regional OCADs and OCAD Paz, and the DNP base of approved projects

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 997 in the file, 633 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 20%: 128 of 633 (95% interval 17% to 24%) |
| Baseline 1: same organisations, random days away from the signal's own window | 38% (organisation level; after the signal: 66%; n=144) |
| Baseline 2: matched organisations without the signal | 39% (42 control organisations) |
| Same organisations, same length of time just before the signal | 33% |
| Lift over random days | 1.72 (95% interval 1.36 to 2.18) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.70 (95% interval 1.34 to 2.15) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 13 of 193 codes ever seen in a notice |
| Lead time (signal to tender) | median 87.0 days; middle half 38.0 to 135.5; 78% at least 30 days ahead (n=128) |
| Real tenders in scope | 299; caught 188 (63%); missed 111 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 795 | 18% (141) | 47% (142 of 299) | 2.36 |
| balanced | 365 | 633 | 20% (128) | 63% (188 of 299) | 1.72 |
| wide | 730 | 369 | 19% (69) | 78% (233 of 299) | 1.24 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 633 scoreable signals (need 30)
- PASS **hit rate**: 20%, 95% interval 17% to 24% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 13 of 193 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.72 (95% interval 1.36 to 2.18) over a baseline of 38%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 997 of 997 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 3.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 87.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-12-30: before 19% (90 of 462), after 22% (38 of 171)

## Leakage
- Signals with any linked tender: 193. Tender on or before the signal (and none after): 6. Same procedure as the signal: 0. Share not ahead: 3.1%.
- Hits inside 7 days: 5 (3.9%). Signals dated by an archive copy or an estimate: 997. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 193; already in a notice on or before the signal date: 13; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2024-12-30: before 19% (90 of 462), after 22% (38 of 171). Holds.

## Organisations
- 437 organisations in the signals, 91 found as buyers in the corpus (20 exact name, 24 by name inside name, 47 by key words, 0 by national id); 346 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-10-17: DEPARTAMENTO DE SUCRE, Implementación De Las Rutas De Emprendimiento Y Empleabilidad En El Marco De La Estrategia Sucre Escucha En El Departamento De Sucre (Sucre, Inclusión Social y Reconciliación) (CO-SGR-2022000020011). [source](https://2025.sgr.gov.co/LinkClick.aspx?fileticket=m2uzsdhtwMQ%3d&tabid=522#bpin=2022000020011)  
  **Predicted** If a royalties OCAD (regional or OCAD Paz) approves a project by agreement under a BPIN code, expect a competitive SECOP II process tied to that BPIN within 365 days. Window closes 2023-10-17.  
  **Happened** 2022-11-24, 38 days later: GOBERNACION DE SUCRE, IMPLEMENTACIÓN DE LAS RUTAS DE EMPRENDIMIENTO Y EMPLEABILIDAD EN EL MARCO DE LA ESTRATEGIA SUCRE ESCUCHA EN EL DEPARTAMENTO DE SUCRE. [secop2:CO1.REQ.3655522](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.3569006)
- **Saw** 2023-01-13: DEPARTAMENTO DE BOYACÁ, Suministro de complemento alimentario a estudiantes de las instituciones educativas oficiales para garantizar el programa de alimentación escolar PAE durante el año 2023 Departamento de Boyacá (Boyacá (CO-SGR-2022000050026). [source](https://colaboracion.dnp.gov.co/CDT/Sistema%20General%20de%20las%20Regalas%20SGR/OCAD-Regional/centro%20oriente/proyectos-aprobados-ocad-regional-centro-oriente-2026-09-23.xlsx#bpin=2022000050026)  
  **Predicted** If a royalties OCAD (regional or OCAD Paz) approves a project by agreement under a BPIN code, expect a competitive SECOP II process tied to that BPIN within 365 days. Window closes 2024-01-13.  
  **Happened** 2023-01-24, 11 days later: MUNICIPIO DE SANTA ROSA DE VITERBO, ALIMENTACIÓN ESCOLAR 2023. [secop2:CO1.REQ.3925625](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.3835028)
- **Saw** 2023-11-21: DEPARTAMENTO DE BOYACÁ, Fortalecimiento del sector agrícola como estrategia de competitividad y productividad en el departamento de Boyacá. (Boyacá, Agricultura y Desarrollo Rural) (CO-SGR-2023000050016). [source](https://colaboracion.dnp.gov.co/CDT/Sistema%20General%20de%20las%20Regalas%20SGR/OCAD-Regional/centro%20oriente/proyectos-aprobados-ocad-regional-centro-oriente-2026-09-23.xlsx#bpin=2023000050016)  
  **Predicted** If a royalties OCAD (regional or OCAD Paz) approves a project by agreement under a BPIN code, expect a competitive SECOP II process tied to that BPIN within 365 days. Window closes 2024-11-20.  
  **Happened** 2024-02-16, 87 days later: GOBERNACIÓN DE BOYACÁ, PRESTACIÓN DE SERVICIOS PARA LA OPERACIÓN INTEGRAL DEL PROYECTO FORTALECIMIENTO DEL SECTOR AGRÍCOLA COMO ESTRATEGIA DE COMPETITIVIDAD Y PRODUCTIVIDAD EN EL DEPARTAMENTO DE BOYACÁ. BPIN 2023000050016. [secop2:CO1.REQ.5786938](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.5678522)
- **Saw** 2024-12-30: DEPARTAMENTO DEL ARAUCA, Mejoramiento de la vía Ruta del Cacao que conduce del Municipio de Arauquita a El Troncal Las Bancas Barranquillita con impacto regional en el departamento de Arauca (Arauca, Transporte) (CO-SGR-20241301010010). [source](https://colaboracion.dnp.gov.co/CDT/Sistema%20General%20de%20las%20Regalas%20SGR/OCAD/Acuerdo_Sesion_76_OCAD_Paz.pdf#bpin=20241301010010)  
  **Predicted** If a royalties OCAD (regional or OCAD Paz) approves a project by agreement under a BPIN code, expect a competitive SECOP II process tied to that BPIN within 365 days. Window closes 2025-12-30.  
  **Happened** 2025-05-13, 134 days later: DEPARTAMENTO DEL ARAUCA, LO-08-RE-001-2025. [secop2:CO1.REQ.8257634](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.8132495)
- **Saw** 2025-10-31: REGIÓN ADMINISTRATIVA Y DE PLANIFICACIÓN PARA LA AMAZONÍA – RAP Amazonía, Construcción De Unidades Sanitarias Con Sistema de Tratamiento De Aguas Residuales Para El Área Rural Dispersa Del Municipio De San Miguel Departamento Del Putumayo (Putumayo, Vivienda, Ciudad y Terri (CO-SGR-20251301010104). [source](https://colaboracion.dnp.gov.co/CDT/Sistema%20General%20de%20las%20Regalas%20SGR/Convocatorias/base-proyectos-aprobados-sesion-ocad-paz-12-08-2026.xlsx#bpin=20251301010104)  
  **Predicted** If a royalties OCAD (regional or OCAD Paz) approves a project by agreement under a BPIN code, expect a competitive SECOP II process tied to that BPIN within 365 days. Window closes 2026-10-31.  
  **Happened** 2026-04-12, 163 days later: MUNICIPIO DE SAN MIGUEL PUTUMAYO, INTERVENTORIA TECNICA; ADMINSITRATIVA; LEGAL; FINANCIERA; AMBIENTAL Y SOCIAL PARA EL PROYECTO: CONSTRUCCIÓN DE UNIDADES SANITARIAS CON SISTEMA DE TRATAMIENTO DE AGUAS RESIDUALES PARA EL ÁREA RURAL DIS. [secop2:CO1.REQ.10342713](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10199911)

Signals with no tender (false alarms): 2022-07-08 DEPARTAMENTO DEL GUAINÍA (CO-SGR-2022000070002); 2023-09-22 MUNICIPIO DE ALBANIA - LA GUAJIRA - LA GUAJIRA (CO-SGR-20211301012026); 2024-12-30 MUNICIPIO DE NOVITA - CHOCÓ (CO-SGR-20211301012459).
Tenders with no signal (misses): [secop2:CO1.REQ.11421172](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11275923) 2026-11-24; [secop2:CO1.REQ.11350314](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11206859) 2026-11-10; [secop2:CO1.REQ.11091903](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10947395) 2026-09-23.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-06-16 to 2026-11-25; plus lab/corpus_extra/w4ca-co-bpin-sgr.jsonl (551 tenders). Thresholds: lab/bench.py, top of file.

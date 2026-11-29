# PARTIAL: Colombia: royalties project approved under a BPIN code, then a competitive SECOP II process tied to the same BPIN (six regional OCADs only)

**Idea.** The royalties boards (OCAD) approve each project by a published agreement that names its BPIN code; SECOP II processes paid from the project are tied to the same BPIN in the open BPIN-per-process table.
**Rule.** If a royalties OCAD (regional or OCAD Paz) approves a project by agreement under a BPIN code, expect a competitive SECOP II process tied to that BPIN within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Colombia, General Royalties System (SGR): approval agreements of the six regional OCADs and OCAD Paz, and the DNP base of approved projects

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (13 of 99 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.34 (95% interval 1.02 to 1.78) over a baseline of 58%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 233 in the file, 152 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 41%: 63 of 152 (95% interval 34% to 49%) |
| Baseline 1: same organisations, random days away from the signal's own window | 58% (organisation level; after the signal: 78%; n=50) |
| Baseline 2: matched organisations without the signal | 56% (43 control organisations) |
| Same organisations, same length of time just before the signal | 46% |
| Lift over random days | 1.34 (95% interval 1.02 to 1.78) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.39 (95% interval 1.04 to 1.84) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 13 of 99 codes ever seen in a notice |
| Lead time (signal to tender) | median 59.0 days; middle half 16.5 to 105.0; 67% at least 30 days ahead (n=63) |
| Real tenders in scope | 218; caught 86 (39%); missed 132 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 172 | 38% (65) | 27% (58 of 218) | 1.63 |
| balanced | 365 | 152 | 41% (63) | 39% (86 of 218) | 1.34 |
| wide | 730 | 105 | 44% (46) | 60% (130 of 218) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 152 scoreable signals (need 30)
- PASS **hit rate**: 41%, 95% interval 34% to 49% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 13 of 99 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.34 (95% interval 1.02 to 1.78) over a baseline of 58%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 233 of 233 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 6.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 59.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-12-06: before 41% (43 of 106), after 43% (20 of 46)

## Leakage
- Signals with any linked tender: 99. Tender on or before the signal (and none after): 6. Same procedure as the signal: 0. Share not ahead: 6.1%.
- Hits inside 7 days: 5 (7.9%). Signals dated by an archive copy or an estimate: 233. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 99; already in a notice on or before the signal date: 13; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2024-12-06: before 41% (43 of 106), after 43% (20 of 46). Holds.

## Organisations
- 99 organisations in the signals, 30 found as buyers in the corpus (10 exact name, 3 by name inside name, 17 by key words, 0 by national id); 69 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-05-09: Departamento del Cauca, Implementación DEL PROGRAMA DE ALIMENTACIÓN ESCOLAR-PAE EN 35 MUNICIPIOS NO CERTIFICADOS EN EDUCACIÓN DEL DEPARTAMENTO DEL Cauca (Cauca, Educación) (CO-SGR-2022000030023). [source](https://colaboracion.dnp.gov.co/CDT/Sistema%20General%20de%20las%20Regalas%20SGR/OCAD-Regional/Pacifico/base-proyectos-aprobados-ocad-regional-pacifico-2026-10-08.xlsx#bpin=2022000030023)  
  **Predicted** If a royalties OCAD (regional or OCAD Paz) approves a project by agreement under a BPIN code, expect a competitive SECOP II process tied to that BPIN within 365 days. Window closes 2024-05-08.  
  **Happened** 2023-05-18, 9 days later: GOBERNACIÓN DEL CAUCA, EL CONTRATISTA SE COMPROMETE CON EL DEPARTAMENTO DEL CAUCA - SECRETARÍA DE EDUCACIÓN Y CULTURA A PRESTAR EL SERVICIO DE ALIMENTACIÓN ESCOLAR; PARA LOS NIÑOS; NIÑAS; ADOLESCENTES Y JÓVENES REGISTRADOS;. [secop2:CO1.REQ.4483725](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.4446644)
- **Saw** 2024-01-03: DEPARTAMENTO DEL TOLIMA, Construcción del puente vehicular sobre el rio Venadillo ubicado en el corredor vial Palobayo Ambalema en el departamento del Tolima. (Tolima, Transporte) (CO-SGR-2023000060019). [source](https://colaboracion.dnp.gov.co/CDT/Sistema%20General%20de%20las%20Regalas%20SGR/OCAD-Regional/centro%20sur/proyectos-aprobados-ocad-regional-centro-sur-26-10-14.xlsx#bpin=2023000060019)  
  **Predicted** If a royalties OCAD (regional or OCAD Paz) approves a project by agreement under a BPIN code, expect a competitive SECOP II process tied to that BPIN within 365 days. Window closes 2025-01-02.  
  **Happened** 2024-01-19, 16 days later: GOBIERNO DEPARTAMENTAL, CONSTRUCCIÓN DEL PUENTE VEHICULAR SOBRE EL RIO VENADILLO UBICADO. [secop2:CO1.REQ.5577150](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.5470354)
- **Saw** 2024-01-04: MUNICIPIO DE PEREIRA, RISARALDA, Construcción del escenario deportivo Coliseo Multipropósitos en la ciudad de Pereira. (Risaralda, Deporte y Recreación) (CO-SGR-2021660010056). [source](https://colaboracion.dnp.gov.co/CDT/Sistema%20General%20de%20las%20Regalas%20SGR/OCAD-Regional/EjeCafetero/proyectos-aprobados-ocad-regional-eje-cafetero-26-09-23.xlsx#bpin=2021660010056)  
  **Predicted** If a royalties OCAD (regional or OCAD Paz) approves a project by agreement under a BPIN code, expect a competitive SECOP II process tied to that BPIN within 365 days. Window closes 2025-01-03.  
  **Happened** 2024-04-12, 99 days later: MUNICIPIO DE PEREIRA- OFICIAL, CONSTRUCCION DEL ESCENARIO DEPORTIVO COLISEO MULTIPROPOSITO EN LA CIUDAD DE PEREIRA. [secop2:CO1.REQ.6084257](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.5974672)
- **Saw** 2025-04-29: Departamento del Valle del Cauca, Implementación del Programa de Alimentación Escolar (PAE) de los establecimientos educativos oficiales para Municipios no certificados del Valle del Cauca. (Valle del Cauca, Educación) (CO-SGR-2024000030034). [source](https://colaboracion.dnp.gov.co/CDT/Sistema%20General%20de%20las%20Regalas%20SGR/OCAD-Regional/Pacifico/base-proyectos-aprobados-ocad-regional-pacifico-2026-10-08.xlsx#bpin=2024000030034)  
  **Predicted** If a royalties OCAD (regional or OCAD Paz) approves a project by agreement under a BPIN code, expect a competitive SECOP II process tied to that BPIN within 365 days. Window closes 2026-04-29.  
  **Happened** 2025-06-27, 59 days later: GOBERNACION DEL VALLE DEL CAUCA - SECRETARIA DE EDUCACION, REALIZAR LA INTERVENTORÍA TÉCNICA; ADMINISTRATIVA; FINANCIERA; CONTABLE; JURÍDICA; AMBIENTAL Y SOCIAL. [secop2:CO1.REQ.8477232](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.8352814)
- **Saw** 2025-06-05: DEPARTAMENTO DE BOYACÁ, Dotación de mobiliario escolar material didáctico e implementos para menaje en algunas instituciones educativas oficiales en municipios no certificados del departamento de Boyacá (Boyacá, Educación) (CO-SGR-2024000050006). [source](https://colaboracion.dnp.gov.co/CDT/Sistema%20General%20de%20las%20Regalas%20SGR/OCAD-Regional/centro%20oriente/proyectos-aprobados-ocad-regional-centro-oriente-2026-09-23.xlsx#bpin=2024000050006)  
  **Predicted** If a royalties OCAD (regional or OCAD Paz) approves a project by agreement under a BPIN code, expect a competitive SECOP II process tied to that BPIN within 365 days. Window closes 2026-06-05.  
  **Happened** 2025-10-31, 148 days later: GOBERNACIÓN DE BOYACÁ, CONTRATO DE COMPRAVENTA. [secop2:CO1.REQ.9184848](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.9045291)

Signals with no tender (false alarms): 2022-07-08 DEPARTAMENTO DEL GUAINÍA (CO-SGR-2022000070002); 2023-08-01 FUNDACIÓN UNIVERSIDAD DEL VALLE (CO-SGR-2023000030011); 2024-08-06 DEPARTAMENTO DEL GUAVIARE (CO-SGR-2024000070004).
Tenders with no signal (misses): [secop2:CO1.REQ.11421172](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11275923) 2026-11-24; [secop2:CO1.REQ.11367884](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11222821) 2026-11-12; [secop2:CO1.REQ.11311330](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11165665) 2026-11-03.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-06-16 to 2026-11-25; plus lab/corpus_extra/w4ca-co-bpin-sgr-regional.jsonl (551 tenders). Thresholds: lab/bench.py, top of file.

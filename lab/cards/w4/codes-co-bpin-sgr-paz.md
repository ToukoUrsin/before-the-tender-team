# PROVEN: Colombia: royalties project approved under a BPIN code, then a competitive SECOP II process tied to the same BPIN (OCAD Paz only)

**Idea.** The royalties boards (OCAD) approve each project by a published agreement that names its BPIN code; SECOP II processes paid from the project are tied to the same BPIN in the open BPIN-per-process table.
**Rule.** If a royalties OCAD (regional or OCAD Paz) approves a project by agreement under a BPIN code, expect a competitive SECOP II process tied to that BPIN within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Colombia, General Royalties System (SGR): approval agreements of the six regional OCADs and OCAD Paz, and the DNP base of approved projects

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 764 in the file, 481 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 14%: 65 of 481 (95% interval 11% to 17%) |
| Baseline 1: same organisations, random days away from the signal's own window | 28% (organisation level; after the signal: 60%; n=94) |
| Baseline 2: matched organisations without the signal | 33% (41 control organisations) |
| Same organisations, same length of time just before the signal | 28% |
| Lift over random days | 2.09 (95% interval 1.46 to 3.00) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.79 (95% interval 1.29 to 2.50) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 94 codes ever seen in a notice |
| Lead time (signal to tender) | median 116.0 days; middle half 72.0 to 154.0; 89% at least 30 days ahead (n=65) |
| Real tenders in scope | 154; caught 95 (62%); missed 59 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 623 | 12% (76) | 49% (76 of 154) | 3.15 |
| balanced | 365 | 481 | 14% (65) | 62% (95 of 154) | 2.09 |
| wide | 730 | 264 | 8.7% (23) | 62% (96 of 154) | 0.73 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 481 scoreable signals (need 30)
- PASS **hit rate**: 14%, 95% interval 11% to 17% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 94 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.09 (95% interval 1.46 to 3.00) over a baseline of 28%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 764 of 764 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 116.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-12-30: before 13% (47 of 353), after 14% (18 of 128)

## Leakage
- Signals with any linked tender: 94. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 764. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 94; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2024-12-30: before 13% (47 of 353), after 14% (18 of 128). Holds.

## Organisations
- 354 organisations in the signals, 66 found as buyers in the corpus (11 exact name, 21 by name inside name, 34 by key words, 0 by national id); 288 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-09-22: MUNICIPIO DE SINCELEJO - SUCRE, Construcción de pavimento rígido en la carrera 6J entre calle 33A y 38 en el municipio de Sincelejo (Sucre, Transporte) (CO-SGR-2022700010122). [source](https://colaboracion.dnp.gov.co/CDT/Sistema%20General%20de%20las%20Regalas%20SGR/Convocatorias/base-proyectos-aprobados-sesion-ocad-paz-12-08-2026.xlsx#bpin=2022700010122)  
  **Predicted** If a royalties OCAD (regional or OCAD Paz) approves a project by agreement under a BPIN code, expect a competitive SECOP II process tied to that BPIN within 365 days. Window closes 2024-09-21.  
  **Happened** 2024-02-23, 154 days later: MUNICIPIO DE SINCELEJO, PAVIMENTO URBANO. [secop2:CO1.REQ.5828671](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.5724544)
- **Saw** 2024-12-30: MUNICIPIO DE BELEN DE LOS ANDAQUIES - CAQUETÁ, Fortalecimiento de la ganadería doble propósitopara mejorar la competitividad de la cadena de producción y la sostenibilidad ambiental para 300 productores de los municipios de Albania y Belen de los  (CO-SGR-20211301010336). [source](https://colaboracion.dnp.gov.co/CDT/Sistema%20General%20de%20las%20Regalas%20SGR/OCAD/Acuerdo_Sesion_76_OCAD_Paz.pdf#bpin=20211301010336)  
  **Predicted** If a royalties OCAD (regional or OCAD Paz) approves a project by agreement under a BPIN code, expect a competitive SECOP II process tied to that BPIN within 365 days. Window closes 2025-12-30.  
  **Happened** 2025-03-12, 72 days later: MUNICIPIO DE BELEN DE LOS ANDAQUIES, FORTALECIMIENTO DE LA GANADERÍA DOBLE PROPÓSITO PARA MEJORAR LA COMPETITIVIDAD DE LA CADENA DE PRODUCCIÓN Y LA SOSTENIBILIDAD AMBIENTAL PARA 300 PRODUCTORES DE LOS MUNICIPIOS DE ALBANIA Y BELÉN DE LOS. [secop2:CO1.REQ.7925603](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.7826604)
- **Saw** 2024-12-30: EMPRESA DE SERVICIOS PUBLICOS DE SAN DIEGO E.S.P., Optimización del sistema de acueducto para el corregimiento Media Luna en el municipio de San Diego Departamento del Cesar (Cesar, Vivienda, Ciudad y Territorio) (CO-SGR-20211301012101). [source](https://colaboracion.dnp.gov.co/CDT/Sistema%20General%20de%20las%20Regalas%20SGR/OCAD/Acuerdo_Sesion_76_OCAD_Paz.pdf#bpin=20211301012101)  
  **Predicted** If a royalties OCAD (regional or OCAD Paz) approves a project by agreement under a BPIN code, expect a competitive SECOP II process tied to that BPIN within 365 days. Window closes 2025-12-30.  
  **Happened** 2025-01-28, 29 days later: EMPRESA DE SERVICIOS PUBLICOS DE SAN DIEGO EMPOSANDIEGO ESP, CONTRATO DE OBRA. [secop2:CO1.REQ.7593709](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.7472554)
- **Saw** 2025-10-31: MUNICIPIO DE MOCOA - PUTUMAYO, Mejoramiento De La Vía Terciaria Que Conduce Desde La Vía Mocoa-Pasto Hacia La Vereda La Florida En El Municipio De Mocoa Putumayo (Putumayo, Transporte) (CO-SGR-20241301010101). [source](https://colaboracion.dnp.gov.co/CDT/Sistema%20General%20de%20las%20Regalas%20SGR/Convocatorias/base-proyectos-aprobados-sesion-ocad-paz-12-08-2026.xlsx#bpin=20241301010101)  
  **Predicted** If a royalties OCAD (regional or OCAD Paz) approves a project by agreement under a BPIN code, expect a competitive SECOP II process tied to that BPIN within 365 days. Window closes 2026-10-31.  
  **Happened** 2026-02-24, 116 days later: ALCALDIA DE MOCOA, LP-001 DE 2026. [secop2:CO1.REQ.10206475](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10065494)
- **Saw** 2025-10-31: REGIÓN ADMINISTRATIVA Y DE PLANIFICACIÓN PARA LA AMAZONÍA – RAP Amazonía, Construcción De Unidades Sanitarias Con Sistema de Tratamiento De Aguas Residuales Para El Área Rural Dispersa Del Municipio De San Miguel Departamento Del Putumayo (Putumayo, Vivienda, Ciudad y Terri (CO-SGR-20251301010104). [source](https://colaboracion.dnp.gov.co/CDT/Sistema%20General%20de%20las%20Regalas%20SGR/Convocatorias/base-proyectos-aprobados-sesion-ocad-paz-12-08-2026.xlsx#bpin=20251301010104)  
  **Predicted** If a royalties OCAD (regional or OCAD Paz) approves a project by agreement under a BPIN code, expect a competitive SECOP II process tied to that BPIN within 365 days. Window closes 2026-10-31.  
  **Happened** 2026-04-12, 163 days later: MUNICIPIO DE SAN MIGUEL PUTUMAYO, INTERVENTORIA TECNICA; ADMINSITRATIVA; LEGAL; FINANCIERA; AMBIENTAL Y SOCIAL PARA EL PROYECTO: CONSTRUCCIÓN DE UNIDADES SANITARIAS CON SISTEMA DE TRATAMIENTO DE AGUAS RESIDUALES PARA EL ÁREA RURAL DIS. [secop2:CO1.REQ.10342713](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10199911)

Signals with no tender (false alarms): 2022-08-03 MUNICIPIO DE MAPIRIPAN - META (CO-SGR-20191301010052); 2023-09-22 MUNICIPIO DE ALBANIA - LA GUAJIRA (CO-SGR-2022440350046); 2024-12-30 MUNICIPIO DE CAJIBIO - CAUCA (CO-SGR-20231301010157).
Tenders with no signal (misses): [secop2:CO1.REQ.11428184](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11280908) 2026-11-25; [secop2:CO1.REQ.11350314](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11206859) 2026-11-10; [secop2:CO1.REQ.10716474](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10572556) 2026-07-24.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-06-16 to 2026-11-25; plus lab/corpus_extra/w4ca-co-bpin-sgr-paz.jsonl (551 tenders). Thresholds: lab/bench.py, top of file.

# PROVEN: Colombia: royalties project approved under a BPIN code, then a competitive SECOP II process tied to the same BPIN (dates scored 30 days later) (OCAD Paz only)

**Idea.** The royalties boards (OCAD) approve each project by a published agreement that names its BPIN code; SECOP II processes paid from the project are tied to the same BPIN in the open BPIN-per-process table.
**Rule.** If a royalties OCAD (regional or OCAD Paz) approves a project by agreement under a BPIN code, expect a competitive SECOP II process tied to that BPIN within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Colombia, General Royalties System (SGR): approval agreements of the six regional OCADs and OCAD Paz, and the DNP base of approved projects

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 764 in the file, 481 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 13%: 64 of 481 (95% interval 11% to 17%) |
| Baseline 1: same organisations, random days away from the signal's own window | 28% (organisation level; after the signal: 71%; n=94) |
| Baseline 2: matched organisations without the signal | 36% (41 control organisations) |
| Same organisations, same length of time just before the signal | 29% |
| Lift over random days | 2.54 (95% interval 1.80 to 3.60) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.96 (95% interval 1.46 to 2.63) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 7 of 94 codes ever seen in a notice |
| Lead time (signal to tender) | median 93.5 days; middle half 52.2 to 131.5; 84% at least 30 days ahead (n=64) |
| Real tenders in scope | 154; caught 91 (59%); missed 63 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 623 | 12% (77) | 52% (80 of 154) | 3.30 |
| balanced | 365 | 481 | 13% (64) | 59% (91 of 154) | 2.54 |
| wide | 730 | 264 | 8.3% (22) | 60% (92 of 154) | 1.09 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 481 scoreable signals (need 30)
- PASS **hit rate**: 13%, 95% interval 11% to 17% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 7 of 94 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.54 (95% interval 1.80 to 3.60) over a baseline of 28%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 764 of 764 dates are estimates; scored 30 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 1.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 93.5 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-22: before 13% (46 of 353), after 14% (18 of 128)

## Leakage
- Signals with any linked tender: 94. Tender on or before the signal (and none after): 1. Same procedure as the signal: 0. Share not ahead: 1.1%.
- Hits inside 7 days: 2 (3.1%). Signals dated by an archive copy or an estimate: 764. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 94; already in a notice on or before the signal date: 7; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-01-22: before 13% (46 of 353), after 14% (18 of 128). Holds.

## Organisations
- 354 organisations in the signals, 66 found as buyers in the corpus (11 exact name, 21 by name inside name, 34 by key words, 0 by national id); 288 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-10-15: MUNICIPIO DE SINCELEJO - SUCRE, Construcción de pavimento rígido en la carrera 6J entre calle 33A y 38 en el municipio de Sincelejo (Sucre, Transporte) (CO-SGR-2022700010122). [source](https://colaboracion.dnp.gov.co/CDT/Sistema%20General%20de%20las%20Regalas%20SGR/Convocatorias/base-proyectos-aprobados-sesion-ocad-paz-12-08-2026.xlsx#bpin=2022700010122)  
  **Predicted** If a royalties OCAD (regional or OCAD Paz) approves a project by agreement under a BPIN code, expect a competitive SECOP II process tied to that BPIN within 365 days. Window closes 2024-10-14.  
  **Happened** 2024-02-23, 131 days later: MUNICIPIO DE SINCELEJO, PAVIMENTO URBANO. [secop2:CO1.REQ.5828671](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.5724544)
- **Saw** 2025-01-22: MUNICIPIO DE BECERRIL - CESAR, Implementación y puesta en marcha de sistemas piscícola de circulación en circuito cerrado y acuaponía, para la conservación del agua y reducción del vertido de residuos proporcionando una fuente sost (CO-SGR-20241301010097). [source](https://colaboracion.dnp.gov.co/CDT/Sistema%20General%20de%20las%20Regalas%20SGR/OCAD/Acuerdo_Sesion_76_OCAD_Paz.pdf#bpin=20241301010097)  
  **Predicted** If a royalties OCAD (regional or OCAD Paz) approves a project by agreement under a BPIN code, expect a competitive SECOP II process tied to that BPIN within 365 days. Window closes 2026-01-22.  
  **Happened** 2025-03-13, 50 days later: ALCALDIA DE BECERRIL CESAR, IMPLEMENTACIÓN Y PUESTA EN MARCHA DE SISTEMAS PISCÍCOLA DE CIRCULACIÓN EN CIRCUITO CERRADO Y ACUAPONÍA PARA LA CONSERVACIÓN DEL AGUA Y REDUCCIÓN DEL VERTIDO DE RESIDUOS PROPORCIONANDO UNA FUENTE SOSTE. [secop2:CO1.REQ.7954833](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.7832144)
- **Saw** 2025-11-23: MUNICIPIO DE MOCOA - PUTUMAYO, Mejoramiento De La Vía Terciaria Que Conduce Desde La Vía Mocoa-Pasto Hacia La Vereda La Florida En El Municipio De Mocoa Putumayo (Putumayo, Transporte) (CO-SGR-20241301010101). [source](https://colaboracion.dnp.gov.co/CDT/Sistema%20General%20de%20las%20Regalas%20SGR/Convocatorias/base-proyectos-aprobados-sesion-ocad-paz-12-08-2026.xlsx#bpin=20241301010101)  
  **Predicted** If a royalties OCAD (regional or OCAD Paz) approves a project by agreement under a BPIN code, expect a competitive SECOP II process tied to that BPIN within 365 days. Window closes 2026-11-23.  
  **Happened** 2026-02-24, 93 days later: ALCALDIA DE MOCOA, LP-001 DE 2026. [secop2:CO1.REQ.10206475](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10065494)
- **Saw** 2025-11-23: MUNICIPIO DE CHAPARRAL - TOLIMA, Mejoramiento De La Vía Terciaria Que Comunica Los Cinco (5) Corregimientos Mediante La Construcción De Placa Huella En El Municipio De Chaparral Tolima (Tolima, Transporte) (CO-SGR-20251301010189). [source](https://colaboracion.dnp.gov.co/CDT/Sistema%20General%20de%20las%20Regalas%20SGR/Convocatorias/base-proyectos-aprobados-sesion-ocad-paz-12-08-2026.xlsx#bpin=20251301010189)  
  **Predicted** If a royalties OCAD (regional or OCAD Paz) approves a project by agreement under a BPIN code, expect a competitive SECOP II process tied to that BPIN within 365 days. Window closes 2026-11-23.  
  **Happened** 2025-12-09, 16 days later: ALCALDÍA MUNICIPAL DE CHAPARRAL, CONTRATAR LA INTERVENTORIA TECNICA ADMINISTRATIVA FINANCIERA JURIDICA CONTABLE Y AMBIENTAL AL CONTRATO CUYO OBJETO ES MEJORAMIENTO DE LA VIA TERCIARIA. [secop2:CO1.REQ.9404501](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.9268683)
- **Saw** 2025-11-23: REGIÓN ADMINISTRATIVA Y DE PLANIFICACIÓN PARA LA AMAZONÍA – RAP Amazonía, Construcción De Unidades Sanitarias Con Sistema de Tratamiento De Aguas Residuales Para El Área Rural Dispersa Del Municipio De San Miguel Departamento Del Putumayo (Putumayo, Vivienda, Ciudad y Terri (CO-SGR-20251301010104). [source](https://colaboracion.dnp.gov.co/CDT/Sistema%20General%20de%20las%20Regalas%20SGR/Convocatorias/base-proyectos-aprobados-sesion-ocad-paz-12-08-2026.xlsx#bpin=20251301010104)  
  **Predicted** If a royalties OCAD (regional or OCAD Paz) approves a project by agreement under a BPIN code, expect a competitive SECOP II process tied to that BPIN within 365 days. Window closes 2026-11-23.  
  **Happened** 2026-04-12, 140 days later: MUNICIPIO DE SAN MIGUEL PUTUMAYO, INTERVENTORIA TECNICA; ADMINSITRATIVA; LEGAL; FINANCIERA; AMBIENTAL Y SOCIAL PARA EL PROYECTO: CONSTRUCCIÓN DE UNIDADES SANITARIAS CON SISTEMA DE TRATAMIENTO DE AGUAS RESIDUALES PARA EL ÁREA RURAL DIS. [secop2:CO1.REQ.10342713](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10199911)

Signals with no tender (false alarms): 2022-08-26 MUNICIPIO DE MAPIRIPAN - META (CO-SGR-20191301010052); 2023-10-15 MUNICIPIO DE SAN PEDRO - SUCRE (CO-SGR-2022707170011); 2025-01-22 MUNICIPIO DE EL CHARCO - NARIÑO (CO-SGR-20231301010199).
Tenders with no signal (misses): [secop2:CO1.REQ.11428184](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11280908) 2026-11-25; [secop2:CO1.REQ.11350314](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11206859) 2026-11-10; [secop2:CO1.REQ.10716474](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10572556) 2026-07-24.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-06-16 to 2026-11-25; plus lab/corpus_extra/w4ca-co-bpin-sgr-late30-paz.jsonl (551 tenders). Thresholds: lab/bench.py, top of file.

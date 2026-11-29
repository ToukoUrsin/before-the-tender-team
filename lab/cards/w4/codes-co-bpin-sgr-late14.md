# PARTIAL: Colombia: royalties project approved under a BPIN code, then a competitive SECOP II process tied to the same BPIN (dates scored 14 days later)

**Idea.** The royalties boards (OCAD) approve each project by a published agreement that names its BPIN code; SECOP II processes paid from the project are tied to the same BPIN in the open BPIN-per-process table.
**Rule.** If a royalties OCAD (regional or OCAD Paz) approves a project by agreement under a BPIN code, expect a competitive SECOP II process tied to that BPIN within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Colombia, General Royalties System (SGR): approval agreements of the six regional OCADs and OCAD Paz, and the DNP base of approved projects

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (20 of 193 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.91 (95% interval 1.52 to 2.40) over a baseline of 38%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 997 in the file, 633 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 19%: 123 of 633 (95% interval 17% to 23%) |
| Baseline 1: same organisations, random days away from the signal's own window | 38% (organisation level; after the signal: 73%; n=144) |
| Baseline 2: matched organisations without the signal | 42% (42 control organisations) |
| Same organisations, same length of time just before the signal | 35% |
| Lift over random days | 1.91 (95% interval 1.52 to 2.40) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.75 (95% interval 1.41 to 2.17) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 20 of 193 codes ever seen in a notice |
| Lead time (signal to tender) | median 82.0 days; middle half 34.0 to 134.5; 79% at least 30 days ahead (n=123) |
| Real tenders in scope | 299; caught 185 (62%); missed 114 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 794 | 17% (135) | 47% (141 of 299) | 2.19 |
| balanced | 365 | 633 | 19% (123) | 62% (185 of 299) | 1.91 |
| wide | 730 | 369 | 18% (66) | 77% (231 of 299) | 1.46 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 633 scoreable signals (need 30)
- PASS **hit rate**: 19%, 95% interval 17% to 23% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 20 of 193 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.91 (95% interval 1.52 to 2.40) over a baseline of 38%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 997 of 997 dates are estimates; scored 14 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 6.2% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 82.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-06: before 19% (87 of 462), after 21% (36 of 171)

## Leakage
- Signals with any linked tender: 193. Tender on or before the signal (and none after): 12. Same procedure as the signal: 0. Share not ahead: 6.2%.
- Hits inside 7 days: 9 (7.3%). Signals dated by an archive copy or an estimate: 997. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 193; already in a notice on or before the signal date: 20; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-01-06: before 19% (87 of 462), after 21% (36 of 171). Holds.

## Organisations
- 437 organisations in the signals, 91 found as buyers in the corpus (20 exact name, 24 by name inside name, 47 by key words, 0 by national id); 346 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-02-01: MUNICIPIO DE GARZON - HUILA, Construcción de pavimento rígido en vías urbanas del Municipio de Garzón Departamento del Huila (Huila, Transporte) (CO-SGR-2023412980002). [source](https://2025.sgr.gov.co/LinkClick.aspx?fileticket=mlgT9iH53pE%3d&tabid=453#bpin=2023412980002)  
  **Predicted** If a royalties OCAD (regional or OCAD Paz) approves a project by agreement under a BPIN code, expect a competitive SECOP II process tied to that BPIN within 365 days. Window closes 2025-01-31.  
  **Happened** 2024-04-23, 82 days later: ALCALDIA MUNICIPIO DE GARZON, PAVIMENTO RIGIDO EN VIAS URBANAS. [secop2:CO1.REQ.6133459](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.6023511)
- **Saw** 2025-01-06: DEPARTAMENTO DEL NORTE DE SANTANDER, Fortalecimiento de capacidades técnicas productivas y comerciales a mujeres rurales víctimas del conflicto armado en el municipio de El Carmen Norte de Santander (Norte de Santander, Agricultura y des (CO-SGR-20241301010135). [source](https://colaboracion.dnp.gov.co/CDT/Sistema%20General%20de%20las%20Regalas%20SGR/OCAD/Acuerdo_Sesion_76_OCAD_Paz.pdf#bpin=20241301010135)  
  **Predicted** If a royalties OCAD (regional or OCAD Paz) approves a project by agreement under a BPIN code, expect a competitive SECOP II process tied to that BPIN within 365 days. Window closes 2026-01-06.  
  **Happened** 2025-05-19, 133 days later: Gobernación Norte de Santander*, AUNAR ESFUERZOS TÉCNICOS; ADMINISTRATIVOS Y FINANCIEROS PARA EL FORTALECIMIENTO DE CAPACIDADES TÉCNICAS; PRODUCTIVAS Y COMERCIALES A MUJERES RURALES VÍCTIMAS DEL CONFLICTO ARMADO EN EL MUNICIPIO DE EL. [secop2:CO1.REQ.8285786](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.8161225)
- **Saw** 2025-01-06: EMPRESA DE SERVICIOS PUBLICOS DE SAN DIEGO E.S.P., Construcción de los sistemas de acueducto y alcantarillado sanitario para el corregimiento de Nuevas Flores en el municipio de San Diego departamento del Cesar (Cesar, Vivienda, Ciudad y Territorio) (CO-SGR-20221301010100). [source](https://colaboracion.dnp.gov.co/CDT/Sistema%20General%20de%20las%20Regalas%20SGR/OCAD/Acuerdo_Sesion_76_OCAD_Paz.pdf#bpin=20221301010100)  
  **Predicted** If a royalties OCAD (regional or OCAD Paz) approves a project by agreement under a BPIN code, expect a competitive SECOP II process tied to that BPIN within 365 days. Window closes 2026-01-06.  
  **Happened** 2025-01-14, 8 days later: EMPRESA DE SERVICIOS PUBLICOS DE SAN DIEGO EMPOSANDIEGO ESP, CONTRATO DE OBRA. [secop2:CO1.REQ.7458906](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.7341618)
- **Saw** 2025-10-17: DEPARTAMENTO DEL MAGDALENA, Implementación del programa de alimentación escolar PAE PARA EL CAMBIO en el departamento del Magdalena (Magdalena, Educación) (CO-SGR-2025000020027). [source](https://colaboracion.dnp.gov.co/CDT/Sistema%20General%20de%20las%20Regalas%20SGR/OCAD/Regional/acuerdo-sesion-26-ocad-regional-caribe.pdf#bpin=2025000020027)  
  **Predicted** If a royalties OCAD (regional or OCAD Paz) approves a project by agreement under a BPIN code, expect a competitive SECOP II process tied to that BPIN within 365 days. Window closes 2026-10-17.  
  **Happened** 2025-11-19, 33 days later: GOBERNACION DEL MAGDALENA, LP-009-2025. [secop2:CO1.REQ.9298711](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.9158825)
- **Saw** 2025-11-07: REGIÓN ADMINISTRATIVA Y DE PLANIFICACIÓN PARA LA AMAZONÍA – RAP Amazonía, Construcción De Unidades Sanitarias Con Sistema de Tratamiento De Aguas Residuales Para El Área Rural Dispersa Del Municipio De San Miguel Departamento Del Putumayo (Putumayo, Vivienda, Ciudad y Terri (CO-SGR-20251301010104). [source](https://colaboracion.dnp.gov.co/CDT/Sistema%20General%20de%20las%20Regalas%20SGR/Convocatorias/base-proyectos-aprobados-sesion-ocad-paz-12-08-2026.xlsx#bpin=20251301010104)  
  **Predicted** If a royalties OCAD (regional or OCAD Paz) approves a project by agreement under a BPIN code, expect a competitive SECOP II process tied to that BPIN within 365 days. Window closes 2026-11-07.  
  **Happened** 2026-04-12, 156 days later: MUNICIPIO DE SAN MIGUEL PUTUMAYO, INTERVENTORIA TECNICA; ADMINSITRATIVA; LEGAL; FINANCIERA; AMBIENTAL Y SOCIAL PARA EL PROYECTO: CONSTRUCCIÓN DE UNIDADES SANITARIAS CON SISTEMA DE TRATAMIENTO DE AGUAS RESIDUALES PARA EL ÁREA RURAL DIS. [secop2:CO1.REQ.10342713](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10199911)

Signals with no tender (false alarms): 2022-07-15 DEPARTAMENTO DEL GUAINÍA (CO-SGR-2022000070002); 2023-09-29 MUNICIPIO DE SIMITI - BOLÍVAR (CO-SGR-2022137440066); 2025-01-06 MUNICIPIO DE BALBOA - CAUCA (CO-SGR-20221301010063).
Tenders with no signal (misses): [secop2:CO1.REQ.11421172](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11275923) 2026-11-24; [secop2:CO1.REQ.11350314](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11206859) 2026-11-10; [secop2:CO1.REQ.11091903](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10947395) 2026-09-23.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-06-16 to 2026-11-25; plus lab/corpus_extra/w4ca-co-bpin-sgr-late14.jsonl (551 tenders). Thresholds: lab/bench.py, top of file.

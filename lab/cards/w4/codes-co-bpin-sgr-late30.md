# PARTIAL: Colombia: royalties project approved under a BPIN code, then a competitive SECOP II process tied to the same BPIN (dates scored 30 days later)

**Idea.** The royalties boards (OCAD) approve each project by a published agreement that names its BPIN code; SECOP II processes paid from the project are tied to the same BPIN in the open BPIN-per-process table.
**Rule.** If a royalties OCAD (regional or OCAD Paz) approves a project by agreement under a BPIN code, expect a competitive SECOP II process tied to that BPIN within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Colombia, General Royalties System (SGR): approval agreements of the six regional OCADs and OCAD Paz, and the DNP base of approved projects

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (39 of 193 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.89 (95% interval 1.50 to 2.36) over a baseline of 38%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 997 in the file, 637 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 19%: 122 of 637 (95% interval 16% to 22%) |
| Baseline 1: same organisations, random days away from the signal's own window | 38% (organisation level; after the signal: 73%; n=147) |
| Baseline 2: matched organisations without the signal | 41% (42 control organisations) |
| Same organisations, same length of time just before the signal | 38% |
| Lift over random days | 1.89 (95% interval 1.50 to 2.36) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.77 (95% interval 1.43 to 2.20) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 39 of 193 codes ever seen in a notice |
| Lead time (signal to tender) | median 78.0 days; middle half 41.0 to 121.5; 79% at least 30 days ahead (n=122) |
| Real tenders in scope | 299; caught 176 (59%); missed 123 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 795 | 17% (134) | 46% (137 of 299) | 2.30 |
| balanced | 365 | 637 | 19% (122) | 59% (176 of 299) | 1.89 |
| wide | 730 | 374 | 18% (66) | 74% (220 of 299) | 1.47 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 637 scoreable signals (need 30)
- PASS **hit rate**: 19%, 95% interval 16% to 22% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 39 of 193 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.89 (95% interval 1.50 to 2.36) over a baseline of 38%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 997 of 997 dates are estimates; scored 30 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 9.3% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 78.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-22: before 19% (88 of 467), after 20% (34 of 170)

## Leakage
- Signals with any linked tender: 193. Tender on or before the signal (and none after): 18. Same procedure as the signal: 0. Share not ahead: 9.3%.
- Hits inside 7 days: 8 (6.6%). Signals dated by an archive copy or an estimate: 997. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 193; already in a notice on or before the signal date: 39; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-01-22: before 19% (88 of 467), after 20% (34 of 170). Holds.

## Organisations
- 437 organisations in the signals, 91 found as buyers in the corpus (20 exact name, 24 by name inside name, 47 by key words, 0 by national id); 346 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-06-17: DEPARTAMENTO DE SUCRE, Implementación De Agronegocios Hortofrutícolas Intensivos Con Pequeños Productores De Los Municipios De Sucre, Guaranda Y Majagual En El Departamento De Sucre (Sucre, Agricultura y Desarrollo Rural) (CO-SGR-2020000020058). [source](https://colaboracion.dnp.gov.co/CDT/Sistema%20General%20de%20las%20Regalas%20SGR/OCAD-Regional/caribe/proyectos-aprobados-ocad-regional-caribe-2026-10-09.xlsx#bpin=2020000020058)  
  **Predicted** If a royalties OCAD (regional or OCAD Paz) approves a project by agreement under a BPIN code, expect a competitive SECOP II process tied to that BPIN within 365 days. Window closes 2024-06-16.  
  **Happened** 2023-07-28, 41 days later: GOBERNACION DE SUCRE, IMPLEMENTACIÓN DE AGRONEGOCIOS HORTOFRUTÍCOLAS INTENSIVOS CON PEQUEÑOS PRODUCTORES DE LOS MUNICIPIOS DE SUCRE; GUARANDA Y MAJAGUAL EN EL DEPARTAMENTO DE SUCRE. [secop2:CO1.REQ.4882138](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.4787523)
- **Saw** 2024-01-28: Departamento del Cauca, Rehabilitación de la vía 25CC24 en el tramo comprendido entre Santander de Quilichao y la balsa buenos aires. Departamento del Cauca (Cauca, Transporte) (CO-SGR-2023000030031). [source](https://colaboracion.dnp.gov.co/CDT/Sistema%20General%20de%20las%20Regalas%20SGR/OCAD-Regional/Pacifico/base-proyectos-aprobados-ocad-regional-pacifico-2026-10-08.xlsx#bpin=2023000030031)  
  **Predicted** If a royalties OCAD (regional or OCAD Paz) approves a project by agreement under a BPIN code, expect a competitive SECOP II process tied to that BPIN within 365 days. Window closes 2025-01-27.  
  **Happened** 2024-06-22, 146 days later: GOBERNACIÓN DEL CAUCA, INTERVENTORIA TECNICA; ADMINISTRATIVA; FINANCIERA; JURÍDICA Y CONTABLE DEL PROYECTO REHABILITACIÓN DE LA VIA 25CC24 EN EL TRAMO COMPRENDIDO ENTRE SANTANDER DE QUILICHAO Y LA BALSA BUENOS AIRES; DEPART. [secop2:CO1.REQ.6138768](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.6300942)
- **Saw** 2025-01-22: ALCALDIA MUNICIPAL DE TAME - ARAUCA, Mejoramiento mediante la pavimentación de la vía que comunica las veredas Corocito - Cravo Charo - Caño Guarapo Municipio de Tame Departamento de Arauca (Arauca, Transporte) (CO-SGR-20241301010317). [source](https://colaboracion.dnp.gov.co/CDT/Sistema%20General%20de%20las%20Regalas%20SGR/OCAD/Acuerdo_Sesion_76_OCAD_Paz.pdf#bpin=20241301010317)  
  **Predicted** If a royalties OCAD (regional or OCAD Paz) approves a project by agreement under a BPIN code, expect a competitive SECOP II process tied to that BPIN within 365 days. Window closes 2026-01-22.  
  **Happened** 2025-04-09, 77 days later: MUNICIPIO DE TAME, MEJORAMIENTO MEDIANTE LA PAVIMENTACIÓN DE LA VÍA QUE COMUNICA LAS VEREDAS COROCITO - CRAVO CHARO - CAÑO GUARAPO; MUNICIPIO DE TAME; DEPARTAMENTO DE ARAUCA. [secop2:CO1.REQ.8104441](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.7980911)
- **Saw** 2025-08-07: DEPARTAMENTO DEL ATLÁNTICO, Mejoramiento DE LA VÍA 2516AT-04-1: MANATÍ - LOS CAMPANOS - SABANALARGA ETAPA 1 SECTOR LOS CAMPANOS - SABANALARGA EN EL DEPARTAMENTO DEL Atlántico (Atlántico, Transporte) (CO-SGR-2024000020021). [source](https://colaboracion.dnp.gov.co/CDT/Sistema%20General%20de%20las%20Regalas%20SGR/OCAD-Regional/caribe/proyectos-aprobados-ocad-regional-caribe-2026-10-09.xlsx#bpin=2024000020021)  
  **Predicted** If a royalties OCAD (regional or OCAD Paz) approves a project by agreement under a BPIN code, expect a competitive SECOP II process tied to that BPIN within 365 days. Window closes 2026-08-07.  
  **Happened** 2025-08-20, 13 days later: DEPARTAMENTO DEL ATLANTICO**, CONTRATO DE INTERVENTORIA. [secop2:CO1.REQ.8740388](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.8633528)
- **Saw** 2025-11-23: MUNICIPIO DE PUERTO RICO - CAQUETÁ, Mejoramiento en pavimento rígido de 2.07 km en la vía rural El Carmelo - La Estrellita del municipio de Puerto Rico departamento del Caquetá (Caquetá, Transporte) (CO-SGR-20241301010167). [source](https://colaboracion.dnp.gov.co/CDT/Sistema%20General%20de%20las%20Regalas%20SGR/OCAD/acuerdo-sesion-83-ocad-paz.pdf#bpin=20241301010167)  
  **Predicted** If a royalties OCAD (regional or OCAD Paz) approves a project by agreement under a BPIN code, expect a competitive SECOP II process tied to that BPIN within 365 days. Window closes 2026-11-23.  
  **Happened** 2026-03-23, 120 days later: MUNICIPIO DE PUERTO RICO - CAQUETA, MEJORAMIENTO EN PAVIMENTO RÍGIDO DE 2.07 KM EN LA VÍA RURAL EL CARMELO - LA ESTRELLITA DEL MUNICIPIO DE PUERTO RICO; DEPARTAMENTO DEL CAQUETÁ. [secop2:CO1.REQ.10283823](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10147603)

Signals with no tender (false alarms): 2022-06-18 DEPARTAMENTO DE CUNDINAMARCA (CO-SGR-2021000050019); 2023-10-15 MUNICIPIO DE ALBANIA - LA GUAJIRA - LA GUAJIRA (CO-SGR-20211301012026); 2025-01-22 FONDO MIXTO PARA LA PROMOCIÓN DEL DEPORTE Y LA GESTIÓN SOCIAL (CO-SGR-20211301012325).
Tenders with no signal (misses): [secop2:CO1.REQ.11421172](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11275923) 2026-11-24; [secop2:CO1.REQ.11350314](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11206859) 2026-11-10; [secop2:CO1.REQ.11091903](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10947395) 2026-09-23.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-06-16 to 2026-11-25; plus lab/corpus_extra/w4ca-co-bpin-sgr-late30.jsonl (551 tenders). Thresholds: lab/bench.py, top of file.

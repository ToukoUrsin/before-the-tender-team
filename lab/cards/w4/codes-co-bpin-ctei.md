# PROVEN: Colombia: science project approved by OCAD CTeI under a BPIN code, then a goods purchase by the executing body on SECOP II tied to the same BPIN

**Idea.** The science royalties board (OCAD CTeI) approves each project by a published agreement that names its BPIN code; SECOP II processes paid from the project are tied to the same BPIN in the open BPIN-per-process table.
**Rule.** If the science royalties board (OCAD CTeI) approves a project by agreement under a BPIN code, expect a goods purchase by the executing body on SECOP II tied to that BPIN within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Colombia, General Royalties System (SGR), science board OCAD CTeI: approval agreements and the matrix of approved projects, Minciencias

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 276 in the file, 107 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 25%: 27 of 107 (95% interval 18% to 34%) |
| Baseline 1: same organisations, random days away from the signal's own window | 77% (organisation level; after the signal: 74%; n=66) |
| Baseline 2: matched organisations without the signal | 72% (33 control organisations) |
| Same organisations, same length of time just before the signal | 76% |
| Lift over random days | 0.97 (95% interval 0.80 to 1.18) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.02 (95% interval 0.83 to 1.26) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 137 codes ever seen in a notice |
| Lead time (signal to tender) | median 213.0 days; middle half 168.0 to 287.0; 100% at least 30 days ahead (n=27) |
| Real tenders in scope | 3046; caught 274 (9.0%); missed 2772 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 108 | 8.3% (9) | 0.8% (24 of 3046) | 0.91 |
| balanced | 365 | 107 | 25% (27) | 9.0% (274 of 3046) | 0.97 |
| wide | 730 | 68 | 44% (30) | 34% (1045 of 3046) | 1.05 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 107 scoreable signals (need 30)
- PASS **hit rate**: 25%, 95% interval 18% to 34% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 137 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 0.97 (95% interval 0.80 to 1.18) over a baseline of 77%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 276 of 276 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 213.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-07: before 23% (18 of 78), after 31% (9 of 29)

## Leakage
- Signals with any linked tender: 137. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 276. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 137; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-01-07: before 23% (18 of 78), after 31% (9 of 29). Holds.

## Organisations
- 121 organisations in the signals, 54 found as buyers in the corpus (31 exact name, 16 by name inside name, 7 by key words, 0 by national id); 67 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-08-16: UNIVERSIDAD SIMÓN BOLÍVAR, APROVECHAMIENTO DE LOS ECOSISTEMAS MARINOS COSTEROS COMO UNA ALTERNATIVA PARA AUMENTAR TOLERANCIA A LA SEQUÍA Y A LA SALINIDAD DEL SUELO EN LAS PLANTAS DE INTERÉS AGRÍCOLA Y DE LOS BOSQUES DE MANGLAR  (CO-CTEI-2022000100074). [source](https://minciencias.gov.co/sites/default/files/upload/reportes/acuerdo_25_de_2022.pdf#bpin=2022000100074)  
  **Predicted** If the science royalties board (OCAD CTeI) approves a project by agreement under a BPIN code, expect a goods purchase by the executing body on SECOP II tied to that BPIN within 365 days. Window closes 2023-08-16.  
  **Happened** 2023-06-29, 317 days later: PERFIL COMPRADOR UNIVERSIDAD SIMÓN BOLÍVAR SGR, Compraventa de Insumos y Reactivos - BPIN 2022000100074. [secop2:CO1.REQ.4772871](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.4673980)
- **Saw** 2023-08-23: INSTITUTO DE INVESTIGACIÓN DE RECURSOS BIOLÓGICOS ALEXANDER VON HUMBOLDT, GENERACIÓN Y GESTIÓN DE CONOCIMIENTO EN BIODIVERSIDAD TERRITORIAL A PARTIR DEL FORTALECIMIENTO DE CAPACIDADES INSTITUCIONALES NACIONAL (AMBIENTE, AMBIENTE Y DESARROLLO SOSTENIBLE) (CO-CTEI-2023000100050). [source](https://minciencias.gov.co/sites/default/files/upload/reportes/acuerdo_no._33_de_2023.pdf#bpin=2023000100050)  
  **Predicted** If the science royalties board (OCAD CTeI) approves a project by agreement under a BPIN code, expect a goods purchase by the executing body on SECOP II tied to that BPIN within 365 days. Window closes 2024-08-22.  
  **Happened** 2024-02-06, 167 days later: INSTITUTO DE INVESTIGACION DE RECURSOS BIOLOGICOS ALEXANDER VON HUMBOLDT, Tecnología. [secop2:CO1.REQ.5702939](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.5598375)
- **Saw** 2023-08-23: ASESORÍA ESTRATÉGICA EMPRESARIAL S.A.S., IMPLEMENTACIÓN DE LA RUTA DE LA INNOVACIÓN PARA FORTALECER LA COMPETITIVIDAD DE LAS EMPRESAS DE LA REGIÓN LLANOS ARAUCA CASANARE META Y VICHADA (REGIONAL, COMERCIO, INDUSTRIA Y TURISMO) (CO-CTEI-2023000100010). [source](https://minciencias.gov.co/sites/default/files/upload/reportes/acuerdo_no._33_de_2023.pdf#bpin=2023000100010)  
  **Predicted** If the science royalties board (OCAD CTeI) approves a project by agreement under a BPIN code, expect a goods purchase by the executing body on SECOP II tied to that BPIN within 365 days. Window closes 2024-08-22.  
  **Happened** 2023-11-30, 99 days later: Asesoría Estratégica Empresarial S.A.S., CONTRATO MARCO DE SUMINISTRO No. C10-PJ0. [secop2:CO1.REQ.5367080](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.5263536)
- **Saw** 2025-07-30: CORPORACIÓN COLOMBIANA DE INVESTIGACIÓN AGROPECUARIA - AGROSAVIA, DESARROLLO DE LA BIOINNOVACIÓN PARA EL MANEJO SOSTENIBLE Y LA RESILIENCIA DE PAISAJES SOCIOECOLÓGICOS EN ECOSISTEMAS DE PÁRAMO Y BOSQUE HÚMEDO TROPICAL EN LOS DEPARTAMENTOS DE BOYACÁ, CAQUETA, META, N (CO-CTEI-2024000100141). [source](https://minciencias.gov.co/sites/default/files/upload/reportes/acuerdo_no._59_de_2025.pdf#bpin=2024000100141)  
  **Predicted** If the science royalties board (OCAD CTeI) approves a project by agreement under a BPIN code, expect a goods purchase by the executing body on SECOP II tied to that BPIN within 365 days. Window closes 2026-07-30.  
  **Happened** 2026-02-28, 213 days later: LA CORPORACION COLOMBIANA DE INVESTIGACION AGROPECUARIA - AGROSAVIA, EQUIPOS ESPECIALIZADOS. [secop2:CO1.REQ.10211670](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10081228)
- **Saw** 2025-07-30: UNIVERSIDAD DE CÓRDOBA, ESTUDIO DEL POTENCIAL DE LOS HUMEDALES COMO DEPÓSITOS DE CARBONO PARA LA MITIGACIÓN DEL CAMBIO CLIMÁTICO, EN LOS DEPARTAMENTOS DE SUCRE, BOLÍVAR, ATLÁNTICO, MAGDALENA, LA GUAJIRA, CÓRDOBA (REGIONAL, A (CO-CTEI-2024000100130). [source](https://minciencias.gov.co/sites/default/files/upload/reportes/acuerdo_no._59_de_2025.pdf#bpin=2024000100130)  
  **Predicted** If the science royalties board (OCAD CTeI) approves a project by agreement under a BPIN code, expect a goods purchase by the executing body on SECOP II tied to that BPIN within 365 days. Window closes 2026-07-30.  
  **Happened** 2026-05-13, 287 days later: UNIVERSIDAD DE CORDOBA, COMPRA DE EQUIPOS PARA EL DESARROLLO DE LAS ACTIVIDADES DEL PROYECTO TITULADO ESTUDIO DEL POTENCIAL DE LOS HUMEDALES COMO DEPÓSITOS DE CARBONO PARA LA MITIGACIÓN DEL CAMBIO CLIMÁTICO; EN LOS DEPARTAME. [secop2:CO1.REQ.10436014](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10293468)

Signals with no tender (false alarms): 2022-06-14 CORPORACIÓN UNIVERSIDAD PILOTO DE COLOMBIA (CO-CTEI-2021000100494); 2022-12-26 FUNDACIÓN UNIVERSIDAD DEL VALLE (CO-CTEI-2022000100118); 2025-01-07 CORPORACIÓN DE INNOVACIÓN E INVESTIGACIÓN ERNESTO SCHIEFELBEIN (CO-CTEI-2024000100005).
Tenders with no signal (misses): [secop2:CO1.REQ.11343168](https://www.datos.gov.co/resource/p6dx-8zbt.json?id_del_proceso=CO1.REQ.11343168) 2026-11-26; [secop2:CO1.REQ.11400462](https://www.datos.gov.co/resource/p6dx-8zbt.json?id_del_proceso=CO1.REQ.11400462) 2026-11-26; [secop2:CO1.REQ.11400463](https://www.datos.gov.co/resource/p6dx-8zbt.json?id_del_proceso=CO1.REQ.11400463) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-06-14 to 2026-11-26; plus lab/corpus_extra/w4ca-co-bpin-ctei.jsonl (3383 tenders). Thresholds: lab/bench.py, top of file.

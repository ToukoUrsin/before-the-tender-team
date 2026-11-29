# PROVEN: Colombia: science project approved by OCAD CTeI under a BPIN code, then a SECOP II process of any kind tied to the same BPIN

**Idea.** The science royalties board (OCAD CTeI) approves each project by a published agreement that names its BPIN code; SECOP II processes paid from the project are tied to the same BPIN in the open BPIN-per-process table.
**Rule.** If the science royalties board (OCAD CTeI) approves a project by agreement under a BPIN code, expect a SECOP II process of any kind tied to that BPIN within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Colombia, General Royalties System (SGR), science board OCAD CTeI: approval agreements and the matrix of approved projects, Minciencias

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 276 in the file, 107 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 84%: 90 of 107 (95% interval 76% to 90%) |
| Baseline 1: same organisations, random days away from the signal's own window | 84% (organisation level; after the signal: 91%; n=82) |
| Baseline 2: matched organisations without the signal | 88% (67 control organisations) |
| Same organisations, same length of time just before the signal | 80% |
| Lift over random days | 1.09 (95% interval 0.97 to 1.23) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.04 (95% interval 0.94 to 1.16) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 1 of 249 codes ever seen in a notice |
| Lead time (signal to tender) | median 140.5 days; middle half 113.2 to 171.8; 99% at least 30 days ahead (n=90) |
| Real tenders in scope | 23115; caught 3984 (17%); missed 19131 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 108 | 74% (80) | 3.9% (907 of 23115) | 1.14 |
| balanced | 365 | 107 | 84% (90) | 17% (3984 of 23115) | 1.09 |
| wide | 730 | 68 | 94% (64) | 37% (8559 of 23115) | 1.35 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 107 scoreable signals (need 30)
- PASS **hit rate**: 84%, 95% interval 76% to 90% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 1 of 249 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.09 (95% interval 0.97 to 1.23) over a baseline of 84%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 276 of 276 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 140.5 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-07: before 86% (67 of 78), after 79% (23 of 29)

## Leakage
- Signals with any linked tender: 249. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 276. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 249; already in a notice on or before the signal date: 1; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-01-07: before 86% (67 of 78), after 79% (23 of 29). Holds.

## Organisations
- 121 organisations in the signals, 80 found as buyers in the corpus (47 exact name, 22 by name inside name, 11 by key words, 0 by national id); 41 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-12-26: IMPRENTA DEPARTAMENTAL DEL VALLE DEL CAUCA - IMPRETICS E.I.C.E., FORTALECIMIENTO DE CAPACIDADES DE INNOVACIÓN PARA EL AUMENTO DE LA COMPETITIVIDAD LA PRODUCTIVIDAD Y EL DESARROLLO SOCIAL EN EL DEPARTAMENTO DEL VALLE DEL CAUCA (VALLE DEL CAUCA, COMERCIO, INDUSTRIA Y (CO-CTEI-2022000100113). [source](https://minciencias.gov.co/#bpin=2022000100113)  
  **Predicted** If the science royalties board (OCAD CTeI) approves a project by agreement under a BPIN code, expect a SECOP II process of any kind tied to that BPIN within 365 days. Window closes 2023-12-26.  
  **Happened** 2023-06-28, 184 days later: INNOVATECH E.I.C.E., PRESTACIÓN DE SERVICIOS. [secop2:CO1.REQ.4759447](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.4660616)
- **Saw** 2023-08-23: CORPORACIÓN PARQUE EXPLORA, CONSOLIDACIÓN DE LA RED DE ESPACIOS Y ACTORES TERRITORIALES DEL MUSEO DE HISTORIA NATURAL Y CULTURAL DE COLOMBIA A NIVEL NACIONAL (NACIONAL, CIENCIA TECNOLOGIA E INNOVACION) (CO-CTEI-2022000100067). [source](https://minciencias.gov.co/sites/default/files/upload/reportes/acuerdo_no._33_de_2023.pdf#bpin=2022000100067)  
  **Predicted** If the science royalties board (OCAD CTeI) approves a project by agreement under a BPIN code, expect a SECOP II process of any kind tied to that BPIN within 365 days. Window closes 2024-08-22.  
  **Happened** 2024-02-07, 168 days later: CORPORACIÓN PARQUE EXPLORA, FACTURACIÓN PROYECTO MUSEO DE HISTORIA NATURAL Y CULTURAL DE COLOMBIA. [secop2:CO1.REQ.5720718](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.5610983)
- **Saw** 2025-01-07: PONTIFICIA UNIVERSIDAD JAVERIANA, FORTALECIMIENTO DE LAS CAPACIDADES DE INNOVACIÓN Y APROPIACIÓN TECNOLÓGICA EN PROCESOS AGROINDUSTRIALES DE EMPRESAS COMUNITARIAS EN LAS CADENAS DE CAÑA PANELERA CACAO Y LÁCTEOS EN EL NORTE DEL DEPARTA (CO-CTEI-2024000100045). [source](https://minciencias.gov.co/sites/default/files/upload/reportes/acuerdo_no_50_de_2024.pdf#bpin=2024000100045)  
  **Predicted** If the science royalties board (OCAD CTeI) approves a project by agreement under a BPIN code, expect a SECOP II process of any kind tied to that BPIN within 365 days. Window closes 2026-01-07.  
  **Happened** 2025-04-30, 113 days later: PONTIFICIA UNIVERSIDAD JAVERIANA SGR, ACTO DE APERTURA DEL PROCESO DE SELECCIÓN DENTRO DEL PROYECTO CON RECURSOS DE LA ASIGNACIÓN PARA LA CIENCIA; TECNOLOGÍA E INNOVACIÓN DEL SISTEMA GENERAL DE REGALIAS. [secop2:CO1.REQ.8190714](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.8066546)
- **Saw** 2025-07-30: AGENCIA DISTRITAL PARA LA EDUCACIÓN SUPERIOR, LA CIENCIA Y LA TECNOLOGÍA - ATENEA, FORMACIÓN DE CAPITAL HUMANO DE ALTO NIVEL CON LA BECAS "ROBERTO ZARAMA" EN BOGOTÁ, CUNDINAMARCA (REGIONAL, EDUCACIÓN) (CO-CTEI-2024000100123). [source](https://minciencias.gov.co/sites/default/files/upload/reportes/acuerdo_no._59_de_2025.pdf#bpin=2024000100123)  
  **Predicted** If the science royalties board (OCAD CTeI) approves a project by agreement under a BPIN code, expect a SECOP II process of any kind tied to that BPIN within 365 days. Window closes 2026-07-30.  
  **Happened** 2025-12-16, 139 days later: AGENCIA DISTRITAL PARA LA EDUCACIÓN SUPERIOR, LA CIENCIA Y LA TECNOLOGÍA, ATENEA, CARLOS EDUARDO ANGARITA SANTACRUZ. [secop2:CO1.REQ.9435521](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.9301772)
- **Saw** 2025-07-30: PONTIFICIA UNIVERSIDAD JAVERIANA, FORTALECIMIENTO QUE GENEREN NUEVO CONOCIMIENTO CIENTIFICO Y TECNOLÓGICO, PARA IMPULSAR EL DESARROLLO SOSTENIBLE DE PRODUCTOS DE ALTO VALOR AGREGADOS DERIVADOS DE LA BIODIVERSIDAD, PARA ENFERMEDADES CR (CO-CTEI-2024000100093). [source](https://minciencias.gov.co/sites/default/files/upload/reportes/acuerdo_no._59_de_2025.pdf#bpin=2024000100093)  
  **Predicted** If the science royalties board (OCAD CTeI) approves a project by agreement under a BPIN code, expect a SECOP II process of any kind tied to that BPIN within 365 days. Window closes 2026-07-30.  
  **Happened** 2025-10-14, 76 days later: PONTIFICIA UNIVERSIDAD JAVERIANA SGR, PUJ-APERTURA-BPIN2024000100093. [secop2:CO1.REQ.9080471](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.8943853)

Signals with no tender (false alarms): 2022-08-16 UNIVERSIDAD LIBRE (CO-CTEI-2022000100035); 2023-08-23 UNIVERSIDAD NACIONAL DE COLOMBIA (CO-CTEI-2023000100058); 2025-01-07 UNIVERSIDAD DE LA AMAZONÍA (CO-CTEI-2024000100052).
Tenders with no signal (misses): [secop2:CO1.REQ.11343168](https://www.datos.gov.co/resource/p6dx-8zbt.json?id_del_proceso=CO1.REQ.11343168) 2026-11-26; [secop2:CO1.REQ.11400462](https://www.datos.gov.co/resource/p6dx-8zbt.json?id_del_proceso=CO1.REQ.11400462) 2026-11-26; [secop2:CO1.REQ.11400463](https://www.datos.gov.co/resource/p6dx-8zbt.json?id_del_proceso=CO1.REQ.11400463) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-06-13 to 2026-11-26; plus lab/corpus_extra/w4ca-co-bpin-ctei-any.jsonl (27470 tenders). Thresholds: lab/bench.py, top of file.

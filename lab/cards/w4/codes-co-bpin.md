# PARTIAL: Colombia (Boyaca): project bank code (BPIN), then a competitive SECOP II process tied to the same BPIN

**Idea.** The department of Boyaca publishes each project it files in its project bank with the national BPIN code; SECOP II processes paid from the project are tied to the same BPIN.
**Rule.** If a project is filed in the Boyaca department project bank under a BPIN code, expect a competitive SECOP II process tied to that BPIN within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Gobernacion de Boyaca, projects registered and declared viable in the department project bank (datos.gov.co p2au-rceu)

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (38 of 70 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)); fails: signal really ahead of the tender (39% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)); fails: lead time (median 13.0 days (need 30))

| | |
|---|---|
| Signals | 311 in the file, 75 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 19%: 14 of 75 (95% interval 11% to 29%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 60% (5 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 1.66 (95% interval 1.38 to 2.00) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 38 of 70 codes ever seen in a notice |
| Lead time (signal to tender) | median 13.0 days; middle half 9.5 to 19.5; 21% at least 30 days ahead (n=14) |
| Real tenders in scope | 137; caught 70 (51%); missed 67 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 227 | 11% (24) | 36% (49 of 137) | 1.00 |
| balanced | 365 | 75 | 19% (14) | 51% (70 of 137) | n/a |
| wide | 540 | 0 | n/a (0) | 54% (74 of 137) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 75 scoreable signals (need 30)
- PASS **hit rate**: 19%, 95% interval 11% to 29% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 38 of 70 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: 311 of 311 dates are estimates; scored 92 days later, the latest day they can have become public
- FAIL **signal really ahead of the tender**: 39% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 13.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-10-01: before 19% (10 of 52), after 17% (4 of 23)

## Leakage
- Signals with any linked tender: 70. Tender on or before the signal (and none after): 27. Same procedure as the signal: 0. Share not ahead: 39%.
- Hits inside 7 days: 3 (21%). Signals dated by an archive copy or an estimate: 311. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 70; already in a notice on or before the signal date: 38; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2022-10-01: before 19% (10 of 52), after 17% (4 of 23). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-09-06: Gobernación de Boyacá, DOTACIÓN DE EQUIPOS TECNOLOGICOS PARA LA PRESTACIÓN DEL SERVICIO AL SECTOR EDUCATIVO EN LA PLANTA CENTRAL DE LA SECRETARÍA DE EDUCACIÓN DEL DEPARTAMENTO BOYACÁ (CO-BPIN-2022004150073). [source](https://www.datos.gov.co/resource/p2au-rceu.json?c_digobpin=2022-00415-0073)  
  **Predicted** If a project is filed in the Boyaca department project bank under a BPIN code, expect a competitive SECOP II process tied to that BPIN within 365 days. Window closes 2023-09-06.  
  **Happened** 2022-10-06, 30 days later: GOBERNACIÓN DE BOYACÁ, ADQUISICIÓN DE UNA CÁMARA FOTOGRÁFICA CON SUS ACCESORIOS PARA LA PRESTACIÓN AL SECTOR EDUCATIVO EN LA PLANTA CENTRAL DE LA SECRETARÍA DE EDUCACIÓN DEL DEPARTAMENTO BOYACÁ. [secop2:CO1.REQ.3456429](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.3373135)
- **Saw** 2022-09-16: Gobernación de Boyacá, DESARROLLO DE ESTRATEGIAS PEDAGÓGICAS PARA EL FORTALECIMIENTO SOCIOEMOCIONAL DE LAS FAMILIAS Y SUS INTEGRANTES EN EL DEPARTAMENTO DE BOYACÁ (CO-BPIN-2022004150078). [source](https://www.datos.gov.co/resource/p2au-rceu.json?c_digobpin=2022-00415-0078)  
  **Predicted** If a project is filed in the Boyaca department project bank under a BPIN code, expect a competitive SECOP II process tied to that BPIN within 365 days. Window closes 2023-09-16.  
  **Happened** 2022-10-04, 18 days later: GOBERNACIÓN DE BOYACÁ, SUMINISTRO DE MATERIAL AUDIO VISUAL PARA EL DESARROLLO DE LAS ESTRATEGIAS DE FAMILIA DE LA SECRETARÍA DE INTEGRACIÓN SOCIAL.. [secop2:CO1.REQ.3435121](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.3356758)
- **Saw** 2022-09-30: Gobernación de Boyacá, FORTALECIMIENTO DE LAS INSTANCIAS Y ESPACIOS DE PARTICIPACIÓN DE LOS GRUPOS VULNERABLES DEL DEPARTAMENTO DE BOYACÁ (CO-BPIN-2022004150095). [source](https://www.datos.gov.co/resource/p2au-rceu.json?c_digobpin=2022-00415-0095)  
  **Predicted** If a project is filed in the Boyaca department project bank under a BPIN code, expect a competitive SECOP II process tied to that BPIN within 365 days. Window closes 2023-09-30.  
  **Happened** 2022-10-12, 12 days later: GOBERNACIÓN DE BOYACÁ, PRESTACIÓN SERVICIOS LOGÍSTICOS PARA EL DESARROLLO DE LA MESA DE PARTICIPACIÓN Y ENCUENTRO DEPARTAMENTAL DE COMISARIOS 2022. [secop2:CO1.REQ.3479604](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.3396530)
- **Saw** 2022-09-30: Gobernación de Boyacá, FORTALECIMIENTO DE LAS EXPRESIONES ARTISTICAS, MANIFESTACIONES CULTURALES Y REDES DE SERVICIOS CULTURALES EN EL AÑO 2022 EN EL DEPARTAMENTO DE BOYACA (CO-BPIN-2022004150097). [source](https://www.datos.gov.co/resource/p2au-rceu.json?c_digobpin=2022-00415-0097)  
  **Predicted** If a project is filed in the Boyaca department project bank under a BPIN code, expect a competitive SECOP II process tied to that BPIN within 365 days. Window closes 2023-09-30.  
  **Happened** 2022-10-03, 3 days later: GOBERNACIÓN DE BOYACÁ, ADQUISICIÓN DE CHALECOS DISTINTIVOS PARA LOS INTEGRANTES DE LOS ESPACIOS DE PARTICIPACIÓN DEL SISTEMA DEPARTAMENTAL DE CULTURA.. [secop2:CO1.REQ.3434823](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.3354269)
- **Saw** 2022-10-15: Gobernación de Boyacá, ADQUISICIÓN DE ELEMENTOS DE APOYO PARA LA SUB-DIRECCIÓN DE GESTIÓN DOCUMENTAL EN EL AÑO 2022 PARA LA CORRECTA CONSERVACIÓN DE ARCHIVOS DE LA GOBERNACIÓN DE BOYACÁ (CO-BPIN-2022004150112). [source](https://www.datos.gov.co/resource/p2au-rceu.json?c_digobpin=2022-00415-0112)  
  **Predicted** If a project is filed in the Boyaca department project bank under a BPIN code, expect a competitive SECOP II process tied to that BPIN within 365 days. Window closes 2023-10-15.  
  **Happened** 2022-10-24, 9 days later: GOBERNACIÓN DE BOYACÁ, ADQUISICIÓN DE EQUIPOS TÉCNICOS; TECNOLÓGICOS E INSUMOS PARA EL FORTALECIMIENTO; DE LA CONSERVACIÓN Y MEJORA DE LA GESTIÓN DOCUMENTAL DE LA GOBERNACIÓN DE BOYACÁ (Presentación de oferta). [secop2:CO1.REQ.3523787](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.3438195)

Signals with no tender (false alarms): 2022-06-14 Gobernación de Boyacá (CO-BPIN-2022004150043); 2022-09-06 Gobernación de Boyacá (CO-BPIN-2022004150074); 2022-10-01 Gobernación de Boyacá (CO-BPIN-2022004150098).
Tenders with no signal (misses): [secop2:CO1.REQ.5206723](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.5105566) 2023-10-26; [secop2:CO1.REQ.5103166](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.5003054) 2023-09-27; [secop2:CO1.REQ.4885086](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.4785988) 2023-07-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-06-13 to 2023-10-27; plus lab/corpus_extra/w4ca-co-bpin.jsonl (158 tenders). Thresholds: lab/bench.py, top of file.

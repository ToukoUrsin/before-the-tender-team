# PROVEN: Colombia: annual purchase plan line then its process, construction lines

**Idea.** Sector cut of w4pw-co-paa-line-link: lines whose first UNSPSC code is in segment 72/30/95.
**Rule.** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect the SECOP II procurement process created from that very line (open call or special-regime process, not a direct contract) within 270 days of the plan's publication.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** SECOP II Plan Anual de Adquisiciones, line detail (datos.gov.co dataset 9sue-ezhx, CC BY-SA 4.0) + plan headers (b6m4-qgqv)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 720 in the file, 651 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 23%: 150 of 651 (95% interval 20% to 26%) |
| Baseline 1: same organisations, random days away from the signal's own window | 87% (organisation level; after the signal: 86%; n=641) |
| Baseline 2: matched organisations without the signal | 88% (187 control organisations) |
| Same organisations, same length of time just before the signal | 88% |
| Lift over random days | 0.99 (95% interval 0.95 to 1.03) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 0.98 (95% interval 0.94 to 1.02) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 15 of 180 codes ever seen in a notice |
| Lead time (signal to tender) | median 80.0 days; middle half 9.0 to 186.5; 60% at least 30 days ahead (n=150) |
| Real tenders in scope | 3313; caught 478 (14%); missed 2835 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: which plan lines count, by planned month
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["planned for a later month"] | 274 | 15% (40) | 2.5% (83 of 3313) | 0.96 |
| balanced | ["planned for a later month", "planned for the publication month or earlier"] | 651 | 23% (150) | 14% (478 of 3313) | 0.99 |
| wide | ["planned for a later month", "planned for the publication month or earlier", "no month stated"] | 720 | 21% (154) | 15% (483 of 3313) | 0.99 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 651 scoreable signals (need 30)
- PASS **hit rate**: 23%, 95% interval 20% to 26% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 15 of 180 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 0.99 (95% interval 0.95 to 1.03) over a baseline of 87%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 2.8% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 80.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-31: before 23% (118 of 518), after 24% (32 of 133)

## Leakage
- Signals with any linked tender: 180. Tender on or before the signal (and none after): 5. Same procedure as the signal: 0. Share not ahead: 2.8%.
- Hits inside 7 days: 22 (15%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 180; already in a notice on or before the signal date: 15; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2026-01-31: before 23% (118 of 518), after 24% (32 of 133). Holds.

## Organisations
- 227 organisations in the signals, 224 found as buyers in the corpus (223 exact name, 0 by name inside name, 1 by key words, 0 by national id); 3 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-01-19: EMPRESA SOCIAL DEL ESTADO HOSPITAL SAN RAFAEL.* [704115484], OBRA PUBLICA; ARQUITECTURA; ESTUDIOS Y DISEÑOS | UNSPSC 72121403;80101600;80111617;80111618;81101500 | planned Enero 2026 | No Definido (MARKETPLACECO1661174927). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1661174927)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect the SECOP II procurement process created from that very line (open call or special-regime process, not a direct contract) within 270 days of the plan's publication. Window closes 2026-10-16.  
  **Happened** 2026-04-08, 79 days later: EMPRESA SOCIAL DEL ESTADO HOSPITAL SAN RAFAEL.* [704115484], INTERVENTORIA TECNICA; ADMINISTRATIVA; LEGAL Y FINANCIERA. [secop2:CO1.NTC.10187495](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10187495)
- **Saw** 2026-01-21: CIAC S.A. [703155960], ADECUACION Y CAMBIO DE BAÑOS DE LAS AREAS DE CIAC BOGOTA | UNSPSC 72103300 | planned Enero 2026 | No Definido (MARKETPLACECO1661801882). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1661801882)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect the SECOP II procurement process created from that very line (open call or special-regime process, not a direct contract) within 270 days of the plan's publication. Window closes 2026-10-18.  
  **Happened** 2026-09-28, 250 days later: CIAC S.A. [703155960], OBRA CIVIL SERVICIO DE ADECUACIÓN Y CAMBIO DE BAÑOS DE LAS AREAS DE CIAC BOGOTÁ.. [secop2:CO1.NTC.10966778](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10966778)
- **Saw** 2026-01-27: EMPUSILVANIA SA ESP [718677875], MANTENIMIENTO PREVENTIVO Y CORRECTIVO DEL PARQUE AUTOMOTOR DE EMPUSILVANIA SA ESP | UNSPSC 95122401 | planned Febrero 2026 | CONTRATACION REGIMEN ESPECIAL (MARKETPLACECO1664284743). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1664284743)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect the SECOP II procurement process created from that very line (open call or special-regime process, not a direct contract) within 270 days of the plan's publication. Window closes 2026-10-24.  
  **Happened** 2026-02-05, 9 days later: EMPUSILVANIA SA ESP [718677875], PRESTACIÓN DE SERVICIO PARA EL MANTENIMIENTO PREVENTIVO; CORRECTIVO; CAMBIO DE ACEITES; LUBRICANTES; GRASAS; LAVADO Y ENGRASE INCLUYENDO EL SERVICIO DE MONTALLANTAS DE LOS VEHÍCULO. [secop2:CO1.NTC.9982391](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.9982391)
- **Saw** 2026-01-31: CENTRO EDUCATIVO RURAL EL CARMIN [718362510], RECURSOS DEL BALANCE: INFRAESTRUCTURA | UNSPSC 72101500;72103300 | planned Enero 2026 | No Definido (MARKETPLACECO1668076656). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1668076656)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect the SECOP II procurement process created from that very line (open call or special-regime process, not a direct contract) within 270 days of the plan's publication. Window closes 2026-10-28.  
  **Happened** 2026-02-04, 4 days later: CENTRO EDUCATIVO RURAL EL CARMIN [718362510], TECNOCIV M&S SAS. [secop2:CO1.NTC.9980346](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.9980346)
- **Saw** 2026-02-02: INSTITUCION EDUCATIVA INSTITUTO TECNICO PATIOS CENTRO N 2 [717929442], MANTENIMIENTO Y ADECUACION DE LA PLANTA FISICA DE LAS SEDES EDUCATIVAS: INSTALACIONES ELECTRICAS; INSTALACIONES SANITARIAS; CAMBIO DE BOMBIL | UNSPSC 72102900;72103300 | planned Febrero 2026 | No Definido (MARKETPLACECO1668408637). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1668408637)  
  **Predicted** If a Colombian body's annual purchase plan, published by the end of February and not revised since, lists a line of COP 100 million or more, expect the SECOP II procurement process created from that very line (open call or special-regime process, not a direct contract) within 270 days of the plan's publication. Window closes 2026-10-30.  
  **Happened** 2026-08-03, 182 days later: INSTITUCION EDUCATIVA INSTITUTO TECNICO PATIOS CENTRO N 2 [717929442], MANTENIMIENTO DE INFRAESTRUCTURA EDUCATIVA. [secop2:CO1.NTC.10635937](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10635937)

Signals with no tender (false alarms): 2025-12-02 UNIVERSIDAD DE CALDAS. [717864078] (MARKETPLACECO1647275927); 2026-01-29 EMPRESA DE SERVICIOS PUBLICOS DE TENJO SA ESP [704019751] (MARKETPLACECO1665993995); 2026-01-31 MUNICIPIO DE ZARAGOZA [702573098] (MARKETPLACECO1667878363).
Tenders with no signal (misses): [secop2:CO1.NTC.11277318](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11277318) 2026-11-25; [secop2:CO1.NTC.11277544](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11277544) 2026-11-25; [secop2:CO1.NTC.11278079](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11278079) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-25; plus lab/corpus_extra/w4pw-co-secop2-processes.jsonl (445361 tenders). Thresholds: lab/bench.py, top of file.

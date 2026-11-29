# PARTIAL: Colombia: annual purchase plan line, then a process of the same body in the same UNSPSC family around the planned month

**Idea.** The plan line names the buyer, the product family and the month; no link field needed.
**Rule.** If a Colombian body's frozen annual purchase plan lists a line of COP 100 million or more with a planned start month, expect a SECOP II process (open call or special-regime process) from the same body in the same UNSPSC family (first 4 digits) between 30 days before and 60 days after the first day of that month.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** SECOP II Plan Anual de Adquisiciones, line detail (datos.gov.co dataset 9sue-ezhx, CC BY-SA 4.0) + plan headers (b6m4-qgqv)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.24 (95% interval 1.21 to 1.28) over a baseline of 38%; need 1.5 with the lower end above 1.2); fails: lead time (median 8.0 days (need 30))

| | |
|---|---|
| Signals | 12234 in the file, 11859 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 47%: 5548 of 11859 (95% interval 46% to 48%) |
| Baseline 1: same organisations, random days away from the signal's own window | 38% (organisation level; after the signal: 47%; n=11858) |
| Baseline 2: matched organisations without the signal | 19% (47 control organisations) |
| Same organisations, same length of time just before the signal | 49% |
| Lift over random days | 1.24 (95% interval 1.21 to 1.28) |
| Lift over matched organisations | 2.49 (95% interval 2.39 to 2.60) |
| Lead time (signal to tender) | median 8.0 days; middle half 3.0 to 24.0; 20% at least 30 days ahead (n=5548) |
| Real tenders in scope | 378035; caught 31605 (8.4%); missed 346430 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how far from the planned month the process may fall
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [0, 31] | 11909 | 23% (2682) | 2.5% (9402 of 378035) | 1.34 |
| balanced | 60 | 11859 | 47% (5548) | 8.4% (31605 of 378035) | 1.24 |
| wide | [-60, 120] | 11749 | 57% (6739) | 15% (55655 of 378035) | 1.10 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 11859 scoreable signals (need 30)
- PASS **hit rate**: 47%, 95% interval 46% to 48% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.24 (95% interval 1.21 to 1.28) over a baseline of 38%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.49 (95% interval 2.39 to 2.60) over a baseline of 19%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 8.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-29: before 47% (4056 of 8617), after 46% (1492 of 3242)

## Leakage
- Signals with any linked tender: 7486. Tender on or before the signal (and none after): 586. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2170 (39%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-01-29: before 47% (4056 of 8617), after 46% (1492 of 3242). Holds.

## Organisations
- 713 organisations in the signals, 698 found as buyers in the corpus (692 exact name, 0 by name inside name, 6 by key words, 0 by national id); 15 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-02-01: UNIVERSIDAD DEL TOLIMA [703158170], MUEBLES; MOBILIARIO Y DECORACION | UNSPSC 56121000;56121300;56121400;56122000 | planned Marzo 2025 | No Definido (MARKETPLACECO1549865475). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1549865475)  
  **Predicted** If a Colombian body's frozen annual purchase plan lists a line of COP 100 million or more with a planned start month, expect a SECOP II process (open call or special-regime process) from the same body in the same UNSPSC family (first 4 digits) between 30 days before and 60 days after the first day of that month. Window closes 2025-04-30.  
  **Happened** 2025-04-09, 67 days later: UNIVERSIDAD DEL TOLIMA [703158170], Mantenimiento de muebles utilizados para actividades académicas e investigativas ubicados en el bloque 33. [secop2:CO1.NTC.7976257](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.7976257)
- **Saw** 2026-01-02: E.S.E. HOSPITAL FRAY LUIS DE LEON [704356708], ACTIVIDADES DE FACTURACION VALIDACION Y RADICACION DE ACCIDENTES DE TRANSITO ANTE LA SUBCUENTA DE SEGUROS DE RIESGO CATASTROFICO Y ACCIDENTE | UNSPSC 84111506 | planned Enero 2026 | CONTRATACION DIRECTA (MARKETPLACECO1657107828). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1657107828)  
  **Predicted** If a Colombian body's frozen annual purchase plan lists a line of COP 100 million or more with a planned start month, expect a SECOP II process (open call or special-regime process) from the same body in the same UNSPSC family (first 4 digits) between 30 days before and 60 days after the first day of that month. Window closes 2026-03-02.  
  **Happened** 2026-01-10, 8 days later: E.S.E. HOSPITAL FRAY LUIS DE LEON [704356708], PRESTACION DE SERVICIOS Y APOYO A LA GESTION. [secop2:CO1.NTC.9454242](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.9454242)
- **Saw** 2026-01-27: UNIVERSIDAD MILITAR NUEVA GRANADA** [701723561], PSICOEDUCAR Y CAPACITAR A 3240 PERSONAS PERTENECIENTES A LA COMUNIDAD NEOGRANADINA; ESPECIALMENTE EN TEMAS DE INCLUSION A PARTIR DEL RESPETO | UNSPSC 90101600 | planned Enero 2026 | CONTRATACION REGIMEN ESPECIAL (MARKETPLACECO1664758944). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1664758944)  
  **Predicted** If a Colombian body's frozen annual purchase plan lists a line of COP 100 million or more with a planned start month, expect a SECOP II process (open call or special-regime process) from the same body in the same UNSPSC family (first 4 digits) between 30 days before and 60 days after the first day of that month. Window closes 2026-03-02.  
  **Happened** 2026-01-30, 3 days later: UNIVERSIDAD MILITAR NUEVA GRANADA** [701723561], PRESTAR EL SERVICIO DE CATERING PARA LAS DIFERENTES ACTIVIDADES ACADÉMICO  ADMINISTRATIVAS; DE CONFORMIDAD A LAS NECESIDADES Y ESPECIFICACIONES TÉCNICAS ESTABLECIDAS POR LA UNIVERS. [secop2:CO1.NTC.9931650](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.9931650)
- **Saw** 2026-01-27: UNIVERSIDAD MILITAR NUEVA GRANADA** [701723561], CONTRATACION DE DOCENTES PARA LA AMPLIACION DE COBERTURA | UNSPSC 80111600 | planned Enero 2026 | CONTRATACION REGIMEN ESPECIAL (MARKETPLACECO1664760682). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1664760682)  
  **Predicted** If a Colombian body's frozen annual purchase plan lists a line of COP 100 million or more with a planned start month, expect a SECOP II process (open call or special-regime process) from the same body in the same UNSPSC family (first 4 digits) between 30 days before and 60 days after the first day of that month. Window closes 2026-03-02.  
  **Happened** 2026-01-28, 1 days later: UNIVERSIDAD MILITAR NUEVA GRANADA** [701723561], El Contratista se compromete con la Universidad Militar Nueva Granada a prestar por sus propios medios; con plena autonomía; sus servicios tecnicos de apoyo a la sección de presupu. [secop2:CO1.NTC.9837613](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.9837613)
- **Saw** 2026-01-30: ESE METROSALUD [704755099], DISEÑO E IMPLEMENTACION DEL MODELO DE PRESTACION DE LOS SERVICIOS DE SALUD | UNSPSC 85101601;85122101;85122001 | planned Enero 2026 | CONTRATACION REGIMEN ESPECIAL (MARKETPLACECO1667147592). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1667147592)  
  **Predicted** If a Colombian body's frozen annual purchase plan lists a line of COP 100 million or more with a planned start month, expect a SECOP II process (open call or special-regime process) from the same body in the same UNSPSC family (first 4 digits) between 30 days before and 60 days after the first day of that month. Window closes 2026-03-02.  
  **Happened** 2026-02-23, 24 days later: ESE METROSALUD [704755099], CORE O.S. [secop2:CO1.NTC.10059319](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10059319)

Signals with no tender (false alarms): 2025-01-01 ESE HOSPITAL SANTA TERESA DE JESUS DE AVILA [713879740] (MARKETPLACECO1535790498); 2025-02-01 CESAR ESE HOSPITAL REGIONAL SAN ANDRES - CHIRIGUANA [710377185] (MARKETPLACECO1549799376); 2026-01-29 INSTITUCION EDUCATIVA TECNICA DE COMERCIO VIRGINIA GOMEZ [721391738] (MARKETPLACECO1666036330).
Tenders with no signal (misses): [secop2:CO1.NTC.11277318](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11277318) 2026-11-25; [secop2:CO1.NTC.11277321](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11277321) 2026-11-25; [secop2:CO1.NTC.11277326](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11277326) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-25; plus lab/corpus_extra/w4pw-co-secop2-processes.jsonl (445361 tenders). Thresholds: lab/bench.py, top of file.

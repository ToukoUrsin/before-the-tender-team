# PARTIAL: Colombia: plan line then same body + same UNSPSC family around the planned month, other lines

**Idea.** Sector cut of w4pw-co-paa-org-unspsc.
**Rule.** If a Colombian body's frozen annual purchase plan lists a line of COP 100 million or more with a planned start month, expect a SECOP II process (open call or special-regime process) from the same body in the same UNSPSC family (first 4 digits) between 30 days before and 60 days after the first day of that month.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** SECOP II Plan Anual de Adquisiciones, line detail (datos.gov.co dataset 9sue-ezhx, CC BY-SA 4.0) + plan headers (b6m4-qgqv)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.26 (95% interval 1.22 to 1.31) over a baseline of 40%; need 1.5 with the lower end above 1.2); fails: lead time (median 7.0 days (need 30))

| | |
|---|---|
| Signals | 8490 in the file, 8223 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 50%: 4134 of 8223 (95% interval 49% to 51%) |
| Baseline 1: same organisations, random days away from the signal's own window | 40% (organisation level; after the signal: 50%; n=8223) |
| Baseline 2: matched organisations without the signal | 19% (129 control organisations) |
| Same organisations, same length of time just before the signal | 51% |
| Lift over random days | 1.26 (95% interval 1.22 to 1.31) |
| Lift over matched organisations | 2.66 (95% interval 2.53 to 2.79) |
| Lead time (signal to tender) | median 7.0 days; middle half 3.0 to 20.0; 17% at least 30 days ahead (n=4134) |
| Real tenders in scope | 365545; caught 25220 (6.9%); missed 340325 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how far from the planned month the process may fall
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [0, 31] | 8258 | 24% (2004) | 2.0% (7307 of 365545) | 1.41 |
| balanced | 60 | 8223 | 50% (4134) | 6.9% (25220 of 365545) | 1.26 |
| wide | [-60, 120] | 8163 | 59% (4845) | 12% (45533 of 365545) | 1.09 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 8223 scoreable signals (need 30)
- PASS **hit rate**: 50%, 95% interval 49% to 51% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.26 (95% interval 1.22 to 1.31) over a baseline of 40%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.66 (95% interval 2.53 to 2.79) over a baseline of 19%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 7.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-29: before 50% (3023 of 6011), after 50% (1111 of 2212)

## Leakage
- Signals with any linked tender: 5311. Tender on or before the signal (and none after): 368. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1726 (42%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-01-29: before 50% (3023 of 6011), after 50% (1111 of 2212). Holds.

## Organisations
- 627 organisations in the signals, 613 found as buyers in the corpus (609 exact name, 0 by name inside name, 4 by key words, 0 by national id); 14 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-24: SOCIEDAD TEQUENDAMA S.A. [700648108], DECORACIONES HABITACIONES Y PLANES ESPECIALES | UNSPSC 80111623 | planned Enero 2025 | CONTRATACION REGIMEN ESPECIAL (MARKETPLACECO1541317939). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1541317939)  
  **Predicted** If a Colombian body's frozen annual purchase plan lists a line of COP 100 million or more with a planned start month, expect a SECOP II process (open call or special-regime process) from the same body in the same UNSPSC family (first 4 digits) between 30 days before and 60 days after the first day of that month. Window closes 2025-03-02.  
  **Happened** 2025-02-13, 20 days later: SOCIEDAD TEQUENDAMA S.A. [700648108], RE-CTPSL-050-2024. [secop2:CO1.NTC.7620311](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.7620311)
- **Saw** 2025-01-29: Desarrollo Institucional - Alcaldía de Tuluá [712856400], PRESTACION SERVICIOS PROFESIONALES; TECNICOS Y/O DE APOYO A LA GESTION INTEGRAL PARA LOS PROCESOS OPERATIVOS Y FUNCIONALES EN EL DESARROLLO  | UNSPSC 93141500;93141506 | planned Febrero 2025 | CONTRATACION DIRECTA (MARKETPLACECO1542787078). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1542787078)  
  **Predicted** If a Colombian body's frozen annual purchase plan lists a line of COP 100 million or more with a planned start month, expect a SECOP II process (open call or special-regime process) from the same body in the same UNSPSC family (first 4 digits) between 30 days before and 60 days after the first day of that month. Window closes 2025-04-02.  
  **Happened** 2025-03-26, 56 days later: Desarrollo Institucional - Alcaldía de Tuluá [712856400], Proceso de minima cuantia 240.20.5.023-2025. [secop2:CO1.NTC.7897743](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.7897743)
- **Saw** 2026-01-27: UNIVERSIDAD MILITAR NUEVA GRANADA** [701723561], REVISION A LOS REQUERIMIENTOS PREVIOS AL ANEXO TECNICO ( COTIZACION; CARACTERISTICAS TECNICAS) Y SUPERVISION Y EJECUCION DE LAS ORDENES | UNSPSC 90101600 | planned Enero 2026 | CONTRATACION REGIMEN ESPECIAL (MARKETPLACECO1664758298). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1664758298)  
  **Predicted** If a Colombian body's frozen annual purchase plan lists a line of COP 100 million or more with a planned start month, expect a SECOP II process (open call or special-regime process) from the same body in the same UNSPSC family (first 4 digits) between 30 days before and 60 days after the first day of that month. Window closes 2026-03-02.  
  **Happened** 2026-01-30, 3 days later: UNIVERSIDAD MILITAR NUEVA GRANADA** [701723561], Contratar la prestación del servicio de catering y suministro de refrigerios para las actividades institucionales de la Dirección Administrativa y la Vicerrectoría Campus Nueva Gra. [secop2:CO1.NTC.9926985](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.9926985)
- **Saw** 2026-01-28: E.S.E. HOSPITAL LOCAL DE ZONA BANANERA [704356336], CONTRATAR SERVICIOS PERSONALES COMO PROMOTOR DE SALUD DENTRO DEL PROGRAMA DE EQUIPOS BASICOS EN SALUD | UNSPSC 80111600 | planned Enero 2026 | CONTRATACION DIRECTA (MARKETPLACECO1665031337). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1665031337)  
  **Predicted** If a Colombian body's frozen annual purchase plan lists a line of COP 100 million or more with a planned start month, expect a SECOP II process (open call or special-regime process) from the same body in the same UNSPSC family (first 4 digits) between 30 days before and 60 days after the first day of that month. Window closes 2026-03-02.  
  **Happened** 2026-01-29, 1 days later: E.S.E. HOSPITAL LOCAL DE ZONA BANANERA [704356336], orden por prestacion de servicios. [secop2:CO1.NTC.9877020](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.9877020)
- **Saw** 2026-01-30: POSITIVA S.A [701350050], C75172026-TIPO DE INFORMACION PUBLICA CLASIFICADA-EL CONTRATISTA; SE COMPROMETE CON POSITIVA COMPAÑIA DE SEGUROS SA; A LA PRESTACION DE SERV | UNSPSC 93141808 | planned Enero 2026 | CONTRATACION REGIMEN ESPECIAL (MARKETPLACECO1667592631). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1667592631)  
  **Predicted** If a Colombian body's frozen annual purchase plan lists a line of COP 100 million or more with a planned start month, expect a SECOP II process (open call or special-regime process) from the same body in the same UNSPSC family (first 4 digits) between 30 days before and 60 days after the first day of that month. Window closes 2026-03-02.  
  **Happened** 2026-02-06, 7 days later: POSITIVA S.A [701350050], INVERSIONES Y SOLUCIONES PENTAGONO SAS. [secop2:CO1.NTC.9995600](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.9995600)

Signals with no tender (false alarms): 2025-01-01 ESE HOSPITAL SANTA TERESA DE JESUS DE AVILA [713879740] (MARKETPLACECO1535790498); 2025-02-01 ALCALDIA DE CAUCASIA [703757179] (MARKETPLACECO1549815569); 2026-01-29 INSTITUCION EDUCATIVA DEPARTAMENTAL NATANIA [718408404] (MARKETPLACECO1666117804).
Tenders with no signal (misses): [secop2:CO1.NTC.11277318](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11277318) 2026-11-25; [secop2:CO1.NTC.11277321](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11277321) 2026-11-25; [secop2:CO1.NTC.11277326](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11277326) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-25; plus lab/corpus_extra/w4pw-co-secop2-processes.jsonl (445361 tenders). Thresholds: lab/bench.py, top of file.

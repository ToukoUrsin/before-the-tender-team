# DEAD: Colombia: plan line then same body + same UNSPSC family around the planned month, medical lines

**Idea.** Sector cut of w4pw-co-paa-org-unspsc.
**Rule.** If a Colombian body's frozen annual purchase plan lists a line of COP 100 million or more with a planned start month, expect a SECOP II process (open call or special-regime process) from the same body in the same UNSPSC family (first 4 digits) between 30 days before and 60 days after the first day of that month.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** SECOP II Plan Anual de Adquisiciones, line detail (datos.gov.co dataset 9sue-ezhx, CC BY-SA 4.0) + plan headers (b6m4-qgqv)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.10, interval 0.86 to 1.41, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 417 in the file, 395 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 25%: 100 of 395 (95% interval 21% to 30%) |
| Baseline 1: same organisations, random days away from the signal's own window | 23% (organisation level; after the signal: 25%; n=395) |
| Baseline 2: matched organisations without the signal | 12% (128 control organisations) |
| Same organisations, same length of time just before the signal | 41% |
| Lift over random days | 1.10 (95% interval 0.86 to 1.41) |
| Lift over matched organisations | 2.12 (95% interval 1.55 to 2.92) |
| Lead time (signal to tender) | median 19.0 days; middle half 10.0 to 34.0; 32% at least 30 days ahead (n=100) |
| Real tenders in scope | 10419; caught 253 (2.4%); missed 10166 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how far from the planned month the process may fall
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [0, 31] | 397 | 12% (47) | 0.5% (51 of 10419) | 1.29 |
| balanced | 60 | 395 | 25% (100) | 2.4% (253 of 10419) | 1.10 |
| wide | [-60, 120] | 391 | 39% (151) | 7.0% (733 of 10419) | 1.07 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 395 scoreable signals (need 30)
- PASS **hit rate**: 25%, 95% interval 21% to 30% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.10 (95% interval 0.86 to 1.41) over a baseline of 23%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.12 (95% interval 1.55 to 2.92) over a baseline of 12%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 19.0 days (need 30)
- FAIL **holds after the cut date**: cut 2026-01-28: before 28% (77 of 278), after 20% (23 of 117)

## Leakage
- Signals with any linked tender: 202. Tender on or before the signal (and none after): 47. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 18 (18%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-01-28: before 28% (77 of 278), after 20% (23 of 117). Does not hold.

## Organisations
- 135 organisations in the signals, 132 found as buyers in the corpus (131 exact name, 0 by name inside name, 1 by key words, 0 by national id); 3 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-02: E.S.E CLINICA MATERNIDAD RAFAEL CALVO C. [704441476], DISPOSITIVOS O ACCESORIOS UTERINOS | UNSPSC 42143102 | planned Enero 2025 | CONTRATACION DIRECTA (MARKETPLACECO1535966717). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1535966717)  
  **Predicted** If a Colombian body's frozen annual purchase plan lists a line of COP 100 million or more with a planned start month, expect a SECOP II process (open call or special-regime process) from the same body in the same UNSPSC family (first 4 digits) between 30 days before and 60 days after the first day of that month. Window closes 2025-03-02.  
  **Happened** 2025-02-27, 56 days later: E.S.E CLINICA MATERNIDAD RAFAEL CALVO C. [704441476], GESTION PHARMA SAS. [secop2:CO1.NTC.7733576](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.7733576)
- **Saw** 2026-01-05: EMPRESA SOCIAL DEL ESTADO HOSPITAL SAN ANTONIO DE CISNEROS [703647123], MATERIAL LABORATORIO | UNSPSC 42142600;42142601;42142602;42142603;42142604 | planned Enero 2026 | CONTRATACION DIRECTA (MARKETPLACECO1657303585). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1657303585)  
  **Predicted** If a Colombian body's frozen annual purchase plan lists a line of COP 100 million or more with a planned start month, expect a SECOP II process (open call or special-regime process) from the same body in the same UNSPSC family (first 4 digits) between 30 days before and 60 days after the first day of that month. Window closes 2026-03-02.  
  **Happened** 2026-01-15, 10 days later: EMPRESA SOCIAL DEL ESTADO HOSPITAL SAN ANTONIO DE CISNEROS [703647123], CONTRATO SUMINISTRO MATERIAL DE LABORATORIO. [secop2:CO1.NTC.9548804](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.9548804)
- **Saw** 2026-01-15: ESE HOSPITAL DEPARTAMENTAL SAN ANTONIO DE PITALITO HUILA [700562036], ANCLAJE SIN NUDO KNOTLESS PEEK/PEEK; 45MM X 20MM TITANIO ELEMENT ORTHOPEDICS SAS DPM | UNSPSC 42321500 | planned Febrero 2026 | CONTRATACION REGIMEN ESPECIAL (MARKETPLACECO1659802777). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1659802777)  
  **Predicted** If a Colombian body's frozen annual purchase plan lists a line of COP 100 million or more with a planned start month, expect a SECOP II process (open call or special-regime process) from the same body in the same UNSPSC family (first 4 digits) between 30 days before and 60 days after the first day of that month. Window closes 2026-04-02.  
  **Happened** 2026-02-03, 19 days later: ESE HOSPITAL DEPARTAMENTAL SAN RAFAEL [702598335], SUMINISTRO. [secop2:CO1.NTC.9962067](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.9962067)
- **Saw** 2026-01-15: ESE HOSPITAL DEPARTAMENTAL SAN ANTONIO DE PITALITO HUILA [700562036], COTONOIDES-SURGICAL CODMAN 13CM X13CM | UNSPSC 42294205 | planned Enero 2026 | CONTRATACION REGIMEN ESPECIAL (MARKETPLACECO1659804966). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1659804966)  
  **Predicted** If a Colombian body's frozen annual purchase plan lists a line of COP 100 million or more with a planned start month, expect a SECOP II process (open call or special-regime process) from the same body in the same UNSPSC family (first 4 digits) between 30 days before and 60 days after the first day of that month. Window closes 2026-03-02.  
  **Happened** 2026-02-18, 34 days later: ESE HOSPITAL DEPARTAMENTAL SAN CAYETANO [702645888], SUMINISTRO DE INSUMOS MEDICOS QUIRURGICOS. [secop2:CO1.NTC.10044996](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10044996)
- **Saw** 2026-01-19: ESE HOSPITAL SAN JOSE [703898163], OXIGENADORES DE PERFUSION O ACCESORIOS | UNSPSC 42294713;80131502 | planned Enero 2026 | CONTRATACION DIRECTA (MARKETPLACECO1661203791). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1661203791)  
  **Predicted** If a Colombian body's frozen annual purchase plan lists a line of COP 100 million or more with a planned start month, expect a SECOP II process (open call or special-regime process) from the same body in the same UNSPSC family (first 4 digits) between 30 days before and 60 days after the first day of that month. Window closes 2026-03-02.  
  **Happened** 2026-01-23, 4 days later: ESE HOSPITAL SAN JOSE [703898163], OXIGENO MEDICINAL HOSPITALARIO Y OXIGENO MEDICINAL VIA CONCENTRADOR; DE ACCUERDO A UN REQUERIMIENTO U ORDEN DE PEDIDO REALIZADA. [secop2:CO1.NTC.9720281](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.9720281)

Signals with no tender (false alarms): 2025-01-01 ESE HOSPITAL SANTA TERESA DE JESUS DE AVILA [713879740] (MARKETPLACECO1535790548); 2025-02-01 ESE SAMUEL VILLANUEVA VALEST 12 [701675670] (MARKETPLACECO1549808710); 2026-01-27 ESEHLCR [710808767] (MARKETPLACECO1664282245).
Tenders with no signal (misses): [secop2:CO1.NTC.11277532](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11277532) 2026-11-25; [secop2:CO1.NTC.11277549](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11277549) 2026-11-25; [secop2:CO1.NTC.11277669](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11277669) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-25; plus lab/corpus_extra/w4pw-co-secop2-processes.jsonl (445361 tenders). Thresholds: lab/bench.py, top of file.

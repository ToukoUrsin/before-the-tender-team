# PARTIAL: Colombia: plan line then same body + same UNSPSC family around the planned month, energy lines

**Idea.** Sector cut of w4pw-co-paa-org-unspsc.
**Rule.** If a Colombian body's frozen annual purchase plan lists a line of COP 100 million or more with a planned start month, expect a SECOP II process (open call or special-regime process) from the same body in the same UNSPSC family (first 4 digits) between 30 days before and 60 days after the first day of that month.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** SECOP II Plan Anual de Adquisiciones, line detail (datos.gov.co dataset 9sue-ezhx, CC BY-SA 4.0) + plan headers (b6m4-qgqv)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.53 (95% interval 1.15 to 2.05) over a baseline of 22%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.26 (95% interval 0.97 to 1.65) over a baseline of 26%; need 1.5 with the lower end above 1.2); fails: lead time (median 9.0 days (need 30))

| | |
|---|---|
| Signals | 272 in the file, 259 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 33%: 86 of 259 (95% interval 28% to 39%) |
| Baseline 1: same organisations, random days away from the signal's own window | 22% (organisation level; after the signal: 33%; n=259) |
| Baseline 2: matched organisations without the signal | 26% (110 control organisations) |
| Same organisations, same length of time just before the signal | 32% |
| Lift over random days | 1.53 (95% interval 1.15 to 2.05) |
| Lift over matched organisations | 1.26 (95% interval 0.97 to 1.65) |
| Lead time (signal to tender) | median 9.0 days; middle half 4.0 to 21.0; 12% at least 30 days ahead (n=86) |
| Real tenders in scope | 2644; caught 119 (4.5%); missed 2525 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how far from the planned month the process may fall
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [0, 31] | 260 | 12% (31) | 1.7% (44 of 2644) | 1.43 |
| balanced | 60 | 259 | 33% (86) | 4.5% (119 of 2644) | 1.53 |
| wide | [-60, 120] | 258 | 44% (114) | 11% (299 of 2644) | 1.31 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 259 scoreable signals (need 30)
- PASS **hit rate**: 33%, 95% interval 28% to 39% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.53 (95% interval 1.15 to 2.05) over a baseline of 22%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.26 (95% interval 0.97 to 1.65) over a baseline of 26%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 9.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-30: before 34% (70 of 203), after 29% (16 of 56)

## Leakage
- Signals with any linked tender: 149. Tender on or before the signal (and none after): 24. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 29 (34%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-01-30: before 34% (70 of 203), after 29% (16 of 56). Holds.

## Organisations
- 137 organisations in the signals, 135 found as buyers in the corpus (134 exact name, 0 by name inside name, 1 by key words, 0 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-14: ESE HOSPITAL LOCAL DE CALAMAR [704446905], COMBUSTIBLES; GRASAS Y LUBRICANTES | UNSPSC 15101505;15101506;15121501;15121504;15121508 | planned Enero 2025 | CONTRATACION DIRECTA (MARKETPLACECO1538475398). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1538475398)  
  **Predicted** If a Colombian body's frozen annual purchase plan lists a line of COP 100 million or more with a planned start month, expect a SECOP II process (open call or special-regime process) from the same body in the same UNSPSC family (first 4 digits) between 30 days before and 60 days after the first day of that month. Window closes 2025-03-02.  
  **Happened** 2025-02-13, 30 days later: ESE HOSPITAL LOCAL DE CALAMAR [704446905], SUMINISTRO DE COMBUSTIBLE. [secop2:CO1.NTC.7617908](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.7617908)
- **Saw** 2025-02-01: ESENTTIA S.A. [719761322], COMPRAS MOTORES Y COMPONENTES | UNSPSC 26101200 | planned Enero 2025 | CONTRATACION REGIMEN ESPECIAL (MARKETPLACECO1549834706). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1549834706)  
  **Predicted** If a Colombian body's frozen annual purchase plan lists a line of COP 100 million or more with a planned start month, expect a SECOP II process (open call or special-regime process) from the same body in the same UNSPSC family (first 4 digits) between 30 days before and 60 days after the first day of that month. Window closes 2025-03-02.  
  **Happened** 2025-02-03, 2 days later: ESENTTIA S.A. [719761322], SUMINISTRO MOTOREDUCTOR RAMFE. [secop2:CO1.NTC.7526088](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.7526088)
- **Saw** 2026-01-26: GOBERNACION DEL CHOCÓ. [710188293], SUMINISTRO DE COMBUSTIBLES Y ACEITES Y GRASAS PARA EL PARQUE AUTOMOTOR DE LA GOBERNACION DEL CHOCO; Y MANTENIMIENTO Y SUMINISTRO DE REPUESTO | UNSPSC 15101506;25172503;25172504;25172800;25174800 | planned Enero 2026 | SELECCION ABREVIADA DE MENOR CUANTIA (MARKETPLACECO1663787824). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1663787824)  
  **Predicted** If a Colombian body's frozen annual purchase plan lists a line of COP 100 million or more with a planned start month, expect a SECOP II process (open call or special-regime process) from the same body in the same UNSPSC family (first 4 digits) between 30 days before and 60 days after the first day of that month. Window closes 2026-03-02.  
  **Happened** 2026-02-04, 9 days later: GOBERNACION DEL CHOCÓ. [710188293], MINIMA CUANTIA. [secop2:CO1.NTC.9976272](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.9976272)
- **Saw** 2026-01-29: MUNICIPIO DE CUBARA BOYACA [703750323], MEJORAMIENTO DE VIAS | UNSPSC 15101505;15121501;15121504;22101703;22101705 | planned Enero 2026 | SELECCION ABREVIADA DE MENOR CUANTIA (MARKETPLACECO1666412758). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1666412758)  
  **Predicted** If a Colombian body's frozen annual purchase plan lists a line of COP 100 million or more with a planned start month, expect a SECOP II process (open call or special-regime process) from the same body in the same UNSPSC family (first 4 digits) between 30 days before and 60 days after the first day of that month. Window closes 2026-03-02.  
  **Happened** 2026-02-02, 4 days later: MUNICIPIO DE CUBARA BOYACA [703750323], SUMINISTRO DE COMBUSTIBLE TIPO DIESEL (ACPM) PARA GARANTIZAR LA OPERATIVIDAD DEL BANCO DE MAQUINARIA DESTINADO AL MANTENIMIENTO DE LA RED VIAL TERCIARIA Y A LA ATENCIÓN OPORTUNA DE. [secop2:CO1.NTC.9956984](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.9956984)
- **Saw** 2026-01-29: HOSPITAL HERNANDO QUINTERO BLANCO E.S.E [720308501], CONTRATO DE SUMINISTRO DE COMBUSTIBLE (GASOLINA Y ACPM) A TRAVES DE UNA ESTACION DE SERVICIOS UBICADA EN EL MUNICIPIO DE EL PASO PARA EL PAR | UNSPSC 15101505;15101506 | planned Enero 2026 | CONTRATACION DIRECTA (MARKETPLACECO1666559783). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1666559783)  
  **Predicted** If a Colombian body's frozen annual purchase plan lists a line of COP 100 million or more with a planned start month, expect a SECOP II process (open call or special-regime process) from the same body in the same UNSPSC family (first 4 digits) between 30 days before and 60 days after the first day of that month. Window closes 2026-03-02.  
  **Happened** 2026-02-19, 21 days later: HOSPITAL HERNANDO QUINTERO BLANCO E.S.E [720308501], VERONICA ELENA GAMETH BORDETH. [secop2:CO1.NTC.10050717](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10050717)

Signals with no tender (false alarms): 2025-01-07 MUNICIPIO DE SIMIJACA1 [705239705] (MARKETPLACECO1536594869); 2025-02-05 NARIÑO - IPS MUNICIPAL DE IPIALES E.S.E. [709634349] (MARKETPLACECO1550248531); 2026-01-30 HOSPITAL CIVIL DE IPIALES - EMPRESA SOCIAL DEL ESTADO [701106957] (MARKETPLACECO1667050482).
Tenders with no signal (misses): [secop2:CO1.NTC.11278286](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11278286) 2026-11-25; [secop2:CO1.NTC.11281060](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11281060) 2026-11-25; [secop2:CO1.NTC.11281464](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11281464) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-25; plus lab/corpus_extra/w4pw-co-secop2-processes.jsonl (445361 tenders). Thresholds: lab/bench.py, top of file.

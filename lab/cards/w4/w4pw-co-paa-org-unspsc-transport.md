# PARTIAL: Colombia: plan line then same body + same UNSPSC family around the planned month, transport lines

**Idea.** Sector cut of w4pw-co-paa-org-unspsc.
**Rule.** If a Colombian body's frozen annual purchase plan lists a line of COP 100 million or more with a planned start month, expect a SECOP II process (open call or special-regime process) from the same body in the same UNSPSC family (first 4 digits) between 30 days before and 60 days after the first day of that month.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** SECOP II Plan Anual de Adquisiciones, line detail (datos.gov.co dataset 9sue-ezhx, CC BY-SA 4.0) + plan headers (b6m4-qgqv)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.43 (95% interval 1.22 to 1.67) over a baseline of 28%; need 1.5 with the lower end above 1.2); fails: lead time (median 15.0 days (need 30))

| | |
|---|---|
| Signals | 657 in the file, 646 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 39%: 255 of 646 (95% interval 36% to 43%) |
| Baseline 1: same organisations, random days away from the signal's own window | 28% (organisation level; after the signal: 39%; n=646) |
| Baseline 2: matched organisations without the signal | 21% (155 control organisations) |
| Same organisations, same length of time just before the signal | 39% |
| Lift over random days | 1.43 (95% interval 1.22 to 1.67) |
| Lift over matched organisations | 1.87 (95% interval 1.56 to 2.23) |
| Lead time (signal to tender) | median 15.0 days; middle half 8.0 to 32.0; 31% at least 30 days ahead (n=255) |
| Real tenders in scope | 10572; caught 4487 (42%); missed 6085 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how far from the planned month the process may fall
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [0, 31] | 650 | 16% (101) | 13% (1418 of 10572) | 1.25 |
| balanced | 60 | 646 | 39% (255) | 42% (4487 of 10572) | 1.43 |
| wide | [-60, 120] | 640 | 57% (367) | 62% (6517 of 10572) | 1.30 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 646 scoreable signals (need 30)
- PASS **hit rate**: 39%, 95% interval 36% to 43% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.43 (95% interval 1.22 to 1.67) over a baseline of 28%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 1.87 (95% interval 1.56 to 2.23) over a baseline of 21%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 15.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-30: before 42% (220 of 527), after 29% (35 of 119)

## Leakage
- Signals with any linked tender: 409. Tender on or before the signal (and none after): 38. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 46 (18%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-01-30: before 42% (220 of 527), after 29% (35 of 119). Holds.

## Organisations
- 246 organisations in the signals, 243 found as buyers in the corpus (239 exact name, 0 by name inside name, 4 by key words, 0 by national id); 3 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-08: EMPRESA DE SERVICIOS PÚBLICOS DOMICILIARIOS DE LA PROVINCIA DE LENGUPA [718777576], SUMINISTRO DE REPUESTOS; LLANTAS; INSUMOS; MANTENIMIENTO PREVENTIVO; CORRECTIVO Y ACCESORIOS PARA LA BUENA OPERATIVIDAD DEL VEHICULO RECOLEC | UNSPSC 78101500 | planned Enero 2025 | CONTRATACION REGIMEN ESPECIAL (CON OFERTAS) (MARKETPLACECO1536904981). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1536904981)  
  **Predicted** If a Colombian body's frozen annual purchase plan lists a line of COP 100 million or more with a planned start month, expect a SECOP II process (open call or special-regime process) from the same body in the same UNSPSC family (first 4 digits) between 30 days before and 60 days after the first day of that month. Window closes 2025-03-02.  
  **Happened** 2025-01-23, 15 days later: EMPRESA DE SERVICIOS PÚBLICOS DOMICILIARIOS DE LA PROVINCIA DE LENGUPA [718777576], CONTRATO DE SUMINISTRO. [secop2:CO1.NTC.7427364](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.7427364)
- **Saw** 2025-01-16: MUNICIPIO DE VENECIA ANTIOQUIA [704359645], PROGRAMA DE TRANSPORTE ESCOLAR PARA LOS SUSCRITOS DE DERECHO DE LAS INSTITUCIONES EDUCATIVAS | UNSPSC 78111800 | planned Enero 2025 | SELECCION ABREVIADA DE MENOR CUANTIA (MARKETPLACECO1538920172). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1538920172)  
  **Predicted** If a Colombian body's frozen annual purchase plan lists a line of COP 100 million or more with a planned start month, expect a SECOP II process (open call or special-regime process) from the same body in the same UNSPSC family (first 4 digits) between 30 days before and 60 days after the first day of that month. Window closes 2025-03-02.  
  **Happened** 2025-02-17, 32 days later: MUNICIPIO DE VENECIA ANTIOQUIA [704359645], SUMINISTRAR EL SERVICIO DE TRANSPORTE ESCOLAR PARA LOS NIÑOS; NIÑAS Y ADOLESCENTES DE LA ZONA RURAL; URBANA Y CORREGIMIENTOS HASTA LAS INSTITUCIONES EDUCATIVAS DEL MUNICIPIO DE VEN. [secop2:CO1.NTC.7655991](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.7655991)
- **Saw** 2025-01-28: EMPRESA SOCIAL DEL ESTADO HOSPITAL SAN VICENTE DE PAUL REMEDIOS [703985846], PRESTACION DE SERVICIOS DE TRANSPORTE PARA LA ESE HOSPITAL SAN VICENTE DE PAUL | UNSPSC 78111800 | planned Enero 2025 | MINIMA CUANTIA (MARKETPLACECO1542131134). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1542131134)  
  **Predicted** If a Colombian body's frozen annual purchase plan lists a line of COP 100 million or more with a planned start month, expect a SECOP II process (open call or special-regime process) from the same body in the same UNSPSC family (first 4 digits) between 30 days before and 60 days after the first day of that month. Window closes 2025-03-02.  
  **Happened** 2025-02-05, 8 days later: EMPRESA SOCIAL DEL ESTADO HOSPITAL SAN VICENTE DE PAUL REMEDIOS [703985846], BIANEY FERNANDO VALENCIA CASTAÑO. [secop2:CO1.NTC.7542734](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.7542734)
- **Saw** 2025-01-31: INDUSTRIA MILITAR [701950024], SERVICIOS DE TRANSPORTE DE PASAJEROS | UNSPSC 78111802 | planned Marzo 2025 | CONTRATACION REGIMEN ESPECIAL (MARKETPLACECO1544060991). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1544060991)  
  **Predicted** If a Colombian body's frozen annual purchase plan lists a line of COP 100 million or more with a planned start month, expect a SECOP II process (open call or special-regime process) from the same body in the same UNSPSC family (first 4 digits) between 30 days before and 60 days after the first day of that month. Window closes 2025-04-30.  
  **Happened** 2025-04-07, 66 days later: INDUSTRIA MILITAR [701950024], SUMINISTRO DE TIQUETES DE TRANSPORTE AÉREO EN RUTAS NACIONALES E INTERNACIONALES Y SERVICIOS CONEXOS. [secop2:CO1.NTC.7963898](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.7963898)
- **Saw** 2026-01-30: ESE METROSALUD [704755099], SERVICIO DE TRANSPORTE (CAMIONETA; VANS Y MICROBUSES | UNSPSC 78111800 | planned Enero 2026 | CONTRATACION REGIMEN ESPECIAL (MARKETPLACECO1667147559). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1667147559)  
  **Predicted** If a Colombian body's frozen annual purchase plan lists a line of COP 100 million or more with a planned start month, expect a SECOP II process (open call or special-regime process) from the same body in the same UNSPSC family (first 4 digits) between 30 days before and 60 days after the first day of that month. Window closes 2026-03-02.  
  **Happened** 2026-02-02, 3 days later: ESE METROSALUD [704755099], TRANSPORTE ESPECIAL NUEVO DESTINO. [secop2:CO1.NTC.9958371](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.9958371)

Signals with no tender (false alarms): 2025-01-01 ESE HOSPITAL SANTA TERESA DE JESUS DE AVILA [713879740] (MARKETPLACECO1535790517); 2025-02-01 EMPRESA SOCIAL DEL ESTADO HOSPITAL PBRO. ALONSO MARIA GIRALDO [703656165] (MARKETPLACECO1549755581); 2026-01-29 ALCALDÍA PÁRAMO SANTANDER [704325315] (MARKETPLACECO1666696946).
Tenders with no signal (misses): [secop2:CO1.NTC.11277605](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11277605) 2026-11-25; [secop2:CO1.NTC.11278349](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11278349) 2026-11-25; [secop2:CO1.NTC.11278803](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11278803) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-25; plus lab/corpus_extra/w4pw-co-secop2-processes.jsonl (445361 tenders). Thresholds: lab/bench.py, top of file.

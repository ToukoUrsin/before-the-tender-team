# PARTIAL: Colombia: plan line then same body + same UNSPSC family around the planned month, it lines

**Idea.** Sector cut of w4pw-co-paa-org-unspsc.
**Rule.** If a Colombian body's frozen annual purchase plan lists a line of COP 100 million or more with a planned start month, expect a SECOP II process (open call or special-regime process) from the same body in the same UNSPSC family (first 4 digits) between 30 days before and 60 days after the first day of that month.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** SECOP II Plan Anual de Adquisiciones, line detail (datos.gov.co dataset 9sue-ezhx, CC BY-SA 4.0) + plan headers (b6m4-qgqv)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.17 (95% interval 1.06 to 1.28) over a baseline of 46%; need 1.5 with the lower end above 1.2); fails: lead time (median 7.0 days (need 30))

| | |
|---|---|
| Signals | 922 in the file, 895 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 54%: 479 of 895 (95% interval 50% to 57%) |
| Baseline 1: same organisations, random days away from the signal's own window | 46% (organisation level; after the signal: 54%; n=895) |
| Baseline 2: matched organisations without the signal | 30% (192 control organisations) |
| Same organisations, same length of time just before the signal | 57% |
| Lift over random days | 1.17 (95% interval 1.06 to 1.28) |
| Lift over matched organisations | 1.75 (95% interval 1.56 to 1.97) |
| Lead time (signal to tender) | median 7.0 days; middle half 1.0 to 38.0; 28% at least 30 days ahead (n=479) |
| Real tenders in scope | 5951; caught 604 (10%); missed 5347 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how far from the planned month the process may fall
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [0, 31] | 900 | 32% (285) | 4.5% (265 of 5951) | 1.36 |
| balanced | 60 | 895 | 54% (479) | 10% (604 of 5951) | 1.17 |
| wide | [-60, 120] | 877 | 65% (570) | 15% (892 of 5951) | 1.10 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 895 scoreable signals (need 30)
- PASS **hit rate**: 54%, 95% interval 50% to 57% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.17 (95% interval 1.06 to 1.28) over a baseline of 46%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 1.75 (95% interval 1.56 to 1.97) over a baseline of 30%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 7.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-29: before 52% (336 of 644), after 57% (143 of 251)

## Leakage
- Signals with any linked tender: 641. Tender on or before the signal (and none after): 41. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 203 (42%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-01-29: before 52% (336 of 644), after 57% (143 of 251). Holds.

## Organisations
- 182 organisations in the signals, 177 found as buyers in the corpus (176 exact name, 0 by name inside name, 1 by key words, 0 by national id); 5 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-02-26: OLEODUCTO CENTRAL S.A. [718649080], SUMINISTRO DE HARDWARE ; SISTEMAS; LICENCIAS COMO SERVICIO PARA DATACENTER PRINCIPAL | UNSPSC 81112501 | planned Junio 2025 | CONTRATACION REGIMEN ESPECIAL (MARKETPLACECO1561580624). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1561580624)  
  **Predicted** If a Colombian body's frozen annual purchase plan lists a line of COP 100 million or more with a planned start month, expect a SECOP II process (open call or special-regime process) from the same body in the same UNSPSC family (first 4 digits) between 30 days before and 60 days after the first day of that month. Window closes 2025-07-31.  
  **Happened** 2025-06-26, 120 days later: OLEODUCTO CENTRAL S.A. [718649080], ORDEN DE COMPRA No 4533056. [secop2:CO1.NTC.8341120](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.8341120)
- **Saw** 2026-01-22: ENELAR E.S.P [701237117], AMPLIACION; SOPORTE Y MANTENIMIENTO DE LA RED DE TRANSPORTE DE DATOS DE ENELAR ESP | UNSPSC 81111800 | planned Enero 2026 | CONTRATACION REGIMEN ESPECIAL (CON OFERTAS) (MARKETPLACECO1662591275). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1662591275)  
  **Predicted** If a Colombian body's frozen annual purchase plan lists a line of COP 100 million or more with a planned start month, expect a SECOP II process (open call or special-regime process) from the same body in the same UNSPSC family (first 4 digits) between 30 days before and 60 days after the first day of that month. Window closes 2026-03-02.  
  **Happened** 2026-01-23, 1 days later: ENELAR E.S.P [701237117], RESTACION DE SERVICIOS PROFESIONALES DE UN INGENIERO DE SISTEMEAS PARA EL APOYO EN EL ANALISIS; DISEÑO Y DESARROLLO DE SOFTWARE PARA LA MODERNIZACION DE LOS SISTEMAS DE INFORMACION. [secop2:CO1.NTC.9739890](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.9739890)
- **Saw** 2026-01-22: ENELAR E.S.P [701237117], MODERNIZACION Y ACTUALIZACION DEL MOTOR DE BASE DE DATOS ORACLE PARA ENELAR ESP | UNSPSC 81111800 | planned Enero 2026 | CONTRATACION REGIMEN ESPECIAL (CON OFERTAS) (MARKETPLACECO1662586490). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1662586490)  
  **Predicted** If a Colombian body's frozen annual purchase plan lists a line of COP 100 million or more with a planned start month, expect a SECOP II process (open call or special-regime process) from the same body in the same UNSPSC family (first 4 digits) between 30 days before and 60 days after the first day of that month. Window closes 2026-03-02.  
  **Happened** 2026-01-23, 1 days later: ENELAR E.S.P [701237117], PRESTACION DE SERVICIOS DE UN PROFESIONAL ESPECIALIZADO PARA REALIZAR ACTIVIDADES DE ANALISIS; DISEÑO Y DESARROLLO DE SOFTWARE PARA CONTRIBUIR AL DESARROLLO DE SOFTWARE DE ALTA CAL. [secop2:CO1.NTC.9732632](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.9732632)
- **Saw** 2026-01-30: POSITIVA S.A [701350050], C05282026C05292026-TIPO DE INFORMACION PUBLICA-ADQUIRIR LA RENOVACION DE SOPORTE DEL FABRICANTE PARA HERRAMIENTAS ARUBA-HPE Y DE PARTNER A T | UNSPSC 43231512 | planned Enero 2026 | CONTRATACION REGIMEN ESPECIAL (MARKETPLACECO1667592404). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1667592404)  
  **Predicted** If a Colombian body's frozen annual purchase plan lists a line of COP 100 million or more with a planned start month, expect a SECOP II process (open call or special-regime process) from the same body in the same UNSPSC family (first 4 digits) between 30 days before and 60 days after the first day of that month. Window closes 2026-03-02.  
  **Happened** 2026-02-06, 7 days later: POSITIVA S.A [701350050], C.G.H INGENIERIA Y SOLUCIONES S.A.S. [secop2:CO1.NTC.9995709](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.9995709)
- **Saw** 2026-02-01: ROTORR-MOTOR DE INNOVACIÓN [723431300], HARDWARE | UNSPSC 43201800 | planned Abril 2026 | CONTRATACION REGIMEN ESPECIAL (MARKETPLACECO1668258184). [source](https://www.datos.gov.co/resource/9sue-ezhx.json?id=MarketplaceCO1668258184)  
  **Predicted** If a Colombian body's frozen annual purchase plan lists a line of COP 100 million or more with a planned start month, expect a SECOP II process (open call or special-regime process) from the same body in the same UNSPSC family (first 4 digits) between 30 days before and 60 days after the first day of that month. Window closes 2026-05-31.  
  **Happened** 2026-03-11, 38 days later: ROTORR-MOTOR DE INNOVACIÓN [723431300], Adquisición de una UPS de 10 KVA marca POWEST para la CGR; con su respectivo kit de baterías; tarjeta SNMP para su administración y garantía de 3 años por parte del fabricante. La . [secop2:CO1.NTC.10116916](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10116916)

Signals with no tender (false alarms): 2025-01-02 E.S.E CLINICA MATERNIDAD RAFAEL CALVO C. [704441476] (MARKETPLACECO1535966700); 2025-02-01 ESENTTIA S.A. [719761322] (MARKETPLACECO1549823886); 2026-01-27 SOCIEDAD DE TELEVISIÓN DE CALDAS QUINDÍO Y RISARALDA LTDA [702239732] (MARKETPLACECO1664821712).
Tenders with no signal (misses): [secop2:CO1.NTC.11277496](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11277496) 2026-11-25; [secop2:CO1.NTC.11277645](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11277645) 2026-11-25; [secop2:CO1.NTC.11277674](https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.11277674) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-25; plus lab/corpus_extra/w4pw-co-secop2-processes.jsonl (445361 tenders). Thresholds: lab/bench.py, top of file.

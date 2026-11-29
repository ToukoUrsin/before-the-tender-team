# DEAD: Chile: planned competitive purchase in the annual plan, then a licitacion of the same unit in the same product family around the planned month

**Idea.** Every Chilean public body publishes its annual purchase plan in January with a planned month per purchase.
**Rule.** If a Chilean buying unit's 2026 purchase plan, entered by December 2025, lists a competitive purchase of CLP 20 million or more for a month from February on, expect a licitacion from the same unit in the same product family between 30 days before and 60 days after the first day of that month.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** ChileCompra Plan Anual de Compras 2026 (bulk file PAC_2026.zip, open data of Direccion ChileCompra)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.06, interval 0.95 to 1.18, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 719 in the file, 633 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 54%: 341 of 633 (95% interval 50% to 58%) |
| Baseline 1: same organisations, random days away from the signal's own window | 51% (organisation level; after the signal: 54%; n=633) |
| Baseline 2: matched organisations without the signal | 40% (566 control organisations) |
| Same organisations, same length of time just before the signal | 55% |
| Lift over random days | 1.06 (95% interval 0.95 to 1.18) |
| Lift over matched organisations | 1.33 (95% interval 1.18 to 1.50) |
| Lead time (signal to tender) | median 51.0 days; middle half 17.0 to 111.0; 69% at least 30 days ahead (n=341) |
| Real tenders in scope | 6845; caught 605 (8.8%); missed 6240 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how far from the planned month the tender may fall
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [0, 31] | 670 | 39% (259) | 4.5% (307 of 6845) | 1.09 |
| balanced | 60 | 633 | 54% (341) | 8.8% (605 of 6845) | 1.06 |
| wide | [-60, 120] | 565 | 65% (365) | 13% (902 of 6845) | 1.06 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 633 scoreable signals (need 30)
- PASS **hit rate**: 54%, 95% interval 50% to 58% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.06 (95% interval 0.95 to 1.18) over a baseline of 51%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.33 (95% interval 1.18 to 1.50) over a baseline of 40%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 51.0 days (need 30)
- FAIL **holds after the cut date**: cut 2026-01-31: before 54% (341 of 633), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 482. Tender on or before the signal (and none after): 17. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 20 (5.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-01-31: before 54% (341 of 633), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 211 organisations in the signals, 206 found as buyers in the corpus (199 exact name, 0 by name inside name, 7 by key words, 0 by national id); 5 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-01-31: I MUNICIPALIDAD DE YUMBEL [unit 4995], SALUD - INSUMOS ESTERILIZACION | [22-04-005] Materiales y Útiles Quirúrgicos | planned 2026-03 | Procedimiento concursal | 1 lines | CLP 40000000 (4995-35-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's 2026 purchase plan, entered by December 2025, lists a competitive purchase of CLP 20 million or more for a month from February on, expect a licitacion from the same unit in the same product family between 30 days before and 60 days after the first day of that month. Window closes 2026-04-30.  
  **Happened** 2026-03-23, 51 days later: I MUNICIPALIDAD DE YUMBEL [unit 4995], COMPRA DE INSUMOS MÉDICOS PARA UNIDAD DE ESTERILIZ. [mercadopublico:4075-6-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=4075-6-LE26)
- **Saw** 2026-01-31: DIRECCION GENERAL DE AERONAUTICA CIVIL [unit 2598], ADQUISICIÓN DE LICENCIAS RHEL PARA EL SISTEMA DE PRONÓSTICO Y LA RED INTEGRADA SATELITAL | [29-07-001] Programas Computacionales | planned 2026-03 | Procedimiento concursal | 1 lines | CLP 47414000 (2598-87-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's 2026 purchase plan, entered by December 2025, lists a competitive purchase of CLP 20 million or more for a month from February on, expect a licitacion from the same unit in the same product family between 30 days before and 60 days after the first day of that month. Window closes 2026-04-30.  
  **Happened** 2026-02-17, 17 days later: DIRECCION GENERAL DE AERONAUTICA CIVIL [unit 2598], RENOVACIÓN DE LICENCIAS DE VEEAM jbt-12. [mercadopublico:1602-2-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1602-2-LE26)
- **Saw** 2026-01-31: I MUNICIPALIDAD DE NINHUE [unit 5041], Construcción Quincho Rodeo Parque Municipal | [31-02-004] Obras Civiles - de Proyectos | planned 2026-06 | Procedimiento concursal | 1 lines | CLP 105037833 (5041-34-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's 2026 purchase plan, entered by December 2025, lists a competitive purchase of CLP 20 million or more for a month from February on, expect a licitacion from the same unit in the same product family between 30 days before and 60 days after the first day of that month. Window closes 2026-07-31.  
  **Happened** 2026-05-22, 111 days later: I MUNICIPALIDAD DE NINHUE [unit 5041], RECUPERACIÓN PLAZOLETA DE ENCUENTRO LOS COPIHUES. [mercadopublico:4121-13-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=4121-13-LE26)
- **Saw** 2026-01-31: MUNICIPALIDAD DE ALTO HOSPICIO [unit 543013], Mejoramiento Sede Social Santa Laura, SECOPLAC (BIP 40075297-0) | [31-02-004] Obras Civiles - de Proyectos | planned 2026-03 | Procedimiento concursal | 1 lines | CLP 164897122 (543013-1-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's 2026 purchase plan, entered by December 2025, lists a competitive purchase of CLP 20 million or more for a month from February on, expect a licitacion from the same unit in the same product family between 30 days before and 60 days after the first day of that month. Window closes 2026-04-30.  
  **Happened** 2026-02-09, 9 days later: MUNICIPALIDAD DE ALTO HOSPICIO [unit 4368], Construcción Cruces Peatonales. [mercadopublico:3447-15-LP26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=3447-15-LP26)
- **Saw** 2026-01-31: DIRECCION GENERAL DE AERONAUTICA CIVIL [unit 2598], DESARROLLO SISTEMA PROGRAMA ESTATAL (SSP) | [29-07-002] Sistemas de Información | planned 2026-08 | Procedimiento concursal | 1 lines | CLP 273685766 (2598-82-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's 2026 purchase plan, entered by December 2025, lists a competitive purchase of CLP 20 million or more for a month from February on, expect a licitacion from the same unit in the same product family between 30 days before and 60 days after the first day of that month. Window closes 2026-09-30.  
  **Happened** 2026-07-22, 172 days later: DIRECCION GENERAL DE AERONAUTICA CIVIL [unit 2598], RENOVACIÓN DE LICENCIA AVIPLAN TURN PRO jbt-89. [mercadopublico:1602-14-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1602-14-LE26)

Signals with no tender (false alarms): 2026-01-31 SUBSECRETARIA DEL MINISTERIO DE EDUCACION PUBLICA [unit 2207] (2207-24-PC26); 2026-01-31 I MUNICIPALIDAD DE VALLENAR [unit 3315] (3315-177-PC26); 2026-01-31 CONSEJO NACIONAL DE EDUCACION [unit 1163] (1163-46-PC26).
Tenders with no signal (misses): [mercadopublico:1063538-274-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1063538-274-LE26) 2026-11-20; [mercadopublico:2297-43-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=2297-43-LE26) 2026-11-20; [mercadopublico:3608-32-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=3608-32-LE26) 2026-11-20.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-21; plus lab/corpus_extra/w4pw-cl-licitaciones.jsonl (185003 tenders). Thresholds: lab/bench.py, top of file.

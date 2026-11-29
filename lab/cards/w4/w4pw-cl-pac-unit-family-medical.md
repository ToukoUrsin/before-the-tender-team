# DEAD: Chile: plan purchase then licitacion of the same unit and family, medical

**Idea.** Sector cut of w4pw-cl-pac-unit-family.
**Rule.** If a Chilean buying unit's 2026 purchase plan, entered by December 2025, lists a competitive purchase of CLP 20 million or more for a month from February on, expect a licitacion from the same unit in the same product family between 30 days before and 60 days after the first day of that month.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** ChileCompra Plan Anual de Compras 2026 (bulk file PAC_2026.zip, open data of Direccion ChileCompra)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.13, interval 0.88 to 1.45, a lift of 1.5 is ruled out; these organisations publish such a tender anyway: 73% of random days are followed by one inside the window, so the best possible lift is 1.37 and the measured one is 1.13

| | |
|---|---|
| Signals | 41 in the file, 35 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 83%: 29 of 35 (95% interval 67% to 92%) |
| Baseline 1: same organisations, random days away from the signal's own window | 73% (organisation level; after the signal: 83%; n=35) |
| Baseline 2: matched organisations without the signal | 76% (91 control organisations) |
| Same organisations, same length of time just before the signal | 71% |
| Lift over random days | 1.13 (95% interval 0.88 to 1.45) |
| Lift over matched organisations | 1.09 (95% interval 0.85 to 1.39) |
| Lead time (signal to tender) | median 37.0 days; middle half 26.0 to 51.0; 62% at least 30 days ahead (n=29) |
| Real tenders in scope | 333; caught 110 (33%); missed 223 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how far from the planned month the tender may fall
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [0, 31] | 40 | 80% (32) | 17% (58 of 333) | 1.26 |
| balanced | 60 | 35 | 83% (29) | 33% (110 of 333) | 1.13 |
| wide | [-60, 120] | 34 | 91% (31) | 52% (172 of 333) | 1.17 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 35 scoreable signals (need 30)
- PASS **hit rate**: 83%, 95% interval 67% to 92% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.13 (95% interval 0.88 to 1.45) over a baseline of 73%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.09 (95% interval 0.85 to 1.39) over a baseline of 76%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 37.0 days (need 30)
- FAIL **holds after the cut date**: cut 2026-01-31: before 83% (29 of 35), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 37. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 5 (17%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-01-31: before 83% (29 of 35), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 22 organisations in the signals, 22 found as buyers in the corpus (22 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-01-31: FUERZA AEREA DE CHILE COMANDO LOGISTICO [unit 4249], VAG-PLAN ANUAL 2026 COFACH | [22-04-005] Materiales y Útiles Quirúrgicos | planned 2026-03 | Procedimiento concursal | 9 lines | CLP 477902000 (4249-9-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's 2026 purchase plan, entered by December 2025, lists a competitive purchase of CLP 20 million or more for a month from February on, expect a licitacion from the same unit in the same product family between 30 days before and 60 days after the first day of that month. Window closes 2026-04-30.  
  **Happened** 2026-03-09, 37 days later: FUERZA AEREA DE CHILE COMANDO LOGISTICO [unit 4249], ASB/ADQUISICIÓN E INSTALACIÓN EQUIPO CLIMATIZADORES. [mercadopublico:3328-17-L126](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=3328-17-L126)
- **Saw** 2026-01-31: I MUNICIPALIDAD DE ANTUCO [unit 4945], MATERIALES Y UTILES QUIRURGICOS | [22-04-005] Materiales y Útiles Quirúrgicos | planned 2026-02 | Procedimiento concursal | 3 lines | CLP 64999998 (4945-19-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's 2026 purchase plan, entered by December 2025, lists a competitive purchase of CLP 20 million or more for a month from February on, expect a licitacion from the same unit in the same product family between 30 days before and 60 days after the first day of that month. Window closes 2026-04-02.  
  **Happened** 2026-02-26, 26 days later: I MUNICIPALIDAD DE ANTUCO [unit 4945], INSUMOS MEDICOS I CESFAM ANTUCO. [mercadopublico:4025-6-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=4025-6-LE26)
- **Saw** 2026-01-31: I MUNICIPALIDAD DE YUMBEL [unit 4995], SALUD - INSUMOS ESTERILIZACION | [22-04-005] Materiales y Útiles Quirúrgicos | planned 2026-03 | Procedimiento concursal | 1 lines | CLP 40000000 (4995-35-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's 2026 purchase plan, entered by December 2025, lists a competitive purchase of CLP 20 million or more for a month from February on, expect a licitacion from the same unit in the same product family between 30 days before and 60 days after the first day of that month. Window closes 2026-04-30.  
  **Happened** 2026-03-23, 51 days later: I MUNICIPALIDAD DE YUMBEL [unit 4995], COMPRA DE INSUMOS MÉDICOS PARA UNIDAD DE ESTERILIZ. [mercadopublico:4075-6-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=4075-6-LE26)
- **Saw** 2026-01-31: SERVICIO DE SALUD COQUIMBO HOSPITAL DE COQUIMBO [unit 3121], C.S. VESTIMENTA DESCARTABLE | [22-04-005] Materiales y Útiles Quirúrgicos | planned 2026-02 | Procedimiento concursal | 9 lines | CLP 405036000 (3121-48-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's 2026 purchase plan, entered by December 2025, lists a competitive purchase of CLP 20 million or more for a month from February on, expect a licitacion from the same unit in the same product family between 30 days before and 60 days after the first day of that month. Window closes 2026-04-02.  
  **Happened** 2026-02-03, 3 days later: SERVICIO DE SALUD COQUIMBO HOSPITAL DE COQUIMBO [unit 3121], CS MATERIAS PRIMAS I PARA HSP POR 24 MESES. [mercadopublico:2126-12-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=2126-12-LE26)
- **Saw** 2026-01-31: I.MUNICIPALIDAD DE ROMERAL [unit 5392], MATERIALES E INSUMOS QUIRÚRGICOS CONVENIOS MINISTERIALES | [22-04-005] Materiales y Útiles Quirúrgicos | planned 2026-06 | Procedimiento concursal | 2 lines | CLP 39500000 (5392-53-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's 2026 purchase plan, entered by December 2025, lists a competitive purchase of CLP 20 million or more for a month from February on, expect a licitacion from the same unit in the same product family between 30 days before and 60 days after the first day of that month. Window closes 2026-07-31.  
  **Happened** 2026-05-14, 103 days later: I.MUNICIPALIDAD DE ROMERAL [unit 5392], INSUMOS PIE DIABÉTICO DEL PROGRAMA FOFAR. [mercadopublico:4476-10-L126](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=4476-10-L126)

Signals with no tender (false alarms): 2026-01-31 MUNICIPALIDAD DE ALTO HOSPICIO [unit 4368] (4368-63-PC26); 2026-01-31 SERVICIO DE SALUD VALDIVIA HOSPITAL DE C [unit 1057550] (1057550-64-PC26); 2026-01-31 I MUNICIPALIDAD DE LA CALERA [unit 4436] (4436-10-PC26).
Tenders with no signal (misses): [mercadopublico:4476-26-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=4476-26-LE26) 2026-11-16; [mercadopublico:3934-68-L126](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=3934-68-L126) 2026-11-13; [mercadopublico:3328-128-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=3328-128-LE26) 2026-11-12.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-21; plus lab/corpus_extra/w4pw-cl-licitaciones.jsonl (185003 tenders). Thresholds: lab/bench.py, top of file.

# DEAD: Chile: plan purchase then licitacion of the same unit and family, it

**Idea.** Sector cut of w4pw-cl-pac-unit-family.
**Rule.** If a Chilean buying unit's 2026 purchase plan, entered by December 2025, lists a competitive purchase of CLP 20 million or more for a month from February on, expect a licitacion from the same unit in the same product family between 30 days before and 60 days after the first day of that month.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** ChileCompra Plan Anual de Compras 2026 (bulk file PAC_2026.zip, open data of Direccion ChileCompra)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.96, interval 0.75 to 1.24, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 107 in the file, 85 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 58%: 49 of 85 (95% interval 47% to 68%) |
| Baseline 1: same organisations, random days away from the signal's own window | 60% (organisation level; after the signal: 58%; n=85) |
| Baseline 2: matched organisations without the signal | 64% (112 control organisations) |
| Same organisations, same length of time just before the signal | 74% |
| Lift over random days | 0.96 (95% interval 0.75 to 1.24) |
| Lift over matched organisations | 0.90 (95% interval 0.71 to 1.15) |
| Lead time (signal to tender) | median 52.0 days; middle half 34.0 to 129.0; 78% at least 30 days ahead (n=49) |
| Real tenders in scope | 160; caught 89 (56%); missed 71 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how far from the planned month the tender may fall
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [0, 31] | 95 | 35% (33) | 28% (45 of 160) | 1.10 |
| balanced | 60 | 85 | 58% (49) | 56% (89 of 160) | 0.96 |
| wide | [-60, 120] | 70 | 73% (51) | 76% (121 of 160) | 0.97 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 85 scoreable signals (need 30)
- PASS **hit rate**: 58%, 95% interval 47% to 68% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.96 (95% interval 0.75 to 1.24) over a baseline of 60%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.90 (95% interval 0.71 to 1.15) over a baseline of 64%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 52.0 days (need 30)
- FAIL **holds after the cut date**: cut 2026-01-31: before 58% (49 of 85), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 76. Tender on or before the signal (and none after): 2. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 4 (8.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-01-31: before 58% (49 of 85), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 48 organisations in the signals, 48 found as buyers in the corpus (47 exact name, 0 by name inside name, 1 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-01-31: SUBSECRETARIA DE RELACIONES EXTERIORES [unit 520149], Servicio de Correo Electrónico Gemini_DIGECONSU | [29-07-001] Programas Computacionales | planned 2026-02 | Procedimiento concursal | 1 lines | CLP 34000000 (520149-128-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's 2026 purchase plan, entered by December 2025, lists a competitive purchase of CLP 20 million or more for a month from February on, expect a licitacion from the same unit in the same product family between 30 days before and 60 days after the first day of that month. Window closes 2026-04-02.  
  **Happened** 2026-03-24, 52 days later: SUBSECRETARIA DE RELACIONES EXTERIORES [unit 520149], Soporte y mantención de software integrado.. [mercadopublico:520149-17-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=520149-17-LE26)
- **Saw** 2026-01-31: I MUNICIPALIDAD DE CONCEPCION [unit 3410], Arriendo de Sistemas de Información y Otros | [22-09-006] Arriendo de Equipos Informáticos | planned 2026-03 | Procedimiento concursal | 1 lines | CLP 960000000 (3410-2-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's 2026 purchase plan, entered by December 2025, lists a competitive purchase of CLP 20 million or more for a month from February on, expect a licitacion from the same unit in the same product family between 30 days before and 60 days after the first day of that month. Window closes 2026-04-30.  
  **Happened** 2026-03-06, 34 days later: I MUNICIPALIDAD DE CONCEPCION [unit 3410], Arriendo de Equipos Multifuncionales. [mercadopublico:2418-4-LP25](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=2418-4-LP25)
- **Saw** 2026-01-31: I MUNICIPALIDAD DE PUNTA ARENAS [unit 3341], ADQUISICION DE LICENCIAS WINDOWS 2011, MUNICIPALIDAD DE PUNTA ARENAS | [29-07-001] Programas Computacionales | planned 2026-07 | Procedimiento concursal | 1 lines | CLP 20000000 (3341-59-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's 2026 purchase plan, entered by December 2025, lists a competitive purchase of CLP 20 million or more for a month from February on, expect a licitacion from the same unit in the same product family between 30 days before and 60 days after the first day of that month. Window closes 2026-08-30.  
  **Happened** 2026-06-09, 129 days later: I MUNICIPALIDAD DE PUNTA ARENAS [unit 3341], CENTRAL TELEFÓNICA - EMERGENCIA Y OTRAS LINEAS. [mercadopublico:2348-18-LR26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=2348-18-LR26)
- **Saw** 2026-01-31: SERVICIO DE SALUD CONCEPCION ARAUCO CONS [unit 1057434], ARRIENDO DE EQUIPOS COMPUTACIONALES | [22-09-006] Arriendo de Equipos Informáticos | planned 2026-02 | Procedimiento concursal | 1 lines | CLP 72000000 (1057434-51-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's 2026 purchase plan, entered by December 2025, lists a competitive purchase of CLP 20 million or more for a month from February on, expect a licitacion from the same unit in the same product family between 30 days before and 60 days after the first day of that month. Window closes 2026-04-02.  
  **Happened** 2026-02-11, 11 days later: SERVICIO DE SALUD CONCEPCION ARAUCO CONS [unit 1057434], SERVICIO DE ARRIENDO EQUIPOS DIGITALES DE DIFUSIÓN CESFAM DR. VMF. [mercadopublico:1057434-6-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1057434-6-LE26)
- **Saw** 2026-01-31: I MUNICIPALIDAD DE PUNTA ARENAS [unit 3341], LICITACION SQL SERVER Y CAL, MUNICIPALIDAD DE PUNTA ARENAS | [29-07-001] Programas Computacionales | planned 2026-09 | Procedimiento concursal | 1 lines | CLP 39000000 (3341-66-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's 2026 purchase plan, entered by December 2025, lists a competitive purchase of CLP 20 million or more for a month from February on, expect a licitacion from the same unit in the same product family between 30 days before and 60 days after the first day of that month. Window closes 2026-10-31.  
  **Happened** 2026-08-25, 206 days later: I MUNICIPALIDAD DE PUNTA ARENAS [unit 3341], ADQUISICIÓN DE LICENCIAS DE SOFTWARE. [mercadopublico:2348-34-LP26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=2348-34-LP26)

Signals with no tender (false alarms): 2026-01-31 I MUNICIPALIDAD DE NINHUE [unit 2389] (2389-39-PC26); 2026-01-31 I MUNICIPALIDAD DE SAN IGNACIO [unit 4667] (4667-39-PC26); 2026-01-31 CORPORACION DE FOMENTO DE LA PRODUCCION [unit 2310] (2310-151-PC26).
Tenders with no signal (misses): [mercadopublico:1057532-106-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1057532-106-LE26) 2026-11-17; [mercadopublico:3447-170-L126](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=3447-170-L126) 2026-11-17; [mercadopublico:2348-40-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=2348-40-LE26) 2026-11-05.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-21; plus lab/corpus_extra/w4pw-cl-licitaciones.jsonl (185003 tenders). Thresholds: lab/bench.py, top of file.

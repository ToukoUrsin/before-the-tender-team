# DEAD: Chile: plan purchase then licitacion of the same unit and family, transport

**Idea.** Sector cut of w4pw-cl-pac-unit-family.
**Rule.** If a Chilean buying unit's 2026 purchase plan, entered by December 2025, lists a competitive purchase of CLP 20 million or more for a month from February on, expect a licitacion from the same unit in the same product family between 30 days before and 60 days after the first day of that month.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** ChileCompra Plan Anual de Compras 2026 (bulk file PAC_2026.zip, open data of Direccion ChileCompra)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.97, interval 0.66 to 1.43, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 69 in the file, 67 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 42%: 28 of 67 (95% interval 31% to 54%) |
| Baseline 1: same organisations, random days away from the signal's own window | 43% (organisation level; after the signal: 42%; n=67) |
| Baseline 2: matched organisations without the signal | 49% (130 control organisations) |
| Same organisations, same length of time just before the signal | 51% |
| Lift over random days | 0.97 (95% interval 0.66 to 1.43) |
| Lift over matched organisations | 0.86 (95% interval 0.59 to 1.24) |
| Lead time (signal to tender) | median 30.0 days; middle half 13.0 to 54.2; 50% at least 30 days ahead (n=28) |
| Real tenders in scope | 176; caught 58 (33%); missed 118 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how far from the planned month the tender may fall
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [0, 31] | 68 | 26% (18) | 14% (25 of 176) | 1.10 |
| balanced | 60 | 67 | 42% (28) | 33% (58 of 176) | 0.97 |
| wide | [-60, 120] | 64 | 56% (36) | 54% (95 of 176) | 0.98 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 67 scoreable signals (need 30)
- PASS **hit rate**: 42%, 95% interval 31% to 54% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.97 (95% interval 0.66 to 1.43) over a baseline of 43%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.86 (95% interval 0.59 to 1.24) over a baseline of 49%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 30.0 days (need 30)
- FAIL **holds after the cut date**: cut 2026-01-31: before 42% (28 of 67), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 44. Tender on or before the signal (and none after): 6. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 4 (14%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-01-31: before 42% (28 of 67), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 60 organisations in the signals, 60 found as buyers in the corpus (59 exact name, 0 by name inside name, 1 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-01-31: I MUNICIPALIDAD DE LA CALERA [unit 4436], ARRIENDO DE BUSES DE ACERCAMIENTO HACIA LA COMUNA | [22-09-003] Arriendo de Vehículos | planned 2026-02 | Procedimiento concursal | 1 lines | CLP 39000000 (4436-34-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's 2026 purchase plan, entered by December 2025, lists a competitive purchase of CLP 20 million or more for a month from February on, expect a licitacion from the same unit in the same product family between 30 days before and 60 days after the first day of that month. Window closes 2026-04-02.  
  **Happened** 2026-02-27, 27 days later: I MUNICIPALIDAD DE LA CALERA [unit 4436], SERVICIO DE ARRIENDO DE BUSES DE ACERCAMIENTO. [mercadopublico:3515-3-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=3515-3-LE26)
- **Saw** 2026-01-31: I MUNICIPALIDAD DE CURICO [unit 3432], COMPRAS PRESUPUESTO SUBVENCIÓN GENERAL DE EDUCACIÓN | [22-08-007] Pasajes, Fletes y Bodegajes | planned 2026-02 | Procedimiento concursal | 11 lines | CLP 981800000 (3432-7-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's 2026 purchase plan, entered by December 2025, lists a competitive purchase of CLP 20 million or more for a month from February on, expect a licitacion from the same unit in the same product family between 30 days before and 60 days after the first day of that month. Window closes 2026-04-02.  
  **Happened** 2026-02-13, 13 days later: I MUNICIPALIDAD DE CURICO [unit 3432], Mantención y Reparación de Buses del Departamento de Educación Municipal de Curicó. [mercadopublico:2440-13-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=2440-13-LE26)
- **Saw** 2026-01-31: I MUNICIPALIDAD DE LOS ANGELES [unit 3400], REPUESTOS, MAQUINARIA, HERRAMIENTAS Y ACCESORIOS PARA REPARACIÓN DE VEHÍCULOS | [22-04-011] Repuestos y Accesorios para Mantenimiento y Repa | planned 2026-04 | Procedimiento concursal | 9 lines | CLP 163500000 (3400-664-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's 2026 purchase plan, entered by December 2025, lists a competitive purchase of CLP 20 million or more for a month from February on, expect a licitacion from the same unit in the same product family between 30 days before and 60 days after the first day of that month. Window closes 2026-05-31.  
  **Happened** 2026-03-25, 53 days later: I MUNICIPALIDAD DE LOS ANGELES [unit 3400], SERVICIO DE TRANSPORTE PROGRAMA APOYO ESCOLAR DIDECO 2026.. [mercadopublico:2408-54-LP26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=2408-54-LP26)
- **Saw** 2026-01-31: SERVICIO DE SALUD OSORNO [unit 1057532], PLAN DE COMPRAS AÑO 2026 LEY N°19.664 Y FORMACION DE ESPECIALISTAS S.S.O | [22-08-007] Pasajes, Fletes y Bodegajes | planned 2026-02 | Procedimiento concursal | 7 lines | CLP 46677001 (1057532-353-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's 2026 purchase plan, entered by December 2025, lists a competitive purchase of CLP 20 million or more for a month from February on, expect a licitacion from the same unit in the same product family between 30 days before and 60 days after the first day of that month. Window closes 2026-04-02.  
  **Happened** 2026-02-06, 6 days later: SERVICIO DE SALUD OSORNO [unit 1057532], CONVENIO MANT. CONVERSIONES AMBULANCIAS SSO. [mercadopublico:1057532-18-LP26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1057532-18-LP26)
- **Saw** 2026-01-31: SUBSECRETARIA DEL MINISTERIO DE LA VIVIENDA Y URBANISMO [unit 1654], PRESUPUESTO PQMB - SERVICIO DE TRANSPORTE BARRIOS - SRM COQUIMBO | [22-08-007] Pasajes, Fletes y Bodegajes | planned 2026-06 | Procedimiento concursal | 1 lines | CLP 21000000 (1654-73-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's 2026 purchase plan, entered by December 2025, lists a competitive purchase of CLP 20 million or more for a month from February on, expect a licitacion from the same unit in the same product family between 30 days before and 60 days after the first day of that month. Window closes 2026-07-31.  
  **Happened** 2026-06-17, 137 days later: SUBSECRETARIA DEL MINISTERIO DE LA VIVIENDA Y URBANISMO [unit 1654], BARRIOS - SERVICIO DE TRANSPORTE DE PERSONAL PQMB. [mercadopublico:658-2-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=658-2-LE26)

Signals with no tender (false alarms): 2026-01-31 I MUNICIPALIDAD DE VILCUN [unit 4415] (4415-38-PC26); 2026-01-31 I MUNICIPALIDAD DE FREIRE [unit 4854] (4854-13-PC26); 2026-01-31 I MUNICIPALIDAD DE ALGARROBO [unit 3677] (3677-17-PC26).
Tenders with no signal (misses): [mercadopublico:3328-125-LP26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=3328-125-LP26) 2026-11-11; [mercadopublico:1057532-80-L126](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1057532-80-L126) 2026-11-10; [mercadopublico:3635-11-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=3635-11-LE26) 2026-11-09.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-21; plus lab/corpus_extra/w4pw-cl-licitaciones.jsonl (185003 tenders). Thresholds: lab/bench.py, top of file.

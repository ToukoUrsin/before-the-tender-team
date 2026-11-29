# DEAD: Chile: plan purchase then licitacion of the same unit and family, other

**Idea.** Sector cut of w4pw-cl-pac-unit-family.
**Rule.** If a Chilean buying unit's 2026 purchase plan, entered by December 2025, lists a competitive purchase of CLP 20 million or more for a month from February on, expect a licitacion from the same unit in the same product family between 30 days before and 60 days after the first day of that month.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** ChileCompra Plan Anual de Compras 2026 (bulk file PAC_2026.zip, open data of Direccion ChileCompra)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.04, interval 0.75 to 1.46, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 218 in the file, 204 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 25%: 52 of 204 (95% interval 20% to 32%) |
| Baseline 1: same organisations, random days away from the signal's own window | 24% (organisation level; after the signal: 25%; n=204) |
| Baseline 2: matched organisations without the signal | 17% (419 control organisations) |
| Same organisations, same length of time just before the signal | 23% |
| Lift over random days | 1.04 (95% interval 0.75 to 1.46) |
| Lift over matched organisations | 1.50 (95% interval 1.02 to 2.19) |
| Lead time (signal to tender) | median 61.0 days; middle half 26.0 to 85.5; 71% at least 30 days ahead (n=52) |
| Real tenders in scope | 3786; caught 66 (1.7%); missed 3720 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how far from the planned month the tender may fall
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [0, 31] | 205 | 13% (27) | 0.7% (28 of 3786) | 1.14 |
| balanced | 60 | 204 | 25% (52) | 1.7% (66 of 3786) | 1.04 |
| wide | [-60, 120] | 187 | 37% (70) | 3.1% (119 of 3786) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 204 scoreable signals (need 30)
- PASS **hit rate**: 25%, 95% interval 20% to 32% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.04 (95% interval 0.75 to 1.46) over a baseline of 24%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.50 (95% interval 1.02 to 2.19) over a baseline of 17%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 61.0 days (need 30)
- FAIL **holds after the cut date**: cut 2026-01-31: before 25% (52 of 204), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 86. Tender on or before the signal (and none after): 6. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 5 (9.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-01-31: before 25% (52 of 204), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 121 organisations in the signals, 118 found as buyers in the corpus (118 exact name, 0 by name inside name, 0 by key words, 0 by national id); 3 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-01-31: SERVICIO DE SALUD OSORNO [unit 1057532], CONTRIBUYENDO A LA POLITICA PÚBLICA EN REPARACIÓN CON USUARIOS/AS PRAIS | [22-04-004] Productos Farmacéuticos | planned 2026-03 | Procedimiento concursal | 23 lines | CLP 29029170 (1057532-581-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's 2026 purchase plan, entered by December 2025, lists a competitive purchase of CLP 20 million or more for a month from February on, expect a licitacion from the same unit in the same product family between 30 days before and 60 days after the first day of that month. Window closes 2026-04-30.  
  **Happened** 2026-04-02, 61 days later: SERVICIO DE SALUD OSORNO [unit 1057532], Adquisición de Insumos clínicos año 2026 COSAM Rahue. [mercadopublico:1057532-36-L126](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1057532-36-L126)
- **Saw** 2026-01-31: I MUNICIPALIDAD DE LAS CABRAS [unit 4610], MEDICAMENTOS | [22-04-004] Productos Farmacéuticos | planned 2026-03 | Procedimiento concursal | 1 lines | CLP 252000000 (4610-9-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's 2026 purchase plan, entered by December 2025, lists a competitive purchase of CLP 20 million or more for a month from February on, expect a licitacion from the same unit in the same product family between 30 days before and 60 days after the first day of that month. Window closes 2026-04-30.  
  **Happened** 2026-02-26, 26 days later: I MUNICIPALIDAD DE LAS CABRAS [unit 4610], MEDICAMENTOS FARMACIA COMUNITARIA. [mercadopublico:3690-3-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=3690-3-LE26)
- **Saw** 2026-01-31: I MUNICIPALIDAD DE FREIRE [unit 4810], PROGRAMA MUJERES JEFAS DE HOGAR | [22-11-002] Cursos de Capacitación | planned 2026-05 | Procedimiento concursal | 9 lines | CLP 26000000 (4810-88-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's 2026 purchase plan, entered by December 2025, lists a competitive purchase of CLP 20 million or more for a month from February on, expect a licitacion from the same unit in the same product family between 30 days before and 60 days after the first day of that month. Window closes 2026-06-30.  
  **Happened** 2026-04-24, 83 days later: I MUNICIPALIDAD DE FREIRE [unit 4810], SERV DE CAPACIT. AUTOCUIDADO EQUIPO CENTRO MUJER. [mercadopublico:3890-56-L126](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=3890-56-L126)
- **Saw** 2026-01-31: I MUNICIPALIDAD DE SAN JAVIER [unit 3313], PAC SALUD 2026 | [22-04-004] Productos Farmacéuticos | planned 2026-02 | Procedimiento concursal | 51 lines | CLP 2109004000 (3313-1-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's 2026 purchase plan, entered by December 2025, lists a competitive purchase of CLP 20 million or more for a month from February on, expect a licitacion from the same unit in the same product family between 30 days before and 60 days after the first day of that month. Window closes 2026-04-02.  
  **Happened** 2026-02-10, 10 days later: I MUNICIPALIDAD DE SAN JAVIER [unit 3313], ADQUISICIÓN INSUMOS DE ENFERMERÍA AÑO 2026. [mercadopublico:2320-4-LP26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=2320-4-LP26)
- **Saw** 2026-01-31: I MUNICIPALIDAD DE LOS ANGELES [unit 3400], CONTRATACIÓN DE SEGUROS BIENES PARA EL PARQUE AUTOMOTRIZ MUNICIPAL | [22-10-002] Primas y Gastos de Seguros | planned 2026-06 | Procedimiento concursal | 1 lines | CLP 50000000 (3400-665-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's 2026 purchase plan, entered by December 2025, lists a competitive purchase of CLP 20 million or more for a month from February on, expect a licitacion from the same unit in the same product family between 30 days before and 60 days after the first day of that month. Window closes 2026-07-31.  
  **Happened** 2026-07-10, 160 days later: I MUNICIPALIDAD DE LOS ANGELES [unit 3400], CONTRATACIÓN DEL SERVICIO DE SEGUROS GENERALES. [mercadopublico:2408-140-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=2408-140-LE26)

Signals with no tender (false alarms): 2026-01-31 SUBSECRETARIA DEL MINISTERIO DE EDUCACION PUBLICA [unit 2207] (2207-24-PC26); 2026-01-31 I MUNICIPALIDAD DE CALBUCO [unit 4431] (4431-5-PC26); 2026-01-31 FUNDACION EDUCACIONAL PARA EL DESAROLLO INTEGRAL DE LA NIÑEZ [unit 1072229] (1072229-65-PC26).
Tenders with no signal (misses): [mercadopublico:3608-32-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=3608-32-LE26) 2026-11-20; [mercadopublico:3996-63-L126](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=3996-63-L126) 2026-11-20; [mercadopublico:3996-64-L126](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=3996-64-L126) 2026-11-20.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-21; plus lab/corpus_extra/w4pw-cl-licitaciones.jsonl (185003 tenders). Thresholds: lab/bench.py, top of file.

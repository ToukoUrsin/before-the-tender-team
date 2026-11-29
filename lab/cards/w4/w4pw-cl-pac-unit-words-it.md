# PARTIAL: Chile: plan purchase then licitacion of the same unit with the purchase's words, it

**Idea.** Sector cut of w4pw-cl-pac-unit-words.
**Rule.** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** ChileCompra Plan Anual de Compras, bulk files PAC_2022.zip, PAC_2023.zip, PAC_2026.zip (open data of Direccion ChileCompra)

**Verdict: PARTIAL.** fails: hit rate (7.6%, 95% interval 4.8% to 12% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.38 (95% interval 0.69 to 2.78) over a baseline of 5.4%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 275 in the file, 225 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 7.6%: 17 of 225 (95% interval 4.8% to 12%) |
| Baseline 1: same organisations, random days away from the signal's own window | 5.4% (organisation level; after the signal: 7.6%; n=225) |
| Baseline 2: matched organisations without the signal | 0.8% (529 control organisations) |
| Same organisations, same length of time just before the signal | 8.8% |
| Lift over random days | 1.38 (95% interval 0.69 to 2.78) |
| Lift over matched organisations | 7.61 (95% interval 1.95 to 29.71) |
| Lead time (signal to tender) | median 101.0 days; middle half 52.0 to 148.0; 82% at least 30 days ahead (n=17) |
| Real tenders in scope | 35975; caught 20 (0.1%); missed 35955 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how far from the planned month the tender may fall
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [0, 60] | 238 | 3.8% (9) | 0.0% (10 of 35975) | 1.54 |
| balanced | 120 | 225 | 7.6% (17) | 0.1% (20 of 35975) | 1.38 |
| wide | 240 | 204 | 10% (21) | 0.1% (28 of 35975) | 1.24 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 225 scoreable signals (need 30)
- FAIL **hit rate**: 7.6%, 95% interval 4.8% to 12% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.38 (95% interval 0.69 to 2.78) over a baseline of 5.4%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 7.61 (95% interval 1.95 to 29.71) over a baseline of 0.8%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 101.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-07-10: before 7.3% (12 of 165), after 8.3% (5 of 60)

## Leakage
- Signals with any linked tender: 24. Tender on or before the signal (and none after): 1. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-07-10: before 7.3% (12 of 165), after 8.3% (5 of 60). Holds.

## Organisations
- 153 organisations in the signals, 142 found as buyers in the corpus (115 exact name, 0 by name inside name, 27 by key words, 0 by national id); 11 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-03-24: SUBSECRETARIA DEL MEDIO AMBIENTE [unit 608897], Departamento de Tecnologías de la Información | largest line: Programas Computacionales | [29-07-001] Programas Computacionales | planned 2022-04 | Licitación | 8 lines | CLP 795349000 (608897-27-PC22). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2022.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2022-07-30.  
  **Happened** 2022-04-13, 20 days later: SUBSECRETARIA DEL MEDIO AMBIENTE [unit 608897], SERVICIO DE INFORMES Y MONITOREOS DE PRENSA. [mercadopublico:608897-24-LE22](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=608897-24-LE22)
- **Saw** 2022-03-24: DIRECCION DE EDUCACION PUBLICA [unit 1002584], Digitalización de Carpetas Funcionarias DAEM/Corporaciones | largest line: Digitalización de Carpetas Funcionarias DAEM/Corporaciones | [22-11-003] Servicios Informáticos | planned 2022-06 | Licitación | 1 lines | CLP 264201075 (1002584-53-PC22). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2022.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2022-09-29.  
  **Happened** 2022-09-07, 167 days later: DIRECCION DE EDUCACION PUBLICA [unit 1002584], DIGITALIZACIÓN Y CONSTRUCCIÓN DE BASE DE DATOS. [mercadopublico:1002584-19-LQ22](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1002584-19-LQ22)
- **Saw** 2023-07-10: CENTRO DE REFERENCIA DE SALUD DE PENALOLEN CORDILLERA ORIENTE [unit 1031867], SERVICIO DE ARRIENDO, IMPLEMENTACIÓN, SOPORTE Y MANTENCIÓN DE SISTEMA INFORMÁTICO DE LABORATORIO (LIS) | largest line: SERVICIO DE ARRIENDO, IMPLEMENTACIÓN, SOPORTE Y MANTENCIÓN DE SISTEMA INFORMÁTIC | [22-11-003] Servicios Informáticos | planned 2023-08 | Licitación | 1 lines | CLP 60000000 (1031867-63-PC23). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2023.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2023-11-29.  
  **Happened** 2023-08-31, 52 days later: CENTRO DE REFERENCIA DE SALUD DE PENALOLEN CORDILLERA ORIENTE [unit 2968], SISTEMA INFORMÁTICO DE LABORATORIO LIS. [mercadopublico:1973-71-LQ23](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1973-71-LQ23)
- **Saw** 2023-07-10: I MUNICIPALIDAD DE RANCAGUA [unit 3393], INSUMOS COMPUTACIONALES | largest line: Insumos Computacionales | [22-04-009] Insumos, Repuestos y Accesorios Computacionales | planned 2023-12 | Licitación | 1 lines | CLP 70000000 (3393-20-PC23). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2023.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2024-03-30.  
  **Happened** 2023-12-05, 148 days later: I MUNICIPALIDAD DE RANCAGUA [unit 3393], SUMINISTRO INSUMOS COMPUTACIONALES. [mercadopublico:2401-310-LP23](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=2401-310-LP23)
- **Saw** 2026-01-31: I MUNICIPALIDAD DE LOS ANGELES [unit 3401], Adquisición de Bienes y Servicios para Liceo Llano Blanco F-908 | largest line: Adquisicion de pizarras interactivas | [29-06-001] Equipos Computacionales y Periféricos | planned 2026-03 | Procedimiento concursal | 42 lines | CLP 278839548 (3401-75-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2026-06-29.  
  **Happened** 2026-05-12, 101 days later: I MUNICIPALIDAD DE LOS ANGELES [unit 3401], OBTENCIÓN SELLO VERDE Y TC6 PARA LICEO LLANO BLANCO. [mercadopublico:2409-23-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=2409-23-LE26)

Signals with no tender (false alarms): 2022-03-24 DIRECCION DE EDUCACION PUBLICA [unit 1002584] (1002584-42-PC22); 2022-03-24 I MUNICIPALIDAD DE PUTAENDO [unit 3615] (3615-69-PC22); 2023-07-10 I MUNICIPALIDAD DE MAIPU [unit 3759] (3759-157-PC23).
Tenders with no signal (misses): [mercadopublico:2297-43-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=2297-43-LE26) 2026-11-20; [mercadopublico:2678-15-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=2678-15-LE26) 2026-11-20; [mercadopublico:1173803-1-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1173803-1-LE26) 2026-11-19.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-03 to 2026-11-21; plus lab/corpus_extra/w4pw-cl-licitaciones.jsonl (434196 tenders). Thresholds: lab/bench.py, top of file.

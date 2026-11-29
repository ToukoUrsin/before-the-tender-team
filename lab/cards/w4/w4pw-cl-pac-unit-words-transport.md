# PARTIAL: Chile: plan purchase then licitacion of the same unit with the purchase's words, transport

**Idea.** Sector cut of w4pw-cl-pac-unit-words.
**Rule.** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** ChileCompra Plan Anual de Compras, bulk files PAC_2022.zip, PAC_2023.zip, PAC_2026.zip (open data of Direccion ChileCompra)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.56 (95% interval 0.82 to 2.98) over a baseline of 10.0%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 140 in the file, 127 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 16%: 20 of 127 (95% interval 10% to 23%) |
| Baseline 1: same organisations, random days away from the signal's own window | 10.0% (organisation level; after the signal: 16%; n=127) |
| Baseline 2: matched organisations without the signal | 1.3% (462 control organisations) |
| Same organisations, same length of time just before the signal | 7.6% |
| Lift over random days | 1.56 (95% interval 0.82 to 2.98) |
| Lift over matched organisations | 9.76 (95% interval 2.41 to 39.54) |
| Lead time (signal to tender) | median 79.5 days; middle half 39.8 to 140.8; 85% at least 30 days ahead (n=20) |
| Real tenders in scope | 22829; caught 50 (0.2%); missed 22779 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how far from the planned month the tender may fall
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [0, 60] | 131 | 12% (16) | 0.1% (30 of 22829) | 2.10 |
| balanced | 120 | 127 | 16% (20) | 0.2% (50 of 22829) | 1.56 |
| wide | 240 | 115 | 20% (23) | 0.3% (70 of 22829) | 1.35 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 127 scoreable signals (need 30)
- PASS **hit rate**: 16%, 95% interval 10% to 23% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.56 (95% interval 0.82 to 2.98) over a baseline of 10.0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 9.76 (95% interval 2.41 to 39.54) over a baseline of 1.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 79.5 days (need 30)
- PASS **holds after the cut date**: cut 2023-07-10: before 17% (11 of 64), after 14% (9 of 63)

## Leakage
- Signals with any linked tender: 28. Tender on or before the signal (and none after): 1. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (10%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-07-10: before 17% (11 of 64), after 14% (9 of 63). Holds.

## Organisations
- 112 organisations in the signals, 107 found as buyers in the corpus (91 exact name, 0 by name inside name, 16 by key words, 0 by national id); 5 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-03-24: I MUNICIPALIDAD DE SANTIAGO [unit 2582], Sistema de Transporte Vecinal Comuna de Santiago | largest line: Sistema de Transporte Vecinal Comuna de Santiago | [22-09-003] Arriendo de Vehículos | planned 2022-07 | Licitación | 1 lines | CLP 130041000 (2582-5-PC22). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2022.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2022-10-29.  
  **Happened** 2022-06-06, 74 days later: I MUNICIPALIDAD DE SANTIAGO [unit 3573], Transporte Vecinal 2022-2026. [mercadopublico:2582-42-LR22](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=2582-42-LR22)
- **Saw** 2023-07-10: I MUNICIPALIDAD DE LAUTARO [unit 5098], REPUESTOS VEHICULOS EM GENERAL | largest line: REPUESTOS VEHICULOS EM GENERAL | [22-04-011] Repuestos y Accesorios para Mantenimiento y Repa | planned 2023-10 | Licitación | 1 lines | CLP 30000000 (5098-15-PC23). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2023.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2024-01-29.  
  **Happened** 2023-11-20, 133 days later: I MUNICIPALIDAD DE LAUTARO [unit 5098], SUMINISTRO REPUESTOS PARA VEHICULOS LIVIANOS Y CAM. [mercadopublico:4179-160-LE23](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=4179-160-LE23)
- **Saw** 2026-01-31: I MUNICIPALIDAD DE VICTORIA [unit 4629], SERVICIO GIRAS PEDAGOGICAS 2026 - 2028 | largest line: SERVICIO GIRAS PEDAGOGICAS 2026 - 2028 | [22-09-003] Arriendo de Vehículos | planned 2026-03 | Procedimiento concursal | 1 lines | CLP 120000000 (4629-16-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2026-06-29.  
  **Happened** 2026-03-11, 39 days later: I MUNICIPALIDAD DE VICTORIA [unit 4629], CONTRATO DE SUMINISTRO PARA GIRAS PEDAGOGICAS. [mercadopublico:3709-3-LP26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=3709-3-LP26)
- **Saw** 2026-01-31: I MUNICIPALIDAD DE VICTORIA [unit 4617], 4. Ctto. Suministro de servicio de vulcanizacion 2026-2028 | largest line: 4. Ctto. Suministro de servicio de vulcanizacion 2026-2028 | [22-04-011] Repuestos y Accesorios para Mantenimiento y Repa | planned 2026-02 | Procedimiento concursal | 1 lines | CLP 20000000 (4617-69-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2026-06-01.  
  **Happened** 2026-02-06, 6 days later: I MUNICIPALIDAD DE VICTORIA [unit 4617], Ctto. de Sum. de Servicio de Vulcanización año 2026-2028. [mercadopublico:3697-9-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=3697-9-LE26)
- **Saw** 2026-01-31: SUBSECRETARIA DEL MINISTERIO DE LA VIVIENDA Y URBANISMO [unit 1628], Servicio de Transportes para funcionarios SEREMI (Programa Barrios)-VALPARAISO | largest line: Servicio de Transportes para funcionarios SEREMI (Programa Barrios)-VALPARAISO | [22-08-007] Pasajes, Fletes y Bodegajes | planned 2026-07 | Procedimiento concursal | 1 lines | CLP 30000000 (1628-69-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2026-10-29.  
  **Happened** 2026-07-29, 179 days later: SUBSECRETARIA DEL MINISTERIO DE LA VIVIENDA Y URBANISMO [unit 1628], SERVICIO DE TRANSPORTE PRIVADO PARA FUNCIONARIOS DE PROGRAMAS SEREMI. [mercadopublico:632-7-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=632-7-LE26)

Signals with no tender (false alarms): 2022-03-24 SERVICIO DE SALUD COQUIMBO HOSPITAL DE O [unit 1057441] (1057441-30-PC22); 2022-03-24 UNIVERSIDAD DE PLAYA ANCHA DE CIENCIAS DE LA EDUCACION [unit 5385] (5385-14-PC22); 2026-01-31 MUNICIPALIDAD DE ALTO HOSPICIO [unit 4368] (4368-184-PC26).
Tenders with no signal (misses): [mercadopublico:2384-54-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=2384-54-LE26) 2026-11-20; [mercadopublico:3447-169-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=3447-169-LE26) 2026-11-19; [mercadopublico:14-37-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=14-37-LE26) 2026-11-18.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-03 to 2026-11-21; plus lab/corpus_extra/w4pw-cl-licitaciones.jsonl (434196 tenders). Thresholds: lab/bench.py, top of file.

# PARTIAL: Chile: plan purchase then licitacion of the same unit with the purchase's three rarest words (strict)

**Idea.** Every Chilean public body publishes its annual purchase plan in January with a planned month per purchase; the purchase's own words reappear in the tender title.
**Rule.** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's three most distinctive words, between 30 days before and 120 days after the first day of the planned month.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** ChileCompra Plan Anual de Compras, bulk files PAC_2022.zip, PAC_2023.zip, PAC_2026.zip (open data of Direccion ChileCompra)

**Verdict: PARTIAL.** fails: hit rate (11%, 95% interval 10.0% to 12% (lower end must reach 10%))

| | |
|---|---|
| Signals | 3452 in the file, 2996 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 11%: 331 of 2996 (95% interval 10.0% to 12%) |
| Baseline 1: same organisations, random days away from the signal's own window | 5.8% (organisation level; after the signal: 11%; n=2996) |
| Baseline 2: matched organisations without the signal | 0.8% (1266 control organisations) |
| Same organisations, same length of time just before the signal | 5.7% |
| Lift over random days | 1.90 (95% interval 1.59 to 2.26) |
| Lift over matched organisations | 14.35 (95% interval 9.44 to 21.81) |
| Lead time (signal to tender) | median 90.0 days; middle half 46.5 to 135.0; 84% at least 30 days ahead (n=331) |
| Real tenders in scope | 145919; caught 487 (0.3%); missed 145432 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how far from the planned month the tender may fall
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [0, 60] | 3104 | 6.6% (206) | 0.2% (250 of 145919) | 2.33 |
| balanced | 120 | 2996 | 11% (331) | 0.3% (487 of 145919) | 1.90 |
| wide | 240 | 2655 | 14% (385) | 0.5% (700 of 145919) | 1.59 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2996 scoreable signals (need 30)
- FAIL **hit rate**: 11%, 95% interval 10.0% to 12% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.90 (95% interval 1.59 to 2.26) over a baseline of 5.8%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 14.35 (95% interval 9.44 to 21.81) over a baseline of 0.8%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 90.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-07-10: before 11% (231 of 2080), after 11% (100 of 916)

## Leakage
- Signals with any linked tender: 471. Tender on or before the signal (and none after): 8. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 15 (4.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-07-10: before 11% (231 of 2080), after 11% (100 of 916). Holds.

## Organisations
- 948 organisations in the signals, 865 found as buyers in the corpus (700 exact name, 0 by name inside name, 165 by key words, 0 by national id); 83 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-03-24: I MUNICIPALIDAD DE CAUQUENES [unit 4372], CONTRATO SEGUROS VEHICULOS MUNICIPALES 2022 | largest line: CONTRATO SEGUROS VEHICULOS MUNICIPALES AÑO 2022 | [22-10-002] Primas y Gastos de Seguros | planned 2022-04 | Licitación | 1 lines | CLP 20000000 (4372-7-PC22). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2022.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's three most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2022-07-30.  
  **Happened** 2022-06-22, 90 days later: I MUNICIPALIDAD DE CAUQUENES [unit 2705], SUMINISTRO DE SEGUROS PARA VEHICULOS. [mercadopublico:1709-25-LE22](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1709-25-LE22)
- **Saw** 2022-03-24: I MUNICIPALIDAD DE SANTIAGO [unit 2582], Juguetes para navidad | largest line: Juguetes para navidad | [24-01] Transferencias Corrientes al Sector Privado | planned 2022-07 | Licitación | 1 lines | CLP 41508330 (2582-34-PC22). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2022.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's three most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2022-10-29.  
  **Happened** 2022-08-06, 135 days later: I MUNICIPALIDAD DE SANTIAGO [unit 3573], ADQUISICIÓN DE JUGUETES DE NAVIDAD 2022. [mercadopublico:2582-64-LE22](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=2582-64-LE22)
- **Saw** 2023-07-10: SERVICIO DE VIVIENDA Y URBANIZACION IX REGION [unit 712307], 40042162-0 Conservación Ciclovías Varias Comunas 2023-2024 | largest line: obra | [31-02-004] Obras Civiles - de Proyectos | planned 2023-08 | Licitación | 1 lines | CLP 99200000 (712307-15-PC23). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2023.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's three most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2023-11-29.  
  **Happened** 2023-07-28, 18 days later: SERVICIO DE VIVIENDA Y URBANIZACION IX REGION [unit 712307], CONSERVACIÓN CICLOVIAS ARAUCANIA 2023-2024, COMUNA DE TEMUCO. [mercadopublico:712307-72-O123](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=712307-72-O123)
- **Saw** 2026-01-31: I MUNICIPALIDAD DE TIRUA [unit 5770], Contrato suministro arriendo de impresoras, Dpto Salud Tirúa | largest line: Contrato suministro arriendo de impresoras, Dpto Salud Tirúa | [22-09-006] Arriendo de Equipos Informáticos | planned 2026-02 | Procedimiento concursal | 1 lines | CLP 20000000 (5770-21-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's three most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2026-06-01.  
  **Happened** 2026-03-18, 46 days later: I MUNICIPALIDAD DE TIRUA [unit 5770], SERVICIO DE ARRIENDO DE IMPRESORAS PARA EL DPTO S - Readjudicada en Id 4856-22-R126. [mercadopublico:4856-22-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=4856-22-LE26)
- **Saw** 2026-01-31: SUBSECRETARIA DEL MINISTERIO DE LA VIVIENDA Y URBANISMO [unit 1628], Servicio de Transportes para funcionarios SEREMI (Programa Barrios)-VALPARAISO | largest line: Servicio de Transportes para funcionarios SEREMI (Programa Barrios)-VALPARAISO | [22-08-007] Pasajes, Fletes y Bodegajes | planned 2026-07 | Procedimiento concursal | 1 lines | CLP 30000000 (1628-69-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's three most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2026-10-29.  
  **Happened** 2026-07-29, 179 days later: SUBSECRETARIA DEL MINISTERIO DE LA VIVIENDA Y URBANISMO [unit 1628], SERVICIO DE TRANSPORTE PRIVADO PARA FUNCIONARIOS DE PROGRAMAS SEREMI. [mercadopublico:632-7-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=632-7-LE26)

Signals with no tender (false alarms): 2022-03-24 DIRECCION DE EDUCACION PUBLICA [unit 1002584] (1002584-19-PC22); 2022-03-24 I MUNICIPALIDAD DE CABRERO [unit 4083] (4083-7-PC22); 2023-07-10 I MUNICIPALIDAD DE PENCO [unit 5407] (5407-1-PC23).
Tenders with no signal (misses): [mercadopublico:1057509-412-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1057509-412-LE26) 2026-11-20; [mercadopublico:1057931-25-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1057931-25-LE26) 2026-11-20; [mercadopublico:1057931-26-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1057931-26-LE26) 2026-11-20.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-03 to 2026-11-21; plus lab/corpus_extra/w4pw-cl-licitaciones.jsonl (434196 tenders). Thresholds: lab/bench.py, top of file.

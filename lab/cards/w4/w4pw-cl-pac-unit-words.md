# PROVEN: Chile: competitive purchase planned for a later month in the annual plan, then a licitacion of the same unit carrying the purchase's words

**Idea.** Every Chilean public body publishes its annual purchase plan in January with a planned month per purchase; the purchase's own words reappear in the tender title.
**Rule.** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** ChileCompra Plan Anual de Compras, bulk files PAC_2022.zip, PAC_2023.zip, PAC_2026.zip (open data of Direccion ChileCompra)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 3452 in the file, 2996 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 14%: 405 of 2996 (95% interval 12% to 15%) |
| Baseline 1: same organisations, random days away from the signal's own window | 8.1% (organisation level; after the signal: 14%; n=2996) |
| Baseline 2: matched organisations without the signal | 1.2% (1266 control organisations) |
| Same organisations, same length of time just before the signal | 8.3% |
| Lift over random days | 1.67 (95% interval 1.43 to 1.94) |
| Lift over matched organisations | 11.49 (95% interval 8.17 to 16.14) |
| Lead time (signal to tender) | median 88.0 days; middle half 45.0 to 135.0; 83% at least 30 days ahead (n=405) |
| Real tenders in scope | 145919; caught 720 (0.5%); missed 145199 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how far from the planned month the tender may fall
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [0, 60] | 3104 | 8.1% (252) | 0.3% (379 of 145919) | 1.94 |
| balanced | 120 | 2996 | 14% (405) | 0.5% (720 of 145919) | 1.67 |
| wide | 240 | 2655 | 18% (465) | 0.7% (1087 of 145919) | 1.48 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2996 scoreable signals (need 30)
- PASS **hit rate**: 14%, 95% interval 12% to 15% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.67 (95% interval 1.43 to 1.94) over a baseline of 8.1%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 11.49 (95% interval 8.17 to 16.14) over a baseline of 1.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 88.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-07-10: before 13% (279 of 2080), after 14% (126 of 916)

## Leakage
- Signals with any linked tender: 570. Tender on or before the signal (and none after): 8. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 18 (4.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-07-10: before 13% (279 of 2080), after 14% (126 of 916). Holds.

## Organisations
- 948 organisations in the signals, 865 found as buyers in the corpus (700 exact name, 0 by name inside name, 165 by key words, 0 by national id); 83 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-07-10: CENTRO DE REFERENCIA DE SALUD DE PENALOLEN CORDILLERA ORIENTE [unit 1031867], SERVICIOS PROFESIONALES PARA PROCEDIMIENTOS DE ENDOSCOPÍA | largest line: SERVICIO DE ENDOSCOPIA | [22-11-999] Otros Servicios Técnicos y Profesionales | planned 2023-08 | Licitación | 1 lines | CLP 148500000 (1031867-61-PC23). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2023.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2023-11-29.  
  **Happened** 2023-08-24, 45 days later: CENTRO DE REFERENCIA DE SALUD DE PENALOLEN CORDILLERA ORIENTE [unit 2968], SERVICIOS PROFESIONALES PROCEDIMIENTOS ENDOSCOPIA. [mercadopublico:1973-66-LQ23](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1973-66-LQ23)
- **Saw** 2023-07-10: I MUNICIPALIDAD DE MOSTAZAL [unit 3664], JUGUETES DE NAVIDAD | largest line: JUGUETES DE NAVIDAD | [24-01] Transferencias Corrientes al Sector Privado | planned 2023-09 | Licitación | 1 lines | CLP 50000000 (3664-37-PC23). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2023.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2023-12-30.  
  **Happened** 2023-11-22, 135 days later: I MUNICIPALIDAD DE MOSTAZAL [unit 3664], JUGUETES DE NAVIDAD 2023. [mercadopublico:2675-104-LE23](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=2675-104-LE23)
- **Saw** 2026-01-31: DIRECCION DE ABASTECIMIENTO DE LA ARMADA [unit 4161], DISPOSITIVOS DE ORTODONCIA | largest line: DISPOSITIVOS DE ORTODONICA | [22-04-005] Materiales y Útiles Quirúrgicos | planned 2026-04 | Procedimiento concursal | 1 lines | CLP 60000000 (4161-31-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2026-07-30.  
  **Happened** 2026-04-29, 88 days later: DIRECCION DE ABASTECIMIENTO DE LA ARMADA [unit 4161], DISPOSITIVOS DE ORTODONCIA. [mercadopublico:3240-9-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=3240-9-LE26)
- **Saw** 2026-01-31: SERVICIO DE SALUD VALDIVIA HOSPITAL DE C [unit 1057550], Equipos e Insumos Clinicos 29 | largest line: Estanteria Farmacia | [29-05-002] Adquisición de Maquinarias y Equipos para la Pro | planned 2026-02 | Procedimiento concursal | 28 lines | CLP 59821660 (1057550-67-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2026-06-01.  
  **Happened** 2026-02-19, 19 days later: SERVICIO DE SALUD VALDIVIA HOSPITAL DE C [unit 1057550], Mantencion a Central y Redes de Gases Clinicos. [mercadopublico:1057550-6-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1057550-6-LE26)
- **Saw** 2026-01-31: SUBSECRETARIA DEL MINISTERIO DE LA VIVIENDA Y URBANISMO [unit 1628], Servicio de Transportes para funcionarios SEREMI (Programa Barrios)-VALPARAISO | largest line: Servicio de Transportes para funcionarios SEREMI (Programa Barrios)-VALPARAISO | [22-08-007] Pasajes, Fletes y Bodegajes | planned 2026-07 | Procedimiento concursal | 1 lines | CLP 30000000 (1628-69-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2026-10-29.  
  **Happened** 2026-07-29, 179 days later: SUBSECRETARIA DEL MINISTERIO DE LA VIVIENDA Y URBANISMO [unit 1628], SERVICIO DE TRANSPORTE PRIVADO PARA FUNCIONARIOS DE PROGRAMAS SEREMI. [mercadopublico:632-7-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=632-7-LE26)

Signals with no tender (false alarms): 2022-03-24 DIRECCION DE EDUCACION PUBLICA [unit 1002584] (1002584-19-PC22); 2022-03-24 DIRECCION DE ABASTECIMIENTO DE LA ARMADA [unit 4051] (4051-23-PC22); 2023-07-10 I MUNICIPALIDAD DE NACIMIENTO [unit 5268] (5268-33-PC23).
Tenders with no signal (misses): [mercadopublico:1057509-412-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1057509-412-LE26) 2026-11-20; [mercadopublico:1057931-25-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1057931-25-LE26) 2026-11-20; [mercadopublico:1057931-26-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1057931-26-LE26) 2026-11-20.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-03 to 2026-11-21; plus lab/corpus_extra/w4pw-cl-licitaciones.jsonl (434196 tenders). Thresholds: lab/bench.py, top of file.

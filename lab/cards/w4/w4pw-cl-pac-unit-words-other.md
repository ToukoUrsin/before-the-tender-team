# PROVEN: Chile: plan purchase then licitacion of the same unit with the purchase's words, other

**Idea.** Sector cut of w4pw-cl-pac-unit-words.
**Rule.** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** ChileCompra Plan Anual de Compras, bulk files PAC_2022.zip, PAC_2023.zip, PAC_2026.zip (open data of Direccion ChileCompra)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1963 in the file, 1700 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 15%: 257 of 1700 (95% interval 13% to 17%) |
| Baseline 1: same organisations, random days away from the signal's own window | 8.9% (organisation level; after the signal: 15%; n=1700) |
| Baseline 2: matched organisations without the signal | 1.5% (1221 control organisations) |
| Same organisations, same length of time just before the signal | 7.8% |
| Lift over random days | 1.70 (95% interval 1.40 to 2.05) |
| Lift over matched organisations | 10.10 (95% interval 6.76 to 15.08) |
| Lead time (signal to tender) | median 94.0 days; middle half 46.0 to 137.0; 82% at least 30 days ahead (n=257) |
| Real tenders in scope | 123583; caught 431 (0.4%); missed 123152 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how far from the planned month the tender may fall
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [0, 60] | 1759 | 9.0% (158) | 0.2% (229 of 123583) | 2.01 |
| balanced | 120 | 1700 | 15% (257) | 0.4% (431 of 123583) | 1.70 |
| wide | 240 | 1490 | 20% (294) | 0.5% (595 of 123583) | 1.46 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1700 scoreable signals (need 30)
- PASS **hit rate**: 15%, 95% interval 13% to 17% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.70 (95% interval 1.40 to 2.05) over a baseline of 8.9%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 10.10 (95% interval 6.76 to 15.08) over a baseline of 1.5%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 94.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-07-10: before 16% (185 of 1163), after 13% (72 of 537)

## Leakage
- Signals with any linked tender: 348. Tender on or before the signal (and none after): 1. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 11 (4.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-07-10: before 16% (185 of 1163), after 13% (72 of 537). Holds.

## Organisations
- 736 organisations in the signals, 678 found as buyers in the corpus (551 exact name, 0 by name inside name, 127 by key words, 0 by national id); 58 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-03-24: SERVICIO DE VIVIENDA Y URBANIZACION IX REGION [unit 712307], 40019596-0. Mejoramiento Acceso Capitán Pastene, Lumaco. | largest line: 40019596-0. Asesoría Mejoramiento Acceso Capitán Pastene, Lumaco. | [31-01-002] Consultorías - Estudios Básicos | planned 2022-05 | Licitación | 1 lines | CLP 41760000 (712307-12-PC22). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2022.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2022-08-29.  
  **Happened** 2022-04-13, 20 days later: SERVICIO DE VIVIENDA Y URBANIZACION IX REGION [unit 712307], Diseño Mejoramiento Acceso Capitán Pastene Lumaco. [mercadopublico:712307-24-LE22](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=712307-24-LE22)
- **Saw** 2023-07-10: SERVICIO DE REGISTRO CIVIL E IDENTIFICACION [unit 2344], Servicios de Aseo, Para Las Oficinas del Servicio de Registro Civil E Identificación de Puerto Varas, Alerce y Castro | largest line: Servicios de Aseo, Para Las Oficinas del Servicio de Registro Civil E Identifica | [22-08-001] Servicios de Aseo | planned 2023-09 | Licitación | 1 lines | CLP 235620 (2344-14-PC23). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2023.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2023-12-30.  
  **Happened** 2023-11-24, 137 days later: SERVICIO DE REGISTRO CIVIL E IDENTIFICACION [unit 2344], SERVICIOS DE ASEO REGISTRO CIVIL. [mercadopublico:1348-19-LP23](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1348-19-LP23)
- **Saw** 2026-01-31: I MUNICIPALIDAD DE LOS ANGELES [unit 3400], Mantención servicios de alcantarillados de aguas servidas | largest line: Suministro de servicio de Mantención, limpieza y desobstrucción de colector de a | [22-08-001] Servicios de Aseo | planned 2026-05 | Procedimiento concursal | 1 lines | CLP 35000000 (3400-517-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2026-08-29.  
  **Happened** 2026-05-05, 94 days later: I MUNICIPALIDAD DE LOS ANGELES [unit 3400], DISEÑO PARA CONSERVACIÓN DE SISTEMA DE ALCANTARILLADO SAN CARLOS DE PURÉN. - Readjudicada en Id 2408-365-R126. [mercadopublico:2408-365-LE25](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=2408-365-LE25)
- **Saw** 2026-01-31: SUBSECRETARIA DEL MINISTERIO DE EDUCACION PUBLICA [unit 1588], TEXTOS ESCOLARES - UCE | largest line: Adquisición del servicio de impresión textos escolares de NT1 a 4° año medio aso | Otros | planned 2026-02 | Procedimiento concursal | 3 lines | CLP 19713720000 (1588-20-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2026-06-01.  
  **Happened** 2026-03-18, 46 days later: SUBSECRETARIA DEL MINISTERIO DE EDUCACION PUBLICA [unit 1588], SERVICIO DE IMPRESIÓN DE TEXTOS ESCOLARES AÑO 2027. [mercadopublico:592-12-LR26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=592-12-LR26)
- **Saw** 2026-01-31: SUBSECRETARIA DEL MINISTERIO DE LA VIVIENDA Y URBANISMO [unit 1628], Servicio de Transportes para funcionarios SEREMI (PGC)-VALPARAISO | largest line: Servicio de Transportes para funcionarios SEREMI (PGC)-VALPARAISO | Otros | planned 2026-07 | Procedimiento concursal | 1 lines | CLP 30000000 (1628-70-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2026-10-29.  
  **Happened** 2026-07-29, 179 days later: SUBSECRETARIA DEL MINISTERIO DE LA VIVIENDA Y URBANISMO [unit 1628], SERVICIO DE TRANSPORTE PRIVADO PARA FUNCIONARIOS DE PROGRAMAS SEREMI. [mercadopublico:632-7-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=632-7-LE26)

Signals with no tender (false alarms): 2022-03-24 DIRECCION DE EDUCACION PUBLICA [unit 1002584] (1002584-19-PC22); 2022-03-24 I MUNICIPALIDAD DE PANGUIPULLI [unit 4984] (4984-1-PC22); 2023-07-10 SERVICIO NACIONAL DEL PATRIMONIO CULTURAL [unit 622844] (622844-3-PC23).
Tenders with no signal (misses): [mercadopublico:1057509-412-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1057509-412-LE26) 2026-11-20; [mercadopublico:1116005-11-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1116005-11-LE26) 2026-11-20; [mercadopublico:2297-43-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=2297-43-LE26) 2026-11-20.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-03 to 2026-11-21; plus lab/corpus_extra/w4pw-cl-licitaciones.jsonl (434196 tenders). Thresholds: lab/bench.py, top of file.

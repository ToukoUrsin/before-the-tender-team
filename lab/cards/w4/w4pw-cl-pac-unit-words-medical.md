# PARTIAL: Chile: plan purchase then licitacion of the same unit with the purchase's words, medical

**Idea.** Sector cut of w4pw-cl-pac-unit-words.
**Rule.** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** ChileCompra Plan Anual de Compras, bulk files PAC_2022.zip, PAC_2023.zip, PAC_2026.zip (open data of Direccion ChileCompra)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.95 (95% interval 0.92 to 4.14) over a baseline of 8.8%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 106 in the file, 96 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 18%: 17 of 96 (95% interval 11% to 27%) |
| Baseline 1: same organisations, random days away from the signal's own window | 8.8% (organisation level; after the signal: 18%; n=96) |
| Baseline 2: matched organisations without the signal | 3.3% (237 control organisations) |
| Same organisations, same length of time just before the signal | 14% |
| Lift over random days | 1.95 (95% interval 0.92 to 4.14) |
| Lift over matched organisations | 4.73 (95% interval 1.60 to 14.01) |
| Lead time (signal to tender) | median 61.0 days; middle half 48.0 to 97.0; 88% at least 30 days ahead (n=17) |
| Real tenders in scope | 17626; caught 33 (0.2%); missed 17593 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how far from the planned month the tender may fall
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [0, 60] | 98 | 10% (10) | 0.1% (14 of 17626) | 1.72 |
| balanced | 120 | 96 | 18% (17) | 0.2% (33 of 17626) | 1.95 |
| wide | 240 | 84 | 18% (15) | 0.4% (64 of 17626) | 1.38 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 96 scoreable signals (need 30)
- PASS **hit rate**: 18%, 95% interval 11% to 27% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.95 (95% interval 0.92 to 4.14) over a baseline of 8.8%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 4.73 (95% interval 1.60 to 14.01) over a baseline of 3.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 61.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-07-10: before 12% (7 of 57), after 26% (10 of 39)

## Leakage
- Signals with any linked tender: 23. Tender on or before the signal (and none after): 2. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-07-10: before 12% (7 of 57), after 26% (10 of 39). Holds.

## Organisations
- 59 organisations in the signals, 57 found as buyers in the corpus (52 exact name, 0 by name inside name, 5 by key words, 0 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-03-24: DIRECCION SERVICIO DE SALUD TALCAHUANO [unit 1057541], PROGRAMA FONDO DE FARMACIA (INSUMOS ULCERA VENOSA) | largest line: PROGRAMA FONDO DE FARMACIA (INSUMOS ULCERA VENOSA) | [22-04-005] Materiales y Útiles Quirúrgicos | planned 2022-05 | Licitación | 1 lines | CLP 32331109 (1057541-50-PC22). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2022.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2022-08-29.  
  **Happened** 2022-05-11, 48 days later: DIRECCION SERVICIO DE SALUD TALCAHUANO [unit 1057541], ADQUISICION DE INSUMOS CLINICOS. [mercadopublico:1057541-15-LE22](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1057541-15-LE22)
- **Saw** 2022-03-24: SERVICIO DE SALUD AYSEN CARLOS IBANEZ DEL CAMPO [unit 1078779], Equipos y Equipamientos Reposición PSR Cerro Castillo | largest line: Equipos y Equipamientos Reposición PSR Cerro Castillo | [31-02-006] Equipos - de Proyectos | planned 2022-06 | Licitación | 1 lines | CLP 110768000 (1078779-3-PC22). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2022.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2022-09-29.  
  **Happened** 2022-06-29, 97 days later: SERVICIO DE SALUD AYSEN CARLOS IBANEZ DEL CAMPO [unit 1078779], AITO ADMINISTRATIVO REPOSICIÓN PSR CASTILLO. [mercadopublico:1078779-9-LE22](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1078779-9-LE22)
- **Saw** 2022-03-24: SERVICIO DE SALUD ORIENTE HOSPITAL DEL SALVADOR [unit 1057489], OSTEOSINTESIS MAXILAR | largest line: OSTEOSINTESIS MAXILAR | [22-04-005] Materiales y Útiles Quirúrgicos | planned 2022-07 | Licitación | 1 lines | CLP 200000000 (1057489-80-PC22). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2022.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2022-10-29.  
  **Happened** 2022-08-03, 132 days later: SERVICIO DE SALUD ORIENTE HOSPITAL DEL SALVADOR [unit 1057489], Convenio de Suministro de Osteosíntesis Maxilar con incorporación de equipamiento por 36 meses para el Hospital del Salvador. [mercadopublico:1057489-352-LQ22](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1057489-352-LQ22)
- **Saw** 2026-01-31: SERVICIO SALUD DEL RELONCAVI [unit 3135], Otros Insumos clínicos | largest line: Otros Insumos clínicos | [22-04-005] Materiales y Útiles Quirúrgicos | planned 2026-02 | Procedimiento concursal | 1 lines | CLP 40000000 (3135-26-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2026-06-01.  
  **Happened** 2026-04-02, 61 days later: SERVICIO SALUD DEL RELONCAVI [unit 3135], Insumos y Reactivos de Laboratorio H. Futaleufu. [mercadopublico:2140-4-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=2140-4-LE26)
- **Saw** 2026-01-31: SERVICIO DE SALUD VALDIVIA HOSPITAL DE C [unit 1057550], Equipos e Insumos Clinicos 29 | largest line: Estanteria Farmacia | [29-05-002] Adquisición de Maquinarias y Equipos para la Pro | planned 2026-02 | Procedimiento concursal | 28 lines | CLP 59821660 (1057550-67-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2026-06-01.  
  **Happened** 2026-02-19, 19 days later: SERVICIO DE SALUD VALDIVIA HOSPITAL DE C [unit 1057550], Mantencion a Central y Redes de Gases Clinicos. [mercadopublico:1057550-6-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1057550-6-LE26)

Signals with no tender (false alarms): 2022-03-24 SERV SALUD METROPOLITANO CENTRAL HOSPITAL CLINICO SAN BORJA ARRIARAN [unit 1057049] (1057049-8-PC22); 2022-03-24 SERVICIO DE SALUD VALPARAISO SAN ANTONIO [unit 1952] (1952-46-PC22); 2026-01-31 SERVICIO DE SALUD ORIENTE HOSPITAL LUIS CALVO MACKENNA [unit 1057491] (1057491-64-PC26).
Tenders with no signal (misses): [mercadopublico:1057931-25-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1057931-25-LE26) 2026-11-20; [mercadopublico:1057931-26-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1057931-26-LE26) 2026-11-20; [mercadopublico:1057931-27-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1057931-27-LE26) 2026-11-20.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-03 to 2026-11-21; plus lab/corpus_extra/w4pw-cl-licitaciones.jsonl (434196 tenders). Thresholds: lab/bench.py, top of file.

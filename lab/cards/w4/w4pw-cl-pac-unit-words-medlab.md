# PARTIAL: Chile: plan purchase then licitacion of the same unit with the purchase's words, medical and lab together

**Idea.** Sector cut of w4pw-cl-pac-unit-words: the medical and the lab cut in one file, because the lab cut alone has fewer than 30 scoreable signals.
**Rule.** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** ChileCompra Plan Anual de Compras, bulk files PAC_2022.zip, PAC_2023.zip, PAC_2026.zip (open data of Direccion ChileCompra)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 2.06 (95% interval 1.06 to 3.99) over a baseline of 9.0%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 141 in the file, 121 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 19%: 23 of 121 (95% interval 13% to 27%) |
| Baseline 1: same organisations, random days away from the signal's own window | 9.0% (organisation level; after the signal: 19%; n=121) |
| Baseline 2: matched organisations without the signal | 3.1% (286 control organisations) |
| Same organisations, same length of time just before the signal | 18% |
| Lift over random days | 2.06 (95% interval 1.06 to 3.99) |
| Lift over matched organisations | 5.47 (95% interval 2.02 to 14.81) |
| Lead time (signal to tender) | median 65.0 days; middle half 49.0 to 125.0; 91% at least 30 days ahead (n=23) |
| Real tenders in scope | 19792; caught 41 (0.2%); missed 19751 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how far from the planned month the tender may fall
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [0, 60] | 126 | 11% (14) | 0.1% (18 of 19792) | 2.19 |
| balanced | 120 | 121 | 19% (23) | 0.2% (41 of 19792) | 2.06 |
| wide | 240 | 101 | 20% (20) | 0.4% (79 of 19792) | 1.41 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 121 scoreable signals (need 30)
- PASS **hit rate**: 19%, 95% interval 13% to 27% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 2.06 (95% interval 1.06 to 3.99) over a baseline of 9.0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 5.47 (95% interval 2.02 to 14.81) over a baseline of 3.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 65.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-07-10: before 15% (11 of 73), after 25% (12 of 48)

## Leakage
- Signals with any linked tender: 33. Tender on or before the signal (and none after): 2. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-07-10: before 15% (11 of 73), after 25% (12 of 48). Holds.

## Organisations
- 77 organisations in the signals, 70 found as buyers in the corpus (62 exact name, 0 by name inside name, 8 by key words, 0 by national id); 7 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-03-24: DIRECCION SERVICIO DE SALUD TALCAHUANO [unit 1057931], Adquisición equipos Hospital Las Higueras | largest line: Equipos medicos | [31-02-006] Equipos - de Proyectos | planned 2022-05 | Licitación | 1 lines | CLP 800000000 (1057931-16-PC22). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2022.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2022-08-29.  
  **Happened** 2022-07-20, 118 days later: DIRECCION SERVICIO DE SALUD TALCAHUANO [unit 1057931], Ad. Equipos Hospital Las Higueras. [mercadopublico:1057931-17-LP22](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1057931-17-LP22)
- **Saw** 2023-07-10: CORP MUNICIPAL DE CONCHALI DE EDUCACION SALUD Y ATENCION DE MENORES [unit 1247209], Adquisición de Insumos Médicos | largest line: Licitación de Insumos Médicos | [22-04-003] Productos Químicos | planned 2023-08 | Licitación | 1 lines | CLP 169396000 (1247209-4-PC23). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2023.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2023-11-29.  
  **Happened** 2023-08-28, 49 days later: CORP MUNICIPAL DE CONCHALI DE EDUCACION SALUD Y ATENCION DE MENORES [unit 1247197], Adquisición de materiales e insumos de salud. [mercadopublico:1247197-77-LE23](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1247197-77-LE23)
- **Saw** 2023-07-10: CENTRO DE REFERENCIA DE SALUD DE PENALOLEN CORDILLERA ORIENTE [unit 1031867], SUMINISTRO CONTROLES DE CALIDAD LABORATORIO | largest line: CONTROL DE CALIDAD HORMONA LYPHOCHEK IMMUNOASSAY BR 370 | [22-04-003] Productos Químicos | planned 2023-11 | Licitación | 8 lines | CLP 41790000 (1031867-86-PC23). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2023.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2024-02-29.  
  **Happened** 2024-01-11, 185 days later: CENTRO DE REFERENCIA DE SALUD DE PENALOLEN CORDILLERA ORIENTE [unit 2968], SUMINISTRO CONTROLES DE CALIDAD LABORATORIO. [mercadopublico:1973-4-LP24](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1973-4-LP24)
- **Saw** 2026-01-31: SERVICIO DE SALUD COQUIMBO HOSPITAL DE COQUIMBO [unit 3121], C.S. VESTIMENTA DESCARTABLE | largest line: COMPRESAS QUIRÚRGICAS 45X45 CON RADIO OPACO, ESTÉRIL | [22-04-005] Materiales y Útiles Quirúrgicos | planned 2026-02 | Procedimiento concursal | 9 lines | CLP 405036000 (3121-48-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2026-06-01.  
  **Happened** 2026-04-06, 65 days later: SERVICIO DE SALUD COQUIMBO HOSPITAL DE COQUIMBO [unit 3121], CONVENIO POR SUMINISTROS DE VESTIMENTA QUIRÚRGICA DESCARTABLE PARA EL HOSPITAL SAN PABLO DE COQUIMBO POR 14 MESES. [mercadopublico:2126-46-LR26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=2126-46-LR26)
- **Saw** 2026-01-31: SERVICIO DE SALUD OSORNO [unit 1057922], CONSTRUCCION CESFAM CON SAR CHUYACA OSORNO | largest line: Equipo Medico | [31-02-006] Equipos - de Proyectos | planned 2026-04 | Procedimiento concursal | 2 lines | CLP 251653000 (1057922-7-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2026-07-30.  
  **Happened** 2026-03-10, 38 days later: SERVICIO DE SALUD OSORNO [unit 1057922], ADQUISICION DE EQUIPAMIENTO MEDICO PARA CESFAM CON SAR CHUYACA. [mercadopublico:1057922-11-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1057922-11-LE26)

Signals with no tender (false alarms): 2022-03-24 SERV SALUD METROPOLITANO CENTRAL HOSPITAL CLINICO SAN BORJA ARRIARAN [unit 1057049] (1057049-8-PC22); 2022-03-24 Comité SEP [unit 2408] (2408-336-PC22); 2026-01-31 SERVICIO DE SALUD ORIENTE HOSPITAL LUIS CALVO MACKENNA [unit 1057491] (1057491-53-PC26).
Tenders with no signal (misses): [mercadopublico:1057931-25-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1057931-25-LE26) 2026-11-20; [mercadopublico:1057931-26-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1057931-26-LE26) 2026-11-20; [mercadopublico:1057931-27-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1057931-27-LE26) 2026-11-20.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-03 to 2026-11-21; plus lab/corpus_extra/w4pw-cl-licitaciones.jsonl (434196 tenders). Thresholds: lab/bench.py, top of file.

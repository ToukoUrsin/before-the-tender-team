# PARTIAL: Chile: plan purchase then licitacion of the same unit with the purchase's words, lab

**Idea.** Sector cut of w4pw-cl-pac-unit-words.
**Rule.** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** ChileCompra Plan Anual de Compras, bulk files PAC_2022.zip, PAC_2023.zip, PAC_2026.zip (open data of Direccion ChileCompra)

**Verdict: PARTIAL.** fails: enough signals (25 scoreable signals (need 30)); fails: beats the same organisations on random days (lift 1.75 (95% interval 0.55 to 5.53) over a baseline of 13%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 5.91 (95% interval 0.84 to 41.38) over a baseline of 2.4%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2026-01-31: before 24% (6 of 25), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 35 in the file, 25 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 24%: 6 of 25 (95% interval 12% to 43%) |
| Baseline 1: same organisations, random days away from the signal's own window | 13% (organisation level; after the signal: 24%; n=25) |
| Baseline 2: matched organisations without the signal | 2.4% (94 control organisations) |
| Same organisations, same length of time just before the signal | 31% |
| Lift over random days | 1.75 (95% interval 0.55 to 5.53) |
| Lift over matched organisations | 5.91 (95% interval 0.84 to 41.38) |
| Lead time (signal to tender) | median 130.0 days; middle half 57.0 to 183.5; 100% at least 30 days ahead (n=6) |
| Real tenders in scope | 6585; caught 8 (0.1%); missed 6577 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how far from the planned month the tender may fall
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [0, 60] | 28 | 14% (4) | 0.1% (4 of 6585) | 2.16 |
| balanced | 120 | 25 | 24% (6) | 0.1% (8 of 6585) | 1.75 |
| wide | 240 | 17 | 29% (5) | 0.2% (15 of 6585) | 1.43 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 25 scoreable signals (need 30)
- PASS **hit rate**: 24%, 95% interval 12% to 43% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.75 (95% interval 0.55 to 5.53) over a baseline of 13%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 5.91 (95% interval 0.84 to 41.38) over a baseline of 2.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 130.0 days (need 30)
- FAIL **holds after the cut date**: cut 2026-01-31: before 24% (6 of 25), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 10. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-01-31: before 24% (6 of 25), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 25 organisations in the signals, 19 found as buyers in the corpus (16 exact name, 0 by name inside name, 3 by key words, 0 by national id); 6 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-07-10: MINISTERIO DE OBRAS PUBLICAS DIREC CION GRAL DE OO PP DCYF [unit 2276], CEMENTO ALTA RESISTENCIA | largest line: CLORURO DE SODIO | [22-04-003] Productos Químicos | planned 2023-08 | Licitación | 1 lines | CLP 80000000 (2276-2-PC23). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2023.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2023-11-29.  
  **Happened** 2023-08-28, 49 days later: MINISTERIO DE OBRAS PUBLICAS DIREC CION GRAL DE OO PP DCYF [unit 2276], CEMENTO ALTA RESISTENCIA. [mercadopublico:1280-29-LQ23](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1280-29-LQ23)
- **Saw** 2023-07-10: CORP MUNICIPAL DE CONCHALI DE EDUCACION SALUD Y ATENCION DE MENORES [unit 1247209], Adquisición de Insumos Médicos | largest line: Licitación de Insumos Médicos | [22-04-003] Productos Químicos | planned 2023-08 | Licitación | 1 lines | CLP 169396000 (1247209-4-PC23). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2023.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2023-11-29.  
  **Happened** 2023-08-28, 49 days later: CORP MUNICIPAL DE CONCHALI DE EDUCACION SALUD Y ATENCION DE MENORES [unit 1247197], Adquisición de materiales e insumos de salud. [mercadopublico:1247197-77-LE23](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1247197-77-LE23)
- **Saw** 2023-07-10: CENTRO DE REFERENCIA DE SALUD DE PENALOLEN CORDILLERA ORIENTE [unit 1031867], SUMINISTRO CONTROLES DE CALIDAD LABORATORIO | largest line: CONTROL DE CALIDAD HORMONA LYPHOCHEK IMMUNOASSAY BR 370 | [22-04-003] Productos Químicos | planned 2023-11 | Licitación | 8 lines | CLP 41790000 (1031867-86-PC23). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2023.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2024-02-29.  
  **Happened** 2024-01-11, 185 days later: CENTRO DE REFERENCIA DE SALUD DE PENALOLEN CORDILLERA ORIENTE [unit 2968], SUMINISTRO CONTROLES DE CALIDAD LABORATORIO. [mercadopublico:1973-4-LP24](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1973-4-LP24)
- **Saw** 2026-01-31: I MUNICIPALIDAD DE VICTORIA [unit 4617], 12. Ctto suministro de insumos veterinarios 2026-2028 | largest line: 12. Ctto suministro de insumos veterinarios 2026-2028 | [22-04-003] Productos Químicos | planned 2026-05 | Procedimiento concursal | 1 lines | CLP 77999992 (4617-77-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2026-08-29.  
  **Happened** 2026-04-22, 81 days later: I MUNICIPALIDAD DE VICTORIA [unit 4617], Ctto. de Sum. de Insumos Veterinarios y otros año 2026-2028.-. [mercadopublico:3697-23-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=3697-23-LE26)
- **Saw** 2026-01-31: SERVICIO DE SALUD OSORNO [unit 1057532], Convenio - COMPRA DE KITS PARA DETECCION DE VIRUS Y BACTERIAS RESPIRATORIAS POR METODO MOLECULAR RAPIDO (POC MOLECULAR) | largest line: Convenio Kit Point | [22-04-003] Productos Químicos | planned 2026-05 | Procedimiento concursal | 1 lines | CLP 35000000 (1057532-354-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2026-08-29.  
  **Happened** 2026-07-29, 179 days later: SERVICIO DE SALUD OSORNO [unit 1057532], ADQUISICIÓN DE KITS PARA DETECCIÓN DE VIRUS Y BACTERIAS RESPIRATORIAS POR MÉTODO INMUNOCROMATOGRÁFICO TEST RÁPIDO PARA EL SERVICIO DE SALUD OSORNO.. [mercadopublico:1057532-63-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1057532-63-LE26)

Signals with no tender (false alarms): 2022-03-24 SERVICIO DE SALUD COQUIMBO HOSPITAL DE O [unit 1057441] (1057441-17-PC22); 2022-03-24 POLICIA DE INVESTIGACIONES DE CHILE [unit 3947] (3947-54-PC22); 2026-01-31 SERVICIO DE SALUD ORIENTE HOSPITAL LUIS CALVO MACKENNA [unit 1057491] (1057491-43-PC26).
Tenders with no signal (misses): [mercadopublico:2133-103-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=2133-103-LE26) 2026-11-19; [mercadopublico:1280-54-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1280-54-LE26) 2026-11-18; [mercadopublico:5965-13-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=5965-13-LE26) 2026-11-18.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-03 to 2026-11-21; plus lab/corpus_extra/w4pw-cl-licitaciones.jsonl (434196 tenders). Thresholds: lab/bench.py, top of file.

# DEAD: Chile: plan purchase then licitacion of the same unit and family, lab

**Idea.** Sector cut of w4pw-cl-pac-unit-family.
**Rule.** If a Chilean buying unit's 2026 purchase plan, entered by December 2025, lists a competitive purchase of CLP 20 million or more for a month from February on, expect a licitacion from the same unit in the same product family between 30 days before and 60 days after the first day of that month.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** ChileCompra Plan Anual de Compras 2026 (bulk file PAC_2026.zip, open data of Direccion ChileCompra)

**Verdict: DEAD.** these organisations publish such a tender anyway: 70% of random days are followed by one inside the window, so the best possible lift is 1.43 and the measured one is 1.09

| | |
|---|---|
| Signals | 13 in the file, 13 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 77%: 10 of 13 (95% interval 50% to 92%) |
| Baseline 1: same organisations, random days away from the signal's own window | 70% (organisation level; after the signal: 77%; n=13) |
| Baseline 2: matched organisations without the signal | 74% (30 control organisations) |
| Same organisations, same length of time just before the signal | 54% |
| Lift over random days | 1.09 (95% interval 0.69 to 1.74) |
| Lift over matched organisations | 1.04 (95% interval 0.67 to 1.62) |
| Lead time (signal to tender) | median 82.0 days; middle half 61.0 to 160.0; 100% at least 30 days ahead (n=10) |
| Real tenders in scope | 58; caught 30 (52%); missed 28 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how far from the planned month the tender may fall
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [0, 31] | 13 | 54% (7) | 17% (10 of 58) | 1.13 |
| balanced | 60 | 13 | 77% (10) | 52% (30 of 58) | 1.09 |
| wide | [-60, 120] | 10 | 80% (8) | 78% (45 of 58) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 13 scoreable signals (need 30)
- PASS **hit rate**: 77%, 95% interval 50% to 92% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.09 (95% interval 0.69 to 1.74) over a baseline of 70%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.04 (95% interval 0.67 to 1.62) over a baseline of 74%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 82.0 days (need 30)
- FAIL **holds after the cut date**: cut 2026-01-31: before 77% (10 of 13), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 10. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-01-31: before 77% (10 of 13), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 7 organisations in the signals, 7 found as buyers in the corpus (7 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-01-31: SERVICIO DE SALUD OSORNO [unit 1057532], Compra Cintas de glicemia + equipos en comodato | [22-04-003] Productos Químicos | planned 2026-04 | Procedimiento concursal | 1 lines | CLP 57500000 (1057532-588-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's 2026 purchase plan, entered by December 2025, lists a competitive purchase of CLP 20 million or more for a month from February on, expect a licitacion from the same unit in the same product family between 30 days before and 60 days after the first day of that month. Window closes 2026-05-31.  
  **Happened** 2026-04-02, 61 days later: SERVICIO DE SALUD OSORNO [unit 1057532], Adquisición de Insumos clínicos año 2026 COSAM Rahue. [mercadopublico:1057532-36-L126](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1057532-36-L126)
- **Saw** 2026-01-31: SERVICIO DE SALUD ORIENTE HOSPITAL LUIS CALVO MACKENNA [unit 1057491], COMPRA DE PRODUCTOS QUÍMICOS E INSUMOS DE LABORATORIO | [22-04-003] Productos Químicos | planned 2026-05 | Procedimiento concursal | 1 lines | CLP 1595687040 (1057491-43-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's 2026 purchase plan, entered by December 2025, lists a competitive purchase of CLP 20 million or more for a month from February on, expect a licitacion from the same unit in the same product family between 30 days before and 60 days after the first day of that month. Window closes 2026-06-30.  
  **Happened** 2026-04-02, 61 days later: SERVICIO DE SALUD ORIENTE HOSPITAL LUIS CALVO MACKENNA [unit 1057491], CONTRATACION DEL SERVICIO DE MANTENCIÓN PREVENTIVA. [mercadopublico:1057491-45-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1057491-45-LE26)
- **Saw** 2026-01-31: SERVICIO DE SALUD COQUIMBO HOSPITAL DE COQUIMBO [unit 3121], C.S DE HEMODIALISIS CON EQUIPAMIENTO ASOCIADO | [22-04-003] Productos Químicos | planned 2026-06 | Procedimiento concursal | 1 lines | CLP 416001600 (3121-73-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's 2026 purchase plan, entered by December 2025, lists a competitive purchase of CLP 20 million or more for a month from February on, expect a licitacion from the same unit in the same product family between 30 days before and 60 days after the first day of that month. Window closes 2026-07-31.  
  **Happened** 2026-05-14, 103 days later: SERVICIO DE SALUD COQUIMBO HOSPITAL DE COQUIMBO [unit 3121], C.S. DE REACTIVOS PARA EXAMENES INFECTOLÓGICOS DE BIOLOGÍA MOLECULAR CON EQUIPAMIENTO ASOCIADO PARA HOSPITAL SAN PABLO DE COQUIMBO. [mercadopublico:2126-60-LR26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=2126-60-LR26)
- **Saw** 2026-01-31: I MUNICIPALIDAD DE FREIRE [unit 4854], Insumos de laboratorio | [22-04-003] Productos Químicos | planned 2026-03 | Procedimiento concursal | 1 lines | CLP 20000000 (4854-7-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's 2026 purchase plan, entered by December 2025, lists a competitive purchase of CLP 20 million or more for a month from February on, expect a licitacion from the same unit in the same product family between 30 days before and 60 days after the first day of that month. Window closes 2026-04-30.  
  **Happened** 2026-03-31, 59 days later: I MUNICIPALIDAD DE FREIRE [unit 4854], ADQUISICION DE INSUMOS TOMA DE MUESTRAS Y OTROS PRODUCTOS PARA USO EN LABORATORIO CESFAM FREIRE. [mercadopublico:3934-4-L126](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=3934-4-L126)
- **Saw** 2026-01-31: SERVICIO DE SALUD OSORNO [unit 1057532], Convenio - Suministro de oxígeno medicinal para Red de Hospitales de mediana y baja complejidad, SAMU y Cosam | [22-04-003] Productos Químicos | planned 2026-06 | Procedimiento concursal | 1 lines | CLP 296000000 (1057532-488-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's 2026 purchase plan, entered by December 2025, lists a competitive purchase of CLP 20 million or more for a month from February on, expect a licitacion from the same unit in the same product family between 30 days before and 60 days after the first day of that month. Window closes 2026-07-31.  
  **Happened** 2026-07-29, 179 days later: SERVICIO DE SALUD OSORNO [unit 1057532], ADQUISICIÓN DE KITS PARA DETECCIÓN DE VIRUS Y BACTERIAS RESPIRATORIAS POR MÉTODO INMUNOCROMATOGRÁFICO TEST RÁPIDO PARA EL SERVICIO DE SALUD OSORNO.. [mercadopublico:1057532-63-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1057532-63-LE26)

Signals with no tender (false alarms): 2026-01-31 I MUNICIPALIDAD DE NOGALES [unit 4544] (4544-174-PC26); 2026-01-31 I MUNICIPALIDAD DE VALLENAR [unit 3315] (3315-177-PC26); 2026-01-31 I MUNICIPALIDAD DE VICTORIA [unit 4617] (4617-77-PC26).
Tenders with no signal (misses): [mercadopublico:1057532-114-L126](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1057532-114-L126) 2026-11-12; [mercadopublico:2126-152-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=2126-152-LE26) 2026-11-10; [mercadopublico:1057532-111-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1057532-111-LE26) 2026-11-09.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-21; plus lab/corpus_extra/w4pw-cl-licitaciones.jsonl (185003 tenders). Thresholds: lab/bench.py, top of file.

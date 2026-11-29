# PARTIAL: Chile: plan purchase then licitacion of the same unit and family, energy

**Idea.** Sector cut of w4pw-cl-pac-unit-family.
**Rule.** If a Chilean buying unit's 2026 purchase plan, entered by December 2025, lists a competitive purchase of CLP 20 million or more for a month from February on, expect a licitacion from the same unit in the same product family between 30 days before and 60 days after the first day of that month.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** ChileCompra Plan Anual de Compras 2026 (bulk file PAC_2026.zip, open data of Direccion ChileCompra)

**Verdict: PARTIAL.** fails: enough signals (20 scoreable signals (need 30)); fails: beats the same organisations on random days (lift 1.17 (95% interval 0.49 to 2.77) over a baseline of 30%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.19 (95% interval 0.50 to 2.84) over a baseline of 29%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2026-01-31: before 35% (7 of 20), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 21 in the file, 20 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 35%: 7 of 20 (95% interval 18% to 57%) |
| Baseline 1: same organisations, random days away from the signal's own window | 30% (organisation level; after the signal: 35%; n=20) |
| Baseline 2: matched organisations without the signal | 29% (53 control organisations) |
| Same organisations, same length of time just before the signal | 20% |
| Lift over random days | 1.17 (95% interval 0.49 to 2.77) |
| Lift over matched organisations | 1.19 (95% interval 0.50 to 2.84) |
| Lead time (signal to tender) | median 102.0 days; middle half 67.0 to 109.5; 100% at least 30 days ahead (n=7) |
| Real tenders in scope | 28; caught 9 (32%); missed 19 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how far from the planned month the tender may fall
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [0, 31] | 20 | 10% (2) | 7.1% (2 of 28) | 0.80 |
| balanced | 60 | 20 | 35% (7) | 32% (9 of 28) | 1.17 |
| wide | [-60, 120] | 19 | 42% (8) | 46% (13 of 28) | 1.05 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 20 scoreable signals (need 30)
- PASS **hit rate**: 35%, 95% interval 18% to 57% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.17 (95% interval 0.49 to 2.77) over a baseline of 30%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.19 (95% interval 0.50 to 2.84) over a baseline of 29%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 102.0 days (need 30)
- FAIL **holds after the cut date**: cut 2026-01-31: before 35% (7 of 20), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 9. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-01-31: before 35% (7 of 20), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 18 organisations in the signals, 17 found as buyers in the corpus (17 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-01-31: DIRECCION DE ABASTECIMIENTO DE LA ARMADA [unit 4108], GAS PARA LA GOBERNACION MARITIMA DE PUNTA ARENAS Y UU.RR DEPENDIENTES | [22-05-003] Gas | planned 2026-04 | Procedimiento concursal | 1 lines | CLP 37714000 (4108-55-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's 2026 purchase plan, entered by December 2025, lists a competitive purchase of CLP 20 million or more for a month from February on, expect a licitacion from the same unit in the same product family between 30 days before and 60 days after the first day of that month. Window closes 2026-05-31.  
  **Happened** 2026-05-13, 102 days later: DIRECCION DE ABASTECIMIENTO DE LA ARMADA [unit 4108], REPUESTOS PARA EL BUQUE ARMADA ATF-60 LIENTUR.. [mercadopublico:3187-23-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=3187-23-LE26)
- **Saw** 2026-01-31: I MUNICIPALIDAD DE NOGALES [unit 4544], COMBUSTIBLE Y LUBRICANTES PARA VEHICULOS | [22-03-001] Combustibles y Lubricantes Para Vehículos | planned 2026-03 | Procedimiento concursal | 1 lines | CLP 30000000 (4544-169-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's 2026 purchase plan, entered by December 2025, lists a competitive purchase of CLP 20 million or more for a month from February on, expect a licitacion from the same unit in the same product family between 30 days before and 60 days after the first day of that month. Window closes 2026-04-30.  
  **Happened** 2026-04-08, 67 days later: I MUNICIPALIDAD DE NOGALES [unit 4544], MANT. DE 9 GRUPOS ELCTROGENOS SISTEMA AP EL MELON. [mercadopublico:3624-10-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=3624-10-LE26)
- **Saw** 2026-01-31: I MUNICIPALIDAD DE PADRE HURTADO [unit 4747], GAS (CARGAS) | [22-05-003] Gas | planned 2026-06 | Procedimiento concursal | 4 lines | CLP 24935000 (4747-26-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's 2026 purchase plan, entered by December 2025, lists a competitive purchase of CLP 20 million or more for a month from February on, expect a licitacion from the same unit in the same product family between 30 days before and 60 days after the first day of that month. Window closes 2026-07-31.  
  **Happened** 2026-05-14, 103 days later: I MUNICIPALIDAD DE PADRE HURTADO [unit 4747], Repuestos Automóviles. S.C 4860 y 4862. [mercadopublico:3827-23-L126](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=3827-23-L126)
- **Saw** 2026-01-31: DIRECCION DE ABASTECIMIENTO DE LA ARMADA [unit 4055], DEPARTAMENTO DE PLANES | [22-03-001] Combustibles y Lubricantes Para Vehículos | planned 2026-03 | Procedimiento concursal | 6 lines | CLP 405672184 (4055-27-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's 2026 purchase plan, entered by December 2025, lists a competitive purchase of CLP 20 million or more for a month from February on, expect a licitacion from the same unit in the same product family between 30 days before and 60 days after the first day of that month. Window closes 2026-04-30.  
  **Happened** 2026-03-31, 59 days later: DIRECCION DE ABASTECIMIENTO DE LA ARMADA [unit 4055], MOTORES FUERA DE BORDA.. [mercadopublico:3134-32-LP26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=3134-32-LP26)
- **Saw** 2026-01-31: SERVICIO NACIONAL DEL PATRIMONIO CULTURAL [unit 5350], Petroleo Diesel | [22-03-003] Combustibles y Lubricantes Para Calefacción | planned 2026-06 | Procedimiento concursal | 1 lines | CLP 23289586 (5350-29-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's 2026 purchase plan, entered by December 2025, lists a competitive purchase of CLP 20 million or more for a month from February on, expect a licitacion from the same unit in the same product family between 30 days before and 60 days after the first day of that month. Window closes 2026-07-31.  
  **Happened** 2026-05-27, 116 days later: SERVICIO NACIONAL DEL PATRIMONIO CULTURAL [unit 5350], Petroleo Diesel Para Caldera de calefacción. [mercadopublico:4434-1-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=4434-1-LE26)

Signals with no tender (false alarms): 2026-01-31 I MUNICIPALIDAD DE TIRUA [unit 5771] (5771-3-PC26); 2026-01-31 SERVICIO DE SALUD COQUIMBO HOSPITAL DE COQUIMBO [unit 3121] (3121-58-PC26); 2026-01-31 I MUNICIPALIDAD DE SAN IGNACIO [unit 4667] (4667-34-PC26).
Tenders with no signal (misses): [mercadopublico:1057534-57-L126](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1057534-57-L126) 2026-11-12; [mercadopublico:3933-64-L126](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=3933-64-L126) 2026-10-26; [mercadopublico:2126-127-LR26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=2126-127-LR26) 2026-10-13.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-21; plus lab/corpus_extra/w4pw-cl-licitaciones.jsonl (185003 tenders). Thresholds: lab/bench.py, top of file.

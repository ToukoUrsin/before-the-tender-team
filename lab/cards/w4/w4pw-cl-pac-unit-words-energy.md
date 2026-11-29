# PARTIAL: Chile: plan purchase then licitacion of the same unit with the purchase's words, energy

**Idea.** Sector cut of w4pw-cl-pac-unit-words.
**Rule.** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** ChileCompra Plan Anual de Compras, bulk files PAC_2022.zip, PAC_2023.zip, PAC_2026.zip (open data of Direccion ChileCompra)

**Verdict: PARTIAL.** fails: hit rate (19%, 95% interval 9.2% to 36% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 2.32 (95% interval 0.62 to 8.60) over a baseline of 7.4%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 13.00 (95% interval 0.76 to 221.27) over a baseline of 0%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 32 in the file, 31 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 19%: 6 of 31 (95% interval 9.2% to 36%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.4% (organisation level; after the signal: 19%; n=31) |
| Baseline 2: matched organisations without the signal | 0% (122 control organisations) |
| Same organisations, same length of time just before the signal | 0% |
| Lift over random days | 2.32 (95% interval 0.62 to 8.60) |
| Lift over matched organisations | 13.00 (95% interval 0.76 to 221.27) |
| Lead time (signal to tender) | median 91.5 days; middle half 49.8 to 133.2; 83% at least 30 days ahead (n=6) |
| Real tenders in scope | 9373; caught 10 (0.1%); missed 9363 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how far from the planned month the tender may fall
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [0, 60] | 32 | 6.2% (2) | 0.0% (2 of 9373) | 1.45 |
| balanced | 120 | 31 | 19% (6) | 0.1% (10 of 9373) | 2.32 |
| wide | 240 | 27 | 11% (3) | 0.1% (13 of 9373) | 1.33 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 31 scoreable signals (need 30)
- FAIL **hit rate**: 19%, 95% interval 9.2% to 36% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 2.32 (95% interval 0.62 to 8.60) over a baseline of 7.4%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 13.00 (95% interval 0.76 to 221.27) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 91.5 days (need 30)
- PASS **holds after the cut date**: cut 2023-07-10: before 7.7% (1 of 13), after 28% (5 of 18)

## Leakage
- Signals with any linked tender: 7. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (17%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-07-10: before 7.7% (1 of 13), after 28% (5 of 18). Holds.

## Organisations
- 28 organisations in the signals, 28 found as buyers in the corpus (23 exact name, 0 by name inside name, 5 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-01-31: I MUNICIPALIDAD DE TIRUA [unit 5770], Suministro de Provisión y Carga de combustible | largest line: Contrato suministro Combustible Caldera y Equipos Electrógenos | [22-03-003] Combustibles y Lubricantes Para Calefacción | planned 2026-05 | Procedimiento concursal | 1 lines | CLP 34000000 (5770-4-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2026-08-29.  
  **Happened** 2026-04-08, 67 days later: I MUNICIPALIDAD DE TIRUA [unit 5770], Suministro provisión y carga de combustible. [mercadopublico:4856-29-LP26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=4856-29-LP26)
- **Saw** 2026-01-31: DIRECCION DE ABASTECIMIENTO DE LA ARMADA [unit 4108], GAS PARA LA GOBERNACION MARITIMA DE PUNTA ARENAS Y UU.RR DEPENDIENTES | largest line: GAS PARA LA GOBERNACION MARITIMA DE PUNTA ARENAS Y UU.RR DEPENDIENTES | [22-05-003] Gas | planned 2026-04 | Procedimiento concursal | 1 lines | CLP 37714000 (4108-55-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2026-07-30.  
  **Happened** 2026-03-16, 44 days later: DIRECCION DE ABASTECIMIENTO DE LA ARMADA [unit 4108], PINTURAS Y ACCESORIOS DE PINTADO PARA SEÑALPAR.. [mercadopublico:3187-15-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=3187-15-LE26)
- **Saw** 2026-01-31: SERVICIO NACIONAL DEL PATRIMONIO CULTURAL [unit 5350], Petroleo Diesel | largest line: Petroleo Diesel | [22-03-003] Combustibles y Lubricantes Para Calefacción | planned 2026-06 | Procedimiento concursal | 1 lines | CLP 23289586 (5350-29-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2026-09-29.  
  **Happened** 2026-05-27, 116 days later: SERVICIO NACIONAL DEL PATRIMONIO CULTURAL [unit 5350], Petroleo Diesel Para Caldera de calefacción. [mercadopublico:4434-1-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=4434-1-LE26)
- **Saw** 2026-01-31: I MUNICIPALIDAD DE TIRUA [unit 5771], Plan de compras Leña seca por metro3 2026 Educación | largest line: Leña Seca por M3 Ana Molina | [22-03-003] Combustibles y Lubricantes Para Calefacción | planned 2026-03 | Procedimiento concursal | 14 lines | CLP 20000000 (5771-3-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2026-06-29.  
  **Happened** 2026-02-04, 4 days later: I MUNICIPALIDAD DE TIRUA [unit 5771], Leña Seca de Eucaliptus para Escuelas Municipales.. [mercadopublico:4857-22-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=4857-22-LE26)
- **Saw** 2026-01-31: SERVICIO DE SALUD COQUIMBO HOSPITAL DE COQUIMBO [unit 3121], SERVICIO DE TRANSPORTE DE MUESTRAS BIOLÓGICAS | largest line: SERVICIO DE TRANSPORTE DE MUESTRAS BIOLÓGICAS | [22-03-002] Combustibles y Lubricantes Para Maquinarias, Equ | planned 2026-04 | Procedimiento concursal | 1 lines | CLP 235008000 (3121-58-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2026-07-30.  
  **Happened** 2026-06-19, 139 days later: SERVICIO DE SALUD COQUIMBO HOSPITAL DE COQUIMBO [unit 3121], SERVICIOS DE TRANSPORTE DE MUESTRAS BIOLÓGICAS. [mercadopublico:2126-41-LP26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=2126-41-LP26)

Signals with no tender (false alarms): 2022-03-24 I MUNICIPALIDAD DE COIHUECO [unit 229] (229-53-PC22); 2023-07-10 DELEGACIÓN PRESIDENCIAL REGIONAL DE LA ARAUCANÍA [unit 2585] (2585-16-PC23); 2026-01-31 DIRECCION DE ABASTECIMIENTO DE LA ARMADA [unit 4055] (4055-27-PC26).
Tenders with no signal (misses): [mercadopublico:2467-123-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=2467-123-LE26) 2026-11-17; [mercadopublico:2467-126-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=2467-126-LE26) 2026-11-17; [mercadopublico:2467-130-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=2467-130-LE26) 2026-11-17.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-03 to 2026-11-21; plus lab/corpus_extra/w4pw-cl-licitaciones.jsonl (434196 tenders). Thresholds: lab/bench.py, top of file.

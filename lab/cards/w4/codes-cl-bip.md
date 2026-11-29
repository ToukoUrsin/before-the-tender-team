# PARTIAL: Chile: BIP code with a favourable recommendation (RS), then a Mercado Publico tender quoting the code

**Idea.** Every public investment project in Chile has a BIP code; when the project gets a favourable recommendation for execution, the buyer may tender and some buyers write the code in the tender text.
**Rule.** If a project in the Chilean investment bank (BIP) gets its first favourable recommendation (RS) for execution, expect a Mercado Publico tender quoting its BIP code within 180 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Banco Integrado de Proyectos, open CSV on BIDAT (Ministerio de Desarrollo Social y Familia, Chile)

**Verdict: PARTIAL.** fails: hit rate (1.5%, 95% interval 0.6% to 3.5% (lower end must reach 10%))

| | |
|---|---|
| Signals | 1769 in the file, 335 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 1.5%: 5 of 335 (95% interval 0.6% to 3.5%) |
| Baseline 1: same organisations, random days away from the signal's own window | 82% (organisation level; after the signal: 82%; n=11) |
| Baseline 2: matched organisations without the signal | 69% (51 control organisations) |
| Same organisations, same length of time just before the signal | 58% |
| Lift over random days | 1.00 (95% interval 0.66 to 1.51) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 0.98 (95% interval 0.79 to 1.21) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 3 of 37 codes ever seen in a notice |
| Lead time (signal to tender) | median 68.0 days; middle half 59.0 to 78.0; 100% at least 30 days ahead (n=5) |
| Real tenders in scope | 627; caught 6 (1.0%); missed 621 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 462 | 0.9% (4) | 0.3% (2 of 627) | 0.97 |
| balanced | 180 | 335 | 1.5% (5) | 1.0% (6 of 627) | 1.00 |
| wide | 270 | 256 | 1.9% (5) | 1.9% (12 of 627) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 335 scoreable signals (need 30)
- FAIL **hit rate**: 1.5%, 95% interval 0.6% to 3.5% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 3 of 37 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.66 to 1.51) over a baseline of 82%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 1769 of 1769 dates are estimates; scored 31 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 8.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 68.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-23: before 0.4% (1 of 235), after 4.0% (4 of 100)

## Leakage
- Signals with any linked tender: 37. Tender on or before the signal (and none after): 3. Same procedure as the signal: 0. Share not ahead: 8.1%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 1769. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 37; already in a notice on or before the signal date: 3; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-01-23: before 0.4% (1 of 235), after 4.0% (4 of 100). Holds.

## Organisations
- 427 organisations in the signals, 102 found as buyers in the corpus (10 exact name, 62 by name inside name, 30 by key words, 0 by national id); 325 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-10-31: SERVICIO SALUD ANTOFAGASTA, HABILITACION UNIDAD DE QUIMIOTERAPIA AMBULATORIA HOSPITAL CARLOS CISTERNAS DE CALAMA (CL-BIP-40058613). [source](https://bidat.gob.cl/details/ficha/dataset/registro-de-proyectos-de-inversion)  
  **Predicted** If a project in the Chilean investment bank (BIP) gets its first favourable recommendation (RS) for execution, expect a Mercado Publico tender quoting its BIP code within 180 days. Window closes 2025-04-29.  
  **Happened** 2024-12-13, 43 days later: SERVICIO DE SALUD ANTOFAGASTA DIRECCION, HABILITACION QUIMIOTERAPIA AMBULATORIA PP-185. [mercadopublico:769-151-LQ24](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=769-151-LQ24)
- **Saw** 2025-01-30: SERVICIO SALUD ATACAMA, CONSTRUCCION CENTRO DE SALUD MENTAL COMUNITARIO COSTA NORTE CALDERA (CL-BIP-40034437). [source](https://bidat.gob.cl/details/ficha/dataset/registro-de-proyectos-de-inversion)  
  **Predicted** If a project in the Chilean investment bank (BIP) gets its first favourable recommendation (RS) for execution, expect a Mercado Publico tender quoting its BIP code within 180 days. Window closes 2025-07-29.  
  **Happened** 2025-04-08, 68 days later: SERVICIO DE SALUD ATACAMA, CONSTRUCCION CESAMCO CALDERA BIP 40034437-0. [mercadopublico:1552-15-LR25](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1552-15-LR25)
- **Saw** 2025-02-22: SEREMI VIVIENDA REGION DE LOS RIOS, MEJORAMIENTO ESPACIO PUBLICO CALLE UNION DE LANCO (CL-BIP-40024477). [source](https://bidat.gob.cl/details/ficha/dataset/registro-de-proyectos-de-inversion)  
  **Predicted** If a project in the Chilean investment bank (BIP) gets its first favourable recommendation (RS) for execution, expect a Mercado Publico tender quoting its BIP code within 180 days. Window closes 2025-08-21.  
  **Happened** 2025-06-04, 102 days later: SERVICIO DE VIVIENDA Y URBANIZACION DE V, MEJORAMIENTO ESPACIO PUBLICO CALLE UNION DE LANCO. [mercadopublico:5751-18-O125](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=5751-18-O125)
- **Saw** 2025-03-16: SEREMI VIVIENDA REGION DEL LIBERTADOR GENERAL BERNARDO O'HIGGINS, CONSTRUCCION PROGRAMA DE PAVIMENTACIÓN PARTICIPATIVA 34 LLAMADO, VI REGIÓN (CL-BIP-40062221). [source](https://bidat.gob.cl/details/ficha/dataset/registro-de-proyectos-de-inversion)  
  **Predicted** If a project in the Chilean investment bank (BIP) gets its first favourable recommendation (RS) for execution, expect a Mercado Publico tender quoting its BIP code within 180 days. Window closes 2025-09-12.  
  **Happened** 2025-05-14, 59 days later: SERVICIO DE VIVIENDA Y URBANIZACION VI REGION, PAVIMENTACION PARTICIPATIVA 33 LLAMADO. [mercadopublico:642-24-O125](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=642-24-O125)
- **Saw** 2025-03-23: SEREMI VIVIENDA REGION DE ARICA Y PARINACOTA, CONSTRUCCION PAVIMENTOS PARTICIPATIVOS 33 LLAMADO, ARICA Y PARINACOTA (CL-BIP-40051582). [source](https://bidat.gob.cl/details/ficha/dataset/registro-de-proyectos-de-inversion)  
  **Predicted** If a project in the Chilean investment bank (BIP) gets its first favourable recommendation (RS) for execution, expect a Mercado Publico tender quoting its BIP code within 180 days. Window closes 2025-09-19.  
  **Happened** 2025-06-09, 78 days later: SERVICIO REGIONAL DE LA VIVIENDA Y URBAN, AFTO CONST. PAVIMENTO PART 33 LLAMADO ARICA. [mercadopublico:761984-15-LE25](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=761984-15-LE25)

Signals with no tender (false alarms): 2024-10-03 GOBIERNO REGIONAL - REGION DE AISEN DEL GENERAL CARLOS IBAÑEZ DEL CAMPO (CL-BIP-40050813); 2024-11-25 DIRECCION DE VIALIDAD MOP (CL-BIP-40050180); 2025-01-19 GOBIERNO REGIONAL - REGION METROPOLITANA DE SANTIAGO (CL-BIP-40002816).
Tenders with no signal (misses): [mercadopublico:1180703-75-L125](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1180703-75-L125) 2025-10-30; [mercadopublico:2359-16-LP25](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=2359-16-LP25) 2025-10-30; [mercadopublico:1180703-74-L125](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1180703-74-L125) 2025-10-29.

Corpus: 4,720,359 notices (2,120,847 calls), 2024-10-01 to 2025-10-30; plus lab/corpus_extra/w4ca-cl-bip.jsonl (984 tenders). Thresholds: lab/bench.py, top of file.

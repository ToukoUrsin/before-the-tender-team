# PARTIAL: Chile: 2026 plan, competitive purchase of any planned month, then licitacion of the same unit with the purchase's words

**Idea.** Every Chilean public body publishes its annual purchase plan in January with a planned month per purchase; the purchase's own words reappear in the tender title.
**Rule.** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** ChileCompra Plan Anual de Compras, bulk files PAC_2022.zip, PAC_2023.zip, PAC_2026.zip (open data of Direccion ChileCompra)

**Verdict: PARTIAL.** fails: holds after the cut date (cut 2026-01-31: before 12% (250 of 2172), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 2422 in the file, 2172 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 12%: 250 of 2172 (95% interval 10% to 13%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.9% (organisation level; after the signal: 12%; n=2172) |
| Baseline 2: matched organisations without the signal | 1.5% (1050 control organisations) |
| Same organisations, same length of time just before the signal | 9.2% |
| Lift over random days | 1.68 (95% interval 1.38 to 2.03) |
| Lift over matched organisations | 7.57 (95% interval 5.29 to 10.82) |
| Lead time (signal to tender) | median 47.0 days; middle half 18.0 to 82.0; 63% at least 30 days ahead (n=250) |
| Real tenders in scope | 10723; caught 469 (4.4%); missed 10254 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how far from the planned month the tender may fall
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [0, 60] | 2280 | 6.5% (148) | 2.1% (222 of 10723) | 2.02 |
| balanced | 120 | 2172 | 12% (250) | 4.4% (469 of 10723) | 1.68 |
| wide | 240 | 1831 | 15% (270) | 7.7% (821 of 10723) | 1.32 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2172 scoreable signals (need 30)
- PASS **hit rate**: 12%, 95% interval 10% to 13% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.68 (95% interval 1.38 to 2.03) over a baseline of 6.9%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 7.57 (95% interval 5.29 to 10.82) over a baseline of 1.5%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 47.0 days (need 30)
- FAIL **holds after the cut date**: cut 2026-01-31: before 12% (250 of 2172), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 421. Tender on or before the signal (and none after): 54. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 35 (14%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-01-31: before 12% (250 of 2172), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 463 organisations in the signals, 457 found as buyers in the corpus (439 exact name, 0 by name inside name, 18 by key words, 0 by national id); 6 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-01-31: MINISTERIO DE OBRAS PUBLICAS DIREC CION GRAL DE OO PP DCYF [unit 2961], PLAN DE COMPRAS DOH-SSR DE ARICA Y PARINACOTA | largest line: Capacitaciones SSR | Otros | planned 2026-01 | Procedimiento concursal | 11 lines | CLP 222233758 (2961-4-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2026-05-01.  
  **Happened** 2026-03-19, 47 days later: MINISTERIO DE OBRAS PUBLICAS DIREC CION GRAL DE OO PP DCYF [unit 2961], SERVICIO DE CONTROL Y GESTIÓN EN OPERACIÓN. [mercadopublico:1966-2-LP26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1966-2-LP26)
- **Saw** 2026-01-31: DIRECCION GENERAL DE AERONAUTICA CIVIL [unit 2598], Renovacion Licencias de Software Operativas -(Servidores) | largest line: Renovacion Licencias de Software Operativas -(Servidores) | [22-11-003] Servicios Informáticos | planned 2026-01 | Procedimiento concursal | 1 lines | CLP 513508000 (2598-108-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2026-05-01.  
  **Happened** 2026-02-18, 18 days later: DIRECCION GENERAL DE AERONAUTICA CIVIL [unit 2598], RENOVACIÓN DE LICENCIAS DE SOFTWARE INSTANA jbt-17. [mercadopublico:1602-3-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1602-3-LE26)
- **Saw** 2026-01-31: SUBSECRETARIA DEL MINISTERIO DE EDUCACION PUBLICA [unit 2334], PROG. EIB: JORNADAS-ALIMENTACIÓN-SERV. HOTELERÍA-MATERIALES-CAPACITACIÓN | largest line: SERVICIO CAPACITACIÓN JORNADA FORTALECIMIENTO LINGUISTICO Y CULTURAL. | Otros | planned 2026-05 | Procedimiento concursal | 7 lines | CLP 85972000 (2334-45-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2026-08-29.  
  **Happened** 2026-04-23, 82 days later: SUBSECRETARIA DEL MINISTERIO DE EDUCACION PUBLICA [unit 2334], SERVICIOS HOTELEROS 2026 SEREMI IX. [mercadopublico:1338-5-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1338-5-LE26)
- **Saw** 2026-01-31: I MUNICIPALIDAD DE PORTEZUELO [unit 4519], Contratación de servicio transporte escolar rural | largest line: Contratación de servicio transporte escolar rural | Otros | planned 2026-01 | Procedimiento concursal | 1 lines | CLP 220000000 (4519-57-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2026-05-01.  
  **Happened** 2026-02-05, 5 days later: I MUNICIPALIDAD DE PORTEZUELO [unit 4519], Convenio de Suministro de Transporte Escolar Rural. [mercadopublico:3599-1-LP26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=3599-1-LP26)
- **Saw** 2026-01-31: SERVICIO DE SALUD COQUIMBO HOSPITAL DE COQUIMBO [unit 3121], SERVICIO DE TRANSPORTE DE MUESTRAS BIOLÓGICAS | largest line: SERVICIO DE TRANSPORTE DE MUESTRAS BIOLÓGICAS | [22-03-002] Combustibles y Lubricantes Para Maquinarias, Equ | planned 2026-04 | Procedimiento concursal | 1 lines | CLP 235008000 (3121-58-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2026-07-30.  
  **Happened** 2026-06-19, 139 days later: SERVICIO DE SALUD COQUIMBO HOSPITAL DE COQUIMBO [unit 3121], SERVICIOS DE TRANSPORTE DE MUESTRAS BIOLÓGICAS. [mercadopublico:2126-41-LP26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=2126-41-LP26)

Signals with no tender (false alarms): 2026-01-31 I MUNICIPALIDAD DE LA CALERA [unit 1014348] (1014348-52-PC26); 2026-01-31 SERVICIO SALUD ARAUCANIA SUR HOSPITAL PITRUFQUEN [unit 2945] (2945-28-PC26); 2026-01-31 I MUNICIPALIDAD DE MALLOA [unit 4555] (4555-68-PC26).
Tenders with no signal (misses): [mercadopublico:1057509-412-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1057509-412-LE26) 2026-11-20; [mercadopublico:1057536-162-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1057536-162-LE26) 2026-11-20; [mercadopublico:3608-32-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=3608-32-LE26) 2026-11-20.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-03 to 2026-11-21; plus lab/corpus_extra/w4pw-cl-licitaciones.jsonl (434196 tenders). Thresholds: lab/bench.py, top of file.

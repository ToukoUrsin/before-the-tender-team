# PARTIAL: Chile: plan purchase then licitacion of the same unit with the purchase's words, construction

**Idea.** Sector cut of w4pw-cl-pac-unit-words.
**Rule.** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** ChileCompra Plan Anual de Compras, bulk files PAC_2022.zip, PAC_2023.zip, PAC_2026.zip (open data of Direccion ChileCompra)

**Verdict: PARTIAL.** fails: hit rate (10%, 95% interval 8.4% to 13% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.58 (95% interval 1.13 to 2.20) over a baseline of 6.5%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 901 in the file, 792 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 10%: 82 of 792 (95% interval 8.4% to 13%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.5% (organisation level; after the signal: 10%; n=792) |
| Baseline 2: matched organisations without the signal | 0.6% (762 control organisations) |
| Same organisations, same length of time just before the signal | 8.2% |
| Lift over random days | 1.58 (95% interval 1.13 to 2.20) |
| Lift over matched organisations | 16.84 (95% interval 6.80 to 41.66) |
| Lead time (signal to tender) | median 77.5 days; middle half 37.8 to 122.5; 83% at least 30 days ahead (n=82) |
| Real tenders in scope | 60152; caught 184 (0.3%); missed 59968 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how far from the planned month the tender may fall
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [0, 60] | 818 | 6.5% (53) | 0.2% (96 of 60152) | 1.73 |
| balanced | 120 | 792 | 10% (82) | 0.3% (184 of 60152) | 1.58 |
| wide | 240 | 718 | 14% (104) | 0.5% (332 of 60152) | 1.69 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 792 scoreable signals (need 30)
- FAIL **hit rate**: 10%, 95% interval 8.4% to 13% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.58 (95% interval 1.13 to 2.20) over a baseline of 6.5%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 16.84 (95% interval 6.80 to 41.66) over a baseline of 0.6%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 77.5 days (need 30)
- PASS **holds after the cut date**: cut 2023-07-10: before 9.8% (59 of 602), after 12% (23 of 190)

## Leakage
- Signals with any linked tender: 130. Tender on or before the signal (and none after): 3. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 4 (4.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-07-10: before 9.8% (59 of 602), after 12% (23 of 190). Holds.

## Organisations
- 272 organisations in the signals, 252 found as buyers in the corpus (201 exact name, 0 by name inside name, 51 by key words, 0 by national id); 20 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-03-24: SERVICIO DE VIVIENDA Y URBANIZACION III REGION [unit 861693], CONSERVACION PLAZA DE ARMAS Y ENTORNO, EL TRANSITO, ALTO DEL CARMEN | largest line: CONSERVACION PLAZA DE ARMAS Y ENTORNO, EL TRANSITO, ALTO DEL CARMEN | [31-02-004] Obras Civiles - de Proyectos | planned 2022-06 | Licitación | 1 lines | CLP 365400000 (861693-6-PC22). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2022.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2022-09-29.  
  **Happened** 2022-06-09, 77 days later: SERVICIO DE VIVIENDA Y URBANIZACION III REGION [unit 861693], CONSERVACIÓN PLAZA DE ARMAS Y ENTORNO EL TRANSITO. [mercadopublico:861693-8-O122](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=861693-8-O122)
- **Saw** 2022-03-24: I MUNICIPALIDAD DE COCHRANE [unit 3797], Reposición cancha deportiva Club Estrella del Baker, Cochrane | largest line: Reposicion cancha deportiva Club Estrella del Baker, Cochrane | [31-02-004] Obras Civiles - de Proyectos | planned 2022-05 | Licitación | 1 lines | CLP 91699000 (3797-12-PC22). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2022.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2022-08-29.  
  **Happened** 2022-07-20, 118 days later: I MUNICIPALIDAD DE COCHRANE [unit 1197594], REPOSICIÓN CANCHA DEPOR. CLUB ESTRELLA DEL BAKER. [mercadopublico:1197594-9-LP22](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1197594-9-LP22)
- **Saw** 2023-07-10: I MUNICIPALIDAD DE RANCAGUA [unit 3394], MEJORAMIENTO LUMINARIAS ÁREAS VERDES DISTINTOS PUNTOS SECTOR NORTE, RANCAGUA | largest line: Mejoramiento Luminarias Áreas Verdes, distintos puntos Sector Norte, Rancagua | [31-02-004] Obras Civiles - de Proyectos | planned 2023-08 | Licitación | 1 lines | CLP 59999591 (3394-60-PC23). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2023.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2023-11-29.  
  **Happened** 2023-07-26, 16 days later: I MUNICIPALIDAD DE RANCAGUA [unit 3394], MEJORAMIENTO LUMINARIAS ÁREAS VERDES DISTINTOS PUNTOS SECTOR NORTE RANCAGUA. [mercadopublico:2402-70-LE23](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=2402-70-LE23)
- **Saw** 2026-01-31: I MUNICIPALIDAD DE VALLENAR [unit 3315], Mejoramiento Planta de Tratamiento de Aguas Servidas Domeyko, Vallenar | largest line: Mejoramiento Planta de Tratamiento de Aguas Servidas Domeyko, Vallenar | [31-02-004] Obras Civiles - de Proyectos | planned 2026-03 | Procedimiento concursal | 1 lines | CLP 270000000 (3315-125-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2026-06-29.  
  **Happened** 2026-03-09, 37 days later: I MUNICIPALIDAD DE VALLENAR [unit 3315], Planta de Tratamiento de Aguas Servidas de Domeyko. [mercadopublico:2322-15-LP26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=2322-15-LP26)
- **Saw** 2026-01-31: SUBSECRETARIA DE RELACIONES EXTERIORES [unit 520149], Servicios de limpieza, mantención, modificación, complementación y provisión de repuestos para la piscina institucional y sus sistemas acces | largest line: Limpieza, mantención, modificación, complementación y provisión de repuestos pis | [22-06-001] Mantenimiento y Reparación de Edificaciones | pl (520149-83-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's published annual purchase plan lists a competitive purchase of CLP 20 million or more for a later month, expect a public licitacion of 100 UTM or more from the same unit whose title or description carries the purchase's two most distinctive words, between 30 days before and 120 days after the first day of the planned month. Window closes 2026-08-29.  
  **Happened** 2026-07-15, 165 days later: SUBSECRETARIA DE RELACIONES EXTERIORES [unit 520149], Mantención y limpieza acomulador de agua-DINFRA-PC 6417. [mercadopublico:520149-34-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=520149-34-LE26)

Signals with no tender (false alarms): 2022-03-24 SERVICIO LOCAL DE EDUCACION DE PUERTO CORDILLERA [unit 1002588] (1002588-12-PC22); 2022-03-24 SERVICIO DE SALUD CHILOE [unit 3132] (3132-11-PC22); 2023-07-10 I MUNICIPALIDAD DE CHIGUAYANTE [unit 3761] (3761-24-PC23).
Tenders with no signal (misses): [mercadopublico:2446-355-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=2446-355-LE26) 2026-11-20; [mercadopublico:3797-57-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=3797-57-LE26) 2026-11-20; [mercadopublico:1173803-1-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1173803-1-LE26) 2026-11-19.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-03 to 2026-11-21; plus lab/corpus_extra/w4pw-cl-licitaciones.jsonl (434196 tenders). Thresholds: lab/bench.py, top of file.

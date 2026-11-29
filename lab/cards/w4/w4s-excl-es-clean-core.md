# PARTIAL: Spain: first generic or biosimilar on the market, every buyer that tenders by substance (clean list, corrected buyers)

**Idea.** When the first generic or biosimilar copy of a drug is actually on sale in Spain, the regional health services that tender drugs by substance publish a call naming that substance.
**Rule.** If the first generic or biosimilar of an active substance is marketed in Spain (AEMPS nomenclator; clean first entries only), expect a call naming that substance within 540 days from each Spanish buyer that tenders drugs by substance and published a drug call in the last 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** AEMPS (Spanish medicines agency): prescription nomenclator, daily open file (field fec_comer = commercialisation date per presentation, flags sw_generico and biosimilar)

**Verdict: PARTIAL.** fails: hit rate (9.3%, 95% interval 7.5% to 11% (lower end must reach 10%))

| | |
|---|---|
| Signals | 1820 in the file, 886 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 9.3%: 82 of 886 (95% interval 7.5% to 11%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0.9% (organisation level; after the signal: 9.3%; n=885) |
| Baseline 2: matched organisations without the signal | 0.2% (66 control organisations) |
| Same organisations, same length of time just before the signal | 0.1% |
| Lift over random days | 9.58 (95% interval 4.78 to 19.21) |
| Lift over matched organisations | 43.42 (95% interval 10.34 to 182.39) |
| Lead time (signal to tender) | median 229.5 days; middle half 98.2 to 349.8; 99% at least 30 days ahead (n=82) |
| Real tenders in scope | 1478; caught 98 (6.6%); missed 1380 |
| Of those in Viran's dataset | 1 in scope, 0 caught |

## What to tune: how long we wait for the call that names the substance
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 1122 | 7.4% (83) | 5.6% (83 of 1478) | 9.28 |
| balanced | 540 | 886 | 9.3% (82) | 6.6% (98 of 1478) | 9.58 |
| wide | 730 | 673 | 11% (76) | 7.2% (107 of 1478) | 7.89 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 886 scoreable signals (need 30)
- FAIL **hit rate**: 9.3%, 95% interval 7.5% to 11% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 9.58 (95% interval 4.78 to 19.21) over a baseline of 0.9%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 43.42 (95% interval 10.34 to 182.39) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 229.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-10-23: before 11% (67 of 621), after 5.7% (15 of 265)

## Leakage
- Signals with any linked tender: 127. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (1.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-10-23: before 11% (67 of 621), after 5.7% (15 of 265). Holds.

## Organisations
- 43 organisations in the signals, 43 found as buyers in the corpus (43 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-03-14: HOSPITAL CLINICO SAN CARLOS DE MADRID, AEMPS prescription nomenclator: first biosimilar of Ranibizumab carries the commercialisation date 2023-03-14 (RANIVISIO 10 MG/ML SOLUCION INYECTABLE, holder MIDAS PHARMA GMBH, national code 758336, registration 1221673001; authorised 2022-09-29). Buyer had 15 earlier drug calls naming a substance i. [source](https://cima.aemps.es/cima/publico/detalle.html?nregistro=1221673001)  
  **Predicted** If the first generic or biosimilar of an active substance is marketed in Spain (AEMPS nomenclator; clean first entries only), expect a call naming that substance within 540 days from each Spanish buyer that tenders drugs by substance and published a drug call in the last 365 days. Window closes 2024-09-04.  
  **Happened** 2024-02-26, 349 days later: Hospital Clínico San Carlos, SUMINISTRO DE RANIBIZUMAB 10MG/ML SOLUCIÓN INYECTABLE CON DESTINO AL SERVICIO DE FARMACIA DEL HOSPITAL CLÍNICO SAN CARLOS DE MADRID. [ted:116305-2024](https://ted.europa.eu/en/notice/-/detail/116305-2024)
- **Saw** 2023-10-11: Consorci de Salut i d'Atenció Social de Catalunya, AEMPS prescription nomenclator: first biosimilar of Tocilizumab carries the commercialisation date 2023-10-11 (TYENNE 20 MG/ML CONCENTRADO PARA SOLUCION PARA PERFUSION, holder FRESENIUS KABI DEUTSCHLAND GMBH, national code 763180, registration 1231754001; authorised 2023-09-21). Buyer had 15 earlier. [source](https://cima.aemps.es/cima/publico/detalle.html?nregistro=1231754001)  
  **Predicted** If the first generic or biosimilar of an active substance is marketed in Spain (AEMPS nomenclator; clean first entries only), expect a call naming that substance within 540 days from each Spanish buyer that tenders drugs by substance and published a drug call in the last 365 days. Window closes 2025-04-03.  
  **Happened** 2024-12-16, 432 days later: Consorci de Salut i d'Atenció Social de Catalunya, CSC F 18/24. [ted:766280-2024](https://ted.europa.eu/en/notice/-/detail/766280-2024)
- **Saw** 2024-06-11: Dirección General de Recursos Económicos del Servicio Canario de la Salud, AEMPS prescription nomenclator: first biosimilar of Ustekinumab carries the commercialisation date 2024-06-11 (UZPRUVO 45 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA, holder STADA ARZNEIMITTEL AG, national code 764023, registration 1231784001; authorised 2024-01-11). Buyer had 3 earlier drug calls . [source](https://cima.aemps.es/cima/publico/detalle.html?nregistro=1231784001)  
  **Predicted** If the first generic or biosimilar of an active substance is marketed in Spain (AEMPS nomenclator; clean first entries only), expect a call naming that substance within 540 days from each Spanish buyer that tenders drugs by substance and published a drug call in the last 365 days. Window closes 2025-12-03.  
  **Happened** 2025-01-20, 223 days later: Dirección General de Recursos Económicos del Servicio Canario de la Salud, 23/S/24/SU/DG/A/AM12 - Fijar las condiciones para la realización del  suministro de medicamentos de uso humanobiológicos/biosimilares, con el fin de cubrir las necesidades  asistenciales de los centros dependientes del Servicio Canario dela Salud.. [ted:39354-2025](https://ted.europa.eu/en/notice/-/detail/39354-2025)
- **Saw** 2024-06-11: Servicio Madrileño de Salud - Hospital Universitario La Paz, AEMPS prescription nomenclator: first biosimilar of Ustekinumab carries the commercialisation date 2024-06-11 (UZPRUVO 45 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA, holder STADA ARZNEIMITTEL AG, national code 764023, registration 1231784001; authorised 2024-01-11). Buyer had 7 earlier drug calls . [source](https://cima.aemps.es/cima/publico/detalle.html?nregistro=1231784001)  
  **Predicted** If the first generic or biosimilar of an active substance is marketed in Spain (AEMPS nomenclator; clean first entries only), expect a call naming that substance within 540 days from each Spanish buyer that tenders drugs by substance and published a drug call in the last 365 days. Window closes 2025-12-03.  
  **Happened** 2024-08-21, 71 days later: Servicio Madrileño de Salud - Hospital Universitario La Paz, SUMINISTRO DEL MATERIAL NECESARIO PARA LA REALIZACIÓN DE DETERMINACIONES ANALÍTICAS DE MEDICIÓN DE NIVELES DE FÁRMACOS BIOLÓGICOS Y DE ANTICUERPOS FRENTE A ESOS FÁRMACOS Y LA CESIÓN DEL EQUIPAMIENTO NECESARIO EN EL SERVICIO DE INMUNOLOGÍA DEL HOSPITAL UNIVERSITARIO LA PAZ. [ted:500358-2024](https://ted.europa.eu/en/notice/-/detail/500358-2024)
- **Saw** 2025-06-04: OSAKIDETZA - Servicio Vasco de Salud - Organización Central, AEMPS prescription nomenclator: first generic of Axitinib carries the commercialisation date 2025-06-04 (AXITINIB ACCORD 1 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG, holder ACCORD HEALTHCARE S.L.U., national code 765918, registration 1241847004; authorised 2024-10-07). Buyer had 83 earlier drug ca. [source](https://cima.aemps.es/cima/publico/detalle.html?nregistro=1241847004)  
  **Predicted** If the first generic or biosimilar of an active substance is marketed in Spain (AEMPS nomenclator; clean first entries only), expect a call naming that substance within 540 days from each Spanish buyer that tenders drugs by substance and published a drug call in the last 365 days. Window closes 2026-11-26.  
  **Happened** 2025-09-10, 98 days later: OSAKIDETZA - Servicio Vasco de Salud - Organización Central, Suministro de Fenilbutirato de Na (DOE), Fenilbutirato Glicerilo (DOE), Paclitaxel (DOE) unido a alb en formulación de nanopartículas, Povidona (DOE), Pantoprazol (DOE), Axitinib(DOE) y Maraviroc(DOE). [ted:591246-2025](https://ted.europa.eu/en/notice/-/detail/591246-2025)

Signals with no tender (false alarms): 2021-03-01 HOSPITAL CLINICO SAN CARLOS DE MADRID; 2023-07-10 Gerencia Sector Sanitario de Zaragoza 2; 2024-10-23 Gobierno Vasco - Salud.
Tenders with no signal (misses): [ted:816329-2026](https://ted.europa.eu/en/notice/-/detail/816329-2026) 2026-11-24; [ted:817520-2026](https://ted.europa.eu/en/notice/-/detail/817520-2026) 2026-11-24; [ted:791509-2026](https://ted.europa.eu/en/notice/-/detail/791509-2026) 2026-11-13.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

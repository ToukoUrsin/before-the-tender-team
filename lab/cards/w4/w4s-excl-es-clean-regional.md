# PROVEN: Spain: first generic or biosimilar on the market, regional health services tender the substance (audited list and buyers)

**Idea.** When the first generic or biosimilar copy of a drug is actually on sale in Spain, the regional health services that tender drugs by substance publish a call naming that substance.
**Rule.** If the first generic or biosimilar of an active substance is marketed in Spain (AEMPS nomenclator; checked first entries only), expect a call naming that substance within 540 days from each regional health service or regional purchasing body that tenders drugs by substance and published a drug call in the last 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** AEMPS (Spanish medicines agency): prescription nomenclator, daily open file (field fec_comer = commercialisation date per presentation, flags sw_generico and biosimilar)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 795 in the file, 404 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 18%: 73 of 404 (95% interval 15% to 22%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.1% (organisation level; after the signal: 18%; n=404) |
| Baseline 2: matched organisations without the signal | 1.5% (22 control organisations) |
| Same organisations, same length of time just before the signal | 0.3% |
| Lift over random days | 8.18 (95% interval 4.15 to 16.12) |
| Lift over matched organisations | 10.97 (95% interval 5.03 to 23.90) |
| Lead time (signal to tender) | median 223.0 days; middle half 98.0 to 350.0; 99% at least 30 days ahead (n=73) |
| Real tenders in scope | 772; caught 78 (10%); missed 694 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the call that names the substance
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 507 | 15% (74) | 8.9% (69 of 772) | 9.14 |
| balanced | 540 | 404 | 18% (73) | 10% (78 of 772) | 8.18 |
| wide | 730 | 315 | 21% (66) | 11% (85 of 772) | 6.96 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 404 scoreable signals (need 30)
- PASS **hit rate**: 18%, 95% interval 15% to 22% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 8.18 (95% interval 4.15 to 16.12) over a baseline of 2.1%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 10.97 (95% interval 5.03 to 23.90) over a baseline of 1.5%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 223.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-10-23: before 20% (58 of 293), after 14% (15 of 111)

## Leakage
- Signals with any linked tender: 110. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (1.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-10-23: before 20% (58 of 293), after 14% (15 of 111). Holds.

## Organisations
- 13 organisations in the signals, 13 found as buyers in the corpus (13 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-12-10: OSAKIDETZA - Servicio Vasco de Salud - Organización Central, AEMPS prescription nomenclator: first generic of Hidrocortisona carries the commercialisation date 2021-12-10 (HIDROCORTISONA LORIEN 100 MG POLVO PARA SOLUCION INYECTABLE Y PARA PERFUSION EFG, holder LABORATORIOS LORIEN S.L., national code 731872, registration 86292; authorised 2021-11-30). Buyer ha. [source](https://cima.aemps.es/cima/publico/detalle.html?nregistro=86292)  
  **Predicted** If the first generic or biosimilar of an active substance is marketed in Spain (AEMPS nomenclator; checked first entries only), expect a call naming that substance within 540 days from each regional health service or regional purchasing body that tenders drugs by substance and published a drug call in the last 365 days. Window closes 2023-06-03.  
  **Happened** 2022-11-25, 350 days later: OSAKIDETZA - Servicio Vasco de Salud - Organización Central, Suministro de Rituximab (DOE) intravenoso, Efavirenz (DOE), Remifentanilo (DOE), Hidrocortisona(DOE) parenteral, Tiotepa(DOE) Y Risperidona (DOE) oral. [ted:656111-2022](https://ted.europa.eu/en/notice/-/detail/656111-2022)
- **Saw** 2023-10-11: Consorci de Salut i d'Atenció Social de Catalunya, AEMPS prescription nomenclator: first biosimilar of Tocilizumab carries the commercialisation date 2023-10-11 (TYENNE 20 MG/ML CONCENTRADO PARA SOLUCION PARA PERFUSION, holder FRESENIUS KABI DEUTSCHLAND GMBH, national code 763180, registration 1231754001; authorised 2023-09-21). Buyer had 15 earlier. [source](https://cima.aemps.es/cima/publico/detalle.html?nregistro=1231754001)  
  **Predicted** If the first generic or biosimilar of an active substance is marketed in Spain (AEMPS nomenclator; checked first entries only), expect a call naming that substance within 540 days from each regional health service or regional purchasing body that tenders drugs by substance and published a drug call in the last 365 days. Window closes 2025-04-03.  
  **Happened** 2024-12-16, 432 days later: Consorci de Salut i d'Atenció Social de Catalunya, CSC F 18/24. [ted:766280-2024](https://ted.europa.eu/en/notice/-/detail/766280-2024)
- **Saw** 2024-02-13: Consorci de Salut i d'Atenció Social de Catalunya, AEMPS prescription nomenclator: first biosimilar of Natalizumab carries the commercialisation date 2024-02-13 (TYRUKO 300 MG CONCENTRADO PARA SOLUCION PARA PERFUSION, holder SANDOZ GMBH, national code 763192, registration 1231745001; authorised 2023-09-29). Buyer had 15 earlier drug calls naming a s. [source](https://cima.aemps.es/cima/publico/detalle.html?nregistro=1231745001)  
  **Predicted** If the first generic or biosimilar of an active substance is marketed in Spain (AEMPS nomenclator; checked first entries only), expect a call naming that substance within 540 days from each regional health service or regional purchasing body that tenders drugs by substance and published a drug call in the last 365 days. Window closes 2025-08-06.  
  **Happened** 2024-04-26, 73 days later: Consorci de Salut i d'Atenció Social de Catalunya, CSC F 2/24. [ted:249157-2024](https://ted.europa.eu/en/notice/-/detail/249157-2024)
- **Saw** 2024-06-11: Dirección General de Recursos Económicos del Servicio Canario de la Salud, AEMPS prescription nomenclator: first biosimilar of Ustekinumab carries the commercialisation date 2024-06-11 (UZPRUVO 45 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA, holder STADA ARZNEIMITTEL AG, national code 764023, registration 1231784001; authorised 2024-01-11). Buyer had 3 earlier drug calls . [source](https://cima.aemps.es/cima/publico/detalle.html?nregistro=1231784001)  
  **Predicted** If the first generic or biosimilar of an active substance is marketed in Spain (AEMPS nomenclator; checked first entries only), expect a call naming that substance within 540 days from each regional health service or regional purchasing body that tenders drugs by substance and published a drug call in the last 365 days. Window closes 2025-12-03.  
  **Happened** 2025-01-20, 223 days later: Dirección General de Recursos Económicos del Servicio Canario de la Salud, 23/S/24/SU/DG/A/AM12 - Fijar las condiciones para la realización del  suministro de medicamentos de uso humanobiológicos/biosimilares, con el fin de cubrir las necesidades  asistenciales de los centros dependientes del Servicio Canario dela Salud.. [ted:39354-2025](https://ted.europa.eu/en/notice/-/detail/39354-2025)
- **Saw** 2025-06-04: OSAKIDETZA - Servicio Vasco de Salud - Organización Central, AEMPS prescription nomenclator: first generic of Axitinib carries the commercialisation date 2025-06-04 (AXITINIB ACCORD 1 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG, holder ACCORD HEALTHCARE S.L.U., national code 765918, registration 1241847004; authorised 2024-10-07). Buyer had 83 earlier drug ca. [source](https://cima.aemps.es/cima/publico/detalle.html?nregistro=1241847004)  
  **Predicted** If the first generic or biosimilar of an active substance is marketed in Spain (AEMPS nomenclator; checked first entries only), expect a call naming that substance within 540 days from each regional health service or regional purchasing body that tenders drugs by substance and published a drug call in the last 365 days. Window closes 2026-11-26.  
  **Happened** 2025-09-10, 98 days later: OSAKIDETZA - Servicio Vasco de Salud - Organización Central, Suministro de Fenilbutirato de Na (DOE), Fenilbutirato Glicerilo (DOE), Paclitaxel (DOE) unido a alb en formulación de nanopartículas, Povidona (DOE), Pantoprazol (DOE), Axitinib(DOE) y Maraviroc(DOE). [ted:591246-2025](https://ted.europa.eu/en/notice/-/detail/591246-2025)

Signals with no tender (false alarms): 2021-03-01 OSAKIDETZA - Servicio Vasco de Salud - Organización Central; 2023-06-13 Gobierno Vasco - Salud; 2024-09-25 Gerencia Regional de Salud de Castilla y León.
Tenders with no signal (misses): [ted:816329-2026](https://ted.europa.eu/en/notice/-/detail/816329-2026) 2026-11-24; [ted:817520-2026](https://ted.europa.eu/en/notice/-/detail/817520-2026) 2026-11-24; [ted:791509-2026](https://ted.europa.eu/en/notice/-/detail/791509-2026) 2026-11-13.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

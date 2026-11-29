# DEAD: Spain: first generic or biosimilar on the market, every buyer with a recent drug call (clean list, corrected buyers, no by-substance rule)

**Idea.** When the first generic or biosimilar copy of a drug is actually on sale in Spain, the regional health services that tender drugs by substance publish a call naming that substance.
**Rule.** If the first generic or biosimilar of an active substance is marketed in Spain (AEMPS nomenclator; clean first entries only), expect a call naming that substance within 540 days from each Spanish buyer that published a drug call in the last 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** AEMPS (Spanish medicines agency): prescription nomenclator, daily open file (field fec_comer = commercialisation date per presentation, flags sw_generico and biosimilar)

**Verdict: DEAD.** almost never followed by a tender: 1.6% of 9085, interval tops out at 1.9%

| | |
|---|---|
| Signals | 15036 in the file, 9085 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 1.6%: 146 of 9085 (95% interval 1.4% to 1.9%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0.3% (organisation level; after the signal: 1.5%; n=8261) |
| Baseline 2: matched organisations without the signal | 0% (10 control organisations) |
| Same organisations, same length of time just before the signal | 0.1% |
| Lift over random days | 5.62 (95% interval 3.60 to 8.78) |
| Lift over matched organisations | 293.00 (95% interval 18.24 to 4706.05) |
| Lead time (signal to tender) | median 258.0 days; middle half 124.0 to 376.8; 99% at least 30 days ahead (n=146) |
| Real tenders in scope | 3036; caught 137 (4.5%); missed 2899 |
| Of those in Viran's dataset | 9 in scope, 0 caught |

## What to tune: how long we wait for the call that names the substance
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 10653 | 1.2% (131) | 3.7% (113 of 3036) | 5.46 |
| balanced | 540 | 9085 | 1.6% (146) | 4.5% (137 of 3036) | 5.62 |
| wide | 730 | 7699 | 2.0% (155) | 5.0% (153 of 3036) | 6.06 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 9085 scoreable signals (need 30)
- FAIL **hit rate**: 1.6%, 95% interval 1.4% to 1.9% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 5.62 (95% interval 3.60 to 8.78) over a baseline of 0.3%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 293.00 (95% interval 18.24 to 4706.05) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 258.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-04-15: before 1.6% (102 of 6395), after 1.6% (44 of 2690)

## Leakage
- Signals with any linked tender: 237. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (0.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-04-15: before 1.6% (102 of 6395), after 1.6% (44 of 2690). Holds.

## Organisations
- 436 organisations in the signals, 436 found as buyers in the corpus (435 exact name, 1 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-03-12: Institut Català de la Salut, AEMPS prescription nomenclator: first generic of Cabazitaxel carries the commercialisation date 2021-03-12 (CABAZITAXEL DR. REDDYS 60 MG CONCENTRADO Y DISOLVENTE PARA SOLUCION PARA PERFUSION EFG, holder REDDY PHARMA IBERIA S.A., national code 728883, registration 85227; authorised 2020-07-02). Buyer. [source](https://cima.aemps.es/cima/publico/detalle.html?nregistro=85227)  
  **Predicted** If the first generic or biosimilar of an active substance is marketed in Spain (AEMPS nomenclator; clean first entries only), expect a call naming that substance within 540 days from each Spanish buyer that published a drug call in the last 365 days. Window closes 2022-09-03.  
  **Happened** 2021-07-13, 123 days later: Institut Català de la Salut, Suministro agregado de medicamentos: Cabazitaxel, Lidocaina-Prilocaina, Paclitaxel-Albumina, Pemetrexed, Tolvaptan, Treprostinil. [ted:353025-2021](https://ted.europa.eu/en/notice/-/detail/353025-2021)
- **Saw** 2021-05-13: Servicio Madrileño de Salud - Hospital Universitario La Paz, AEMPS prescription nomenclator: first generic of Tolvaptan carries the commercialisation date 2021-05-13 (TOLVAPTAN TEVA 30 MG + TOLVAPTAN TEVA 60 MG COMPRIMIDOS EFG, holder TEVA B.V., national code 728258, registration 84991; authorised 2020-05-18). Buyer had 0 earlier drug calls naming a substance. [source](https://cima.aemps.es/cima/publico/detalle.html?nregistro=84991)  
  **Predicted** If the first generic or biosimilar of an active substance is marketed in Spain (AEMPS nomenclator; clean first entries only), expect a call naming that substance within 540 days from each Spanish buyer that published a drug call in the last 365 days. Window closes 2022-11-04.  
  **Happened** 2022-05-18, 370 days later: Servicio Madrileno de Salud, Hospital Universitario La Paz, Suministro de los medicamentos Vinorelbina,  Posaconazol, Glatiramero Acetato, Interferon Beta 1B, Icatibant y Tolvaptan. P.A. 20/2022. [ted:264591-2022](https://ted.europa.eu/en/notice/-/detail/264591-2022)
- **Saw** 2021-06-09: OSAKIDETZA - Servicio Vasco de Salud - Organización Central, AEMPS prescription nomenclator: first generic of Sorafenib carries the commercialisation date 2021-06-09 (SORAFENIB STADA 200 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG, holder LABORATORIO STADA S.L., national code 729287, registration 85431; authorised 2020-09-23). Buyer had 10 earlier drug calls . [source](https://cima.aemps.es/cima/publico/detalle.html?nregistro=85431)  
  **Predicted** If the first generic or biosimilar of an active substance is marketed in Spain (AEMPS nomenclator; clean first entries only), expect a call naming that substance within 540 days from each Spanish buyer that published a drug call in the last 365 days. Window closes 2022-12-01.  
  **Happened** 2022-02-21, 257 days later: OSAKIDETZA - Servicio Vasco de Salud - Organización Central, Sorafenib (DOE) e Ibuprofeno (DOE) Pediátrico Intravenoso. [ted:92401-2022](https://ted.europa.eu/en/notice/-/detail/92401-2022)
- **Saw** 2024-06-11: Servicio Madrileño de Salud - Hospital Universitario La Paz, AEMPS prescription nomenclator: first biosimilar of Ustekinumab carries the commercialisation date 2024-06-11 (UZPRUVO 45 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA, holder STADA ARZNEIMITTEL AG, national code 764023, registration 1231784001; authorised 2024-01-11). Buyer had 7 earlier drug calls . [source](https://cima.aemps.es/cima/publico/detalle.html?nregistro=1231784001)  
  **Predicted** If the first generic or biosimilar of an active substance is marketed in Spain (AEMPS nomenclator; clean first entries only), expect a call naming that substance within 540 days from each Spanish buyer that published a drug call in the last 365 days. Window closes 2025-12-03.  
  **Happened** 2024-08-21, 71 days later: Servicio Madrileño de Salud - Hospital Universitario La Paz, SUMINISTRO DEL MATERIAL NECESARIO PARA LA REALIZACIÓN DE DETERMINACIONES ANALÍTICAS DE MEDICIÓN DE NIVELES DE FÁRMACOS BIOLÓGICOS Y DE ANTICUERPOS FRENTE A ESOS FÁRMACOS Y LA CESIÓN DEL EQUIPAMIENTO NECESARIO EN EL SERVICIO DE INMUNOLOGÍA DEL HOSPITAL UNIVERSITARIO LA PAZ. [ted:500358-2024](https://ted.europa.eu/en/notice/-/detail/500358-2024)
- **Saw** 2024-06-11: Servicio Andaluz de Salud. Complejo Hospitalario Torrecárdenas., AEMPS prescription nomenclator: first biosimilar of Ustekinumab carries the commercialisation date 2024-06-11 (UZPRUVO 45 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA, holder STADA ARZNEIMITTEL AG, national code 764023, registration 1231784001; authorised 2024-01-11). Buyer had 0 earlier drug calls . [source](https://cima.aemps.es/cima/publico/detalle.html?nregistro=1231784001)  
  **Predicted** If the first generic or biosimilar of an active substance is marketed in Spain (AEMPS nomenclator; clean first entries only), expect a call naming that substance within 540 days from each Spanish buyer that published a drug call in the last 365 days. Window closes 2025-12-03.  
  **Happened** 2025-09-10, 456 days later: Servicio Andaluz de Salud. Complejo Hospitalario Torrecárdenas., Acuerdo Marco Suministro (CONTR 2025 0000563560). [ted:592057-2025](https://ted.europa.eu/en/notice/-/detail/592057-2025)

Signals with no tender (false alarms): 2021-02-03 Àrea Metropolitana de Barcelona; 2022-08-11 Gerencia de la Fundación para el Fomento de la Investigación Sanitaria y Biomédica de la Comunitat Valenciana (Fisabio); 2024-02-13 Servizo Galego de Saude. Área Sanitaria de Ferrol.
Tenders with no signal (misses): [ted:816329-2026](https://ted.europa.eu/en/notice/-/detail/816329-2026) 2026-11-24; [ted:817520-2026](https://ted.europa.eu/en/notice/-/detail/817520-2026) 2026-11-24; [ted:812113-2026](https://ted.europa.eu/en/notice/-/detail/812113-2026) 2026-11-23.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

# PROVEN: Spain: first generic or biosimilar of a hospital-use drug on the market, regional health services tender the substance (audited list and buyers)

**Idea.** When the first generic or biosimilar copy of a drug is actually on sale in Spain, the regional health services that tender drugs by substance publish a call naming that substance.
**Rule.** If the first generic or biosimilar of a hospital-use active substance is marketed in Spain (AEMPS nomenclator; checked first entries; the first copy carries the hospital-use flag), expect a call naming that substance within 540 days from each regional health service or regional purchasing body that tenders drugs by substance and published a drug call in the last 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** AEMPS (Spanish medicines agency): prescription nomenclator, daily open file (field fec_comer = commercialisation date per presentation, flags sw_generico and biosimilar)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 282 in the file, 156 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 31%: 48 of 156 (95% interval 24% to 38%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.6% (organisation level; after the signal: 31%; n=156) |
| Baseline 2: matched organisations without the signal | 1.7% (22 control organisations) |
| Same organisations, same length of time just before the signal | 0.8% |
| Lift over random days | 10.68 (95% interval 4.19 to 27.23) |
| Lift over matched organisations | 15.65 (95% interval 5.07 to 48.27) |
| Lead time (signal to tender) | median 218.5 days; middle half 93.8 to 353.8; 98% at least 30 days ahead (n=48) |
| Real tenders in scope | 769; caught 53 (6.9%); missed 716 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the call that names the substance
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 182 | 24% (44) | 5.9% (45 of 769) | 10.83 |
| balanced | 540 | 156 | 31% (48) | 6.9% (53 of 769) | 10.68 |
| wide | 730 | 133 | 34% (45) | 7.7% (59 of 769) | 9.35 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 156 scoreable signals (need 30)
- PASS **hit rate**: 31%, 95% interval 24% to 38% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 10.68 (95% interval 4.19 to 27.23) over a baseline of 2.6%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 15.65 (95% interval 5.07 to 48.27) over a baseline of 1.7%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 218.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-08-12: before 31% (35 of 112), after 30% (13 of 44)

## Leakage
- Signals with any linked tender: 68. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (2.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-08-12: before 31% (35 of 112), after 30% (13 of 44). Holds.

## Organisations
- 13 organisations in the signals, 13 found as buyers in the corpus (13 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-03-12: OSAKIDETZA - Servicio Vasco de Salud - Organización Central, AEMPS prescription nomenclator: first generic of Cabazitaxel carries the commercialisation date 2021-03-12 (CABAZITAXEL DR. REDDYS 60 MG CONCENTRADO Y DISOLVENTE PARA SOLUCION PARA PERFUSION EFG, holder REDDY PHARMA IBERIA S.A., national code 728883, registration 85227; authorised 2020-07-02). Buyer. [source](https://cima.aemps.es/cima/publico/detalle.html?nregistro=85227)  
  **Predicted** If the first generic or biosimilar of a hospital-use active substance is marketed in Spain (AEMPS nomenclator; checked first entries; the first copy carries the hospital-use flag), expect a call naming that substance within 540 days from each regional health service or regional purchasing body that tenders drugs by substance and published a drug call in the last 365 days. Window closes 2022-09-03.  
  **Happened** 2021-09-29, 201 days later: OSAKIDETZA - Servicio Vasco de Salud - Organización Central, Suministro de Micofenolato de Mofetilo(DOE), Acido Micofenolico(DOE), Bromuro de Ipratropio (DOE), Paclitaxel(DOE) unido a Albúmina en formulación de nanopart, Cabazitaxel(DOE) y Dexmedetomidina (DOE). [ted:490874-2021](https://ted.europa.eu/en/notice/-/detail/490874-2021)
- **Saw** 2021-12-10: OSAKIDETZA - Servicio Vasco de Salud - Organización Central, AEMPS prescription nomenclator: first generic of Hidrocortisona carries the commercialisation date 2021-12-10 (HIDROCORTISONA LORIEN 100 MG POLVO PARA SOLUCION INYECTABLE Y PARA PERFUSION EFG, holder LABORATORIOS LORIEN S.L., national code 731872, registration 86292; authorised 2021-11-30). Buyer ha. [source](https://cima.aemps.es/cima/publico/detalle.html?nregistro=86292)  
  **Predicted** If the first generic or biosimilar of a hospital-use active substance is marketed in Spain (AEMPS nomenclator; checked first entries; the first copy carries the hospital-use flag), expect a call naming that substance within 540 days from each regional health service or regional purchasing body that tenders drugs by substance and published a drug call in the last 365 days. Window closes 2023-06-03.  
  **Happened** 2022-11-25, 350 days later: OSAKIDETZA - Servicio Vasco de Salud - Organización Central, Suministro de Rituximab (DOE) intravenoso, Efavirenz (DOE), Remifentanilo (DOE), Hidrocortisona(DOE) parenteral, Tiotepa(DOE) Y Risperidona (DOE) oral. [ted:656111-2022](https://ted.europa.eu/en/notice/-/detail/656111-2022)
- **Saw** 2023-08-14: OSAKIDETZA - Servicio Vasco de Salud - Organización Central, AEMPS prescription nomenclator: first generic of Teriflunomida carries the commercialisation date 2023-08-14 (TERIFLUNOMIDA SANDOZ 14 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG, holder SANDOZ FARMACEUTICA S.A., national code 760971, registration 88466; authorised 2022-12-28). Buyer had 50 earlier d. [source](https://cima.aemps.es/cima/publico/detalle.html?nregistro=88466)  
  **Predicted** If the first generic or biosimilar of a hospital-use active substance is marketed in Spain (AEMPS nomenclator; checked first entries; the first copy carries the hospital-use flag), expect a call naming that substance within 540 days from each regional health service or regional purchasing body that tenders drugs by substance and published a drug call in the last 365 days. Window closes 2025-02-04.  
  **Happened** 2023-11-03, 81 days later: OSAKIDETZA - Servicio Vasco de Salud - Organización Central, Suministro de Enoxaparina (DOE), Hidrocortisona (DOE) parenteral, Linezolid (DOE) , Teriflunomida (DOE) , Sugammadex (DOE) y Piperacilina/Tazobactam (DOE). [ted:671244-2023](https://ted.europa.eu/en/notice/-/detail/671244-2023)
- **Saw** 2023-10-11: OSAKIDETZA - Servicio Vasco de Salud - Organización Central, AEMPS prescription nomenclator: first biosimilar of Tocilizumab carries the commercialisation date 2023-10-11 (TYENNE 20 MG/ML CONCENTRADO PARA SOLUCION PARA PERFUSION, holder FRESENIUS KABI DEUTSCHLAND GMBH, national code 763180, registration 1231754001; authorised 2023-09-21). Buyer had 52 earlier. [source](https://cima.aemps.es/cima/publico/detalle.html?nregistro=1231754001)  
  **Predicted** If the first generic or biosimilar of a hospital-use active substance is marketed in Spain (AEMPS nomenclator; checked first entries; the first copy carries the hospital-use flag), expect a call naming that substance within 540 days from each regional health service or regional purchasing body that tenders drugs by substance and published a drug call in the last 365 days. Window closes 2025-04-03.  
  **Happened** 2023-12-05, 55 days later: OSAKIDETZA - Servicio Vasco de Salud - Organización Central, Suministro de Risperidona (DOE), Pirfenidona (DOE) y Tocilizumab (DOE). [ted:737913-2023](https://ted.europa.eu/en/notice/-/detail/737913-2023)
- **Saw** 2023-10-11: Consorci de Salut i d'Atenció Social de Catalunya, AEMPS prescription nomenclator: first biosimilar of Tocilizumab carries the commercialisation date 2023-10-11 (TYENNE 20 MG/ML CONCENTRADO PARA SOLUCION PARA PERFUSION, holder FRESENIUS KABI DEUTSCHLAND GMBH, national code 763180, registration 1231754001; authorised 2023-09-21). Buyer had 15 earlier. [source](https://cima.aemps.es/cima/publico/detalle.html?nregistro=1231754001)  
  **Predicted** If the first generic or biosimilar of a hospital-use active substance is marketed in Spain (AEMPS nomenclator; checked first entries; the first copy carries the hospital-use flag), expect a call naming that substance within 540 days from each regional health service or regional purchasing body that tenders drugs by substance and published a drug call in the last 365 days. Window closes 2025-04-03.  
  **Happened** 2024-12-16, 432 days later: Consorci de Salut i d'Atenció Social de Catalunya, CSC F 18/24. [ted:766280-2024](https://ted.europa.eu/en/notice/-/detail/766280-2024)

Signals with no tender (false alarms): 2021-03-24 OSAKIDETZA - Servicio Vasco de Salud - Organización Central; 2023-08-14 SERVICIO NAVARRO DE SALUD-OSASUNBIDEA; 2024-08-12 Gobierno Vasco - Salud.
Tenders with no signal (misses): [ted:816329-2026](https://ted.europa.eu/en/notice/-/detail/816329-2026) 2026-11-24; [ted:817520-2026](https://ted.europa.eu/en/notice/-/detail/817520-2026) 2026-11-24; [ted:791509-2026](https://ted.europa.eu/en/notice/-/detail/791509-2026) 2026-11-13.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

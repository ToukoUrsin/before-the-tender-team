# PROVEN: Spain: first generic or biosimilar on the market, regional health services tender the substance (audited list and buyers, without Osakidetza)

**Idea.** When the first generic or biosimilar copy of a drug is actually on sale in Spain, the regional health services that tender drugs by substance publish a call naming that substance.
**Rule.** If the first generic or biosimilar of an active substance is marketed in Spain (AEMPS nomenclator; checked first entries only), expect a call naming that substance within 540 days from each regional health service or regional purchasing body that tenders drugs by substance and published a drug call in the last 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** AEMPS (Spanish medicines agency): prescription nomenclator, daily open file (field fec_comer = commercialisation date per presentation, flags sw_generico and biosimilar)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 701 in the file, 341 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 13%: 46 of 341 (95% interval 10% to 18%) |
| Baseline 1: same organisations, random days away from the signal's own window | 1.7% (organisation level; after the signal: 13%; n=341) |
| Baseline 2: matched organisations without the signal | 3.8% (23 control organisations) |
| Same organisations, same length of time just before the signal | 0.3% |
| Lift over random days | 7.34 (95% interval 3.24 to 16.59) |
| Lift over matched organisations | 3.44 (95% interval 1.91 to 6.20) |
| Lead time (signal to tender) | median 308.0 days; middle half 134.5 to 394.2; 98% at least 30 days ahead (n=46) |
| Real tenders in scope | 575; caught 43 (7.5%); missed 532 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the call that names the substance
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 436 | 9.6% (42) | 6.6% (38 of 575) | 9.75 |
| balanced | 540 | 341 | 13% (46) | 7.5% (43 of 575) | 7.34 |
| wide | 730 | 260 | 16% (41) | 8.2% (47 of 575) | 6.82 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 341 scoreable signals (need 30)
- PASS **hit rate**: 13%, 95% interval 10% to 18% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 7.34 (95% interval 3.24 to 16.59) over a baseline of 1.7%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.44 (95% interval 1.91 to 6.20) over a baseline of 3.8%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 308.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-10-23: before 14% (34 of 240), after 12% (12 of 101)

## Leakage
- Signals with any linked tender: 72. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (2.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-10-23: before 14% (34 of 240), after 12% (12 of 101). Holds.

## Organisations
- 12 organisations in the signals, 12 found as buyers in the corpus (12 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-06-11: Consorci de Salut i d'Atenció Social de Catalunya, AEMPS prescription nomenclator: first biosimilar of Ustekinumab carries the commercialisation date 2024-06-11 (UZPRUVO 45 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA, holder STADA ARZNEIMITTEL AG, national code 764023, registration 1231784001; authorised 2024-01-11). Buyer had 15 earlier drug calls. [source](https://cima.aemps.es/cima/publico/detalle.html?nregistro=1231784001)  
  **Predicted** If the first generic or biosimilar of an active substance is marketed in Spain (AEMPS nomenclator; checked first entries only), expect a call naming that substance within 540 days from each regional health service or regional purchasing body that tenders drugs by substance and published a drug call in the last 365 days. Window closes 2025-12-03.  
  **Happened** 2024-07-31, 50 days later: Consorci de Salut i d'Atenció Social de Catalunya, SDA CSC-ICS 1/24. [ted:458780-2024](https://ted.europa.eu/en/notice/-/detail/458780-2024)
- **Saw** 2024-09-10: Servicio de Salud - Servicios Centrales, AEMPS prescription nomenclator: first generic of Pomalidomida carries the commercialisation date 2024-09-10 (POMALIDOMIDA ACCORD 1 MG CAPSULAS DURAS EFG, holder ACCORD HEALTHCARE S.L.U., national code 765672, registration 1241831004; authorised 2024-09-03). Buyer had 5 earlier drug calls naming a su. [source](https://cima.aemps.es/cima/publico/detalle.html?nregistro=1241831004)  
  **Predicted** If the first generic or biosimilar of an active substance is marketed in Spain (AEMPS nomenclator; checked first entries only), expect a call naming that substance within 540 days from each regional health service or regional purchasing body that tenders drugs by substance and published a drug call in the last 365 days. Window closes 2026-03-04.  
  **Happened** 2025-12-16, 462 days later: Servicio de Salud - Servicios Centrales, d_sanitaria_varios medicamentos. [ted:833496-2025](https://ted.europa.eu/en/notice/-/detail/833496-2025)
- **Saw** 2024-12-20: SERVICIO NAVARRO DE SALUD-OSASUNBIDEA, AEMPS prescription nomenclator: first generic of Nilotinib carries the commercialisation date 2024-12-20 (NILOTINIB STADA 200 MG CAPSULAS DURAS EFG, holder LABORATORIO STADA S.L., national code 765356, registration 89703; authorised 2024-08-16). Buyer had 10 earlier drug calls naming a substance in . [source](https://cima.aemps.es/cima/publico/detalle.html?nregistro=89703)  
  **Predicted** If the first generic or biosimilar of an active substance is marketed in Spain (AEMPS nomenclator; checked first entries only), expect a call naming that substance within 540 days from each regional health service or regional purchasing body that tenders drugs by substance and published a drug call in the last 365 days. Window closes 2026-06-13.  
  **Happened** 2025-10-21, 305 days later: Servicio Navarro de Salud-Osasunbidea, FARM F120-2025 Acuerdo Marco relativo al suministro de Enoxaparina, Posaconazol y Nilotinib con destino a los servicios de farmacia de los centros dependientes del SNS-O.. [ted:692125-2025](https://ted.europa.eu/en/notice/-/detail/692125-2025)
- **Saw** 2024-12-20: Consorci de Salut i d'Atenció Social de Catalunya, AEMPS prescription nomenclator: first generic of Nilotinib carries the commercialisation date 2024-12-20 (NILOTINIB STADA 200 MG CAPSULAS DURAS EFG, holder LABORATORIO STADA S.L., national code 765356, registration 89703; authorised 2024-08-16). Buyer had 15 earlier drug calls naming a substance in . [source](https://cima.aemps.es/cima/publico/detalle.html?nregistro=89703)  
  **Predicted** If the first generic or biosimilar of an active substance is marketed in Spain (AEMPS nomenclator; checked first entries only), expect a call naming that substance within 540 days from each regional health service or regional purchasing body that tenders drugs by substance and published a drug call in the last 365 days. Window closes 2026-06-13.  
  **Happened** 2025-04-29, 130 days later: Consorci de Salut i d'Atenció Social de Catalunya, CSC F 25/05. [ted:275633-2025](https://ted.europa.eu/en/notice/-/detail/275633-2025)
- **Saw** 2025-06-04: SERVICIO NAVARRO DE SALUD-OSASUNBIDEA, AEMPS prescription nomenclator: first generic of Axitinib carries the commercialisation date 2025-06-04 (AXITINIB ACCORD 1 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG, holder ACCORD HEALTHCARE S.L.U., national code 765918, registration 1241847004; authorised 2024-10-07). Buyer had 15 earlier drug ca. [source](https://cima.aemps.es/cima/publico/detalle.html?nregistro=1241847004)  
  **Predicted** If the first generic or biosimilar of an active substance is marketed in Spain (AEMPS nomenclator; checked first entries only), expect a call naming that substance within 540 days from each regional health service or regional purchasing body that tenders drugs by substance and published a drug call in the last 365 days. Window closes 2026-11-26.  
  **Happened** 2026-06-25, 386 days later: Servicio Navarro de Salud-Osasunbidea, Acuerdo marco para el suministro de varios medicamentos con destino a los servicios de farmacia de los centros dependientes del Servicio Navarro de Salud-Osasunbidea (FARM F134 - 2026).
Los medicamentos son
-	Axitinib 1 mg 
-	Azacitidina 25 mg/mL, vial 
-	Dalbavancina 500 mg, vial
-	Paclitaxel albúmina 5 mg/mL, vial
-	Pemetrexed 25 mg/mL, vial. [ted:434999-2026](https://ted.europa.eu/en/notice/-/detail/434999-2026)

Signals with no tender (false alarms): 2021-07-19 Servicio Murciano de Salud; 2023-07-10 Servicio Murciano de Salud; 2024-10-23 Consejería de Sanidad del Gobierno de Canarias.
Tenders with no signal (misses): [ted:816329-2026](https://ted.europa.eu/en/notice/-/detail/816329-2026) 2026-11-24; [ted:817520-2026](https://ted.europa.eu/en/notice/-/detail/817520-2026) 2026-11-24; [ted:791509-2026](https://ted.europa.eu/en/notice/-/detail/791509-2026) 2026-11-13.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

# PROVEN: Spain head to head: Spanish market date of the first copy (clean list, corrected buyers, same pairs as the EU-date twin)

**Idea.** When the first generic or biosimilar copy of a drug is actually on sale in Spain, the regional health services that tender drugs by substance publish a call naming that substance.
**Rule.** If the first generic or biosimilar of an active substance is marketed in Spain, expect a call naming that substance within 540 days from each Spanish buyer that tenders drugs by substance and published a drug call in the last 365 days (only substances that also have an EMA first-copy opinion from 2021 on).
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** AEMPS (Spanish medicines agency): prescription nomenclator, daily open file (field fec_comer = commercialisation date per presentation, flags sw_generico and biosimilar)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 191 in the file, 191 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 24%: 45 of 191 (95% interval 18% to 30%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0.9% (organisation level; after the signal: 24%; n=191) |
| Baseline 2: matched organisations without the signal | 1.1% (46 control organisations) |
| Same organisations, same length of time just before the signal | 0.5% |
| Lift over random days | 21.27 (95% interval 5.48 to 82.61) |
| Lift over matched organisations | 16.85 (95% interval 5.02 to 56.59) |
| Lead time (signal to tender) | median 244.0 days; middle half 109.0 to 379.0; 100% at least 30 days ahead (n=45) |
| Real tenders in scope | 860; caught 42 (4.9%); missed 818 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the call that names the substance
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 191 | 17% (33) | 3.6% (31 of 860) | 11.79 |
| balanced | 540 | 191 | 24% (45) | 4.9% (42 of 860) | 21.27 |
| wide | 730 | 149 | 24% (36) | 5.7% (49 of 860) | 18.30 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 191 scoreable signals (need 30)
- PASS **hit rate**: 24%, 95% interval 18% to 30% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 21.27 (95% interval 5.48 to 82.61) over a baseline of 0.9%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 16.85 (95% interval 5.02 to 56.59) over a baseline of 1.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 244.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-11-14: before 23% (35 of 149), after 24% (10 of 42)

## Leakage
- Signals with any linked tender: 47. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-11-14: before 23% (35 of 149), after 24% (10 of 42). Holds.

## Organisations
- 24 organisations in the signals, 24 found as buyers in the corpus (24 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-10-10: Servicio Murciano de Salud, AEMPS prescription nomenclator: first generic of Pirfenidona carries the commercialisation date 2022-10-10 (PIRFENIDONA DR. REDDYS 267 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG, holder REDDY PHARMA IBERIA S.A., national code 748629, registration 87492; authorised 2022-05-26). Buyer had 11 earlier . [source](https://cima.aemps.es/cima/publico/detalle.html?nregistro=87492)  
  **Predicted** If the first generic or biosimilar of an active substance is marketed in Spain, expect a call naming that substance within 540 days from each Spanish buyer that tenders drugs by substance and published a drug call in the last 365 days (only substances that also have an EMA first-copy opinion from 2021 on). Window closes 2024-04-02.  
  **Happened** 2023-10-24, 379 days later: Servicio Murciano de Salud, SUMINISTRO DE MEDICAMENTOS CON PRINCIPIOS ACTIVOS ABIRATERONA, AZACITIDINA, BEXAROTENO, CAPECITABINA, DASATINIB, EVEROLIMUS, FLUOROURACILO, GLATIRAMERO ACETATO, INTERFERON BETA-1B, PIRFENIDONA.... [ted:646164-2023](https://ted.europa.eu/en/notice/-/detail/646164-2023)
- **Saw** 2023-08-14: HOSPITAL CLINICO SAN CARLOS DE MADRID, AEMPS prescription nomenclator: first generic of Teriflunomida carries the commercialisation date 2023-08-14 (TERIFLUNOMIDA SANDOZ 14 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG, holder SANDOZ FARMACEUTICA S.A., national code 760971, registration 88466; authorised 2022-12-28). Buyer had 16 earlier d. [source](https://cima.aemps.es/cima/publico/detalle.html?nregistro=88466)  
  **Predicted** If the first generic or biosimilar of an active substance is marketed in Spain, expect a call naming that substance within 540 days from each Spanish buyer that tenders drugs by substance and published a drug call in the last 365 days (only substances that also have an EMA first-copy opinion from 2021 on). Window closes 2025-02-04.  
  **Happened** 2023-12-01, 109 days later: HOSPITAL CLINICO SAN CARLOS DE MADRID, Suministro de  TERIFLUNOMIDA 14 MG COMPRIMIDOS con destino al Servic. de Farm. del HCSC de Madrid. [ted:729825-2023](https://ted.europa.eu/en/notice/-/detail/729825-2023)
- **Saw** 2024-06-11: Servicio Madrileño de Salud - Hospital Universitario La Paz, AEMPS prescription nomenclator: first biosimilar of Ustekinumab carries the commercialisation date 2024-06-11 (UZPRUVO 45 MG SOLUCION INYECTABLE EN JERINGA PRECARGADA, holder STADA ARZNEIMITTEL AG, national code 764023, registration 1231784001; authorised 2024-01-11). Buyer had 7 earlier drug calls . [source](https://cima.aemps.es/cima/publico/detalle.html?nregistro=1231784001)  
  **Predicted** If the first generic or biosimilar of an active substance is marketed in Spain, expect a call naming that substance within 540 days from each Spanish buyer that tenders drugs by substance and published a drug call in the last 365 days (only substances that also have an EMA first-copy opinion from 2021 on). Window closes 2025-12-03.  
  **Happened** 2024-08-21, 71 days later: Servicio Madrileño de Salud - Hospital Universitario La Paz, SUMINISTRO DEL MATERIAL NECESARIO PARA LA REALIZACIÓN DE DETERMINACIONES ANALÍTICAS DE MEDICIÓN DE NIVELES DE FÁRMACOS BIOLÓGICOS Y DE ANTICUERPOS FRENTE A ESOS FÁRMACOS Y LA CESIÓN DEL EQUIPAMIENTO NECESARIO EN EL SERVICIO DE INMUNOLOGÍA DEL HOSPITAL UNIVERSITARIO LA PAZ. [ted:500358-2024](https://ted.europa.eu/en/notice/-/detail/500358-2024)
- **Saw** 2024-09-10: Servicio de Salud - Servicios Centrales, AEMPS prescription nomenclator: first generic of Pomalidomida carries the commercialisation date 2024-09-10 (POMALIDOMIDA ACCORD 1 MG CAPSULAS DURAS EFG, holder ACCORD HEALTHCARE S.L.U., national code 765672, registration 1241831004; authorised 2024-09-03). Buyer had 5 earlier drug calls naming a su. [source](https://cima.aemps.es/cima/publico/detalle.html?nregistro=1241831004)  
  **Predicted** If the first generic or biosimilar of an active substance is marketed in Spain, expect a call naming that substance within 540 days from each Spanish buyer that tenders drugs by substance and published a drug call in the last 365 days (only substances that also have an EMA first-copy opinion from 2021 on). Window closes 2026-03-04.  
  **Happened** 2025-12-16, 462 days later: Servicio de Salud - Servicios Centrales, d_sanitaria_varios medicamentos. [ted:833496-2025](https://ted.europa.eu/en/notice/-/detail/833496-2025)
- **Saw** 2025-06-04: Consorci de Salut i d'Atenció Social de Catalunya, AEMPS prescription nomenclator: first generic of Axitinib carries the commercialisation date 2025-06-04 (AXITINIB ACCORD 1 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG, holder ACCORD HEALTHCARE S.L.U., national code 765918, registration 1241847004; authorised 2024-10-07). Buyer had 15 earlier drug ca. [source](https://cima.aemps.es/cima/publico/detalle.html?nregistro=1241847004)  
  **Predicted** If the first generic or biosimilar of an active substance is marketed in Spain, expect a call naming that substance within 540 days from each Spanish buyer that tenders drugs by substance and published a drug call in the last 365 days (only substances that also have an EMA first-copy opinion from 2021 on). Window closes 2026-11-26.  
  **Happened** 2026-02-03, 244 days later: Consorci de Salut i d'Atenció Social de Catalunya, Acuerdo Marco del Suministro de los Medicamentos AXITINIB Y PAZOPANIB. [ted:78412-2026](https://ted.europa.eu/en/notice/-/detail/78412-2026)

Signals with no tender (false alarms): 2022-07-20 Consorci de Salut i d'Atenció Social de Catalunya; 2023-11-13 HOSPITAL CLINICO SAN CARLOS DE MADRID; 2024-09-10 SERVICIO MADRILEÑO DE SALUD - HOSPITAL UNIVERSITARIO 12 DE OCTUBRE.
Tenders with no signal (misses): [ted:816329-2026](https://ted.europa.eu/en/notice/-/detail/816329-2026) 2026-11-24; [ted:817520-2026](https://ted.europa.eu/en/notice/-/detail/817520-2026) 2026-11-24; [ted:787356-2026](https://ted.europa.eu/en/notice/-/detail/787356-2026) 2026-11-12.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

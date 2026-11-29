# PROVEN: Spain: first generic or biosimilar on the market -> call by one of the 13 regional bodies of the clean card, TED + national platform

**Idea.** When the first generic or biosimilar copy of a drug is actually on sale in Spain, the regional health services that tender drugs by substance publish a call naming that substance.
**Rule.** If the first generic or biosimilar of an active substance is marketed in Spain (AEMPS nomenclator; clean first entries only), expect a call naming that substance within 540 days, on TED or on the national platform, from each of the 13 regional bodies of the clean card that tenders drugs by substance (3 earlier drug calls naming a substance in the title for 2 substances) and published a drug call in the last 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** AEMPS (Spanish medicines agency): prescription nomenclator, daily open file (field fec_comer = commercialisation date per presentation, flags sw_generico and biosimilar)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 936 in the file, 545 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 17%: 92 of 545 (95% interval 14% to 20%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.6% (organisation level; after the signal: 17%; n=545) |
| Baseline 2: matched organisations without the signal | 5.1% (28 control organisations) |
| Same organisations, same length of time just before the signal | 0.4% |
| Lift over random days | 6.23 (95% interval 3.65 to 10.64) |
| Lift over matched organisations | 3.29 (95% interval 2.20 to 4.94) |
| Lead time (signal to tender) | median 237.0 days; middle half 98.8 to 368.5; 99% at least 30 days ahead (n=92) |
| Real tenders in scope | 1699; caught 169 (10.0%); missed 1530 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the call that names the substance
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 648 | 13% (87) | 8.6% (147 of 1699) | 6.96 |
| balanced | 540 | 545 | 17% (92) | 10.0% (169 of 1699) | 6.23 |
| wide | 730 | 449 | 19% (87) | 11% (186 of 1699) | 4.35 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 545 scoreable signals (need 30)
- PASS **hit rate**: 17%, 95% interval 14% to 20% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 6.23 (95% interval 3.65 to 10.64) over a baseline of 2.6%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.29 (95% interval 2.20 to 4.94) over a baseline of 5.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 237.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-09-10: before 18% (71 of 391), after 14% (21 of 154)

## Leakage
- Signals with any linked tender: 143. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (1.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-09-10: before 18% (71 of 391), after 14% (21 of 154). Holds.

## Organisations
- 13 organisations in the signals, 13 found as buyers in the corpus (13 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-05-13: Institut Català de la Salut, AEMPS prescription nomenclator: first generic of Tolvaptan carries the commercialisation date 2021-05-13 (TOLVAPTAN TEVA 30 MG + TOLVAPTAN TEVA 60 MG COMPRIMIDOS EFG, holder TEVA B.V., national code 728258, registration 84991; authorised 2020-05-18). Buyer had 3 earlier drug calls naming a substance. [source](https://cima.aemps.es/cima/publico/detalle.html?nregistro=84991)  
  **Predicted** If the first generic or biosimilar of an active substance is marketed in Spain (AEMPS nomenclator; clean first entries only), expect a call naming that substance within 540 days, on TED or on the national platform, from each of the 13 regional bodies of the clean card that tenders drugs by substance (3 earlier drug calls naming a substance in the title for 2 substances) and published a drug call in the last 365 days. Window closes 2022-11-04.  
  **Happened** 2021-07-13, 61 days later: Institut Català de la Salut, Suministro agregado de medicamentos: Cabazitaxel, Lidocaina-Prilocaina, Paclitaxel-Albumina, Pemetrexed, Tolvaptan, Treprostinil. [ted:353025-2021](https://ted.europa.eu/en/notice/-/detail/353025-2021)
- **Saw** 2022-01-14: Servicio Murciano de Salud, AEMPS prescription nomenclator: first generic of Tiotepa carries the commercialisation date 2022-01-14 (THIOTEPA RIEMSER 15 mg POLVO PARA CONCENTRADO PARA SOLUCION PARA PERFUSION EFG, holder ESTEVE PHARMACEUTICALS GMBH, national code 730836, registration 1211536001; authorised 2021-05-10). Buyer had. [source](https://cima.aemps.es/cima/publico/detalle.html?nregistro=1211536001)  
  **Predicted** If the first generic or biosimilar of an active substance is marketed in Spain (AEMPS nomenclator; clean first entries only), expect a call naming that substance within 540 days, on TED or on the national platform, from each of the 13 regional bodies of the clean card that tenders drugs by substance (3 earlier drug calls naming a substance in the title for 2 substances) and published a drug call in the last 365 days. Window closes 2023-07-08.  
  **Happened** 2022-09-07, 236 days later: Servicio Murciano de Salud, Suministro de medicamentos con principios activos lenalidomida, oxaliplatino, pemetrexed, sunitinib, vinorelbina para administración vía oral, tiotepa, carmustina y docetaxel a los centros dependientes del Servicio murciano de salud, mediante procedimiento abierto. || Lotes: Lenalidomida | Oxaliplatino concentrado para perfusión | Pemetrexed concentrado para perfusión. | Sunitinib | Vinorelbina oral | Tiotepa | Carmustina | Docetaxel concentrado para perfusión.. [placsp:pcsp-11112409](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=PtgNuOxMj7sSugstABGr5A%3D%3D)
- **Saw** 2024-08-12: Servicio de Salud - Servicios Centrales, AEMPS prescription nomenclator: first generic of Bosutinib carries the commercialisation date 2024-08-12 (BOSUTINIB STADA 100 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG, holder LABORATORIO STADA S.L., national code 764409, registration 89383; authorised 2024-02-26). Buyer had 7 earlier drug calls n. [source](https://cima.aemps.es/cima/publico/detalle.html?nregistro=89383)  
  **Predicted** If the first generic or biosimilar of an active substance is marketed in Spain (AEMPS nomenclator; clean first entries only), expect a call naming that substance within 540 days, on TED or on the national platform, from each of the 13 regional bodies of the clean card that tenders drugs by substance (3 earlier drug calls naming a substance in the title for 2 substances) and published a drug call in the last 365 days. Window closes 2026-02-03.  
  **Happened** 2025-08-12, 365 days later: Servicio de Salud - Servicios Centrales, d_sanitaria_medicamentos_oncológicos y otros. [ted:526258-2025](https://ted.europa.eu/en/notice/-/detail/526258-2025)
- **Saw** 2024-09-10: Servicio de Salud - Servicios Centrales, AEMPS prescription nomenclator: first generic of Pomalidomida carries the commercialisation date 2024-09-10 (POMALIDOMIDA ACCORD 1 MG CAPSULAS DURAS EFG, holder ACCORD HEALTHCARE S.L.U., national code 765672, registration 1241831004; authorised 2024-09-03). Buyer had 7 earlier drug calls naming a su. [source](https://cima.aemps.es/cima/publico/detalle.html?nregistro=1241831004)  
  **Predicted** If the first generic or biosimilar of an active substance is marketed in Spain (AEMPS nomenclator; clean first entries only), expect a call naming that substance within 540 days, on TED or on the national platform, from each of the 13 regional bodies of the clean card that tenders drugs by substance (3 earlier drug calls naming a substance in the title for 2 substances) and published a drug call in the last 365 days. Window closes 2026-03-04.  
  **Happened** 2025-12-16, 462 days later: Servicio de Salud - Servicios Centrales, d_sanitaria_varios medicamentos. [ted:833496-2025](https://ted.europa.eu/en/notice/-/detail/833496-2025)
- **Saw** 2025-06-04: OSAKIDETZA - Servicio Vasco de Salud - Organización Central, AEMPS prescription nomenclator: first generic of Axitinib carries the commercialisation date 2025-06-04 (AXITINIB ACCORD 1 MG COMPRIMIDOS RECUBIERTOS CON PELICULA EFG, holder ACCORD HEALTHCARE S.L.U., national code 765918, registration 1241847004; authorised 2024-10-07). Buyer had 107 earlier drug c. [source](https://cima.aemps.es/cima/publico/detalle.html?nregistro=1241847004)  
  **Predicted** If the first generic or biosimilar of an active substance is marketed in Spain (AEMPS nomenclator; clean first entries only), expect a call naming that substance within 540 days, on TED or on the national platform, from each of the 13 regional bodies of the clean card that tenders drugs by substance (3 earlier drug calls naming a substance in the title for 2 substances) and published a drug call in the last 365 days. Window closes 2026-11-26.  
  **Happened** 2025-09-10, 98 days later: OSAKIDETZA - Servicio Vasco de Salud - Organización Central, Suministro de Fenilbutirato de Na (DOE), Fenilbutirato Glicerilo (DOE), Paclitaxel (DOE) unido a alb en formulación de nanopartículas, Povidona (DOE), Pantoprazol (DOE), Axitinib(DOE) y Maraviroc(DOE). [ted:591246-2025](https://ted.europa.eu/en/notice/-/detail/591246-2025)

Signals with no tender (false alarms): 2021-02-03 Gobierno Vasco - Salud; 2022-09-20 Servicio Murciano de Salud; 2024-06-11 Gerencia Regional de Salud de Castilla y León.
Tenders with no signal (misses): [ted:816329-2026](https://ted.europa.eu/en/notice/-/detail/816329-2026) 2026-11-24; [ted:817520-2026](https://ted.europa.eu/en/notice/-/detail/817520-2026) 2026-11-24; [placsp:agg-20997795](https://www.contratacion.euskadi.eus/webkpe00-kpeperfi/es/contenidos/anuncio_contratacion/expjaso766277/es_doc/index.html) 2026-11-24.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-01-02 to 2026-11-27; plus lab/corpus_extra/w4s-es-placsp-drug-calls.jsonl (6209 tenders). Thresholds: lab/bench.py, top of file.

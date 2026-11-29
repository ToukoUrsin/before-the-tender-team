# DEAD: Spain: preliminary market consultations on PLACSP, then a call on PLACSP or TED (same CPV group) (medical and lab only)

**Idea.** A Spanish contracting body that opens a preliminary market consultation on the national platform is writing a specification; its contract notice in the same CPV group follows. The consultation is not on TED.
**Rule.** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) in the same CPV group (first three digits) within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** PLACSP open data, syndication 1403 "Consultas preliminares de mercado" (ATOM, yearly zip files; reuse allowed with attribution)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.11, interval 0.93 to 1.32, a lift of 1.5 is ruled out; these organisations publish such a tender anyway: 79% of random days are followed by one inside the window, so the best possible lift is 1.27 and the measured one is 1.11

| | |
|---|---|
| Signals | 71 in the file, 54 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 87%: 47 of 54 (95% interval 76% to 94%) |
| Baseline 1: same organisations, random days away from the signal's own window | 79% (organisation level; after the signal: 87%; n=54) |
| Baseline 2: matched organisations without the signal | 53% (103 control organisations) |
| Same organisations, same length of time just before the signal | 89% |
| Lift over random days | 1.11 (95% interval 0.93 to 1.32) |
| Lift over matched organisations | 1.64 (95% interval 1.25 to 2.16) |
| Lead time (signal to tender) | median 82.0 days; middle half 25.5 to 136.5; 68% at least 30 days ahead (n=47) |
| Real tenders in scope | 27668; caught 1203 (4.3%); missed 26465 |
| Of those in Viran's dataset | 15 in scope, 0 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 62 | 79% (49) | 2.5% (706 of 27668) | 1.13 |
| balanced | 365 | 54 | 87% (47) | 4.3% (1203 of 27668) | 1.11 |
| wide | 540 | 45 | 91% (41) | 5.2% (1436 of 27668) | 1.14 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 54 scoreable signals (need 30)
- PASS **hit rate**: 87%, 95% interval 76% to 94% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.11 (95% interval 0.93 to 1.32) over a baseline of 79%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 1.64 (95% interval 1.25 to 2.16) over a baseline of 53%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 82.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-09-20: before 87% (33 of 38), after 88% (14 of 16)

## Leakage
- Signals with any linked tender: 65. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 4 (8.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-09-20: before 87% (33 of 38), after 88% (14 of 16). Holds.

## Organisations
- 26 organisations in the signals, 26 found as buyers in the corpus (4 exact name, 0 by name inside name, 0 by key words, 22 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-11-23: Dirección Gerencia de Unión de Mutuas, Mutua Colaboradora con la Seguridad Social Nº 267, CPM 06/2022 | Suministro de material sanitario fungible para las delegaciones de Unión de Mutuas, MCSS nº 267 (PLACSP-CPM-11935740). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=jg2V856TQDF7h85%2Fpmmsfw%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) in the same CPV group (first three digits) within 365 days. Window closes 2023-11-23.  
  **Happened** 2023-04-07, 135 days later: Dirección Gerencia de Unión de Mutuas, Mutua Colaboradora con la Seguridad Social Nº 267, Suministro de material fungible sanitario para Unión de Mutuas, MCSS nº 267.. [ted:211981-2023](https://ted.europa.eu/en/notice/-/detail/211981-2023)
- **Saw** 2023-03-10: Gerencia Regional de Salud de Castilla y León, CPM SUMINISTRO DISPOSITIVOS DE PUNCIÓN | Recabar información de los operadores económicos, relativa a realizar una adecuada valoración de los precios del mercado del sector de los productos que se van a adquirir en función de sus características técnicas, y tener en cuenta, si procede, la informació (PLACSP-CPM-12323093). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=zjI5cbSitLqiEJrVRqloyA%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) in the same CPV group (first three digits) within 365 days. Window closes 2024-03-09.  
  **Happened** 2023-05-31, 82 days later: Gerencia Regional de Salud de Castilla y León, celebración de un acuerdo marco con varios adjudicatarios para el suministro de dispositivos de punción (catéteres, agujas, agujas con jeringa y lancetas) con destino a centros sanitarios dependientes de la Gerencia Regional de Salud. [placsp:12845854](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=06RzaJB7TMp9Zh%2FyRJgM8w%3D%3D)
- **Saw** 2023-03-22: Gerencia de Atención Sanitaria del Instituto Nacional de Gestión Sanitaria en Ceuta, GERENCIA DE ATENCION SANITARIA DE CEUTA | Precios de mercado para adquisición de fungibles e implantes para el servicio de otorrinolaringología. (PLACSP-CPM-12405403). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=ow4g7HSf2xMBPRBxZ4nJ%2Fg%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) in the same CPV group (first three digits) within 365 days. Window closes 2024-03-21.  
  **Happened** 2023-04-16, 25 days later: Gerencia de Atención Sanitaria del Instituto Nacional de Gestión Sanitaria en Ceuta, Suministro de equipos médicos para los Servicios de Pediatría, Anestesia y Reanimación y Unidad de Cuidados Intensivos del Hospital Universitario de Ceuta. [placsp:12554474](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=7y1ETqPaWv5vYnTkQN0%2FZA%3D%3D)
- **Saw** 2024-05-13: Comisión Ejecutiva del Consorcio para el Diseño, Construcción, Equipamiento y Explotación del Centro de Láseres Pulsados Ultracortos Ultraintensos, CPM 01/2024 | Consulta preliminar al mercado para la contratación del diseño, suministro, entrega e instalación de una nueva línea de transporte del haz de PW VEGA-3 - Actuación cofinanciada con fondos PRTR-Next Generation EU (PLACSP-CPM-14911151). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=0hMXbsx0nrXgL1BHd3qjQA%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) in the same CPV group (first three digits) within 365 days. Window closes 2025-05-13.  
  **Happened** 2024-05-20, 7 days later: Comisión Ejecutiva del Consorcio para el Diseño, Construcción, Equipamiento y Explotación del Centro de Láseres Pulsados Ultracortos Ultraintensos, Suministro y entrega del sistema de motorización de la zona experimental VEGA del Consorcio del Centro de Láseres Pulsados (CLPU), susceptible de financiación con fondos FEDER. [placsp:14965728](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=1hKx%2BNXK2pOqb7rCcv76BA%3D%3D)
- **Saw** 2025-03-17: Gerencia Regional de Salud de Castilla y León, CPM ABSORBENTES INCONTINENCIA ORINA | Recabar información de los operadores económicos, relativa a realizar una adecuada valoración económica de los productos que se van a adquirir, y tener en cuenta, si procede, la información recibida para elaborar el Pliego de prescripciones técnicas (PPT) y plie (PLACSP-CPM-16930333). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=dgKrtHvr%2Fqv10HRJw8TEnQ%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) in the same CPV group (first three digits) within 365 days. Window closes 2026-03-17.  
  **Happened** 2025-09-21, 188 days later: Gerencia Regional de Salud de Castilla y León, Suministro y distribución de absorbentes de incontinencia de orina (AIO), con destino a los usuarios de los centros residenciales de la Comunidad de Castilla y León, que sean beneficiarios de la prestación farmacéutica del Sistema de la Seguridad Social.. [placsp:18023749](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=uIbN8fGQdVB6nTs9LZ9RhQ%3D%3D)

Signals with no tender (false alarms): 2022-06-13 Diputación Provincial de Cádiz (PLACSP-CPM-11932776); 2022-07-27 Diputación Provincial de Cádiz (PLACSP-CPM-11934400); 2022-08-29 Diputación Provincial de Cádiz (PLACSP-CPM-11935023).
Tenders with no signal (misses): [ted:824626-2026](https://ted.europa.eu/en/notice/-/detail/824626-2026) 2026-11-27; [ted:824933-2026](https://ted.europa.eu/en/notice/-/detail/824933-2026) 2026-11-27; [ted:825551-2026](https://ted.europa.eu/en/notice/-/detail/825551-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-04-01 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-mkt-es-placsp-tenders.jsonl (678593 tenders). Thresholds: lab/bench.py, top of file.

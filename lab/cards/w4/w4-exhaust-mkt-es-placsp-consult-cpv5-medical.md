# PARTIAL: Spain: preliminary market consultations on PLACSP, then a call on PLACSP or TED (same five CPV digits) (medical and lab only)

**Idea.** A Spanish contracting body that opens a preliminary market consultation on the national platform is writing a specification; its contract notice in the same CPV group follows. The consultation is not on TED.
**Rule.** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) with the same first five CPV digits within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** PLACSP open data, syndication 1403 "Consultas preliminares de mercado" (ATOM, yearly zip files; reuse allowed with attribution)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.30 (95% interval 0.98 to 1.71) over a baseline of 57%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 71 in the file, 54 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 74%: 40 of 54 (95% interval 61% to 84%) |
| Baseline 1: same organisations, random days away from the signal's own window | 57% (organisation level; after the signal: 74%; n=54) |
| Baseline 2: matched organisations without the signal | 23% (103 control organisations) |
| Same organisations, same length of time just before the signal | 72% |
| Lift over random days | 1.30 (95% interval 0.98 to 1.71) |
| Lift over matched organisations | 3.19 (95% interval 1.92 to 5.30) |
| Lead time (signal to tender) | median 109.0 days; middle half 32.0 to 190.5; 75% at least 30 days ahead (n=40) |
| Real tenders in scope | 27668; caught 223 (0.8%); missed 27445 |
| Of those in Viran's dataset | 15 in scope, 0 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 62 | 45% (28) | 0.4% (114 of 27668) | 1.19 |
| balanced | 365 | 54 | 74% (40) | 0.8% (223 of 27668) | 1.30 |
| wide | 540 | 45 | 82% (37) | 1.0% (278 of 27668) | 1.26 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 54 scoreable signals (need 30)
- PASS **hit rate**: 74%, 95% interval 61% to 84% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.30 (95% interval 0.98 to 1.71) over a baseline of 57%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.19 (95% interval 1.92 to 5.30) over a baseline of 23%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 109.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-09-20: before 79% (30 of 38), after 62% (10 of 16)

## Leakage
- Signals with any linked tender: 54. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (5.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-09-20: before 79% (30 of 38), after 62% (10 of 16). Holds.

## Organisations
- 26 organisations in the signals, 26 found as buyers in the corpus (4 exact name, 0 by name inside name, 0 by key words, 22 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-06-09: Gerencia Regional de Salud de Castilla y León, CPM absorbentes | Suministro y distribución de absorbentes de incontinencia de orina (AIO) con destino a los usuarios de centros residenciales de la Comunidad de Castilla y León que sean beneficiarios de la prestación farmacéutica del sistema de la Seguridad Social (PLACSP-CPM-11932450). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=B%2FV9k%2Bia7L5vYnTkQN0%2FZA%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) with the same first five CPV digits within 365 days. Window closes 2023-06-09.  
  **Happened** 2022-09-22, 105 days later: Gerencia Regional de Salud de Castilla y León, absorbentes de incontinencia de orina. [placsp:11219136](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=xgva4N7InRxvYnTkQN0%2FZA%3D%3D)
- **Saw** 2024-04-04: Dirección Gerencia de Unión de Mutuas, Mutua Colaboradora con la Seguridad Social Nº 267, CPM 4/2024 | Suministro de material fungible sanitario para las delegaciones de Unión de Mutuas. (PLACSP-CPM-14665711). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=HllDP3894OCS81gZFETWmA%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) with the same first five CPV digits within 365 days. Window closes 2025-04-04.  
  **Happened** 2024-12-03, 243 days later: Dirección Gerencia de Unión de Mutuas, Mutua Colaboradora con la Seguridad Social Nº 267, Suministro de material para la reparación de hernias discales vía endoscópica en el instituto de traumatología de Unión de Mutuas. [placsp:16208463](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=SR%2F5AjZ%2FfTjgL1BHd3qjQA%3D%3D)
- **Saw** 2025-03-17: Gerencia Regional de Salud de Castilla y León, CPM ABSORBENTES INCONTINENCIA ORINA | Recabar información de los operadores económicos, relativa a realizar una adecuada valoración económica de los productos que se van a adquirir, y tener en cuenta, si procede, la información recibida para elaborar el Pliego de prescripciones técnicas (PPT) y plie (PLACSP-CPM-16930333). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=dgKrtHvr%2Fqv10HRJw8TEnQ%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) with the same first five CPV digits within 365 days. Window closes 2026-03-17.  
  **Happened** 2025-09-21, 188 days later: Gerencia Regional de Salud de Castilla y León, Suministro y distribución de absorbentes de incontinencia de orina (AIO), con destino a los usuarios de los centros residenciales de la Comunidad de Castilla y León, que sean beneficiarios de la prestación farmacéutica del Sistema de la Seguridad Social.. [placsp:18023749](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=uIbN8fGQdVB6nTs9LZ9RhQ%3D%3D)
- **Saw** 2025-05-13: Gerencia de Servicios Sanitarios del Área de Salud de Lanzarote, CPM_MATERIAL Y EQUIPAMIENTO LABORATORIO GSSLZ | Consulta preliminar al mercado para la adquisición del material para la realización de las determinaciones analíticas propias del Servicio de Análisis Clínicos y del Servicio de Hematología, del Hospital Universitario Doctor José Molina Orosa, con cesi (PLACSP-CPM-17271437). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=8mHKNSuempiFlFRHfEzEaw%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) with the same first five CPV digits within 365 days. Window closes 2026-05-13.  
  **Happened** 2025-06-02, 20 days later: Gerencia de Servicios Sanitarios del Área de Salud de Lanzarote, Suministro de los reactivos necesarios con cesión de equipamiento para el Complejo Hospitalario Universitario Insular Materno Infantil, con el fin de atender las necesidades no cubiertas en condiciones de calidad, de los servicios ofrecidos a los pacientes del Sistema Nacional de Salud dentro del Ca. [placsp:17395048](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=eA39tvCpJwQUqXM96WStVA%3D%3D)
- **Saw** 2025-11-06: Gerencia de MAZ Mútua de Accidentes de Trabajo y Enfermedades Profesionales de la Seguridad Social nº 11, SUMINISTRO NEURONAVEGADOR | Consulta preliminar del mercado sobre la contratación del suministro y mantenimiento mediante arrendamiento con opción a compra de neuronavegador con estación de adquisición de imagen y suministro de fungible para el servicio de neurocirugía del hospital general MAZ M.C.S (PLACSP-CPM-18334172). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=QNRxwEuWThzCfVQHDepjGQ%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) with the same first five CPV digits within 365 days. Window closes 2026-11-06.  
  **Happened** 2025-12-05, 29 days later: Gerencia de MAZ Mútua de Accidentes de Trabajo y Enfermedades Profesionales de la Seguridad Social nº 11, Suministro de agujas, jeringas, catéteres periféricos cortos, sets punzantes y equipos de infusión en cesión para uso sanitario de MAZ M.C.S.S. Nº11. [placsp:18535803](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=YvvbOcyO3yY7%2B9FIQYNjeQ%3D%3D)

Signals with no tender (false alarms): 2022-06-13 Diputación Provincial de Cádiz (PLACSP-CPM-11932776); 2022-08-04 Fundación del Centro Supercomputación de Castilla y León (PLACSP-CPM-11934846); 2024-12-11 Presidencia del Patronato de la Fundación Clínica Universitaria de la Universidad Rey Juan Carlos (PLACSP-CPM-16258509).
Tenders with no signal (misses): [ted:824626-2026](https://ted.europa.eu/en/notice/-/detail/824626-2026) 2026-11-27; [ted:824933-2026](https://ted.europa.eu/en/notice/-/detail/824933-2026) 2026-11-27; [ted:825551-2026](https://ted.europa.eu/en/notice/-/detail/825551-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-04-01 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-mkt-es-placsp-tenders.jsonl (678593 tenders). Thresholds: lab/bench.py, top of file.

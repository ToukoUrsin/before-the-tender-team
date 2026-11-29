# PARTIAL: Spain: preliminary market consultations on PLACSP, then the call for the same object (medical and lab only)

**Idea.** A Spanish contracting body that opens a preliminary market consultation on the national platform is writing a specification; its contract notice in the same CPV group follows. The consultation is not on TED.
**Rule.** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (PLACSP, a regional platform or TED) whose title contains the two rarest words of the consultation's title within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** PLACSP open data, syndication 1403 "Consultas preliminares de mercado" (ATOM, yearly zip files; reuse allowed with attribution)

**Verdict: PARTIAL.** fails: holds after the cut date (cut 2024-09-20: before 34% (13 of 38), after 6.2% (1 of 16))

| | |
|---|---|
| Signals | 71 in the file, 54 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 26%: 14 of 54 (95% interval 16% to 39%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.6% (organisation level; after the signal: 26%; n=54) |
| Baseline 2: matched organisations without the signal | 0% (103 control organisations) |
| Same organisations, same length of time just before the signal | 8.3% |
| Lift over random days | 3.55 (95% interval 1.27 to 9.99) |
| Lift over matched organisations | 29.00 (95% interval 1.77 to 474.21) |
| Lead time (signal to tender) | median 194.5 days; middle half 150.5 to 263.5; 100% at least 30 days ahead (n=14) |
| Real tenders in scope | 27668; caught 45 (0.2%); missed 27623 |
| Of those in Viran's dataset | 15 in scope, 0 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 62 | 11% (7) | 0.1% (20 of 27668) | 2.05 |
| balanced | 365 | 54 | 26% (14) | 0.2% (45 of 27668) | 3.55 |
| wide | 540 | 45 | 29% (13) | 0.2% (46 of 27668) | 1.75 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 54 scoreable signals (need 30)
- PASS **hit rate**: 26%, 95% interval 16% to 39% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.55 (95% interval 1.27 to 9.99) over a baseline of 6.6%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 29.00 (95% interval 1.77 to 474.21) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 194.5 days (need 30)
- FAIL **holds after the cut date**: cut 2024-09-20: before 34% (13 of 38), after 6.2% (1 of 16)

## Leakage
- Signals with any linked tender: 20. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-09-20: before 34% (13 of 38), after 6.2% (1 of 16). Does not hold.

## Organisations
- 26 organisations in the signals, 26 found as buyers in the corpus (4 exact name, 0 by name inside name, 0 by key words, 22 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-11-29: Servicio de Salud de las Illes Balears, CP 5 VPG Ibsalut | Suministro de dispositivos de toma de muestra, reactivos, material fungible y cesión de equipamiento necesarios para el cribado del virus del papiloma humano de alto riesgo (VPH) en Illes Balears (PLACSP-CPM-13821550). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=0d8io2SOcmXua%2Fi14w%2FPLA%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (PLACSP, a regional platform or TED) whose title contains the two rarest words of the consultation's title within 365 days. Window closes 2024-11-28.  
  **Happened** 2024-08-11, 256 days later: Servicio de Salud de las Illes Balears, Dispositivos de toma de muestra, reactivos, material fungible y cesión del equipamiento necesario para cribado del virus del papiloma humano de alto riesgo (VPH-AP) en los hospitales de le Illes Balears. [placsp:15481648](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=bdwX0Ca8u6ezz8fXU2i3eQ%3D%3D)
- **Saw** 2024-03-08: Empresa de Transformación Agraria S.A.,S.M.E., M.P., (TRAGSA), CPTSA00031 | Suministro de cuatro caudalímetros térmicos para la medición de gases en el banco de ensayo de ventosas del Laboratorio Central para Ensayo de Materiales y Equipos de Riego del Centro Nacional de Tecnología de Regadíos CENTER (San Fernando de Henares), (PLACSP-CPM-14512282). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=HOr2wJTqf%2FfE6P%2FuLemXRw%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (PLACSP, a regional platform or TED) whose title contains the two rarest words of the consultation's title within 365 days. Window closes 2025-03-08.  
  **Happened** 2024-04-26, 49 days later: Empresa de Transformación Agraria S.A.,S.M.E., M.P., (TRAGSA), Suministro de cuatro caudalímetros térmicos para la medición de gases en el banco de ensayo de ventosas del Centro Nacional de Tecnología de Regadíos (CENTER) ubicado en San Fernando de Henares (Madrid). . [placsp:14808688](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=z62HCmCCB4jkY6rls5tG9A%3D%3D)
- **Saw** 2024-04-04: Gerencia de MAZ Mútua de Accidentes de Trabajo y Enfermedades Profesionales de la Seguridad Social nº 11, 2024/A/SUM/0274 | Consulta preliminar del mercado sobre la contratación del suministro de implantes quirúrgicos y sistemas de fijación para cirugía de columna y sistemas de vertebroplastias y cifoplastias para MAZ M.C.S.S. N.º 11 (PLACSP-CPM-14665712). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=%2FW%2Fg2xS2hinXOjazN1Dw9Q%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (PLACSP, a regional platform or TED) whose title contains the two rarest words of the consultation's title within 365 days. Window closes 2025-04-04.  
  **Happened** 2024-10-06, 185 days later: Gerencia de MAZ Mútua de Accidentes de Trabajo y Enfermedades Profesionales de la Seguridad Social nº 11, Suministro de implantes quirúrgicos y sistemas de fijación para cirugía de columna y sistemas de vertebroplastias y cifoplastias para MAZ M.C.S.S. Nº 11. [placsp:15792808](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=jEjAJgpu99zzAq95uGTrDQ%3D%3D)
- **Saw** 2024-04-04: Dirección Gerencia de Unión de Mutuas, Mutua Colaboradora con la Seguridad Social Nº 267, CPM 4/2024 | Suministro de material fungible sanitario para las delegaciones de Unión de Mutuas. (PLACSP-CPM-14665711). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=HllDP3894OCS81gZFETWmA%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (PLACSP, a regional platform or TED) whose title contains the two rarest words of the consultation's title within 365 days. Window closes 2025-04-04.  
  **Happened** 2025-01-30, 301 days later: Dirección Gerencia de Unión de Mutuas, Mutua Colaboradora con la Seguridad Social Nº 267, Suministro de material fungible sanitario para las delegaciones de Unión de Mutuas.. [placsp:16577792](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=Si4qMgzjs%2BFq1DdmE7eaXg%3D%3D)
- **Saw** 2025-07-01: Servicio de Salud de las Illes Balears, SSCC CP DIAL | suministro para la Diálisis peritoneal y hemodiálisis domiciliaria (PLACSP-CPM-17583642). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=Qsv5%2BH4iTNjyoM4us5k4vw%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (PLACSP, a regional platform or TED) whose title contains the two rarest words of the consultation's title within 365 days. Window closes 2026-07-01.  
  **Happened** 2025-11-22, 144 days later: Servicio de Salud de las Illes Balears, AM múltiple cerrado de para el suministro de equipos, aparatos, materiales y accesorios necesarios para llevar a cabo los tratamientos de diálisis peritoneal y hemodiálisis (domiciliaria) en las Islas Baleares. [placsp:18443567](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=WY05Hd1gBYFQFSeKCRun4Q%3D%3D)

Signals with no tender (false alarms): 2022-05-16 TGSS-Dirección provincial de Barcelona (PLACSP-CPM-11932563); 2023-03-10 Gerencia Regional de Salud de Castilla y León (PLACSP-CPM-12323093); 2025-02-04 Servicio de Salud de las Illes Balears (PLACSP-CPM-16610592).
Tenders with no signal (misses): [ted:824626-2026](https://ted.europa.eu/en/notice/-/detail/824626-2026) 2026-11-27; [ted:824933-2026](https://ted.europa.eu/en/notice/-/detail/824933-2026) 2026-11-27; [ted:825551-2026](https://ted.europa.eu/en/notice/-/detail/825551-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-04-01 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-mkt-es-placsp-tenders.jsonl (678593 tenders). Thresholds: lab/bench.py, top of file.

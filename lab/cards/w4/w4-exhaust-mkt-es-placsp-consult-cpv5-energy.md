# PARTIAL: Spain: preliminary market consultations on PLACSP, then a call on PLACSP or TED (same five CPV digits) (energy only)

**Idea.** A Spanish contracting body that opens a preliminary market consultation on the national platform is writing a specification; its contract notice in the same CPV group follows. The consultation is not on TED.
**Rule.** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) with the same first five CPV digits within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** PLACSP open data, syndication 1403 "Consultas preliminares de mercado" (ATOM, yearly zip files; reuse allowed with attribution)

**Verdict: PARTIAL.** fails: enough signals (17 scoreable signals (need 30)); fails: beats the same organisations on random days (lift 1.54 (95% interval 0.76 to 3.14) over a baseline of 37%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 3.00 (95% interval 1.08 to 8.30) over a baseline of 18%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2025-01-27: before 58% (7 of 12), after 60% (3 of 5); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 19 in the file, 17 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 59%: 10 of 17 (95% interval 36% to 78%) |
| Baseline 1: same organisations, random days away from the signal's own window | 37% (organisation level; after the signal: 59%; n=17) |
| Baseline 2: matched organisations without the signal | 18% (79 control organisations) |
| Same organisations, same length of time just before the signal | 23% |
| Lift over random days | 1.54 (95% interval 0.76 to 3.14) |
| Lift over matched organisations | 3.00 (95% interval 1.08 to 8.30) |
| Lead time (signal to tender) | median 151.0 days; middle half 124.5 to 200.0; 100% at least 30 days ahead (n=10) |
| Real tenders in scope | 8682; caught 27 (0.3%); missed 8655 |
| Of those in Viran's dataset | 3 in scope, 0 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 19 | 42% (8) | 0.1% (12 of 8682) | 1.73 |
| balanced | 365 | 17 | 59% (10) | 0.3% (27 of 8682) | 1.54 |
| wide | 540 | 15 | 73% (11) | 0.4% (35 of 8682) | 1.79 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 17 scoreable signals (need 30)
- PASS **hit rate**: 59%, 95% interval 36% to 78% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.54 (95% interval 0.76 to 3.14) over a baseline of 37%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 3.00 (95% interval 1.08 to 8.30) over a baseline of 18%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 151.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-01-27: before 58% (7 of 12), after 60% (3 of 5); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 14. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-01-27: before 58% (7 of 12), after 60% (3 of 5); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 16 organisations in the signals, 16 found as buyers in the corpus (5 exact name, 0 by name inside name, 0 by key words, 11 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-11-25: Dirección Económico-Financiera de ENAIRE, CPM 1/2022_ENERGIA | Recabar información referente a diversos aspectos relativos al suministro de energía eléctrica para ENAIRE (PLACSP-CPM-11935861). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=04Lg%2FOxsxkkuf4aBO%2BvQlQ%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) with the same first five CPV digits within 365 days. Window closes 2023-11-25.  
  **Happened** 2023-03-24, 119 days later: Dirección Económico-Financiera de ENAIRE, Adquisición de material de electricidad para los Servicios Centrales de ENAIRE. [placsp:12424044](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=cuVU0%2BYhrJABPRBxZ4nJ%2Fg%3D%3D)
- **Saw** 2022-12-27: Junta de Gobierno del Ayuntamiento de Murcia, P_22_0239 | Con el objeto de preparar la licitación del contrato relativo al SUMINISTRO DE ENERGÍA ELÉCTRICA EN EL AYUNTAMIENTO DE MURCIA, MEDIANTE DOS (2) LOTES, por el Servicio de Alumbrado Público y Servicios Industriales se ha solicitado efectuar consulta preliminar de mercado, abierta y dirigid (PLACSP-CPM-11936201). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=RyP17q1mhzR7h85%2Fpmmsfw%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) with the same first five CPV digits within 365 days. Window closes 2023-12-27.  
  **Happened** 2023-05-21, 145 days later: Junta de Gobierno del Ayuntamiento de Murcia, Suministro de energía eléctrica en el Ayuntamiento de Murcia, mediante dos (2) lotes. [placsp:12779111](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=mbh17WNRpPV70UvEyYJSGw%3D%3D)
- **Saw** 2024-03-06: Secretaría General de la Consejería de Educación, Cultura y Deportes de la Junta de Comunidades de Castilla-La Mancha, EDU01 | Aspectos relacionadas con la contratación del suministro de gasóleo C para los centros de Educación Secundaria dependientes de la Consejería de Educación, Cultura y Deportes de Castilla-La Mancha. (PLACSP-CPM-14497560). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=EsVnrhoQJetxseVhcqrkhw%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) with the same first five CPV digits within 365 days. Window closes 2025-03-06.  
  **Happened** 2024-09-19, 197 days later: Secretaría General de la Consejería de Educación, Cultura y Deportes de la Junta de Comunidades de Castilla-La Mancha, Suministro gasóleo para calefacción edificio EASM Ciudad Real. [placsp:15681917](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=3i2T%2F2tmnKc3vLk2DU2Ddg%3D%3D)
- **Saw** 2024-12-03: Gerencia de la Empresa Municipal de Aguas y Saneamiento de Murcia S.A., CPM 001-SER-2024 | Consulta preliminar del mercado proyecto de Compra Pública de Innovación “GeHMA (Gestión de Recursos Hídricos y Medio Ambiente)” (PLACSP-CPM-16211498). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=dvj2QPVT3RwZDGvgaZEVxQ%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) with the same first five CPV digits within 365 days. Window closes 2025-12-03.  
  **Happened** 2025-07-25, 234 days later: Gerencia de la Empresa Municipal de Aguas y Saneamiento de Murcia S.A., Servicio de Conservación de Redes, obra civil y obras de renovación y mejora de infraestructuras de EMUASA - 3 lotes. [placsp:17739303](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=b25qwlRsQ06FlFRHfEzEaw%3D%3D)
- **Saw** 2025-04-07: Dirección General Económico-Financiera de la Entidad Pública Empresarial RENFE-Operadora, 2025-CONS-001 | Preparación de la licitación del suministro de energía eléctrica para usos distintos de tracción y venta de excedentes con garantías de origen (PLACSP-CPM-17079258). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=TtbErn1OEaZVkTabT%2FRM8A%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) with the same first five CPV digits within 365 days. Window closes 2026-04-07.  
  **Happened** 2025-05-28, 51 days later: Dirección General Económico-Financiera de la Entidad Pública Empresarial RENFE-Operadora, Acuerdo marco para el suministro de energía eléctrica para usos distintos de tracción y venta de excedentes y garantías de origen. [placsp:17363075](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=dggjnmp6GzvzAq95uGTrDQ%3D%3D)

Signals with no tender (false alarms): 2023-06-27 Gerencia del Hospital Intermutual de Levante (PLACSP-CPM-12988426); 2024-07-15 Alcaldía del Ayuntamiento de Consuegra (PLACSP-CPM-15322907); 2025-01-27 Junta de Contratación del Ministerio de Defensa (PLACSP-CPM-16554588).
Tenders with no signal (misses): [ted:827384-2026](https://ted.europa.eu/en/notice/-/detail/827384-2026) 2026-11-27; [ted:827780-2026](https://ted.europa.eu/en/notice/-/detail/827780-2026) 2026-11-27; [placsp:21009268](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=Wbmu5LxRQBWkU02jNGj1Fw%3D%3D) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-04-01 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-mkt-es-placsp-tenders.jsonl (678593 tenders). Thresholds: lab/bench.py, top of file.

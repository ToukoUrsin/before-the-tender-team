# PARTIAL: Spain: preliminary market consultations on PLACSP, then a call on PLACSP or TED (same CPV group) (energy only)

**Idea.** A Spanish contracting body that opens a preliminary market consultation on the national platform is writing a specification; its contract notice in the same CPV group follows. The consultation is not on TED.
**Rule.** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) in the same CPV group (first three digits) within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** PLACSP open data, syndication 1403 "Consultas preliminares de mercado" (ATOM, yearly zip files; reuse allowed with attribution)

**Verdict: PARTIAL.** fails: enough signals (17 scoreable signals (need 30)); fails: beats the same organisations on random days (lift 1.25 (95% interval 0.75 to 2.08) over a baseline of 56%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.87 (95% interval 0.95 to 3.66) over a baseline of 36%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2025-01-27: before 67% (8 of 12), after 80% (4 of 5); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 19 in the file, 17 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 71%: 12 of 17 (95% interval 47% to 87%) |
| Baseline 1: same organisations, random days away from the signal's own window | 56% (organisation level; after the signal: 71%; n=17) |
| Baseline 2: matched organisations without the signal | 36% (79 control organisations) |
| Same organisations, same length of time just before the signal | 31% |
| Lift over random days | 1.25 (95% interval 0.75 to 2.08) |
| Lift over matched organisations | 1.87 (95% interval 0.95 to 3.66) |
| Lead time (signal to tender) | median 130.0 days; middle half 74.5 to 173.2; 92% at least 30 days ahead (n=12) |
| Real tenders in scope | 8682; caught 37 (0.4%); missed 8645 |
| Of those in Viran's dataset | 3 in scope, 0 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 19 | 58% (11) | 0.2% (21 of 8682) | 1.56 |
| balanced | 365 | 17 | 71% (12) | 0.4% (37 of 8682) | 1.25 |
| wide | 540 | 15 | 80% (12) | 0.6% (52 of 8682) | 1.23 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 17 scoreable signals (need 30)
- PASS **hit rate**: 71%, 95% interval 47% to 87% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.25 (95% interval 0.75 to 2.08) over a baseline of 56%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.87 (95% interval 0.95 to 3.66) over a baseline of 36%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 130.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-01-27: before 67% (8 of 12), after 80% (4 of 5); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 17. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (8.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-01-27: before 67% (8 of 12), after 80% (4 of 5); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 16 organisations in the signals, 16 found as buyers in the corpus (5 exact name, 0 by name inside name, 0 by key words, 11 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-11-25: Dirección Económico-Financiera de ENAIRE, CPM 1/2022_ENERGIA | Recabar información referente a diversos aspectos relativos al suministro de energía eléctrica para ENAIRE (PLACSP-CPM-11935861). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=04Lg%2FOxsxkkuf4aBO%2BvQlQ%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) in the same CPV group (first three digits) within 365 days. Window closes 2023-11-25.  
  **Happened** 2023-03-24, 119 days later: Dirección Económico-Financiera de ENAIRE, Adquisición de material de electricidad para los Servicios Centrales de ENAIRE. [placsp:12424044](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=cuVU0%2BYhrJABPRBxZ4nJ%2Fg%3D%3D)
- **Saw** 2022-11-30: Junta de Gobierno del Ayuntamiento de San Martín de la Vega, CONSULTA LICITACIÓN GAS NATURAL | Con motivo de la declaración como desierto del procedimiento abierto de contratación, la finalidad de la presente consulta es obtener de los operadores económicos interesados la respuesta escrita de manera que la información recabada oriente al órgano de contratació (PLACSP-CPM-11935858). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=E4MfnDpxPrkuf4aBO%2BvQlQ%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) in the same CPV group (first three digits) within 365 days. Window closes 2023-11-30.  
  **Happened** 2023-01-27, 58 days later: Junta de Gobierno del Ayuntamiento de San Martín de la Vega, Suministro de gas natural para todos los puntos de suministros del Ayuntamiento de San Martín de la Vega.. [placsp:12009027](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=mqlISbMMGLumq21uxhbaVQ%3D%3D)
- **Saw** 2024-10-15: Presidencia de la Diputación Provincial de Valencia, CPM_Expte 2640/24/CSI | Acuerdo marco suministro de energía eléctrica para los organismos adheridos a la central de compras y, a la Diputación de Valencia, en su caso (PLACSP-CPM-15862140). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=sKNTu95IqoCkU02jNGj1Fw%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) in the same CPV group (first three digits) within 365 days. Window closes 2025-10-15.  
  **Happened** 2025-05-04, 201 days later: Presidencia de la Diputación Provincial de Valencia, Suministro de energía eléctrica con garantía de origen 100 por 100 renovable. [placsp:16830891](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=94OWtyfS4dYS7pcxhTeWOg%3D%3D)
- **Saw** 2025-04-07: Dirección General Económico-Financiera de la Entidad Pública Empresarial RENFE-Operadora, 2025-CONS-001 | Preparación de la licitación del suministro de energía eléctrica para usos distintos de tracción y venta de excedentes con garantías de origen (PLACSP-CPM-17079258). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=TtbErn1OEaZVkTabT%2FRM8A%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) in the same CPV group (first three digits) within 365 days. Window closes 2026-04-07.  
  **Happened** 2025-05-28, 51 days later: Dirección General Económico-Financiera de la Entidad Pública Empresarial RENFE-Operadora, Acuerdo marco para el suministro de energía eléctrica para usos distintos de tracción y venta de excedentes y garantías de origen. [placsp:17363075](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=dggjnmp6GzvzAq95uGTrDQ%3D%3D)
- **Saw** 2025-10-06: Consejería delegada de ACOSOL, S.A.U., ACOSOL-CPM-2025/03 | ACOSOL, S.A., de conformidad con lo previsto en el artículo 115 de la LCSP y con la finalidad de obtener información de los operadores económicos del sector eléctrico y otros organismos públicos y sociales, de cara a la preparación de los Pliegos de la nueva Licitación del Sumin (PLACSP-CPM-18111447). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=6xYaCNKVNPRQFSeKCRun4Q%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) in the same CPV group (first three digits) within 365 days. Window closes 2026-10-06.  
  **Happened** 2026-03-19, 164 days later: Consejería delegada de ACOSOL, S.A.U., suministro de energía eléctrica para un total de 306 cups titularidad de Acosol SA para el periodo 2026-2030. [placsp:19273584](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=wZuf4rOHucBeKgd8LfVV9g%3D%3D)

Signals with no tender (false alarms): 2023-06-27 Gerencia del Hospital Intermutual de Levante (PLACSP-CPM-12988426); 2023-09-29 Diputación Provincial de Cádiz (PLACSP-CPM-13438735); 2024-07-15 Alcaldía del Ayuntamiento de Consuegra (PLACSP-CPM-15322907).
Tenders with no signal (misses): [ted:827384-2026](https://ted.europa.eu/en/notice/-/detail/827384-2026) 2026-11-27; [ted:827780-2026](https://ted.europa.eu/en/notice/-/detail/827780-2026) 2026-11-27; [placsp:21009268](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=Wbmu5LxRQBWkU02jNGj1Fw%3D%3D) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-04-01 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-mkt-es-placsp-tenders.jsonl (678593 tenders). Thresholds: lab/bench.py, top of file.

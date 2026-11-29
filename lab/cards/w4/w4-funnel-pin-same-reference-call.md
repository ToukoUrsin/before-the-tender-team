# PROVEN: TED prior notice, then a call under the same buyer reference number

**Idea.** A buyer publishes a prior notice on TED; the call that follows from the same buyer carries the same buyer reference number (TED field BT-22) as that notice.
**Rule.** If a buyer publishes a prior information notice on TED, expect a call on TED from the same buyer, in another procedure, that carries the same buyer reference number (TED field BT-22) as that notice within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** TED (Official Journal S), all notices

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 46724 in the file, 27924 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 19%: 5206 of 27924 (95% interval 18% to 19%) |
| Baseline 1: same organisations, random days away from the signal's own window | 89% (organisation level; after the signal: 96%; n=25682) |
| Baseline 2: matched organisations without the signal | 84% (9286 control organisations) |
| Same organisations, same length of time just before the signal | 94% |
| Lift over random days | 1.08 (95% interval 1.07 to 1.09) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.14 (95% interval 1.13 to 1.15) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 7683 codes ever seen in a notice |
| Lead time (signal to tender) | median 60.0 days; middle half 37.0 to 104.0; 84% at least 30 days ahead (n=5206) |
| Real tenders in scope | 360613; caught 9070 (2.5%); missed 351543 |
| Of those in Viran's dataset | 5063 in scope, 180 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 38824 | 16% (6080) | 2.3% (8298 of 360613) | 1.11 |
| balanced | 365 | 27924 | 19% (5206) | 2.5% (9070 of 360613) | 1.08 |
| wide | 540 | 19348 | 18% (3503) | 2.5% (9174 of 360613) | 1.06 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 27924 scoreable signals (need 30)
- PASS **hit rate**: 19%, 95% interval 18% to 19% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 7683 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.08 (95% interval 1.07 to 1.09) over a baseline of 89%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 60.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-06-11: before 18% (3497 of 19569), after 20% (1709 of 8355)

## Leakage
- Signals with any linked tender: 7683. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 226 (4.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 46724.
- Codes seen in any notice: 7683; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-06-11: before 18% (3497 of 19569), after 20% (1709 of 8355). Holds.

## Organisations
- 9427 organisations in the signals, 9427 found as buyers in the corpus (2488 exact name, 0 by name inside name, 0 by key words, 6939 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-03-24: Dirección de Gestión Económica de la Jefatura de Apoyo Logístico de la Armada, Suministro de Kits de auriculares y pulsador para unidades de Infantería de Marina de la Armada (186763-2025). [source](https://ted.europa.eu/en/notice/-/detail/186763-2025)  
  **Predicted** If a buyer publishes a prior information notice on TED, expect a call on TED from the same buyer, in another procedure, that carries the same buyer reference number (TED field BT-22) as that notice within 365 days. Window closes 2026-03-24.  
  **Happened** 2025-04-11, 18 days later: Dirección de Gestión Económica de la Jefatura de Apoyo Logístico de la Armada, Suministro de Kits de auriculares y pulsador para unidades de Infantería de Marina de la Armada. [ted:235742-2025](https://ted.europa.eu/en/notice/-/detail/235742-2025)
- **Saw** 2025-04-02: Subdirección General de Gestión Económica y Patrimonial, Contratación de los servicios de apoyo técnico para el soporte y mantenimiento de sistemas de información en producción de la Subdirección General de Sistema de (211029-2025). [source](https://ted.europa.eu/en/notice/-/detail/211029-2025)  
  **Predicted** If a buyer publishes a prior information notice on TED, expect a call on TED from the same buyer, in another procedure, that carries the same buyer reference number (TED field BT-22) as that notice within 365 days. Window closes 2026-04-02.  
  **Happened** 2025-07-15, 104 days later: Subdirección General de Gestión Económica y Patrimonial, Contratación de los servicios de apoyo técnico para el soporte y mantenimiento de sistemas de información en producción de la Subdirección General de Sistema de Información y Comunicaciones para la Seguridad.. [ted:460903-2025](https://ted.europa.eu/en/notice/-/detail/460903-2025)
- **Saw** 2025-06-30: Gerencia del Área Sanitaria IV del Servicio de Salud del Principado de Asturias, Suministro, en régimen de arrendamiento sin opción a compra, y mantenimiento de dos microscopios quirúrgicos para el Servicio de Neurocirugía del Área Sanitaria (419803-2025). [source](https://ted.europa.eu/en/notice/-/detail/419803-2025)  
  **Predicted** If a buyer publishes a prior information notice on TED, expect a call on TED from the same buyer, in another procedure, that carries the same buyer reference number (TED field BT-22) as that notice within 365 days. Window closes 2026-06-30.  
  **Happened** 2025-08-06, 37 days later: Gerencia del Área Sanitaria IV del Servicio de Salud del Principado de Asturias, Suministro, en régimen de arrendamiento sin opción a compra, y mantenimiento de dos microscopios quirúrgicos para el Servicio de Neurocirugía del Área Sanitaria IV. [ted:514934-2025](https://ted.europa.eu/en/notice/-/detail/514934-2025)
- **Saw** 2025-09-09: Comité Ejecutivo de la Mancomunidad de los Canales del Taibilla, Servicio de mantenimiento preventivo y correctivo de las instalaciones fotovoltaicas de la Mancomunidad de los Canales del Taibilla 2026-2028 (Varios). (588487-2025). [source](https://ted.europa.eu/en/notice/-/detail/588487-2025)  
  **Predicted** If a buyer publishes a prior information notice on TED, expect a call on TED from the same buyer, in another procedure, that carries the same buyer reference number (TED field BT-22) as that notice within 365 days. Window closes 2026-09-09.  
  **Happened** 2026-02-25, 169 days later: Comité Ejecutivo de la Mancomunidad de los Canales del Taibilla, Servicio de mantenimiento preventivo y correctivo de las instalaciones fotovoltaicas de la Mancomunidad de los Canales del Taibilla 2026-2028 (Varios).. [ted:132138-2026](https://ted.europa.eu/en/notice/-/detail/132138-2026)
- **Saw** 2025-09-12: Uppsala kommun, Extern remiss Lönesystem (597041-2025). [source](https://ted.europa.eu/en/notice/-/detail/597041-2025)  
  **Predicted** If a buyer publishes a prior information notice on TED, expect a call on TED from the same buyer, in another procedure, that carries the same buyer reference number (TED field BT-22) as that notice within 365 days. Window closes 2026-09-12.  
  **Happened** 2025-11-11, 60 days later: Uppsala kommun, Lönesystem. [ted:746912-2025](https://ted.europa.eu/en/notice/-/detail/746912-2025)

Signals with no tender (false alarms): 2024-07-01 SIA "Rīgas ūdens" (388999-2024); 2024-12-10 SYKEHUSINNKJØP HF (752728-2024); 2024-10-07 Krapinsko-zagorska županija (600924-2024).
Tenders with no signal (misses): [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27; [ted:824558-2026](https://ted.europa.eu/en/notice/-/detail/824558-2026) 2026-11-27; [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4-funnel-ted-same-reference.jsonl (12535 tenders). Thresholds: lab/bench.py, top of file.

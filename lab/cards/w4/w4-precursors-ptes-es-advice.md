# PARTIAL: Spain: minor contract for tender documents or a feasibility study, then the tender (PLACSP)

**Idea.** A buyer that hires help to write the tender documents will publish that tender next.
**Rule.** If a Spanish public buyer publishes on PLACSP a minor contract for tender documents (pliegos), procurement help or a feasibility study naming a project, expect that buyer's tender call naming the same project on PLACSP within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** PLACSP open data, feed 1143 (minor contracts of buyer profiles hosted on PLACSP), monthly archives

**Verdict: PARTIAL.** fails: hit rate (8.1%, 95% interval 6.4% to 10% (lower end must reach 10%))

| | |
|---|---|
| Signals | 1832 in the file, 780 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 8.1%: 63 of 780 (95% interval 6.4% to 10%) |
| Baseline 1: same organisations, random days away from the signal's own window | 1.0% (organisation level; after the signal: 9.0%; n=310) |
| Baseline 2: matched organisations without the signal | 0.2% (1228 control organisations) |
| Same organisations, same length of time just before the signal | 2.2% |
| Lift over random days | 8.14 (95% interval 2.71 to 24.44) |
| Lift over matched organisations | 33.42 (95% interval 7.92 to 141.01) |
| Lead time (signal to tender) | median 246.0 days; middle half 128.5 to 364.0; 94% at least 30 days ahead (n=63) |
| Real tenders in scope | 143707; caught 197 (0.1%); missed 143510 |
| Of those in Viran's dataset | 42 in scope, 0 caught |

## What to tune: how many distinctive words of the project name must all be in the tender title (0.5 = 2 words, 0.75 = 3, 1.0 = 4)
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 1.0 | 617 | 6.2% (38) | 0.1% (90 of 143707) | 11.67 |
| balanced | 0.75 | 780 | 8.1% (63) | 0.1% (197 of 143707) | 8.14 |
| wide | 0.5 | 954 | 11% (104) | 0.2% (294 of 143707) | 2.90 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 780 scoreable signals (need 30)
- FAIL **hit rate**: 8.1%, 95% interval 6.4% to 10% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 8.14 (95% interval 2.71 to 24.44) over a baseline of 1.0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 33.42 (95% interval 7.92 to 141.01) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 246.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-03-26: before 8.6% (47 of 548), after 6.9% (16 of 232)

## Leakage
- Signals with any linked tender: 159. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (1.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-03-26: before 8.6% (47 of 548), after 6.9% (16 of 232). Holds.

## Organisations
- 740 organisations in the signals, 735 found as buyers in the corpus (205 exact name, 0 by name inside name, 0 by key words, 530 by national id); 5 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-05-04: Junta de Gobierno del Ayuntamiento de Santa Eulária des Riu (NIF P0705400J), Dirección facultativa y redacción de pliego técnico para el mantenimiento de un sistema de recirculación de agua marina en Cala Llonga (PLACSP-MENOR-9910887). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=IKBQuea66CaiEJrVRqloyA%3D%3D)  
  **Predicted** If a Spanish public buyer publishes on PLACSP a minor contract for tender documents (pliegos), procurement help or a feasibility study naming a project, expect that buyer's tender call naming the same project on PLACSP within 730 days. Window closes 2024-05-03.  
  **Happened** 2023-05-03, 364 days later: Junta de Gobierno del Ayuntamiento de Santa Eulária des Riu (NIF P0705400J), Mantenimiento, instalación, puesta en marcha, supervisión, desmontaje e hibernación del sistema de recirculación de agua marina en Cala Llonga. [placsp:12666554](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=C2onrjG3x2yExvMJXBMHHQ%3D%3D)
- **Saw** 2023-08-02: Presidencia de la Autoridad Portuaria de Santa Cruz de Tenerife (NIF Q3867002B), Asistencia Técnica para la elaboración del Pliego de Prescripciones Particulares del servicio portuario de practicaje en el puerto de S/C de La Palma (PLACSP-MENOR-13178685). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=JX57aa12UsOAAM7L03kM8A%3D%3D)  
  **Predicted** If a Spanish public buyer publishes on PLACSP a minor contract for tender documents (pliegos), procurement help or a feasibility study naming a project, expect that buyer's tender call naming the same project on PLACSP within 730 days. Window closes 2025-08-01.  
  **Happened** 2024-04-04, 246 days later: Autoridad Portuaria de Santa Cruz de Tenerife, Concurso de selección de oferta para tramitar licencia del Servicio Portuario de Practicaje en el Puerto de Santa Cruz de La Palma.. [ted:196799-2024](https://ted.europa.eu/en/notice/-/detail/196799-2024)
- **Saw** 2024-02-19: Consejo Rector del Organismo Autónomo de Fiestas y Actividades Recreativas del Excmo. Ayuntamiento de Santa Cruz de Tenerife (NIF P8803803I), [publishing body: Presidencia del Organismo Autónomo de Fiestas y Actividades Recreativas del Excmo. Ayuntamiento de Santa Cruz de Tenerife] Contratación de redacción del Pliego de Prescripciones Técnicas Particulares del servicio instalaciones eléctricas de baja tensión necesarias para los actos pr (PLACSP-MENOR-14379886). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=Rj9UjRuTGpTi0Kd8%2Brcp6w%3D%3D)  
  **Predicted** If a Spanish public buyer publishes on PLACSP a minor contract for tender documents (pliegos), procurement help or a feasibility study naming a project, expect that buyer's tender call naming the same project on PLACSP within 730 days. Window closes 2026-02-18.  
  **Happened** 2024-06-26, 128 days later: Consejo Rector del Organismo Autónomo de Fiestas y Actividades Recreativas del Excmo. Ayuntamiento de Santa Cruz de Tenerife (NIF P8803803I), Contratación del servicio de instalaciones eléctricas de baja tensión para los actos programados por el OAFAR. [placsp:15197038](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=chL69m1xL4NLAIVZdUs8KA%3D%3D)
- **Saw** 2024-04-16: Gerencia de Turismo y Planificación Costa del Sol S.L.U. (NIF B93308153), Asesoramiento para la redacción del pliego técnico para la contratación del servicio de producción de material audiovisual y fotográfico de la provincia de Málaga. (PLACSP-MENOR-14739193). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=bW7jsf10OXPgL1BHd3qjQA%3D%3D)  
  **Predicted** If a Spanish public buyer publishes on PLACSP a minor contract for tender documents (pliegos), procurement help or a feasibility study naming a project, expect that buyer's tender call naming the same project on PLACSP within 730 days. Window closes 2026-04-16.  
  **Happened** 2024-07-10, 85 days later: Gerencia de Turismo y Planificación Costa del Sol S.L.U. (NIF B93308153), Contratación de servicios para la producción y edición de material audiovisual y fotográfico de la provincia de Málaga para la empresa pública Turismo y Planificación Costa del Sol, S.L.U.. [placsp:15294912](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=vCPgPcIcofLjHF5qKI4aaw%3D%3D)
- **Saw** 2024-11-13: Junta de Gobierno Local del Ayuntamiento de Alicante (NIF P0301400H), contratación de un servicio para la redacción del estudio de viabilidad con anteproyecto para las obras de construcción de nuevas instalaciones para los servicios públicos de retirada, inmovilización y depósito de vehícu (PLACSP-MENOR-16055881). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=OnLLhCepPEfs%2BnLj3vAg5A%3D%3D)  
  **Predicted** If a Spanish public buyer publishes on PLACSP a minor contract for tender documents (pliegos), procurement help or a feasibility study naming a project, expect that buyer's tender call naming the same project on PLACSP within 730 days. Window closes 2026-11-13.  
  **Happened** 2026-04-10, 513 days later: Junta de Gobierno Local del Ayuntamiento de Alicante (NIF P0301400H), Nuevas instalaciones para los servicios públicos de estacionamiento regulado en superficie y de Retirada, inmovilización y depósito de vehículos (ORA - GRÚA). [placsp:19429571](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=pnA3%2FbXX31A%2FbjW6njtWLw%3D%3D)

Signals with no tender (false alarms): 2022-04-01 Presidencia de la Diputación Provincial de Pontevedra (NIF P3600000H) (PLACSP-MENOR-9650560); 2023-03-23 Alcaldía del Ayuntamiento de Manilva (NIF P2906800D) (PLACSP-MENOR-12418886); 2024-02-26 Alcaldía del Ayuntamiento de A Lama (NIF P3602500E) (PLACSP-MENOR-14433189).
Tenders with no signal (misses): [ted:824626-2026](https://ted.europa.eu/en/notice/-/detail/824626-2026) 2026-11-27; [ted:824787-2026](https://ted.europa.eu/en/notice/-/detail/824787-2026) 2026-11-27; [ted:824814-2026](https://ted.europa.eu/en/notice/-/detail/824814-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-04-01 to 2026-11-27; plus lab/corpus_extra/w4-precursors-ptes-placsp-calls.jsonl (467766 tenders). Thresholds: lab/bench.py, top of file.

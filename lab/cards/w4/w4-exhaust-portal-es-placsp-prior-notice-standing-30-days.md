# PROVEN: Spain: prior information notice on the national platform, not sent to the EU journal, still without a call after 30 days

**Idea.** Most Spanish national-only prior notices are followed by the call within days. The ones still standing alone after 30 days are the ones that give real warning.
**Rule.** If a Spanish buyer's prior information notice on its PLACSP buyer profile (not sent to the EU journal) is 30 days old and its folder still has no contract notice, expect its contract notice whose title contains the two rarest words of the prior notice's title within 365 days from that day.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** PLACSP open data, feed 643 (licitaciones de perfiles del contratante), notices of type DOC_PIN

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 2169 in the file, 1459 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 27%: 387 of 1459 (95% interval 24% to 29%) |
| Baseline 1: same organisations, random days away from the signal's own window | 10% (organisation level; after the signal: 27%; n=1459) |
| Baseline 2: matched organisations without the signal | 0.7% (1178 control organisations) |
| Same organisations, same length of time just before the signal | 14% |
| Lift over random days | 2.55 (95% interval 2.15 to 3.04) |
| Lift over matched organisations | 34.29 (95% interval 19.07 to 61.68) |
| Lead time (signal to tender) | median 56.0 days; middle half 23.5 to 147.5; 68% at least 30 days ahead (n=387) |
| Real tenders in scope | 76483; caught 869 (1.1%); missed 75614 |
| Of those in Viran's dataset | 48 in scope, 4 caught |

## What to tune: how long we wait for the contract notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1956 | 18% (355) | 0.8% (613 of 76483) | 3.17 |
| balanced | 365 | 1459 | 27% (387) | 1.1% (869 of 76483) | 2.55 |
| wide | 540 | 1174 | 29% (342) | 1.3% (1025 of 76483) | 2.07 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1459 scoreable signals (need 30)
- PASS **hit rate**: 27%, 95% interval 24% to 29% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.55 (95% interval 2.15 to 3.04) over a baseline of 10%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 34.29 (95% interval 19.07 to 61.68) over a baseline of 0.7%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 56.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-03-13: before 25% (251 of 1023), after 31% (136 of 436)

## Leakage
- Signals with any linked tender: 531. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 23 (5.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-03-13: before 25% (251 of 1023), after 31% (136 of 436). Holds.

## Organisations
- 679 organisations in the signals, 666 found as buyers in the corpus (653 exact name, 7 by name inside name, 6 by key words, 0 by national id); 13 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-06-15: Alcaldía del Ayuntamiento de Gelsa, Obras de renovación de cobertura del edificio La Diezma de Gelsa. (ESPIN-12752097-D30). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=reSJ4EYKyq2zz8fXU2i3eQ%3D%3D)  
  **Predicted** If a Spanish buyer's prior information notice on its PLACSP buyer profile (not sent to the EU journal) is 30 days old and its folder still has no contract notice, expect its contract notice whose title contains the two rarest words of the prior notice's title within 365 days from that day. Window closes 2024-06-14.  
  **Happened** 2023-11-08, 146 days later: Alcaldía del Ayuntamiento de Gelsa, Obras de renovación de la cobertura del edificio La Diezma de Gelsa (Zaragoza).. [placsp:13689620](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=NUzS2GPksIs7u6%2B%2FR7DUoA%3D%3D)
- **Saw** 2023-08-13: Gerencia del Área Sanitaria IV del Servicio de Salud del Principado de Asturias, Suministro de reactivos, material y equipamiento para pruebas de Inmunofluorescencia Indirecta IFI (ESPIN-13087037-D30). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=bvk5UBJ1igZ70UvEyYJSGw%3D%3D)  
  **Predicted** If a Spanish buyer's prior information notice on its PLACSP buyer profile (not sent to the EU journal) is 30 days old and its folder still has no contract notice, expect its contract notice whose title contains the two rarest words of the prior notice's title within 365 days from that day. Window closes 2024-08-12.  
  **Happened** 2023-09-05, 23 days later: Gerencia del Área Sanitaria IV del Servicio de Salud del Principado de Asturias, Suministro de reactivos, material y equipamiento para pruebas de Inmunofluorescencia Indirecta IFI. [ted:535330-2023](https://ted.europa.eu/en/notice/-/detail/535330-2023)
- **Saw** 2023-12-14: Asamblea General de la Mancomunidad de Islantilla, Servicio para el mantenimiento y mejora de la Jardinería de los Viales y Zonas ajardinadas y arbolado de la Zona Alta y Zona Baja de la Urbanización General de Islantilla, Incluyendo Parque de la Carr (ESPIN-13711778-D30). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=khGw%2Bi8hizd4zIRvjBVCSw%3D%3D)  
  **Predicted** If a Spanish buyer's prior information notice on its PLACSP buyer profile (not sent to the EU journal) is 30 days old and its folder still has no contract notice, expect its contract notice whose title contains the two rarest words of the prior notice's title within 365 days from that day. Window closes 2024-12-13.  
  **Happened** 2024-08-27, 257 days later: Asamblea General de la Mancomunidad de Islantilla, Servicio para el mantenimiento y mejora de la Jardinería de los Viales y Zonas ajardinadas y arbolado de la Zona Alta y Zona Baja de la Urbanización General de Islantilla, Incluyendo Parque de la Carretera, Rotondas de la Carretera, Parque de los Cabrezos y Parque Camaleón.. [ted:512263-2024](https://ted.europa.eu/en/notice/-/detail/512263-2024)
- **Saw** 2024-05-10: Consejería de Economía, Hacienda y Empresa de la Región de Murcia, Póliza Marco Seguro de Vehículos Oficiales de la CARM. Ejercicios 2024-2025 (ESPIN-14699561-D30). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=KHEmfsL7L0l70UvEyYJSGw%3D%3D)  
  **Predicted** If a Spanish buyer's prior information notice on its PLACSP buyer profile (not sent to the EU journal) is 30 days old and its folder still has no contract notice, expect its contract notice whose title contains the two rarest words of the prior notice's title within 365 days from that day. Window closes 2025-05-10.  
  **Happened** 2024-07-05, 56 days later: Consejería de Economía, Hacienda y Empresa de la Región de Murcia, Contratación Centralizada de una póliza marco de seguros de carácter colectivo para la cobertura de riesgos de todos los vehículos oficiales de la CARM.. [ted:402951-2024](https://ted.europa.eu/en/notice/-/detail/402951-2024)
- **Saw** 2025-04-13: Intendencia de Madrid, Concesion de servicios de restauracion y hosteleria en Rla Navio, Camaras y explotacion maquinas de vending Armada (ESPIN-16912764-D30). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=GqaSv35AVaV%2FP7lJ7Fu0SA%3D%3D)  
  **Predicted** If a Spanish buyer's prior information notice on its PLACSP buyer profile (not sent to the EU journal) is 30 days old and its folder still has no contract notice, expect its contract notice whose title contains the two rarest words of the prior notice's title within 365 days from that day. Window closes 2026-04-13.  
  **Happened** 2025-04-23, 10 days later: Intendencia de Madrid, Concesion de servicios de restauracion y hosteleria en Rla Navio, Camaras y explotacion maquinas de vending Armada. [ted:260587-2025](https://ted.europa.eu/en/notice/-/detail/260587-2025)

Signals with no tender (false alarms): 2023-02-03 Junta de Gobierno del Ayuntamiento de A Coruña (ESPIN-11880368-D30); 2024-04-19 Consejo de Administración de la Sociedad de Promoción y Desarrollo Económico de la Isla de La Palma, S.A.U. SODEPAL (ESPIN-14588491-D30); 2025-01-25 Gerencia de MAZ Mútua de Accidentes de Trabajo y Enfermedades Profesionales de la Seguridad Social nº 11 (ESPIN-16395804-D30).
Tenders with no signal (misses): [ted:824622-2026](https://ted.europa.eu/en/notice/-/detail/824622-2026) 2026-11-27; [ted:824697-2026](https://ted.europa.eu/en/notice/-/detail/824697-2026) 2026-11-27; [ted:824726-2026](https://ted.europa.eu/en/notice/-/detail/824726-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-01 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-portal-es-placsp-all-calls.jsonl (424873 tenders). Thresholds: lab/bench.py, top of file.

# DEAD: Spain: preliminary market consultations on PLACSP, then a call on PLACSP or TED (same CPV group) (it only)

**Idea.** A Spanish contracting body that opens a preliminary market consultation on the national platform is writing a specification; its contract notice in the same CPV group follows. The consultation is not on TED.
**Rule.** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) in the same CPV group (first three digits) within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** PLACSP open data, syndication 1403 "Consultas preliminares de mercado" (ATOM, yearly zip files; reuse allowed with attribution)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.13, interval 0.97 to 1.33, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 178 in the file, 137 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 74%: 101 of 137 (95% interval 66% to 80%) |
| Baseline 1: same organisations, random days away from the signal's own window | 65% (organisation level; after the signal: 74%; n=137) |
| Baseline 2: matched organisations without the signal | 47% (327 control organisations) |
| Same organisations, same length of time just before the signal | 63% |
| Lift over random days | 1.13 (95% interval 0.97 to 1.33) |
| Lift over matched organisations | 1.58 (95% interval 1.29 to 1.94) |
| Lead time (signal to tender) | median 77.0 days; middle half 22.0 to 143.0; 73% at least 30 days ahead (n=101) |
| Real tenders in scope | 65992; caught 705 (1.1%); missed 65287 |
| Of those in Viran's dataset | 26 in scope, 0 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 157 | 60% (94) | 0.6% (390 of 65992) | 1.21 |
| balanced | 365 | 137 | 74% (101) | 1.1% (705 of 65992) | 1.13 |
| wide | 540 | 120 | 80% (96) | 1.4% (917 of 65992) | 1.08 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 137 scoreable signals (need 30)
- PASS **hit rate**: 74%, 95% interval 66% to 80% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.13 (95% interval 0.97 to 1.33) over a baseline of 65%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 1.58 (95% interval 1.29 to 1.94) over a baseline of 47%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 77.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-09-06: before 78% (75 of 96), after 63% (26 of 41)

## Leakage
- Signals with any linked tender: 130. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 3 (3.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-09-06: before 78% (75 of 96), after 63% (26 of 41). Holds.

## Organisations
- 94 organisations in the signals, 94 found as buyers in the corpus (18 exact name, 0 by name inside name, 0 by key words, 76 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-06-22: Rectorado de la Universidad de Valladolid, 2022/Moodle | En relación con la creación de un conjunto de herramientas para ampliar y mejorar las funciones del Campus Virtual de Moodle, se desea recabar información de las empresas expertas sobre la claridad de las especificaciones, la viabilidad de los diversos lotes diseñados y su coste de pro (PLACSP-CPM-11932849). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=UbeOE8Rb%2FyF7h85%2Fpmmsfw%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) in the same CPV group (first three digits) within 365 days. Window closes 2023-06-22.  
  **Happened** 2022-11-12, 143 days later: Rectorado de la Universidad de Valladolid, Desarrollo de módulos de software para la ampliación de funcionalidades de campus virtuales Moodle.. [placsp:11540206](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=n8AWvmtNCC0BPRBxZ4nJ%2Fg%3D%3D)
- **Saw** 2022-10-26: Junta de Gobierno del Ayuntamiento de Pozuelo de Alarcón, UNI/2022/203 | Contratación de un aplicativo en la gestión de expedientes de violencia de género (AVG) para la Concejalía de Familia y Servicios Sociales del Ayuntamiento de Pozuelo de Alarcón (PLACSP-CPM-11935514). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=ebVAp%2Fd4WXamq21uxhbaVQ%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) in the same CPV group (first three digits) within 365 days. Window closes 2023-10-26.  
  **Happened** 2023-01-11, 77 days later: Junta de Gobierno del Ayuntamiento de Pozuelo de Alarcón, Adquisición e implantación de un sistema integral de gestión de actividades del Ayuntamiento de Pozuelo de Alarcón y sus Organismos Autónomos. [placsp:11906520](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=w7x4cD6XpyQBPRBxZ4nJ%2Fg%3D%3D)
- **Saw** 2022-12-22: Alcaldía del Ayuntamiento de Alhama de Granada, C1566/2022 | La presente consulta está dirigida a los operadores económicos que estén en disposición de formalizar un contrato para el servicio de Delegado/a de Protección de Datos Personal. (PLACSP-CPM-11936088). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=p3pwKCxosBemq21uxhbaVQ%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) in the same CPV group (first three digits) within 365 days. Window closes 2023-12-22.  
  **Happened** 2023-01-13, 22 days later: Alcaldía del Ayuntamiento de Alhama de Granada, El objeto del presente contrato es la prestación de los servicios de un Delegado de Protección de Datos, así como trabajos de mantenimiento de los tratamientos y documentación de Protección de Datos derivada de la actividad que realiza el Ayuntamiento de Alhama de Granada. [placsp:11925680](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=Kto%2BCjKnt917h85%2Fpmmsfw%3D%3D)
- **Saw** 2024-11-25: Dirección del Instituto de Estudios Fiscales, CPM Plataforma Campus virtual | Consulta para la plataforma de formación del Campus virtual del Instituto de Estudios Fiscales (PLACSP-CPM-16146129). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=KWhgeV1XrDU7%2B9FIQYNjeQ%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) in the same CPV group (first three digits) within 365 days. Window closes 2025-11-25.  
  **Happened** 2025-07-01, 218 days later: Dirección del Instituto de Estudios Fiscales, Puesta a disposición, uso y mantenimiento de una nueva plataforma LMS de formación online para el Instituto de Estudios Fiscales. [placsp:17580421](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=HEB%2BT%2B8Yuap6nTs9LZ9RhQ%3D%3D)
- **Saw** 2025-07-11: Dirección General de Infraestructuras Educativas, CPM plataforma orientacion academica | Recopilar la información necesaria para preparar una o varias eventuales contrataciones públicas en el marco del Programa de Compra Pública de Innovación de la Conselleria de Educación, Cultura, Universidades y Empleo, con el apoyo de la Agencia Valenciana de l (PLACSP-CPM-17656109). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=Lmmcif9QcymExvMJXBMHHQ%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) in the same CPV group (first three digits) within 365 days. Window closes 2026-07-11.  
  **Happened** 2025-07-21, 10 days later: Dirección General de Infraestructuras Educativas, Servicio de Mantenimiento y Soporte del Sistema de Información de Banco De Sangre del Departamento de Salud Valencia La Fe. [placsp:17707634](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=KNLHNvLTbAOGCFcHcNGIlQ%3D%3D)

Signals with no tender (false alarms): 2022-07-08 Alcaldía del Ayuntamiento de Lucena (PLACSP-CPM-11932640); 2023-10-16 Alcaldía del Ayuntamiento de Aller (PLACSP-CPM-13525821); 2025-02-19 Presidencia del Patronato de Recaudación Provincial (PLACSP-CPM-16725880).
Tenders with no signal (misses): [ted:824622-2026](https://ted.europa.eu/en/notice/-/detail/824622-2026) 2026-11-27; [ted:824933-2026](https://ted.europa.eu/en/notice/-/detail/824933-2026) 2026-11-27; [ted:824998-2026](https://ted.europa.eu/en/notice/-/detail/824998-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-04-01 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-mkt-es-placsp-tenders.jsonl (678593 tenders). Thresholds: lab/bench.py, top of file.

# PARTIAL: Spain: preliminary market consultations on the national platform (PLACSP), then the tender on TED (medical and lab only)

**Idea.** A Spanish contracting body that opens a preliminary market consultation on the national platform is writing a specification; its contract notice in the same CPV group follows. The consultation is not on TED.
**Rule.** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its contract notice on TED in the same CPV group (first three digits) within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** PLACSP open data, syndication 1403 "Consultas preliminares de mercado" (ATOM, yearly zip files; reuse allowed with attribution)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.17 (95% interval 0.89 to 1.54) over a baseline of 47%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2024-11-05: before 59% (40 of 68), after 47% (14 of 30))

| | |
|---|---|
| Signals | 143 in the file, 98 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 55%: 54 of 98 (95% interval 45% to 65%) |
| Baseline 1: same organisations, random days away from the signal's own window | 47% (organisation level; after the signal: 55%; n=98) |
| Baseline 2: matched organisations without the signal | 14% (228 control organisations) |
| Same organisations, same length of time just before the signal | 51% |
| Lift over random days | 1.17 (95% interval 0.89 to 1.54) |
| Lift over matched organisations | 3.81 (95% interval 2.29 to 6.36) |
| Lead time (signal to tender) | median 115.5 days; middle half 48.2 to 154.0; 89% at least 30 days ahead (n=54) |
| Real tenders in scope | 6094; caught 235 (3.9%); missed 5859 |
| Of those in Viran's dataset | 16 in scope, 0 caught |

## What to tune: how long we wait for the contract notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 126 | 41% (52) | 2.2% (137 of 6094) | 1.13 |
| balanced | 365 | 98 | 55% (54) | 3.9% (235 of 6094) | 1.17 |
| wide | 540 | 86 | 63% (54) | 4.9% (298 of 6094) | 1.25 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 98 scoreable signals (need 30)
- PASS **hit rate**: 55%, 95% interval 45% to 65% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.17 (95% interval 0.89 to 1.54) over a baseline of 47%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.81 (95% interval 2.29 to 6.36) over a baseline of 14%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 115.5 days (need 30)
- FAIL **holds after the cut date**: cut 2024-11-05: before 59% (40 of 68), after 47% (14 of 30)

## Leakage
- Signals with any linked tender: 81. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-11-05: before 59% (40 of 68), after 47% (14 of 30). Does not hold.

## Organisations
- 59 organisations in the signals, 57 found as buyers in the corpus (9 exact name, 0 by name inside name, 3 by key words, 45 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-03-22: Gerencia de Atención Sanitaria del Instituto Nacional de Gestión Sanitaria en Ceuta, GERENCIA DE ATENCION SANITARIA DE CEUTA | Precios de mercado para adquisición de fungibles e implantes para el servicio de otorrinolaringología. (PLACSP-CPM-12405403). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=ow4g7HSf2xMBPRBxZ4nJ%2Fg%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its contract notice on TED in the same CPV group (first three digits) within 365 days. Window closes 2024-03-21.  
  **Happened** 2023-04-19, 28 days later: Gerencia de Atención Sanitaria del Instituto Nacional de Gestión Sanitaria en Ceuta, Suministro de equipos médicos para los Servicios de Pediatría, Anestesia y Reanimación y Unidad de Cuidados Intensivos del Hospital Universitario de Ceuta. [ted:231040-2023](https://ted.europa.eu/en/notice/-/detail/231040-2023)
- **Saw** 2023-06-30: Diputación Provincial de Cádiz, 14-2023 | Prestación del servicio para el desarrollo del plan de transformación digital de la Diputación Provincial de Cádiz. (PLACSP-CPM-13067956). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=9pkgvrvqb7D10HRJw8TEnQ%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its contract notice on TED in the same CPV group (first three digits) within 365 days. Window closes 2024-06-29.  
  **Happened** 2024-02-07, 222 days later: Diputación Provincial de Cádiz, Prestación del servicio de ayuda a domicilio para personas en situación de dependencia de la Diputación de Cádiz con reserva de contrato a las organizaciones del apartado 2º de la disposición adicional cuadragésimo octava de la Ley 9/2017, de 8 de noviembre, de Contratos del Sector Público, para los lotes 1, 2, 3, 4 y 6 y sin reserva para los lotes 5 y 7.. [ted:80345-2024](https://ted.europa.eu/en/notice/-/detail/80345-2024)
- **Saw** 2024-01-10: Gerencia Regional de Salud de Castilla y León, CPM BOLSAS COLECTORAS DE ORINA | Recabar información de los operadores económicos, relativa a realizar una adecuada valoración de los precios del mercado del sector de los productos que se van a adquirir en función de sus características técnicas, y tener en cuenta, si procede, la información recibi (PLACSP-CPM-14111997). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=suW7bKyu%2BVYl5NjlNci%2BtA%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its contract notice on TED in the same CPV group (first three digits) within 365 days. Window closes 2025-01-09.  
  **Happened** 2024-06-12, 154 days later: Gerencia Regional de Salud de Castilla y León, Suministro dispositivos TSOH, arrendamiento y mantenimiento de autoanalizadores. [ted:345792-2024](https://ted.europa.eu/en/notice/-/detail/345792-2024)
- **Saw** 2025-04-24: Gerencia Regional de Salud de Castilla y León, TIRAS REACTIVAS GLUCOSA Y CUERPOS CETONICOS | recabar información de los operadores económicos, relativa a realizar una adecuada valoración económica de los productos que se van a adquirir, y tener en cuenta, si procede, la información recibida para elaborar el Pliego de prescripciones técnicas (PPT (PLACSP-CPM-17176724). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=BNGk4%2BX68UA%2B1TMyIiZmzw%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its contract notice on TED in the same CPV group (first three digits) within 365 days. Window closes 2026-04-24.  
  **Happened** 2025-06-11, 48 days later: Gerencia Regional de Salud de Castilla y León, suministro de prótesis aórticas de implante transcatéter para el Servicio de Cardiología del Hospital Clínico Universitario de Valladolid. [ted:376514-2025](https://ted.europa.eu/en/notice/-/detail/376514-2025)
- **Saw** 2025-10-30: Dirección Gerencia de Unión de Mutuas, Mutua Colaboradora con la Seguridad Social Nº 267, CPM 7/2025 | La finalidad perseguida con la presente consulta preliminar es valerse del asesoramiento de terceros, expertos activos en el mercado, para establecer los precios unitarios apropiados sobre los suministros de material fungible sanitario para Unión de Mutuas y definir una división en lote (PLACSP-CPM-18262885). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=V1N5kybHtclVkTabT%2FRM8A%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its contract notice on TED in the same CPV group (first three digits) within 365 days. Window closes 2026-10-30.  
  **Happened** 2026-02-20, 113 days later: Dirección Gerencia de Unión de Mutuas, Mutua Colaboradora con la Seguridad Social Nº 267, Suministro de material fungible de artroscopia para Unión de Mutuas, MCSS nº 267. [ted:122069-2026](https://ted.europa.eu/en/notice/-/detail/122069-2026)

Signals with no tender (false alarms): 2022-05-16 TGSS-Dirección provincial de Barcelona (PLACSP-CPM-11932563); 2023-02-02 INSS-Servicios Centrales-Subdirección General de Gestion Económico - Presupuestaria y Estudios Económicos (PLACSP-CPM-12041815); 2024-12-11 Presidencia del Patronato de la Fundación Clínica Universitaria de la Universidad Rey Juan Carlos (PLACSP-CPM-16258509).
Tenders with no signal (misses): [ted:824626-2026](https://ted.europa.eu/en/notice/-/detail/824626-2026) 2026-11-27; [ted:824933-2026](https://ted.europa.eu/en/notice/-/detail/824933-2026) 2026-11-27; [ted:825551-2026](https://ted.europa.eu/en/notice/-/detail/825551-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

# PARTIAL: Spain: preliminary market consultations on the national platform (PLACSP), then the tender on TED

**Idea.** A Spanish contracting body that opens a preliminary market consultation on the national platform is writing a specification; its contract notice in the same CPV group follows. The consultation is not on TED.
**Rule.** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its contract notice on TED in the same CPV group (first three digits) within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** PLACSP open data, syndication 1403 "Consultas preliminares de mercado" (ATOM, yearly zip files; reuse allowed with attribution)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.40 (95% interval 1.23 to 1.61) over a baseline of 28%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 1178 in the file, 885 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 39%: 342 of 885 (95% interval 35% to 42%) |
| Baseline 1: same organisations, random days away from the signal's own window | 28% (organisation level; after the signal: 39%; n=885) |
| Baseline 2: matched organisations without the signal | 13% (723 control organisations) |
| Same organisations, same length of time just before the signal | 28% |
| Lift over random days | 1.40 (95% interval 1.23 to 1.61) |
| Lift over matched organisations | 2.88 (95% interval 2.39 to 3.47) |
| Lead time (signal to tender) | median 142.5 days; middle half 73.2 to 225.8; 90% at least 30 days ahead (n=342) |
| Real tenders in scope | 22459; caught 876 (3.9%); missed 21583 |
| Of those in Viran's dataset | 58 in scope, 5 caught |

## What to tune: how long we wait for the contract notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1025 | 25% (252) | 2.2% (500 of 22459) | 1.30 |
| balanced | 365 | 885 | 39% (342) | 3.9% (876 of 22459) | 1.40 |
| wide | 540 | 779 | 46% (360) | 4.8% (1075 of 22459) | 1.39 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 885 scoreable signals (need 30)
- PASS **hit rate**: 39%, 95% interval 35% to 42% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.40 (95% interval 1.23 to 1.61) over a baseline of 28%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.88 (95% interval 2.39 to 3.47) over a baseline of 13%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 142.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-09-26: before 40% (247 of 619), after 36% (95 of 266)

## Leakage
- Signals with any linked tender: 507. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 7 (2.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-09-26: before 40% (247 of 619), after 36% (95 of 266). Holds.

## Organisations
- 396 organisations in the signals, 371 found as buyers in the corpus (76 exact name, 5 by name inside name, 9 by key words, 281 by national id); 25 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-12-12: Comisión Ejecutiva de la Fundación de la Comunitat Valenciana MARQ, 2023/FMARQ/212 | El valor estimado del servicio de transporte, concentración y dispersión, montaje, desmontaje, embalaje, reembalaje y manipulación de cuatrocientas cincuenta y cinco (455) obras de museos en origen que conformarán la exposición temporal internacional “DINASTÍAS. Los primeros reinos  (PLACSP-CPM-13911845). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=GxP8Wfr%2BPsGopEMYCmrbmw%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its contract notice on TED in the same CPV group (first three digits) within 365 days. Window closes 2024-12-11.  
  **Happened** 2024-01-09, 28 days later: Comisión Ejecutiva de la Fundación de la Comunitat Valenciana MARQ, Servicio de embalaje, concentración y dispersión, transporte y manipulación de las obras que integran la exposición “Dinastías. Los primeros reinos de la Prehistoria europea” en el Museo Arqueológico Provincial de Alicante (MARQ).. [ted:14183-2024](https://ted.europa.eu/en/notice/-/detail/14183-2024)
- **Saw** 2024-03-19: Alcaldía del Ayuntamiento de la Línea de la Concepción, CONSULTA 1-2024 | Aportación de ideas/propuestas de empresas del sector de gestión de centros comerciales y mercados, respecto a la posible contratación de concesión de servicio del mercado de la línea de la concepción, de forma que el nuevo mercado (recientemente rehabilitado) pueda ser gestionado  (PLACSP-CPM-14577640). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=TejvIL0za9E36J9Lctlsuw%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its contract notice on TED in the same CPV group (first three digits) within 365 days. Window closes 2025-03-19.  
  **Happened** 2024-05-31, 73 days later: Alcaldía del Ayuntamiento de la Línea de la Concepción, Servicio de organización, celebración, gestión y explotación de espectáculos públicos y actividades recreativas en la plaza de toros “El Arenal” y actividades escénicas profesionales en Palacio de Congresos de La Línea de la Concepción según PPT.. [ted:322761-2024](https://ted.europa.eu/en/notice/-/detail/322761-2024)
- **Saw** 2024-08-21: Junta de Gobierno Local del Ayuntamiento de Colmenar Viejo, 13128/2024 | Suministro equipos TIC (PLACSP-CPM-15536867). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=CUha7oo%2FqD5VkTabT%2FRM8A%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its contract notice on TED in the same CPV group (first three digits) within 365 days. Window closes 2025-08-21.  
  **Happened** 2025-04-03, 225 days later: Junta de Gobierno Local del Ayuntamiento de Colmenar Viejo, Sistema dinámico de adquisición.. [ted:214953-2025](https://ted.europa.eu/en/notice/-/detail/214953-2025)
- **Saw** 2024-12-18: Rectorado de la Universidad de Córdoba, 2024-CPM-03_bis | RELATIVO AL SERVICIO DE JARDINERÍA EN CAMPUS CENTRO Y CAMPUS MENÉNDEZ PIDAL EN LA UNIVERSIDAD DE CÓRDOBA. El propósito de esta consulta es recabar información sobre soluciones existentes en el mercado en tanto a la capacidad de los equipos humanos como otros elementos complementari (PLACSP-CPM-16321067). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=nXXCOoy99i7%2B3JAijKO%2Bkg%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its contract notice on TED in the same CPV group (first three digits) within 365 days. Window closes 2025-12-18.  
  **Happened** 2025-10-09, 295 days later: Rectorado de la Universidad de Córdoba, Servicio de Gestión y  Mantenimiento Sostenible de Jardinería en los Campus Belmez, Campus Centro y Campus Menéndez Pidal. [ted:663630-2025](https://ted.europa.eu/en/notice/-/detail/663630-2025)
- **Saw** 2025-10-01: Dirección Gerencia de Unión de Mutuas, Mutua Colaboradora con la Seguridad Social Nº 267, 6/2025 | Recabar información de los distintos operadores económicos relativa a las características económicas del suministro de mobiliario sanitario para Unión de Mutuas, MCSS nº 267. (PLACSP-CPM-18085782). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=wGY6U69Q1ZcZDGvgaZEVxQ%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its contract notice on TED in the same CPV group (first three digits) within 365 days. Window closes 2026-10-01.  
  **Happened** 2026-02-20, 142 days later: Dirección Gerencia de Unión de Mutuas, Mutua Colaboradora con la Seguridad Social Nº 267, Suministro de material fungible de artroscopia para Unión de Mutuas, MCSS nº 267. [ted:122069-2026](https://ted.europa.eu/en/notice/-/detail/122069-2026)

Signals with no tender (false alarms): 2022-04-08 Consejería de Fomento e Infraestructuras de la Región de Murcia (PLACSP-CPM-11932272); 2023-06-20 Empresa de Transformación Agraria S.A.,S.M.E., M.P., (TRAGSA) (PLACSP-CPM-12951791); 2024-09-11 Junta de Gobierno del Ayuntamiento de Cangas (PLACSP-CPM-15638965).
Tenders with no signal (misses): [ted:824622-2026](https://ted.europa.eu/en/notice/-/detail/824622-2026) 2026-11-27; [ted:824626-2026](https://ted.europa.eu/en/notice/-/detail/824626-2026) 2026-11-27; [ted:824933-2026](https://ted.europa.eu/en/notice/-/detail/824933-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

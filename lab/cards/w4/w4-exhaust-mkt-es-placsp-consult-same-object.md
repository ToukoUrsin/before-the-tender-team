# PROVEN: Spain: preliminary market consultations on PLACSP, then the call for the same object

**Idea.** A Spanish contracting body that opens a preliminary market consultation on the national platform is writing a specification; its contract notice in the same CPV group follows. The consultation is not on TED.
**Rule.** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (PLACSP, a regional platform or TED) whose title contains the two rarest words of the consultation's title within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** PLACSP open data, syndication 1403 "Consultas preliminares de mercado" (ATOM, yearly zip files; reuse allowed with attribution)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 2341 in the file, 1833 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 28%: 504 of 1833 (95% interval 26% to 30%) |
| Baseline 1: same organisations, random days away from the signal's own window | 8.2% (organisation level; after the signal: 28%; n=1833) |
| Baseline 2: matched organisations without the signal | 0.5% (1089 control organisations) |
| Same organisations, same length of time just before the signal | 7.0% |
| Lift over random days | 3.35 (95% interval 2.83 to 3.97) |
| Lift over matched organisations | 48.98 (95% interval 26.52 to 90.46) |
| Lead time (signal to tender) | median 145.5 days; middle half 83.8 to 219.0; 94% at least 30 days ahead (n=504) |
| Real tenders in scope | 193126; caught 1654 (0.9%); missed 191472 |
| Of those in Viran's dataset | 77 in scope, 2 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 2125 | 17% (358) | 0.5% (1010 of 193126) | 2.91 |
| balanced | 365 | 1833 | 28% (504) | 0.9% (1654 of 193126) | 3.35 |
| wide | 540 | 1592 | 31% (492) | 1.1% (2054 of 193126) | 3.36 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1833 scoreable signals (need 30)
- PASS **hit rate**: 28%, 95% interval 26% to 30% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.35 (95% interval 2.83 to 3.97) over a baseline of 8.2%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 48.98 (95% interval 26.52 to 90.46) over a baseline of 0.5%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 145.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-11-11: before 27% (346 of 1283), after 29% (158 of 550)

## Leakage
- Signals with any linked tender: 681. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 8 (1.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-11-11: before 27% (346 of 1283), after 29% (158 of 550). Holds.

## Organisations
- 472 organisations in the signals, 472 found as buyers in the corpus (95 exact name, 0 by name inside name, 0 by key words, 377 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-09-16: Gerencia de MAZ Mútua de Accidentes de Trabajo y Enfermedades Profesionales de la Seguridad Social nº 11, Material consumible fisioterapia rehabilitación | Suministro de material consumible de fisioterapia y rehabilitación para el hospital MAZ Zaragoza de M.C.S.S. nº11 (PLACSP-CPM-11935196). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=zZ79Gcb5bQd7h85%2Fpmmsfw%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (PLACSP, a regional platform or TED) whose title contains the two rarest words of the consultation's title within 365 days. Window closes 2023-09-16.  
  **Happened** 2022-10-26, 40 days later: Gerencia de MAZ Mútua de Accidentes de Trabajo y Enfermedades Profesionales de la Seguridad Social nº 11, Suministro de material consumible de fisioterapia y rehabilitación para el hospital MAZ Zaragoza de M.C.S.S. Nº11. [placsp:11431427](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=jtpnhG4f9257h85%2Fpmmsfw%3D%3D)
- **Saw** 2023-09-26: Rectorado de la Universidad Rey Juan Carlos, 2023102 REPROGRAFÍA | Convocatoria de consultas preliminares del mercado para la contratación del Servicio integral de impresión y digitalización en la Universidad Rey Juan Carlos. (PLACSP-CPM-13413489). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=3g4yTEn8L30zjChw4z%2FXvw%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (PLACSP, a regional platform or TED) whose title contains the two rarest words of the consultation's title within 365 days. Window closes 2024-09-25.  
  **Happened** 2024-05-02, 219 days later: Rectorado de la Universidad Rey Juan Carlos, Servicio Integral de Impresión y Digitalización Certificada para la Universidad Rey Juan Carlos. [ted:260003-2024](https://ted.europa.eu/en/notice/-/detail/260003-2024)
- **Saw** 2024-09-12: Secretaría General de la Agencia Estatal Consejo Superior de Investigaciones Científicas, CSIC CONSULTA 129 | Consulta preliminar de mercado relativa al suministro e instalación de un sistema de medida de propiedades físicas (PPMS) destinado al Instituto de Micro y Nanotecnología IMN-CNM de la Agencia Estatal Consejo Superior de Investigaciones Científicas. Financiado por la Unión Europe (PLACSP-CPM-15645659). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=yQutk2mwL7aFlFRHfEzEaw%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (PLACSP, a regional platform or TED) whose title contains the two rarest words of the consultation's title within 365 days. Window closes 2025-09-12.  
  **Happened** 2025-02-04, 145 days later: Secretaría General de la Agencia Estatal Consejo Superior de Investigaciones Científicas, Suministro e instalación de un sistema de medida de propiedades físicas destinado al Instituto de Micro y Nanotecnología de la Agencia Estatal Consejo Superior de Investigaciones Científicas.. [placsp:16607792](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=z%2FE6e9NKGuwQyBAnWzHfCg%3D%3D)
- **Saw** 2025-01-24: Secretaría General de la Agencia Estatal Consejo Superior de Investigaciones Científicas, CSIC CONSULTA 165 | Consulta preliminar de mercado relativa al suministro e instalación de un secador de punto crítico de CO2, destinado al Instituto de Microelectrónica de Barcelona de la Agencia Estatal Consejo Superior de Investigaciones Científicas. Financiado por la Unión Europea – NextGenerati (PLACSP-CPM-16541760). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=Ei87QIXDHHV9Zh%2FyRJgM8w%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (PLACSP, a regional platform or TED) whose title contains the two rarest words of the consultation's title within 365 days. Window closes 2026-01-24.  
  **Happened** 2025-11-04, 284 days later: Secretaría General de la Agencia Estatal Consejo Superior de Investigaciones Científicas, Suministro e instalación de un secador de punto crítico de dióxido de carbono (CPD) con destino al Instituto de Microelectrónica de Barcelona, financiado por la Unión Europea NextGenerationEU por el Mecanismo de Recuperación y Resiliencia.Código proyecto científico: MICRO24001. [placsp:18309161](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=w%2FBdnMLhO%2BaopEMYCmrbmw%3D%3D)
- **Saw** 2025-06-13: Consejo Ejecutivo de la Sociedad Valenciana de Gestión Integral de Servicios de Emergencia, SDA.2025.01 | Consulta Preliminar de Mercado sobre adquisición mediante Sistema Dinámico de adquisición de Equipos de Protección Individual (PLACSP-CPM-17478029). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=D511JZ8q96kadbH3CysQuQ%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (PLACSP, a regional platform or TED) whose title contains the two rarest words of the consultation's title within 365 days. Window closes 2026-06-13.  
  **Happened** 2025-09-04, 83 days later: Consejo Ejecutivo de la Sociedad Valenciana de Gestión Integral de Servicios de Emergencia, Sistema Dinámico de Adquisición para el suministro de equipamiento para el Servicio de Bomberas y Bomberos Forestales de la Generalitat Valenciana.. [ted:577904-2025](https://ted.europa.eu/en/notice/-/detail/577904-2025)

Signals with no tender (false alarms): 2022-04-08 Consejería de Economía, Hacienda, Fondos Europeos y Transformación Digital de la Región de Murcia (PLACSP-CPM-11932272); 2023-06-28 Consejo Ejecutivo de la Sociedad Valenciana de Gestión Integral de Servicios de Emergencia (PLACSP-CPM-13069677); 2024-09-13 15ª Zona Guardia Civil Galicia (PLACSP-CPM-15652414).
Tenders with no signal (misses): [ted:824622-2026](https://ted.europa.eu/en/notice/-/detail/824622-2026) 2026-11-27; [ted:824626-2026](https://ted.europa.eu/en/notice/-/detail/824626-2026) 2026-11-27; [ted:824843-2026](https://ted.europa.eu/en/notice/-/detail/824843-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-04-01 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-mkt-es-placsp-tenders.jsonl (678593 tenders). Thresholds: lab/bench.py, top of file.

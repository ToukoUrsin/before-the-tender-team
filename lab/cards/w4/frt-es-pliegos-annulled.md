# PROVEN: Spain: review tribunal upholds an appeal against the tender documents

**Idea.** The tribunal annuls the pliegos (in whole or in part): the buyer has to correct them and publish the call again.
**Rule.** If a Spanish review tribunal upholds an appeal against the tender documents (pliegos) or the notice, expect the same buyer to publish a call for the same object 30 to 365 days after the resolution.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Spanish regional procurement review tribunals: TARCJA (Andalusia), TACP (Community of Madrid), TCCSP (Catalonia): published resolutions

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 400 in the file, 272 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 35%: 96 of 272 (95% interval 30% to 41%) |
| Baseline 1: same organisations, random days away from the signal's own window | 11% (organisation level; after the signal: 35%; n=272) |
| Baseline 2: matched organisations without the signal | 0.1% (558 control organisations) |
| Same organisations, same length of time just before the signal | 51% |
| Lift over random days | 3.17 (95% interval 2.19 to 4.60) |
| Lift over matched organisations | 107.22 (95% interval 13.55 to 848.73) |
| Lead time (signal to tender) | median 144.0 days; middle half 83.0 to 195.0; 100% at least 30 days ahead (n=96) |
| Real tenders in scope | 16905; caught 138 (0.8%); missed 16767 |
| Of those in Viran's dataset | 51 in scope, 0 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 310 | 22% (68) | 0.5% (79 of 16905) | 3.56 |
| balanced | 365 | 272 | 35% (96) | 0.8% (138 of 16905) | 3.17 |
| wide | 540 | 243 | 37% (89) | 0.9% (148 of 16905) | 2.19 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 272 scoreable signals (need 30)
- PASS **hit rate**: 35%, 95% interval 30% to 41% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.17 (95% interval 2.19 to 4.60) over a baseline of 11%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 107.22 (95% interval 13.55 to 848.73) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 144.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-09-18: before 32% (61 of 190), after 43% (35 of 82)

## Leakage
- Signals with any linked tender: 114. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-09-18: before 32% (61 of 190), after 43% (35 of 82). Holds.

## Organisations
- 322 organisations in the signals, 274 found as buyers in the corpus (33 exact name, 66 by name inside name, 29 by key words, 146 by national id); 48 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-02-04: Agencia Pública Andaluza de Educación, Gerencia Provincial de Córdoba, appeal against the tender documents upheld (documents annulled in whole or in part): Servicio de transporte escolar en los centros docentes públicos de la provincia de Córdoba dependientes de la Consejería de Educación y Deporte de la Junta de Andalucía (TARCJA 30/2021). [source](https://www.juntadeandalucia.es/sites/default/files/2021-02/Resolucion30.pdf)  
  **Predicted** If a Spanish review tribunal upholds an appeal against the tender documents (pliegos) or the notice, expect the same buyer to publish a call for the same object 30 to 365 days after the resolution. Window closes 2022-02-04.  
  **Happened** 2021-06-28, 144 days later: Agencia Pública Andaluza de Educación, Servicio de acompañantes de transporte escolar en los centros docentes públicos dependientes de la Consejería de Educación y Deporte de la Junta de Andalucía. [ted:323850-2021](https://ted.europa.eu/en/notice/-/detail/323850-2021)
- **Saw** 2023-12-13: AJUNTAMENT DE SANTA COLOMA DE GRAMENET, appeal against the tender documents upheld (documents annulled in whole or in part): servei d’intermediació i gestió d’atenció i cobertura del servei d’allotjament provisional i d’emergència per manca o pèrdua d’habitatge per a persones i/o famílies en situació de vulnerabilitat  (TCCSP 644/2023). [source](https://contractacio.gencat.cat/ca/contacte/tccsp/cercador-resolucions/resolucio/Resolucio-num.-644-2023-de-13-de-desembre)  
  **Predicted** If a Spanish review tribunal upholds an appeal against the tender documents (pliegos) or the notice, expect the same buyer to publish a call for the same object 30 to 365 days after the resolution. Window closes 2024-12-12.  
  **Happened** 2024-09-27, 289 days later: AYUNTAMIENTO DE SANTA COLOMA DE GRAMENET, Servicio de intermediación y gestión de atención y cobertura del servicio de alojamiento provisional y de emergencia por falta o perdida de vivienda para personas y/o familias en situación de vulnerabilidad residencial, con medidas de contratación socialmente responsables.. [ted:583298-2024](https://ted.europa.eu/en/notice/-/detail/583298-2024)
- **Saw** 2024-11-20: Consejería de Salud y Consumo, appeal against the tender documents upheld (documents annulled in whole or in part): Prestación del servicio de atención temprana en la provincia de Almería (TARCJA 542/2024). [source](https://www.juntadeandalucia.es/sites/default/files/2024-12/Resolucion_542_24_Recurso_453_24.pdf)  
  **Predicted** If a Spanish review tribunal upholds an appeal against the tender documents (pliegos) or the notice, expect the same buyer to publish a call for the same object 30 to 365 days after the resolution. Window closes 2025-11-20.  
  **Happened** 2025-06-03, 195 days later: Consejería de Salud y Consumo, Concierto Social para el servicio de Atención Temprana en la provincia de Sevilla. [ted:357377-2025](https://ted.europa.eu/en/notice/-/detail/357377-2025)
- **Saw** 2025-07-11: Universidad de Córdoba, appeal against the tender documents upheld (documents annulled in whole or in part): Servicio de mantenimiento y gestión sostenible de las instalaciones de climatización y refrigeración de la Universidad de Córdoba (TARCJA 420/2025). [source](https://www.juntadeandalucia.es/sites/default/files/2025-07/Resolucion_420_25_Recurso_357_25.pdf)  
  **Predicted** If a Spanish review tribunal upholds an appeal against the tender documents (pliegos) or the notice, expect the same buyer to publish a call for the same object 30 to 365 days after the resolution. Window closes 2026-07-11.  
  **Happened** 2025-10-02, 83 days later: Rectorado de la Universidad de Córdoba, Servicio de mantenimiento y gestión sostenible de las instalaciones de climatización y refrigeración de la Universidad de Córdoba. [ted:646266-2025](https://ted.europa.eu/en/notice/-/detail/646266-2025)
- **Saw** 2025-08-08: Universidad de Jaén, appeal against the tender documents upheld (documents annulled in whole or in part): Contrato mixto para el suministro e insta- lación y mantenimiento durante la vida útil de dos equipos de producción de agua pura en los edificios A0 y D4 del Campus de las Lagunillas de la Univer (TARCJA 487/2025). [source](https://www.juntadeandalucia.es/sites/default/files/2025-09/Resolucion_487_25_Recurso_415_25.pdf)  
  **Predicted** If a Spanish review tribunal upholds an appeal against the tender documents (pliegos) or the notice, expect the same buyer to publish a call for the same object 30 to 365 days after the resolution. Window closes 2026-08-08.  
  **Happened** 2025-09-29, 52 days later: Rectorado de la Universidad de Jaén, Contrato mixto para el Servicio de mantenimiento y conservación de los sistemas de climatización y producción de ACS en las instalaciones de la Universidad Jaén con criterios de sostenibilidad y protección ambiental y para el suministro del equipamiento necesario para la prestación del servicio.. [ted:633861-2025](https://ted.europa.eu/en/notice/-/detail/633861-2025)

Signals with no tender (false alarms): 2021-01-14 TRANSPORTS DE BARCELONA, SA (TCCSP 9/2021); 2022-09-07 AJUNTAMENT DE CALDES D’ESTRAC (TCCSP 189/2022); 2024-05-08 Salut Sant Joan de Reus - Baix Camp (TCCSP 186/2024).
Tenders with no signal (misses): [ted:824608-2026](https://ted.europa.eu/en/notice/-/detail/824608-2026) 2026-11-27; [ted:824697-2026](https://ted.europa.eu/en/notice/-/detail/824697-2026) 2026-11-27; [ted:824843-2026](https://ted.europa.eu/en/notice/-/detail/824843-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

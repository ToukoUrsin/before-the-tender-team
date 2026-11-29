# PARTIAL: Spain: appeal against the tender documents dismissed (control class)

**Idea.** Control at the same stage: the documents were attacked but stand, the running tender goes on.
**Rule.** If a Spanish review tribunal dismisses an appeal against the tender documents, a new call from the same buyer for the same object 30 to 365 days later is not required (control).
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Spanish regional procurement review tribunals: TARCJA (Andalusia), TACP (Community of Madrid), TCCSP (Catalonia): published resolutions

**Verdict: PARTIAL.** fails: hit rate (14%, 95% interval 9.2% to 20% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.07 (95% interval 0.62 to 1.86) over a baseline of 13%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 252 in the file, 161 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 14%: 22 of 161 (95% interval 9.2% to 20%) |
| Baseline 1: same organisations, random days away from the signal's own window | 13% (organisation level; after the signal: 14%; n=161) |
| Baseline 2: matched organisations without the signal | 0.5% (471 control organisations) |
| Same organisations, same length of time just before the signal | 50% |
| Lift over random days | 1.07 (95% interval 0.62 to 1.86) |
| Lift over matched organisations | 17.31 (95% interval 2.99 to 100.05) |
| Lead time (signal to tender) | median 110.0 days; middle half 51.0 to 254.5; 100% at least 30 days ahead (n=22) |
| Real tenders in scope | 11470; caught 39 (0.3%); missed 11431 |
| Of those in Viran's dataset | 61 in scope, 1 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 190 | 7.4% (14) | 0.2% (20 of 11470) | 1.00 |
| balanced | 365 | 161 | 14% (22) | 0.3% (39 of 11470) | 1.07 |
| wide | 540 | 135 | 13% (17) | 0.4% (51 of 11470) | 0.90 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 161 scoreable signals (need 30)
- FAIL **hit rate**: 14%, 95% interval 9.2% to 20% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.07 (95% interval 0.62 to 1.86) over a baseline of 13%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 17.31 (95% interval 2.99 to 100.05) over a baseline of 0.5%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 110.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-11-07: before 11% (12 of 113), after 21% (10 of 48)

## Leakage
- Signals with any linked tender: 33. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-11-07: before 11% (12 of 113), after 21% (10 of 48). Holds.

## Organisations
- 206 organisations in the signals, 172 found as buyers in the corpus (21 exact name, 63 by name inside name, 15 by key words, 73 by national id); 34 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-02-24: Universidad de Córdoba, appeal against the tender documents dismissed: Servicio de mantenimiento y soporte de los cortafuegos (Firewalls) por dos años prorrogables por otros dos (TARCJA 134/2023). [source](https://www.juntadeandalucia.es/sites/default/files/2023-03/Resolucion_134_23_Recurso_100_23.pdf)  
  **Predicted** If a Spanish review tribunal dismisses an appeal against the tender documents, a new call from the same buyer for the same object 30 to 365 days later is not required (control). Window closes 2024-02-24.  
  **Happened** 2023-06-05, 101 days later: Rectorado de la Universidad de Córdoba, Servicio de mantenimiento y soporte de los cortafuegos (Firewalls) por dos años prorrogables por otros dos. [ted:333367-2023](https://ted.europa.eu/en/notice/-/detail/333367-2023)
- **Saw** 2023-03-08: AJUNTAMENT DE BEGUR, appeal against the tender documents dismissed: servei de prevenció, vigilància, salvament i socorrisme de les platges de Begur (TCCSP 177/2023). [source](https://contractacio.gencat.cat/ca/contacte/tccsp/cercador-resolucions/resolucio/Resolucio-num.-177-2023-de-8-de-marc)  
  **Predicted** If a Spanish review tribunal dismisses an appeal against the tender documents, a new call from the same buyer for the same object 30 to 365 days later is not required (control). Window closes 2024-03-07.  
  **Happened** 2023-11-10, 247 days later: AYUNTAMIENTO DE BEGUR, LICITACIÓN PARA LA CONTRATACIÓN DE LOS SERVICIOS DE PREVENCIÓN, VIGILANCIA, SALVAMENTO Y SOCORRISMO DE LAS PLAYAS DE BEGUR (Temporada 2024). [ted:683385-2023](https://ted.europa.eu/en/notice/-/detail/683385-2023)
- **Saw** 2024-11-06: Agencia Pública Andaluza de Educación, appeal against the tender documents dismissed: Servicio de apoyo y asistencia escolar para alumnado con necesidades educativas especiales en los centros docentes públicos de la provincia de Málaga dependientes de la Consejería de Desarrollo Educativo y Formación Profesional de la (TARCJA 488/2024). [source](https://www.juntadeandalucia.es/sites/default/files/2024-11/Resolucion_488_24_Recurso_435_24.pdf)  
  **Predicted** If a Spanish review tribunal dismisses an appeal against the tender documents, a new call from the same buyer for the same object 30 to 365 days later is not required (control). Window closes 2025-11-06.  
  **Happened** 2024-12-16, 40 days later: AGENCIA PÚBLICA ANDALUZA DE EDUCACIÓN, 00391/ISE/2024/JA-CONTRATACIÓN DEL SERVICIO DE APOYO Y ASISTENCIA ESCOLAR PARA ALUMNADO CON NECESIDADES EDUCATIVAS ESPECIALES EN LOS CENTROS DOCENTES PÚBLICOS DE LA PROVINCIA DE JAÉN DEPENDIENTES DE LA CONSEJERÍA DE  DESARROLLO EDUCATIVO Y FORMACIÓN PROFESIONAL DE LA JUNTA DE ANDALUCÍA.. [ted:767160-2024](https://ted.europa.eu/en/notice/-/detail/767160-2024)
- **Saw** 2025-07-09: Gerencia provincial de Almería de la Agencia Pública Andaluza de Educación, appeal against the tender documents dismissed: Servicio transporte escolar con vehículos de más de 9 plazas en los centros docentes públicos de la provincia de Almería dependientes de la Consejería de Desarrollo Educativo y Formación Profesional de la Junta de Andalucía con orige (TARCJA 403/2025). [source](https://www.juntadeandalucia.es/sites/default/files/2025-07/Resolucion_403_25_Recurso_344_25.pdf)  
  **Predicted** If a Spanish review tribunal dismisses an appeal against the tender documents, a new call from the same buyer for the same object 30 to 365 days later is not required (control). Window closes 2026-07-09.  
  **Happened** 2026-04-08, 273 days later: AGENCIA PUBLICA ANDALUZA DE EDUCACION, CONTRATACIÓN DEL SERVICIO TRANSPORTE ESCOLAR EN LOS CENTROS DOCENTES PÚBLICOS DE LA PROVINCIA DE ALMERIA DEPENDIENTES DE LA CONSEJERÍA DE DESARROLLO EDUCATIVO Y FORMACIÓN PROFESIONAL DE LA JUNTA DE ANDALUCÍA CON ORIGEN DE FINANCIACIÓN EN FONDOS EUROPEOS. [ted:237593-2026](https://ted.europa.eu/en/notice/-/detail/237593-2026)
- **Saw** 2025-09-25: Consejería de Familia, Juventud y Asuntos Sociales con número de expediente º022/2026 (A/SER022964/2025), appeal against the tender documents dismissed: gestión del centro de emergencia para mujeres víctimas de violencia de género, sus hijos menores de edad y personas dependientes de la mujer, en la Comunidad de Madrid: centro de emergencia nº2 (TACP MADRID 394/2025). [source](https://www.comunidad.madrid/tacp/sites/default/files/resolucion_394-2025_expediente_355-2025.pdf)  
  **Predicted** If a Spanish review tribunal dismisses an appeal against the tender documents, a new call from the same buyer for the same object 30 to 365 days later is not required (control). Window closes 2026-09-25.  
  **Happened** 2025-11-14, 50 days later: Consejería de Familia, Juventud y Asuntos Sociales, Gestión del centro de día nº 2 para mujeres víctimas de violencia de género y/o en riesgo de exclusión social de la Comunidad de Madrid.. [ted:757442-2025](https://ted.europa.eu/en/notice/-/detail/757442-2025)

Signals with no tender (false alarms): 2021-01-12 Consejería de Políticas Sociales, Familias, Igualdad y Natalidad de la Comunidad de Madrid (TACP MADRID 010/2021); 2022-12-21 Ayuntamiento de Almería (TARCJA 627/2022); 2024-06-27 Ayuntamiento de Getafe” (TACP MADRID 252/2024).
Tenders with no signal (misses): [ted:824697-2026](https://ted.europa.eu/en/notice/-/detail/824697-2026) 2026-11-27; [ted:824843-2026](https://ted.europa.eu/en/notice/-/detail/824843-2026) 2026-11-27; [ted:825063-2026](https://ted.europa.eu/en/notice/-/detail/825063-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

# PROVEN: Spain: appeal against the tender documents not admitted (control class)

**Idea.** Control: the appeal was not admitted; some of these are cases where the buyer already withdrew or corrected the call itself.
**Rule.** If a Spanish review tribunal does not admit an appeal against the tender documents, a new call from the same buyer for the same object 30 to 365 days later (control).
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Spanish regional procurement review tribunals: TARCJA (Andalusia), TACP (Community of Madrid), TCCSP (Catalonia): published resolutions

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 457 in the file, 305 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 19%: 57 of 305 (95% interval 15% to 23%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.2% (organisation level; after the signal: 19%; n=305) |
| Baseline 2: matched organisations without the signal | 0.3% (573 control organisations) |
| Same organisations, same length of time just before the signal | 40% |
| Lift over random days | 2.94 (95% interval 1.81 to 4.79) |
| Lift over matched organisations | 38.33 (95% interval 7.64 to 192.41) |
| Lead time (signal to tender) | median 152.0 days; middle half 77.0 to 204.0; 100% at least 30 days ahead (n=57) |
| Real tenders in scope | 19753; caught 99 (0.5%); missed 19654 |
| Of those in Viran's dataset | 65 in scope, 1 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 347 | 12% (41) | 0.2% (50 of 19753) | 2.44 |
| balanced | 365 | 305 | 19% (57) | 0.5% (99 of 19753) | 2.94 |
| wide | 540 | 279 | 22% (61) | 0.6% (117 of 19753) | 2.61 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 305 scoreable signals (need 30)
- PASS **hit rate**: 19%, 95% interval 15% to 23% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.94 (95% interval 1.81 to 4.79) over a baseline of 6.2%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 38.33 (95% interval 7.64 to 192.41) over a baseline of 0.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 152.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-05-08: before 21% (44 of 213), after 14% (13 of 92)

## Leakage
- Signals with any linked tender: 75. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-05-08: before 21% (44 of 213), after 14% (13 of 92). Holds.

## Organisations
- 355 organisations in the signals, 294 found as buyers in the corpus (24 exact name, 69 by name inside name, 35 by key words, 166 by national id); 61 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-01-21: Agencia Pública Andaluza de Educación, appeal against the tender documents not admitted: “Servicio de apoyo y asistencia escolar para alumnado con necesidades educativas especiales en los centros docentes públicos de la provincia de Málaga dependientes de la Consejería de Educación y Deporte de la Junta de Andalucía (TARCJA 9/2021). [source](https://www.juntadeandalucia.es/sites/default/files/2021-02/Resolucion9.pdf)  
  **Predicted** If a Spanish review tribunal does not admit an appeal against the tender documents, a new call from the same buyer for the same object 30 to 365 days later (control). Window closes 2022-01-21.  
  **Happened** 2021-10-05, 257 days later: AGENCIA PÚBLICA ANDALUZA DE EDUCACIÓN, SERVICIO DE APOYO Y ASISTENCIA ESCOLAR PARA ALUMNADO CON NECESIDADES EDUCATIVAS ESPECIALES EN CENTROS DOCENTES PÚBLICOS DE PROVINCIA DE MÁLAGA DEPENDIENTES DE  CONSEJERÍA DE EDUCACION 148/ISE/2021/MA. [ted:502980-2021](https://ted.europa.eu/en/notice/-/detail/502980-2021)
- **Saw** 2022-12-13: CONSORCI CORPORACIÓ SANITÀRIA PARC TAULÍ, appeal against the tender documents not admitted: i els plecs que han de regir la licitació del contracte de subministrament d’equipament i material necessari per a la realització de les sessions de diàlisi del Consorci corporació sanitària Parc Taulí (TCCSP 342/2022). [source](https://contractacio.gencat.cat/ca/contacte/tccsp/cercador-resolucions/resolucio/Resolucio-num.-342-2022-de-13-de-desembre)  
  **Predicted** If a Spanish review tribunal does not admit an appeal against the tender documents, a new call from the same buyer for the same object 30 to 365 days later (control). Window closes 2023-12-13.  
  **Happened** 2023-07-05, 204 days later: CONSORCIO CORPORACIÓ SANITÀRIA PARC TAULÍ DE SABADELL, SUMINISTRO DE MATERIAL Y EQUIPAMIENTO NECESARIO PARA LA REALIZACIÓN DE LAS SESIONES DE DIÁLISIS. [ted:405470-2023](https://ted.europa.eu/en/notice/-/detail/405470-2023)
- **Saw** 2024-04-12: Empresa Metropolitana de Abastecimiento y Saneamiento de Aguas de Sevilla, S.A, appeal against the tender documents not admitted: Contratación de los servicios de control de calidad, inspección y diagnóstico, y reconocimiento geotécnico del terreno, de los proyectos, obras y actuaciones de EMASESA (TARCJA 158/2024). [source](https://www.juntadeandalucia.es/sites/default/files/2024-04/Resolucion_158_24_Recurso_139_24.pdf)  
  **Predicted** If a Spanish review tribunal does not admit an appeal against the tender documents, a new call from the same buyer for the same object 30 to 365 days later (control). Window closes 2025-04-12.  
  **Happened** 2024-06-28, 77 days later: Consejería Delegada de la Empresa Metropolitana de Abastecimiento y Saneamiento de Aguas de Sevilla S.A. (EMASESA), Contratación de los servicios de control de calidad, inspección y diagnóstico, y reconocimiento geotécnico del terreno, de los proyectos, obras y actuaciones de EMASESA.. [ted:385789-2024](https://ted.europa.eu/en/notice/-/detail/385789-2024)
- **Saw** 2024-09-18: Consejería de Fomento, Articulación del Territorio y Vivienda, appeal against the tender documents not admitted: contratación de la concesión de servicio público de transporte regular de viajeros de uso general por carretera con un valor anual medio de cada lote del contrato inferior a 200.000 euros (TARCJA 383/2024). [source](https://www.juntadeandalucia.es/sites/default/files/2024-10/Resoluci%C3%B3n_383_24_Recurso_361_24_0.pdf)  
  **Predicted** If a Spanish review tribunal does not admit an appeal against the tender documents, a new call from the same buyer for the same object 30 to 365 days later (control). Window closes 2025-09-18.  
  **Happened** 2025-02-17, 152 days later: Consejeria de Fomento, Articulacion del Territorio y Vivienda, CONTR- 2023-989191 CONTRATO DE CONCESIÓN DE SERVICIO PÚBLICO DE TRANSPORTE REGULAR DE VIAJEROS DE USO GENERAL POR CARRETERA EN LA COMUNIDAD AUTÓNOMA DE ANDALUCÍA: VALOR ANUAL MEDIO ESTIMADO DEL CONTRATO INFERIOR A 200.000 € (10 LOTES). [ted:105261-2025](https://ted.europa.eu/en/notice/-/detail/105261-2025)
- **Saw** 2025-04-16: AJUNTAMENT D’ALFARRÀS, appeal against the tender documents not admitted: contracte de subministrament i instal·lació de 3 punts de recàrrega per a vehicles elèctrics, subministrament de 20 bicicletes elèctriques per a lloguer mitjançant software i subministrament i instal·lació d'un aparcament segur pe (TCCSP 182/2025). [source](https://contractacio.gencat.cat/ca/contacte/tccsp/cercador-resolucions/resolucio/Resolucio-num.-182-2025-de-16-dabril)  
  **Predicted** If a Spanish review tribunal does not admit an appeal against the tender documents, a new call from the same buyer for the same object 30 to 365 days later (control). Window closes 2026-04-16.  
  **Happened** 2025-05-28, 42 days later: Ajuntament d'Alfarràs, SUMINISTRO E INSTALACIÓN DE 3 PUNTOS DE RECARGA PARA VEHÍCULOS ELÉCTRICOS, SUMINISTRO DE 20 BICICLETAS ELÉCTRICAS PARA ALQUILER MEDIANTE SOFTWARE Y SUMINISTRO E INSTALACIÓN DE UN APARCAMIENTO SEGURIO DE ALFARRÀS, DENTRO DEL PLAN DE RECUPERACIÓN, TRANSFORMACIÓN Y RESILIENCIA, FINANCIADO POR LOS FONDO NEXT GENERATION EU”. [ted:343803-2025](https://ted.europa.eu/en/notice/-/detail/343803-2025)

Signals with no tender (false alarms): 2021-01-14 AJUNTAMENT DE SANTA COLOMA DE GRAMANET (TCCSP 14/2021); 2022-09-28 entitat SALUT SANT JOAN DE REUS – BAIX CAMP (TCCSP 235/2022); 2024-04-16 Fundación Pública de Servicios Cueva de Nerja, fundación controlada por la Administración General del Estado (TARCJA 162/2024).
Tenders with no signal (misses): [ted:824639-2026](https://ted.europa.eu/en/notice/-/detail/824639-2026) 2026-11-27; [ted:824697-2026](https://ted.europa.eu/en/notice/-/detail/824697-2026) 2026-11-27; [ted:824843-2026](https://ted.europa.eu/en/notice/-/detail/824843-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

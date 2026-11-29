# PARTIAL: Spain: minor contract for the design check of a named project, then the tender (PLACSP)

**Idea.** A buyer that pays for the check of a finished design is about to tender the works.
**Rule.** If a Spanish public buyer publishes on PLACSP a minor contract to check the design of a named project (supervisión de proyecto), expect that buyer's tender call naming the same project on PLACSP within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** PLACSP open data, feed 1143 (minor contracts of buyer profiles hosted on PLACSP), monthly archives

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 3.00 (95% interval 0.79 to 11.32) over a baseline of 7.7%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 174 in the file, 83 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 22%: 18 of 83 (95% interval 14% to 32%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.7% (organisation level; after the signal: 27%; n=26) |
| Baseline 2: matched organisations without the signal | 0% (386 control organisations) |
| Same organisations, same length of time just before the signal | 19% |
| Lift over random days | 3.00 (95% interval 0.79 to 11.32) |
| Lift over matched organisations | 37.00 (95% interval 2.27 to 604.05) |
| Lead time (signal to tender) | median 273.5 days; middle half 86.2 to 342.0; 83% at least 30 days ahead (n=18) |
| Real tenders in scope | 32014; caught 106 (0.3%); missed 31908 |
| Of those in Viran's dataset | 8 in scope, 0 caught |

## What to tune: how many distinctive words of the project name must all be in the tender title (0.5 = 2 words, 0.75 = 3, 1.0 = 4)
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 1.0 | 71 | 21% (15) | 0.3% (100 of 32014) | 4.33 |
| balanced | 0.75 | 83 | 22% (18) | 0.3% (106 of 32014) | 3.00 |
| wide | 0.5 | 104 | 23% (24) | 0.4% (122 of 32014) | 2.11 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 83 scoreable signals (need 30)
- PASS **hit rate**: 22%, 95% interval 14% to 32% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 3.00 (95% interval 0.79 to 11.32) over a baseline of 7.7%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 37.00 (95% interval 2.27 to 604.05) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 273.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-04-11: before 17% (10 of 58), after 32% (8 of 25)

## Leakage
- Signals with any linked tender: 36. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-04-11: before 17% (10 of 58), after 32% (8 of 25). Holds.

## Organisations
- 92 organisations in the signals, 92 found as buyers in the corpus (35 exact name, 0 by name inside name, 1 by key words, 56 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-10-18: Delegación Provincial de la Consejería de Educación, Cultura y Deportes en Toledo (NIF S1911001D), [publishing body: Dirección General de Transportes y Movilidad de la Junta de Comunidades de Castilla-La Mancha] TR-SP-22-109 Supervisión del proyecto de construcción para la conexión peatonal y ciclista entre Ciudad Real y Miguelturra sobre la A-43 (Ciudad Real). Plan de Recuperación, Transformació (PLACSP-MENOR-11375866). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=yEddbVCxch57h85%2Fpmmsfw%3D%3D)  
  **Predicted** If a Spanish public buyer publishes on PLACSP a minor contract to check the design of a named project (supervisión de proyecto), expect that buyer's tender call naming the same project on PLACSP within 730 days. Window closes 2024-10-17.  
  **Happened** 2023-09-01, 318 days later: Delegación Provincial de la Consejería de Educación, Cultura y Deportes en Toledo (NIF S1911001D), Obras para la ejecución del proyecto de construcción: Conexión peatonal y ciclista entre Ciudad Real y Miguelturra sobre la A-43 (Ciudad Real). Plan de recuperación, transformación y resiliencia-financiado por la Unión Europea- NextGenerationEU. [placsp:13303782](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=1z7CwF4iDsUZDGvgaZEVxQ%3D%3D)
- **Saw** 2023-04-11: Servicio Público de Empleo de Castilla y León (NIF Q4700622F), Supervisión del proyecto básico y de ejecución de la nueva oficina de empleo en C/ Juan de Padilla, 2 (Burgos) (PLACSP-MENOR-12522032). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=gq%2BMb8hzHfeXQV0WE7lYPw%3D%3D)  
  **Predicted** If a Spanish public buyer publishes on PLACSP a minor contract to check the design of a named project (supervisión de proyecto), expect that buyer's tender call naming the same project on PLACSP within 730 days. Window closes 2025-04-10.  
  **Happened** 2023-12-13, 246 days later: Servicio Público de Empleo de Castilla y León (NIF Q4700622F), Obra de la nueva oficina de empleo Burgos II sita en Calle Juan de Padilla, 2.. [placsp:13919073](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=yNwQPvu1t54zjChw4z%2FXvw%3D%3D)
- **Saw** 2024-04-11: Dirección General del Servicio Exterior (NIF S2812001B), Apoyo al ejercicio de las funciones de la oficina de supervisión de proyectos del Ministerio de Asuntos Exteriores, Unión Europea y Cooperación. (PLACSP-MENOR-14710898). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=dcU6rV4bWvoeIBJRHQiPkQ%3D%3D)  
  **Predicted** If a Spanish public buyer publishes on PLACSP a minor contract to check the design of a named project (supervisión de proyecto), expect that buyer's tender call naming the same project on PLACSP within 730 days. Window closes 2026-04-11.  
  **Happened** 2024-05-07, 26 days later: Dirección General del Servicio Exterior (NIF S2812001B), Servicio de apoyo en la gestión de la telefonía fija en los Servicios Centrales del Ministerio de Asuntos Exteriores, Unión Europea y Cooperación.. [placsp:14870317](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=CIKIEgNe%2BO5%2FR5QFTlaM4A%3D%3D)
- **Saw** 2024-05-01: Presidencia del Cabildo Insular de Lanzarote (NIF P3500002E), Supervisión del proyecto: "Mejora de la red de distribución de agua potable. Tramo: Montaña Mina-Mozaga (Fase I). TM de Teguise." (PLACSP-MENOR-14835882). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=K5djz%2FQHYkv5Rey58Yagpg%3D%3D)  
  **Predicted** If a Spanish public buyer publishes on PLACSP a minor contract to check the design of a named project (supervisión de proyecto), expect that buyer's tender call naming the same project on PLACSP within 730 days. Window closes 2026-05-01.  
  **Happened** 2025-05-18, 382 days later: Presidencia del Cabildo Insular de Lanzarote (NIF P3500002E), Proyecto de mejora de la Red de distribución de agua potable, tramo Montaña Mina-Mozaga (1ª Fase), (2 lotes), Cofinanciado por el Fondo de Desarrollo de Canarias (FDCAN). . [placsp:17303130](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=Two06kb9I6%2B9Hd5zqvq9cg%3D%3D)
- **Saw** 2024-10-21: Dirección del Instituto Regional de Investigación y Desarrollo Agroalimentario y Forestal de Castilla-La Mancha (IRIAF) (NIF Q1300422A), Informe supervisión Proyecto Edificio Polivalente Planta Clamber. (PLACSP-MENOR-15897585). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=kKysI%2FAj3PIQyBAnWzHfCg%3D%3D)  
  **Predicted** If a Spanish public buyer publishes on PLACSP a minor contract to check the design of a named project (supervisión de proyecto), expect that buyer's tender call naming the same project on PLACSP within 730 days. Window closes 2026-10-21.  
  **Happened** 2025-01-09, 80 days later: Dirección del Instituto Regional de Investigación y Desarrollo Agroalimentario y Forestal de Castilla-La Mancha (IRIAF) (NIF Q1300422A), Obra edificio polivalente en planta Clamber (Puertollano). [placsp:16436539](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=xFX4F3nX%2FZPLIx6q1oPaMg%3D%3D)

Signals with no tender (false alarms): 2022-04-22 Alcaldía del Ayuntamiento de San Román de los Montes (NIF P4515500I) (PLACSP-MENOR-9831617); 2023-04-13 Instituto Tecnológico de Canarias S.A. (NIF A35313170) (PLACSP-MENOR-12529129); 2024-02-27 Junta de Gobierno del Ayuntamiento de Los Montesinos (NIF P0314100I) (PLACSP-MENOR-14443930).
Tenders with no signal (misses): [ted:824814-2026](https://ted.europa.eu/en/notice/-/detail/824814-2026) 2026-11-27; [ted:826692-2026](https://ted.europa.eu/en/notice/-/detail/826692-2026) 2026-11-27; [ted:826887-2026](https://ted.europa.eu/en/notice/-/detail/826887-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-04-01 to 2026-11-27; plus lab/corpus_extra/w4-precursors-ptes-placsp-calls.jsonl (467766 tenders). Thresholds: lab/bench.py, top of file.

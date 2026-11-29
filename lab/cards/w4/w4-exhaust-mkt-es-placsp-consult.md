# PARTIAL: Spain: preliminary market consultations on PLACSP, then a call on PLACSP or TED (same CPV group)

**Idea.** A Spanish contracting body that opens a preliminary market consultation on the national platform is writing a specification; its contract notice in the same CPV group follows. The consultation is not on TED.
**Rule.** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) in the same CPV group (first three digits) within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** PLACSP open data, syndication 1403 "Consultas preliminares de mercado" (ATOM, yearly zip files; reuse allowed with attribution)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.30 (95% interval 1.21 to 1.39) over a baseline of 56%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 2341 in the file, 907 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 73%: 665 of 907 (95% interval 70% to 76%) |
| Baseline 1: same organisations, random days away from the signal's own window | 56% (organisation level; after the signal: 73%; n=907) |
| Baseline 2: matched organisations without the signal | 39% (1089 control organisations) |
| Same organisations, same length of time just before the signal | 58% |
| Lift over random days | 1.30 (95% interval 1.21 to 1.39) |
| Lift over matched organisations | 1.89 (95% interval 1.73 to 2.07) |
| Lead time (signal to tender) | median 88.0 days; middle half 29.0 to 173.0; 75% at least 30 days ahead (n=665) |
| Real tenders in scope | 193126; caught 6491 (3.4%); missed 186635 |
| Of those in Viran's dataset | 77 in scope, 5 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1057 | 56% (596) | 2.1% (3971 of 193126) | 1.27 |
| balanced | 365 | 907 | 73% (665) | 3.4% (6491 of 193126) | 1.30 |
| wide | 540 | 798 | 79% (633) | 4.1% (7949 of 193126) | 1.26 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 907 scoreable signals (need 30)
- PASS **hit rate**: 73%, 95% interval 70% to 76% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.30 (95% interval 1.21 to 1.39) over a baseline of 56%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 1.89 (95% interval 1.73 to 2.07) over a baseline of 39%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 88.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-09-24: before 75% (478 of 635), after 69% (187 of 272)

## Leakage
- Signals with any linked tender: 893. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 58 (8.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-09-24: before 75% (478 of 635), after 69% (187 of 272). Holds.

## Organisations
- 472 organisations in the signals, 472 found as buyers in the corpus (95 exact name, 0 by name inside name, 0 by key words, 377 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-11-08: Viceconsejería de Derechos Sociales, CPM Vigilancia de la Salud Educación | La consulta preliminar del mercado (CPM) se formula con el objeto de recabar información sobre el coste del servicio de vigilancia de la salud, que se divide en dos apartados: - Actividades de Vigilancia de la Salud Individual: el examen de la salud que compren (PLACSP-CPM-11935639). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=zq7Zn%2Fso22R7h85%2Fpmmsfw%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) in the same CPV group (first three digits) within 365 days. Window closes 2023-11-08.  
  **Happened** 2022-11-16, 8 days later: Servicio de Personas Mayores, Dirección General de Dependencia, Discapacidad y Mayores, Consejería de Servicios Sociales y Gobernanza Pública, Servicio de podología en los Centros de Participación Activa de Personas Mayores de Nájera, Santo Domingo de la Calzada y 'Zona Sur' de Logroño.. [placspagg:11565869](https://www.larioja.org/contratacion-publica/es/licitaciones/consulta-expedientes?homepage=?p_colateral%3D20-7-2.01-0019%2F2023%26p_dia_ini%3D30%26p_mes_ini%3D01%26p_ano_ini%3D2023%26p_dia_fin%3D30%26p_mes_fin%3D01%26p_ano_fin%3D2023%26p_todas%3DN)
- **Saw** 2023-09-14: Autoridad Portuaria de Sevilla, CPM2301 | Convocatoria de Consulta Preliminar del mercado para el proyecto: “Gemelo digital de la ría navegable del Guadalquivir". (PLACSP-CPM-13359071). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=gPx7zA%2FxN6bL1rX3q%2FMAPA%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) in the same CPV group (first three digits) within 365 days. Window closes 2024-09-13.  
  **Happened** 2024-06-03, 263 days later: Autoridad Portuaria de Sevilla, Servicio de consultoría para el diseño de un modelo de Port Community System (PCS). [placsp:15040362](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=csAdK4TRCWM%2Bk2oCbDosIw%3D%3D)
- **Saw** 2023-12-28: Junta de Gobierno del Consell Insular de Formentera, 2023/11257 | Suministro de camión volquete de peso máximo autorizado 3.500 kg (PLACSP-CPM-14034638). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=NeV0Dmdra8lWhbmkna2nXQ%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) in the same CPV group (first three digits) within 365 days. Window closes 2024-12-27.  
  **Happened** 2024-01-26, 29 days later: Junta de Gobierno, Alquiler (renting) de un vehículo para la policía local en términos de sostenibilidad medioambiental. [placspagg:14227948](https://www.contratacion.euskadi.eus/webkpe00-kpeperfi/es/contenidos/anuncio_contratacion/expgegetxo1006419/es_doc/index.html)
- **Saw** 2025-07-09: Presidencia de la Diputación Provincial de Málaga, CPM.-011/2025 | Obtener información para poder definir las prescripciones técnicas e importe de licitación de una futura licitación para el suministro de uniformidad para los trabajadores de la Residencia de Mayores de Archidona y del Centro Virgen de la Esperanza de Málaga. (PLACSP-CPM-17640405). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=WvB0FA5rqLjkY6rls5tG9A%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) in the same CPV group (first three digits) within 365 days. Window closes 2026-07-09.  
  **Happened** 2025-12-29, 173 days later: Presidencia de la Diputación Provincial de Málaga, Suministro de uniformidad para el personal de los centros residenciales de la Excma. Diputación Provincial de Málaga, dividido en 2 lotes.. [placsp:18735865](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=sU3FuAlpD98l5NjlNci%2BtA%3D%3D)
- **Saw** 2025-07-17: Consejería de Economía, Hacienda e Innovación de las Illes Balears, CON 1/2025 | Diseño y maquetación de publicaciones de la Dirección General de Medio Natural y Gestión Forestal (PLACSP-CPM-17690864). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=OA8L%2BFVarTx70UvEyYJSGw%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) in the same CPV group (first three digits) within 365 days. Window closes 2026-07-17.  
  **Happened** 2025-10-13, 88 days later: Consejería de Economía, Hacienda e Innovación de las Illes Balears, Servicios de impresión y empaquetaje de las pruebas escritas de lengua catalana que convoca la Dirección General de Cultura.. [placsp:18155265](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=shKKPVFEk5xJ8Trn0ZPzLw%3D%3D)

Signals with no tender (false alarms): 2022-04-27 Dirección General de Servicios (PLACSP-CPM-11932149); 2023-07-07 Empresa Municipal de Servicios Funerarios y Cementerios de Madrid, S.A. (PLACSP-CPM-13073055); 2024-10-08 Diputación Provincial de Cádiz (PLACSP-CPM-15805783).
Tenders with no signal (misses): [ted:824622-2026](https://ted.europa.eu/en/notice/-/detail/824622-2026) 2026-11-27; [ted:824626-2026](https://ted.europa.eu/en/notice/-/detail/824626-2026) 2026-11-27; [ted:824843-2026](https://ted.europa.eu/en/notice/-/detail/824843-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-04-01 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-mkt-es-placsp-tenders.jsonl (678593 tenders). Thresholds: lab/bench.py, top of file.

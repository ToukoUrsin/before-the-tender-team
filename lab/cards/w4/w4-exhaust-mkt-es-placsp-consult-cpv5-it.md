# PARTIAL: Spain: preliminary market consultations on PLACSP, then a call on PLACSP or TED (same five CPV digits) (it only)

**Idea.** A Spanish contracting body that opens a preliminary market consultation on the national platform is writing a specification; its contract notice in the same CPV group follows. The consultation is not on TED.
**Rule.** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) with the same first five CPV digits within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** PLACSP open data, syndication 1403 "Consultas preliminares de mercado" (ATOM, yearly zip files; reuse allowed with attribution)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.29 (95% interval 1.03 to 1.62) over a baseline of 46%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 178 in the file, 137 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 60%: 82 of 137 (95% interval 51% to 68%) |
| Baseline 1: same organisations, random days away from the signal's own window | 46% (organisation level; after the signal: 60%; n=137) |
| Baseline 2: matched organisations without the signal | 29% (327 control organisations) |
| Same organisations, same length of time just before the signal | 46% |
| Lift over random days | 1.29 (95% interval 1.03 to 1.62) |
| Lift over matched organisations | 2.03 (95% interval 1.51 to 2.71) |
| Lead time (signal to tender) | median 98.5 days; middle half 35.0 to 177.0; 85% at least 30 days ahead (n=82) |
| Real tenders in scope | 65992; caught 381 (0.6%); missed 65611 |
| Of those in Viran's dataset | 26 in scope, 0 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 157 | 45% (70) | 0.3% (197 of 65992) | 1.20 |
| balanced | 365 | 137 | 60% (82) | 0.6% (381 of 65992) | 1.29 |
| wide | 540 | 120 | 68% (82) | 0.8% (501 of 65992) | 1.23 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 137 scoreable signals (need 30)
- PASS **hit rate**: 60%, 95% interval 51% to 68% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.29 (95% interval 1.03 to 1.62) over a baseline of 46%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.03 (95% interval 1.51 to 2.71) over a baseline of 29%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 98.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-09-06: before 65% (62 of 96), after 49% (20 of 41)

## Leakage
- Signals with any linked tender: 108. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (2.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-09-06: before 65% (62 of 96), after 49% (20 of 41). Holds.

## Organisations
- 94 organisations in the signals, 94 found as buyers in the corpus (18 exact name, 0 by name inside name, 0 by key words, 76 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-06-10: Junta de Gobierno del Ayuntamiento de Granada, 125/2022 | Consulta preliminar al mercado para la preparación de la contratación de suministros y servicios necesarios para la implantación, explotación, mantenimiento y evolución de una plataforma integrada de gestión y tramitación electrónica del Ayuntamiento de Granada (PLACSP-CPM-11932777). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=BKUcXL1v9CwBPRBxZ4nJ%2Fg%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) with the same first five CPV digits within 365 days. Window closes 2023-06-10.  
  **Happened** 2022-07-14, 34 days later: Junta de Gobierno del Ayuntamiento de Granada, Contrato de suministro, mediante suscripción de uso de 400 licencias de HCL DOMINO. [placsp:10775962](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=SxDdjPk0d9gSugstABGr5A%3D%3D)
- **Saw** 2023-02-03: Gerencia de Servicios Sanitarios del Área de Salud de Lanzarote, CPM-SUMINISTRO REACTIVOS LABORATORIO Y SIL | Obtener información de precios de mercado, vista la coyuntura económica y social actual, con la tendencia a la inflación de precios continuada principalmente influenciada por el coste de energías, que repercuten en la elaboración, manipulación y transport (PLACSP-CPM-12049217). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=QFW%2F1psw3KWmq21uxhbaVQ%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) with the same first five CPV digits within 365 days. Window closes 2024-02-03.  
  **Happened** 2023-05-12, 98 days later: Gerencia de Servicios Sanitarios del Área de Salud de Lanzarote, Suministro mediante arrendamiento con opción de compra, de un sistema de información que realice la gestión y control integral de la actividad de la Unidad de Esterilización, incluyendo la trazabilidad del instrumental utilizado en el quirófano y consulta del Complejo Hospitalario Universitario de C. [placsp:12727084](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=QywF2Xtz8zgmMOlAXxDEjw%3D%3D)
- **Saw** 2023-03-21: Alcaldía del Ayuntamiento de Majadahonda, 09/2023 | El objeto de la presente consulta es obtener una estimación del precio de la provisión, implantación y mantenimiento de una aplicación de gestión académica con los requisitos técnicos y funcionalidades descritas en este anexo técnico y que se presenten las observaciones que se consideren o (PLACSP-CPM-12395926). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=1holVSWl7Mcuf4aBO%2BvQlQ%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) with the same first five CPV digits within 365 days. Window closes 2024-03-20.  
  **Happened** 2023-11-17, 241 days later: Alcaldía del Ayuntamiento de Majadahonda, Suministro, instalación y mantenimiento de licencias Microsoft 365. [placsp:13736144](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=pJc13yDAQvjua%2Fi14w%2FPLA%3D%3D)
- **Saw** 2023-04-25: Rectorado de la Universidad de Almería, CP-4 | Servicios de soporte, asistencia técnica y mantenimiento de servidores de la Universidad de Almería (PLACSP-CPM-12616547). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=de1Ow2Pzx69xseVhcqrkhw%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) with the same first five CPV digits within 365 days. Window closes 2024-04-24.  
  **Happened** 2023-10-16, 174 days later: Rectorado de la Universidad de Almería, Contratación del servicio de mantenimiento de UNIVERSITAS XXI. [ted:625581-2023](https://ted.europa.eu/en/notice/-/detail/625581-2023)
- **Saw** 2023-08-17: Ineco-Comité de Dirección, 20230807-00545 | Consulta preliminar del mercado previa a la licitación del proyecto de migración del actual sistema de planificación de recursos empeasariales (erp) sap r3 a la nueva plataforma sap s4 hana (PLACSP-CPM-13239027). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=LVg1ncBqHCoeC9GJQOEBkQ%3D%3D&isConsPre=1)  
  **Predicted** If a Spanish contracting body publishes a preliminary market consultation on PLACSP, expect its call (contract notice on PLACSP, a regional platform or TED) with the same first five CPV digits within 365 days. Window closes 2024-08-16.  
  **Happened** 2023-09-04, 18 days later: Ineco-Comité de Dirección, Suministro de las licencias Microsoft, así como el servicio de mantenimiento y soporte asociados. . [placsp:13311642](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=f97SHv6F7vx6nTs9LZ9RhQ%3D%3D)

Signals with no tender (false alarms): 2022-05-23 Empresa Municipal de Servicios Funerarios y Cementerios de Madrid, S.A. (PLACSP-CPM-11932361); 2023-10-16 Alcaldía del Ayuntamiento de Aller (PLACSP-CPM-13525821); 2024-11-28 Tecnologías y Servicios Agrarios S.A.,S.M.E., M.P., (TRAGSATEC) (PLACSP-CPM-16180708).
Tenders with no signal (misses): [ted:824622-2026](https://ted.europa.eu/en/notice/-/detail/824622-2026) 2026-11-27; [ted:824933-2026](https://ted.europa.eu/en/notice/-/detail/824933-2026) 2026-11-27; [ted:824998-2026](https://ted.europa.eu/en/notice/-/detail/824998-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-04-01 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-mkt-es-placsp-tenders.jsonl (678593 tenders). Thresholds: lab/bench.py, top of file.

# PARTIAL: Spain: a PLACSP tender ends deserted, withdrawn or annulled and the same object comes back

**Idea.** When a Spanish tender on the national platform ends with no winner (desierto, desistimiento, renuncia, anulada), the need stays and the same buyer opens a new file for the same object.
**Rule.** If a PLACSP tender file is recorded as deserted, withdrawn, renounced or annulled with no lot awarded, expect a new tender file from the same buyer whose title starts with the same words within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** PLACSP open data, feed 643 (licitaciones publicadas en perfiles del contratante de la Plataforma), monthly zip files

**Verdict: PARTIAL.** fails: lead time (median 28.0 days (need 30))

| | |
|---|---|
| Signals | 23254 in the file, 23239 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 29%: 6705 of 23239 (95% interval 28% to 29%) |
| Baseline 1: same organisations, random days away from the signal's own window | 9.2% (organisation level; after the signal: 29%; n=22062) |
| Baseline 2: matched organisations without the signal | 0.0% (788 control organisations) |
| Same organisations, same length of time just before the signal | 16% |
| Lift over random days | 3.16 (95% interval 3.02 to 3.31) |
| Lift over matched organisations | 1064.37 (95% interval 487.41 to 2324.29) |
| Lead time (signal to tender) | median 28.0 days; middle half 10.0 to 69.0; 49% at least 30 days ahead (n=6705) |
| Real tenders in scope | 293060; caught 9557 (3.3%); missed 283503 |
| Of those in Viran's dataset | 182 in scope, 0 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 23239 | 24% (5554) | 2.5% (7279 of 293060) | 3.80 |
| balanced | 180 | 23239 | 29% (6705) | 3.3% (9557 of 293060) | 3.16 |
| wide | 365 | 23239 | 34% (7987) | 4.5% (13158 of 293060) | 2.56 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 23239 scoreable signals (need 30)
- PASS **hit rate**: 29%, 95% interval 28% to 29% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.16 (95% interval 3.02 to 3.31) over a baseline of 9.2%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 1064.37 (95% interval 487.41 to 2324.29) over a baseline of 0.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 28.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-05-22: before 30% (4823 of 16321), after 27% (1882 of 6918)

## Leakage
- Signals with any linked tender: 8427. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1170 (17%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-05-22: before 30% (4823 of 16321), after 27% (1882 of 6918). Holds.

## Organisations
- 4560 organisations in the signals, 4545 found as buyers in the corpus (2216 exact name, 0 by name inside name, 5 by key words, 2324 by national id); 15 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-05-09: Consejo de Administración de Correos Express Paquetería Urgente, S.A. - S.M.E., Expediente CO20241001 ended "desistimiento": Contratación del servicio de recogida, transporte y distribución de paquetería en "La Vera Baja" (Cáceres). [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=sR2ilHA5kXwS7pcxhTeWOg%3D%3D)  
  **Predicted** If a PLACSP tender file is recorded as deserted, withdrawn, renounced or annulled with no lot awarded, expect a new tender file from the same buyer whose title starts with the same words within 365 days. Window closes 2024-11-05.  
  **Happened** 2024-09-03, 117 days later: Consejo de Administración de Correos Express Paquetería Urgente, S.A. - S.M.E., Contratación del servicio de recogida, transporte y distribución de paquetería de Correos Express en La Rioja. [placsp:15595380](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=P3oMaoZPXp9%2BF6L2uCfUWg%3D%3D)
- **Saw** 2024-05-28: ENUSA Industrias Avanzadas S.A., S.M.E., Expediente PLI-00941 ended "desierto": Servicio de agencia de viajes para la gestión de los desplazamientos y las estancias del personal de ENUSA en viajes interurbanos, nacionales e internacionales.. [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=a%2FhZ9dceSNb5Rey58Yagpg%3D%3D)  
  **Predicted** If a PLACSP tender file is recorded as deserted, withdrawn, renounced or annulled with no lot awarded, expect a new tender file from the same buyer whose title starts with the same words within 365 days. Window closes 2024-11-24.  
  **Happened** 2024-06-07, 10 days later: ENUSA Industrias Avanzadas S.A., S.M.E., Servicio de agencia de viajes para la gestión de los desplazamientos y las estancias del personal de ENUSA en viajes interurbanos, nacionales e internacionales.. [placsp:15078256](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=tXTGpQg6cE7VGIpKDxgsAQ%3D%3D)
- **Saw** 2024-11-12: Junta de Gobierno del Ayuntamiento de Silla, Expediente 1972162P ended "desierto": Servicio de asistencia externa para la redacción de la modificación del catálogo municipal de bienes y espacios protegidos del Plan General de Silla. [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=0cc6EoFAaNw2wEhQbcAqug%3D%3D)  
  **Predicted** If a PLACSP tender file is recorded as deserted, withdrawn, renounced or annulled with no lot awarded, expect a new tender file from the same buyer whose title starts with the same words within 365 days. Window closes 2025-05-11.  
  **Happened** 2025-01-20, 69 days later: Junta de Gobierno del Ayuntamiento de Silla, Servicio de asistencia externa para la redacción de la modificación del catálogo municipal de bienes y espacios protegidos del Plan General de Silla. [placsp:16505677](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=9qBex1fz1EqcTfjQf3USOg%3D%3D)
- **Saw** 2025-06-03: Dirección de la Empresa para la Gestión de Residuos Industriales, S.A. (EMGRISA), Expediente EMG 115-25 ended "desierto": La adjudicación, mediante procedimiento abierto, del Acuerdo Marco para la prestación de los servicios de transporte de viajeros, urbano e interurbano, dentro d. [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=r7ensAoQTY%2F9pbnDwlaUlg%3D%3D)  
  **Predicted** If a PLACSP tender file is recorded as deserted, withdrawn, renounced or annulled with no lot awarded, expect a new tender file from the same buyer whose title starts with the same words within 365 days. Window closes 2025-11-30.  
  **Happened** 2025-06-06, 3 days later: Dirección de la Empresa para la Gestión de Residuos Industriales, S.A. (EMGRISA), La adjudicación, mediante procedimiento abierto, del Acuerdo Marco para la prestación de los servicios de transporte de viajeros, urbano e interurbano, dentro de la Comunidad de Madrid, realizados mediante cualquier modalidad de transporte de viajeros en vehículos de turismo con conductor (Taxi y ve. [placsp:17428053](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=8H%2FenffNHpm9Hd5zqvq9cg%3D%3D)
- **Saw** 2025-06-13: Alcaldia del Ayuntamiento de Paradas, Expediente P4107100B-2025/000020-PEA ended "desistimiento": Prestación de los servicios de comunicaciones fijas, móviles e internet en los centros de trabajo del Ayuntamiento de Paradas. [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=DNBvgpcFA%2BM7u6%2B%2FR7DUoA%3D%3D)  
  **Predicted** If a PLACSP tender file is recorded as deserted, withdrawn, renounced or annulled with no lot awarded, expect a new tender file from the same buyer whose title starts with the same words within 365 days. Window closes 2025-12-10.  
  **Happened** 2025-07-11, 28 days later: Alcaldia del Ayuntamiento de Paradas, Prestación de los servicios de comunicaciones fijas, móviles e internet en los centros de trabajo del Ayuntamiento de Paradas. [placsp:17652607](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=EK%2F%2FDYE2gcBrhBlEHQFSKA%3D%3D)

Signals with no tender (false alarms): 2024-02-01 Alcaldía del Ayuntamiento de Xaló; 2024-10-02 Empresa de Transformación Agraria S.A.,S.M.E., M.P., (TRAGSA); 2025-05-06 Alcaldía del Ayuntamiento de Majadahonda.
Tenders with no signal (misses): [ted:824626-2026](https://ted.europa.eu/en/notice/-/detail/824626-2026) 2026-11-27; [ted:824697-2026](https://ted.europa.eu/en/notice/-/detail/824697-2026) 2026-11-27; [ted:824726-2026](https://ted.europa.eu/en/notice/-/detail/824726-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2024-01-08 to 2026-11-27; plus lab/corpus_extra/w4cd-ites-es-placsp-calls.jsonl (260058 tenders). Thresholds: lab/bench.py, top of file.

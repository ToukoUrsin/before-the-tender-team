# PARTIAL: Spain (clean cohort): a PLACSP tender that was open in the feed ends deserted, withdrawn or annulled and the same object comes back

**Idea.** When a Spanish tender on the national platform ends with no winner (desierto, desistimiento, renuncia, anulada), the need stays and the same buyer opens a new file for the same object.
**Rule.** If a PLACSP tender file is recorded as deserted, withdrawn, renounced or annulled with no lot awarded, expect a new tender file from the same buyer whose title starts with the same words within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** PLACSP open data, feed 643 (licitaciones publicadas en perfiles del contratante de la Plataforma), monthly zip files

**Verdict: PARTIAL.** fails: lead time (median 28.0 days (need 30))

| | |
|---|---|
| Signals | 17127 in the file, 17125 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 37%: 6274 of 17125 (95% interval 36% to 37%) |
| Baseline 1: same organisations, random days away from the signal's own window | 11% (organisation level; after the signal: 37%; n=16674) |
| Baseline 2: matched organisations without the signal | 0.0% (802 control organisations) |
| Same organisations, same length of time just before the signal | 19% |
| Lift over random days | 3.34 (95% interval 3.18 to 3.50) |
| Lift over matched organisations | 1028.61 (95% interval 465.11 to 2274.79) |
| Lead time (signal to tender) | median 28.0 days; middle half 10.0 to 68.0; 49% at least 30 days ahead (n=6274) |
| Real tenders in scope | 287464; caught 9016 (3.1%); missed 278448 |
| Of those in Viran's dataset | 177 in scope, 0 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 17125 | 30% (5218) | 2.4% (6910 of 287464) | 4.09 |
| balanced | 180 | 17125 | 37% (6274) | 3.1% (9016 of 287464) | 3.34 |
| wide | 365 | 17125 | 43% (7405) | 4.3% (12402 of 287464) | 2.80 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 17125 scoreable signals (need 30)
- PASS **hit rate**: 37%, 95% interval 36% to 37% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.34 (95% interval 3.18 to 3.50) over a baseline of 11%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 1028.61 (95% interval 465.11 to 2274.79) over a baseline of 0.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 28.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-05-26: before 38% (4500 of 11996), after 35% (1774 of 5129)

## Leakage
- Signals with any linked tender: 7691. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1056 (17%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-05-26: before 38% (4500 of 11996), after 35% (1774 of 5129). Holds.

## Organisations
- 4200 organisations in the signals, 4198 found as buyers in the corpus (2020 exact name, 0 by name inside name, 1 by key words, 2177 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-08-09: Aena. Dirección del Aeropuerto de Málaga-Costa del Sol, Expediente AGP-275/2023 ended "desierto": Actuaciones Menores Para Cumplimiento Normativo De Instalaciones En El Aeropuerto De Málaga ¿ Costa Del Sol. [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=v7Ef4r3X%2B7HCfVQHDepjGQ%3D%3D)  
  **Predicted** If a PLACSP tender file is recorded as deserted, withdrawn, renounced or annulled with no lot awarded, expect a new tender file from the same buyer whose title starts with the same words within 365 days. Window closes 2025-02-05.  
  **Happened** 2024-10-16, 68 days later: Aena. Dirección del Aeropuerto de Málaga-Costa del Sol, Actuaciones Menores Para Cumplimiento Normativo De Instalaciones De Equipos A Presión En El Aeropuerto De Málaga-Costa Del Sol. [placsp:15857752](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=2GqBipr0K1FrhBlEHQFSKA%3D%3D)
- **Saw** 2025-04-22: Alcaldía del Ayuntamiento de Benabarre, Expediente 182/2025 ended "desierto": Concesión de servicios de gestión del Compplejo de Instalaciones municipales compuesto por Camping, Instalaciones deportivas, Piscinas y Bar-restaurante. [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=8a4P1DAKkTJ%2FR5QFTlaM4A%3D%3D)  
  **Predicted** If a PLACSP tender file is recorded as deserted, withdrawn, renounced or annulled with no lot awarded, expect a new tender file from the same buyer whose title starts with the same words within 365 days. Window closes 2025-10-19.  
  **Happened** 2025-05-02, 10 days later: Alcaldía del Ayuntamiento de Benabarre, Concesión de servicios de gestión del Compplejo de Instalaciones municipales compuesto por Camping, Instalaciones deportivas, Piscinas y Bar-restaurante. [placsp:17213345](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=O0CImybF4q7E6P%2FuLemXRw%3D%3D)
- **Saw** 2025-05-14: Pleno del Áyuntamiento de Angüés, Expediente III Fase- Ref. Contratación. de obras nº 1440402J ended "desierto": Fase III del Proyecto Básico y de Ejecución de Construcción de Piscina Municipal de Bespén.. [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=SxSBQ8dTppB%2BF6L2uCfUWg%3D%3D)  
  **Predicted** If a PLACSP tender file is recorded as deserted, withdrawn, renounced or annulled with no lot awarded, expect a new tender file from the same buyer whose title starts with the same words within 365 days. Window closes 2025-11-10.  
  **Happened** 2025-09-05, 114 days later: Pleno del Áyuntamiento de Angüés, Fase III del Proyecto Básico y de Ejecución de Construcción de Piscina Municipal de Bespén.. [placsp:17942193](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=MAm5HCnvlxx9PLkba5eRog%3D%3D)
- **Saw** 2025-07-30: Dirección General de la Mutual Midat Cyclops, Mutua Colaboradora con la Seguridad Social, nº 1, Expediente N202500379 ended "desierto": Suministro de Material de Ortesis y Ortopedia en el ámbito territorial de la provincia de Ourense. [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=Drk214Gq2ZVVkTabT%2FRM8A%3D%3D)  
  **Predicted** If a PLACSP tender file is recorded as deserted, withdrawn, renounced or annulled with no lot awarded, expect a new tender file from the same buyer whose title starts with the same words within 365 days. Window closes 2026-01-26.  
  **Happened** 2025-08-27, 28 days later: Dirección General de la Mutual Midat Cyclops, Mutua Colaboradora con la Seguridad Social, nº 1, Suministro de material de Ortesis y Ortopedia en el ámbito territorial de la provincia de Valencia. [placsp:17902292](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=y46YU8Q95v2opEMYCmrbmw%3D%3D)
- **Saw** 2025-09-26: Junta de Gobierno Local del Ayuntamiento de Oza-Cesuras, Expediente CSPA01/2025 ended "desierto": Adquisición de un vehículo pick-up para la protección ambiental en el ayuntamiento de Oza-Cesuras. [source](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=w2KpVKqo810tm4eBPtV6eQ%3D%3D)  
  **Predicted** If a PLACSP tender file is recorded as deserted, withdrawn, renounced or annulled with no lot awarded, expect a new tender file from the same buyer whose title starts with the same words within 365 days. Window closes 2026-03-25.  
  **Happened** 2025-09-29, 3 days later: Junta de Gobierno Local del Ayuntamiento de Oza-Cesuras, Adquisición de un vehículo pick-up para la protección ambiental en el ayuntamiento de Oza-Cesuras. [placsp:18074405](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=7S%2BfOV%2BWWhM7%2B9FIQYNjeQ%3D%3D)

Signals with no tender (false alarms): 2024-02-01 Gerencia de Ferrocarrils de la Generalitat Valenciana; 2024-10-08 Organismo Autónomo Parques Nacionales; 2025-05-11 Empresa de Transformación Agraria S.A.,S.M.E., M.P., (TRAGSA).
Tenders with no signal (misses): [ted:824626-2026](https://ted.europa.eu/en/notice/-/detail/824626-2026) 2026-11-27; [ted:824697-2026](https://ted.europa.eu/en/notice/-/detail/824697-2026) 2026-11-27; [ted:824726-2026](https://ted.europa.eu/en/notice/-/detail/824726-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2024-01-08 to 2026-11-27; plus lab/corpus_extra/w4cd-ites-es-placsp-calls.jsonl (260058 tenders). Thresholds: lab/bench.py, top of file.

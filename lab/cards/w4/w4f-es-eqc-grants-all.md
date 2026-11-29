# PROVEN: Spain: research agency equipment grants (EQC code), lists of 2021, 2024 and 2025, tender on the Spanish platform or TED

**Idea.** When the Spanish State Research Agency lists a research body for an equipment grant, that body will tender the instrument and quote the grant code in the notice.
**Rule.** If a research body is on the AEI equipment grant list, expect its tender (contract notice on the Spanish platform PLACSP or on TED) quoting the same EQC code within 540 days of the list.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** AEI "Adquisición de equipamiento científico-técnico" resolution PDFs (copies hosted by Universidad de Málaga)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 798 in the file, 532 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 52%: 279 of 532 (95% interval 48% to 57%) |
| Baseline 1: same organisations, random days away from the signal's own window | 84% (organisation level; after the signal: 97%; n=532) |
| Baseline 2: matched organisations without the signal | 82% (238 control organisations) |
| Same organisations, same length of time just before the signal | 93% |
| Lift over random days | 1.15 (95% interval 1.10 to 1.19) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.18 (95% interval 1.13 to 1.23) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 2 of 366 codes ever seen in a notice |
| Lead time (signal to tender) | median 310.0 days; middle half 227.0 to 385.5; 100% at least 30 days ahead (n=279) |
| Real tenders in scope | 2214; caught 360 (16%); missed 1854 |
| Of those in Viran's dataset | 14 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 532 | 37% (196) | 11% (250 of 2214) | 1.25 |
| balanced | 540 | 532 | 52% (279) | 16% (360 of 2214) | 1.15 |
| wide | 730 | 532 | 58% (310) | 19% (411 of 2214) | 1.04 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 532 scoreable signals (need 30)
- PASS **hit rate**: 52%, 95% interval 48% to 57% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 1 of 340 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.15 (95% interval 1.10 to 1.19) over a baseline of 84%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 798 of 798 dates are estimates; scored 14 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 310.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-12-31: before 53% (115 of 217), after 52% (164 of 315)

## Leakage
- Signals with any linked tender: 340. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 798. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 366; already in a notice on or before the signal date: 2; only ever in awards, direct awards or prior notices (no call): 26.

## Out of time
- cut 2022-12-31: before 53% (115 of 217), after 52% (164 of 315). Holds.

## Organisations
- 96 organisations in the signals, 96 found as buyers in the corpus (3 exact name, 2 by name inside name, 2 by key words, 89 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-11-08: UNIVERSIDAD DE ZARAGOZA, centre / instrument as printed: UNIVERSIDAD DE SERVICIOS DE APOYO A A LA INVESTIGACION Plataforma Sub-K Medida Físicas Cryofree ZARAGOZA LA INVESTIGACION - SAI (EQC2021-007033-P). [source](https://www.uma.es/media/files/RD_EQC2021_vf_fda.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (contract notice on the Spanish platform PLACSP or on TED) quoting the same EQC code within 540 days of the list. Window closes 2023-05-02.  
  **Happened** 2022-09-14, 310 days later: Rectorado de la Universidad de Zaragoza, Suministro de una plataforma sub-K de Medidas Físicas Cryofree del proyecto EQC2021-007033-P, financiado por MCIN/AEI/10.13039/501100011033 y por la Unión Europea NextGenerationEU/PRTR, en el marco de. [placsp:11167009](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=N93jakRyfKOmq21uxhbaVQ%3D%3D)
- **Saw** 2021-11-08: AGENCIA ESTATAL CONSEJO SUPERIOR DE INVESTIGACIONES CIENTIFICAS (CSIC), centre / instrument as printed: Cables de Muestreo Oceanografico para los SUPERIOR DE TECNOLOGIA TECNOLOGIA MARINA buques de la ICTS-FLOTA (EQC2021-007483-P). [source](https://www.uma.es/media/files/RD_EQC2021_vf_fda.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (contract notice on the Spanish platform PLACSP or on TED) quoting the same EQC code within 540 days of the list. Window closes 2023-05-02.  
  **Happened** 2023-02-17, 466 days later: Presidencia de la Agencia Estatal Consejo Superior de Investigaciones Científicas, M.P., Suministro de dos cables de tracción anti giratorio para muestreo de sedimentos, y un chigre oceanográfico portátil con cable de fibra óptica y cobre destinado a la Unidad de Tecnología Marina, de la . [placsp:12162428](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=gwIWkmBPyPGrz3GQd5r6SQ%3D%3D)
- **Saw** 2024-11-21: AGENCIA ESTATAL CONSEJO SUPERIOR DE INVESTIGACIONES CIENTIFICAS (CSIC), centre as printed: INSTITUTO DE TECNOLOGIA INSTITUTO DE TECNOLOGIA QUIMICA SUPERIOR DE INVESTIGACIONES 0 0 QUIMICA (ITQ) (ITQ) (EQC2024-008571-P). [source](https://www.uma.es/media/files/Propuesta_Resolucion_provisional_EQC2024_vf.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (contract notice on the Spanish platform PLACSP or on TED) quoting the same EQC code within 540 days of the list. Window closes 2026-05-15.  
  **Happened** 2025-07-06, 227 days later: Secretaría General de la Agencia Estatal Consejo Superior de Investigaciones Científicas, Suministro e instalación de un equipo de espectroscopia de dispersión de iones de baja energía, destinado al Instituto de Tecnología Química de la Agencia Estatal Consejo Superior de Investigaciones C. [placsp:17620254](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=tq1FI8SSxIX5Rey58Yagpg%3D%3D)
- **Saw** 2024-11-21: AGENCIA ESTATAL CONSEJO SUPERIOR DE INVESTIGACIONES CIENTIFICAS (CSIC), centre as printed: INSTITUTO DE RECURSOS NATURALES SUPERIOR DE INVESTIGACIONES NATURALES Y AGROBIOLOGIA 0 0 Y AGROBIOLOGIA (IRNASE) (EQC2024-008346-P). [source](https://www.uma.es/media/files/Propuesta_Resolucion_provisional_EQC2024_vf.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (contract notice on the Spanish platform PLACSP or on TED) quoting the same EQC code within 540 days of the list. Window closes 2026-05-15.  
  **Happened** 2025-12-11, 385 days later: Secretaría General de la Agencia Estatal Consejo Superior de Investigaciones Científicas, Suministro e instalación de un sistema de preparación de muestras y análisis de nutrientes, micronutrientes y elementos contaminantes mediante espectroscopía de emisión óptica de plasma de acoplamient. [placsp:18580931](https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=sQsPkYNekiBeKgd8LfVV9g%3D%3D)
- **Saw** 2024-11-21: CENTRE DE RECERCA EN AGRIGENOMICA CSIC-IRTA-UAB-UB (CRAG), centre as printed: AGRIGENOMICA CSIC-IRTA-UAB- AGRIGENOMICA CSIC-IRTA-UAB- AGRIGENOMICA CSIC-IRTA-UAB-UB 0 (EQC2024-008651-P). [source](https://www.uma.es/media/files/Propuesta_Resolucion_provisional_EQC2024_vf.pdf)  
  **Predicted** If a research body is on the AEI equipment grant list, expect its tender (contract notice on the Spanish platform PLACSP or on TED) quoting the same EQC code within 540 days of the list. Window closes 2026-05-15.  
  **Happened** 2025-05-27, 187 days later: Centre de Recerca Agrigenòmica (CRAG), subministrament d’un sistema BD Rhapsody per a la preparació de biblioteques de genòmica de cèl·lula única per al Centre de Recerca en Agrigenòmica CSIC IRTA UAB UB CRAG Projecte EQC2024-008651-P fina. [placsp:17667767](https://contractaciopublica.cat/ca/detall-publicacio/e5e145db-7b90-43b0-8feb-9c71f9b17933/300511584)

Signals with no tender (false alarms): 2021-11-08 INSTITUTO DE CIENCIAS FOTONICAS (EQC2021-006782-P); 2021-11-08 UNIVERSITAT POLITECNICA DE CATALUNYA (EQC2021-007573-P); 2024-11-21 UNIVERSITAT POMPEU FABRA CCT (EQC2024-008394-P).
Tenders with no signal (misses): [ted:816330-2026](https://ted.europa.eu/en/notice/-/detail/816330-2026) 2026-11-24; [ted:804670-2026](https://ted.europa.eu/en/notice/-/detail/804670-2026) 2026-11-19; [ted:805865-2026](https://ted.europa.eu/en/notice/-/detail/805865-2026) 2026-11-19.

## Earlier claim
- {"where": "lab/cards/es-eqc-grants-all-calls.json (TED only)", "text": "PARTIAL es-eqc-grants-all-calls n=532 hit=0.2932 lead=319 (TED only)"}

Corpus: 4,720,359 notices (2,120,847 calls), 2019-04-12 to 2026-11-25; plus lab/corpus_extra/w4f-es-placsp-eqc.jsonl (684 tenders). Thresholds: lab/bench.py, top of file.

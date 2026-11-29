# PARTIAL: Spain: towns named with a low-emission-zone project in the Transport Ministry's grant lists (PRTR, first and second call)

**Idea.** The ministry's grant list names each town, its low-emission-zone project and the dates by which it must tender and finish; the tender follows within months.
**Rule.** If a Spanish municipality is named with a low-emission-zone action in a ministry grant list, expect its tender call naming the low-emission zone (ZBE) within 312 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Provisional grant resolutions of 17 Feb 2022 (first call) and 18 Apr 2023 (second call), Programa de ayudas a municipios para la implantación de zonas de bajas emisiones (MITMA, PRTR), annex I

**Verdict: PARTIAL.** fails: holds after the cut date (cut 2023-01-01: before 58% (36 of 62), after 28% (13 of 46))

| | |
|---|---|
| Signals | 108 in the file, 108 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 45%: 49 of 108 (95% interval 36% to 55%) |
| Baseline 1: same organisations, random days away from the signal's own window | 9.3% (organisation level; after the signal: 45%; n=108) |
| Baseline 2: matched organisations without the signal | 12% (11 control organisations) |
| Same organisations, same length of time just before the signal | 6.5% |
| Lift over random days | 4.70 (95% interval 2.56 to 8.66) |
| Lift over matched organisations | 3.56 (95% interval 2.09 to 6.06) |
| Lead time (signal to tender) | median 118.0 days; middle half 107.0 to 240.0; 100% at least 30 days ahead (n=49) |
| Real tenders in scope | 127; caught 81 (64%); missed 46 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait after the list: 112 days (the first list's tender-start date), 312 days, 676 days
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 112 | 108 | 16% (17) | 19% (24 of 127) | 3.62 |
| balanced | 312 | 108 | 45% (49) | 64% (81 of 127) | 4.70 |
| wide | 676 | 108 | 52% (56) | 78% (99 of 127) | 2.82 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 108 scoreable signals (need 30)
- PASS **hit rate**: 45%, 95% interval 36% to 55% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 4.70 (95% interval 2.56 to 8.66) over a baseline of 9.3%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.56 (95% interval 2.09 to 6.06) over a baseline of 12%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 118.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-01-01: before 58% (36 of 62), after 28% (13 of 46)

## Leakage
- Signals with any linked tender: 65. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-01-01: before 58% (36 of 62), after 28% (13 of 46). Does not hold.

## Organisations
- 94 organisations in the signals, 94 found as buyers in the corpus (8 exact name, 0 by name inside name, 0 by key words, 86 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-02-23: Ayuntamiento de Sabadell, P1_L2‐20210927‐1 Implantación Zona de Bajas Emisiones en Sabadell. 1.095.874,85 € (INE-08187). [source](https://cdn.transportes.gob.es/portal-web-transportes/recursos-web/transportes/media/document/2022-02-17_resolucion_provisional_prtr_eell_2021-f.pdf)  
  **Predicted** If a Spanish municipality is named with a low-emission-zone action in a ministry grant list, expect its tender call naming the low-emission zone (ZBE) within 312 days. Window closes 2023-01-01.  
  **Happened** 2022-06-21, 118 days later: Ajuntament de Sabadell, implantación de la fase 1 de la zona de bajas emisiones de la ciudad de Sabadell. [ted:332319-2022](https://ted.europa.eu/en/notice/-/detail/332319-2022)
- **Saw** 2022-02-23: Ayuntamiento de Pinto, P6_L2‐20210924‐1 Actuaciones de peatonalización en el ámbito de la ZBE. 1.084.815,00 € (INE-28113). [source](https://cdn.transportes.gob.es/portal-web-transportes/recursos-web/transportes/media/document/2022-02-17_resolucion_provisional_prtr_eell_2021-f.pdf)  
  **Predicted** If a Spanish municipality is named with a low-emission-zone action in a ministry grant list, expect its tender call naming the low-emission zone (ZBE) within 312 days. Window closes 2023-01-01.  
  **Happened** 2022-06-10, 107 days later: Junta de Gobierno del Ayuntamiento de Pinto, Suministro y configuración de un sistema integral de videovigilancia para el ayuntamiento de Pinto (Madrid), dentro del programa de ayudas a municipios para la implantación de zonas de bajas emisiones y la transformación digital y sostenible del transporte urbano, en el marco del plan de recuperación transformación y resiliencia, financiado por la unión europea – NEXT GENERATION EU. [ted:310473-2022](https://ted.europa.eu/en/notice/-/detail/310473-2022)
- **Saw** 2022-02-23: Ayuntamiento de Getafe, P1_L2‐20211223‐1 Implantación de la Zona de Bajas Emisiones en Getafe. 2.014.100,00 € (INE-28065). [source](https://cdn.transportes.gob.es/portal-web-transportes/recursos-web/transportes/media/document/2022-02-17_resolucion_provisional_prtr_eell_2021-f.pdf)  
  **Predicted** If a Spanish municipality is named with a low-emission-zone action in a ministry grant list, expect its tender call naming the low-emission zone (ZBE) within 312 days. Window closes 2023-01-01.  
  **Happened** 2022-10-21, 240 days later: Ayuntamiento de Getafe., Suministro, instalación, configuración y puesta en servicio del sistema de gestión de una zona de bajas emisiones en la Ciudad de Getafe.. [ted:578019-2022](https://ted.europa.eu/en/notice/-/detail/578019-2022)
- **Saw** 2022-02-23: Ayuntamiento de Lleida, P6_L2‐20210928‐1 Nuevos ejes de peatones, bicicletas y transporte público en los ejes básicos de la ZBE. 1.971.457,76 € (INE-25120). [source](https://cdn.transportes.gob.es/portal-web-transportes/recursos-web/transportes/media/document/2022-02-17_resolucion_provisional_prtr_eell_2021-f.pdf)  
  **Predicted** If a Spanish municipality is named with a low-emission-zone action in a ministry grant list, expect its tender call naming the low-emission zone (ZBE) within 312 days. Window closes 2023-01-01.  
  **Happened** 2022-04-27, 63 days later: Ajuntament de Lleida, CONTRATO MIXTO DE SUMINISTRO Y SERVICIOS DE MONITORIZACIÓN Y CONTROL DE ZONA DE BAJAS EMISIONES EN LLEIDA EN EL MARCO DEL PRTR FINANCIADO POR LA UE CON FONDOS NEXT GENERATION UE. [ted:220459-2022](https://ted.europa.eu/en/notice/-/detail/220459-2022)
- **Saw** 2023-04-27: Ayuntamiento de Las Rozas de Madrid, P01_L2-20220928-1 Implementación de sistemas de señalización para identificación de Zona de Bajas Emisiones (ZBE). 215.856,00 € (ZBEMRR/22/00165). [source](https://cdn.transportes.gob.es/portal-web-sede/documentos/230414_resolucion_provisional_2a_convocatoria_v5_v.pdf)  
  **Predicted** If a Spanish municipality is named with a low-emission-zone action in a ministry grant list, expect its tender call naming the low-emission zone (ZBE) within 312 days. Window closes 2024-03-04.  
  **Happened** 2024-01-23, 271 days later: Junta de Gobierno del Ayuntamiento Las Rozas, Suministro e instalación de sistemas de señalización para delimitación de la zona de bajas emisiones (Z.B.E.) en el municipio de Las Rozas de Madrid. [ted:44779-2024](https://ted.europa.eu/en/notice/-/detail/44779-2024)

Signals with no tender (false alarms): 2022-02-23 Ayuntamiento de Alcoy (INE-03009); 2022-02-23 Ayuntamiento de Estepona (INE-29051); 2023-04-27 Ayuntamiento de Marbella (ZBEMRR/22/00174).
Tenders with no signal (misses): [ted:745589-2026](https://ted.europa.eu/en/notice/-/detail/745589-2026) 2026-10-28; [ted:738944-2026](https://ted.europa.eu/en/notice/-/detail/738944-2026) 2026-10-26; [ted:171423-2026](https://ted.europa.eu/en/notice/-/detail/171423-2026) 2026-03-12.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

# PARTIAL: Spain: every town over 50,000 people must have a low-emission zone before 2023 (Ley 7/2021 art. 14.3)

**Idea.** A law gives 149 named towns a dated duty to set up a low-emission zone; each one that has not tendered the cameras, signs and software yet is a tender to come.
**Rule.** If a Spanish municipality has more than 50,000 inhabitants, expect its tender call naming the low-emission zone (ZBE) within 374 days, that is before the legal deadline of 1 Jan 2023.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** INE official municipal population at 1 Jan 2021 (declared official by Real Decreto 1065/2021, BOE-A-2021-21293) read against Ley 7/2021 art. 14.3 (BOE-A-2021-8447, BOE 21 May 2021)

**Verdict: PARTIAL.** fails: beats matched organisations without the signal (lift 0.87 (95% interval 0.64 to 1.18) over a baseline of 38%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2021-12-23: before 33% (49 of 149), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 149 in the file, 149 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 33%: 49 of 149 (95% interval 26% to 41%) |
| Baseline 1: same organisations, random days away from the signal's own window | 10% (organisation level; after the signal: 34%; n=146) |
| Baseline 2: matched organisations without the signal | 38% (12 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | 3.16 (95% interval 1.88 to 5.32) |
| Lift over matched organisations | 0.87 (95% interval 0.64 to 1.18) |
| Lead time (signal to tender) | median 180.0 days; middle half 169.0 to 330.0; 100% at least 30 days ahead (n=49) |
| Real tenders in scope | 125; caught 78 (62%); missed 47 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait: to the legal deadline, one year past it, two years past it
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 374 | 149 | 25% (37) | 46% (57 of 125) | 2.77 |
| balanced | 739 | 149 | 33% (49) | 62% (78 of 125) | 3.16 |
| wide | 1104 | 149 | 41% (61) | 86% (107 of 125) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 149 scoreable signals (need 30)
- PASS **hit rate**: 33%, 95% interval 26% to 41% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.16 (95% interval 1.88 to 5.32) over a baseline of 10%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.87 (95% interval 0.64 to 1.18) over a baseline of 38%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 180.0 days (need 30)
- FAIL **holds after the cut date**: cut 2021-12-23: before 33% (49 of 149), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 67. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2021-12-23: before 33% (49 of 149), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 149 organisations in the signals, 149 found as buyers in the corpus (23 exact name, 11 by name inside name, 0 by key words, 115 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-12-23: Ayuntamiento de Sabadell, Sabadell: 216,204 inhabitants on 1 Jan 2021 (over 50,000) so Ley 7/2021 art. 14.3 obliges it to set up a low-emission zone before 2023 (INE-08187). [source](https://www.ine.es/pob_xls/pobmun21.xlsx)  
  **Predicted** If a Spanish municipality has more than 50,000 inhabitants, expect its tender call naming the low-emission zone (ZBE) within 374 days, that is before the legal deadline of 1 Jan 2023. Window closes 2024-01-01.  
  **Happened** 2022-06-21, 180 days later: Ajuntament de Sabadell, implantación de la fase 1 de la zona de bajas emisiones de la ciudad de Sabadell. [ted:332319-2022](https://ted.europa.eu/en/notice/-/detail/332319-2022)
- **Saw** 2021-12-23: Ayuntamiento de Pinto, Pinto: 53,537 inhabitants on 1 Jan 2021 (over 50,000) so Ley 7/2021 art. 14.3 obliges it to set up a low-emission zone before 2023 (INE-28113). [source](https://www.ine.es/pob_xls/pobmun21.xlsx)  
  **Predicted** If a Spanish municipality has more than 50,000 inhabitants, expect its tender call naming the low-emission zone (ZBE) within 374 days, that is before the legal deadline of 1 Jan 2023. Window closes 2024-01-01.  
  **Happened** 2022-06-10, 169 days later: Junta de Gobierno del Ayuntamiento de Pinto, Suministro y configuración de un sistema integral de videovigilancia para el ayuntamiento de Pinto (Madrid), dentro del programa de ayudas a municipios para la implantación de zonas de bajas emisiones y la transformación digital y sostenible del transporte urbano, en el marco del plan de recuperación transformación y resiliencia, financiado por la unión europea – NEXT GENERATION EU. [ted:310473-2022](https://ted.europa.eu/en/notice/-/detail/310473-2022)
- **Saw** 2021-12-23: Ayuntamiento de Cádiz, Cádiz: 114,244 inhabitants on 1 Jan 2021 (over 50,000) so Ley 7/2021 art. 14.3 obliges it to set up a low-emission zone before 2023 (INE-11012). [source](https://www.ine.es/pob_xls/pobmun21.xlsx)  
  **Predicted** If a Spanish municipality has more than 50,000 inhabitants, expect its tender call naming the low-emission zone (ZBE) within 374 days, that is before the legal deadline of 1 Jan 2023. Window closes 2024-01-01.  
  **Happened** 2022-11-18, 330 days later: Junta de Gobierno del Ayuntamiento de Cádiz, suministro, instalación y puesta en marcha de una zona de bajas emisiones en la ciudad de cádiz, en el marco del plan de recuperación, transformación y resilencia financiado por la unión europea-next generation. [ted:639209-2022](https://ted.europa.eu/en/notice/-/detail/639209-2022)
- **Saw** 2021-12-23: Ayuntamiento de Palma, Palma: 419,366 inhabitants on 1 Jan 2021 (over 50,000) so Ley 7/2021 art. 14.3 obliges it to set up a low-emission zone before 2023 (INE-07040). [source](https://www.ine.es/pob_xls/pobmun21.xlsx)  
  **Predicted** If a Spanish municipality has more than 50,000 inhabitants, expect its tender call naming the low-emission zone (ZBE) within 374 days, that is before the legal deadline of 1 Jan 2023. Window closes 2024-01-01.  
  **Happened** 2022-04-29, 127 days later: Gerencia de EMAYA, Empresa Municipal d'Aigües i Clavegueram, S.A., Suministro de ocho vehículos eléctricos de diferentes tipologías para los servicios de limpieza viaria y recogida de residuos en la ZBE de Palma. [ted:223999-2022](https://ted.europa.eu/en/notice/-/detail/223999-2022)
- **Saw** 2021-12-23: Ayuntamiento de Torrelavega, Torrelavega: 51,237 inhabitants on 1 Jan 2021 (over 50,000) so Ley 7/2021 art. 14.3 obliges it to set up a low-emission zone before 2023 (INE-39087). [source](https://www.ine.es/pob_xls/pobmun21.xlsx)  
  **Predicted** If a Spanish municipality has more than 50,000 inhabitants, expect its tender call naming the low-emission zone (ZBE) within 374 days, that is before the legal deadline of 1 Jan 2023. Window closes 2024-01-01.  
  **Happened** 2023-09-27, 643 days later: Alcaldía del Ayuntamiento de Torrelavega, Implantación y puesta en funcionamiento de la ZBE y actuaciones complementarias a la ZBE de Torrelavega "Torrelavega ciudad sostenible y activa" enmarcado en el Programa de ayudas a municipios para la implantación de zonas de bajas emisiones y la transformación digital y sostenible del transporte urbano y financiado a través del PRTR. [ted:580384-2023](https://ted.europa.eu/en/notice/-/detail/580384-2023)

Signals with no tender (false alarms): 2021-12-23 Ayuntamiento de Alcoy (INE-03009); 2021-12-23 Ayuntamiento de Getxo (INE-48044); 2021-12-23 Ayuntamiento de Torrejón de Ardoz (INE-28148).
Tenders with no signal (misses): [ted:745589-2026](https://ted.europa.eu/en/notice/-/detail/745589-2026) 2026-10-28; [ted:738944-2026](https://ted.europa.eu/en/notice/-/detail/738944-2026) 2026-10-26; [ted:171423-2026](https://ted.europa.eu/en/notice/-/detail/171423-2026) 2026-03-12.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

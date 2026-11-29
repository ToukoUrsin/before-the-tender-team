# DEAD: Spain: Plan INVEAT list of additional scanners and linacs, by hospital (control: new demand, not age)

**Idea.** In 2021 the Spanish Ministry of Health listed, hospital by hospital, every scanner and linear accelerator too old to keep (and the extra ones to add). Each line is a purchase that has to happen.
**Rule.** If Plan INVEAT lists a device of type X at hospital H (renewal because it is too old, or an additional unit), expect a call for tenders by H for that device type within 24 months of the list.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Plan INVEAT (Plan de inversiones en equipos de alta tecnologia), Ministerio de Sanidad, annexes 2 and 3

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.88, interval 0.55 to 1.42, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 240 in the file, 164 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 16%: 27 of 164 (95% interval 12% to 23%) |
| Baseline 1: same organisations, random days away from the signal's own window | 18% (organisation level; after the signal: 16%; n=160) |
| Baseline 2: matched organisations without the signal | 7.7% (138 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | 0.88 (95% interval 0.55 to 1.42) |
| Lift over matched organisations | 2.10 (95% interval 1.13 to 3.91) |
| Lead time (signal to tender) | median 337.0 days; middle half 206.0 to 468.0; 93% at least 30 days ahead (n=27) |
| Real tenders in scope | 3974; caught 30 (0.8%); missed 3944 |
| Of those in Viran's dataset | 19 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 164 | 9.2% (15) | 0.4% (14 of 3974) | 0.91 |
| balanced | 730 | 164 | 16% (27) | 0.8% (30 of 3974) | 0.88 |
| wide | 1095 | 164 | 24% (40) | 1.4% (54 of 3974) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 164 scoreable signals (need 30)
- PASS **hit rate**: 16%, 95% interval 12% to 23% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.88 (95% interval 0.55 to 1.42) over a baseline of 18%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 2.10 (95% interval 1.13 to 3.91) over a baseline of 7.7%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 337.0 days (need 30)
- FAIL **holds after the cut date**: cut 2022-03-01: before 16% (27 of 164), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 50. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2022-03-01: before 16% (27 of 164), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 121 organisations in the signals, 83 found as buyers in the corpus (79 exact name, 1 by name inside name, 3 by key words, 0 by national id); 38 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-03-01: Hospital de Fuenlabrada, Additional device: TC at Hospital de Fuenlabrada (Madrid), Plan INVEAT annex 3, page 124 (INVEAT-A-0667). [source](https://www.sanidad.gob.es/profesionales/prestacionesSanitarias/PlanINVEAT/pdf/Plan_INVEAT.pdf)  
  **Predicted** If Plan INVEAT lists a device of type X at hospital H (renewal because it is too old, or an additional unit), expect a call for tenders by H for that device type within 24 months of the list. Window closes 2024-02-29.  
  **Happened** 2023-02-01, 337 days later: ENTE PÚBLICO HOSPITAL UNIVERSITARIO DE FUENLABRADA, SUMINISTRO DE DIVERSO MATERIAL FUNGIBLE PARA INYECTORES Y CESIÓN DE EQUIPOS PARA EL HOSPITAL UNIVERSITARIO DE FUENLABRADA. [ted:66147-2023](https://ted.europa.eu/en/notice/-/detail/66147-2023)
- **Saw** 2022-03-01: Hospital de San Pedro, Additional device: RM at Hospital de San Pedro (La Rioja), Plan INVEAT annex 3, page 132 (INVEAT-A-0824). [source](https://www.sanidad.gob.es/profesionales/prestacionesSanitarias/PlanINVEAT/pdf/Plan_INVEAT.pdf)  
  **Predicted** If Plan INVEAT lists a device of type X at hospital H (renewal because it is too old, or an additional unit), expect a call for tenders by H for that device type within 24 months of the list. Window closes 2024-02-29.  
  **Happened** 2022-08-05, 157 days later: Servicio Riojano de Salud, Suministro de marcapasos, desfibriladores, resincronizadores y otro material fungible para el Servicio de Cardiología del Hospital San Pedro del SERIS.. [ted:426750-2022](https://ted.europa.eu/en/notice/-/detail/426750-2022)
- **Saw** 2022-03-01: Hospital Universitari Vall d'Hebron, Additional device: RM at Hospital Universitari Vall d'Hebron (Cataluña), Plan INVEAT annex 3, page 130 (INVEAT-A-0777). [source](https://www.sanidad.gob.es/profesionales/prestacionesSanitarias/PlanINVEAT/pdf/Plan_INVEAT.pdf)  
  **Predicted** If Plan INVEAT lists a device of type X at hospital H (renewal because it is too old, or an additional unit), expect a call for tenders by H for that device type within 24 months of the list. Window closes 2024-02-29.  
  **Happened** 2023-06-02, 458 days later: Institut Català de la Salut-Hospital Universitari Vall d'Hebron, Suministro e instalación para la producción de radiofarmacos, radiotrazadores y radiomarcadores, y la incorporación de equipos con técnicas de imagen para el proyecto Ciclocat del HUVH. [ted:330442-2023](https://ted.europa.eu/en/notice/-/detail/330442-2023)
- **Saw** 2022-03-01: Hospital Universitario y Politécnico La Fe, Additional device: RM at Hospital Universitario y Politécnico La Fe (Comunidad Valenciana), Plan INVEAT annex 3, page 131 (INVEAT-A-0794). [source](https://www.sanidad.gob.es/profesionales/prestacionesSanitarias/PlanINVEAT/pdf/Plan_INVEAT.pdf)  
  **Predicted** If Plan INVEAT lists a device of type X at hospital H (renewal because it is too old, or an additional unit), expect a call for tenders by H for that device type within 24 months of the list. Window closes 2024-02-29.  
  **Happened** 2022-04-04, 34 days later: Departamento de Salud La Fe. Dirección Económica-Gerencia, servicio de mantenimiento integral de los equipos de resonancia magnetica del Hospital Universitario y Politécnico La Fe. [ted:174625-2022](https://ted.europa.eu/en/notice/-/detail/174625-2022)
- **Saw** 2022-03-01: Hospital de Sagunto, Additional device: RM at Hospital de Sagunto (Comunidad Valenciana), Plan INVEAT annex 3, page 131 (INVEAT-A-0796). [source](https://www.sanidad.gob.es/profesionales/prestacionesSanitarias/PlanINVEAT/pdf/Plan_INVEAT.pdf)  
  **Predicted** If Plan INVEAT lists a device of type X at hospital H (renewal because it is too old, or an additional unit), expect a call for tenders by H for that device type within 24 months of the list. Window closes 2024-02-29.  
  **Happened** 2023-10-24, 602 days later: Departamento de Salud de Sagunto. Dirección Económica-gerencia, Servicio de mantenimiento de dos equipos de resonancia magnética del Hospital de Sagunt, del Departamento de Salud de Sagunt.. [ted:645798-2023](https://ted.europa.eu/en/notice/-/detail/645798-2023)

Signals with no tender (false alarms): 2022-03-01 Hospital Carmen y Severo Ochoa (HCN) de Cangas del Narcea (INVEAT-A-0585); 2022-03-01 Hospital Universitario del Tajo (INVEAT-A-0681); 2022-03-01 Hospital San Jorge de Huesca (INVEAT-A-0743).
Tenders with no signal (misses): [ted:825743-2026](https://ted.europa.eu/en/notice/-/detail/825743-2026) 2026-11-27; [ted:825911-2026](https://ted.europa.eu/en/notice/-/detail/825911-2026) 2026-11-27; [ted:827157-2026](https://ted.europa.eu/en/notice/-/detail/827157-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

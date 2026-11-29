# DEAD: Spain: Plan INVEAT list of over-age scanners and linacs to renew, by hospital

**Idea.** In 2021 the Spanish Ministry of Health listed, hospital by hospital, every scanner and linear accelerator too old to keep (and the extra ones to add). Each line is a purchase that has to happen.
**Rule.** If Plan INVEAT lists a device of type X at hospital H (renewal because it is too old, or an additional unit), expect a call for tenders by H for that device type within 24 months of the list.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Plan INVEAT (Plan de inversiones en equipos de alta tecnologia), Ministerio de Sanidad, annexes 2 and 3

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.90, interval 0.70 to 1.16, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 584 in the file, 474 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 19%: 90 of 474 (95% interval 16% to 23%) |
| Baseline 1: same organisations, random days away from the signal's own window | 21% (organisation level; after the signal: 19%; n=451) |
| Baseline 2: matched organisations without the signal | 8.0% (163 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | 0.90 (95% interval 0.70 to 1.16) |
| Lift over matched organisations | 2.35 (95% interval 1.65 to 3.35) |
| Lead time (signal to tender) | median 377.5 days; middle half 122.0 to 504.0; 93% at least 30 days ahead (n=90) |
| Real tenders in scope | 4961; caught 64 (1.3%); missed 4897 |
| Of those in Viran's dataset | 26 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 474 | 9.3% (44) | 0.6% (29 of 4961) | 0.68 |
| balanced | 730 | 474 | 19% (90) | 1.3% (64 of 4961) | 0.90 |
| wide | 1095 | 474 | 28% (131) | 2.2% (111 of 4961) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 474 scoreable signals (need 30)
- PASS **hit rate**: 19%, 95% interval 16% to 23% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.90 (95% interval 0.70 to 1.16) over a baseline of 21%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.35 (95% interval 1.65 to 3.35) over a baseline of 8.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 377.5 days (need 30)
- FAIL **holds after the cut date**: cut 2022-03-01: before 19% (90 of 474), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 172. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2022-03-01: before 19% (90 of 474), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 208 organisations in the signals, 155 found as buyers in the corpus (141 exact name, 4 by name inside name, 10 by key words, 0 by national id); 53 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-03-01: Hospital Universitario La Princesa, Renewal of an old device: Hemodinámica at Hospital Universitario La Princesa (Madrid), Plan INVEAT annex 2, page 118 (INVEAT-R-0534). [source](https://www.sanidad.gob.es/profesionales/prestacionesSanitarias/PlanINVEAT/pdf/Plan_INVEAT.pdf)  
  **Predicted** If Plan INVEAT lists a device of type X at hospital H (renewal because it is too old, or an additional unit), expect a call for tenders by H for that device type within 24 months of the list. Window closes 2024-02-29.  
  **Happened** 2023-03-10, 374 days later: Hospital Universitario de La Princesa, Material Sanitario desechable e implantes para Hemodinámica. [ted:143668-2023](https://ted.europa.eu/en/notice/-/detail/143668-2023)
- **Saw** 2022-03-01: Hospital Clínic de Barcelona, Renewal of an old device: Angio vascular at Hospital Clínic de Barcelona (Cataluña), Plan INVEAT annex 2, page 117 (INVEAT-R-0510). [source](https://www.sanidad.gob.es/profesionales/prestacionesSanitarias/PlanINVEAT/pdf/Plan_INVEAT.pdf)  
  **Predicted** If Plan INVEAT lists a device of type X at hospital H (renewal because it is too old, or an additional unit), expect a call for tenders by H for that device type within 24 months of the list. Window closes 2024-02-29.  
  **Happened** 2022-07-01, 122 days later: Hospital Clínic de Barcelona, Anuncio del Hospital Clínic de Barcelona sobre licitación de contrato de suministro, adecuación de espacio instalación, puesta en marcha y mantenimiento post garantía de un sistema de angiografía. [ted:352609-2022](https://ted.europa.eu/en/notice/-/detail/352609-2022)
- **Saw** 2022-03-01: Hospital Universitario de Canarias de Tenerife, Renewal of an old device: Angio Neuro at Hospital Universitario de Canarias de Tenerife (Canarias), Plan INVEAT annex 2, page 118 (INVEAT-R-0525). [source](https://www.sanidad.gob.es/profesionales/prestacionesSanitarias/PlanINVEAT/pdf/Plan_INVEAT.pdf)  
  **Predicted** If Plan INVEAT lists a device of type X at hospital H (renewal because it is too old, or an additional unit), expect a call for tenders by H for that device type within 24 months of the list. Window closes 2024-02-29.  
  **Happened** 2023-07-18, 504 days later: Dirección Gerencia del Complejo Hospitalario Universitario de Canarias, suministro, con instalación de un equipo Oct-Angiógrafo y un Retinógrafo-Angiógrafo de campo amplio para el Servicio de Oftalmología del Complejo Hospitalario Universitario de Canarias. [ted:435700-2023](https://ted.europa.eu/en/notice/-/detail/435700-2023)
- **Saw** 2022-03-01: Hospital Clínico Universitario de Valencia, Renewal of an old device: TC at Hospital Clínico Universitario de Valencia (Comunidad Valenciana), Plan INVEAT annex 2, page 105 (INVEAT-R-0109). [source](https://www.sanidad.gob.es/profesionales/prestacionesSanitarias/PlanINVEAT/pdf/Plan_INVEAT.pdf)  
  **Predicted** If Plan INVEAT lists a device of type X at hospital H (renewal because it is too old, or an additional unit), expect a call for tenders by H for that device type within 24 months of the list. Window closes 2024-02-29.  
  **Happened** 2022-04-27, 57 days later: Departamento de Salud Valencia - Arnau de Vilanova - Llíria. Dirección Económica-Gerencia, Servicio de Mantenimiento Integral del Equipo de Tomografía Axial Computerizada (TAC) ubicado en el Hospital Arnau de Vilanova del Departamento de Salud de Valencia – Arnau de Vilanova- Llíria. [ted:221246-2022](https://ted.europa.eu/en/notice/-/detail/221246-2022)
- **Saw** 2022-03-01: Hospital Universitario Clínico San Carlos, Renewal of an old device: TC at Hospital Universitario Clínico San Carlos (Madrid), Plan INVEAT annex 2, page 104 (INVEAT-R-0094). [source](https://www.sanidad.gob.es/profesionales/prestacionesSanitarias/PlanINVEAT/pdf/Plan_INVEAT.pdf)  
  **Predicted** If Plan INVEAT lists a device of type X at hospital H (renewal because it is too old, or an additional unit), expect a call for tenders by H for that device type within 24 months of the list. Window closes 2024-02-29.  
  **Happened** 2023-12-29, 668 days later: HOSPITAL CLINICO SAN CARLOS DE MADRID, MANTENIMIENTO 2 PET-SYNGOMANTENIMIENTO 2 PET-SYNGO del Hospital Clínico San Carlos.. [ted:793770-2023](https://ted.europa.eu/en/notice/-/detail/793770-2023)

Signals with no tender (false alarms): 2022-03-01 Hospital Universitario Marqués de Valdecilla (INVEAT-R-0001); 2022-03-01 Complejo Asistencial de Zamora (INVEAT-R-0205); 2022-03-01 Hospital General Universitario Virgen de las Nieves (INVEAT-R-0410).
Tenders with no signal (misses): [ted:825911-2026](https://ted.europa.eu/en/notice/-/detail/825911-2026) 2026-11-27; [ted:826295-2026](https://ted.europa.eu/en/notice/-/detail/826295-2026) 2026-11-27; [ted:827157-2026](https://ted.europa.eu/en/notice/-/detail/827157-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

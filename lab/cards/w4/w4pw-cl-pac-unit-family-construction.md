# DEAD: Chile: plan purchase then licitacion of the same unit and family, construction

**Idea.** Sector cut of w4pw-cl-pac-unit-family.
**Rule.** If a Chilean buying unit's 2026 purchase plan, entered by December 2025, lists a competitive purchase of CLP 20 million or more for a month from February on, expect a licitacion from the same unit in the same product family between 30 days before and 60 days after the first day of that month.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** ChileCompra Plan Anual de Compras 2026 (bulk file PAC_2026.zip, open data of Direccion ChileCompra)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.05, interval 0.95 to 1.16, a lift of 1.5 is ruled out; these organisations publish such a tender anyway: 76% of random days are followed by one inside the window, so the best possible lift is 1.32 and the measured one is 1.05

| | |
|---|---|
| Signals | 250 in the file, 209 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 79%: 166 of 209 (95% interval 73% to 84%) |
| Baseline 1: same organisations, random days away from the signal's own window | 76% (organisation level; after the signal: 79%; n=209) |
| Baseline 2: matched organisations without the signal | 73% (168 control organisations) |
| Same organisations, same length of time just before the signal | 82% |
| Lift over random days | 1.05 (95% interval 0.95 to 1.16) |
| Lift over matched organisations | 1.08 (95% interval 0.97 to 1.21) |
| Lead time (signal to tender) | median 48.0 days; middle half 9.0 to 115.8; 66% at least 30 days ahead (n=166) |
| Real tenders in scope | 564; caught 266 (47%); missed 298 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how far from the planned month the tender may fall
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [0, 31] | 229 | 61% (140) | 27% (151 of 564) | 1.07 |
| balanced | 60 | 209 | 79% (166) | 47% (266 of 564) | 1.05 |
| wide | [-60, 120] | 181 | 89% (161) | 65% (368 of 564) | 1.06 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 209 scoreable signals (need 30)
- PASS **hit rate**: 79%, 95% interval 73% to 84% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.05 (95% interval 0.95 to 1.16) over a baseline of 76%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.08 (95% interval 0.97 to 1.21) over a baseline of 73%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 48.0 days (need 30)
- FAIL **holds after the cut date**: cut 2026-01-31: before 79% (166 of 209), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 220. Tender on or before the signal (and none after): 3. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (1.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2026-01-31: before 79% (166 of 209), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 79 organisations in the signals, 78 found as buyers in the corpus (73 exact name, 0 by name inside name, 5 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-01-31: SERVICIO DE VIVIENDA Y URBANIZACION II REGION [unit 1056], Construcción Pavimentos Participativos 34° Proceso, Comuna de Calama, Región de Antofagasta. | [31-02-004] Obras Civiles - de Proyectos | planned 2026-04 | Procedimiento concursal | 1 lines | CLP 3431392000 (1056-48-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's 2026 purchase plan, entered by December 2025, lists a competitive purchase of CLP 20 million or more for a month from February on, expect a licitacion from the same unit in the same product family between 30 days before and 60 days after the first day of that month. Window closes 2026-05-31.  
  **Happened** 2026-03-20, 48 days later: SERVICIO DE VIVIENDA Y URBANIZACION DE V [unit 287024], SERVICIO OBRAS DE MITIGACION CALLE PEREZ ROSALES  VALDIVIA SERVIU LOS RÍOS 2026. [mercadopublico:5751-9-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=5751-9-LE26)
- **Saw** 2026-01-31: MUNICIPALIDAD DE ALTO HOSPICIO [unit 543013], Mejoramiento Bandejón Central Av. Las Américas Calle Francia a Calle Alemania, SECOPLAC (PMU 1-C-2025-1652) | [31-02-004] Obras Civiles - de Proyectos | planned 2026-03 | Procedimiento concursal | 1 lines | CLP 310000000 (543013-27-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's 2026 purchase plan, entered by December 2025, lists a competitive purchase of CLP 20 million or more for a month from February on, expect a licitacion from the same unit in the same product family between 30 days before and 60 days after the first day of that month. Window closes 2026-04-30.  
  **Happened** 2026-02-09, 9 days later: MUNICIPALIDAD DE ALTO HOSPICIO [unit 4368], Construcción Cruces Peatonales. [mercadopublico:3447-15-LP26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=3447-15-LP26)
- **Saw** 2026-01-31: UNIVERSIDAD DE TARAPACA [unit 1053139], Decanatura de Facultad de Ingeniería y Otros | [22-04-010] Materiales para Mantenimiento y Reparaciones de  | planned 2026-05 | Procedimiento concursal | 20 lines | CLP 60000000 (1053139-15-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's 2026 purchase plan, entered by December 2025, lists a competitive purchase of CLP 20 million or more for a month from February on, expect a licitacion from the same unit in the same product family between 30 days before and 60 days after the first day of that month. Window closes 2026-06-30.  
  **Happened** 2026-05-26, 115 days later: UNIVERSIDAD DE TARAPACA [unit 1053139], REPARACIÓN Y MANTENCIÓN DE INFRAESTRUCTURA DE AMBIENTE CONTROLADO CASA MALLA Y SISTEMA DE RIEGO. [mercadopublico:1053139-3-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=1053139-3-LE26)
- **Saw** 2026-01-31: MUNICIPALIDAD DE ALTO HOSPICIO [unit 543013], Mejoramiento Sede Social JJ. VV. Elena Caffarena, SECOPLAC (BIP 40074225-0) | [31-02-004] Obras Civiles - de Proyectos | planned 2026-03 | Procedimiento concursal | 1 lines | CLP 115655209 (543013-2-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's 2026 purchase plan, entered by December 2025, lists a competitive purchase of CLP 20 million or more for a month from February on, expect a licitacion from the same unit in the same product family between 30 days before and 60 days after the first day of that month. Window closes 2026-04-30.  
  **Happened** 2026-02-09, 9 days later: MUNICIPALIDAD DE ALTO HOSPICIO [unit 4368], Construcción Cruces Peatonales. [mercadopublico:3447-15-LP26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=3447-15-LP26)
- **Saw** 2026-01-31: I MUNICIPALIDAD DE VALLENAR [unit 3315], Reposición Plazoleta Quinta Valle, Vallenar | [31-02-004] Obras Civiles - de Proyectos | planned 2026-08 | Procedimiento concursal | 1 lines | CLP 300000000 (3315-115-PC26). [source](https://transparenciachc.blob.core.windows.net/trnspchc/PAC_2026.zip)  
  **Predicted** If a Chilean buying unit's 2026 purchase plan, entered by December 2025, lists a competitive purchase of CLP 20 million or more for a month from February on, expect a licitacion from the same unit in the same product family between 30 days before and 60 days after the first day of that month. Window closes 2026-09-30.  
  **Happened** 2026-07-10, 160 days later: I MUNICIPALIDAD DE VALLENAR [unit 3315], Adquisición de 201 Unidades de Malla Acmafor3D para Construcción de Cierre Perimetral de Ramada Municipal Cuatro Palomas. [mercadopublico:2322-60-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=2322-60-LE26)

Signals with no tender (false alarms): 2026-01-31 Corporación Municipal De Cultura y Deportes de Recoleta [unit 1230750] (1230750-34-PC26); 2026-01-31 I MUNICIPALIDAD DE PANGUIPULLI [unit 4494] (4494-27-PC26); 2026-01-31 SUBSECRETARIA DEL MINISTERIO DE LA VIVIENDA Y URBANISMO [unit 1641] (1641-47-PC26).
Tenders with no signal (misses): [mercadopublico:3447-169-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=3447-169-LE26) 2026-11-19; [mercadopublico:3996-61-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=3996-61-LE26) 2026-11-17; [mercadopublico:4988-41-LE26](http://www.mercadopublico.cl/fichaLicitacion.html?idLicitacion=4988-41-LE26) 2026-11-17.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-11-21; plus lab/corpus_extra/w4pw-cl-licitaciones.jsonl (185003 tenders). Thresholds: lab/bench.py, top of file.

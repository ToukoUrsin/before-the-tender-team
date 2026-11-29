# PARTIAL: World Bank: general procurement notice, then the first tender

**Idea.** A project announces in one general notice that it will buy works and goods; the first invitation for bids quoting the project number follows within months.
**Rule.** If a World Bank project publishes its general procurement notice, expect an invitation for bids (works, goods or non-consulting services) quoting the project ID within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** World Bank procurement notices API

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (274 of 1347 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 3.44 (95% interval 3.03 to 3.91) over a baseline of 16%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 1870 in the file, 1686 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 41%: 686 of 1686 (95% interval 38% to 43%) |
| Baseline 1: same organisations, random days away from the signal's own window | 16% (organisation level; after the signal: 55%; n=1398) |
| Baseline 2: matched organisations without the signal | 18% (1840 control organisations) |
| Same organisations, same length of time just before the signal | 19% |
| Lift over random days | 3.44 (95% interval 3.03 to 3.91) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 3.06 (95% interval 2.70 to 3.47) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 274 of 1347 codes ever seen in a notice |
| Lead time (signal to tender) | median 154.5 days; middle half 70.0 to 248.0; 88% at least 30 days ahead (n=686) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the first tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1783 | 24% (427) | n/a (0 of 0) | 2.68 |
| balanced | 365 | 1686 | 41% (686) | n/a (0 of 0) | 3.44 |
| wide | 730 | 1503 | 57% (864) | n/a (0 of 0) | 4.59 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1686 scoreable signals (need 30)
- PASS **hit rate**: 41%, 95% interval 38% to 43% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 274 of 1347 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 3.44 (95% interval 3.03 to 3.91) over a baseline of 16%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 3.4% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 154.5 days (need 30)
- PASS **holds after the cut date**: cut 2022-09-12: before 37% (440 of 1181), after 49% (246 of 505)

## Leakage
- Signals with any linked tender: 1347. Tender on or before the signal (and none after): 46. Same procedure as the signal: 0. Share not ahead: 3.4%.
- Hits inside 7 days: 26 (3.8%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 1347; already in a notice on or before the signal date: 274; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2022-09-12: before 37% (440 of 1181), after 49% (246 of 505). Holds.

## Organisations
- 1870 organisations in the signals, 1513 found as buyers in the corpus (1347 exact name, 0 by name inside name, 166 by key words, 0 by national id); 357 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2016-12-13: World Bank project P156239 (Colombia), General procurement notice: CO Plan PAZcifico:Water Supply and Basic Sanitation Infrastructure and Service Delivery Project (P156239). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00040237)  
  **Predicted** If a World Bank project publishes its general procurement notice, expect an invitation for bids (works, goods or non-consulting services) quoting the project ID within 365 days. Window closes 2017-12-13.  
  **Happened** 2017-10-20, 311 days later: World Bank project P156239 (Colombia), CONSTRUCCION DE 5.500 M DE ADUCCION EN TUBERIA EN HD DE 20", OPTIMIZACION Y AMPLIACION DE LA PTAP BUCHELLI EN 50 LPS, CONSTRUCCION DE 2.231 M DE RED MATRIZ EN TUBERIA HD, CONSTRUCCION DE 15.298 M DE REDES DE DISTRIBUCION EN TUBERIA PVC - POI SEGUNDO QUINQ. [OP00046477](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00046477)
- **Saw** 2018-02-15: World Bank project P128768 (Burkina Faso), General procurement notice: Burkina Faso Electricity Sector Support Project (P128768). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00042628)  
  **Predicted** If a World Bank project publishes its general procurement notice, expect an invitation for bids (works, goods or non-consulting services) quoting the project ID within 365 days. Window closes 2019-02-15.  
  **Happened** 2018-07-19, 154 days later: World Bank project P128768 (Burkina Faso), Acquisition et diffusion de lampes solaires Lighting Global au profit des écoles primaires du Burkina Faso. [OP00055728](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00055728)
- **Saw** 2021-08-13: World Bank project P176450 (Central African Republic), General procurement notice: CAR - Emergency Infrastructure and Connectivity Recovery Project (P176450). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00142469)  
  **Predicted** If a World Bank project publishes its general procurement notice, expect an invitation for bids (works, goods or non-consulting services) quoting the project ID within 365 days. Window closes 2022-08-13.  
  **Happened** 2021-10-22, 70 days later: World Bank project P176450 (Central African Republic), Appel d'Offres International Ouvert  pour l'exécution des travaux de remise en état des routes rurales d'environ 300 km dans la zone Nord - Ouest dans la préfecture de l'Ouham Péndé.. [OP00151572](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00151572)
- **Saw** 2022-08-23: World Bank project P177072 (Haiti), General procurement notice: Emergency Resilient Agriculture for Food Security Project (P177072). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00192347)  
  **Predicted** If a World Bank project publishes its general procurement notice, expect an invitation for bids (works, goods or non-consulting services) quoting the project ID within 365 days. Window closes 2023-08-23.  
  **Happened** 2022-09-15, 23 days later: World Bank project P177072 (Haiti), Fourniture de quatre-cent-vingt-cinq tonnes métriques (425 TM) de semences de haricot/production végétale (campagne agricole d’hiver 2022-2023), répartis en neuf (9) lots. [OP00196274](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00196274)
- **Saw** 2024-10-22: World Bank project P179829 (El Salvador), General procurement notice: Promoting Job Opportunities and Skills Development in El Salvador (P179829). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00317497)  
  **Predicted** If a World Bank project publishes its general procurement notice, expect an invitation for bids (works, goods or non-consulting services) quoting the project ID within 365 days. Window closes 2025-10-22.  
  **Happened** 2025-06-27, 248 days later: World Bank project P179829 (El Salvador), Servicios de no consultoria para lanzamiento del proyecto ALDEA eventos de lanzamiento conferencias de prensa eventos de convocatoria y reclutamiento en territorio. [OP00366087](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00366087)

Signals with no tender (false alarms): 2025-11-24 World Bank project P170848 (Dominican Republic) (P170848); 2021-10-27 World Bank project P170236 (Cabo Verde) (P170236); 2018-04-30 World Bank project P157489 (Serbia) (P157489).

Corpus: 4,720,359 notices (2,120,847 calls), 2005-08-30 to 2026-11-27; plus lab/corpus_extra/w4df-wb-notices.jsonl (46431 tenders). Thresholds: lab/bench.py, top of file.

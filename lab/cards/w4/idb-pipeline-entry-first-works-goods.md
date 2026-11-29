# PROVEN: IDB: project appears in the pipeline (before Board approval), then the first works or goods tender quoting the project number

**Idea.** The IDB lists an operation on its website while it is still in preparation; the first works or goods tender quoting that project number follows within three years of the first archived copy of the page.
**Rule.** If an IDB sovereign investment operation is listed on iadb.org before Board approval, expect a specific procurement notice for works or goods quoting the project number within 1,095 days of the first archived copy of the page.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Internet Archive first capture of the IDB project page (iadb.org/en/project/<number>), joined to the IDB Projects Dataset (CC BY 4.0)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 703 in the file, 499 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 30%: 148 of 499 (95% interval 26% to 34%) |
| Baseline 1: same organisations, random days away from the signal's own window | 39% (organisation level; after the signal: 53%; n=380) |
| Baseline 2: matched organisations without the signal | 32% (291 control organisations) |
| Same organisations, same length of time just before the signal | 35% |
| Lift over random days | 1.36 (95% interval 1.16 to 1.59) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.65 (95% interval 1.39 to 1.96) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 17 of 425 codes ever seen in a notice |
| Lead time (signal to tender) | median 660.0 days; middle half 465.0 to 868.2; 99% at least 30 days ahead (n=148) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the first works or goods tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 730 | 571 | 16% (90) | n/a (0 of 0) | 1.20 |
| balanced | 1095 | 499 | 30% (148) | n/a (0 of 0) | 1.36 |
| wide | 1460 | 379 | 38% (144) | n/a (0 of 0) | 1.38 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 499 scoreable signals (need 30)
- PASS **hit rate**: 30%, 95% interval 26% to 34% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 2 of 259 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.36 (95% interval 1.16 to 1.59) over a baseline of 39%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 660.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-01-22: before 30% (106 of 350), after 28% (42 of 149)

## Leakage
- Signals with any linked tender: 259. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 703. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 425; already in a notice on or before the signal date: 17; only ever in awards, direct awards or prior notices (no call): 166.

## Out of time
- cut 2022-01-22: before 30% (106 of 350), after 28% (42 of 149). Holds.

## Organisations
- 604 organisations in the signals, 335 found as buyers in the corpus (335 exact name, 0 by name inside name, 0 by key words, 0 by national id); 269 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2010-09-19: SECRETARIA DE EDUCACION, IDB project page first archived (operation in preparation): Primary Education and Technology Integration Program (Education) (HO-L1062). [source](https://web.archive.org/web/20100919143954/https://www.iadb.org/projects/project.cfm?id=ho-l1062&lang=en)  
  **Predicted** If an IDB sovereign investment operation is listed on iadb.org before Board approval, expect a specific procurement notice for works or goods quoting the project number within 1,095 days of the first archived copy of the page. Window closes 2013-09-18.  
  **Happened** 2011-12-19, 456 days later: SECRETARIA DE EDUCACION, EQUIPAMIENTO Y SOPORTE TÉCNICO. [idb:19290](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%2219290%22%7D)
- **Saw** 2014-08-08: MINISTERIO DE ECONOMIA, IDB project page first archived (operation in preparation): Water and Sanitation Program for Metropolitan Areas (Water And Sanitation) (AR-L1162). [source](https://web.archive.org/web/20140808103558/https://www.iadb.org/es/proyectos/project-information-page,1303.html?id=ar-l1162)  
  **Predicted** If an IDB sovereign investment operation is listed on iadb.org before Board approval, expect a specific procurement notice for works or goods quoting the project number within 1,095 days of the first archived copy of the page. Window closes 2017-08-07.  
  **Happened** 2016-12-21, 866 days later: MINISTERIO DE ECONOMIA, REACONDICIONAMIENTO PLANTA DE TRATAMIENTO CLOACAL LAS CATONAS - PARTIDO DE MORENO - Provincia de Buenos Aires - Argentina. [idb:4851](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%224851%22%7D)
- **Saw** 2022-06-25: MINISTRY OF TOURISM INDUSTRY COMMERCE, IDB project page first archived (operation in preparation): "Enhancing the National Quality Infrastructure for Competitiveness"; Reformulation and Additional Financing (Science And Technology) (GY-L1082). [source](https://web.archive.org/web/20220625074623/https://www.iadb.org/en/project/gy-l1082)  
  **Predicted** If an IDB sovereign investment operation is listed on iadb.org before Board approval, expect a specific procurement notice for works or goods quoting the project number within 1,095 days of the first archived copy of the page. Window closes 2025-06-24.  
  **Happened** 2025-03-17, 996 days later: MINISTRY OF TOURISM INDUSTRY COMMERCE, Supply & Delivery of Equipment for the Guyana National Bureau of Standards. [idb:35064](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%2235064%22%7D)
- **Saw** 2023-07-19: MINISTERIO DE OBRAS PUBLICAS Y COMUNICACIONES, IDB project page first archived (operation in preparation): Strengthening of the San Estanislao Hospital Services Network (Health) (PR-L1190). [source](https://web.archive.org/web/20230719131107/https://www.iadb.org/en/project/pr-l1190)  
  **Predicted** If an IDB sovereign investment operation is listed on iadb.org before Board approval, expect a specific procurement notice for works or goods quoting the project number within 1,095 days of the first archived copy of the page. Window closes 2026-07-18.  
  **Happened** 2025-05-08, 659 days later: MINISTERIO DE OBRAS PUBLICAS Y COMUNICACIONES, Diseño y Construcción del Hospital de San Estanislao. [idb:35314](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%2235314%22%7D)
- **Saw** 2023-07-19: GOBIERNO AUTONOMO MUNICIPAL DE SUCRE, IDB project page first archived (operation in preparation): Program for Urban Integration, Energy Efficiency, and Urban Mobility in Sucre (Urban Development And Housing) (BO-L1233). [source](https://web.archive.org/web/20230719123315/https://www.iadb.org/en/project/bo-l1233)  
  **Predicted** If an IDB sovereign investment operation is listed on iadb.org before Board approval, expect a specific procurement notice for works or goods quoting the project number within 1,095 days of the first archived copy of the page. Window closes 2026-07-18.  
  **Happened** 2024-03-08, 233 days later: GOBIERNO AUTONOMO MUNICIPAL DE SUCRE, CONSTRUCCIÓN PARQUE URBANO DEL BICENTENARIO BARRIO LOS OLMOS . [idb:32536](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%2232536%22%7D)

Signals with no tender (false alarms): 2012-11-25 MINISTERIO DE AMBIENTE Y DESARROLLO SOSTENIBLE (AR-G1002); 2023-02-02 IDB project BR-L1579 (Brazil) (BR-L1579); 2020-12-05 IDB project GU-L1175 (Guatemala) (GU-L1175).

Corpus: 4,720,359 notices (2,120,847 calls), 2010-02-26 to 2026-11-26; plus lab/corpus_extra/w4df-idb-notices.jsonl (29624 tenders). Thresholds: lab/bench.py, top of file.

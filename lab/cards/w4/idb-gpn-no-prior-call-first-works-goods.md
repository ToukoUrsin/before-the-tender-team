# PROVEN: IDB: general procurement notice while no works or goods tender exists yet, then the first works or goods tender of the project

**Idea.** A project publishes its general procurement notice before any works or goods tender; the first such tender quoting the project number follows within a year.
**Rule.** If an IDB-financed project publishes its first general procurement notice and no works or goods notice quoting the project number exists yet, expect a specific procurement notice for works or goods quoting the project number within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** IDB procurement notices dataset (IDB open data, CC BY 4.0), notices of type GENERAL

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 883 in the file, 847 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 32%: 270 of 847 (95% interval 29% to 35%) |
| Baseline 1: same organisations, random days away from the signal's own window | 23% (organisation level; after the signal: 42%; n=846) |
| Baseline 2: matched organisations without the signal | 14% (203 control organisations) |
| Same organisations, same length of time just before the signal | 19% |
| Lift over random days | 1.83 (95% interval 1.58 to 2.12) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 3.06 (95% interval 2.54 to 3.69) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 195 of 784 codes ever seen in a notice |
| Lead time (signal to tender) | median 133.0 days; middle half 58.5 to 240.8; 87% at least 30 days ahead (n=270) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the first works or goods tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 863 | 20% (173) | n/a (0 of 0) | 1.83 |
| balanced | 365 | 847 | 32% (270) | n/a (0 of 0) | 1.83 |
| wide | 730 | 781 | 45% (352) | n/a (0 of 0) | 1.78 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 847 scoreable signals (need 30)
- PASS **hit rate**: 32%, 95% interval 29% to 35% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 495 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.83 (95% interval 1.58 to 2.12) over a baseline of 23%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 133.0 days (need 30)
- PASS **holds after the cut date**: cut 2020-11-16: before 31% (182 of 593), after 35% (88 of 254)

## Leakage
- Signals with any linked tender: 495. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 13 (4.8%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 784; already in a notice on or before the signal date: 195; only ever in awards, direct awards or prior notices (no call): 289.

## Out of time
- cut 2020-11-16: before 31% (182 of 593), after 35% (88 of 254). Holds.

## Organisations
- 601 organisations in the signals, 600 found as buyers in the corpus (600 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2012-12-17: WATER AND SEWERAGE AUTHORITY OF TRINIDAD AND TOBAGO, General procurement notice, no works or goods call yet: Multi-Phase Wastewater Rehabilitation Program- Phase I (TT-L1026). [source](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%2225489%22%7D)  
  **Predicted** If an IDB-financed project publishes its first general procurement notice and no works or goods notice quoting the project number exists yet, expect a specific procurement notice for works or goods quoting the project number within 365 days. Window closes 2013-12-17.  
  **Happened** 2013-02-13, 58 days later: WATER AND SEWERAGE AUTHORITY OF TRINIDAD AND TOBAGO, Construction of Wastewater Treatment Plants, Collection System and Sewer Service Connections for Malabar and San Fernando Wastewater Catchments (Phase 1). [idb:25490](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%2225490%22%7D)
- **Saw** 2013-04-05: MINISTERE DE TRAVAUX PUBLICS TRANSPORTS ET COMMUNICATIONS, General procurement notice, no works or goods call yet: Support for Transport Sector in Haiti II (HA-L1058). [source](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%2224328%22%7D)  
  **Predicted** If an IDB-financed project publishes its first general procurement notice and no works or goods notice quoting the project number exists yet, expect a specific procurement notice for works or goods quoting the project number within 365 days. Window closes 2014-04-05.  
  **Happened** 2013-04-29, 24 days later: MINISTERE DE TRAVAUX PUBLICS TRANSPORTS ET COMMUNICATIONS, Travaux De Rehabilitation De La Route Gonaives - Ennery. [idb:24329](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%2224329%22%7D)
- **Saw** 2022-12-09: MINISTRY OF SOCIAL AFFAIRS AND PUBLIC HOUSING, General procurement notice, no works or goods call yet: Support to Safety Nets for Vulnerable Populations in Suriname (SU-L1063). [source](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%2229883%22%7D)  
  **Predicted** If an IDB-financed project publishes its first general procurement notice and no works or goods notice quoting the project number exists yet, expect a specific procurement notice for works or goods quoting the project number within 365 days. Window closes 2023-12-09.  
  **Happened** 2023-04-21, 133 days later: MINISTRY OF SOCIAL AFFAIRS AND PUBLIC HOUSING, PROCUREMENT OF 2 VEHICLES FOR THE MOSAPH PIU AND MOSAPH IT DEPARTMENT . [idb:30496](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%2230496%22%7D)
- **Saw** 2024-07-22: MINISTERIO DE PRODUCCIÓN SOSTENIBLE, MEDIO AMBIENTE Y AGUA, General procurement notice, no works or goods call yet: National Pressurized Irrigation Program with Watershed Approach I (BO-L1226). [source](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%2233456%22%7D)  
  **Predicted** If an IDB-financed project publishes its first general procurement notice and no works or goods notice quoting the project number exists yet, expect a specific procurement notice for works or goods quoting the project number within 365 days. Window closes 2025-07-22.  
  **Happened** 2025-05-21, 303 days later: MINISTERIO DE PRODUCCIÓN SOSTENIBLE, MEDIO AMBIENTE Y AGUA, CONSTRUCCION SISTEMA DE RIEGO REPRESA CHULLPA KASA (TAPACARÍ). [idb:35381](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%2235381%22%7D)
- **Saw** 2025-08-26: UNIVERSIDAD INDUSTRIAL DE SANTANDER, General procurement notice, no works or goods call yet: Strengthening Guatiguará Techno-Park (GTP) for enhancing the IT sector in Colombia (CO-T1754). [source](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%2235930%22%7D)  
  **Predicted** If an IDB-financed project publishes its first general procurement notice and no works or goods notice quoting the project number exists yet, expect a specific procurement notice for works or goods quoting the project number within 365 days. Window closes 2026-08-26.  
  **Happened** 2026-04-23, 240 days later: UNIVERSIDAD INDUSTRIAL DE SANTANDER, Suministro, instalación y capacitación para el uso de equipos y recursos tecnológicos de prototipado, para dotar el piso 5 del GECT II del Parque Tecnológico de Guatiguará. [idb:37533](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%2237533%22%7D)

Signals with no tender (false alarms): 2016-02-02 PREFEITURA MUNICIPAL DE CAMPO GRANDE (BR-L1422); 2013-05-23 MINISTERIO DE LA FAMILIA (NI-L1059); 2013-11-15 IDB project RG-X1044 (Regional) (RG-X1044).

Corpus: 4,720,359 notices (2,120,847 calls), 2010-02-26 to 2026-11-26; plus lab/corpus_extra/w4df-idb-notices.jsonl (29624 tenders). Thresholds: lab/bench.py, top of file.

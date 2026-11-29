# PROVEN: IDB: investment loan approved, then the first works tender quoting the project number

**Idea.** When the Inter-American Development Bank approves an investment loan, the first works tender quoting that project number follows within three years, mostly in transport and water.
**Rule.** If the IDB approves a sovereign investment operation, expect a specific procurement notice for works quoting the project number within 1,095 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** IDB Projects Dataset (IDB open data, CC BY 4.0)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1425 in the file, 608 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 36%: 217 of 608 (95% interval 32% to 40%) |
| Baseline 1: same organisations, random days away from the signal's own window | 37% (organisation level; after the signal: 59%; n=506) |
| Baseline 2: matched organisations without the signal | 24% (110 control organisations) |
| Same organisations, same length of time just before the signal | 36% |
| Lift over random days | 1.57 (95% interval 1.37 to 1.79) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 2.47 (95% interval 2.07 to 2.93) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 81 of 906 codes ever seen in a notice |
| Lead time (signal to tender) | median 484.0 days; middle half 287.0 to 754.0; 97% at least 30 days ahead (n=217) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: which IDB sectors we follow
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["TRANSPORT", "WATER AND SANITATION"] | 226 | 57% (129) | n/a (0 of 0) | 1.44 |
| balanced | ["TRANSPORT", "WATER AND SANITATION", "ENERGY", "EDUCATION", "URBAN DEVELOPMENT AND HOUSING", "HEALTH", "AGRICULTURE AND RURAL DEVELOPMENT", "REGIONAL INTEGRATION", "SUSTAINABLE TOURISM"] | 608 | 36% (217) | n/a (0 of 0) | 1.57 |
| wide | ["AGRICULTURE AND RURAL DEVELOPMENT", "EDUCATION", "ENERGY", "ENVIRONMENT AND NATURAL DISASTERS", "FINANCIAL MARKETS", "HEALTH", "NONE", "OTHER", "PRIVATE FIRMS AND SME DEVELOPMENT", "REFORM / MODERNIZATION OF THE STATE", "REGIONAL INTEGRATION", "SCIENCE AND TECHNOLOGY", "SOCIAL INVESTMENT", "SUSTAINABLE TOURISM", "TRADE", "TRANSPORT", "URBAN DEVELOPMENT AND HOUSING", "WATER AND SANITATION"] | 1109 | 22% (249) | n/a (0 of 0) | 1.53 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 608 scoreable signals (need 30)
- PASS **hit rate**: 36%, 95% interval 32% to 40% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 17 of 393 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.57 (95% interval 1.37 to 1.79) over a baseline of 37%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 1.8% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 484.0 days (need 30)
- PASS **holds after the cut date**: cut 2019-11-15: before 38% (160 of 425), after 31% (57 of 183)

## Leakage
- Signals with any linked tender: 393. Tender on or before the signal (and none after): 7. Same procedure as the signal: 0. Share not ahead: 1.8%.
- Hits inside 7 days: 2 (0.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 906; already in a notice on or before the signal date: 81; only ever in awards, direct awards or prior notices (no call): 513.

## Out of time
- cut 2019-11-15: before 38% (160 of 425), after 31% (57 of 183). Holds.

## Organisations
- 1055 organisations in the signals, 579 found as buyers in the corpus (578 exact name, 1 by name inside name, 0 by key words, 0 by national id); 476 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2012-12-12: ADMINISTRACION NACIONAL DE ELECTRICIDAD ANDE, IDB approves loan operation: Support for the Transmission System in Paraguay (Energy, USD 50m) (PR-L1058). [source](https://data.iadb.org/api/3/action/datastore_search?resource_id=814b7b54-477a-4c25-b3bf-6be05412069d&filters=%7B%22oper_num%22%3A%22PR-L1058%22%7D)  
  **Predicted** If the IDB approves a sovereign investment operation, expect a specific procurement notice for works quoting the project number within 1,095 days. Window closes 2015-12-12.  
  **Happened** 2015-01-05, 754 days later: ADMINISTRACION NACIONAL DE ELECTRICIDAD ANDE, Obras de Ampliación en 500 KV de las Subestaciones Ayolas y Villa Hayes. [idb:8812](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%228812%22%7D)
- **Saw** 2014-07-23: OBRAS SANITARIAS DEL ESTADO, IDB approves loan operation: Ciudad de la Costa-west area Sanitation Project (Water And Sanitation, USD 75m) (UR-L1094). [source](https://data.iadb.org/api/3/action/datastore_search?resource_id=814b7b54-477a-4c25-b3bf-6be05412069d&filters=%7B%22oper_num%22%3A%22UR-L1094%22%7D)  
  **Predicted** If the IDB approves a sovereign investment operation, expect a specific procurement notice for works quoting the project number within 1,095 days. Window closes 2017-07-22.  
  **Happened** 2014-11-20, 120 days later: OBRAS SANITARIAS DEL ESTADO, OBRAS DE SANEAMIENTO PARA LA ZONA B3 DE CIUDAD DE LA COSTA - CANELONES. [idb:9009](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%229009%22%7D)
- **Saw** 2019-12-09: NV ENERGIE BEDRIJVEN SURINAME, IDB approves loan operation: Consolidating a Sustainable Energy Sector (Energy, USD 30m) (SU-L1055). [source](https://data.iadb.org/api/3/action/datastore_search?resource_id=814b7b54-477a-4c25-b3bf-6be05412069d&filters=%7B%22oper_num%22%3A%22SU-L1055%22%7D)  
  **Predicted** If the IDB approves a sovereign investment operation, expect a specific procurement notice for works quoting the project number within 1,095 days. Window closes 2022-12-08.  
  **Happened** 2022-06-17, 921 days later: NV ENERGIE BEDRIJVEN SURINAME, ENGINEERING PROCUREMENT CONSTRUCTION AND COMMISSIONING OF A 200 KWP GRID CONNECTED PV SOLAR PLANT ALLIANCE. [idb:28812](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%2228812%22%7D)
- **Saw** 2022-11-16: MINISTERIO DE AGRICULTURA, GANADERIA Y PESCA, IDB approves loan operation: Program for the Strengthening of Agricultural Health Services and the Sustainable Management of Maritime Resources in Argentina (PROSAMA) (Agriculture And Rural Development, USD 125m) (AR-L1352). [source](https://data.iadb.org/api/3/action/datastore_search?resource_id=814b7b54-477a-4c25-b3bf-6be05412069d&filters=%7B%22oper_num%22%3A%22AR-L1352%22%7D)  
  **Predicted** If the IDB approves a sovereign investment operation, expect a specific procurement notice for works quoting the project number within 1,095 days. Window closes 2025-11-15.  
  **Happened** 2023-08-30, 287 days later: MINISTERIO DE AGRICULTURA, GANADERIA Y PESCA, Solicitud de Información (RFI) a empresas potencialmente interesadas en participar del proceso de Licitación Pública Internacional (LPI) para la contratación del Diseño, Construcción y Equipamiento de un Buque ICE CLASS. [idb:31368](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%2231368%22%7D)
- **Saw** 2022-12-07: MINISTRY OF HEALTH, IDB approves loan operation: Health Care Network Strengthening in Guyana (Health, USD 97m) (GY-L1080). [source](https://data.iadb.org/api/3/action/datastore_search?resource_id=814b7b54-477a-4c25-b3bf-6be05412069d&filters=%7B%22oper_num%22%3A%22GY-L1080%22%7D)  
  **Predicted** If the IDB approves a sovereign investment operation, expect a specific procurement notice for works quoting the project number within 1,095 days. Window closes 2025-12-06.  
  **Happened** 2024-04-04, 484 days later: MINISTRY OF HEALTH, Design and Build Lethem Hospital in Region. No. 9. [idb:32702](https://data.iadb.org/api/3/action/datastore_search?resource_id=856aabfd-2c6a-48fb-a8b8-19f3ff443618&filters=%7B%22noticeid%22%3A%2232702%22%7D)

Signals with no tender (false alarms): 2015-07-29 MINISTERIO DE AMBIENTE Y DESARROLLO SOSTENIBLE (AR-G1002); 2019-08-01 MINISTERIO DE SALUD Y PROTECCION SOCIAL (CO-G1013); 2014-10-06 SECRETARIA DE SALUD (HO-G1003).

Corpus: 4,720,359 notices (2,120,847 calls), 2010-02-26 to 2026-11-26; plus lab/corpus_extra/w4df-idb-notices.jsonl (33360 tenders). Thresholds: lab/bench.py, top of file.

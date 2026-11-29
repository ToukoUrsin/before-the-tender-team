# PARTIAL: World Bank: general procurement notice, then the first works tender

**Idea.** A project announces in one general notice that it will buy works and goods; the first works tender quoting the project number follows within a year or two.
**Rule.** If a World Bank project publishes its general procurement notice, expect an invitation for bids for civil works quoting the project ID within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** World Bank procurement notices API

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (101 of 779 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.06 (95% interval 1.89 to 2.23) over a baseline of 35%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 1870 in the file, 1503 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 27%: 408 of 1503 (95% interval 25% to 29%) |
| Baseline 1: same organisations, random days away from the signal's own window | 35% (organisation level; after the signal: 71%; n=1319) |
| Baseline 2: matched organisations without the signal | 41% (177 control organisations) |
| Same organisations, same length of time just before the signal | 38% |
| Lift over random days | 2.06 (95% interval 1.89 to 2.23) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.57 (95% interval 1.30 to 1.91) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 101 of 779 codes ever seen in a notice |
| Lead time (signal to tender) | median 322.5 days; middle half 172.0 to 503.5; 95% at least 30 days ahead (n=408) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the first works tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 1686 | 16% (262) | n/a (0 of 0) | 1.69 |
| balanced | 730 | 1503 | 27% (408) | n/a (0 of 0) | 2.06 |
| wide | 1095 | 1383 | 35% (484) | n/a (0 of 0) | 2.33 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1503 scoreable signals (need 30)
- PASS **hit rate**: 27%, 95% interval 25% to 29% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 101 of 779 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.06 (95% interval 1.89 to 2.23) over a baseline of 35%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 4.4% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 322.5 days (need 30)
- PASS **holds after the cut date**: cut 2022-01-25: before 25% (264 of 1052), after 32% (144 of 451)

## Leakage
- Signals with any linked tender: 779. Tender on or before the signal (and none after): 34. Same procedure as the signal: 0. Share not ahead: 4.4%.
- Hits inside 7 days: 3 (0.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 779; already in a notice on or before the signal date: 101; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2022-01-25: before 25% (264 of 1052), after 32% (144 of 451). Holds.

## Organisations
- 1870 organisations in the signals, 1623 found as buyers in the corpus (778 exact name, 0 by name inside name, 845 by key words, 0 by national id); 247 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2018-04-24: World Bank project P158760 (China), General procurement notice: Jiangxi Integrated Rural and Urban Water Supply and Wastewater Management Project (P158760). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00052234)  
  **Predicted** If a World Bank project publishes its general procurement notice, expect an invitation for bids for civil works quoting the project ID within 730 days. Window closes 2020-04-23.  
  **Happened** 2019-09-09, 503 days later: World Bank project P158760 (China), Jiangxi Integrated Rural and Urban Water Supply and Wastewater Management Project loaned by the World Bank—General Contract for Raw Water Pipe Installation Project of ChengNan Water Treatment Plant in Yongxin County. [OP00077158](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00077158)
- **Saw** 2018-10-29: World Bank project P164295 (Central African Republic), General procurement notice: Central African Republic Emergency Basic Education Support Project (P164295). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00060638)  
  **Predicted** If a World Bank project publishes its general procurement notice, expect an invitation for bids for civil works quoting the project ID within 730 days. Window closes 2020-10-28.  
  **Happened** 2019-09-16, 322 days later: World Bank project P164295 (Central African Republic), Extension et Rehabilitation du Fondamental 1(salle d classe,latrine, puits avec pompe, aire de jeux/installation sportive,et article de classe- GROUPE  BANGUI. [OP00077503](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00077503)
- **Saw** 2019-05-08: World Bank project P156849 (Vietnam), General procurement notice: Support for Autonomous Higher Education Project (SAHEP) (P156849). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00072146)  
  **Predicted** If a World Bank project publishes its general procurement notice, expect an invitation for bids for civil works quoting the project ID within 730 days. Window closes 2021-05-07.  
  **Happened** 2021-01-27, 630 days later: World Bank project P156849 (Vietnam), Demolishing, removal and construction of temporary house for construction of C7 building. [OP00114481](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00114481)
- **Saw** 2020-12-03: World Bank project P173702 (Eastern and Southern Africa), General procurement notice: Emergency Locust Response Program (P173702). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00107586)  
  **Predicted** If a World Bank project publishes its general procurement notice, expect an invitation for bids for civil works quoting the project ID within 730 days. Window closes 2022-12-03.  
  **Happened** 2021-05-21, 169 days later: World Bank project P173702 (Eastern and Southern Africa), Travaux de construction d'un hangar de stockage de l'aéronef à Obock et réhabilitation des locaux de DAF à Djibouti. [OP00130127](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00130127)
- **Saw** 2020-12-22: World Bank project P127226 (St. Lucia), General procurement notice: Saint Lucia Disaster Vulnerability Reduction Project (P127226). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00096623)  
  **Predicted** If a World Bank project publishes its general procurement notice, expect an invitation for bids for civil works quoting the project ID within 730 days. Window closes 2022-12-22.  
  **Happened** 2021-02-18, 58 days later: World Bank project P127226 (St. Lucia), Reconstruction of Selected Community Centre  :Construction of Roblot Community Centre. [OP00117680](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00117680)

Signals with no tender (false alarms): 2024-11-20 World Bank project P179210 (Caribbean) (P179210); 2021-06-03 World Bank project P174268 (Bangladesh) (P174268); 2018-05-04 World Bank project P161317 (Kenya) (P161317).

Corpus: 4,720,359 notices (2,120,847 calls), 2011-03-03 to 2026-11-27; plus lab/corpus_extra/w4df-wb-works-notices.jsonl (16562 tenders). Thresholds: lab/bench.py, top of file.

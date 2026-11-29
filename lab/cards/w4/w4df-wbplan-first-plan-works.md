# PARTIAL: World Bank: first procurement plan of a project, then the first works tender

**Idea.** A project files its first procurement plan around board approval; the first invitation for bids for works quoting the project number follows.
**Rule.** If the first procurement plan document of a World Bank project is disclosed, expect an invitation for bids for works quoting the project ID within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** World Bank Documents and Reports API (v3), procurement plans

**Verdict: PARTIAL.** fails: hit rate (10%, 95% interval 9.1% to 11% (lower end must reach 10%))

| | |
|---|---|
| Signals | 3684 in the file, 3327 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 10%: 336 of 3327 (95% interval 9.1% to 11%) |
| Baseline 1: same organisations, random days away from the signal's own window | 34% (organisation level; after the signal: 54%; n=2717) |
| Baseline 2: matched organisations without the signal | 25% (82 control organisations) |
| Same organisations, same length of time just before the signal | 36% |
| Lift over random days | 1.60 (95% interval 1.50 to 1.70) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.24 (95% interval 0.96 to 1.60) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 48 of 1249 codes ever seen in a notice |
| Lead time (signal to tender) | median 186.5 days; middle half 77.0 to 276.0; 86% at least 30 days ahead (n=336) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the first works tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 3508 | 4.9% (173) | n/a (0 of 0) | 1.44 |
| balanced | 365 | 3327 | 10% (336) | n/a (0 of 0) | 1.60 |
| wide | 730 | 3038 | 21% (629) | n/a (0 of 0) | 1.95 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3327 scoreable signals (need 30)
- FAIL **hit rate**: 10%, 95% interval 9.1% to 11% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 48 of 1249 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.60 (95% interval 1.50 to 1.70) over a baseline of 34%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 1.4% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 186.5 days (need 30)
- PASS **holds after the cut date**: cut 2022-03-26: before 9.8% (228 of 2329), after 11% (108 of 998)

## Leakage
- Signals with any linked tender: 1249. Tender on or before the signal (and none after): 18. Same procedure as the signal: 0. Share not ahead: 1.4%.
- Hits inside 7 days: 11 (3.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 1249; already in a notice on or before the signal date: 48; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2022-03-26: before 9.8% (228 of 2329), after 11% (108 of 998). Holds.

## Organisations
- 3684 organisations in the signals, 2832 found as buyers in the corpus (1248 exact name, 0 by name inside name, 1584 by key words, 0 by national id); 852 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2017-10-17: World Bank project P128939 (Tonga), First procurement plan document of the project: Tonga/EAST ASIA AND PACIFIC- P128939- Pacific Aviation Investment - Tonga - Procurement Plan | board approval 2011-12-13 | World Bank sector: Transportation (P128939). [source](https://documents.worldbank.org/curated/en/971901508207620128)  
  **Predicted** If the first procurement plan document of a World Bank project is disclosed, expect an invitation for bids for works quoting the project ID within 365 days. Window closes 2018-10-17.  
  **Happened** 2017-11-07, 21 days later: World Bank project P128939 (Tonga), Air Traffic Control Tower Construction. [OP00046955](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00046955)
- **Saw** 2017-12-01: World Bank project P144933 (Lesotho), First procurement plan document of the project: Lesotho/AFRICA- P144933- Second Private Sector Competitiveness and Economic Diversification Prj - Procurement Plan | board approval 2013-10-31 | World Bank sector: Financial Sector (P144933). [source](https://documents.worldbank.org/curated/en/485241512145434701)  
  **Predicted** If the first procurement plan document of a World Bank project is disclosed, expect an invitation for bids for works quoting the project ID within 365 days. Window closes 2018-12-01.  
  **Happened** 2018-09-03, 276 days later: World Bank project P144933 (Lesotho), Construction of Tourism Information and Crafts Centre. [OP00057244](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00057244)
- **Saw** 2018-05-02: World Bank project P148970 (Haiti), First procurement plan document of the project: Haiti/LATIN AMERICA AND CARIBBEAN- P148970- HT Sustainable Rural and Small Towns Water and Sanitation Project - Procurement Plan | board approval 2015-05-26 | World Bank sector: Health (P148970). [source](https://documents.worldbank.org/curated/en/978101525268885992)  
  **Predicted** If the first procurement plan document of a World Bank project is disclosed, expect an invitation for bids for works quoting the project ID within 365 days. Window closes 2019-05-02.  
  **Happened** 2019-04-02, 335 days later: World Bank project P148970 (Haiti), Travaux de Mise en place de forages dans 160 sites :
Lot # 1 : Travaux de Mise en Place de forages dans 70 sites de la Région du Grand Sud
Lot # 2 : Travaux de Mise en Place de forages dans 90 sites de la Région du Centre et du Nord. [OP00070353](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00070353)
- **Saw** 2020-09-29: World Bank project P174348 (Afghanistan), First procurement plan document of the project: Afghanistan - SOUTH ASIA- P174348- Emergency Agriculture and Food Supply Project - Procurement Plan | board approval 2020-08-04 | World Bank sector: Industry, Trade and Services (P174348). [source](https://documents.worldbank.org/curated/en/921361601374584341)  
  **Predicted** If the first procurement plan document of a World Bank project is disclosed, expect an invitation for bids for works quoting the project ID within 365 days. Window closes 2021-09-29.  
  **Happened** 2020-12-12, 74 days later: World Bank project P174348 (Afghanistan), Procurement of Saltogh Irrigation Scheme (Dawlatabad, Balkh Province)
(Revised Ref No. AF-MAIL/EAT-193059-CW-RFB). [OP00108927](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00108927)
- **Saw** 2024-01-12: World Bank project P177099 (Sao Tome and Principe), First procurement plan document of the project: Sao Tome and Principe - EASTERN AND SOUTHERN AFRICA- P177099- Access to Clean Resilient Electricity under the ASCENT Regional Program - Multi Programmatic Appro | board approval 2023-11-28 | World Bank sector: not given (P177099). [source](https://documents.worldbank.org/curated/en/099011224065536506)  
  **Predicted** If the first procurement plan document of a World Bank project is disclosed, expect an invitation for bids for works quoting the project ID within 365 days. Window closes 2025-01-11.  
  **Happened** 2024-07-16, 186 days later: World Bank project P177099 (Sao Tome and Principe), Site Preparation for Solar Park and Repair of Access Track. [OP00300675](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00300675)

Signals with no tender (false alarms): 2016-01-24 World Bank project P126848 (Eastern and Southern Africa) (P126848); 2018-06-26 World Bank project P165183 (Micronesia, Federated States of) (P165183); 2021-10-12 World Bank project P176444 (Lebanon) (P176444).

Corpus: 4,720,359 notices (2,120,847 calls), 2011-03-03 to 2026-11-27; plus lab/corpus_extra/w4df-wb-works-notices.jsonl (16562 tenders). Thresholds: lab/bench.py, top of file.

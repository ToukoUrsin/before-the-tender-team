# PROVEN: World Bank: project enters the pipeline, then the first works tender

**Idea.** When the World Bank first publishes the information document of a planned project, the first works tender quoting that project number follows two to three years later.
**Rule.** If the first project information document of a World Bank investment project is disclosed, expect an invitation for bids for civil works quoting the project ID within 1,095 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** World Bank Documents and Reports API (v3)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 2778 in the file, 2471 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 16%: 405 of 2471 (95% interval 15% to 18%) |
| Baseline 1: same organisations, random days away from the signal's own window | 43% (organisation level; after the signal: 72%; n=2111) |
| Baseline 2: matched organisations without the signal | 54% (162 control organisations) |
| Same organisations, same length of time just before the signal | 43% |
| Lift over random days | 1.70 (95% interval 1.60 to 1.79) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 0.95 (95% interval 0.79 to 1.14) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 4 of 900 codes ever seen in a notice |
| Lead time (signal to tender) | median 762.0 days; middle half 507.0 to 958.0; 100% at least 30 days ahead (n=405) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the first works tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 730 | 2679 | 8.1% (216) | n/a (0 of 0) | 1.41 |
| balanced | 1095 | 2471 | 16% (405) | n/a (0 of 0) | 1.70 |
| wide | 1460 | 2243 | 24% (548) | n/a (0 of 0) | 2.14 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2471 scoreable signals (need 30)
- PASS **hit rate**: 16%, 95% interval 15% to 18% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 4 of 900 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.70 (95% interval 1.60 to 1.79) over a baseline of 43%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 762.0 days (need 30)
- PASS **holds after the cut date**: cut 2021-03-01: before 15% (252 of 1730), after 21% (153 of 741)

## Leakage
- Signals with any linked tender: 900. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 900; already in a notice on or before the signal date: 4; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2021-03-01: before 15% (252 of 1730), after 21% (153 of 741). Holds.

## Organisations
- 2778 organisations in the signals, 2347 found as buyers in the corpus (899 exact name, 0 by name inside name, 1448 by key words, 0 by national id); 431 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2017-04-05: World Bank project P162929 (Uzbekistan), First project information document: Concept Integrated Safeguards Data Sheet-Integrated Safeguards Document - Uzbekistan Medium-Size Cities Integrated Urban and Territorial Development Project - P162929 (P162929). [source](http://documents.worldbank.org/curated/en/731241491399092619)  
  **Predicted** If the first project information document of a World Bank investment project is disclosed, expect an invitation for bids for civil works quoting the project ID within 1,095 days. Window closes 2020-04-04.  
  **Happened** 2020-02-15, 1046 days later: World Bank project P162929 (Uzbekistan), Restoration/strengthening and adaptive reuse in accordance to modern energy efficiency norms of the former Kindergarten #17 and Administrative building at the Chartak city. [OP00084520](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00084520)
- **Saw** 2018-08-29: World Bank project P165183 (Micronesia, Federated States of), First project information document: Concept Project Information Document-Integrated Safeguards Data Sheet - SUSTAINABLE ENERGY DEVELOPMENT AND ACCESS PROJECT - P165183 (P165183). [source](http://documents.worldbank.org/curated/en/965401535425085323)  
  **Predicted** If the first project information document of a World Bank investment project is disclosed, expect an invitation for bids for civil works quoting the project ID within 1,095 days. Window closes 2021-08-28.  
  **Happened** 2020-01-18, 507 days later: World Bank project P165183 (Micronesia, Federated States of), YSPSC Genset 0.83kW including installation. [OP00083113](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00083113)
- **Saw** 2019-01-24: World Bank project P168739 (West Bank and Gaza), First project information document: West Bank and Gaza - Water Security Development Program : Concept Project Information Document-Integrated Safeguards Data Sheet - Water Security Development Program (WSDP) - P168739 (P168739). [source](http://documents.worldbank.org/curated/en/877741548362935564)  
  **Predicted** If the first project information document of a World Bank investment project is disclosed, expect an invitation for bids for civil works quoting the project ID within 1,095 days. Window closes 2022-01-23.  
  **Happened** 2021-09-08, 958 days later: World Bank project P168739 (West Bank and Gaza), W2- Reconfiguration of Water Distribution Systems in Gaza-Middle Area. [OP00145606](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00145606)
- **Saw** 2020-03-27: World Bank project P173750 (Ethiopia), First project information document: Project Information Document - Ethiopia COVID-19 Emergency Response - P173750 (P173750). [source](http://documents.worldbank.org/curated/en/110671585329237527)  
  **Predicted** If the first project information document of a World Bank investment project is disclosed, expect an invitation for bids for civil works quoting the project ID within 1,095 days. Window closes 2023-03-27.  
  **Happened** 2021-02-12, 322 days later: World Bank project P173750 (Ethiopia), Blacklion Hospital COVID 19 dedicated building renovation works. [OP00116810](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00116810)
- **Saw** 2021-08-27: World Bank project P176589 (Nepal), First project information document: Concept Project Information Document (PID) - Nepal Water Governance and Infrastructure Project - P176589 (P176589). [source](http://documents.worldbank.org/curated/en/644761630088444175)  
  **Predicted** If the first project information document of a World Bank investment project is disclosed, expect an invitation for bids for civil works quoting the project ID within 1,095 days. Window closes 2024-08-26.  
  **Happened** 2023-09-28, 762 days later: World Bank project P176589 (Nepal), Construction Works of Bheri Pumping Sub- Project, Package I. [OP00249796](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00249796)

Signals with no tender (false alarms): 2020-02-12 World Bank project P172031 (Somalia) (P172031); 2020-09-15 World Bank project P174812 (Peru) (P174812); 2016-12-03 World Bank project P162170 (Madagascar) (P162170).

Corpus: 4,720,359 notices (2,120,847 calls), 2011-03-03 to 2026-11-27; plus lab/corpus_extra/w4df-wb-works-notices.jsonl (16562 tenders). Thresholds: lab/bench.py, top of file.

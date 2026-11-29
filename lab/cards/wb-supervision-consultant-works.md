# PARTIAL: World Bank: call for a works supervision consultant, then the works tender

**Idea.** A project that asks for a consultant to supervise construction is about to tender the construction itself.
**Rule.** If a World Bank project publishes a request for expressions of interest for a works supervision consultant, expect an invitation for bids for civil works quoting the same project ID within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** World Bank procurement notices API

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (2523 of 3292 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 6.76 (95% interval 6.02 to 7.59) over a baseline of 9.5%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 3433 in the file, 2945 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 81%: 2386 of 2945 (95% interval 80% to 82%) |
| Baseline 1: same organisations, random days away from the signal's own window | 9.5% (organisation level; after the signal: 64%; n=2878) |
| Baseline 2: matched organisations without the signal | 18% (515 control organisations) |
| Same organisations, same length of time just before the signal | 43% |
| Lift over random days | 6.76 (95% interval 6.02 to 7.59) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 3.62 (95% interval 3.32 to 3.94) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 2523 of 3292 codes ever seen in a notice |
| Lead time (signal to tender) | median 59.0 days; middle half 18.0 to 137.0; 66% at least 30 days ahead (n=2386) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the works tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 3173 | 67% (2122) | n/a (0 of 0) | 6.03 |
| balanced | 365 | 2945 | 81% (2386) | n/a (0 of 0) | 6.76 |
| wide | 730 | 2526 | 90% (2266) | n/a (0 of 0) | 8.68 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2945 scoreable signals (need 30)
- PASS **hit rate**: 81%, 95% interval 80% to 82% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 2523 of 3292 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 6.76 (95% interval 6.02 to 7.59) over a baseline of 9.5%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 6.7% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 59.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-10-20: before 80% (1652 of 2061), after 83% (734 of 884)

## Leakage
- Signals with any linked tender: 3292. Tender on or before the signal (and none after): 219. Same procedure as the signal: 0. Share not ahead: 6.7%.
- Hits inside 7 days: 294 (12%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 3292; already in a notice on or before the signal date: 2523; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2023-10-20: before 80% (1652 of 2061), after 83% (734 of 884). Holds.

## Organisations
- 1063 organisations in the signals, 991 found as buyers in the corpus (911 exact name, 60 by name inside name, 20 by key words, 0 by national id); 72 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2019-10-05: World Bank project P124905 (Nigeria), Engagement of  Design and Supervision of Engineering Firm | NG-KATSINA NEWMAP-68373-CS-QCBS (P124905). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00078468)  
  **Predicted** If a World Bank project publishes a request for expressions of interest for a works supervision consultant, expect an invitation for bids for civil works quoting the same project ID within 365 days. Window closes 2020-10-04.  
  **Happened** 2019-10-23, 18 days later: World Bank project P124905 (Nigeria), GIS Survey of the state to map erosion sites and watershed delineation. [OP00079258](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00079258)
- **Saw** 2020-09-22: World Bank project P173798 (?), Construction supervision of National Emergency Treatment Center and construction of National public health laboratory and training center (local firm) | GM-MOH-195887-CS-CQS (P173798). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00097210)  
  **Predicted** If a World Bank project publishes a request for expressions of interest for a works supervision consultant, expect an invitation for bids for civil works quoting the same project ID within 365 days. Window closes 2021-09-22.  
  **Happened** 2021-05-18, 238 days later: World Bank project P173798 (Gambia, The), Construction of the National Emergency Treatment Centre Intensive Care Unit, National Emergency Observation and Treatment Centre, National Public Health Laboratory and Training Centre, National Blood Transfusion Centre, and Conference Centre. [OP00129628](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00129628)
- **Saw** 2021-01-28: World Bank project P173911 (?), Consulting Services for Design Review and Supervision of Repair Works to be implemented under Emergency Covid-19 Response Project | COVID19-CS-RFP-03 (P173911). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00114572)  
  **Predicted** If a World Bank project publishes a request for expressions of interest for a works supervision consultant, expect an invitation for bids for civil works quoting the same project ID within 365 days. Window closes 2022-01-28.  
  **Happened** 2021-02-02, 5 days later: World Bank project P173911 (Georgia), procurement of the IT Equipment. [OP00115194](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00115194)
- **Saw** 2021-08-02: World Bank project P167916 (Eastern and Southern Africa), Establish the Africa CDC Regional Integrated Surveillance and Laboratory Network (RISLNET) in Southern Africa | ET-AUC-225259-CS-QCBS (P167916). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00138511)  
  **Predicted** If a World Bank project publishes a request for expressions of interest for a works supervision consultant, expect an invitation for bids for civil works quoting the same project ID within 365 days. Window closes 2022-08-02.  
  **Happened** 2021-09-30, 59 days later: World Bank project P167916 (Eastern and Southern Africa), Supply install and provide implementation technical service for the Africa CDC Electronic Information Access Platform. [OP00148549](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00148549)
- **Saw** 2023-07-20: World Bank project P155759 (Tanzania), Individual Consultant- Clerk of Works (CoWs) for supervision of construction of Integrated Justice Centre (IJC) in Tanga. | TZ-JUDICIARY TZ-364604-CS-INDV (P155759). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00237625)  
  **Predicted** If a World Bank project publishes a request for expressions of interest for a works supervision consultant, expect an invitation for bids for civil works quoting the same project ID within 365 days. Window closes 2024-07-19.  
  **Happened** 2023-12-04, 137 days later: World Bank project P155759 (Tanzania), Construction of Integrated Justice Centers (IJCs) in Three Selected Locations of Pemba, Lindi and Singida-Three Lots. [OP00261118](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00261118)

Signals with no tender (false alarms): 2025-11-26 World Bank project P505856 (Seychelles) (P505856); 2023-04-13 World Bank project P161915 (Turkiye) (P161915); 2020-04-27 World Bank project P163876 (Cambodia) (P163876).

Corpus: 4,720,359 notices (2,120,847 calls), 2005-08-30 to 2026-11-27; plus lab/corpus_extra/w4df-wb-notices.jsonl (46431 tenders). Thresholds: lab/bench.py, top of file.

# PROVEN: World Bank: appraisal document at board approval, then the first tender

**Idea.** When the board approves a project its appraisal document is published; the first tender quoting the project number comes about 14 months later.
**Rule.** If the project appraisal document of a World Bank investment project is disclosed, expect an invitation for bids for works, goods or non-consulting services quoting the project ID within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** World Bank Documents and Reports API (v3)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 2074 in the file, 1861 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 50%: 933 of 1861 (95% interval 48% to 52%) |
| Baseline 1: same organisations, random days away from the signal's own window | 16% (organisation level; after the signal: 65%; n=1589) |
| Baseline 2: matched organisations without the signal | 25% (1712 control organisations) |
| Same organisations, same length of time just before the signal | 11% |
| Lift over random days | 4.09 (95% interval 3.63 to 4.60) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 2.55 (95% interval 2.32 to 2.81) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 101 of 1552 codes ever seen in a notice |
| Lead time (signal to tender) | median 403.0 days; middle half 252.0 to 540.0; 98% at least 30 days ahead (n=933) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the first tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 2036 | 22% (452) | n/a (0 of 0) | 1.99 |
| balanced | 730 | 1861 | 50% (933) | n/a (0 of 0) | 4.09 |
| wide | 1095 | 1674 | 65% (1088) | n/a (0 of 0) | 6.08 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1861 scoreable signals (need 30)
- PASS **hit rate**: 50%, 95% interval 48% to 52% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 101 of 1552 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 4.09 (95% interval 3.63 to 4.60) over a baseline of 16%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 1.4% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 403.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-03-31: before 47% (616 of 1306), after 57% (317 of 555)

## Leakage
- Signals with any linked tender: 1552. Tender on or before the signal (and none after): 21. Same procedure as the signal: 0. Share not ahead: 1.4%.
- Hits inside 7 days: 2 (0.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 1552; already in a notice on or before the signal date: 101; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2022-03-31: before 47% (616 of 1306), after 57% (317 of 555). Holds.

## Organisations
- 2074 organisations in the signals, 1719 found as buyers in the corpus (1552 exact name, 0 by name inside name, 167 by key words, 0 by national id); 355 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2016-11-11: World Bank project P155412 (Kyrgyz Republic), Project appraisal document: Kyrgyz Republic - Integrated Dairy Productivity Improvement Project (P155412). [source](http://documents.worldbank.org/curated/en/322871478872300641)  
  **Predicted** If the project appraisal document of a World Bank investment project is disclosed, expect an invitation for bids for works, goods or non-consulting services quoting the project ID within 730 days. Window closes 2018-11-11.  
  **Happened** 2018-08-16, 643 days later: World Bank project P155412 (Kyrgyz Republic), 2 vehicles for ABCC office in Karakol. [OP00057013](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00057013)
- **Saw** 2017-01-26: World Bank project P155087 (Papua New Guinea), Project appraisal document: Papua New Guinea - Water Supply and Sanitation Development Project (P155087). [source](http://documents.worldbank.org/curated/en/591931485443649141)  
  **Predicted** If the project appraisal document of a World Bank investment project is disclosed, expect an invitation for bids for works, goods or non-consulting services quoting the project ID within 730 days. Window closes 2019-01-26.  
  **Happened** 2018-03-05, 403 days later: World Bank project P155087 (Papua New Guinea), Civil Works Contract - Water Supply System Bialla. [OP00050205](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00050205)
- **Saw** 2019-01-14: World Bank project P166978 (Afghanistan), Project appraisal document: Afghanistan - Tackling Afghanistan’s Government HRM and Institutional Reforms (TAGHIR) Project (P166978). [source](http://documents.worldbank.org/curated/en/542361547566412383)  
  **Predicted** If the project appraisal document of a World Bank investment project is disclosed, expect an invitation for bids for works, goods or non-consulting services quoting the project ID within 730 days. Window closes 2021-01-13.  
  **Happened** 2019-09-23, 252 days later: World Bank project P166978 (Afghanistan), Procurement of IT equipment's (Laptop computers, All in One Computers, USP for Power control and Pro Scanner ) - for HRMIS directorate- through TAGHIR project. [OP00077847](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00077847)
- **Saw** 2022-03-28: World Bank project P175828 (Cabo Verde), Project appraisal document: Cabo Verde - Human Capital Project (P175828). [source](http://documents.worldbank.org/curated/en/944451648477668043)  
  **Predicted** If the project appraisal document of a World Bank investment project is disclosed, expect an invitation for bids for works, goods or non-consulting services quoting the project ID within 730 days. Window closes 2024-03-27.  
  **Happened** 2022-08-10, 135 days later: World Bank project P175828 (Cabo Verde), Technical assistance for the elaboration/editing of textbooks and interactive resources associated with all 9th grade secondary school. [OP00190816](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00190816)
- **Saw** 2024-05-16: World Bank project P180409 (Bosnia and Herzegovina), Project appraisal document: Bosnia and Herzegovina - Geospatial Infrastructure and Valuation Enhancement Project
 (P180409). [source](http://documents.worldbank.org/curated/en/099042924080535731)  
  **Predicted** If the project appraisal document of a World Bank investment project is disclosed, expect an invitation for bids for works, goods or non-consulting services quoting the project ID within 730 days. Window closes 2026-05-16.  
  **Happened** 2025-11-07, 540 days later: World Bank project P180409 (Bosnia and Herzegovina), Harmonization data on cadastre. [OP00407377](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00407377)

Signals with no tender (false alarms): 2023-12-06 World Bank project P179365 (Brazil) (P179365); 2021-05-27 World Bank project P174328 (Honduras) (P174328); 2018-07-30 World Bank project P157734 (Cameroon) (P157734).

Corpus: 4,720,359 notices (2,120,847 calls), 2005-08-30 to 2026-11-27; plus lab/corpus_extra/w4df-wb-notices.jsonl (46431 tenders). Thresholds: lab/bench.py, top of file.

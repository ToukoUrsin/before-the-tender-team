# PROVEN: World Bank: first procurement plan of a project, then the first goods tender

**Idea.** A project files its first procurement plan around board approval; the first invitation for bids for goods quoting the project number follows.
**Rule.** If the first procurement plan document of a World Bank project is disclosed, expect an invitation for bids for goods quoting the project ID within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** World Bank Documents and Reports API (v3), procurement plans

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 3684 in the file, 3327 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 23%: 777 of 3327 (95% interval 22% to 25%) |
| Baseline 1: same organisations, random days away from the signal's own window | 25% (organisation level; after the signal: 53%; n=2627) |
| Baseline 2: matched organisations without the signal | 20% (184 control organisations) |
| Same organisations, same length of time just before the signal | 20% |
| Lift over random days | 2.15 (95% interval 1.99 to 2.32) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 2.13 (95% interval 1.82 to 2.49) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 50 of 1907 codes ever seen in a notice |
| Lead time (signal to tender) | median 183.0 days; middle half 87.0 to 264.0; 90% at least 30 days ahead (n=777) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the first goods tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 3508 | 12% (411) | n/a (0 of 0) | 1.72 |
| balanced | 365 | 3327 | 23% (777) | n/a (0 of 0) | 2.15 |
| wide | 730 | 3038 | 38% (1142) | n/a (0 of 0) | 2.71 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3327 scoreable signals (need 30)
- PASS **hit rate**: 23%, 95% interval 22% to 25% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 50 of 1907 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.15 (95% interval 1.99 to 2.32) over a baseline of 25%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 1.2% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 183.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-03-26: before 21% (489 of 2329), after 29% (288 of 998)

## Leakage
- Signals with any linked tender: 1907. Tender on or before the signal (and none after): 23. Same procedure as the signal: 0. Share not ahead: 1.2%.
- Hits inside 7 days: 21 (2.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 1907; already in a notice on or before the signal date: 50; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2022-03-26: before 21% (489 of 2329), after 29% (288 of 998). Holds.

## Organisations
- 3684 organisations in the signals, 2726 found as buyers in the corpus (1906 exact name, 0 by name inside name, 820 by key words, 0 by national id); 958 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2020-09-15: World Bank project P173916 (North Macedonia), First procurement plan document of the project: North Macedonia - EUROPE AND CENTRAL ASIA- P173916- North Macedonia Emergency COVID-19 Response Project - Procurement Plan | board approval not given | World Bank sector: not given (P173916). [source](https://documents.worldbank.org/curated/en/816331600170465148)  
  **Predicted** If the first procurement plan document of a World Bank project is disclosed, expect an invitation for bids for goods quoting the project ID within 365 days. Window closes 2021-09-15.  
  **Happened** 2020-10-14, 29 days later: World Bank project P173916 (North Macedonia), Procurement of the modular prefabricated containers. [OP00099866](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00099866)
- **Saw** 2021-01-29: World Bank project P167814 (Kenya), First procurement plan document of the project: Kenya - AFRICA EAST- P167814- Second Kenya Informal Settlements Improvement Project - Procurement Plan | board approval 2020-08-07 | World Bank sector: Social Protection (P167814). [source](https://documents.worldbank.org/curated/en/548271611908933443)  
  **Predicted** If the first procurement plan document of a World Bank project is disclosed, expect an invitation for bids for goods quoting the project ID within 365 days. Window closes 2022-01-29.  
  **Happened** 2021-12-20, 325 days later: World Bank project P167814 (Kenya), Supply and Delivery of KISIP 2 Project Vehicles  Six (6) Double Cab Pick-up, 4X4, LWB 2700-3200cc Diesel with Rear Fiberglass Pick-up Body and One (1) Microbus, Diesel, 14 Seater. [OP00158809](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00158809)
- **Saw** 2021-06-08: World Bank project P172705 (Liberia), First procurement plan document of the project: Liberia - AFRICA WEST- P172705- Liberia Learning Foundations Project - Procurement Plan | board approval not given | World Bank sector: not given (P172705). [source](https://documents.worldbank.org/curated/en/877211623157778060)  
  **Predicted** If the first procurement plan document of a World Bank project is disclosed, expect an invitation for bids for goods quoting the project ID within 365 days. Window closes 2022-06-08.  
  **Happened** 2021-12-08, 183 days later: World Bank project P172705 (Liberia), Printing of Students’ Workbook and Teachers Guild. [OP00157476](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00157476)
- **Saw** 2023-08-08: World Bank project P179024 (Kyrgyz Republic), First procurement plan document of the project: Kyrgyz Republic - EUROPE AND CENTRAL ASIA- P179024- Strengthening Social Assistance and Labor Market Programs Project - Procurement Plan | board approval 2022-09-06 | World Bank sector: Social Protection (P179024). [source](https://documents.worldbank.org/curated/en/099080823044557050)  
  **Predicted** If the first procurement plan document of a World Bank project is disclosed, expect an invitation for bids for goods quoting the project ID within 365 days. Window closes 2024-08-07.  
  **Happened** 2023-11-03, 87 days later: World Bank project P179024 (Kyrgyz Republic), Acquisition of computer  equipment. [OP00251041](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00251041)
- **Saw** 2025-05-21: World Bank project P509601 (Niger), First procurement plan document of the project: Niger - WESTERN AND CENTRAL AFRICA- P509601- Food Security and Emergency Access to Essential  Services Project - Procurement Plan | board approval not given | World Bank sector: not given (P509601). [source](https://documents.worldbank.org/curated/en/099052125153518496)  
  **Predicted** If the first procurement plan document of a World Bank project is disclosed, expect an invitation for bids for goods quoting the project ID within 365 days. Window closes 2026-05-21.  
  **Happened** 2026-02-09, 264 days later: World Bank project P509601 (Niger), Achats de pour la Céréales période soudure 2026 - B. [OP00425316](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00425316)

Signals with no tender (false alarms): 2016-01-24 World Bank project P126848 (Eastern and Southern Africa) (P126848); 2018-05-16 World Bank project P154948 (Indonesia) (P154948); 2021-06-25 World Bank project P175325 (Senegal) (P175325).

Corpus: 4,720,359 notices (2,120,847 calls), 2011-01-07 to 2026-11-27; plus lab/corpus_extra/w4df-wb-goods-notices.jsonl (18280 tenders). Thresholds: lab/bench.py, top of file.

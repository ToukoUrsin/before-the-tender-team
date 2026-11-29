# PROVEN: World Bank: appraisal document at board approval, then the first goods tender

**Idea.** When the board approves a project its appraisal document is published; the first goods tender quoting the project number comes about 14 months later.
**Rule.** If the project appraisal document of a World Bank investment project is disclosed, expect an invitation for bids for goods quoting the project ID within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** World Bank Documents and Reports API (v3)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 2074 in the file, 1861 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 39%: 717 of 1861 (95% interval 36% to 41%) |
| Baseline 1: same organisations, random days away from the signal's own window | 26% (organisation level; after the signal: 65%; n=1615) |
| Baseline 2: matched organisations without the signal | 40% (447 control organisations) |
| Same organisations, same length of time just before the signal | 20% |
| Lift over random days | 2.50 (95% interval 2.28 to 2.73) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.60 (95% interval 1.43 to 1.80) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 47 of 1293 codes ever seen in a notice |
| Lead time (signal to tender) | median 418.0 days; middle half 284.0 to 555.0; 99% at least 30 days ahead (n=717) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the first goods tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 2036 | 15% (312) | n/a (0 of 0) | 1.50 |
| balanced | 730 | 1861 | 39% (717) | n/a (0 of 0) | 2.50 |
| wide | 1095 | 1674 | 52% (869) | n/a (0 of 0) | 3.31 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1861 scoreable signals (need 30)
- PASS **hit rate**: 39%, 95% interval 36% to 41% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 47 of 1293 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.50 (95% interval 2.28 to 2.73) over a baseline of 26%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 1.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 418.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-03-31: before 36% (467 of 1306), after 45% (250 of 555)

## Leakage
- Signals with any linked tender: 1293. Tender on or before the signal (and none after): 14. Same procedure as the signal: 0. Share not ahead: 1.1%.
- Hits inside 7 days: 2 (0.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 1293; already in a notice on or before the signal date: 47; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2022-03-31: before 36% (467 of 1306), after 45% (250 of 555). Holds.

## Organisations
- 2074 organisations in the signals, 1759 found as buyers in the corpus (1292 exact name, 0 by name inside name, 467 by key words, 0 by national id); 315 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2019-04-21: World Bank project P164941 (Tonga), Project appraisal document: Tonga - Pathway to Sustainable Oceans Project (P164941). [source](http://documents.worldbank.org/curated/en/309511555812077778)  
  **Predicted** If the project appraisal document of a World Bank investment project is disclosed, expect an invitation for bids for goods quoting the project ID within 730 days. Window closes 2021-04-20.  
  **Happened** 2021-02-11, 662 days later: World Bank project P164941 (Tonga), Diving gear (8 sets) and Air compressors. [OP00116717](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00116717)
- **Saw** 2019-07-05: World Bank project P162599 (Benin), Project appraisal document: Benin - Digital Rural Transformation Project (P162599). [source](http://documents.worldbank.org/curated/en/237141562292095592)  
  **Predicted** If the project appraisal document of a World Bank investment project is disclosed, expect an invitation for bids for goods quoting the project ID within 730 days. Window closes 2021-07-04.  
  **Happened** 2021-01-10, 555 days later: World Bank project P162599 (Benin), Fourniture et installation d'un groupe électrogène 10 KVA pour l'UCP du Projet PITN2R. [OP00112105](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00112105)
- **Saw** 2021-06-02: World Bank project P162916 (Mauritania), Project appraisal document: Mauritania - Youth Employability Project (P162916). [source](http://documents.worldbank.org/curated/en/365461622654056023)  
  **Predicted** If the project appraisal document of a World Bank investment project is disclosed, expect an invitation for bids for goods quoting the project ID within 730 days. Window closes 2023-06-02.  
  **Happened** 2021-11-05, 156 days later: World Bank project P162916 (Mauritania), Acquisition matériels informatiques pour le Projet PEJ. [OP00153312](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00153312)
- **Saw** 2021-06-12: World Bank project P174546 (Eastern and Southern Africa), Project appraisal document: Eastern Africa - Emergency Locust Response Project (P174546). [source](http://documents.worldbank.org/curated/en/275441623463284157)  
  **Predicted** If the project appraisal document of a World Bank investment project is disclosed, expect an invitation for bids for goods quoting the project ID within 730 days. Window closes 2023-06-12.  
  **Happened** 2022-08-04, 418 days later: World Bank project P174546 (Eastern and Southern Africa), Supply of laptops (10), desktop (2), photocopier/printer (1) Camera (1), UPS backup. [OP00190069](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00190069)
- **Saw** 2024-03-01: World Bank project P174171 (Lesotho), Project appraisal document: Lesotho - Public Sector Foundations for Service Delivery Project (P174171). [source](http://documents.worldbank.org/curated/en/099012624174578070)  
  **Predicted** If the project appraisal document of a World Bank investment project is disclosed, expect an invitation for bids for goods quoting the project ID within 730 days. Window closes 2026-03-01.  
  **Happened** 2024-12-10, 284 days later: World Bank project P174171 (Lesotho), Purchase of computer hardware and other equipment to support implementation of Human Resources Management Information System (HRMIS). [OP00327665](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00327665)

Signals with no tender (false alarms): 2023-12-06 World Bank project P179365 (Brazil) (P179365); 2021-06-25 World Bank project P175616 (Latin America) (P175616); 2018-09-21 World Bank project P164536 (Madagascar) (P164536).

Corpus: 4,720,359 notices (2,120,847 calls), 2011-01-07 to 2026-11-27; plus lab/corpus_extra/w4df-wb-goods-notices.jsonl (18280 tenders). Thresholds: lab/bench.py, top of file.

# PROVEN: World Bank: health project approved, then the first medical or laboratory goods tender

**Idea.** A health project approved by the board buys medical and laboratory equipment; the tender quotes the project ID.
**Rule.** If the appraisal document of a World Bank health-sector project is disclosed, expect an invitation for bids for medical or laboratory goods quoting the project ID within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** World Bank Documents and Reports API (v3)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 149 in the file, 149 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 19%: 28 of 149 (95% interval 13% to 26%) |
| Baseline 1: same organisations, random days away from the signal's own window | 31% (organisation level; after the signal: 46%; n=133) |
| Baseline 2: matched organisations without the signal | 24% (148 control organisations) |
| Same organisations, same length of time just before the signal | 20% |
| Lift over random days | 1.48 (95% interval 1.08 to 2.02) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.53 (95% interval 0.86 to 2.73) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 2 of 81 codes ever seen in a notice |
| Lead time (signal to tender) | median 527.5 days; middle half 354.8 to 602.2; 96% at least 30 days ahead (n=28) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the first medical or laboratory goods tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 149 | 5.4% (8) | n/a (0 of 0) | 0.83 |
| balanced | 730 | 149 | 19% (28) | n/a (0 of 0) | 1.48 |
| wide | 1095 | 148 | 32% (48) | n/a (0 of 0) | 2.13 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 149 scoreable signals (need 30)
- PASS **hit rate**: 19%, 95% interval 13% to 26% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 2 of 81 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.48 (95% interval 1.08 to 2.02) over a baseline of 31%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 1.2% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 527.5 days (need 30)
- PASS **holds after the cut date**: cut 2021-07-02: before 20% (21 of 105), after 16% (7 of 44)

## Leakage
- Signals with any linked tender: 81. Tender on or before the signal (and none after): 1. Same procedure as the signal: 0. Share not ahead: 1.2%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 81; already in a notice on or before the signal date: 2; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2021-07-02: before 20% (21 of 105), after 16% (7 of 44). Holds.

## Organisations
- 149 organisations in the signals, 133 found as buyers in the corpus (81 exact name, 0 by name inside name, 52 by key words, 0 by national id); 16 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2018-04-28: World Bank project P163140 (Guinea), Project appraisal document: Guinea - Health Service and Capacity Strengthening Project (P163140). [source](http://documents.worldbank.org/curated/en/784191524880922883)  
  **Predicted** If the appraisal document of a World Bank health-sector project is disclosed, expect an invitation for bids for medical or laboratory goods quoting the project ID within 730 days. Window closes 2020-04-27.  
  **Happened** 2020-03-24, 696 days later: World Bank project P163140 (Guinea), Acquisition d’équipements de gestion des déchets bio-médicaux (80 incinérateurs) en faveur des structures sanitaires de la zone du Projet (Kankan et Kindia). [OP00086321](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00086321)
- **Saw** 2018-09-30: World Bank project P164953 (Central African Republic), Project appraisal document: Central African Republic - Health System Support and Strengthening Project (P164953). [source](http://documents.worldbank.org/curated/en/447171538278262488)  
  **Predicted** If the appraisal document of a World Bank health-sector project is disclosed, expect an invitation for bids for medical or laboratory goods quoting the project ID within 730 days. Window closes 2020-09-29.  
  **Happened** 2019-09-19, 354 days later: World Bank project P164953 (Central African Republic), Ambulances- achat de 06 ambulances pour les hopitaux. [OP00077735](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00077735)
- **Saw** 2019-09-30: World Bank project P162042 (Senegal), Project appraisal document: Senegal - Investing in Maternal, Child, and Adolescent Health Project (P162042). [source](http://documents.worldbank.org/curated/en/469001569808857911)  
  **Predicted** If the appraisal document of a World Bank health-sector project is disclosed, expect an invitation for bids for medical or laboratory goods quoting the project ID within 730 days. Window closes 2021-09-29.  
  **Happened** 2021-02-25, 514 days later: World Bank project P162042 (Senegal), Acquisition d'intrants pour le contrôle qualité des médicaments.. [OP00118743](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00118743)
- **Saw** 2022-07-29: World Bank project P178587 (Lebanon), Project appraisal document: Lebanon - Strengthening Lebanon's COVID-19 Response under the COVID-19 Strategic Preparedness and Response Program (SPRP) (P178587). [source](http://documents.worldbank.org/curated/en/099410007282239961)  
  **Predicted** If the appraisal document of a World Bank health-sector project is disclosed, expect an invitation for bids for medical or laboratory goods quoting the project ID within 730 days. Window closes 2024-07-28.  
  **Happened** 2024-03-22, 602 days later: World Bank project P178587 (Lebanon), Proc. of Oxygen Installments, Helium for MRI, CT Scan Detector. [OP00280865](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00280865)
- **Saw** 2023-08-30: World Bank project P171144 (Bangladesh), Project appraisal document: Bangladesh - Urban Health, Nutrition, and Population Project (P171144). [source](http://documents.worldbank.org/curated/en/099081123164518456)  
  **Predicted** If the appraisal document of a World Bank health-sector project is disclosed, expect an invitation for bids for medical or laboratory goods quoting the project ID within 730 days. Window closes 2025-08-29.  
  **Happened** 2024-01-30, 153 days later: World Bank project P171144 (Bangladesh), Medicine for Urban Health Facilities. [OP00270735](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00270735)

Signals with no tender (false alarms): 2023-12-06 World Bank project P180349 (Dominican Republic) (P180349); 2021-06-07 World Bank project P175884 (Mozambique) (P175884); 2020-04-03 World Bank project P171648 (Bangladesh) (P171648).

Corpus: 4,720,359 notices (2,120,847 calls), 2013-08-08 to 2026-11-26; plus lab/corpus_extra/w4df-wb-medlab-goods-notices.jsonl (1731 tenders). Thresholds: lab/bench.py, top of file.

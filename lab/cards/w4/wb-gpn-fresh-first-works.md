# PROVEN: World Bank: general procurement notice, then the first works tender (projects with no earlier tender)

**Idea.** A project announces in one general notice that it will buy works and goods; the first works tender quoting the project number follows within a year or two.
**Rule.** If a World Bank project that has not yet published any invitation for bids on the bank site publishes its general procurement notice, expect an invitation for bids for civil works quoting the project ID within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** World Bank procurement notices API

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1596 in the file, 1295 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 24%: 317 of 1295 (95% interval 22% to 27%) |
| Baseline 1: same organisations, random days away from the signal's own window | 36% (organisation level; after the signal: 71%; n=1132) |
| Baseline 2: matched organisations without the signal | 41% (227 control organisations) |
| Same organisations, same length of time just before the signal | 36% |
| Lift over random days | 1.97 (95% interval 1.81 to 2.15) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.50 (95% interval 1.20 to 1.87) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 605 codes ever seen in a notice |
| Lead time (signal to tender) | median 342.0 days; middle half 193.0 to 521.0; 96% at least 30 days ahead (n=317) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the first works tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 1446 | 13% (191) | n/a (0 of 0) | 1.64 |
| balanced | 730 | 1295 | 24% (317) | n/a (0 of 0) | 1.97 |
| wide | 1095 | 1190 | 33% (391) | n/a (0 of 0) | 2.22 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1295 scoreable signals (need 30)
- PASS **hit rate**: 24%, 95% interval 22% to 27% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 605 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.97 (95% interval 1.81 to 2.15) over a baseline of 36%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 342.0 days (need 30)
- PASS **holds after the cut date**: cut 2021-11-05: before 23% (208 of 906), after 28% (109 of 389)

## Leakage
- Signals with any linked tender: 605. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (0.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 605; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2021-11-05: before 23% (208 of 906), after 28% (109 of 389). Holds.

## Organisations
- 1596 organisations in the signals, 1378 found as buyers in the corpus (604 exact name, 0 by name inside name, 774 by key words, 0 by national id); 218 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2018-05-25: World Bank project P163239 (Albania), General procurement notice: Regional and Local Roads Connectivity (P163239). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00053430)  
  **Predicted** If a World Bank project that has not yet published any invitation for bids on the bank site publishes its general procurement notice, expect an invitation for bids for civil works quoting the project ID within 730 days. Window closes 2020-05-24.  
  **Happened** 2018-12-04, 193 days later: World Bank project P163239 (Albania), Reconstruction of the road "Pogradec-Tushemisht". [OP00062390](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00062390)
- **Saw** 2019-10-17: World Bank project P164336 (Ethiopia), General procurement notice: Lowlands Livelihood Resilience Project (P164336). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00079012)  
  **Predicted** If a World Bank project that has not yet published any invitation for bids on the bank site publishes its general procurement notice, expect an invitation for bids for civil works quoting the project ID within 730 days. Window closes 2021-10-16.  
  **Happened** 2021-03-21, 521 days later: World Bank project P164336 (Ethiopia), Akula Junction-Udek Kebele Rural Road Upgrading Project (DC-2). [OP00121814](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00121814)
- **Saw** 2019-12-20: World Bank project P164260 (Belarus), General procurement notice: Belarus Utility Efficiency and Quality Improvement Project (P164260). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00082105)  
  **Predicted** If a World Bank project that has not yet published any invitation for bids on the bank site publishes its general procurement notice, expect an invitation for bids for civil works quoting the project ID within 730 days. Window closes 2021-12-19.  
  **Happened** 2020-03-13, 84 days later: World Bank project P164260 (Belarus), Reconstruction of water intake in the village of Galevo, Pinsk Raion. [OP00085864](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00085864)
- **Saw** 2022-08-24: World Bank project P176517 (Eastern and Southern Africa), General procurement notice: De-risking, inclusion and value enhancement of pastoral economies in the Horn of Africa (P176517). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00187340)  
  **Predicted** If a World Bank project that has not yet published any invitation for bids on the bank site publishes its general procurement notice, expect an invitation for bids for civil works quoting the project ID within 730 days. Window closes 2024-08-23.  
  **Happened** 2024-05-16, 631 days later: World Bank project P176517 (Eastern and Southern Africa), Construction of 7 Livestock Collection Center and Fodder Market Shade (3 in Oromia, 3 in Somali and 1 in Southwest Ethiopia). [OP00290159](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00290159)
- **Saw** 2023-06-01: World Bank project P168847 (Mauritania), General procurement notice: Mauritania Agriculture Development and Innovation Support Project (P168847). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00230287)  
  **Predicted** If a World Bank project that has not yet published any invitation for bids on the bank site publishes its general procurement notice, expect an invitation for bids for civil works quoting the project ID within 730 days. Window closes 2025-05-31.  
  **Happened** 2024-05-08, 342 days later: World Bank project P168847 (Mauritania), Réalisation en trois (03) lots de protections contre la divagation des animaux d’une superficie de 300 ha en clôture grillagés (42 km) des cultures hors  barrages. [OP00288437](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00288437)

Signals with no tender (false alarms): 2024-11-20 World Bank project P179210 (Caribbean) (P179210); 2021-05-19 World Bank project P175268 (Guyana) (P175268); 2018-04-30 World Bank project P157489 (Serbia) (P157489).

Corpus: 4,720,359 notices (2,120,847 calls), 2011-03-03 to 2026-11-27; plus lab/corpus_extra/w4df-wb-works-notices.jsonl (16562 tenders). Thresholds: lab/bench.py, top of file.

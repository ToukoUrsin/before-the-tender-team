# DEAD: England: NHS trusts whose high-risk backlog jumped against the previous ERIC edition, then any works or design tender

**Idea.** A trust whose high-risk repair backlog rose sharply from one annual estates return to the next should tender works in the following year.
**Rule.** If a trust's high-risk backlog rose by at least GBP 5 million and at least 50% against the previous annual estates return, expect a works, building-services or design tender (CPV 45, 71, 5070, 5071) from the trust within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** NHS England, Estates Returns Information Collection (ERIC), site-level CSV of each annual edition

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.12, interval 0.85 to 1.48, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 202 in the file, 151 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 42%: 63 of 151 (95% interval 34% to 50%) |
| Baseline 1: same organisations, random days away from the signal's own window | 37% (organisation level; after the signal: 42%; n=151) |
| Baseline 2: matched organisations without the signal | 32% (97 control organisations) |
| Same organisations, same length of time just before the signal | 38% |
| Lift over random days | 1.12 (95% interval 0.85 to 1.48) |
| Lift over matched organisations | 1.30 (95% interval 0.96 to 1.75) |
| Lead time (signal to tender) | median 132.0 days; middle half 55.0 to 220.5; 86% at least 30 days ahead (n=63) |
| Real tenders in scope | 1509; caught 258 (17%); missed 1251 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how large the rise must be (0.5 = doubled, 0.25 = +50%, 0 = any rise of GBP 5 million)
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0.5 | 126 | 44% (55) | 16% (239 of 1509) | 1.17 |
| balanced | 0.25 | 151 | 42% (63) | 17% (258 of 1509) | 1.12 |
| wide | 0.0 | 179 | 42% (75) | 19% (286 of 1509) | 1.15 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 151 scoreable signals (need 30)
- PASS **hit rate**: 42%, 95% interval 34% to 50% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.12 (95% interval 0.85 to 1.48) over a baseline of 37%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.30 (95% interval 0.96 to 1.75) over a baseline of 32%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 132.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-12-14: before 40% (43 of 107), after 45% (20 of 44)

## Leakage
- Signals with any linked tender: 80. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (1.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-12-14: before 40% (43 of 107), after 45% (20 of 44). Holds.

## Organisations
- 108 organisations in the signals, 108 found as buyers in the corpus (108 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2017-09-27: Kettering General Hospital NHS Foundation Trust, Trust total high risk backlog GBP 56,000,000 over 1 sites (ERIC 2016-17); previous edition GBP 4,558,000 (ERIC-2016-17-RNQ). [source](https://digital.nhs.uk/data-and-information/publications/statistical/estates-returns-information-collection/estates-return-information-collection-2016-17)  
  **Predicted** If a trust's high-risk backlog rose by at least GBP 5 million and at least 50% against the previous annual estates return, expect a works, building-services or design tender (CPV 45, 71, 5070, 5071) from the trust within 365 days. Window closes 2018-09-27.  
  **Happened** 2017-10-23, 26 days later: Kettering General Hospital, Thermal Insulation. [cf:a0c08524-8e25-4a30-b7f0-a0241ac8edee](https://www.contractsfinder.service.gov.uk/Notice/a0c08524-8e25-4a30-b7f0-a0241ac8edee)
- **Saw** 2021-10-14: James Paget University Hospitals NHS Foundation Trust, Trust total high risk backlog GBP 15,485,421 over 2 sites (ERIC 2020-21); previous edition GBP 1,858,982 (ERIC-2020-21-RGP). [source](https://digital.nhs.uk/data-and-information/publications/statistical/estates-returns-information-collection/england-2020-21)  
  **Predicted** If a trust's high-risk backlog rose by at least GBP 5 million and at least 50% against the previous annual estates return, expect a works, building-services or design tender (CPV 45, 71, 5070, 5071) from the trust within 365 days. Window closes 2022-10-14.  
  **Happened** 2022-07-27, 286 days later: James Paget University Hospitals NHS Foundation Trust, Lift Replacement/Refurbishment. [cf:e8311625-2d6c-4287-933b-56bd2b0621dd](https://www.contractsfinder.service.gov.uk/Notice/e8311625-2d6c-4287-933b-56bd2b0621dd)
- **Saw** 2022-10-13: The Newcastle Upon Tyne Hospitals NHS Foundation Trust, Trust total high risk backlog GBP 43,744,131 over 17 sites (ERIC 2021-22); previous edition GBP 15,488,658 (ERIC-2021-22-RTD). [source](https://digital.nhs.uk/data-and-information/publications/statistical/estates-returns-information-collection/england-2021-22)  
  **Predicted** If a trust's high-risk backlog rose by at least GBP 5 million and at least 50% against the previous annual estates return, expect a works, building-services or design tender (CPV 45, 71, 5070, 5071) from the trust within 365 days. Window closes 2023-10-13.  
  **Happened** 2023-02-22, 132 days later: The Newcastle upon Tyne Hospitals NHS Foundation Trust, Provision of Passive Fire Protection Works: Phase 2. [fts:005308-2023](https://www.find-tender.service.gov.uk/Notice/005308-2023)
- **Saw** 2024-12-19: Hull University Teaching Hospitals NHS Trust, Trust total high risk backlog GBP 15,123,474 over 5 sites (ERIC 2023-24); previous edition GBP 6,286,647 (ERIC-2023-24-RWA). [source](https://digital.nhs.uk/data-and-information/publications/statistical/estates-returns-information-collection/summary-page-and-dataset-for-eric-2023-24)  
  **Predicted** If a trust's high-risk backlog rose by at least GBP 5 million and at least 50% against the previous annual estates return, expect a works, building-services or design tender (CPV 45, 71, 5070, 5071) from the trust within 365 days. Window closes 2025-12-19.  
  **Happened** 2025-02-11, 54 days later: Hull University Teaching Hospitals NHS Trust, Management of UK Emissions Trading Scheme (UK ETS). [cf:f83b0a0f-bad3-48ba-9fb8-acff2c6cd29b](https://www.contractsfinder.service.gov.uk/Notice/f83b0a0f-bad3-48ba-9fb8-acff2c6cd29b)
- **Saw** 2024-12-19: Epsom And St Helier University Hospitals NHS Trust, Trust total high risk backlog GBP 69,576,200 over 2 sites (ERIC 2023-24); previous edition GBP 3,151,183 (ERIC-2023-24-RVR). [source](https://digital.nhs.uk/data-and-information/publications/statistical/estates-returns-information-collection/summary-page-and-dataset-for-eric-2023-24)  
  **Predicted** If a trust's high-risk backlog rose by at least GBP 5 million and at least 50% against the previous annual estates return, expect a works, building-services or design tender (CPV 45, 71, 5070, 5071) from the trust within 365 days. Window closes 2025-12-19.  
  **Happened** 2025-07-23, 216 days later: Epsom & St Helier University Hospitals NHS Trust, CA16240 - R5959 - E BLOCK FABRIC WORKS. [cf:9fac9b20-0e1c-4a27-94a2-ea3fb1bfcf22](https://www.contractsfinder.service.gov.uk/Notice/9fac9b20-0e1c-4a27-94a2-ea3fb1bfcf22)

Signals with no tender (false alarms): 2016-10-11 Northern Lincolnshire And Goole NHS Foundation Trust (ERIC-2015-16-RJL); 2021-01-07 North West Anglia NHS Foundation Trust (ERIC-2019-20-RGN); 2023-12-14 Cambridge University Hospitals NHS Foundation Trust (ERIC-2022-23-RGT).
Tenders with no signal (misses): [fts:111565-2026](https://www.find-tender.service.gov.uk/Notice/111565-2026) 2026-11-25; [fts:109546-2026](https://www.find-tender.service.gov.uk/Notice/109546-2026) 2026-11-19; [fts:105852-2026](https://www.find-tender.service.gov.uk/Notice/105852-2026) 2026-11-06.

Corpus: 4,720,359 notices (2,120,847 calls), 2015-02-09 to 2026-11-27; plus lab/corpus_extra/w4-asset-age-uk-nhs-trust-notices.jsonl (49639 tenders). Thresholds: lab/bench.py, top of file.

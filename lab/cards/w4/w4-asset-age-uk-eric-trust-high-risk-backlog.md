# DEAD: England: NHS trusts with high-risk maintenance backlog (ERIC), then any works or design tender of the trust

**Idea.** A trust whose annual estates return shows a large high-risk repair backlog should publish works, building-services or design tenders in the following year.
**Rule.** If a trust's high-risk backlog in the annual estates return is at least GBP 10 million, expect a works, building-services or design tender (CPV 45, 71, 5070, 5071) from the trust within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** NHS England, Estates Returns Information Collection (ERIC), site-level CSV of each annual edition

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.13, interval 0.94 to 1.36, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 2618 in the file, 326 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 44%: 142 of 326 (95% interval 38% to 49%) |
| Baseline 1: same organisations, random days away from the signal's own window | 39% (organisation level; after the signal: 44%; n=326) |
| Baseline 2: matched organisations without the signal | 26% (31 control organisations) |
| Same organisations, same length of time just before the signal | 42% |
| Lift over random days | 1.13 (95% interval 0.94 to 1.36) |
| Lift over matched organisations | 1.69 (95% interval 1.35 to 2.10) |
| Lead time (signal to tender) | median 120.5 days; middle half 49.2 to 238.2; 84% at least 30 days ahead (n=142) |
| Real tenders in scope | 3004; caught 525 (17%); missed 2479 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: smallest trust-wide high-risk backlog that counts (EUR; GBP x 1.17)
Fewer false alarms: raise the minimum value: keep only large signals. Fewer misses: lower the minimum value: let smaller signals through.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 58500000 | 74 | 58% (43) | 5.1% (154 of 3004) | 1.25 |
| balanced | 11700000 | 326 | 44% (142) | 17% (525 of 3004) | 1.13 |
| wide | 1170000 | 1048 | 37% (391) | 56% (1670 of 3004) | 1.07 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 326 scoreable signals (need 30)
- PASS **hit rate**: 44%, 95% interval 38% to 49% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.13 (95% interval 0.94 to 1.36) over a baseline of 39%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 1.69 (95% interval 1.35 to 2.10) over a baseline of 26%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 120.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-12-19: before 44% (118 of 267), after 41% (24 of 59)

## Leakage
- Signals with any linked tender: 777. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (1.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-12-19: before 44% (118 of 267), after 41% (24 of 59). Holds.

## Organisations
- 304 organisations in the signals, 304 found as buyers in the corpus (304 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-10-13: The Lewisham And Greenwich NHS Trust, Trust total high risk backlog GBP 64,706,236 over 8 sites (ERIC 2021-22) (ERIC-2021-22-RJ2). [source](https://digital.nhs.uk/data-and-information/publications/statistical/estates-returns-information-collection/england-2021-22)  
  **Predicted** If a trust's high-risk backlog in the annual estates return is at least GBP 10 million, expect a works, building-services or design tender (CPV 45, 71, 5070, 5071) from the trust within 365 days. Window closes 2023-10-13.  
  **Happened** 2023-02-06, 116 days later: Lewisham and Greenwich NHS Trust, LGT - Plate Heat Exchanger Installation - ST22-P221. [cf:70d2471c-3aab-4104-a125-7a33b4cd97f8](https://www.contractsfinder.service.gov.uk/Notice/70d2471c-3aab-4104-a125-7a33b4cd97f8)
- **Saw** 2022-10-13: Southport And Ormskirk Hospital NHS Trust, Trust total high risk backlog GBP 25,562,775 over 4 sites (ERIC 2021-22) (ERIC-2021-22-RVY). [source](https://digital.nhs.uk/data-and-information/publications/statistical/estates-returns-information-collection/england-2021-22)  
  **Predicted** If a trust's high-risk backlog in the annual estates return is at least GBP 10 million, expect a works, building-services or design tender (CPV 45, 71, 5070, 5071) from the trust within 365 days. Window closes 2023-10-13.  
  **Happened** 2022-12-01, 49 days later: SOUTHPORT AND ORMSKIRK HOSPITAL NHS TRUST Southport & Ormskirk, Water Tank Replacement [the trust] NHS Trust. [cf:6d3eb956-5106-4fd1-a180-cd66f0157461](https://www.contractsfinder.service.gov.uk/Notice/6d3eb956-5106-4fd1-a180-cd66f0157461)
- **Saw** 2023-12-14: West Suffolk NHS Foundation Trust, Trust total high risk backlog GBP 66,517,577 over 2 sites (ERIC 2022-23) (ERIC-2022-23-RGR). [source](https://digital.nhs.uk/data-and-information/publications/statistical/estates-returns-information-collection/england-2022-23)  
  **Predicted** If a trust's high-risk backlog in the annual estates return is at least GBP 10 million, expect a works, building-services or design tender (CPV 45, 71, 5070, 5071) from the trust within 365 days. Window closes 2024-12-13.  
  **Happened** 2024-01-04, 21 days later: West Suffolk NHS Foundation Trust, WSFT - Estates - CHP Maintenance. [fts:000258-2024](https://www.find-tender.service.gov.uk/Notice/000258-2024)
- **Saw** 2023-12-14: The Hillingdon Hospitals NHS Foundation Trust, Trust total high risk backlog GBP 88,901,900 over 2 sites (ERIC 2022-23) (ERIC-2022-23-RAS). [source](https://digital.nhs.uk/data-and-information/publications/statistical/estates-returns-information-collection/england-2022-23)  
  **Predicted** If a trust's high-risk backlog in the annual estates return is at least GBP 10 million, expect a works, building-services or design tender (CPV 45, 71, 5070, 5071) from the trust within 365 days. Window closes 2024-12-13.  
  **Happened** 2024-10-02, 293 days later: The Hillingdon Hospitals NHS Foundation Trust, Decant EBME. [fts:031470-2024](https://www.find-tender.service.gov.uk/Notice/031470-2024)
- **Saw** 2024-12-19: Wirral University Teaching Hospital NHS Foundation Trust, Trust total high risk backlog GBP 21,235,371 over 3 sites (ERIC 2023-24) (ERIC-2023-24-RBL). [source](https://digital.nhs.uk/data-and-information/publications/statistical/estates-returns-information-collection/summary-page-and-dataset-for-eric-2023-24)  
  **Predicted** If a trust's high-risk backlog in the annual estates return is at least GBP 10 million, expect a works, building-services or design tender (CPV 45, 71, 5070, 5071) from the trust within 365 days. Window closes 2025-12-19.  
  **Happened** 2025-08-12, 236 days later: WIRRAL UNIVERSITY TEACHING HOSPITAL NHS FOUNDATION TRUST, Automatic doors maintenance. [fts:048128-2025](https://www.find-tender.service.gov.uk/Notice/048128-2025)

Signals with no tender (false alarms): 2015-10-14 London North West Healthcare NHS Trust (ERIC-2014-15-R1K); 2021-01-07 Medway NHS Foundation Trust (ERIC-2019-20-RPA); 2023-12-14 University Hospitals Of Derby And Burton NHS Foundation Trust (ERIC-2022-23-RTG).

Corpus: 4,720,359 notices (2,120,847 calls), 2015-02-09 to 2026-11-27; plus lab/corpus_extra/w4-asset-age-uk-nhs-trust-notices.jsonl (49639 tenders). Thresholds: lab/bench.py, top of file.

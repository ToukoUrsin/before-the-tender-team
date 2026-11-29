# DEAD: England: NHS hospital sites with high-risk maintenance backlog (ERIC), then a works tender naming the site

**Idea.** The annual NHS estates return prices the high-risk repair backlog of every hospital site; a site with a large figure should be followed by a works or design tender that names it.
**Rule.** If the annual estates return shows a high-risk backlog of at least GBP 1 million at a named hospital site, expect a works, building-services or design tender (CPV 45, 71, 5070, 5071) from its trust that names the site within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** NHS England, Estates Returns Information Collection (ERIC), site-level CSV of each annual edition

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.16, interval 0.94 to 1.44, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 5643 in the file, 1447 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 11%: 164 of 1447 (95% interval 9.8% to 13%) |
| Baseline 1: same organisations, random days away from the signal's own window | 9.7% (organisation level; after the signal: 11%; n=1447) |
| Baseline 2: matched organisations without the signal | 0.0% (34 control organisations) |
| Same organisations, same length of time just before the signal | 11% |
| Lift over random days | 1.16 (95% interval 0.94 to 1.44) |
| Lift over matched organisations | 235.00 (95% interval 22.49 to 2455.49) |
| Lead time (signal to tender) | median 132.5 days; middle half 56.0 to 266.2; 87% at least 30 days ahead (n=164) |
| Real tenders in scope | 2880; caught 384 (13%); missed 2496 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: smallest high-risk backlog at the site that counts (EUR; GBP x 1.17)
Fewer false alarms: raise the minimum value: keep only large signals. Fewer misses: lower the minimum value: let smaller signals through.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 5850000 | 627 | 12% (77) | 6.0% (172 of 2880) | 1.07 |
| balanced | 1170000 | 1447 | 11% (164) | 13% (384 of 2880) | 1.16 |
| wide | 1 | 4922 | 5.5% (272) | 20% (575 of 2880) | 1.10 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1447 scoreable signals (need 30)
- FAIL **hit rate**: 11%, 95% interval 9.8% to 13% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.16 (95% interval 0.94 to 1.44) over a baseline of 9.7%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 235.00 (95% interval 22.49 to 2455.49) over a baseline of 0.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 132.5 days (need 30)
- PASS **holds after the cut date**: cut 2023-12-14: before 12% (129 of 1092), after 9.9% (35 of 355)

## Leakage
- Signals with any linked tender: 278. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 5 (3.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-12-14: before 12% (129 of 1092), after 9.9% (35 of 355). Holds.

## Organisations
- 282 organisations in the signals, 282 found as buyers in the corpus (282 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2017-09-27: Croydon Health Services NHS Trust, CROYDON UNIVERSITY HOSPITAL (1. General acute hospital): high risk backlog GBP 6,066,136, significant risk GBP 7,148,679, floor area 81,001 m2 (ERIC 2016-17) (ERIC-2016-17-RJ6-RJ611). [source](https://digital.nhs.uk/data-and-information/publications/statistical/estates-returns-information-collection/estates-return-information-collection-2016-17)  
  **Predicted** If the annual estates return shows a high-risk backlog of at least GBP 1 million at a named hospital site, expect a works, building-services or design tender (CPV 45, 71, 5070, 5071) from its trust that names the site within 365 days. Window closes 2018-09-27.  
  **Happened** 2018-06-20, 266 days later: Croydon Health Services NHS Trust, CA5010 - Accessibility Upgrades - CHS18-055. [cf:9fd5e0a0-5f12-44f8-8fad-6d1107a91b86](https://www.contractsfinder.service.gov.uk/Notice/9fd5e0a0-5f12-44f8-8fad-6d1107a91b86)
- **Saw** 2017-09-27: Lancashire Teaching Hospitals NHS Foundation Trust, ROYAL PRESTON HOSPITAL (1. General acute hospital): high risk backlog GBP 2,190,650, significant risk GBP 14,969,451, floor area 117,704 m2 (ERIC 2016-17) (ERIC-2016-17-RXN-RXN02). [source](https://digital.nhs.uk/data-and-information/publications/statistical/estates-returns-information-collection/estates-return-information-collection-2016-17)  
  **Predicted** If the annual estates return shows a high-risk backlog of at least GBP 1 million at a named hospital site, expect a works, building-services or design tender (CPV 45, 71, 5070, 5071) from its trust that names the site within 365 days. Window closes 2018-09-27.  
  **Happened** 2017-10-17, 20 days later: Lancashire Teaching Hospitals NHS Foundation Trust, Transformer Replacement - Royal Preston Hospital. [cf:d53850a7-2a20-4ced-9ed9-ae1142fe1b1a](https://www.contractsfinder.service.gov.uk/Notice/d53850a7-2a20-4ced-9ed9-ae1142fe1b1a)
- **Saw** 2017-09-27: Ipswich Hospital NHS Trust, IPSWICH HOSPITAL (1. General acute hospital): high risk backlog GBP 1,170,000, significant risk GBP 9,252,605, floor area 95,978 m2 (ERIC 2016-17) (ERIC-2016-17-RGQ-RGQ02). [source](https://digital.nhs.uk/data-and-information/publications/statistical/estates-returns-information-collection/estates-return-information-collection-2016-17)  
  **Predicted** If the annual estates return shows a high-risk backlog of at least GBP 1 million at a named hospital site, expect a works, building-services or design tender (CPV 45, 71, 5070, 5071) from its trust that names the site within 365 days. Window closes 2018-09-27.  
  **Happened** 2018-08-20, 327 days later: The Ipswich Hospital NHS Trust, CA5168 - Ward Refurbishment of Somersham. [cf:6e2a13db-b74a-4564-b163-057caf0b83f8](https://www.contractsfinder.service.gov.uk/Notice/6e2a13db-b74a-4564-b163-057caf0b83f8)
- **Saw** 2019-10-17: Hull And East Yorkshire Hospitals NHS Trust, HULL ROYAL INFIRMARY (1. General acute hospital): high risk backlog GBP 5,236,000, significant risk GBP 33,970,899, floor area 94,148 m2 (ERIC 2018-19) (ERIC-2018-19-RWA-RWA01). [source](https://digital.nhs.uk/data-and-information/publications/statistical/estates-returns-information-collection/england-2018-19)  
  **Predicted** If the annual estates return shows a high-risk backlog of at least GBP 1 million at a named hospital site, expect a works, building-services or design tender (CPV 45, 71, 5070, 5071) from its trust that names the site within 365 days. Window closes 2020-10-16.  
  **Happened** 2019-12-12, 56 days later: Hull University Teaching Hospitals NHS Trust, HEY/19/416/SM - SERVICE MAINTENANCE OF AUTOMATIC DOORS. [cf:a64da05e-ffab-4ad6-a488-de00ce78b3de](https://www.contractsfinder.service.gov.uk/Notice/a64da05e-ffab-4ad6-a488-de00ce78b3de)
- **Saw** 2021-10-14: East Sussex Healthcare NHS Trust, EASTBOURNE DISTRICT GENERAL HOSPITAL (1. General acute hospital): high risk backlog GBP 2,744,312, significant risk GBP 33,808,394, floor area 65,324 m2 (ERIC 2020-21) (ERIC-2020-21-RXC-RXC02). [source](https://digital.nhs.uk/data-and-information/publications/statistical/estates-returns-information-collection/england-2020-21)  
  **Predicted** If the annual estates return shows a high-risk backlog of at least GBP 1 million at a named hospital site, expect a works, building-services or design tender (CPV 45, 71, 5070, 5071) from its trust that names the site within 365 days. Window closes 2022-10-14.  
  **Happened** 2022-02-23, 132 days later: East Sussex Healthcare NHS Trust, GB-Eastbourne: DGH Replacement Flooring. [cf:2d9805d4-1879-47fc-b5b5-53388e33b7a7](https://www.contractsfinder.service.gov.uk/Notice/2d9805d4-1879-47fc-b5b5-53388e33b7a7)

Signals with no tender (false alarms): 2019-10-17 Manchester University NHS Foundation Trust (ERIC-2018-19-R0A-R0A01); 2022-10-13 Doncaster And Bassetlaw Teaching Hospitals NHS Foundation Trust (ERIC-2021-22-RP5-RP5DR); 2016-10-11 West Hertfordshire Hospitals NHS Trust (ERIC-2015-16-RWG-RWG03).
Tenders with no signal (misses): [fts:111650-2026](https://www.find-tender.service.gov.uk/Notice/111650-2026) 2026-11-25; [fts:110466-2026](https://www.find-tender.service.gov.uk/Notice/110466-2026) 2026-11-23; [fts:110467-2026](https://www.find-tender.service.gov.uk/Notice/110467-2026) 2026-11-23.

Corpus: 4,720,359 notices (2,120,847 calls), 2015-02-09 to 2026-11-27; plus lab/corpus_extra/w4-asset-age-uk-nhs-trust-notices.jsonl (49639 tenders). Thresholds: lab/bench.py, top of file.

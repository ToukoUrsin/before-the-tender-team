# PARTIAL: UK: preliminary market engagement notices (UK2), joined by buyer and CPV group only

**Idea.** The same market engagement notices, but joined without the procurement identifier: a tender notice of the same buyer in the same CPV group under a different procurement identifier.
**Rule.** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) from the same buyer with the same first three CPV digits, under a different procurement identifier, within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Find a Tender, OCDS bulk files of the Open Contracting Data Registry (publication 41); the same data is in the Find a Tender OCDS API (no key, Open Government Licence v3.0)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)); fails: signal really ahead of the tender (27% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 12887 in the file, 5422 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 52%: 2814 of 5422 (95% interval 51% to 53%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 11% (180 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 4.71 (95% interval 4.35 to 5.10) |
| Lead time (signal to tender) | median 88.0 days; middle half 36.0 to 177.0; 80% at least 30 days ahead (n=2814) |
| Real tenders in scope | 21456; caught 6199 (29%); missed 15257 |
| Of those in Viran's dataset | 155 in scope, 94 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 8982 | 39% (3536) | 23% (5036 of 21456) | 1.21 |
| balanced | 365 | 5422 | 52% (2814) | 29% (6199 of 21456) | n/a |
| wide | 540 | 1803 | 58% (1054) | 31% (6547 of 21456) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 5422 scoreable signals (need 30)
- PASS **hit rate**: 52%, 95% interval 51% to 53% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **beats matched organisations without the signal**: lift 4.71 (95% interval 4.35 to 5.10) over a baseline of 11%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 27% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 88.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-09-10: before 52% (2000 of 3821), after 51% (814 of 1601)

## Leakage
- Signals with any linked tender: 7740. Tender on or before the signal (and none after): 0. Same procedure as the signal: 4275. Share not ahead: 27%.
- Hits inside 7 days: 106 (3.8%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-09-10: before 52% (2000 of 3821), after 51% (814 of 1601). Holds.

## Organisations
- 1746 organisations in the signals, 1745 found as buyers in the corpus (1745 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-05-19: Environment Agency, Developing an Approach to Groundwater DQRA for PFAS | CPV 90733700 (OCDS-H6VHTK-051715). [source](https://www.find-tender.service.gov.uk/Notice/022689-2025)  
  **Predicted** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) from the same buyer with the same first three CPV digits, under a different procurement identifier, within 365 days. Window closes 2026-05-19.  
  **Happened** 2025-06-03, 15 days later: Environment Agency, Responsible Body for Conservation Covenant at Marsh House Farm. [FTS-029364-2025](https://www.find-tender.service.gov.uk/Notice/029364-2025)
- **Saw** 2025-05-27: DEPARTMENT FOR ENVIRONMENT, FOOD AND RURAL AFFAIRS, Compliance Reporting | CPV 90731100 (OCDS-H6VHTK-0526A7). [source](https://www.find-tender.service.gov.uk/Notice/027607-2025)  
  **Predicted** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) from the same buyer with the same first three CPV digits, under a different procurement identifier, within 365 days. Window closes 2026-05-27.  
  **Happened** 2025-11-20, 177 days later: DEPARTMENT FOR ENVIRONMENT, FOOD AND RURAL AFFAIRS, Domestic Combustion Tracking and Evaluation. [FTS-075745-2025](https://www.find-tender.service.gov.uk/Notice/075745-2025)
- **Saw** 2025-07-18: Forestry England, Delamere Forest Concession Opportunity | CPV 92000000 (OCDS-H6VHTK-0561E3). [source](https://www.find-tender.service.gov.uk/Notice/041192-2025)  
  **Predicted** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) from the same buyer with the same first three CPV digits, under a different procurement identifier, within 365 days. Window closes 2026-07-18.  
  **Happened** 2025-10-14, 88 days later: Forestry England (for and on behalf of the Forestry Commission), Bike Hire Concession - Haldon Forest Park. [FTS-065314-2025](https://www.find-tender.service.gov.uk/Notice/065314-2025)
- **Saw** 2025-08-14: Leicestershire County Council, Collection and Treatment of Mixed Hardcore & Soil | CPV 90700000 (OCDS-H6VHTK-058810). [source](https://www.find-tender.service.gov.uk/Notice/048814-2025)  
  **Predicted** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) from the same buyer with the same first three CPV digits, under a different procurement identifier, within 365 days. Window closes 2026-08-14.  
  **Happened** 2025-09-19, 36 days later: Leicestershire County Council, trading as ESPO, 2664_26 Property, Building and Infrastructure Advice and Management Services. [FTS-058241-2025](https://www.find-tender.service.gov.uk/Notice/058241-2025)
- **Saw** 2025-08-21: Mid South Essex NHS Foundation Trust, Facilities Management | CPV 79993100 (OCDS-H6VHTK-058C14). [source](https://www.find-tender.service.gov.uk/Notice/050518-2025)  
  **Predicted** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) from the same buyer with the same first three CPV digits, under a different procurement identifier, within 365 days. Window closes 2026-08-21.  
  **Happened** 2026-05-15, 267 days later: Mid South Essex NHS Foundation Trust, Pathology Storage and Scanning Solutions Tender Notice. [FTS-044925-2026](https://www.find-tender.service.gov.uk/Notice/044925-2026)

Signals with no tender (false alarms): 2025-02-25 Crawley Borough Council (OCDS-H6VHTK-04E7D8); 2025-06-05 University Hospitals Birmingham NHS Foundation Trust (OCDS-H6VHTK-0543D0); 2025-09-02 Ministry of Justice (OCDS-H6VHTK-05927E).
Tenders with no signal (misses): [FTS-112188-2026](https://www.find-tender.service.gov.uk/Notice/112188-2026) 2026-11-26; [FTS-111913-2026](https://www.find-tender.service.gov.uk/Notice/111913-2026) 2026-11-26; [FTS-112161-2026](https://www.find-tender.service.gov.uk/Notice/112161-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-02-24 to 2026-11-26; plus lab/corpus_extra/w4-exhaust-mkt-uk-fts.jsonl (77378 tenders). Thresholds: lab/bench.py, top of file.

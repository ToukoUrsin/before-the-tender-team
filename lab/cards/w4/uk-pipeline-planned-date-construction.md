# PARTIAL: UK: pipeline notices, anchored on the planned tender date stated in the FIRST notice (construction works)

**Idea.** A UK pipeline notice states the date the buyer plans to publish the tender; the tender comes close to that date, a little late.
**Rule.** If a pipeline notice for construction works states a planned tender date, expect the Find a Tender tender notice (UK4) with the same procurement identifier between 60 days before and 180 days after that date.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Find a Tender pipeline notices (UK1), from the OCDS bulk files of the Open Contracting Data Registry (publication 41)

**Verdict: PARTIAL.** fails: hit rate (13%, 95% interval 8.9% to 19% (lower end must reach 10%))

| | |
|---|---|
| Signals | 219 in the file, 184 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 13%: 24 of 184 (95% interval 8.9% to 19%) |
| Baseline 1: same organisations, random days away from the signal's own window | 75% (organisation level; after the signal: 69%; n=121) |
| Baseline 2: matched organisations without the signal | 68% (149 control organisations) |
| Same organisations, same length of time just before the signal | 73% |
| Lift over random days | 0.92 (95% interval 0.78 to 1.07) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.12 (95% interval 0.99 to 1.28) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 10 of 47 codes ever seen in a notice |
| Lead time (signal to tender) | median 133.0 days; middle half 62.2 to 195.5; 83% at least 30 days ahead (n=24) |
| Real tenders in scope | 1350; caught 28 (2.1%); missed 1322 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long after the planned date we still wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 206 | 9.2% (19) | 1.4% (19 of 1350) | 0.96 |
| balanced | 180 | 184 | 13% (24) | 2.1% (28 of 1350) | 0.92 |
| wide | 365 | 128 | 16% (20) | 2.2% (30 of 1350) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 184 scoreable signals (need 30)
- FAIL **hit rate**: 13%, 95% interval 8.9% to 19% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 1 of 33 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 0.92 (95% interval 0.78 to 1.07) over a baseline of 75%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 3.0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 133.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-05-23: before 14% (19 of 133), after 9.8% (5 of 51)

## Leakage
- Signals with any linked tender: 33. Tender on or before the signal (and none after): 1. Same procedure as the signal: 0. Share not ahead: 3.0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 47; already in a notice on or before the signal date: 10; only ever in awards, direct awards or prior notices (no call): 14.

## Out of time
- cut 2025-05-23: before 14% (19 of 133), after 9.8% (5 of 51). Holds.

## Organisations
- 131 organisations in the signals, 130 found as buyers in the corpus (129 exact name, 1 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-04-11: Ashford Borough Council, Responsive Drainage Services and Works | CPV 45232452 (OCDS-H6VHTK-050157). [source](https://www.find-tender.service.gov.uk/Notice/014564-2025)  
  **Predicted** If a pipeline notice for construction works states a planned tender date, expect the Find a Tender tender notice (UK4) with the same procurement identifier between 60 days before and 180 days after that date. Window closes 2026-01-28.  
  **Happened** 2025-08-21, 132 days later: Ashford Borough Council, Responsive Drainage Services and Works. [FTS-050552-2025](https://www.find-tender.service.gov.uk/Notice/050552-2025)
- **Saw** 2025-05-22: London Borough of Bromley, Highways Maintenance | CPV 45233000 (OCDS-H6VHTK-051CCD). [source](https://www.find-tender.service.gov.uk/Notice/024538-2025)  
  **Predicted** If a pipeline notice for construction works states a planned tender date, expect the Find a Tender tender notice (UK4) with the same procurement identifier between 60 days before and 180 days after that date. Window closes 2026-05-30.  
  **Happened** 2025-12-03, 195 days later: London Borough of Bromley, Highways Maintenance. [FTS-079486-2025](https://www.find-tender.service.gov.uk/Notice/079486-2025)
- **Saw** 2025-05-22: London Borough of Bromley, Bellegrove Main Works Contractor | CPV 45000000 (OCDS-H6VHTK-04F850). [source](https://www.find-tender.service.gov.uk/Notice/024530-2025)  
  **Predicted** If a pipeline notice for construction works states a planned tender date, expect the Find a Tender tender notice (UK4) with the same procurement identifier between 60 days before and 180 days after that date. Window closes 2025-12-10.  
  **Happened** 2025-06-11, 20 days later: London Borough of Bromley, Bellegrove Main Works Contractor. [FTS-031696-2025](https://www.find-tender.service.gov.uk/Notice/031696-2025)
- **Saw** 2025-05-23: Thurrock Council, Repairs, Planned Maintenance and General Build | CPV 45000000 (OCDS-H6VHTK-05210E). [source](https://www.find-tender.service.gov.uk/Notice/025848-2025)  
  **Predicted** If a pipeline notice for construction works states a planned tender date, expect the Find a Tender tender notice (UK4) with the same procurement identifier between 60 days before and 180 days after that date. Window closes 2025-12-28.  
  **Happened** 2025-07-22, 60 days later: Thurrock Council, Repairs, Planned Maintenance and General Build. [FTS-042054-2025](https://www.find-tender.service.gov.uk/Notice/042054-2025)
- **Saw** 2025-05-24: Communities & Housing Investment Consortium Ltd (CHIC), CHIC Consultancy Framework 2026-30 | CPV 45246410 45262220 45442300 70110000 70331000 70332100 712200 (OCDS-H6VHTK-052588). [source](https://www.find-tender.service.gov.uk/Notice/027270-2025)  
  **Predicted** If a pipeline notice for construction works states a planned tender date, expect the Find a Tender tender notice (UK4) with the same procurement identifier between 60 days before and 180 days after that date. Window closes 2026-03-30.  
  **Happened** 2026-02-05, 257 days later: Communities & Housing Investment Consortium Ltd (CHIC), CHIC Consultancy Framework 2026-30. [FTS-010587-2026](https://www.find-tender.service.gov.uk/Notice/010587-2026)

Signals with no tender (false alarms): 2025-04-02 Ashfield District Council (OCDS-H6VHTK-04FC08); 2025-05-22 Liverpool City Council (OCDS-H6VHTK-051C8E); 2025-05-23 Transport for London (OCDS-H6VHTK-05253C).
Tenders with no signal (misses): [FTS-112171-2026](https://www.find-tender.service.gov.uk/Notice/112171-2026) 2026-11-26; [FTS-112198-2026](https://www.find-tender.service.gov.uk/Notice/112198-2026) 2026-11-26; [FTS-112197-2026](https://www.find-tender.service.gov.uk/Notice/112197-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-02-24 to 2026-11-26; plus lab/corpus_extra/uk-fts-notices.jsonl (66788 tenders). Thresholds: lab/bench.py, top of file.

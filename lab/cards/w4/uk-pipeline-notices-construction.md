# PARTIAL: UK: pipeline notices, construction works (Find a Tender UK1, main CPV 45)

**Idea.** UK buyers must publish a pipeline notice for each planned contract over GBP 2m; for building and civil works the tender notice later appears under the same procurement identifier.
**Rule.** If a buyer publishes a pipeline notice for construction works, expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Find a Tender pipeline notices (UK1), from the OCDS bulk files of the Open Contracting Data Registry (publication 41)

**Verdict: PARTIAL.** fails: hit rate (12%, 95% interval 9.9% to 14% (lower end must reach 10%))

| | |
|---|---|
| Signals | 1647 in the file, 947 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 12%: 112 of 947 (95% interval 9.9% to 14%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 71% (132 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 1.18 (95% interval 1.12 to 1.24) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 75 of 338 codes ever seen in a notice |
| Lead time (signal to tender) | median 127.0 days; middle half 64.0 to 188.5; 88% at least 30 days ahead (n=112) |
| Real tenders in scope | 2564; caught 182 (7.1%); missed 2382 |
| Of those in Viran's dataset | 10 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1529 | 8.0% (122) | 5.5% (142 of 2564) | 1.01 |
| balanced | 365 | 947 | 12% (112) | 7.1% (182 of 2564) | n/a |
| wide | 540 | 824 | 14% (112) | 7.9% (203 of 2564) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 947 scoreable signals (need 30)
- FAIL **hit rate**: 12%, 95% interval 9.9% to 14% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 5 of 213 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 2.3% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 127.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-05-23: before 12% (84 of 709), after 12% (28 of 238)

## Leakage
- Signals with any linked tender: 213. Tender on or before the signal (and none after): 5. Same procedure as the signal: 0. Share not ahead: 2.3%.
- Hits inside 7 days: 1 (0.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 338; already in a notice on or before the signal date: 75; only ever in awards, direct awards or prior notices (no call): 125.

## Out of time
- cut 2025-05-23: before 12% (84 of 709), after 12% (28 of 238). Holds.

## Organisations
- 328 organisations in the signals, 326 found as buyers in the corpus (324 exact name, 1 by name inside name, 1 by key words, 0 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-05-15: Herefordshire Council, Principal Contractor for construction and development of land at Ross Enterprise Park | CPV 45000000 (OCDS-H6VHTK-05141D). [source](https://www.find-tender.service.gov.uk/Notice/021639-2025)  
  **Predicted** If a buyer publishes a pipeline notice for construction works, expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-05-15.  
  **Happened** 2025-07-18, 64 days later: Herefordshire Council, Principal Contractor for construction and development of land at Ross Enterprise Park. [FTS-041276-2025](https://www.find-tender.service.gov.uk/Notice/041276-2025)
- **Saw** 2025-05-20: Essex County Council, Total Facilities Management | CPV 45260000 45300000 45400000 50700000 79993000 (OCDS-H6VHTK-05195F). [source](https://www.find-tender.service.gov.uk/Notice/023442-2025)  
  **Predicted** If a buyer publishes a pipeline notice for construction works, expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-05-20.  
  **Happened** 2025-11-24, 188 days later: Essex County Council, Total Facilities Management. [FTS-076514-2025](https://www.find-tender.service.gov.uk/Notice/076514-2025)
- **Saw** 2025-05-22: Beyond Housing Limited, External Wall Finishes Tender | CPV 45400000 (OCDS-H6VHTK-051D4B). [source](https://www.find-tender.service.gov.uk/Notice/024698-2025)  
  **Predicted** If a buyer publishes a pipeline notice for construction works, expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-05-22.  
  **Happened** 2025-09-25, 126 days later: Beyond Housing Limited, External Wall Finishes Tender. [FTS-059779-2025](https://www.find-tender.service.gov.uk/Notice/059779-2025)
- **Saw** 2025-05-23: London Borough of Camden, West Kentish Town Estate Phase 1 Works | CPV 45000000 (OCDS-H6VHTK-05217E). [source](https://www.find-tender.service.gov.uk/Notice/025982-2025)  
  **Predicted** If a buyer publishes a pipeline notice for construction works, expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-05-23.  
  **Happened** 2025-06-17, 25 days later: London Borough of Camden, West Kentish Town Estate Phase 1 Works. [FTS-033062-2025](https://www.find-tender.service.gov.uk/Notice/033062-2025)
- **Saw** 2025-05-23: ENVIRONMENT AGENCY, Collaborative Delivery Framework 2 | CPV 45220000 71300000 71310000 71320000 71510000 71520000 715210 (OCDS-H6VHTK-052024). [source](https://www.find-tender.service.gov.uk/Notice/025598-2025)  
  **Predicted** If a buyer publishes a pipeline notice for construction works, expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-05-23.  
  **Happened** 2026-03-16, 297 days later: ENVIRONMENT AGENCY, Collaborative Delivery Framework 2. [FTS-023315-2026](https://www.find-tender.service.gov.uk/Notice/023315-2026)

Signals with no tender (false alarms): 2025-04-02 Ashfield District Council (OCDS-H6VHTK-04FC19); 2025-05-21 Peabody Trust (OCDS-H6VHTK-051BBD); 2025-05-23 Harrogate and District NHS Foundation Trust (OCDS-H6VHTK-052442).
Tenders with no signal (misses): [FTS-112286-2026](https://www.find-tender.service.gov.uk/Notice/112286-2026) 2026-11-26; [FTS-112312-2026](https://www.find-tender.service.gov.uk/Notice/112312-2026) 2026-11-26; [FTS-112333-2026](https://www.find-tender.service.gov.uk/Notice/112333-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-02-24 to 2026-11-26; plus lab/corpus_extra/uk-fts-notices.jsonl (66788 tenders). Thresholds: lab/bench.py, top of file.

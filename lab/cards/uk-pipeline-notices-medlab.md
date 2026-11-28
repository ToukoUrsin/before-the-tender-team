# PROVEN: UK: pipeline notices for medical and lab contracts (Find a Tender UK1)

**Idea.** UK buyers must publish a pipeline notice for each planned contract over GBP 2m; the tender notice later appears under the same procurement identifier.
**Rule.** If a buyer publishes a pipeline notice, expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Find a Tender pipeline notices (UK1), from the OCDS bulk files of the Open Contracting Data Registry (publication 41)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 484 in the file, 324 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 18%: 57 of 324 (95% interval 14% to 22%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 79% (298 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 1.14 (95% interval 1.07 to 1.22) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 37 of 181 codes ever seen in a notice |
| Lead time (signal to tender) | median 181.0 days; middle half 71.0 to 269.0; 91% at least 30 days ahead (n=57) |
| Real tenders in scope | 3964; caught 94 (2.4%); missed 3870 |
| Of those in Viran's dataset | 19 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 435 | 11% (46) | 1.3% (50 of 3964) | 0.98 |
| balanced | 365 | 324 | 18% (57) | 2.4% (94 of 3964) | n/a |
| wide | 540 | 286 | 20% (57) | 2.6% (105 of 3964) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 324 scoreable signals (need 30)
- PASS **hit rate**: 18%, 95% interval 14% to 22% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 108 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 181.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-05-23: before 16% (42 of 263), after 25% (15 of 61)

## Leakage
- Signals with any linked tender: 108. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 181; already in a notice on or before the signal date: 37; only ever in awards, direct awards or prior notices (no call): 73.

## Out of time
- cut 2025-05-23: before 16% (42 of 263), after 25% (15 of 61). Holds.

## Organisations
- 145 organisations in the signals, 145 found as buyers in the corpus (144 exact name, 0 by name inside name, 1 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-05-22: NHS Blood and Transplant, Red Cell Genotyping (PA2023) | CPV 33000000 33100000 (OCDS-H6VHTK-051EC0). [source](https://www.find-tender.service.gov.uk/Notice/025155-2025)  
  **Predicted** If a buyer publishes a pipeline notice, expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-05-22.  
  **Happened** 2025-08-01, 71 days later: NHS Blood and Transplant, Red Cell Genotyping (PA2023). [FTS-045100-2025](https://www.find-tender.service.gov.uk/Notice/045100-2025)
- **Saw** 2025-05-23: DE&S, Future Defence Support Services (FDSS) | CPV 03410000 09210000 14700000 15000000 18000000 22400000 240000 (OCDS-H6VHTK-05229E). [source](https://www.find-tender.service.gov.uk/Notice/026355-2025)  
  **Predicted** If a buyer publishes a pipeline notice, expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-05-23.  
  **Happened** 2025-11-20, 181 days later: DE&S, Future Defence Support Services (FDSS). [FTS-075835-2025](https://www.find-tender.service.gov.uk/Notice/075835-2025)
- **Saw** 2025-05-23: NHS Wales Shared Services Partnership-Procurement Services (hosted by Velindre University NHS Trust), ENT PATIENT ASSESSMENT & EXAMINATION CONSUMABLES | CPV 33000000 (OCDS-H6VHTK-051D03). [source](https://www.find-tender.service.gov.uk/Notice/026268-2025)  
  **Predicted** If a buyer publishes a pipeline notice, expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-05-23.  
  **Happened** 2026-02-16, 269 days later: NHS Wales Shared Services Partnership-Procurement Services (hosted by Velindre University NHS Trust), ENT PATIENT ASSESSMENT & EXAMINATION CONSUMABLES. [FTS-014017-2026](https://www.find-tender.service.gov.uk/Notice/014017-2026)
- **Saw** 2025-06-19: ORDNANCE SURVEY LIMITED, Geospatial Content Enhancement Framework | CPV 38221000 71354100 71355000 72300000 72313000 (OCDS-H6VHTK-0547DA). [source](https://www.find-tender.service.gov.uk/Notice/033613-2025)  
  **Predicted** If a buyer publishes a pipeline notice, expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-06-19.  
  **Happened** 2025-07-28, 39 days later: ORDNANCE SURVEY LIMITED, Geospatial Content Enhancement Framework. [FTS-043632-2025](https://www.find-tender.service.gov.uk/Notice/043632-2025)
- **Saw** 2025-10-14: Ministry of Defence, Prosthetics and Orthotics Rehabilitation Service | CPV 33183200 85111400 85111600 (OCDS-H6VHTK-05CC5D). [source](https://www.find-tender.service.gov.uk/Notice/065221-2025)  
  **Predicted** If a buyer publishes a pipeline notice, expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-10-14.  
  **Happened** 2026-09-01, 322 days later: Ministry of Defence, Prosthetics and Orthotics Rehabilitation Service. [FTS-082534-2026](https://www.find-tender.service.gov.uk/Notice/082534-2026)

Signals with no tender (false alarms): 2025-04-03 Hampshire County Council (OCDS-H6VHTK-04FC6A); 2025-05-22 Leeds Teaching Hospitals NHS Trust (OCDS-H6VHTK-051E10); 2025-05-23 NHS Wales Shared Services Partnership-Procurement Services (hosted by Velindre University NHS Trust) (OCDS-H6VHTK-0523DB).
Tenders with no signal (misses): [FTS-112244-2026](https://www.find-tender.service.gov.uk/Notice/112244-2026) 2026-11-26; [FTS-112227-2026](https://www.find-tender.service.gov.uk/Notice/112227-2026) 2026-11-26; [FTS-112283-2026](https://www.find-tender.service.gov.uk/Notice/112283-2026) 2026-11-26.

## Earlier claim
- {"where": "signals/proof/anglo-pipelines.md; signals_summary.csv row anglo-pipelines", "n_signals": 484, "hit_rate": 0.22, "median_lead_days": 185, "baseline": null, "verdict": "PROVEN", "text": "484 pipeline lines with CPV 33/38, 108 followed by a tender notice under the same OCID, median 185 days; NHS Supply Chain 61%, other NHS 15%; most lines are still inside their planned date (right-censored)"}

Corpus: 4,720,359 notices (2,120,847 calls), 2025-02-24 to 2026-11-26; plus lab/corpus_extra/uk-fts-notices.jsonl (66788 tenders). Thresholds: lab/bench.py, top of file.

# PROVEN: UK: pipeline notices, all sectors (Find a Tender UK1)

**Idea.** UK buyers must publish a pipeline notice for each planned contract over GBP 2m; the tender notice later appears under the same procurement identifier.
**Rule.** If a buyer publishes a pipeline notice, expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Find a Tender pipeline notices (UK1), from the OCDS bulk files of the Open Contracting Data Registry (publication 41)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 8526 in the file, 5210 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 14%: 739 of 5210 (95% interval 13% to 15%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 83% (300 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 1.14 (95% interval 1.13 to 1.16) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 655 of 2435 codes ever seen in a notice |
| Lead time (signal to tender) | median 142.0 days; middle half 65.5 to 230.0; 88% at least 30 days ahead (n=739) |
| Real tenders in scope | 13684; caught 1146 (8.4%); missed 12538 |
| Of those in Viran's dataset | 78 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 7723 | 9.4% (723) | 6.0% (825 of 13684) | 1.01 |
| balanced | 365 | 5210 | 14% (739) | 8.4% (1146 of 13684) | n/a |
| wide | 540 | 4461 | 16% (696) | 9.4% (1292 of 13684) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 5210 scoreable signals (need 30)
- PASS **hit rate**: 14%, 95% interval 13% to 15% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 27 of 1341 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 2.0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 142.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-05-23: before 13% (518 of 3915), after 17% (221 of 1295)

## Leakage
- Signals with any linked tender: 1341. Tender on or before the signal (and none after): 27. Same procedure as the signal: 0. Share not ahead: 2.0%.
- Hits inside 7 days: 14 (1.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 2435; already in a notice on or before the signal date: 655; only ever in awards, direct awards or prior notices (no call): 1094.

## Out of time
- cut 2025-05-23: before 13% (518 of 3915), after 17% (221 of 1295). Holds.

## Organisations
- 676 organisations in the signals, 667 found as buyers in the corpus (650 exact name, 12 by name inside name, 5 by key words, 0 by national id); 9 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-05-21: Caerphilly County Borough Council, Maintenance of Street Lighting and Illuminated Street Furniture | CPV 45316000 45316110 50232000 (OCDS-H6VHTK-051BB9). [source](https://www.find-tender.service.gov.uk/Notice/024203-2025)  
  **Predicted** If a buyer publishes a pipeline notice, expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-05-21.  
  **Happened** 2025-10-10, 142 days later: Caerphilly County Borough Council, Maintenance of Street Lighting and Illuminated Street Furniture. [FTS-064161-2025](https://www.find-tender.service.gov.uk/Notice/064161-2025)
- **Saw** 2025-05-21: Defence Equipment and Support, 712352453-PA23 - DM/00179 - Replacement Safety and Monitoring System at DM Beith and DM Gosport-UK4 | CPV 45233292 (OCDS-H6VHTK-051A9E). [source](https://www.find-tender.service.gov.uk/Notice/023861-2025)  
  **Predicted** If a buyer publishes a pipeline notice, expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-05-21.  
  **Happened** 2026-03-26, 309 days later: Defence Equipment and Support, 712352453-PA23 - DM/00179 - Replacement Safety and Monitoring System at DM Beith and DM Gosport-UK4. [FTS-027783-2026](https://www.find-tender.service.gov.uk/Notice/027783-2026)
- **Saw** 2025-05-22: Leicestershire County Council, trading as ESPO, 2700_26 Estates Management Professional Services | CPV 70110000 70122000 70220000 70330000 70332200 71241000 714000 (OCDS-H6VHTK-051D34). [source](https://www.find-tender.service.gov.uk/Notice/024673-2025)  
  **Predicted** If a buyer publishes a pipeline notice, expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-05-22.  
  **Happened** 2026-01-06, 229 days later: Leicestershire County Council, trading as ESPO, 2700_26 Estates Management Professional Services. [FTS-000630-2026](https://www.find-tender.service.gov.uk/Notice/000630-2026)
- **Saw** 2025-05-22: Ministry of Defence, UK4 - Tender Notice (Programme Cortisone: Laboratory Information Management System for Defence Medical Services' Deployments and Operations) | CPV 48170000 48180000 (OCDS-H6VHTK-051EC1). [source](https://www.find-tender.service.gov.uk/Notice/025156-2025)  
  **Predicted** If a buyer publishes a pipeline notice, expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-05-22.  
  **Happened** 2025-06-18, 27 days later: Ministry of Defence, UK4 - Tender Notice (Programme Cortisone: Laboratory Information Management System for Defence Medical Services' Deployments and Operations). [FTS-033473-2025](https://www.find-tender.service.gov.uk/Notice/033473-2025)
- **Saw** 2025-08-11: Submarine Delivery Agency, 715173450 - Purification Equipment | CPV 35512000 35512100 35512200 50000000 (OCDS-H6VHTK-058520). [source](https://www.find-tender.service.gov.uk/Notice/047625-2025)  
  **Predicted** If a buyer publishes a pipeline notice, expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-08-11.  
  **Happened** 2025-10-15, 65 days later: Submarine Delivery Agency, 715173450 - Purification Equipment. [FTS-065722-2025](https://www.find-tender.service.gov.uk/Notice/065722-2025)

Signals with no tender (false alarms): 2025-02-26 North Kesteven District Council (OCDS-H6VHTK-04E81A); 2025-05-21 Brighton and Hove City Council (OCDS-H6VHTK-051BA2); 2025-05-23 UNITED KINGDOM NATIONAL NUCLEAR LABORATORY LIMITED (OCDS-H6VHTK-052360).
Tenders with no signal (misses): [FTS-111927-2026](https://www.find-tender.service.gov.uk/Notice/111927-2026) 2026-11-26; [FTS-112126-2026](https://www.find-tender.service.gov.uk/Notice/112126-2026) 2026-11-26; [FTS-112161-2026](https://www.find-tender.service.gov.uk/Notice/112161-2026) 2026-11-26.

## Earlier claim
- {"where": "signals/proof/anglo-pipelines.md (cohort table, all sectors)", "n_signals": null, "hit_rate": null, "median_lead_days": null, "baseline": null, "verdict": "PROVEN", "text": "the write-up headline is the CPV 33/38 subset (108 of 484); the all-sector cohort table was printed by measure.py but not carried into the summary"}

Corpus: 4,720,359 notices (2,120,847 calls), 2025-02-24 to 2026-11-26; plus lab/corpus_extra/uk-fts-notices.jsonl (66788 tenders). Thresholds: lab/bench.py, top of file.

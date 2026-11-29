# PROVEN: UK: planned procurement notices (Find a Tender UK3), same procurement (transport only)

**Idea.** A UK buyer may publish a planned procurement notice to shorten the later tender period; the tender notice later appears under the same procurement identifier.
**Rule.** If a UK buyer publishes a planned procurement notice (UK3), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Find a Tender, OCDS bulk files of the Open Contracting Data Registry (publication 41); the same data is in the Find a Tender OCDS API (no key, Open Government Licence v3.0)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 81 in the file, 35 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 66%: 23 of 35 (95% interval 49% to 79%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 94% (166 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 1.07 (95% interval 0.96 to 1.18) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 29 of 61 codes ever seen in a notice |
| Lead time (signal to tender) | median 46.0 days; middle half 29.0 to 68.5; 74% at least 30 days ahead (n=23) |
| Real tenders in scope | 2044; caught 42 (2.1%); missed 2002 |
| Of those in Viran's dataset | 8 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 54 | 61% (33) | 2.0% (41 of 2044) | 1.06 |
| balanced | 365 | 35 | 66% (23) | 2.1% (42 of 2044) | n/a |
| wide | 540 | 12 | 50% (6) | 2.1% (43 of 2044) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 35 scoreable signals (need 30)
- PASS **hit rate**: 66%, 95% interval 49% to 79% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 1 of 44 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 2.3% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 46.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-08-21: before 58% (14 of 24), after 82% (9 of 11)

## Leakage
- Signals with any linked tender: 44. Tender on or before the signal (and none after): 1. Same procedure as the signal: 0. Share not ahead: 2.3%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 61; already in a notice on or before the signal date: 29; only ever in awards, direct awards or prior notices (no call): 17.

## Out of time
- cut 2025-08-21: before 58% (14 of 24), after 82% (9 of 11). Holds.

## Organisations
- 50 organisations in the signals, 50 found as buyers in the corpus (50 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-05-01: Home Office, Maintenance works to be completed on Border Force Training Yacht | CPV 34522100 50241000 (OCDS-H6VHTK-050BDC). [source](https://www.find-tender.service.gov.uk/Notice/018607-2025)  
  **Predicted** If a UK buyer publishes a planned procurement notice (UK3), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-05-01.  
  **Happened** 2025-05-29, 28 days later: Home Office, Maintenance works to be completed on Border Force Training Yacht. [FTS-028604-2025](https://www.find-tender.service.gov.uk/Notice/028604-2025)
- **Saw** 2025-05-27: Mining Remediation Authority, Emergency Call Out and Minor Work (ECOMW) Framework 2025 | CPV 34928310 45112360 45112700 45200000 (OCDS-H6VHTK-04ED56). [source](https://www.find-tender.service.gov.uk/Notice/027548-2025)  
  **Predicted** If a UK buyer publishes a planned procurement notice (UK3), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-05-27.  
  **Happened** 2025-07-29, 63 days later: Mining Remediation Authority, Emergency Call Out and Minor Work (ECOMW) Framework 2025. [FTS-043901-2025](https://www.find-tender.service.gov.uk/Notice/043901-2025)
- **Saw** 2025-07-10: South Yorkshire Mayoral Combined Authority, Supply of Shunter Unit for Nunnery Depot | CPV 34621000 (OCDS-H6VHTK-055C74). [source](https://www.find-tender.service.gov.uk/Notice/038777-2025)  
  **Predicted** If a UK buyer publishes a planned procurement notice (UK3), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-07-10.  
  **Happened** 2025-07-29, 19 days later: South Yorkshire Mayoral Combined Authority, Supply of Shunter Unit for Nunnery Depot. [FTS-043728-2025](https://www.find-tender.service.gov.uk/Notice/043728-2025)
- **Saw** 2025-09-24: London Borough of Haringey, Provision of Dockless E Bike Hire Services | CPV 60100000 (OCDS-H6VHTK-050DFF). [source](https://www.find-tender.service.gov.uk/Notice/059141-2025)  
  **Predicted** If a UK buyer publishes a planned procurement notice (UK3), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-09-24.  
  **Happened** 2026-01-14, 112 days later: London Borough of Haringey, Provision of Dockless E Bike Hire Services. [FTS-003253-2026](https://www.find-tender.service.gov.uk/Notice/003253-2026)
- **Saw** 2025-10-09: Cornwall Council, Transportation of Bodies on Behalf of the Coroner for Cornwall & The Isles of Scilly | CPV 60112000 60130000 60140000 33940000 (OCDS-H6VHTK-05AB69). [source](https://www.find-tender.service.gov.uk/Notice/063631-2025)  
  **Predicted** If a UK buyer publishes a planned procurement notice (UK3), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-10-09.  
  **Happened** 2025-11-24, 46 days later: Cornwall Council, Transportation of Bodies on Behalf of the Coroner for Cornwall & The Isles of Scilly. [FTS-076605-2025](https://www.find-tender.service.gov.uk/Notice/076605-2025)

Signals with no tender (false alarms): 2025-03-18 Luton Council (OCDS-H6VHTK-04EE48); 2025-05-15 Transport for Greater Manchester (OCDS-H6VHTK-0514CB); 2025-08-18 Department for Work & Pensions (OCDS-H6VHTK-0589FE).
Tenders with no signal (misses): [FTS-112227-2026](https://www.find-tender.service.gov.uk/Notice/112227-2026) 2026-11-26; [FTS-112116-2026](https://www.find-tender.service.gov.uk/Notice/112116-2026) 2026-11-26; [FTS-112327-2026](https://www.find-tender.service.gov.uk/Notice/112327-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-02-24 to 2026-11-26; plus lab/corpus_extra/w4-exhaust-mkt-uk-fts.jsonl (77378 tenders). Thresholds: lab/bench.py, top of file.

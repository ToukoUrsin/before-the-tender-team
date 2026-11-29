# PARTIAL: UK: the tender-notice date stated in a planned procurement notice (UK3), kept or not

**Idea.** The notice states the estimated date of the tender notice; a supplier wants to know whether the tender really appears around that date.
**Rule.** If a UK buyer states an estimated tender-notice date in a planned procurement notice (UK3), expect the tender notice (UK4) with the same procurement identifier within 30 days before or after that date.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Find a Tender OCDS bulk files (Open Contracting Data Registry, publication 41), field tender.communication.futureNoticeDate

**Verdict: PARTIAL.** fails: lead time (median 23.0 days (need 30))

| | |
|---|---|
| Signals | 1136 in the file, 1028 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 48%: 496 of 1028 (95% interval 45% to 51%) |
| Baseline 1: same organisations, random days away from the signal's own window | 67% (organisation level; after the signal: 86%; n=1024) |
| Baseline 2: matched organisations without the signal | 61% (344 control organisations) |
| Same organisations, same length of time just before the signal | 72% |
| Lift over random days | 1.29 (95% interval 1.23 to 1.36) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.41 (95% interval 1.33 to 1.49) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 288 of 766 codes ever seen in a notice |
| Lead time (signal to tender) | median 23.0 days; middle half 12.0 to 46.0; 42% at least 30 days ahead (n=496) |
| Real tenders in scope | 10911; caught 507 (4.7%); missed 10404 |
| Of those in Viran's dataset | 59 in scope, 0 caught |

## What to tune: how many days after the stated date we still wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 14 | 1049 | 39% (405) | 3.8% (412 of 10911) | 1.34 |
| balanced | 30 | 1028 | 48% (496) | 4.7% (507 of 10911) | 1.29 |
| wide | 90 | 918 | 57% (519) | 5.4% (594 of 10911) | 1.17 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1028 scoreable signals (need 30)
- PASS **hit rate**: 48%, 95% interval 45% to 51% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 29 of 664 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.29 (95% interval 1.23 to 1.36) over a baseline of 67%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 4.4% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 23.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-04-08: before 46% (334 of 720), after 53% (162 of 308)

## Leakage
- Signals with any linked tender: 664. Tender on or before the signal (and none after): 29. Same procedure as the signal: 0. Share not ahead: 4.4%.
- Hits inside 7 days: 58 (12%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 766; already in a notice on or before the signal date: 288; only ever in awards, direct awards or prior notices (no call): 102.

## Out of time
- cut 2026-04-08: before 46% (334 of 720), after 53% (162 of 308). Holds.

## Organisations
- 469 organisations in the signals, 468 found as buyers in the corpus (468 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-08-19: Home Office, CPV Navigation system upgrades - Radar & Screens | CPV 34511100 34933000 (OCDS-H6VHTK-058ACD). [source](https://www.find-tender.service.gov.uk/Notice/049955-2025)  
  **Predicted** If a UK buyer states an estimated tender-notice date in a planned procurement notice (UK3), expect the tender notice (UK4) with the same procurement identifier within 30 days before or after that date. Window closes 2025-10-15.  
  **Happened** 2025-09-11, 23 days later: Home Office, CPV Navigation system upgrades - Radar & Screens. [FTS-055991-2025](https://www.find-tender.service.gov.uk/Notice/055991-2025)
- **Saw** 2025-10-09: Cornwall Council, Transportation of Bodies on Behalf of the Coroner for Cornwall & The Isles of Scilly | CPV 60112000 60130000 60140000 33940000 (OCDS-H6VHTK-05AB69). [source](https://www.find-tender.service.gov.uk/Notice/063631-2025)  
  **Predicted** If a UK buyer states an estimated tender-notice date in a planned procurement notice (UK3), expect the tender notice (UK4) with the same procurement identifier within 30 days before or after that date. Window closes 2025-12-24.  
  **Happened** 2025-11-24, 46 days later: Cornwall Council, Transportation of Bodies on Behalf of the Coroner for Cornwall & The Isles of Scilly. [FTS-076605-2025](https://www.find-tender.service.gov.uk/Notice/076605-2025)
- **Saw** 2025-12-03: COLLEGE OF POLICING LIMITED, Communications Data Exploitation Training | CPV 80610000 (OCDS-H6VHTK-05EDBF). [source](https://www.find-tender.service.gov.uk/Notice/079266-2025)  
  **Predicted** If a UK buyer states an estimated tender-notice date in a planned procurement notice (UK3), expect the tender notice (UK4) with the same procurement identifier within 30 days before or after that date. Window closes 2026-01-04.  
  **Happened** 2025-12-09, 6 days later: COLLEGE OF POLICING LIMITED, Communications Data Exploitation Training. [FTS-080926-2025](https://www.find-tender.service.gov.uk/Notice/080926-2025)
- **Saw** 2025-12-12: ENVIRONMENT AGENCY, SE - THMS - Thames Wreck Management | CPV 63725100 63725000 (OCDS-H6VHTK-05F51E). [source](https://www.find-tender.service.gov.uk/Notice/082636-2025)  
  **Predicted** If a UK buyer states an estimated tender-notice date in a planned procurement notice (UK3), expect the tender notice (UK4) with the same procurement identifier within 30 days before or after that date. Window closes 2026-01-22.  
  **Happened** 2025-12-24, 12 days later: ENVIRONMENT AGENCY, SE - THMS - Thames Wreck Management. [FTS-086184-2025](https://www.find-tender.service.gov.uk/Notice/086184-2025)
- **Saw** 2026-05-20: Hampshire and isle of Wight Healthcare NHS Foundation Trust, RW10130 Gas and Electrical Catering Equipment PPM | CPV 50883000 (OCDS-H6VHTK-069DD3). [source](https://www.find-tender.service.gov.uk/Notice/046546-2026)  
  **Predicted** If a UK buyer states an estimated tender-notice date in a planned procurement notice (UK3), expect the tender notice (UK4) with the same procurement identifier within 30 days before or after that date. Window closes 2026-08-23.  
  **Happened** 2026-07-23, 64 days later: Hampshire and isle of Wight Healthcare NHS Foundation Trust, RW10130 Gas and Electrical Catering Equipment PPM. [FTS-069776-2026](https://www.find-tender.service.gov.uk/Notice/069776-2026)

Signals with no tender (false alarms): 2025-02-24 LONDON GATEWAY PORT LIMITED (OCDS-H6VHTK-04E792); 2025-08-21 Cardiff Council (OCDS-H6VHTK-058C54); 2026-03-06 Caerphilly County Borough Council (OCDS-H6VHTK-066494).
Tenders with no signal (misses): [FTS-112244-2026](https://www.find-tender.service.gov.uk/Notice/112244-2026) 2026-11-26; [FTS-112126-2026](https://www.find-tender.service.gov.uk/Notice/112126-2026) 2026-11-26; [FTS-112161-2026](https://www.find-tender.service.gov.uk/Notice/112161-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-02-24 to 2026-11-26; plus lab/corpus_extra/w4-exhaust-mkt-uk-fts.jsonl (77378 tenders). Thresholds: lab/bench.py, top of file.

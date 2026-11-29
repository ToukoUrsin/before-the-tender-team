# PROVEN: UK: planned procurement notices (Find a Tender UK3), same procurement (construction only)

**Idea.** A UK buyer may publish a planned procurement notice to shorten the later tender period; the tender notice later appears under the same procurement identifier.
**Rule.** If a UK buyer publishes a planned procurement notice (UK3), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Find a Tender, OCDS bulk files of the Open Contracting Data Registry (publication 41); the same data is in the Find a Tender OCDS API (no key, Open Government Licence v3.0)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 337 in the file, 146 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 61%: 89 of 146 (95% interval 53% to 68%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 78% (330 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 1.25 (95% interval 1.14 to 1.37) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 97 of 242 codes ever seen in a notice |
| Lead time (signal to tender) | median 54.0 days; middle half 22.0 to 94.0; 68% at least 30 days ahead (n=89) |
| Real tenders in scope | 5360; caught 180 (3.4%); missed 5180 |
| Of those in Viran's dataset | 34 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 242 | 49% (119) | 3.1% (166 of 5360) | 1.12 |
| balanced | 365 | 146 | 61% (89) | 3.4% (180 of 5360) | n/a |
| wide | 540 | 50 | 58% (29) | 3.4% (180 of 5360) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 146 scoreable signals (need 30)
- PASS **hit rate**: 61%, 95% interval 53% to 68% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 7 of 189 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 3.7% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 54.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-09-09: before 60% (61 of 102), after 64% (28 of 44)

## Leakage
- Signals with any linked tender: 189. Tender on or before the signal (and none after): 7. Same procedure as the signal: 0. Share not ahead: 3.7%.
- Hits inside 7 days: 6 (6.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 242; already in a notice on or before the signal date: 97; only ever in awards, direct awards or prior notices (no call): 53.

## Out of time
- cut 2025-09-09: before 60% (61 of 102), after 64% (28 of 44). Holds.

## Organisations
- 200 organisations in the signals, 200 found as buyers in the corpus (200 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-02-28: Stoke on Trent City Council, The Mount and The Willows Primary Schools- Conservation Fabric Repairs, Refurbishment and Creation of Three New Classrooms | CPV 45000000 (OCDS-H6VHTK-04E881). [source](https://www.find-tender.service.gov.uk/Notice/007469-2025)  
  **Predicted** If a UK buyer publishes a planned procurement notice (UK3), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-02-28.  
  **Happened** 2025-03-10, 10 days later: Stoke on Trent City Council, The Mount and The Willows Primary Schools- Conservation Fabric Repairs, Refurbishment and Creation of Three New Classrooms. [FTS-008621-2025](https://www.find-tender.service.gov.uk/Notice/008621-2025)
- **Saw** 2025-05-23: Dacorum Borough Council, ITT for the Procurement of Goods, Services and Works for the following Domestic Lifting Equipment Installation Domestic Lifting Equipment Monitoring Services Domestic Lifting Equipment Refurbishment Domestic Lifting Equipment Servicing | CPV 45453100 50750000 51511000 51511100 71630000 71631000 (OCDS-H6VHTK-052458). [source](https://www.find-tender.service.gov.uk/Notice/026938-2025)  
  **Predicted** If a UK buyer publishes a planned procurement notice (UK3), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-05-23.  
  **Happened** 2025-12-03, 194 days later: Dacorum Borough Council, ITT for the Procurement of Goods, Services and Works for the following Domestic Lifting Equipment Installation Domestic Lifting Equipment Monitoring Services Domestic Lifting Equipment Refurbishment Domestic Lifting Equipment Servicing. [FTS-079427-2025](https://www.find-tender.service.gov.uk/Notice/079427-2025)
- **Saw** 2025-07-08: Cyngor Gwynedd, NMWTRA Control Systems Framework 2025 | CPV 71300000 42961000 45310000 72267100 (OCDS-H6VHTK-055B68). [source](https://www.find-tender.service.gov.uk/Notice/038351-2025)  
  **Predicted** If a UK buyer publishes a planned procurement notice (UK3), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-07-08.  
  **Happened** 2025-07-30, 22 days later: Cyngor Gwynedd, NMWTRA Control Systems Framework 2025. [FTS-044429-2025](https://www.find-tender.service.gov.uk/Notice/044429-2025)
- **Saw** 2025-08-28: LHC Procurement Group for the Welsh Procurement Alliance (WPA), Public Buildings Construction and Infrastructure | CPV 45000000 45216000 79000000 50000000 (OCDS-H6VHTK-054EC8). [source](https://www.find-tender.service.gov.uk/Notice/051955-2025)  
  **Predicted** If a UK buyer publishes a planned procurement notice (UK3), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-08-28.  
  **Happened** 2025-10-21, 54 days later: LHC Procurement Group for the Welsh Procurement Alliance (WPA), Public Buildings Construction and Infrastructure. [FTS-066994-2025](https://www.find-tender.service.gov.uk/Notice/066994-2025)
- **Saw** 2025-09-05: Department for Infrastructure - Water and Departmental Delivery - Rivers Directorate, Portadown Flood Alleviation Scheme Phase 1 | CPV 45200000 45262211 45221111 (OCDS-H6VHTK-0594F5). [source](https://www.find-tender.service.gov.uk/Notice/054291-2025)  
  **Predicted** If a UK buyer publishes a planned procurement notice (UK3), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-09-05.  
  **Happened** 2025-12-08, 94 days later: Department for Infrastructure - Water and Departmental Delivery - Rivers Directorate, Portadown Flood Alleviation Scheme Phase 1. [FTS-080781-2025](https://www.find-tender.service.gov.uk/Notice/080781-2025)

Signals with no tender (false alarms): 2025-02-27 Stoke on Trent City Council (OCDS-H6VHTK-04E843); 2025-05-27 NHS Commercial Solutions (OCDS-H6VHTK-05270A); 2025-08-26 General Pharmaceutical Council (OCDS-H6VHTK-058D6E).
Tenders with no signal (misses): [FTS-112244-2026](https://www.find-tender.service.gov.uk/Notice/112244-2026) 2026-11-26; [FTS-112126-2026](https://www.find-tender.service.gov.uk/Notice/112126-2026) 2026-11-26; [FTS-112161-2026](https://www.find-tender.service.gov.uk/Notice/112161-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-02-24 to 2026-11-26; plus lab/corpus_extra/w4-exhaust-mkt-uk-fts.jsonl (77378 tenders). Thresholds: lab/bench.py, top of file.

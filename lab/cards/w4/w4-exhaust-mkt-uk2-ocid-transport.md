# PROVEN: UK: preliminary market engagement notices (Find a Tender UK2), same procurement (transport only)

**Idea.** A UK buyer that wants to talk to the market before buying publishes a preliminary market engagement notice; the tender notice later appears under the same procurement identifier. It is the same procurement, like a prior notice, but it is outside TED.
**Rule.** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Find a Tender, OCDS bulk files of the Open Contracting Data Registry (publication 41); the same data is in the Find a Tender OCDS API (no key, Open Government Licence v3.0)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 559 in the file, 231 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 44%: 101 of 231 (95% interval 37% to 50%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 85% (316 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 1.15 (95% interval 1.09 to 1.22) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 84 of 277 codes ever seen in a notice |
| Lead time (signal to tender) | median 141.0 days; middle half 87.0 to 201.0; 89% at least 30 days ahead (n=101) |
| Real tenders in scope | 8903; caught 198 (2.2%); missed 8705 |
| Of those in Viran's dataset | 66 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 412 | 31% (127) | 1.7% (155 of 8903) | 1.09 |
| balanced | 365 | 231 | 44% (101) | 2.2% (198 of 8903) | n/a |
| wide | 540 | 79 | 57% (45) | 2.3% (207 of 8903) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 231 scoreable signals (need 30)
- PASS **hit rate**: 44%, 95% interval 37% to 50% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 4 of 213 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 1.9% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 141.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-09-10: before 47% (76 of 162), after 36% (25 of 69)

## Leakage
- Signals with any linked tender: 213. Tender on or before the signal (and none after): 4. Same procedure as the signal: 0. Share not ahead: 1.9%.
- Hits inside 7 days: 2 (2.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 277; already in a notice on or before the signal date: 84; only ever in awards, direct awards or prior notices (no call): 64.

## Out of time
- cut 2025-09-10: before 47% (76 of 162), after 36% (25 of 69). Holds.

## Organisations
- 286 organisations in the signals, 286 found as buyers in the corpus (286 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-03-07: West Yorkshire Combined Authority (or such other successor body, company, organisation who shall have the responsibility of being the contracting authority of the National Police Air Service or any part or parts thereof), BLC0232 The Provision of Fixed Wing Aircraft Maintenance and Continuing Airworthiness Management | CPV 34711110 34730000 34741000 50210000 50211000 50211100 (OCDS-H6VHTK-04EA9E). [source](https://www.find-tender.service.gov.uk/Notice/008382-2025)  
  **Predicted** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-03-07.  
  **Happened** 2025-09-24, 201 days later: West Yorkshire Combined Authority (or such other successor body, company, organisation who shall have the responsibility of being the contracting authority of the National Police Air Service or any part or parts thereof), BLC0232 The Provision of Fixed Wing Aircraft Maintenance and Continuing Airworthiness Management. [FTS-059430-2025](https://www.find-tender.service.gov.uk/Notice/059430-2025)
- **Saw** 2025-03-20: London Borough of Harrow, Hired Passenger Transport (Taxi) Open Framework | CPV 60170000 (OCDS-H6VHTK-04EF7D). [source](https://www.find-tender.service.gov.uk/Notice/010315-2025)  
  **Predicted** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-03-20.  
  **Happened** 2025-04-17, 28 days later: London Borough of Harrow, Hired Passenger Transport (Taxi) Open Framework. [FTS-015750-2025](https://www.find-tender.service.gov.uk/Notice/015750-2025)
- **Saw** 2025-04-07: UK Space Agency, Active Debris Removal (ADR) Phase 3 Research and Development service | CPV 34712000 73100000 73300000 (OCDS-H6VHTK-04FE65). [source](https://www.find-tender.service.gov.uk/Notice/013504-2025)  
  **Predicted** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-04-07.  
  **Happened** 2025-07-03, 87 days later: UK Space Agency, Active Debris Removal (ADR) Phase 3 Research and Development service. [FTS-037004-2025](https://www.find-tender.service.gov.uk/Notice/037004-2025)
- **Saw** 2025-04-17: Westminster City Council, Passenger Transport (Taxis) & Travel Care Open Framework for Vulnerable Children, Young People & Adults | CPV 60120000 (OCDS-H6VHTK-050498). [source](https://www.find-tender.service.gov.uk/Notice/015804-2025)  
  **Predicted** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-04-17.  
  **Happened** 2026-01-22, 280 days later: Westminster City Council, Passenger Transport (Taxis) & Travel Care Open Framework for Vulnerable Children, Young People & Adults. [FTS-005703-2026](https://www.find-tender.service.gov.uk/Notice/005703-2026)
- **Saw** 2025-05-27: THE CHILTERN RAILWAY COMPANY LIMITED, Train Driver Simulators | CPV 34151000 34152000 (OCDS-H6VHTK-0526B2). [source](https://www.find-tender.service.gov.uk/Notice/027625-2025)  
  **Predicted** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-05-27.  
  **Happened** 2025-10-15, 141 days later: THE CHILTERN RAILWAY COMPANY LIMITED, Train Driver Simulators. [FTS-065733-2025](https://www.find-tender.service.gov.uk/Notice/065733-2025)

Signals with no tender (false alarms): 2025-03-07 London Borough of Waltham Forest (OCDS-H6VHTK-04EA5D); 2025-06-25 United Lincolnshire Teaching Hospitals NHS Trust (OCDS-H6VHTK-05539D); 2025-09-12 NETWORK RAIL INFRASTRUCTURE LIMITED (OCDS-H6VHTK-0596A6).
Tenders with no signal (misses): [FTS-112273-2026](https://www.find-tender.service.gov.uk/Notice/112273-2026) 2026-11-26; [FTS-111927-2026](https://www.find-tender.service.gov.uk/Notice/111927-2026) 2026-11-26; [FTS-112188-2026](https://www.find-tender.service.gov.uk/Notice/112188-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-02-24 to 2026-11-26; plus lab/corpus_extra/w4-exhaust-mkt-uk-fts.jsonl (77378 tenders). Thresholds: lab/bench.py, top of file.

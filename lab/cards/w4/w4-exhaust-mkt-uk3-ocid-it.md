# PROVEN: UK: planned procurement notices (Find a Tender UK3), same procurement (it only)

**Idea.** A UK buyer may publish a planned procurement notice to shorten the later tender period; the tender notice later appears under the same procurement identifier.
**Rule.** If a UK buyer publishes a planned procurement notice (UK3), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Find a Tender, OCDS bulk files of the Open Contracting Data Registry (publication 41); the same data is in the Find a Tender OCDS API (no key, Open Government Licence v3.0)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 173 in the file, 86 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 58%: 50 of 86 (95% interval 48% to 68%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 69% (257 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 1.42 (95% interval 1.23 to 1.65) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 59 of 123 codes ever seen in a notice |
| Lead time (signal to tender) | median 48.5 days; middle half 15.2 to 108.5; 66% at least 30 days ahead (n=50) |
| Real tenders in scope | 2764; caught 84 (3.0%); missed 2680 |
| Of those in Viran's dataset | 10 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 124 | 51% (63) | 2.9% (80 of 2764) | 1.20 |
| balanced | 365 | 86 | 58% (50) | 3.0% (84 of 2764) | n/a |
| wide | 540 | 36 | 64% (23) | 3.1% (85 of 2764) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 86 scoreable signals (need 30)
- PASS **hit rate**: 58%, 95% interval 48% to 68% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 3 of 91 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 3.3% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 48.5 days (need 30)
- PASS **holds after the cut date**: cut 2025-08-22: before 57% (34 of 60), after 62% (16 of 26)

## Leakage
- Signals with any linked tender: 91. Tender on or before the signal (and none after): 3. Same procedure as the signal: 0. Share not ahead: 3.3%.
- Hits inside 7 days: 4 (8.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 123; already in a notice on or before the signal date: 59; only ever in awards, direct awards or prior notices (no call): 32.

## Out of time
- cut 2025-08-22: before 57% (34 of 60), after 62% (16 of 26). Holds.

## Organisations
- 111 organisations in the signals, 111 found as buyers in the corpus (111 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-04-24: Mining Remediation Authority, Strategic Systems Development & Support | CPV 72000000 (OCDS-H6VHTK-050731). [source](https://www.find-tender.service.gov.uk/Notice/016866-2025)  
  **Predicted** If a UK buyer publishes a planned procurement notice (UK3), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-04-24.  
  **Happened** 2025-05-09, 15 days later: Mining Remediation Authority, Strategic Systems Development & Support. [FTS-020011-2025](https://www.find-tender.service.gov.uk/Notice/020011-2025)
- **Saw** 2025-05-02: NHS Business Services Authority, Volunteer and Social Impact Platform, and Managed Service | CPV 72260000 48000000 48900000 72000000 72224000 75200000 (OCDS-H6VHTK-050C85). [source](https://www.find-tender.service.gov.uk/Notice/018859-2025)  
  **Predicted** If a UK buyer publishes a planned procurement notice (UK3), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-05-02.  
  **Happened** 2025-05-09, 7 days later: NHS Business Services Authority, Volunteer and Social Impact Platform, and Managed Service. [FTS-020166-2025](https://www.find-tender.service.gov.uk/Notice/020166-2025)
- **Saw** 2025-09-05: Mayor's Office for Policing and Crime, Case File Quality | CPV 72000000 (OCDS-H6VHTK-0594BA). [source](https://www.find-tender.service.gov.uk/Notice/054187-2025)  
  **Predicted** If a UK buyer publishes a planned procurement notice (UK3), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-09-05.  
  **Happened** 2026-02-04, 152 days later: Mayor's Office for Policing and Crime, Case File Quality. [FTS-009885-2026](https://www.find-tender.service.gov.uk/Notice/009885-2026)
- **Saw** 2025-09-12: Intellectual Property Office, Kofax Maintenance & TM10 FileNet | CPV 72267100 (OCDS-H6VHTK-059978). [source](https://www.find-tender.service.gov.uk/Notice/056203-2025)  
  **Predicted** If a UK buyer publishes a planned procurement notice (UK3), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-09-12.  
  **Happened** 2025-10-29, 47 days later: Intellectual Property Office, Kofax Maintenance & TM10 FileNet. [FTS-069471-2025](https://www.find-tender.service.gov.uk/Notice/069471-2025)
- **Saw** 2025-11-12: The Police and Crime Commissioner for Nottinghamshire, Provision of Command and Control Solution | CPV 72000000 (OCDS-H6VHTK-05DFCA). [source](https://www.find-tender.service.gov.uk/Notice/073259-2025)  
  **Predicted** If a UK buyer publishes a planned procurement notice (UK3), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-11-12.  
  **Happened** 2026-02-27, 107 days later: The Police and Crime Commissioner for Nottinghamshire, Provision of Command and Control Solution. [FTS-018136-2026](https://www.find-tender.service.gov.uk/Notice/018136-2026)

Signals with no tender (false alarms): 2025-03-05 The Police and Crime Commissioner for Northumbria (OCDS-H6VHTK-04E9CC); 2025-06-03 Warrington Borough Council (OCDS-H6VHTK-052BA3); 2025-08-18 Department for Business & Trade (OCDS-H6VHTK-0589E0).
Tenders with no signal (misses): [FTS-112227-2026](https://www.find-tender.service.gov.uk/Notice/112227-2026) 2026-11-26; [FTS-112085-2026](https://www.find-tender.service.gov.uk/Notice/112085-2026) 2026-11-26; [FTS-112194-2026](https://www.find-tender.service.gov.uk/Notice/112194-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-02-24 to 2026-11-26; plus lab/corpus_extra/w4-exhaust-mkt-uk-fts.jsonl (77378 tenders). Thresholds: lab/bench.py, top of file.

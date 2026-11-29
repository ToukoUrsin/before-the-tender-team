# PROVEN: UK: preliminary market engagement notices (Find a Tender UK2), same procurement (only notices that state a value)

**Idea.** A UK buyer that wants to talk to the market before buying publishes a preliminary market engagement notice; the tender notice later appears under the same procurement identifier. It is the same procurement, like a prior notice, but it is outside TED.
**Rule.** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Find a Tender, OCDS bulk files of the Open Contracting Data Registry (publication 41); the same data is in the Find a Tender OCDS API (no key, Open Government Licence v3.0)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 8553 in the file, 3631 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 55%: 1986 of 3631 (95% interval 53% to 56%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 84% (240 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 1.16 (95% interval 1.14 to 1.18) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 1300 of 4855 codes ever seen in a notice |
| Lead time (signal to tender) | median 98.0 days; middle half 49.0 to 173.8; 87% at least 30 days ahead (n=1986) |
| Real tenders in scope | 19515; caught 3711 (19%); missed 15804 |
| Of those in Viran's dataset | 147 in scope, 7 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 6069 | 41% (2497) | 16% (3058 of 19515) | 1.06 |
| balanced | 365 | 3631 | 55% (1986) | 19% (3711 of 19515) | n/a |
| wide | 540 | 1157 | 59% (686) | 19% (3799 of 19515) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3631 scoreable signals (need 30)
- PASS **hit rate**: 55%, 95% interval 53% to 56% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 65 of 3919 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 1.7% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 98.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-09-10: before 56% (1431 of 2543), after 51% (555 of 1088)

## Leakage
- Signals with any linked tender: 3919. Tender on or before the signal (and none after): 65. Same procedure as the signal: 0. Share not ahead: 1.7%.
- Hits inside 7 days: 39 (2.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 4855; already in a notice on or before the signal date: 1300; only ever in awards, direct awards or prior notices (no call): 936.

## Out of time
- cut 2025-09-10: before 56% (1431 of 2543), after 51% (555 of 1088). Holds.

## Organisations
- 1379 organisations in the signals, 1378 found as buyers in the corpus (1378 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-09-05: Caerphilly County Borough Council, Purchase of a Schools Management Information System | CPV 31711310 72000000 (OCDS-H6VHTK-059498). [source](https://www.find-tender.service.gov.uk/Notice/054107-2025)  
  **Predicted** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-09-05.  
  **Happened** 2025-12-12, 98 days later: Caerphilly County Borough Council, Purchase of a Schools Management Information System. [FTS-082606-2025](https://www.find-tender.service.gov.uk/Notice/082606-2025)
- **Saw** 2025-09-19: Powys County Council, Support Services Framework for Babies, Children, Young People and Families | CPV 85000000 (OCDS-H6VHTK-059E7C). [source](https://www.find-tender.service.gov.uk/Notice/058278-2025)  
  **Predicted** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-09-19.  
  **Happened** 2025-10-13, 24 days later: Powys County Council, Support Services Framework for Babies, Children, Young People and Families. [FTS-064659-2025](https://www.find-tender.service.gov.uk/Notice/064659-2025)
- **Saw** 2025-10-02: The Council of the Borough of Kirklees, Integrated Resource and Waste Management Services | CPV 90000000 (OCDS-H6VHTK-052174). [source](https://www.find-tender.service.gov.uk/Notice/061560-2025)  
  **Predicted** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-10-02.  
  **Happened** 2026-06-15, 256 days later: The Council of the Borough of Kirklees, Integrated Resource and Waste Management Services. [FTS-056327-2026](https://www.find-tender.service.gov.uk/Notice/056327-2026)
- **Saw** 2025-10-22: BORDER TO COAST PENSIONS PARTNERSHIP LIMITED, Strategic Recruitment Services | CPV 79600000 (OCDS-H6VHTK-05D1EE). [source](https://www.find-tender.service.gov.uk/Notice/067606-2025)  
  **Predicted** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-10-22.  
  **Happened** 2025-12-10, 49 days later: BORDER TO COAST PENSIONS PARTNERSHIP LIMITED, Strategic Recruitment Services. [FTS-081519-2025](https://www.find-tender.service.gov.uk/Notice/081519-2025)
- **Saw** 2025-10-30: Regional Business Services Organisation, Procurement and Logistics Service, External Breast Prosthesis | CPV 33000000 (OCDS-H6VHTK-05D749). [source](https://www.find-tender.service.gov.uk/Notice/069808-2025)  
  **Predicted** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-10-30.  
  **Happened** 2026-04-21, 173 days later: Regional Business Services Organisation, Procurement and Logistics Service, External Breast Prosthesis. [FTS-036276-2026](https://www.find-tender.service.gov.uk/Notice/036276-2026)

Signals with no tender (false alarms): 2025-02-25 Foreign, Commonwealth and Development Office (OCDS-H6VHTK-04E7B2); 2025-06-13 Oxford City Council (OCDS-H6VHTK-051BD6); 2025-09-09 London Borough of Wandsworth (OCDS-H6VHTK-059673).
Tenders with no signal (misses): [FTS-112273-2026](https://www.find-tender.service.gov.uk/Notice/112273-2026) 2026-11-26; [FTS-112171-2026](https://www.find-tender.service.gov.uk/Notice/112171-2026) 2026-11-26; [FTS-112198-2026](https://www.find-tender.service.gov.uk/Notice/112198-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-02-24 to 2026-11-26; plus lab/corpus_extra/w4-exhaust-mkt-uk-fts.jsonl (77378 tenders). Thresholds: lab/bench.py, top of file.

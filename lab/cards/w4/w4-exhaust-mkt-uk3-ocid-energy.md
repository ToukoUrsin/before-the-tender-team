# PARTIAL: UK: planned procurement notices (Find a Tender UK3), same procurement (energy only)

**Idea.** A UK buyer may publish a planned procurement notice to shorten the later tender period; the tender notice later appears under the same procurement identifier.
**Rule.** If a UK buyer publishes a planned procurement notice (UK3), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Find a Tender, OCDS bulk files of the Open Contracting Data Registry (publication 41); the same data is in the Find a Tender OCDS API (no key, Open Government Licence v3.0)

**Verdict: PARTIAL.** fails: enough signals (15 scoreable signals (need 30)); fails: holds after the cut date (cut 2025-08-22: before 80% (8 of 10), after 80% (4 of 5); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 24 in the file, 15 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 80%: 12 of 15 (95% interval 55% to 93%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 76% (73 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 1.30 (95% interval 0.96 to 1.76) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 4 of 16 codes ever seen in a notice |
| Lead time (signal to tender) | median 64.0 days; middle half 27.2 to 93.5; 67% at least 30 days ahead (n=12) |
| Real tenders in scope | 545; caught 14 (2.6%); missed 531 |
| Of those in Viran's dataset | 2 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 18 | 72% (13) | 2.4% (13 of 545) | 1.29 |
| balanced | 365 | 15 | 80% (12) | 2.6% (14 of 545) | n/a |
| wide | 540 | 5 | 80% (4) | 2.6% (14 of 545) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 15 scoreable signals (need 30)
- PASS **hit rate**: 80%, 95% interval 55% to 93% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 14 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 64.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-08-22: before 80% (8 of 10), after 80% (4 of 5); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 14. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 16; already in a notice on or before the signal date: 4; only ever in awards, direct awards or prior notices (no call): 2.

## Out of time
- cut 2025-08-22: before 80% (8 of 10), after 80% (4 of 5); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 21 organisations in the signals, 21 found as buyers in the corpus (21 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-03-12: NORTHERN IRELAND WATER LIMITED, Supply and Delivery of Laboratory Consumables and Chemicals | CPV 65100000 24000000 24300000 24320000 24327000 24900000 (OCDS-H6VHTK-04EBFD). [source](https://www.find-tender.service.gov.uk/Notice/008920-2025)  
  **Predicted** If a UK buyer publishes a planned procurement notice (UK3), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-03-12.  
  **Happened** 2025-07-03, 113 days later: NORTHERN IRELAND WATER LIMITED, Supply and Delivery of Laboratory Consumables and Chemicals. [FTS-037232-2025](https://www.find-tender.service.gov.uk/Notice/037232-2025)
- **Saw** 2025-06-20: Royal Surrey County Hospital NHS Foundation Trust, Solar Panels | CPV 09331000 09332000 (OCDS-H6VHTK-05508D). [source](https://www.find-tender.service.gov.uk/Notice/033928-2025)  
  **Predicted** If a UK buyer publishes a planned procurement notice (UK3), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-06-20.  
  **Happened** 2025-07-15, 25 days later: Royal Surrey County Hospital NHS Foundation Trust, Solar Panels. [FTS-039902-2025](https://www.find-tender.service.gov.uk/Notice/039902-2025)
- **Saw** 2025-07-10: EFFICIENCY EAST MIDLANDS LIMITED, EEM0046 Retrofit, Insulation and Associated Works Framework | CPV 09321000 09330000 42511110 44220000 44620000 45100000 (OCDS-H6VHTK-050AE7). [source](https://www.find-tender.service.gov.uk/Notice/038793-2025)  
  **Predicted** If a UK buyer publishes a planned procurement notice (UK3), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-07-10.  
  **Happened** 2025-09-08, 60 days later: EFFICIENCY EAST MIDLANDS LIMITED, EEM0046 Retrofit, Insulation and Associated Works Framework. [FTS-054651-2025](https://www.find-tender.service.gov.uk/Notice/054651-2025)
- **Saw** 2025-09-09: Caredig Ltd, Award for PV Installation up to 100 Properties | CPV 09331000 09330000 51110000 (OCDS-H6VHTK-05964D). [source](https://www.find-tender.service.gov.uk/Notice/054865-2025)  
  **Predicted** If a UK buyer publishes a planned procurement notice (UK3), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-09-09.  
  **Happened** 2025-10-01, 22 days later: Caredig Ltd, Award for PV Installation up to 100 Properties. [FTS-061438-2025](https://www.find-tender.service.gov.uk/Notice/061438-2025)
- **Saw** 2025-11-03: Kent County Council (t/a Laser), 28-32 Flexible Procurement and Supply of Gas and/or Electricity | CPV 09000000 09310000 09100000 09123000 71314000 71314100 (OCDS-H6VHTK-05D93E). [source](https://www.find-tender.service.gov.uk/Notice/070571-2025)  
  **Predicted** If a UK buyer publishes a planned procurement notice (UK3), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-11-03.  
  **Happened** 2026-01-29, 87 days later: Kent County Council (t/a Laser), 28-32 Flexible Procurement and Supply of Gas and/or Electricity. [FTS-008262-2026](https://www.find-tender.service.gov.uk/Notice/008262-2026)

Signals with no tender (false alarms): 2025-04-14 Radius Housing Association (OCDS-H6VHTK-0502A2); 2025-06-10 United Utilities Water Limited (OCDS-H6VHTK-0545EA); 2025-11-12 UNITED UTILITIES WATER LIMITED (OCDS-H6VHTK-05DF92).
Tenders with no signal (misses): [FTS-112283-2026](https://www.find-tender.service.gov.uk/Notice/112283-2026) 2026-11-26; [FTS-112321-2026](https://www.find-tender.service.gov.uk/Notice/112321-2026) 2026-11-26; [FTS-110742-2026](https://www.find-tender.service.gov.uk/Notice/110742-2026) 2026-11-23.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-02-24 to 2026-11-26; plus lab/corpus_extra/w4-exhaust-mkt-uk-fts.jsonl (77378 tenders). Thresholds: lab/bench.py, top of file.

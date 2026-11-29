# PROVEN: UK: planned procurement notices (Find a Tender UK3), same procurement

**Idea.** A UK buyer may publish a planned procurement notice to shorten the later tender period; the tender notice later appears under the same procurement identifier.
**Rule.** If a UK buyer publishes a planned procurement notice (UK3), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Find a Tender, OCDS bulk files of the Open Contracting Data Registry (publication 41); the same data is in the Find a Tender OCDS API (no key, Open Government Licence v3.0)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1697 in the file, 786 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 60%: 470 of 786 (95% interval 56% to 63%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 79% (343 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 1.23 (95% interval 1.19 to 1.28) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 545 of 1246 codes ever seen in a notice |
| Lead time (signal to tender) | median 49.0 days; middle half 21.2 to 85.0; 67% at least 30 days ahead (n=470) |
| Real tenders in scope | 12392; caught 930 (7.5%); missed 11462 |
| Of those in Viran's dataset | 63 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1256 | 55% (694) | 7.2% (888 of 12392) | 1.11 |
| balanced | 365 | 786 | 60% (470) | 7.5% (930 of 12392) | n/a |
| wide | 540 | 290 | 57% (165) | 7.5% (935 of 12392) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 786 scoreable signals (need 30)
- PASS **hit rate**: 60%, 95% interval 56% to 63% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 36 of 988 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 3.6% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 49.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-09-04: before 58% (320 of 551), after 64% (150 of 235)

## Leakage
- Signals with any linked tender: 988. Tender on or before the signal (and none after): 36. Same procedure as the signal: 0. Share not ahead: 3.6%.
- Hits inside 7 days: 30 (6.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 1246; already in a notice on or before the signal date: 545; only ever in awards, direct awards or prior notices (no call): 258.

## Out of time
- cut 2025-09-04: before 58% (320 of 551), after 64% (150 of 235). Holds.

## Organisations
- 590 organisations in the signals, 589 found as buyers in the corpus (589 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-03-04: Police And Crime Commissioner For Durham, HEALTHCARE AND FORENSIC SERVICES IN CUSTODY | CPV 66162000 85100000 (OCDS-H6VHTK-04E926). [source](https://www.find-tender.service.gov.uk/Notice/007756-2025)  
  **Predicted** If a UK buyer publishes a planned procurement notice (UK3), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-03-04.  
  **Happened** 2025-05-28, 85 days later: Police And Crime Commissioner For Durham, HEALTHCARE AND FORENSIC SERVICES IN CUSTODY. [FTS-028001-2025](https://www.find-tender.service.gov.uk/Notice/028001-2025)
- **Saw** 2025-05-12: Aspire Housing, ID508 Aspire Fleet & Associated services | CPV 50111000 (OCDS-H6VHTK-0510F1). [source](https://www.find-tender.service.gov.uk/Notice/020489-2025)  
  **Predicted** If a UK buyer publishes a planned procurement notice (UK3), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-05-12.  
  **Happened** 2025-05-21, 9 days later: Aspire Housing, ID508 Aspire Fleet & Associated services. [FTS-023588-2025](https://www.find-tender.service.gov.uk/Notice/023588-2025)
- **Saw** 2025-08-26: ASSOCIATED BRITISH PORTS, SUPPLY OF A BATTERY FOR A BATTERY ENERGY STORAGE SYSTEM (BESS) AT THE PORT OF SOUTHAMPTON | CPV 45315300 09300000 31200000 71314000 31422000 (OCDS-H6VHTK-058E0C). [source](https://www.find-tender.service.gov.uk/Notice/051387-2025)  
  **Predicted** If a UK buyer publishes a planned procurement notice (UK3), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-08-26.  
  **Happened** 2025-10-14, 49 days later: ASSOCIATED BRITISH PORTS, SUPPLY OF A BATTERY FOR A BATTERY ENERGY STORAGE SYSTEM (BESS) AT THE PORT OF SOUTHAMPTON. [FTS-065157-2025](https://www.find-tender.service.gov.uk/Notice/065157-2025)
- **Saw** 2025-09-26: NETWORK RAIL INFRASTRUCTURE LIMITED, Eastern Region Mechanical & Electrical Services Framework | CPV 71315000 50531200 50324200 45259000 50711000 50710000 (OCDS-H6VHTK-0527A8). [source](https://www.find-tender.service.gov.uk/Notice/060209-2025)  
  **Predicted** If a UK buyer publishes a planned procurement notice (UK3), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-09-26.  
  **Happened** 2026-03-02, 157 days later: NETWORK RAIL INFRASTRUCTURE LIMITED, Eastern Region Mechanical & Electrical Services Framework. [FTS-018197-2026](https://www.find-tender.service.gov.uk/Notice/018197-2026)
- **Saw** 2025-10-21: Wrexham County Borough Council, Provision of Counselling Supervision Services | CPV 85000000 (OCDS-H6VHTK-05D093). [source](https://www.find-tender.service.gov.uk/Notice/067032-2025)  
  **Predicted** If a UK buyer publishes a planned procurement notice (UK3), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-10-21.  
  **Happened** 2025-11-11, 21 days later: Wrexham County Borough Council, Provision of Counselling Supervision Services. [FTS-072613-2025](https://www.find-tender.service.gov.uk/Notice/072613-2025)

Signals with no tender (false alarms): 2025-02-25 Nottingham University Hospital NHS Trust (OCDS-H6VHTK-04E7D6); 2025-05-27 NHS Commercial Solutions (OCDS-H6VHTK-05232B); 2025-08-15 Exeter City Council (OCDS-H6VHTK-0588A7).
Tenders with no signal (misses): [FTS-112244-2026](https://www.find-tender.service.gov.uk/Notice/112244-2026) 2026-11-26; [FTS-112126-2026](https://www.find-tender.service.gov.uk/Notice/112126-2026) 2026-11-26; [FTS-111913-2026](https://www.find-tender.service.gov.uk/Notice/111913-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-02-24 to 2026-11-26; plus lab/corpus_extra/w4-exhaust-mkt-uk-fts.jsonl (77378 tenders). Thresholds: lab/bench.py, top of file.

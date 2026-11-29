# PROVEN: UK: preliminary market engagement notices (Find a Tender UK2), same procurement (other only)

**Idea.** A UK buyer that wants to talk to the market before buying publishes a preliminary market engagement notice; the tender notice later appears under the same procurement identifier. It is the same procurement, like a prior notice, but it is outside TED.
**Rule.** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Find a Tender, OCDS bulk files of the Open Contracting Data Registry (publication 41); the same data is in the Find a Tender OCDS API (no key, Open Government Licence v3.0)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 7711 in the file, 3318 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 46%: 1510 of 3318 (95% interval 44% to 47%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 83% (216 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 1.17 (95% interval 1.16 to 1.19) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 977 of 3666 codes ever seen in a notice |
| Lead time (signal to tender) | median 98.0 days; middle half 51.0 to 165.0; 87% at least 30 days ahead (n=1510) |
| Real tenders in scope | 20304; caught 2777 (14%); missed 17527 |
| Of those in Viran's dataset | 143 in scope, 3 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 5435 | 35% (1894) | 12% (2338 of 20304) | 1.06 |
| balanced | 365 | 3318 | 46% (1510) | 14% (2777 of 20304) | n/a |
| wide | 540 | 1119 | 47% (524) | 14% (2821 of 20304) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3318 scoreable signals (need 30)
- PASS **hit rate**: 46%, 95% interval 44% to 47% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 54 of 2916 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 1.9% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 98.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-09-09: before 46% (1076 of 2335), after 44% (434 of 983)

## Leakage
- Signals with any linked tender: 2916. Tender on or before the signal (and none after): 54. Same procedure as the signal: 0. Share not ahead: 1.9%.
- Hits inside 7 days: 29 (1.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 3666; already in a notice on or before the signal date: 977; only ever in awards, direct awards or prior notices (no call): 750.

## Out of time
- cut 2025-09-09: before 46% (1076 of 2335), after 44% (434 of 983). Holds.

## Organisations
- 1358 organisations in the signals, 1357 found as buyers in the corpus (1357 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-04-02: Westminster City Council, Women’s Supported Accommodation | CPV 85000000 (OCDS-H6VHTK-04FC4A). [source](https://www.find-tender.service.gov.uk/Notice/012636-2025)  
  **Predicted** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-04-02.  
  **Happened** 2025-12-11, 253 days later: Westminster City Council, Women’s Supported Accommodation. [FTS-081892-2025](https://www.find-tender.service.gov.uk/Notice/081892-2025)
- **Saw** 2025-05-28: Swale Borough Council, Swale Leisure Centres Contract | CPV 92000000 (OCDS-H6VHTK-0527FF). [source](https://www.find-tender.service.gov.uk/Notice/028129-2025)  
  **Predicted** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-05-28.  
  **Happened** 2025-07-18, 51 days later: Swale Borough Council, Swale Leisure Centres Contract. [FTS-041183-2025](https://www.find-tender.service.gov.uk/Notice/041183-2025)
- **Saw** 2025-06-13: Warwickshire County Council, Warwickshire Children and Young People's Early Intervention Mental Health Service (getting advice and help) | CPV 85000000 98000000 (OCDS-H6VHTK-05488E). [source](https://www.find-tender.service.gov.uk/Notice/032300-2025)  
  **Predicted** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-06-13.  
  **Happened** 2025-09-19, 98 days later: Warwickshire County Council, Warwickshire Children and Young People's Early Intervention Mental Health Service (getting advice and help). [FTS-058164-2025](https://www.find-tender.service.gov.uk/Notice/058164-2025)
- **Saw** 2025-06-13: MAG AIRPORT LIMITED, Carbon Offsets & Carbon Removals Framework | CPV 90731210 (OCDS-H6VHTK-054836). [source](https://www.find-tender.service.gov.uk/Notice/032146-2025)  
  **Predicted** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-06-13.  
  **Happened** 2025-11-25, 165 days later: MAG AIRPORT LIMITED, Carbon Offsets & Carbon Removals Framework. [FTS-076806-2025](https://www.find-tender.service.gov.uk/Notice/076806-2025)
- **Saw** 2025-08-19: Yorkshire Purchasing Organisation, YPO 001236 Electronic Office Supplies 4 | CPV 22000000 30100000 30200000 31710000 32550000 35331500 (OCDS-H6VHTK-058A71). [source](https://www.find-tender.service.gov.uk/Notice/049800-2025)  
  **Predicted** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-08-19.  
  **Happened** 2025-09-12, 24 days later: Yorkshire Purchasing Organisation, YPO 001236 Electronic Office Supplies 4. [FTS-056289-2025](https://www.find-tender.service.gov.uk/Notice/056289-2025)

Signals with no tender (false alarms): 2025-02-24 Kent County Council (OCDS-H6VHTK-04E799); 2025-06-04 NETWORK RAIL INFRASTRUCTURE LIMITED (OCDS-H6VHTK-052C42); 2025-09-01 Westmorland and Furness Council (OCDS-H6VHTK-0591A5).
Tenders with no signal (misses): [FTS-112273-2026](https://www.find-tender.service.gov.uk/Notice/112273-2026) 2026-11-26; [FTS-112171-2026](https://www.find-tender.service.gov.uk/Notice/112171-2026) 2026-11-26; [FTS-112161-2026](https://www.find-tender.service.gov.uk/Notice/112161-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-02-24 to 2026-11-26; plus lab/corpus_extra/w4-exhaust-mkt-uk-fts.jsonl (77378 tenders). Thresholds: lab/bench.py, top of file.

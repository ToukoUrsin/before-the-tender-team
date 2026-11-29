# PROVEN: UK: preliminary market engagement notices (Find a Tender UK2), same procurement (medical only)

**Idea.** A UK buyer that wants to talk to the market before buying publishes a preliminary market engagement notice; the tender notice later appears under the same procurement identifier. It is the same procurement, like a prior notice, but it is outside TED.
**Rule.** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Find a Tender, OCDS bulk files of the Open Contracting Data Registry (publication 41); the same data is in the Find a Tender OCDS API (no key, Open Government Licence v3.0)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 511 in the file, 239 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 41%: 98 of 239 (95% interval 35% to 47%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 87% (267 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 1.10 (95% interval 1.04 to 1.17) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 86 of 247 codes ever seen in a notice |
| Lead time (signal to tender) | median 132.0 days; middle half 55.2 to 196.8; 86% at least 30 days ahead (n=98) |
| Real tenders in scope | 4613; caught 175 (3.8%); missed 4438 |
| Of those in Viran's dataset | 36 in scope, 1 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 357 | 29% (103) | 2.8% (127 of 4613) | 1.04 |
| balanced | 365 | 239 | 41% (98) | 3.8% (175 of 4613) | n/a |
| wide | 540 | 85 | 35% (30) | 4.0% (184 of 4613) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 239 scoreable signals (need 30)
- PASS **hit rate**: 41%, 95% interval 35% to 47% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 3 of 187 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 1.6% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 132.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-09-01: before 41% (69 of 168), after 41% (29 of 71)

## Leakage
- Signals with any linked tender: 187. Tender on or before the signal (and none after): 3. Same procedure as the signal: 0. Share not ahead: 1.6%.
- Hits inside 7 days: 1 (1.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 247; already in a notice on or before the signal date: 86; only ever in awards, direct awards or prior notices (no call): 60.

## Out of time
- cut 2025-09-01: before 41% (69 of 168), after 41% (29 of 71). Holds.

## Organisations
- 161 organisations in the signals, 161 found as buyers in the corpus (161 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-03-05: NHS Wales Shared Services Partnership-Procurement Services (hosted by Velindre University NHS Trust), CLI-FTS-58614 Insulin Pumps, CGM, Associated Diabetes Consumables and Tech | CPV 33000000 (OCDS-H6VHTK-04E9D4). [source](https://www.find-tender.service.gov.uk/Notice/008064-2025)  
  **Predicted** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-03-05.  
  **Happened** 2025-07-15, 132 days later: NHS Wales Shared Services Partnership-Procurement Services (hosted by Velindre University NHS Trust), CLI-FTS-58614 Insulin Pumps, CGM, Associated Diabetes Consumables and Tech. [FTS-040071-2025](https://www.find-tender.service.gov.uk/Notice/040071-2025)
- **Saw** 2025-04-30: KCH Interventional Facilities Management LLP, Replacement of Neuro Robot & Associated Services | CPV 33100000 (OCDS-H6VHTK-050A99). [source](https://www.find-tender.service.gov.uk/Notice/018141-2025)  
  **Predicted** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-04-30.  
  **Happened** 2025-05-21, 21 days later: KCH Interventional Facilities Management LLP, Replacement of Neuro Robot & Associated Services. [FTS-024053-2025](https://www.find-tender.service.gov.uk/Notice/024053-2025)
- **Saw** 2025-06-12: SUPPLY CHAIN COORDINATION LIMITED, Total Cardiology and Vascular Solutions | CPV 33000000 33100000 33123000 33123200 33123210 33124000 (OCDS-H6VHTK-051DC3). [source](https://www.find-tender.service.gov.uk/Notice/032080-2025)  
  **Predicted** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-06-12.  
  **Happened** 2026-03-18, 279 days later: SUPPLY CHAIN COORDINATION LIMITED, Total Cardiology and Vascular Solutions. [FTS-024865-2026](https://www.find-tender.service.gov.uk/Notice/024865-2026)
- **Saw** 2025-10-24: NHS England, NHS National Framework for Transition Products (Nintedanib and Dalbavancin) | CPV 33600000 (OCDS-H6VHTK-05D361). [source](https://www.find-tender.service.gov.uk/Notice/068187-2025)  
  **Predicted** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-10-24.  
  **Happened** 2025-12-18, 55 days later: NHS England, NHS National Framework for Transition Products (Nintedanib and Dalbavancin). [FTS-084554-2025](https://www.find-tender.service.gov.uk/Notice/084554-2025)
- **Saw** 2025-11-14: Belfast Health & Social Care Trust, Nebuliser System for Inhaled Bronchodilator Drugs with Enhanced Lung Deposition | CPV 33100000 33140000 33171210 33157000 33195000 33195110 (OCDS-H6VHTK-05E128). [source](https://www.find-tender.service.gov.uk/Notice/073855-2025)  
  **Predicted** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-11-14.  
  **Happened** 2026-05-29, 196 days later: Belfast Health & Social Care Trust, Nebuliser System for Inhaled Bronchodilator Drugs with Enhanced Lung Deposition. [FTS-050947-2026](https://www.find-tender.service.gov.uk/Notice/050947-2026)

Signals with no tender (false alarms): 2025-03-04 Business Services Organisation, Procurement and Logistics Service (OCDS-H6VHTK-04E923); 2025-05-08 University Hospitals of Derby and Burton NHS Foundation Trust (OCDS-H6VHTK-050F22); 2025-08-22 University Hospitals Birmingham NHS Foundation Trust (OCDS-H6VHTK-058D25).
Tenders with no signal (misses): [FTS-112273-2026](https://www.find-tender.service.gov.uk/Notice/112273-2026) 2026-11-26; [FTS-111927-2026](https://www.find-tender.service.gov.uk/Notice/111927-2026) 2026-11-26; [FTS-112188-2026](https://www.find-tender.service.gov.uk/Notice/112188-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-02-24 to 2026-11-26; plus lab/corpus_extra/w4-exhaust-mkt-uk-fts.jsonl (77378 tenders). Thresholds: lab/bench.py, top of file.

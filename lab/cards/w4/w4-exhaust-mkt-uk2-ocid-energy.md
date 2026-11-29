# PROVEN: UK: preliminary market engagement notices (Find a Tender UK2), same procurement (energy only)

**Idea.** A UK buyer that wants to talk to the market before buying publishes a preliminary market engagement notice; the tender notice later appears under the same procurement identifier. It is the same procurement, like a prior notice, but it is outside TED.
**Rule.** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Find a Tender, OCDS bulk files of the Open Contracting Data Registry (publication 41); the same data is in the Find a Tender OCDS API (no key, Open Government Licence v3.0)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 183 in the file, 81 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 41%: 33 of 81 (95% interval 31% to 52%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 80% (267 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 1.23 (95% interval 1.10 to 1.37) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 15 of 69 codes ever seen in a notice |
| Lead time (signal to tender) | median 158.0 days; middle half 96.0 to 212.0; 85% at least 30 days ahead (n=33) |
| Real tenders in scope | 4778; caught 55 (1.1%); missed 4723 |
| Of those in Viran's dataset | 19 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 127 | 25% (32) | 0.8% (37 of 4778) | 1.09 |
| balanced | 365 | 81 | 41% (33) | 1.1% (55 of 4778) | n/a |
| wide | 540 | 26 | 62% (16) | 1.2% (56 of 4778) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 81 scoreable signals (need 30)
- PASS **hit rate**: 41%, 95% interval 31% to 52% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 57 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 158.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-10-01: before 46% (26 of 57), after 29% (7 of 24)

## Leakage
- Signals with any linked tender: 57. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 3 (9.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 69; already in a notice on or before the signal date: 15; only ever in awards, direct awards or prior notices (no call): 12.

## Out of time
- cut 2025-10-01: before 46% (26 of 57), after 29% (7 of 24). Holds.

## Organisations
- 138 organisations in the signals, 138 found as buyers in the corpus (138 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-03-20: Solihull Metropolitan Borough Council, SOL - Your Future Chelmsley Wood & Building Retrofit Pilot 2025 | CPV 09000000 71000000 73000000 (OCDS-H6VHTK-04EF92). [source](https://www.find-tender.service.gov.uk/Notice/010347-2025)  
  **Predicted** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-03-20.  
  **Happened** 2025-06-24, 96 days later: Solihull Metropolitan Borough Council, SOL - Your Future Chelmsley Wood & Building Retrofit Pilot 2025. [FTS-034724-2025](https://www.find-tender.service.gov.uk/Notice/034724-2025)
- **Saw** 2025-04-08: Department of Finance, DoF - Collaborative Arrangement - Provision of Natural Gas 2026 -2029 (ID 5828888) | CPV 09121000 09121200 09123000 (OCDS-H6VHTK-04FF04). [source](https://www.find-tender.service.gov.uk/Notice/013736-2025)  
  **Predicted** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-04-08.  
  **Happened** 2025-11-06, 212 days later: Department of Finance, DoF - Collaborative Arrangement - Provision of Natural Gas 2026 -2029 (ID 5828888). [FTS-071692-2025](https://www.find-tender.service.gov.uk/Notice/071692-2025)
- **Saw** 2025-04-17: NORTHERN IRELAND WATER LIMITED, T101 Satellite Imagery Leakage Detection Services | CPV 65000000 65100000 65110000 65111000 65130000 35120000 (OCDS-H6VHTK-0504D7). [source](https://www.find-tender.service.gov.uk/Notice/015907-2025)  
  **Predicted** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-04-17.  
  **Happened** 2025-09-22, 158 days later: NORTHERN IRELAND WATER LIMITED, T101 Satellite Imagery Leakage Detection Services. [FTS-058585-2025](https://www.find-tender.service.gov.uk/Notice/058585-2025)
- **Saw** 2025-07-16: NETWORK RAIL INFRASTRUCTURE LIMITED, DPPA framework (Supplier funded On-site renewables) | CPV 09310000 09330000 31440000 31121300 (OCDS-H6VHTK-056076). [source](https://www.find-tender.service.gov.uk/Notice/040580-2025)  
  **Predicted** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-07-16.  
  **Happened** 2026-04-01, 259 days later: NETWORK RAIL INFRASTRUCTURE LIMITED, DPPA framework (Supplier funded On-site renewables). [FTS-030444-2026](https://www.find-tender.service.gov.uk/Notice/030444-2026)
- **Saw** 2025-10-09: UNIVERSITY OF SHEFFIELD, 4855/AMRC/GM/2025 Kiln Modification for Hydrogen / Natural Gas Mix R2 | CPV 09123000 24111600 24311800 39300000 42663000 45259300 (OCDS-H6VHTK-05AB86). [source](https://www.find-tender.service.gov.uk/Notice/063672-2025)  
  **Predicted** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-10-09.  
  **Happened** 2025-10-16, 7 days later: UNIVERSITY OF SHEFFIELD, 4855/AMRC/GM/2025 Kiln Modification for Hydrogen / Natural Gas Mix R2. [FTS-065851-2025](https://www.find-tender.service.gov.uk/Notice/065851-2025)

Signals with no tender (false alarms): 2025-02-25 Crawley Borough Council (OCDS-H6VHTK-04E7D8); 2025-06-27 Cornwall Council (OCDS-H6VHTK-055544); 2025-10-03 Oxfordshire County Council (OCDS-H6VHTK-05A7E3).
Tenders with no signal (misses): [FTS-112273-2026](https://www.find-tender.service.gov.uk/Notice/112273-2026) 2026-11-26; [FTS-112188-2026](https://www.find-tender.service.gov.uk/Notice/112188-2026) 2026-11-26; [FTS-112171-2026](https://www.find-tender.service.gov.uk/Notice/112171-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-02-24 to 2026-11-26; plus lab/corpus_extra/w4-exhaust-mkt-uk-fts.jsonl (77378 tenders). Thresholds: lab/bench.py, top of file.

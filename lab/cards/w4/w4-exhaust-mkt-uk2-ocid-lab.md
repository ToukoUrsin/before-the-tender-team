# PARTIAL: UK: preliminary market engagement notices (Find a Tender UK2), same procurement (lab only)

**Idea.** A UK buyer that wants to talk to the market before buying publishes a preliminary market engagement notice; the tender notice later appears under the same procurement identifier. It is the same procurement, like a prior notice, but it is outside TED.
**Rule.** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Find a Tender, OCDS bulk files of the Open Contracting Data Registry (publication 41); the same data is in the Find a Tender OCDS API (no key, Open Government Licence v3.0)

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (8 of 65 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)); fails: signal really ahead of the tender (12% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 194 in the file, 72 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 31%: 22 of 72 (95% interval 21% to 42%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 90% (253 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 1.08 (95% interval 0.99 to 1.18) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 21 of 83 codes ever seen in a notice |
| Lead time (signal to tender) | median 71.5 days; middle half 35.0 to 116.0; 77% at least 30 days ahead (n=22) |
| Real tenders in scope | 2826; caught 47 (1.7%); missed 2779 |
| Of those in Viran's dataset | 40 in scope, 1 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 122 | 29% (35) | 1.6% (44 of 2826) | 1.01 |
| balanced | 365 | 72 | 31% (22) | 1.7% (47 of 2826) | n/a |
| wide | 540 | 20 | 35% (7) | 1.7% (49 of 2826) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 72 scoreable signals (need 30)
- PASS **hit rate**: 31%, 95% interval 21% to 42% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 8 of 65 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 12% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 71.5 days (need 30)
- PASS **holds after the cut date**: cut 2025-10-07: before 26% (13 of 50), after 41% (9 of 22)

## Leakage
- Signals with any linked tender: 65. Tender on or before the signal (and none after): 8. Same procedure as the signal: 0. Share not ahead: 12%.
- Hits inside 7 days: 1 (4.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 83; already in a notice on or before the signal date: 21; only ever in awards, direct awards or prior notices (no call): 18.

## Out of time
- cut 2025-10-07: before 26% (13 of 50), after 41% (9 of 22). Holds.

## Organisations
- 101 organisations in the signals, 101 found as buyers in the corpus (101 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-04-15: Defence Equipment and Support, 714597452 - Handheld Metal, Low Metal Detector | CPV 38546100 35124000 (OCDS-H6VHTK-0502F9). [source](https://www.find-tender.service.gov.uk/Notice/015140-2025)  
  **Predicted** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-04-15.  
  **Happened** 2025-05-07, 22 days later: Defence Equipment and Support, 714597452 - Handheld Metal, Low Metal Detector. [FTS-019314-2025](https://www.find-tender.service.gov.uk/Notice/019314-2025)
- **Saw** 2025-08-14: CENTRE FOR PROCESS INNOVATION LIMITED, Supply of A high resolution mass spectrometer | CPV 38000000 (OCDS-H6VHTK-0587C1). [source](https://www.find-tender.service.gov.uk/Notice/048688-2025)  
  **Predicted** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-08-14.  
  **Happened** 2026-01-08, 147 days later: CENTRE FOR PROCESS INNOVATION LIMITED, Supply of A high resolution mass spectrometer. [FTS-001397-2026](https://www.find-tender.service.gov.uk/Notice/001397-2026)
- **Saw** 2025-10-16: Guy's and St Thomas' NHS Foundation Trust, Environment Monitoring System for St Thomas' Lower Ground Floor | CPV 38344000 (OCDS-H6VHTK-05CE1E). [source](https://www.find-tender.service.gov.uk/Notice/065976-2025)  
  **Predicted** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-10-16.  
  **Happened** 2025-11-17, 32 days later: Guy's and St Thomas' NHS Foundation Trust, Environment Monitoring System for St Thomas' Lower Ground Floor. [FTS-074422-2025](https://www.find-tender.service.gov.uk/Notice/074422-2025)
- **Saw** 2025-10-29: NETWORK RAIL INFRASTRUCTURE LIMITED, Provision of Services for Drugs & Alcohol Testing and Medication Advice Line | CPV 38544000 85100000 (OCDS-H6VHTK-05D47B). [source](https://www.find-tender.service.gov.uk/Notice/069309-2025)  
  **Predicted** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-10-29.  
  **Happened** 2026-01-06, 69 days later: NETWORK RAIL INFRASTRUCTURE LIMITED, Provision of Services for Drugs & Alcohol Testing and Medication Advice Line. [FTS-000790-2026](https://www.find-tender.service.gov.uk/Notice/000790-2026)
- **Saw** 2025-11-25: Queen's University Belfast, 250293 AMIC Chemically Assisted Ion Beam Etching (CAIBE) Tool | CPV 38000000 (OCDS-H6VHTK-05E7EE). [source](https://www.find-tender.service.gov.uk/Notice/076702-2025)  
  **Predicted** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-11-25.  
  **Happened** 2026-02-19, 86 days later: Queen's University Belfast, 250293 AMIC Chemically Assisted Ion Beam Etching (CAIBE) Tool. [FTS-015323-2026](https://www.find-tender.service.gov.uk/Notice/015323-2026)

Signals with no tender (false alarms): 2025-03-10 SEVERN TRENT WATER LIMITED (OCDS-H6VHTK-04EADE); 2025-07-07 SEVERN TRENT WATER LIMITED (OCDS-H6VHTK-055AB6); 2025-09-25 UNITED KINGDOM NATIONAL NUCLEAR LABORATORY LIMITED (OCDS-H6VHTK-05A19E).
Tenders with no signal (misses): [FTS-112080-2026](https://www.find-tender.service.gov.uk/Notice/112080-2026) 2026-11-26; [FTS-112096-2026](https://www.find-tender.service.gov.uk/Notice/112096-2026) 2026-11-26; [FTS-112100-2026](https://www.find-tender.service.gov.uk/Notice/112100-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-02-24 to 2026-11-26; plus lab/corpus_extra/w4-exhaust-mkt-uk-fts.jsonl (77378 tenders). Thresholds: lab/bench.py, top of file.

# PROVEN: UK: planned procurement notices (Find a Tender UK3), same procurement (other only)

**Idea.** A UK buyer may publish a planned procurement notice to shorten the later tender period; the tender notice later appears under the same procurement identifier.
**Rule.** If a UK buyer publishes a planned procurement notice (UK3), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Find a Tender, OCDS bulk files of the Open Contracting Data Registry (publication 41); the same data is in the Find a Tender OCDS API (no key, Open Government Licence v3.0)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1027 in the file, 480 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 60%: 289 of 480 (95% interval 56% to 64%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 79% (335 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 1.23 (95% interval 1.18 to 1.29) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 339 of 777 codes ever seen in a notice |
| Lead time (signal to tender) | median 48.0 days; middle half 21.0 to 82.0; 66% at least 30 days ahead (n=289) |
| Real tenders in scope | 10221; caught 591 (5.8%); missed 9630 |
| Of those in Viran's dataset | 46 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 778 | 58% (453) | 5.6% (569 of 10221) | 1.09 |
| balanced | 365 | 480 | 60% (289) | 5.8% (591 of 10221) | n/a |
| wide | 540 | 183 | 55% (101) | 5.8% (594 of 10221) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 480 scoreable signals (need 30)
- PASS **hit rate**: 60%, 95% interval 56% to 64% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 25 of 630 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 4.0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 48.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-09-02: before 59% (201 of 338), after 62% (88 of 142)

## Leakage
- Signals with any linked tender: 630. Tender on or before the signal (and none after): 25. Same procedure as the signal: 0. Share not ahead: 4.0%.
- Hits inside 7 days: 20 (6.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 777; already in a notice on or before the signal date: 339; only ever in awards, direct awards or prior notices (no call): 147.

## Out of time
- cut 2025-09-02: before 59% (201 of 338), after 62% (88 of 142). Holds.

## Organisations
- 429 organisations in the signals, 428 found as buyers in the corpus (428 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-05-16: Ministry of Defence, PROVISION OF CADAVERIC FACILITIES AND RESOURCES IN SUPPORT OF THE DEFENCE MEDICAL ACADEMY | CPV 98390000 (OCDS-H6VHTK-0515B0). [source](https://www.find-tender.service.gov.uk/Notice/022166-2025)  
  **Predicted** If a UK buyer publishes a planned procurement notice (UK3), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-05-16.  
  **Happened** 2025-10-09, 146 days later: Ministry of Defence, PROVISION OF CADAVERIC FACILITIES AND RESOURCES IN SUPPORT OF THE DEFENCE MEDICAL ACADEMY. [FTS-063673-2025](https://www.find-tender.service.gov.uk/Notice/063673-2025)
- **Saw** 2025-06-18: NHS England, Choices College - BSL Communication Support - South Tyneside - 2025/26 AY | CPV 80000000 (OCDS-H6VHTK-054F69). [source](https://www.find-tender.service.gov.uk/Notice/033483-2025)  
  **Predicted** If a UK buyer publishes a planned procurement notice (UK3), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-06-18.  
  **Happened** 2025-07-09, 21 days later: NHS England, Choices College - BSL Communication Support - South Tyneside - 2025/26 AY. [FTS-038653-2025](https://www.find-tender.service.gov.uk/Notice/038653-2025)
- **Saw** 2025-08-19: London Borough of Merton, Grounds Maintenance 2026 | CPV 77314000 (OCDS-H6VHTK-051411). [source](https://www.find-tender.service.gov.uk/Notice/049911-2025)  
  **Predicted** If a UK buyer publishes a planned procurement notice (UK3), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-08-19.  
  **Happened** 2025-08-27, 8 days later: London Borough of Merton, Grounds Maintenance 2026. [FTS-051585-2025](https://www.find-tender.service.gov.uk/Notice/051585-2025)
- **Saw** 2025-10-14: HEART ACADEMIES TRUST, IT Neutral Vendor | CPV 30000000 31000000 32000000 42960000 48000000 50300000 (OCDS-H6VHTK-05CC2A). [source](https://www.find-tender.service.gov.uk/Notice/065123-2025)  
  **Predicted** If a UK buyer publishes a planned procurement notice (UK3), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-10-14.  
  **Happened** 2025-12-01, 48 days later: HEART ACADEMIES TRUST, IT Neutral Vendor. [FTS-078592-2025](https://www.find-tender.service.gov.uk/Notice/078592-2025)
- **Saw** 2025-11-12: Outwood Grange Academies Trust, The Provision of Audio-Visual Equipment, Installation and Support | CPV 32321200 (OCDS-H6VHTK-05DF22). [source](https://www.find-tender.service.gov.uk/Notice/072998-2025)  
  **Predicted** If a UK buyer publishes a planned procurement notice (UK3), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-11-12.  
  **Happened** 2026-02-02, 82 days later: Outwood Grange Academies Trust, The Provision of Audio-Visual Equipment, Installation and Support. [FTS-008716-2026](https://www.find-tender.service.gov.uk/Notice/008716-2026)

Signals with no tender (false alarms): 2025-02-25 Nottingham University Hospital NHS Trust (OCDS-H6VHTK-04E7D6); 2025-05-20 Sovereign Network Group (OCDS-H6VHTK-051879); 2025-08-06 Solihull MBC (OCDS-H6VHTK-0582BD).
Tenders with no signal (misses): [FTS-112244-2026](https://www.find-tender.service.gov.uk/Notice/112244-2026) 2026-11-26; [FTS-112126-2026](https://www.find-tender.service.gov.uk/Notice/112126-2026) 2026-11-26; [FTS-111913-2026](https://www.find-tender.service.gov.uk/Notice/111913-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-02-24 to 2026-11-26; plus lab/corpus_extra/w4-exhaust-mkt-uk-fts.jsonl (77378 tenders). Thresholds: lab/bench.py, top of file.

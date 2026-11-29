# PARTIAL: UK: planned procurement notices (Find a Tender UK3), same procurement (lab only)

**Idea.** A UK buyer may publish a planned procurement notice to shorten the later tender period; the tender notice later appears under the same procurement identifier.
**Rule.** If a UK buyer publishes a planned procurement notice (UK3), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Find a Tender, OCDS bulk files of the Open Contracting Data Registry (publication 41); the same data is in the Find a Tender OCDS API (no key, Open Government Licence v3.0)

**Verdict: PARTIAL.** fails: enough signals (3 scoreable signals (need 30)); fails: hit rate (33%, 95% interval 6.2% to 79% (lower end must reach 10%)); fails: holds after the cut date (cut 2025-08-20: before 0% (0 of 2), after 100% (1 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 22 in the file, 3 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 33%: 1 of 3 (95% interval 6.2% to 79%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 67% (60 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 1.00 (95% interval 0.34 to 2.93) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 6 of 10 codes ever seen in a notice |
| Lead time (signal to tender) | median 71.0 days; middle half 71.0 to 71.0; 100% at least 30 days ahead (n=1) |
| Real tenders in scope | 398; caught 7 (1.8%); missed 391 |
| Of those in Viran's dataset | 2 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 13 | 23% (3) | 1.8% (7 of 398) | 1.00 |
| balanced | 365 | 3 | 33% (1) | 1.8% (7 of 398) | n/a |
| wide | 540 | 1 | 0% (0) | 1.8% (7 of 398) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 3 scoreable signals (need 30)
- FAIL **hit rate**: 33%, 95% interval 6.2% to 79% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 7 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 71.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-08-20: before 0% (0 of 2), after 100% (1 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 7. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 10; already in a notice on or before the signal date: 6; only ever in awards, direct awards or prior notices (no call): 3.

## Out of time
- cut 2025-08-20: before 0% (0 of 2), after 100% (1 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 16 organisations in the signals, 16 found as buyers in the corpus (16 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-10-27: NETWORK RAIL INFRASTRUCTURE LIMITED, Provision of Services for Drugs & Alcohol Testing and Medication Advice Line | CPV 38544000 85100000 (OCDS-H6VHTK-05D47B). [source](https://www.find-tender.service.gov.uk/Notice/068670-2025)  
  **Predicted** If a UK buyer publishes a planned procurement notice (UK3), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-10-27.  
  **Happened** 2026-01-06, 71 days later: NETWORK RAIL INFRASTRUCTURE LIMITED, Provision of Services for Drugs & Alcohol Testing and Medication Advice Line. [FTS-000790-2026](https://www.find-tender.service.gov.uk/Notice/000790-2026)

Signals with no tender (false alarms): 2025-05-30 UNITED UTILITIES WATER LIMITED (OCDS-H6VHTK-052978); 2025-08-20 General Pharmaceutical Council (OCDS-H6VHTK-058AE7).
Tenders with no signal (misses): [FTS-112033-2026](https://www.find-tender.service.gov.uk/Notice/112033-2026) 2026-11-26; [FTS-111398-2026](https://www.find-tender.service.gov.uk/Notice/111398-2026) 2026-11-25; [FTS-111811-2026](https://www.find-tender.service.gov.uk/Notice/111811-2026) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-02-24 to 2026-11-26; plus lab/corpus_extra/w4-exhaust-mkt-uk-fts.jsonl (77378 tenders). Thresholds: lab/bench.py, top of file.

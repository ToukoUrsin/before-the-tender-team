# PARTIAL: UK: CQC rates an NHS hospital service Inadequate and tells the trust to fix named equipment or premises

**Idea.** A CQC inspection report that rates an NHS hospital service Inadequate lists what the trust must do. When a "must" action names equipment, a building part or premises, the trust should buy or build it.
**Rule.** If a CQC inspection report that rates an NHS hospital service Inadequate tells the trust it must fix a named piece of equipment, building part or premises, that trust publishes a tender, prior notice or market engagement naming the same thing within 730 days.
**Kind of demand.** not stated. **Join.** same organisation plus the rule. **Source.** CQC "Latest ratings" file of 2 November 2026 (all 331,664 location rating rows) plus the inspection reports of the NHS locations rated Inadequate

**Verdict: PARTIAL.** fails: enough signals (6 scoreable signals (need 30)); fails: hit rate (0%, 95% interval 0% to 39% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 0.50 (95% interval 0.02 to 12.63) over a baseline of 8.3%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 0.71 (95% interval 0.02 to 23.06) over a baseline of 3.3%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (n/a of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)); fails: lead time (median None days (need 30)); fails: holds after the cut date (cut 2024-02-14: before 0% (0 of 5), after 0% (0 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 8 in the file, 6 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 0%: 0 of 6 (95% interval 0% to 39%) |
| Baseline 1: same organisations, random days away from the signal's own window | 8.3% (organisation level; after the signal: 0%; n=6) |
| Baseline 2: matched organisations without the signal | 3.3% (26 control organisations) |
| Same organisations, same length of time just before the signal | 17% |
| Lift over random days | 0.50 (95% interval 0.02 to 12.63) |
| Lift over matched organisations | 0.71 (95% interval 0.02 to 23.06) |
| Lead time (signal to tender) | median None days; middle half None to None; n/a at least 30 days ahead (n=0) |
| Real tenders in scope | 305; caught 0 (0%); missed 305 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 8 | 0% (0) | 0% (0 of 305) | 0.61 |
| balanced | 730 | 6 | 0% (0) | 0% (0 of 305) | 0.50 |
| wide | 1095 | 3 | 0% (0) | 0% (0 of 305) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 6 scoreable signals (need 30)
- FAIL **hit rate**: 0%, 95% interval 0% to 39% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.50 (95% interval 0.02 to 12.63) over a baseline of 8.3%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.71 (95% interval 0.02 to 23.06) over a baseline of 3.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: n/a of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median None days (need 30)
- FAIL **holds after the cut date**: cut 2024-02-14: before 0% (0 of 5), after 0% (0 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 0. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: n/a.
- Hits inside 7 days: 0 (n/a). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-02-14: before 0% (0 of 5), after 0% (0 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 7 organisations in the signals, 7 found as buyers in the corpus (7 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened

Signals with no tender (false alarms): 2019-04-05 Sandwell and West Birmingham Hospitals NHS Trust (CQC-RXK02-2019); 2023-07-28 Manchester University NHS Foundation Trust (CQC-R0A05-2023); 2024-02-14 University Hospitals Sussex NHS Foundation Trust (CQC-RYR18-2024).
Tenders with no signal (misses): [FTS-111103-2026](https://www.find-tender.service.gov.uk/Notice/111103-2026) 2026-11-24; [FTS-110546-2026](https://www.find-tender.service.gov.uk/Notice/110546-2026) 2026-11-23; [FTS-108938-2026](https://www.find-tender.service.gov.uk/Notice/108938-2026) 2026-11-17.

Corpus: 4,720,359 notices (2,120,847 calls), 2017-01-01 to 2026-11-27; plus lab/corpus_extra/w4sa-audits-uk-nhs-trust-cf-fts.jsonl (33114 tenders). Thresholds: lab/bench.py, top of file.

# PARTIAL: UK: contract change notice (UK10) that extends a contract until a re-procurement is done

**Idea.** A buyer that extends a contract "until the new procurement is finished" has told the market that a tender is coming.
**Rule.** If a UK buyer publishes a contract change notice (UK10) that extends a contract until a re-procurement, expect a Find a Tender tender notice from the same buyer naming the same object, under a different procurement identifier, within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Find a Tender (Procurement Act 2023 notices), list from the Find a Tender OCDS data; reason, dates and CPV from the OCDS bulk files of the Open Contracting Data Registry (Open Government Licence v3.0)

**Verdict: PARTIAL.** fails: enough signals (2 scoreable signals (need 30)); fails: hit rate (0%, 95% interval 0% to 66% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.00 (95% interval 0.03 to 35.82) over a baseline of 0%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.00 (95% interval 0.03 to 35.82) over a baseline of 0%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (n/a of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)); fails: lead time (median None days (need 30)); fails: holds after the cut date (cut 2026-02-06: before 0% (0 of 1), after 0% (0 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 11 in the file, 2 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 0%: 0 of 2 (95% interval 0% to 66%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0% (organisation level; after the signal: 0%; n=2) |
| Baseline 2: matched organisations without the signal | 0% (45 control organisations) |
| Same organisations, same length of time just before the signal | 50% |
| Lift over random days | 1.00 (95% interval 0.03 to 35.82) |
| Lift over matched organisations | 1.00 (95% interval 0.03 to 35.82) |
| Lead time (signal to tender) | median None days; middle half None to None; n/a at least 30 days ahead (n=0) |
| Real tenders in scope | 105; caught 0 (0%); missed 105 |
| Of those in Viran's dataset | 1 in scope, 0 caught |

## What to tune: how long we wait for the new tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 4 | 0% (0) | 0% (0 of 105) | 0.89 |
| balanced | 180 | 2 | 0% (0) | 0% (0 of 105) | 1.00 |
| wide | 365 | 0 | n/a (0) | 0% (0 of 105) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 2 scoreable signals (need 30)
- FAIL **hit rate**: 0%, 95% interval 0% to 66% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.00 (95% interval 0.03 to 35.82) over a baseline of 0%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.00 (95% interval 0.03 to 35.82) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: n/a of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median None days (need 30)
- FAIL **holds after the cut date**: cut 2026-02-06: before 0% (0 of 1), after 0% (0 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 0. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: n/a.
- Hits inside 7 days: 0 (n/a). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 11.

## Out of time
- cut 2026-02-06: before 0% (0 of 1), after 0% (0 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 9 organisations in the signals, 9 found as buyers in the corpus (9 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened

Signals with no tender (false alarms): 2026-02-06 Transport for London (011087-2026); 2026-05-28 South Gloucestershire Council (050365-2026).
Tenders with no signal (misses): [fts:112703-2026](https://www.find-tender.service.gov.uk/Notice/112703-2026) 2026-11-27; [fts:112033-2026](https://www.find-tender.service.gov.uk/Notice/112033-2026) 2026-11-26; [fts:112240-2026](https://www.find-tender.service.gov.uk/Notice/112240-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-01 to 2026-11-28; plus lab/corpus_extra/uk-fts-full.jsonl (346545 tenders). Thresholds: lab/bench.py, top of file.

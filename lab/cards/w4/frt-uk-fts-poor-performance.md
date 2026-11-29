# PARTIAL: UK: contract performance notice (UK9) with a score below target or a breach

**Idea.** A supplier that misses its published KPIs or breaches the contract is on the way out: the buyer re-tenders.
**Rule.** If a UK buyer publishes a contract performance notice (UK9) with a KPI score below target or a breach, expect a Find a Tender tender notice from the same buyer naming the same object, under a different procurement identifier, within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Find a Tender (Procurement Act 2023 notices), list from the Find a Tender OCDS data; reason, dates and CPV from the OCDS bulk files of the Open Contracting Data Registry (Open Government Licence v3.0)

**Verdict: PARTIAL.** fails: enough signals (1 scoreable signals (need 30)); fails: hit rate (0%, 95% interval 0% to 79% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.00 (95% interval 0.03 to 29.81) over a baseline of 0%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.00 (95% interval 0.03 to 29.81) over a baseline of 0%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (n/a of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)); fails: lead time (median None days (need 30)); fails: holds after the cut date (cut 2026-04-08: before 0% (0 of 1), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 19 in the file, 1 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 0%: 0 of 1 (95% interval 0% to 79%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0% (organisation level; after the signal: 0%; n=1) |
| Baseline 2: matched organisations without the signal | 0% (70 control organisations) |
| Same organisations, same length of time just before the signal | 0% |
| Lift over random days | 1.00 (95% interval 0.03 to 29.81) |
| Lift over matched organisations | 1.00 (95% interval 0.03 to 29.81) |
| Lead time (signal to tender) | median None days; middle half None to None; n/a at least 30 days ahead (n=0) |
| Real tenders in scope | 302; caught 0 (0%); missed 302 |
| Of those in Viran's dataset | 3 in scope, 0 caught |

## What to tune: how long we wait for the new tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 7 | 0% (0) | 0% (0 of 302) | 0.52 |
| balanced | 180 | 1 | 0% (0) | 0% (0 of 302) | 1.00 |
| wide | 365 | 0 | n/a (0) | 0% (0 of 302) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 1 scoreable signals (need 30)
- FAIL **hit rate**: 0%, 95% interval 0% to 79% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.00 (95% interval 0.03 to 29.81) over a baseline of 0%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.00 (95% interval 0.03 to 29.81) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: n/a of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median None days (need 30)
- FAIL **holds after the cut date**: cut 2026-04-08: before 0% (0 of 1), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 0. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: n/a.
- Hits inside 7 days: 0 (n/a). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 19.

## Out of time
- cut 2026-04-08: before 0% (0 of 1), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 16 organisations in the signals, 16 found as buyers in the corpus (16 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened

Signals with no tender (false alarms): 2026-04-08 Ministry of Housing, Communities & Local Government (031793-2026).
Tenders with no signal (misses): [fts:112403-2026](https://www.find-tender.service.gov.uk/Notice/112403-2026) 2026-11-27; [fts:112516-2026](https://www.find-tender.service.gov.uk/Notice/112516-2026) 2026-11-27; [fts:112652-2026](https://www.find-tender.service.gov.uk/Notice/112652-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-01 to 2026-11-28; plus lab/corpus_extra/uk-fts-full.jsonl (346545 tenders). Thresholds: lab/bench.py, top of file.

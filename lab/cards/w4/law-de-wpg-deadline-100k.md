# PARTIAL: Germany: cities over 100,000 with no heat-plan tender 12 months before the 30 Jun 2026 deadline

**Idea.** A city over 100,000 inhabitants that has not tendered its municipal heat plan one year before the legal deadline must do so in the last year.
**Rule.** If a German city over 100,000 inhabitants has no heat-plan call by 30 Jun 2025, expect its call for municipal heat planning within 365 days, before the 30 Jun 2026 deadline.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Wärmeplanungsgesetz § 4 Abs. 2 Nr. 1 + Destatis city list

**Verdict: PARTIAL.** fails: hit rate (0%, 95% interval 0% to 6.5% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 0.43 (95% interval 0.02 to 11.53) over a baseline of 1.2%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.00 (95% interval 0.02 to 49.52) over a baseline of 0%; need 1.5 with the lower end above 1.2); fails: lead time (median None days (need 30)); fails: holds after the cut date (cut 2025-06-30: before 0% (0 of 55), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 57 in the file, 55 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 0%: 0 of 55 (95% interval 0% to 6.5%) |
| Baseline 1: same organisations, random days away from the signal's own window | 1.2% (organisation level; after the signal: 0%; n=55) |
| Baseline 2: matched organisations without the signal | 0% (5 control organisations) |
| Same organisations, same length of time just before the signal | 1.8% |
| Lift over random days | 0.43 (95% interval 0.02 to 11.53) |
| Lift over matched organisations | 1.00 (95% interval 0.02 to 49.52) |
| Lead time (signal to tender) | median None days; middle half None to None; n/a at least 30 days ahead (n=0) |
| Real tenders in scope | 1; caught 0 (0%); missed 1 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long after the rule start we wait (183 = half a year, 365 = to the deadline, 516 = to 27 Nov 2026)
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 183 | 55 | 0% (0) | 0% (0 of 1) | 0.74 |
| balanced | 365 | 55 | 0% (0) | 0% (0 of 1) | 0.43 |
| wide | 516 | 0 | n/a (0) | 100% (1 of 1) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 55 scoreable signals (need 30)
- FAIL **hit rate**: 0%, 95% interval 0% to 6.5% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.43 (95% interval 0.02 to 11.53) over a baseline of 1.2%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.00 (95% interval 0.02 to 49.52) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median None days (need 30)
- FAIL **holds after the cut date**: cut 2025-06-30: before 0% (0 of 55), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 1. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (n/a). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-06-30: before 0% (0 of 55), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 57 organisations in the signals, 55 found as buyers in the corpus (52 exact name, 3 by name inside name, 0 by key words, 0 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened

Signals with no tender (false alarms): 2025-06-30 Stadt Berlin; 2025-06-30 Stadt Braunschweig; 2025-06-30 Stadt Neuss.
Tenders with no signal (misses): [ted:564560-2026](https://ted.europa.eu/en/notice/-/detail/564560-2026) 2026-08-14.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

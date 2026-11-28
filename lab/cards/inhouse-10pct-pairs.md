# PARTIAL: Finland: in-house contracts that the 10% ownership rule ends (matched pairs)

**Idea.** Finnish buyers owning less than 10% of an in-house company must re-tender what they buy from it by fixed legal dates.
**Rule.** If a Finnish buyer holds an in-house contract that the 10% rule ends, expect its competition notice for the same service within 730 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** State Treasury (Valtiokonttori) register of in-house contracts; Finnish procurement act amendment

**Verdict: PARTIAL.** fails: complete signal list (only signals already matched to a tender: no hit rate can be computed); fails: enough signals (0 scoreable signals (need 30)); fails: hit rate (n/a, 95% interval n/a to n/a (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched); fails: beats the same organisations on random days (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)); fails: beats matched organisations without the signal (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)); fails: lead time (median None days (need 30)); fails: holds after the cut date (no cut possible)

| | |
|---|---|
| Signals | 16 in the file, 0 can be scored (window closed, source link present, inside the corpus) **matched pairs only: no hit rate** |
| A matching tender followed | n/a: 0 of 0 (95% interval n/a to n/a) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (75 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Lead time (signal to tender) | median None days; middle half None to None; n/a at least 30 days ahead (n=0) |
| Real tenders in scope | 358; caught 358 (100%); missed 0 |
| Of those in Viran's dataset | 30 in scope, 30 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 0 | n/a (0) | 100% (358 of 358) | n/a |
| balanced | 730 | 0 | n/a (0) | 100% (358 of 358) | n/a |
| wide | 1460 | 0 | n/a (0) | 100% (358 of 358) | n/a |

## Checks
- FAIL **complete signal list**: only signals already matched to a tender: no hit rate can be computed
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 0 scoreable signals (need 30)
- FAIL **hit rate**: n/a, 95% interval n/a to n/a (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched
- FAIL **beats the same organisations on random days**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- FAIL **beats matched organisations without the signal**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median None days (need 30)
- FAIL **holds after the cut date**: no cut possible

## Leakage
- Signals with any linked tender: 16. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (n/a). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- no cut possible. Not enough signals to say.

## Organisations
- 16 organisations in the signals, 16 found as buyers in the corpus (16 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened

## Earlier claim
- {"where": "signals/proof/inhouse-10pct.md", "n_signals": null, "hit_rate": null, "median_lead_days": 130, "baseline": null, "verdict": "PARTIAL", "text": "register of 3,313 in-house contracts with end and target dates; 15 dated TED pairs that follow the law, median about 130 days; no lab or medtech tender has followed yet (health in-house companies have until 2029-07-01)"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

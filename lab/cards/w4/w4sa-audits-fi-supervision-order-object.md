# PARTIAL: Finland: care supervisor orders a wellbeing county to fix a named system, building or device

**Idea.** Supervision orders with a deadline or conditional fine force the county to act. If the order names a system, building or device, a purchase should follow.
**Rule.** If the Finnish health and social care supervisor (Valvira, a regional state administrative agency or, from 2026, Lupa- ja valvontavirasto) orders a wellbeing county to put a named system, building or device in order by a deadline, that county publishes a tender naming the same object within 730 days.
**Kind of demand.** not stated. **Join.** same organisation plus the rule. **Source.** All press releases of Aluehallintovirasto 2020-2025 (3,657), Valvira 2021-08 to 2025 (68) and Lupa- ja valvontavirasto 2026 (284) on sttinfo.fi

**Verdict: PARTIAL.** fails: enough signals (0 scoreable signals (need 30)); fails: hit rate (n/a, 95% interval n/a to n/a (lower end must reach 10%)); fails: beats the same organisations on random days (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)); fails: beats matched organisations without the signal (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)); fails: signal really ahead of the tender (n/a of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)); fails: lead time (median None days (need 30)); fails: holds after the cut date (no cut possible)

| | |
|---|---|
| Signals | 3 in the file, 0 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | n/a: 0 of 0 (95% interval n/a to n/a) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (11 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Lead time (signal to tender) | median None days; middle half None to None; n/a at least 30 days ahead (n=0) |
| Real tenders in scope | 249; caught 0 (0%); missed 249 |
| Of those in Viran's dataset | 30 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 0 | n/a (0) | 0% (0 of 249) | n/a |
| balanced | 730 | 0 | n/a (0) | 0% (0 of 249) | n/a |
| wide | 1095 | 0 | n/a (0) | 0% (0 of 249) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 0 scoreable signals (need 30)
- FAIL **hit rate**: n/a, 95% interval n/a to n/a (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- FAIL **beats matched organisations without the signal**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: n/a of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median None days (need 30)
- FAIL **holds after the cut date**: no cut possible

## Leakage
- Signals with any linked tender: 0. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: n/a.
- Hits inside 7 days: 0 (n/a). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- no cut possible. Not enough signals to say.

## Organisations
- 3 organisations in the signals, 3 found as buyers in the corpus (3 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
Tenders with no signal (misses): [ted:824677-2026](https://ted.europa.eu/en/notice/-/detail/824677-2026) 2026-11-27; [ted:825213-2026](https://ted.europa.eu/en/notice/-/detail/825213-2026) 2026-11-27; [ted:821671-2026](https://ted.europa.eu/en/notice/-/detail/821671-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

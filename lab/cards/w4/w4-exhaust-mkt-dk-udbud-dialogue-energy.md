# PARTIAL: Denmark: market-dialogue and hearing notices on udbud.dk, then the call for the same object (energy only)

**Idea.** A Danish buyer that announces a market dialogue or puts its tender material out for hearing is weeks or months from the call for the same thing.
**Rule.** If a Danish buyer publishes a market-dialogue or hearing notice on udbud.dk, expect its call whose title or description contains the two rarest words of the notice's title, on udbud.dk or TED within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** udbud.dk (Denmark, national portal) public search API, no login

**Verdict: PARTIAL.** fails: enough signals (3 scoreable signals (need 30)); fails: hit rate (0%, 95% interval 0% to 56% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 0.33 (95% interval 0.02 to 5.97) over a baseline of 33%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.00 (95% interval 0.03 to 39.13) over a baseline of 0%; need 1.5 with the lower end above 1.2); fails: lead time (median None days (need 30)); fails: holds after the cut date (cut 2024-01-22: before 0% (0 of 2), after 0% (0 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 6 in the file, 3 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 0%: 0 of 3 (95% interval 0% to 56%) |
| Baseline 1: same organisations, random days away from the signal's own window | 33% (organisation level; after the signal: 0%; n=3) |
| Baseline 2: matched organisations without the signal | 0% (27 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | 0.33 (95% interval 0.02 to 5.97) |
| Lift over matched organisations | 1.00 (95% interval 0.03 to 39.13) |
| Lead time (signal to tender) | median None days; middle half None to None; n/a at least 30 days ahead (n=0) |
| Real tenders in scope | 1136; caught 7 (0.6%); missed 1129 |
| Of those in Viran's dataset | 59 in scope, 0 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 6 | 33% (2) | 0.6% (7 of 1136) | 1.73 |
| balanced | 365 | 3 | 0% (0) | 0.6% (7 of 1136) | 0.33 |
| wide | 540 | 3 | 0% (0) | 0.6% (7 of 1136) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 3 scoreable signals (need 30)
- FAIL **hit rate**: 0%, 95% interval 0% to 56% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.33 (95% interval 0.02 to 5.97) over a baseline of 33%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.00 (95% interval 0.03 to 39.13) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median None days (need 30)
- FAIL **holds after the cut date**: cut 2024-01-22: before 0% (0 of 2), after 0% (0 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 3. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (n/a). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-01-22: before 0% (0 of 2), after 0% (0 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 6 organisations in the signals, 6 found as buyers in the corpus (4 exact name, 0 by name inside name, 0 by key words, 2 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened

Signals with no tender (false alarms): 2024-01-18 Region Midtjylland (3FF77C84-3C3B-4048-90A3-619909A31527); 2024-01-22 Billund Lufthavn A/S (B177708E-1A45-40F2-BF31-2FABCB8FD99C); 2024-03-25 Danish Ministry of Defence Acquisition and Logistics Organisation (110A848C-1021-4867-AF7F-8AD7B08B60EC).
Tenders with no signal (misses): [ted:825077-2026](https://ted.europa.eu/en/notice/-/detail/825077-2026) 2026-11-27; [ted:825479-2026](https://ted.europa.eu/en/notice/-/detail/825479-2026) 2026-11-27; [ted:825567-2026](https://ted.europa.eu/en/notice/-/detail/825567-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-10-25 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-mkt-dk-udbud-calls.jsonl (10390 tenders). Thresholds: lab/bench.py, top of file.

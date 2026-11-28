# PARTIAL: Germany: federal research grants (Förderkennzeichen) for equipment and infrastructure

**Idea.** A German institute that gets a large federal grant for a device, lab or platform quotes the grant number in the tender that spends it.
**Rule.** If a federal grant of EUR 1m or more for equipment or infrastructure starts, expect a TED contract notice quoting its grant number within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Förderkatalog of the German federal government (foerderportal.bund.de)

**Verdict: PARTIAL.** fails: enough signals (0 scoreable signals (need 30)); fails: hit rate (n/a, 95% interval n/a to n/a (lower end must reach 10%)); fails: the code is not in tenders before the signal (0 of 0 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)); fails: signal dates are public dates (92 of 92 dates are estimates and the file does not say how late the real public day can be (limit 10%)); fails: signal really ahead of the tender (n/a of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)); fails: lead time (median None days (need 30)); fails: holds after the cut date (no cut possible)

| | |
|---|---|
| Signals | 92 in the file, 0 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | n/a: 0 of 0 (95% interval n/a to n/a) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (203 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Placebo: the code in a notice on or before the signal date | 0 of 1 codes ever seen in a notice |
| Lead time (signal to tender) | median None days; middle half None to None; n/a at least 30 days ahead (n=0) |
| Real tenders in scope | 1259; caught 0 (0%); missed 1259 |
| Of those in Viran's dataset | 7 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 0 | n/a (0) | 0% (0 of 1259) | n/a |
| balanced | 730 | 0 | n/a (0) | 0% (0 of 1259) | n/a |
| wide | 1095 | 0 | n/a (0) | 0% (0 of 1259) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 0 scoreable signals (need 30)
- FAIL **hit rate**: n/a, 95% interval n/a to n/a (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 0 of 0 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- FAIL **signal dates are public dates**: 92 of 92 dates are estimates and the file does not say how late the real public day can be (limit 10%)
- FAIL **signal really ahead of the tender**: n/a of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median None days (need 30)
- FAIL **holds after the cut date**: no cut possible

## Leakage
- Signals with any linked tender: 0. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: n/a.
- Hits inside 7 days: 0 (n/a). Signals dated by an archive copy or an estimate: 92. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 1; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 1.

## Out of time
- no cut possible. Not enough signals to say.

## Organisations
- 79 organisations in the signals, 79 found as buyers in the corpus (63 exact name, 16 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
Tenders with no signal (misses): [ted:825718-2026](https://ted.europa.eu/en/notice/-/detail/825718-2026) 2026-11-27; [ted:825774-2026](https://ted.europa.eu/en/notice/-/detail/825774-2026) 2026-11-27; [ted:826194-2026](https://ted.europa.eu/en/notice/-/detail/826194-2026) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/de-fkz.md; signals_summary.csv row de-fkz", "n_signals": 92, "hit_rate": null, "median_lead_days": 418, "baseline": null, "verdict": "PARTIAL", "text": "FKZ part: 12 matched pairs on TED, tender a median 418 days after the grant start; the register has no approval date. DFG part (not in this file): 17 of 70 Clusters of Excellence had a DFG-run tender quoting the cluster number within 11 months of the funding start"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

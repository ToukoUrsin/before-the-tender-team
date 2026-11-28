# PARTIAL: Finland: in-house contracts the buyer says it will replace by tender

**Idea.** Finnish buyers owning under 10% of an in-house company filed which contracts they extend and how they will replace them; rows marked 'tender' carry the buyer's own target date.
**Rule.** If a Finnish buyer files that it will replace an in-house contract by tender, expect its competition, prior notice or direct-award notice in the same CPV division before its own target date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** State Treasury (Valtiokonttori) register 'Poikkeuksellisesti jatkettavat sidosyksikkösopimukset' (downloaded 2026-11-28)

**Verdict: PARTIAL.** fails: enough signals (0 scoreable signals (need 30)); fails: hit rate (n/a, 95% interval n/a to n/a (lower end must reach 10%)); fails: beats the same organisations on random days (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)); fails: beats matched organisations without the signal (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)); fails: lead time (median None days (need 30)); fails: holds after the cut date (no cut possible)

| | |
|---|---|
| Signals | 291 in the file, 0 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | n/a: 0 of 0 (95% interval n/a to n/a) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (331 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Lead time (signal to tender) | median None days; middle half None to None; n/a at least 30 days ahead (n=0) |
| Real tenders in scope | 752; caught 94 (12%); missed 658 |
| Of those in Viran's dataset | 64 in scope, 7 caught |

## What to tune: days after the buyer's own target date we still count
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | -180 | 5 | 0% (0) | 12% (91 of 752) | n/a |
| balanced | 0 | 0 | n/a (0) | 12% (94 of 752) | n/a |
| wide | 180 | 0 | n/a (0) | 12% (94 of 752) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 0 scoreable signals (need 30)
- FAIL **hit rate**: n/a, 95% interval n/a to n/a (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- FAIL **beats matched organisations without the signal**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: 291 of 291 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median None days (need 30)
- FAIL **holds after the cut date**: no cut possible

## Leakage
- Signals with any linked tender: 101. Tender on or before the signal (and none after): 48. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (n/a). Signals dated by an archive copy or an estimate: 291. Signals that are themselves tender-portal notices: 0.

## Out of time
- no cut possible. Not enough signals to say.

## Organisations
- 216 organisations in the signals, 204 found as buyers in the corpus (67 exact name, 1 by name inside name, 0 by key words, 136 by national id); 12 not found.

## Examples: what we saw, what we predicted, what happened
Tenders with no signal (misses): [ted:824677-2026](https://ted.europa.eu/en/notice/-/detail/824677-2026) 2026-11-27; [ted:824972-2026](https://ted.europa.eu/en/notice/-/detail/824972-2026) 2026-11-27; [ted:824976-2026](https://ted.europa.eu/en/notice/-/detail/824976-2026) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/inhouse-10pct.md, Measured numbers", "n_signals": 291, "hit_rate": 0.216, "median_lead_days": 130, "baseline": 0.156, "verdict": "PARTIAL", "text": "since 2026-06-18, 63 of 291 buyer x service pairs planning a tender (21.6%) already have a TED notice of the same buyer in the same CPV family; ICT 41/149 (27.5%); baselines: all Finnish buyers 15.6% for ICT, register buyers with any plan 23.3%. The flag adds about 4 points. 15 dated pairs, median about 130 days from the law."}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

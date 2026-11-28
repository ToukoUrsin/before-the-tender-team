# PARTIAL: Finland: a buyer starts paying a procurement consultancy

**Idea.** When a public buyer starts paying a procurement consultancy it has not used for a year, a tender run by that consultancy follows.
**Rule.** If a Finnish buyer starts paying a procurement consultancy after 12 months without, expect a notice from that buyer that names the consultancy within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Tutkihankintoja open purchase-invoice data (Hansel / State Treasury): Finnish state agencies, Helsinki, some counties

**Verdict: PARTIAL.** fails: hit rate (0%, 95% interval 0% to 5.4% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.00 (95% interval 0.02 to 49.68) over a baseline of 0%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.00 (95% interval 0.02 to 49.68) over a baseline of 0%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (n/a of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)); fails: lead time (median None days (need 30)); fails: holds after the cut date (cut 2024-11-20: before 0% (0 of 47), after 0% (0 of 20); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 90 in the file, 67 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 0%: 0 of 67 (95% interval 0% to 5.4%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0% (organisation level; after the signal: 0%; n=67) |
| Baseline 2: matched organisations without the signal | 0% (157 control organisations) |
| Same organisations, same length of time just before the signal | 0% |
| Lift over random days | 1.00 (95% interval 0.02 to 49.68) |
| Lift over matched organisations | 1.00 (95% interval 0.02 to 49.68) |
| Lead time (signal to tender) | median None days; middle half None to None; n/a at least 30 days ahead (n=0) |
| Real tenders in scope | 2824; caught 0 (0%); missed 2824 |
| Of those in Viran's dataset | 149 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 71 | 0% (0) | 0% (0 of 2824) | 1.00 |
| balanced | 335 | 67 | 0% (0) | 0% (0 of 2824) | 1.00 |
| wide | 700 | 47 | 0% (0) | 0% (0 of 2824) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 67 scoreable signals (need 30)
- FAIL **hit rate**: 0%, 95% interval 0% to 5.4% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.00 (95% interval 0.02 to 49.68) over a baseline of 0%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.00 (95% interval 0.02 to 49.68) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 90 of 90 dates are estimates; scored 0 days later, the latest day they can have become public
- FAIL **signal really ahead of the tender**: n/a of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median None days (need 30)
- FAIL **holds after the cut date**: cut 2024-11-20: before 0% (0 of 47), after 0% (0 of 20); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 0. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: n/a.
- Hits inside 7 days: 0 (n/a). Signals dated by an archive copy or an estimate: 90. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-11-20: before 0% (0 of 47), after 0% (0 of 20); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 44 organisations in the signals, 41 found as buyers in the corpus (40 exact name, 1 by name inside name, 0 by key words, 0 by national id); 3 not found.

## Examples: what we saw, what we predicted, what happened

Signals with no tender (false alarms): 2021-03-10 Vantaa; 2022-07-02 Tilastokeskus; 2024-07-03 Kilpailu- ja kuluttajavirasto.
Tenders with no signal (misses): [ted:824677-2026](https://ted.europa.eu/en/notice/-/detail/824677-2026) 2026-11-27; [ted:825213-2026](https://ted.europa.eu/en/notice/-/detail/825213-2026) 2026-11-27; [ted:827374-2026](https://ted.europa.eu/en/notice/-/detail/827374-2026) 2026-11-27.

## Earlier claim
- {"where": "signals_summary.csv row purchase-invoices; purchase-invoices.md forward test", "n_signals": 79, "hit_rate": 0.08, "median_lead_days": 56, "baseline": 0.06, "verdict": "PARTIAL", "text": "6 of 79 engagement starts (8%) followed within 365 days by a TED notice naming that consultancy; with EUR 2,000+ in 90 days 5 of 41 (12%); baseline months 173/2,903 = 6.0% vs start months 11/79 = 13.9% (any of the 6 consultancies)"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

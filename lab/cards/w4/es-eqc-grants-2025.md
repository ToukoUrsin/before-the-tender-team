# PARTIAL: Spain: research agency equipment grants (EQC code), 2025 call

**Idea.** When the Spanish State Research Agency lists a research body for an equipment grant, that body will tender the instrument and quote the grant code in the notice.
**Rule.** If a research body is on the AEI equipment grant list, expect its tender (TED contract notice) quoting the same EQC code within 540 days of the list.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** AEI "Adquisición de equipamiento científico-técnico" resolution PDFs (copies hosted by Universidad de Málaga)

**Verdict: PARTIAL.** fails: complete tender list (only matched tenders exist for this source: no baseline); fails: enough signals (0 scoreable signals (need 30)); fails: hit rate (n/a, 95% interval n/a to n/a (lower end must reach 10%)); fails: lead time (median None days (need 30)); fails: holds after the cut date (no cut possible)

| | |
|---|---|
| Signals | 266 in the file, 0 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | n/a: 0 of 0 (95% interval n/a to n/a) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Placebo: the code in a notice on or before the signal date | 0 of 8 codes ever seen in a notice |
| Lead time (signal to tender) | median None days; middle half None to None; n/a at least 30 days ahead (n=0) |
| Real tenders in scope | 227; caught 7 (3.1%); missed 220 |
| Of those in Viran's dataset | 10 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 0 | n/a (0) | 3.1% (7 of 227) | n/a |
| balanced | 540 | 0 | n/a (0) | 3.1% (7 of 227) | n/a |
| wide | 730 | 0 | n/a (0) | 3.1% (7 of 227) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- FAIL **complete tender list**: only matched tenders exist for this source: no baseline
- FAIL **enough signals**: 0 scoreable signals (need 30)
- FAIL **hit rate**: n/a, 95% interval n/a to n/a (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 6 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: 266 of 266 dates are estimates; scored 14 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median None days (need 30)
- FAIL **holds after the cut date**: no cut possible

## Leakage
- Signals with any linked tender: 6. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (n/a). Signals dated by an archive copy or an estimate: 266. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 8; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 2.

## Out of time
- no cut possible. Not enough signals to say.

## Organisations
- 75 organisations in the signals, 74 found as buyers in the corpus (2 exact name, 2 by name inside name, 1 by key words, 69 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
Tenders with no signal (misses): [ted:816330-2026](https://ted.europa.eu/en/notice/-/detail/816330-2026) 2026-11-24; [ted:804670-2026](https://ted.europa.eu/en/notice/-/detail/804670-2026) 2026-11-19; [ted:805865-2026](https://ted.europa.eu/en/notice/-/detail/805865-2026) 2026-11-19.

## Earlier claim
- {"where": "signals_summary.csv row es-aei-equipment; WRITEUP.md section 2 row Spain; AUDIT.md sections 0, 2, 3", "n_signals": 266, "hit_rate": 0.03, "median_lead_days": 194, "baseline": null, "verdict": "PROVEN", "text": "2025 call: 8 of 266 so far, median 194 days from 2026-04-17; 258 open predictions"}

Corpus: 4,720,359 notices (2,120,847 calls), 2018-10-02 to 2026-11-27; plus lab/corpus_extra/w4-near-miss-es-eqc-notices.jsonl (35963 tenders). Thresholds: lab/bench.py, top of file.

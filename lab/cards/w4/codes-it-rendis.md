# PARTIAL: Italy: soil-protection intervention codes (ReNDiS) in ministry funding decrees, then a competitive procedure quoting the code

**Idea.** Every landslide and flood-defence job the environment ministry finances carries a register code like 19IR123/G1. Funding decrees list the codes; regions and municipalities quote the code years later when they buy the design and the works.
**Rule.** If the Italian environment ministry lists a soil-protection intervention code in a funding decree, expect a competitive procedure quoting that code within six years.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** ISPRA ReNDiS, list of funding decrees (rendisweb, altri_dec)

**Verdict: PARTIAL.** fails: complete tender list (only matched tenders exist for this source: no baseline); fails: enough signals (0 scoreable signals (need 30)); fails: hit rate (n/a, 95% interval n/a to n/a (lower end must reach 10%)); fails: lead time (median None days (need 30)); fails: holds after the cut date (cut 2018-12-31: before n/a (0 of 0), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 886 in the file, 0 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | n/a: 0 of 0 (95% interval n/a to n/a) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Placebo: the code in a notice on or before the signal date | 0 of 167 codes ever seen in a notice |
| Lead time (signal to tender) | median None days; middle half None to None; n/a at least 30 days ahead (n=0) |
| Real tenders in scope | 91774; caught 48 (0.1%); missed 91726 |
| Of those in Viran's dataset | 416 in scope, 0 caught |

## What to tune: how long we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 1460 | 0 | n/a (0) | 0.0% (21 of 91774) | n/a |
| balanced | 2190 | 0 | n/a (0) | 0.1% (48 of 91774) | n/a |
| wide | 2555 | 0 | n/a (0) | 0.1% (59 of 91774) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- FAIL **complete tender list**: only matched tenders exist for this source: no baseline
- FAIL **enough signals**: 0 scoreable signals (need 30)
- FAIL **hit rate**: n/a, 95% interval n/a to n/a (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 68 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: 886 of 886 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median None days (need 30)
- FAIL **holds after the cut date**: cut 2018-12-31: before n/a (0 of 0), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 68. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (n/a). Signals dated by an archive copy or an estimate: 886. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 167; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 99.

## Out of time
- cut 2018-12-31: before n/a (0 of 0), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 59 organisations in the signals, 42 found as buyers in the corpus (6 exact name, 20 by name inside name, 16 by key words, 0 by national id); 17 not found.

## Examples: what we saw, what we predicted, what happened
Tenders with no signal (misses): [ted:824616-2026](https://ted.europa.eu/en/notice/-/detail/824616-2026) 2026-11-27; [ted:824646-2026](https://ted.europa.eu/en/notice/-/detail/824646-2026) 2026-11-27; [ted:824694-2026](https://ted.europa.eu/en/notice/-/detail/824694-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4ca-it-rendis.jsonl (674 tenders). Thresholds: lab/bench.py, top of file.

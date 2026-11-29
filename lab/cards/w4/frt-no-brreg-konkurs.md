# PARTIAL: Norway: the holder of a running contract goes bankrupt or is forcibly dissolved (Brønnøysund)

**Idea.** When the company holding a running public contract goes bankrupt, the buyer has lost its supplier and must tender the object again.
**Rule.** If a winner of a Norwegian buyer's running contract is declared bankrupt (konkurs) or forcibly dissolved, expect a new competition notice from the same buyer for the same object (text shares the distinctive word stems of the old contract) within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Brønnøysund Register Centre, Enhetsregisteret open API (fields konkurs, konkursdato, tvangsoppløsning dates), joined to winners of Norwegian TED award notices by organisation number

**Verdict: PARTIAL.** fails: enough signals (4 scoreable signals (need 30)); fails: hit rate (0%, 95% interval 0% to 49% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 0.33 (95% interval 0.02 to 6.27) over a baseline of 25%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.00 (95% interval 0.02 to 41.22) over a baseline of 0%; need 1.5 with the lower end above 1.2); fails: lead time (median None days (need 30)); fails: holds after the cut date (cut 2025-01-25: before 0% (0 of 3), after 0% (0 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 90 in the file, 4 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 0%: 0 of 4 (95% interval 0% to 49%) |
| Baseline 1: same organisations, random days away from the signal's own window | 25% (organisation level; after the signal: 0%; n=4) |
| Baseline 2: matched organisations without the signal | 0% (166 control organisations) |
| Same organisations, same length of time just before the signal | 25% |
| Lift over random days | 0.33 (95% interval 0.02 to 6.27) |
| Lift over matched organisations | 1.00 (95% interval 0.02 to 41.22) |
| Lead time (signal to tender) | median None days; middle half None to None; n/a at least 30 days ahead (n=0) |
| Real tenders in scope | 8939; caught 78 (0.9%); missed 8861 |
| Of those in Viran's dataset | 399 in scope, 14 caught |

## What to tune: how exposed the buyer is (number of winners on the contract)
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["sole winner"] | 4 | 0% (0) | 0.4% (33 of 8939) | 0.33 |
| balanced | ["sole winner", "2-3 winners"] | 4 | 0% (0) | 0.9% (78 of 8939) | 0.33 |
| wide | ["sole winner", "2-3 winners", "4+ winners"] | 20 | 35% (7) | 1.4% (124 of 8939) | 0.81 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 4 scoreable signals (need 30)
- FAIL **hit rate**: 0%, 95% interval 0% to 49% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.33 (95% interval 0.02 to 6.27) over a baseline of 25%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.00 (95% interval 0.02 to 41.22) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 90 of 90 dates are estimates; scored 3 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median None days (need 30)
- FAIL **holds after the cut date**: cut 2025-01-25: before 0% (0 of 3), after 0% (0 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 18. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (n/a). Signals dated by an archive copy or an estimate: 90. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-01-25: before 0% (0 of 3), after 0% (0 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 64 organisations in the signals, 64 found as buyers in the corpus (22 exact name, 0 by name inside name, 0 by key words, 42 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened

Signals with no tender (false alarms): 2023-09-23 Oslo kommune v/ Klimaetaten (BRREG-976965043-K); 2023-12-15 Alta kommune (BRREG-979491190-K); 2025-01-25 Sarpsborg kommune (BRREG-994925954-K).
Tenders with no signal (misses): [ted:824721-2026](https://ted.europa.eu/en/notice/-/detail/824721-2026) 2026-11-27; [ted:824776-2026](https://ted.europa.eu/en/notice/-/detail/824776-2026) 2026-11-27; [ted:824986-2026](https://ted.europa.eu/en/notice/-/detail/824986-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

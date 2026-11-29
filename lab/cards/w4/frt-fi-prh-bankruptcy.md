# DEAD: Finland: the holder of a running contract goes bankrupt (PRH trade register), tight same-object join

**Idea.** When the company holding a running public contract goes bankrupt, the buyer has lost its supplier and must tender the object again.
**Rule.** If a winner of a Finnish buyer's running contract gets a bankruptcy entry in the trade register, expect a new competition notice from the same buyer for the same object (title or description holds the two most distinctive word stems of the old contract title) within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Finnish Trade Register / YTJ open data (PRH), bankruptcy entries, joined to winners of Finnish TED award notices by business ID

**Verdict: DEAD.** no linked tender falls after the signal inside the window

| | |
|---|---|
| Signals | 119 in the file, 13 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 0%: 0 of 13 (95% interval 0% to 23%) |
| Baseline 1: same organisations, random days away from the signal's own window | 9.6% (organisation level; after the signal: 0%; n=13) |
| Baseline 2: matched organisations without the signal | 0% (91 control organisations) |
| Same organisations, same length of time just before the signal | 7.7% |
| Lift over random days | 0.29 (95% interval 0.01 to 6.06) |
| Lift over matched organisations | 1.00 (95% interval 0.02 to 46.96) |
| Lead time (signal to tender) | median None days; middle half None to None; n/a at least 30 days ahead (n=0) |
| Real tenders in scope | 10796; caught 1 (0.0%); missed 10795 |
| Of those in Viran's dataset | 541 in scope, 0 caught |

## What to tune: how exposed the buyer is (number of winners on the contract)
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["sole winner"] | 10 | 0% (0) | 0% (0 of 10796) | 1.00 |
| balanced | ["sole winner", "2-3 winners"] | 13 | 0% (0) | 0.0% (1 of 10796) | 0.29 |
| wide | ["sole winner", "2-3 winners", "4+ winners"] | 55 | 13% (7) | 0.2% (26 of 10796) | 0.72 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 13 scoreable signals (need 30)
- FAIL **hit rate**: 0%, 95% interval 0% to 23% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.29 (95% interval 0.01 to 6.06) over a baseline of 9.6%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.00 (95% interval 0.02 to 46.96) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median None days (need 30)
- FAIL **holds after the cut date**: cut 2025-11-12: before 0% (0 of 13), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 16. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (n/a). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 119.

## Out of time
- cut 2025-11-12: before 0% (0 of 13), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 60 organisations in the signals, 60 found as buyers in the corpus (40 exact name, 0 by name inside name, 0 by key words, 20 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened

Signals with no tender (false alarms): 2025-01-08 Sarastia Oy (746139-2023); 2025-08-07 Pohjois-Karjalan hyvinvointialue (32771-2024); 2025-11-12 Keski-Suomen hyvinvointialue (572330-2024).
Tenders with no signal (misses): [ted:824930-2026](https://ted.europa.eu/en/notice/-/detail/824930-2026) 2026-11-27; [ted:825186-2026](https://ted.europa.eu/en/notice/-/detail/825186-2026) 2026-11-27; [ted:825401-2026](https://ted.europa.eu/en/notice/-/detail/825401-2026) 2026-11-27.

## Earlier claim
- {"where": "lab/cards/incumbent-distress-bankruptcy.md", "n_signals": 18, "hit_rate": null, "median_lead_days": null, "baseline": null, "verdict": "PARTIAL", "text": "n=18 scoreable, lift 1.38 with a loose join (same buyer + CPV group)"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-28; plus lab/corpus_extra/w4frt-fi-hilma-calls-2021-firstpub.jsonl (63110 tenders). Thresholds: lab/bench.py, top of file.

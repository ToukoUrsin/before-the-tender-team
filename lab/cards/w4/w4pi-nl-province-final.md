# PARTIAL: NL: province, provincial integration plan, step "final decision" (Provinciaal blad)

**Idea.** When a Dutch province announces in the Provinciaal blad that a provincial integration plan (inpassingsplan), project decision, or co-ordinated water-board project plan reaches the step where the final decision is announced (vastgesteld, definitief, goedkeuring), a works call for tenders from the body that builds it, naming the same project, follows.
**Rule.** If a Dutch province announces that a provincial integration plan reaches the step where the final decision is announced (vastgesteld, definitief, goedkeuring), expect a works call for tenders from the building body naming the same project within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Officiele bekendmakingen (Provinciaal blad), search service SRU of the national repository, open, no key

**Verdict: PARTIAL.** fails: hit rate (2.4%, 95% interval 0.7% to 8.5% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 0.42 (95% interval 0.10 to 1.79) over a baseline of 8.2%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 5.00 (95% interval 0.24 to 102.57) over a baseline of 0%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2023-06-15: before 3.5% (2 of 57), after 0% (0 of 25))

| | |
|---|---|
| Signals | 101 in the file, 82 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 2.4%: 2 of 82 (95% interval 0.7% to 8.5%) |
| Baseline 1: same organisations, random days away from the signal's own window | 8.2% (organisation level; after the signal: 3.0%; n=66) |
| Baseline 2: matched organisations without the signal | 0% (55 control organisations) |
| Same organisations, same length of time just before the signal | 5.9% |
| Lift over random days | 0.42 (95% interval 0.10 to 1.79) |
| Lift over matched organisations | 5.00 (95% interval 0.24 to 102.57) |
| Lead time (signal to tender) | median 105.0 days; middle half 56.0 to 154.0; 50% at least 30 days ahead (n=2) |
| Real tenders in scope | 807; caught 9 (1.1%); missed 798 |
| Of those in Viran's dataset | 10 in scope, 0 caught |

## What to tune: how long we wait for the works tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 101 | 4.0% (4) | 0.9% (7 of 807) | 1.49 |
| balanced | 730 | 82 | 2.4% (2) | 1.1% (9 of 807) | 0.42 |
| wide | 1095 | 64 | 4.7% (3) | 1.2% (10 of 807) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 82 scoreable signals (need 30)
- FAIL **hit rate**: 2.4%, 95% interval 0.7% to 8.5% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.42 (95% interval 0.10 to 1.79) over a baseline of 8.2%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 5.00 (95% interval 0.24 to 102.57) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 105.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-06-15: before 3.5% (2 of 57), after 0% (0 of 25)

## Leakage
- Signals with any linked tender: 7. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-06-15: before 3.5% (2 of 57), after 0% (0 of 25). Does not hold.

## Organisations
- 22 organisations in the signals, 22 found as buyers in the corpus (22 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-10-25: Provincie Gelderland, final: Goedkeuring projectplan Waterwet Versterking Rijnkade Arnhem (PRB-2021-9624). [source](https://zoek.officielebekendmakingen.nl/prb-2021-9624.html)  
  **Predicted** If a Dutch province announces that a provincial integration plan reaches the step where the final decision is announced (vastgesteld, definitief, goedkeuring), expect a works call for tenders from the building body naming the same project within 730 days. Window closes 2023-10-25.  
  **Happened** 2022-05-16, 203 days later: Waterschap Rijn en IJssel, Dijkversterking Rijnkade Arnhem (HWBP 21A). [ted:258330-2022](https://ted.europa.eu/en/notice/-/detail/258330-2022)
- **Saw** 2023-03-08: Provincie Overijssel, final: Provincie Overijssel bekendmaking en terinzagelegging gewijzigd vastgesteld Provinciaal Inpassingsplan Noordmanen (Natura 2000-gebied Weerribben) en gecoördineerd vastgesteld Peilbesluit Noordmanen (PRB-2023-2465). [source](https://zoek.officielebekendmakingen.nl/prb-2023-2465.html)  
  **Predicted** If a Dutch province announces that a provincial integration plan reaches the step where the final decision is announced (vastgesteld, definitief, goedkeuring), expect a works call for tenders from the building body naming the same project within 730 days. Window closes 2025-03-07.  
  **Happened** 2023-03-15, 7 days later: Provincie Overijssel, Provincie Overijssel - N2000 Weerribben: Inrichting deelgebieden Kooi van Pen en Noordmanen. [ted:156561-2023](https://ted.europa.eu/en/notice/-/detail/156561-2023)

Signals with no tender (false alarms): 2021-01-06 Provincie Limburg (PRB-2021-5); 2022-04-26 Provincie Drenthe (PRB-2022-4873); 2023-04-12 Provincie Noord-Brabant (PRB-2023-3964).
Tenders with no signal (misses): [ted:826117-2026](https://ted.europa.eu/en/notice/-/detail/826117-2026) 2026-11-27; [ted:816041-2026](https://ted.europa.eu/en/notice/-/detail/816041-2026) 2026-11-24; [ted:812817-2026](https://ted.europa.eu/en/notice/-/detail/812817-2026) 2026-11-23.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

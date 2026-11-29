# PARTIAL: NL: water board or province, dike reinforcement plan, step "final decision" (Waterschapsblad and Provinciaal blad)

**Idea.** When a Dutch water board or province announces in the Waterschapsblad and Provinciaal blad that a dike reinforcement plan (projectplan Waterwet / projectbesluit) reaches the step where the final decision is announced (vastgesteld, definitief, goedkeuring), a works call for tenders from the body that builds it, naming the same project, follows.
**Rule.** If a Dutch water board or province announces that a dike reinforcement plan reaches the step where the final decision is announced (vastgesteld, definitief, goedkeuring), expect a works call for tenders from the building body naming the same project within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Officiele bekendmakingen (Waterschapsblad and Provinciaal blad), search service SRU of the national repository, open, no key

**Verdict: PARTIAL.** fails: hit rate (2.7%, 95% interval 1.1% to 6.7% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.29 (95% interval 0.33 to 5.09) over a baseline of 2.4%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 9.00 (95% interval 0.49 to 165.70) over a baseline of 0%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 159 in the file, 148 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 2.7%: 4 of 148 (95% interval 1.1% to 6.7%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.4% (organisation level; after the signal: 3.1%; n=127) |
| Baseline 2: matched organisations without the signal | 0% (79 control organisations) |
| Same organisations, same length of time just before the signal | 4.3% |
| Lift over random days | 1.29 (95% interval 0.33 to 5.09) |
| Lift over matched organisations | 9.00 (95% interval 0.49 to 165.70) |
| Lead time (signal to tender) | median 101.5 days; middle half 74.5 to 130.2; 75% at least 30 days ahead (n=4) |
| Real tenders in scope | 794; caught 9 (1.1%); missed 785 |
| Of those in Viran's dataset | 10 in scope, 0 caught |

## What to tune: how long we wait for the works tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 159 | 3.8% (6) | 1.1% (9 of 794) | 2.19 |
| balanced | 730 | 148 | 2.7% (4) | 1.1% (9 of 794) | 1.29 |
| wide | 1095 | 132 | 1.5% (2) | 1.3% (10 of 794) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 148 scoreable signals (need 30)
- FAIL **hit rate**: 2.7%, 95% interval 1.1% to 6.7% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.29 (95% interval 0.33 to 5.09) over a baseline of 2.4%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 9.00 (95% interval 0.49 to 165.70) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 101.5 days (need 30)
- PASS **holds after the cut date**: cut 2023-02-09: before 1.0% (1 of 103), after 6.7% (3 of 45)

## Leakage
- Signals with any linked tender: 7. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-02-09: before 1.0% (1 of 103), after 6.7% (3 of 45). Holds.

## Organisations
- 36 organisations in the signals, 36 found as buyers in the corpus (36 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-10-25: Provincie Gelderland, final: Goedkeuring projectplan Waterwet Versterking Rijnkade Arnhem (PRB-2021-9624). [source](https://zoek.officielebekendmakingen.nl/prb-2021-9624.html)  
  **Predicted** If a Dutch water board or province announces that a dike reinforcement plan reaches the step where the final decision is announced (vastgesteld, definitief, goedkeuring), expect a works call for tenders from the building body naming the same project within 730 days. Window closes 2023-10-25.  
  **Happened** 2022-05-16, 203 days later: Waterschap Rijn en IJssel, Dijkversterking Rijnkade Arnhem (HWBP 21A). [ted:258330-2022](https://ted.europa.eu/en/notice/-/detail/258330-2022)
- **Saw** 2024-02-08: Waterschap Rivierenland, final: Vaststelling projectplan Waterwet voor uitvoering van de kadeversterking Peursumsche Vliet van Waterschap Rivierenland (WSB-2024-2003). [source](https://zoek.officielebekendmakingen.nl/wsb-2024-2003.html)  
  **Predicted** If a Dutch water board or province announces that a dike reinforcement plan reaches the step where the final decision is announced (vastgesteld, definitief, goedkeuring), expect a works call for tenders from the building body naming the same project within 730 days. Window closes 2026-02-07.  
  **Happened** 2024-05-15, 97 days later: Waterschap Rivierenland, Kadeversterking Peursumsche Vliet. [ted:286914-2024](https://ted.europa.eu/en/notice/-/detail/286914-2024)
- **Saw** 2024-03-29: Hoogheemraadschap De Stichtse Rijnlanden, final: Hoogheemraadschap De Stichtse Rijnlanden – Definitief Projectplan Dijk- en oeververbetering Willeskop Zuid GHIJ (WSB-2024-5877). [source](https://zoek.officielebekendmakingen.nl/wsb-2024-5877.html)  
  **Predicted** If a Dutch water board or province announces that a dike reinforcement plan reaches the step where the final decision is announced (vastgesteld, definitief, goedkeuring), expect a works call for tenders from the building body naming the same project within 730 days. Window closes 2026-03-29.  
  **Happened** 2024-04-05, 7 days later: waterschap Hoogheemraadschap De Stichtse Rijnlanden, Kadeverbetering GHIJ Willeskop zuidzijde. [ted:200629-2024](https://ted.europa.eu/en/notice/-/detail/200629-2024)
- **Saw** 2024-09-19: Waterschap Vallei en Veluwe, final: Projectbesluit dijkversterking Grebbedijk (WSB-2024-19741). [source](https://zoek.officielebekendmakingen.nl/wsb-2024-19741.html)  
  **Predicted** If a Dutch water board or province announces that a dike reinforcement plan reaches the step where the final decision is announced (vastgesteld, definitief, goedkeuring), expect a works call for tenders from the building body naming the same project within 730 days. Window closes 2026-09-19.  
  **Happened** 2025-01-03, 106 days later: Waterschap Vallei en Veluwe, Gebiedsontwikkeling Grebbedijk. [ted:3527-2025](https://ted.europa.eu/en/notice/-/detail/3527-2025)

Signals with no tender (false alarms): 2021-01-05 Waterschap Hunze en Aa's (WSB-2021-6); 2021-12-13 Hoogheemraadschap van Rijnland (WSB-2021-15050); 2022-11-08 Provincie Zuid-Holland (PRB-2022-13165).
Tenders with no signal (misses): [ted:826117-2026](https://ted.europa.eu/en/notice/-/detail/826117-2026) 2026-11-27; [ted:816041-2026](https://ted.europa.eu/en/notice/-/detail/816041-2026) 2026-11-24; [ted:812817-2026](https://ted.europa.eu/en/notice/-/detail/812817-2026) 2026-11-23.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

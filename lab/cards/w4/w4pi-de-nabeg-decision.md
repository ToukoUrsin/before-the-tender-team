# PARTIAL: DE: Bundesnetzagentur grid-expansion register, plan-approval step "decision" per line section

**Idea.** When the federal grid register shows that the plan approval decision for a section is announced, a works call for tenders (CPV starting 45) that names the same section or stretch from the transmission operator of that section follows.
**Rule.** If the Bundesnetzagentur register shows that the plan approval decision for a section is announced, expect a works call for tenders (CPV starting 45) that names the same section or stretch from the operator of that section within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** netzausbau.de (Bundesnetzagentur): project pages of the federal requirements plan, list "Termine und Meldungen", open, no key

**Verdict: PARTIAL.** fails: enough signals (24 scoreable signals (need 30)); fails: hit rate (4.2%, 95% interval 0.7% to 20% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 0.43 (95% interval 0.07 to 2.64) over a baseline of 14%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 3.00 (95% interval 0.13 to 70.17) over a baseline of 0%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2023-12-04: before 0% (0 of 14), after 10% (1 of 10); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 47 in the file, 24 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 4.2%: 1 of 24 (95% interval 0.7% to 20%) |
| Baseline 1: same organisations, random days away from the signal's own window | 14% (organisation level; after the signal: 4.8%; n=21) |
| Baseline 2: matched organisations without the signal | 0% (30 control organisations) |
| Same organisations, same length of time just before the signal | 14% |
| Lift over random days | 0.43 (95% interval 0.07 to 2.64) |
| Lift over matched organisations | 3.00 (95% interval 0.13 to 70.17) |
| Lead time (signal to tender) | median 707.0 days; middle half 707.0 to 707.0; 100% at least 30 days ahead (n=1) |
| Real tenders in scope | 201; caught 2 (1.0%); missed 199 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 46 | 0% (0) | 0% (0 of 201) | 0.17 |
| balanced | 730 | 24 | 4.2% (1) | 1.0% (2 of 201) | 0.43 |
| wide | 1095 | 13 | 0% (0) | 1.0% (2 of 201) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 24 scoreable signals (need 30)
- FAIL **hit rate**: 4.2%, 95% interval 0.7% to 20% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.43 (95% interval 0.07 to 2.64) over a baseline of 14%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 3.00 (95% interval 0.13 to 70.17) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 707.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-12-04: before 0% (0 of 14), after 10% (1 of 10); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 1. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-12-04: before 0% (0 of 14), after 10% (1 of 10); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 6 organisations in the signals, 6 found as buyers in the corpus (6 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-08-26: 50Hertz Transmission GmbH, decision: project 12, Abschnitt A - Bundesnetzagentur legt Trasse für einen Abschnitt der Leitung Vieselbach – Mecklar (Vorhaben 12) fest (DE-0680). [source](https://www.netzausbau.de/SharedDocs/Textbausteine/DE/RSS/2024/V12-11_Beschluss24.html)  
  **Predicted** If the Bundesnetzagentur register shows that the plan approval decision for a section is announced, expect a works call for tenders (CPV starting 45) that names the same section or stretch from the operator of that section within 730 days. Window closes 2026-08-26.  
  **Happened** 2026-08-03, 707 days later: 50Hertz Transmission GmbH, Netzverstärkung Mecklar - Vieselbach 
Montage-/Demontageleistungen zur Umbeseilung der 380-kV-Leitung Mecklar – Vieselbach 449/450/454. [ted:535088-2026](https://ted.europa.eu/en/notice/-/detail/535088-2026)

Signals with no tender (false alarms): 2021-10-15 50Hertz Transmission GmbH (DE-0333); 2023-08-16 TenneT TSO GmbH (DE-0551); 2024-04-29 TenneT TSO GmbH (DE-0642).
Tenders with no signal (misses): [ted:794348-2026](https://ted.europa.eu/en/notice/-/detail/794348-2026) 2026-11-16; [ted:794378-2026](https://ted.europa.eu/en/notice/-/detail/794378-2026) 2026-11-16; [ted:771477-2026](https://ted.europa.eu/en/notice/-/detail/771477-2026) 2026-11-06.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

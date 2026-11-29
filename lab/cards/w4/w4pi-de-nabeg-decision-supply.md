# PARTIAL: DE: Bundesnetzagentur grid-expansion register, plan-approval step "decision" per line section (supply calls)

**Idea.** When the federal grid register shows that the plan approval decision for a section is announced, a supply call for tenders (CPV starting 44 or 31: cable ducts, cable, station parts, towers) that names the project from the transmission operator of that section follows.
**Rule.** If the Bundesnetzagentur register shows that the plan approval decision for a section is announced, expect a supply call for tenders (CPV starting 44 or 31: cable ducts, cable, station parts, towers) that names the project from the operator of that section within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** netzausbau.de (Bundesnetzagentur): project pages of the federal requirements plan, list "Termine und Meldungen", open, no key

**Verdict: PARTIAL.** fails: enough signals (24 scoreable signals (need 30)); fails: hit rate (4.2%, 95% interval 0.7% to 20% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 0.39 (95% interval 0.07 to 2.40) over a baseline of 14%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 3.00 (95% interval 0.13 to 70.17) over a baseline of 0%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2023-12-04: before 7.1% (1 of 14), after 0% (0 of 10))

| | |
|---|---|
| Signals | 47 in the file, 24 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 4.2%: 1 of 24 (95% interval 0.7% to 20%) |
| Baseline 1: same organisations, random days away from the signal's own window | 14% (organisation level; after the signal: 4.3%; n=23) |
| Baseline 2: matched organisations without the signal | 0% (30 control organisations) |
| Same organisations, same length of time just before the signal | 24% |
| Lift over random days | 0.39 (95% interval 0.07 to 2.40) |
| Lift over matched organisations | 3.00 (95% interval 0.13 to 70.17) |
| Lead time (signal to tender) | median 174.0 days; middle half 174.0 to 174.0; 100% at least 30 days ahead (n=1) |
| Real tenders in scope | 129; caught 1 (0.8%); missed 128 |
| Of those in Viran's dataset | 1 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 46 | 2.2% (1) | 0.8% (1 of 129) | 0.25 |
| balanced | 730 | 24 | 4.2% (1) | 0.8% (1 of 129) | 0.39 |
| wide | 1095 | 13 | 7.7% (1) | 0.8% (1 of 129) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 24 scoreable signals (need 30)
- FAIL **hit rate**: 4.2%, 95% interval 0.7% to 20% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.39 (95% interval 0.07 to 2.40) over a baseline of 14%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 3.00 (95% interval 0.13 to 70.17) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 174.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-12-04: before 7.1% (1 of 14), after 0% (0 of 10)

## Leakage
- Signals with any linked tender: 1. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-12-04: before 7.1% (1 of 14), after 0% (0 of 10). Does not hold.

## Organisations
- 6 organisations in the signals, 6 found as buyers in the corpus (6 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-05-25: TransnetBW GmbH, decision: project 3, Abschnitt E3 - Vorhaben 3: Leitungsverlauf für Abschnitt E3 festgelegt (DE-0520). [source](https://www.netzausbau.de/SharedDocs/Textbausteine/DE/RSS/2023/V0304-74_PF-BeschlussE3.html)  
  **Predicted** If the Bundesnetzagentur register shows that the plan approval decision for a section is announced, expect a supply call for tenders (CPV starting 44 or 31: cable ducts, cable, station parts, towers) that names the project from the operator of that section within 730 days. Window closes 2025-05-24.  
  **Happened** 2023-11-15, 174 days later: TransnetBW SuedLink GmbH & Co.KG, Lieferung Kabelschutzrohre Trasse SuedLink. [ted:692848-2023](https://ted.europa.eu/en/notice/-/detail/692848-2023)

Signals with no tender (false alarms): 2021-10-15 50Hertz Transmission GmbH (DE-0333); 2023-08-16 50Hertz Transmission GmbH (DE-0552); 2024-05-29 Amprion GmbH (DE-0646).
Tenders with no signal (misses): [ted:794378-2026](https://ted.europa.eu/en/notice/-/detail/794378-2026) 2026-11-16; [ted:766490-2026](https://ted.europa.eu/en/notice/-/detail/766490-2026) 2026-11-04; [ted:748869-2026](https://ted.europa.eu/en/notice/-/detail/748869-2026) 2026-10-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

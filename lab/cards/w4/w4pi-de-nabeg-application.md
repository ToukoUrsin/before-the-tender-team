# PARTIAL: DE: Bundesnetzagentur grid-expansion register, plan-approval step "application" per line section

**Idea.** When the federal grid register shows that the operator applies for plan approval of a section (§ 19 NABEG), a works call for tenders (CPV starting 45) that names the same section or stretch from the transmission operator of that section follows.
**Rule.** If the Bundesnetzagentur register shows that the operator applies for plan approval of a section (§ 19 NABEG), expect a works call for tenders (CPV starting 45) that names the same section or stretch from the operator of that section within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** netzausbau.de (Bundesnetzagentur): project pages of the federal requirements plan, list "Termine und Meldungen", open, no key

**Verdict: PARTIAL.** fails: hit rate (6.1%, 95% interval 1.7% to 20% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 2.27 (95% interval 0.25 to 20.31) over a baseline of 1.9%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 5.00 (95% interval 0.25 to 100.33) over a baseline of 0%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 37 in the file, 33 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 6.1%: 2 of 33 (95% interval 1.7% to 20%) |
| Baseline 1: same organisations, random days away from the signal's own window | 1.9% (organisation level; after the signal: 6.2%; n=32) |
| Baseline 2: matched organisations without the signal | 0% (25 control organisations) |
| Same organisations, same length of time just before the signal | 0% |
| Lift over random days | 2.27 (95% interval 0.25 to 20.31) |
| Lift over matched organisations | 5.00 (95% interval 0.25 to 100.33) |
| Lead time (signal to tender) | median 592.0 days; middle half 579.0 to 605.0; 100% at least 30 days ahead (n=2) |
| Real tenders in scope | 222; caught 2 (0.9%); missed 220 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 37 | 0% (0) | 0% (0 of 222) | 0.54 |
| balanced | 730 | 33 | 6.1% (2) | 0.9% (2 of 222) | 2.27 |
| wide | 1095 | 27 | 7.4% (2) | 0.9% (2 of 222) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 33 scoreable signals (need 30)
- FAIL **hit rate**: 6.1%, 95% interval 1.7% to 20% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 2.27 (95% interval 0.25 to 20.31) over a baseline of 1.9%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 5.00 (95% interval 0.25 to 100.33) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 592.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-02-01: before 4.3% (1 of 23), after 10% (1 of 10)

## Leakage
- Signals with any linked tender: 3. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-02-01: before 4.3% (1 of 23), after 10% (1 of 10). Holds.

## Organisations
- 6 organisations in the signals, 6 found as buyers in the corpus (6 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-09-02: 50Hertz Transmission GmbH, application: project 44, Abschnitt Süd - Vorhaben 44: Planfeststellung für Abschnitt Süd beantragt (DE-0426). [source](https://www.netzausbau.de/SharedDocs/Textbausteine/DE/RSS/2022/V44-12-PF-Antrag_S.html)  
  **Predicted** If the Bundesnetzagentur register shows that the operator applies for plan approval of a section (§ 19 NABEG), expect a works call for tenders (CPV starting 45) that names the same section or stretch from the operator of that section within 730 days. Window closes 2024-09-01.  
  **Happened** 2024-03-21, 566 days later: 50Hertz Transmission GmbH, Netzanbindung Südharz - Montage-/Demontageleistungen zum Ersatzneubau der 380-kV-Leitung Wolkramshausen – Vieselbach 473/474. [ted:171035-2024](https://ted.europa.eu/en/notice/-/detail/171035-2024)
- **Saw** 2023-06-05: 50Hertz Transmission GmbH, application: project 44, Abschnitt Nord - Vorhaben 44: Planfeststellung für Abschnitt Nord beantragt (DE-0528). [source](https://www.netzausbau.de/SharedDocs/Textbausteine/DE/RSS/2023/V44-15-PF-Antrag_Nord.html)  
  **Predicted** If the Bundesnetzagentur register shows that the operator applies for plan approval of a section (§ 19 NABEG), expect a works call for tenders (CPV starting 45) that names the same section or stretch from the operator of that section within 730 days. Window closes 2025-06-04.  
  **Happened** 2025-02-12, 618 days later: 50Hertz Transmission GmbH, Netzanbindung Südharz Abschnitt Nord (Schraplau/Obhausen - Wolkramshausen) - Montage-/Demontageleistungen zum Ersatzneubau der 380-kV-Leitung Querfurt - Wolkramshausen 469/470. [ted:95177-2025](https://ted.europa.eu/en/notice/-/detail/95177-2025)

Signals with no tender (false alarms): 2021-02-22 TenneT TSO GmbH (DE-0257); 2021-08-06 50Hertz Transmission GmbH (DE-0313); 2022-07-26 Amprion GmbH (DE-0418).
Tenders with no signal (misses): [ted:794348-2026](https://ted.europa.eu/en/notice/-/detail/794348-2026) 2026-11-16; [ted:794378-2026](https://ted.europa.eu/en/notice/-/detail/794378-2026) 2026-11-16; [ted:771477-2026](https://ted.europa.eu/en/notice/-/detail/771477-2026) 2026-11-06.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

# DEAD: DE: Bundesnetzagentur grid-expansion register, plan-approval step "display" per line section (supply calls)

**Idea.** When the federal grid register shows that the plan documents of a section are put on public display (public participation, § 22 NABEG), a supply call for tenders (CPV starting 44 or 31: cable ducts, cable, station parts, towers) that names the project from the transmission operator of that section follows.
**Rule.** If the Bundesnetzagentur register shows that the plan documents of a section are put on public display (public participation, § 22 NABEG), expect a supply call for tenders (CPV starting 44 or 31: cable ducts, cable, station parts, towers) that names the project from the operator of that section within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** netzausbau.de (Bundesnetzagentur): project pages of the federal requirements plan, list "Termine und Meldungen", open, no key

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.38, interval 0.12 to 1.20, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 67 in the file, 50 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 8.0%: 4 of 50 (95% interval 3.1% to 19%) |
| Baseline 1: same organisations, random days away from the signal's own window | 20% (organisation level; after the signal: 7.0%; n=43) |
| Baseline 2: matched organisations without the signal | 0% (25 control organisations) |
| Same organisations, same length of time just before the signal | 35% |
| Lift over random days | 0.38 (95% interval 0.12 to 1.20) |
| Lift over matched organisations | 9.00 (95% interval 0.50 to 162.90) |
| Lead time (signal to tender) | median 126.5 days; middle half 95.8 to 161.2; 100% at least 30 days ahead (n=4) |
| Real tenders in scope | 133; caught 3 (2.3%); missed 130 |
| Of those in Viran's dataset | 1 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 56 | 7.1% (4) | 2.3% (3 of 133) | 1.61 |
| balanced | 730 | 50 | 8.0% (4) | 2.3% (3 of 133) | 0.38 |
| wide | 1095 | 35 | 11% (4) | 2.3% (3 of 133) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 50 scoreable signals (need 30)
- FAIL **hit rate**: 8.0%, 95% interval 3.1% to 19% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.38 (95% interval 0.12 to 1.20) over a baseline of 20%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 9.00 (95% interval 0.50 to 162.90) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 126.5 days (need 30)
- FAIL **holds after the cut date**: cut 2023-11-27: before 11% (4 of 35), after 0% (0 of 15)

## Leakage
- Signals with any linked tender: 4. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-11-27: before 11% (4 of 35), after 0% (0 of 15). Does not hold.

## Organisations
- 6 organisations in the signals, 6 found as buyers in the corpus (6 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-08-01: TransnetBW GmbH, display: project 3, Abschnitt E3 - Öffentlichkeitsbeteiligung zu den Planunterlagen für Vorhaben 3, Abschnitt E3 (DE-0420). [source](https://www.netzausbau.de/SharedDocs/Termine/Fristen/220722_Unterlagen22_3-E3.html)  
  **Predicted** If the Bundesnetzagentur register shows that the plan documents of a section are put on public display (public participation, § 22 NABEG), expect a supply call for tenders (CPV starting 44 or 31: cable ducts, cable, station parts, towers) that names the project from the operator of that section within 730 days. Window closes 2024-07-31.  
  **Happened** 2023-03-17, 228 days later: TransnetBW SuedLink GmbH & Co. KG, LEERROHRSYSTEM BERGWERK SUEDLINK. [ted:159215-2023](https://ted.europa.eu/en/notice/-/detail/159215-2023)
- **Saw** 2023-02-23: TenneT TSO GmbH, display: project 5,5a, Abschnitt D3b - Anhörungsverfahren für Vorhaben 5 und 5a, Abschnitt D3b (DE-0487). [source](https://www.netzausbau.de/SharedDocs/Termine/Fristen/230116_Anhoerung22_5_5a-D3b.html)  
  **Predicted** If the Bundesnetzagentur register shows that the plan documents of a section are put on public display (public participation, § 22 NABEG), expect a supply call for tenders (CPV starting 44 or 31: cable ducts, cable, station parts, towers) that names the project from the operator of that section within 730 days. Window closes 2025-02-22.  
  **Happened** 2023-04-05, 41 days later: TenneT TSO GmbH, SüdOstLink: Lieferung von Kabelschutzrohren, Schweißmuffen, Formteilen und Zubehör. [ted:203352-2023](https://ted.europa.eu/en/notice/-/detail/203352-2023)
- **Saw** 2023-06-29: TransnetBW GmbH, display: project 3, Abschnitt E2 - Öffentlichkeitsbeteiligung zu den Planunterlagen für Vorhaben 3, Abschnitt E2 (DE-0535). [source](https://www.netzausbau.de/SharedDocs/Termine/Fristen/230629_Anhoerung22_3_E2.html)  
  **Predicted** If the Bundesnetzagentur register shows that the plan documents of a section are put on public display (public participation, § 22 NABEG), expect a supply call for tenders (CPV starting 44 or 31: cable ducts, cable, station parts, towers) that names the project from the operator of that section within 730 days. Window closes 2025-06-28.  
  **Happened** 2023-11-15, 139 days later: TransnetBW SuedLink GmbH & Co.KG, Lieferung Kabelschutzrohre Trasse SuedLink. [ted:692848-2023](https://ted.europa.eu/en/notice/-/detail/692848-2023)
- **Saw** 2023-07-24: TransnetBW GmbH, display: project 3,4, Abschnitt D1 - Öffentlichkeitsbeteiligung zu den Planunterlagen für Vorhaben 3 und 4, jeweils Abschnitt D1 (DE-0544). [source](https://www.netzausbau.de/SharedDocs/Termine/Fristen/230724_Anhoerung22_3_4-D1.html)  
  **Predicted** If the Bundesnetzagentur register shows that the plan documents of a section are put on public display (public participation, § 22 NABEG), expect a supply call for tenders (CPV starting 44 or 31: cable ducts, cable, station parts, towers) that names the project from the operator of that section within 730 days. Window closes 2025-07-23.  
  **Happened** 2023-11-15, 114 days later: TransnetBW SuedLink GmbH & Co.KG, Lieferung Kabelschutzrohre Trasse SuedLink. [ted:692848-2023](https://ted.europa.eu/en/notice/-/detail/692848-2023)

Signals with no tender (false alarms): 2021-09-27 50Hertz Transmission GmbH (DE-0329); 2023-05-26 Amprion GmbH (DE-0521); 2023-11-27 TenneT TSO GmbH (DE-0590).
Tenders with no signal (misses): [ted:794378-2026](https://ted.europa.eu/en/notice/-/detail/794378-2026) 2026-11-16; [ted:766490-2026](https://ted.europa.eu/en/notice/-/detail/766490-2026) 2026-11-04; [ted:748869-2026](https://ted.europa.eu/en/notice/-/detail/748869-2026) 2026-10-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

# PARTIAL: DE: Bundesnetzagentur grid-expansion register, plan-approval step "display" per line section

**Idea.** When the federal grid register shows that the plan documents of a section are put on public display (public participation, § 22 NABEG), a works call for tenders (CPV starting 45) that names the same section or stretch from the transmission operator of that section follows.
**Rule.** If the Bundesnetzagentur register shows that the plan documents of a section are put on public display (public participation, § 22 NABEG), expect a works call for tenders (CPV starting 45) that names the same section or stretch from the operator of that section within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** netzausbau.de (Bundesnetzagentur): project pages of the federal requirements plan, list "Termine und Meldungen", open, no key

**Verdict: PARTIAL.** fails: hit rate (12%, 95% interval 5.6% to 24% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 13.00 (95% interval 0.75 to 223.99) over a baseline of 0%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 13.00 (95% interval 0.75 to 224.78) over a baseline of 0%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 67 in the file, 50 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 12%: 6 of 50 (95% interval 5.6% to 24%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0% (organisation level; after the signal: 14%; n=44) |
| Baseline 2: matched organisations without the signal | 0% (25 control organisations) |
| Same organisations, same length of time just before the signal | 0% |
| Lift over random days | 13.00 (95% interval 0.75 to 223.99) |
| Lift over matched organisations | 13.00 (95% interval 0.75 to 224.78) |
| Lead time (signal to tender) | median 82.5 days; middle half 68.8 to 104.5; 100% at least 30 days ahead (n=6) |
| Real tenders in scope | 204; caught 6 (2.9%); missed 198 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 56 | 11% (6) | 2.9% (6 of 204) | 13.00 |
| balanced | 730 | 50 | 12% (6) | 2.9% (6 of 204) | 13.00 |
| wide | 1095 | 35 | 11% (4) | 3.9% (8 of 204) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 50 scoreable signals (need 30)
- FAIL **hit rate**: 12%, 95% interval 5.6% to 24% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 13.00 (95% interval 0.75 to 223.99) over a baseline of 0%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 13.00 (95% interval 0.75 to 224.78) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 82.5 days (need 30)
- PASS **holds after the cut date**: cut 2023-11-27: before 8.6% (3 of 35), after 20% (3 of 15)

## Leakage
- Signals with any linked tender: 7. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-11-27: before 8.6% (3 of 35), after 20% (3 of 15). Holds.

## Organisations
- 6 organisations in the signals, 6 found as buyers in the corpus (6 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-09-27: 50Hertz Transmission GmbH, display: project 14, Abschnitt West - Anhörungsverfahren nach § 22 NABEG für Vorhaben 14, Abschnitt West (DE-0329). [source](https://www.netzausbau.de/SharedDocs/Termine/Fristen/210910_PF-Unterlagen_14-West.html)  
  **Predicted** If the Bundesnetzagentur register shows that the plan documents of a section are put on public display (public participation, § 22 NABEG), expect a works call for tenders (CPV starting 45) that names the same section or stretch from the operator of that section within 730 days. Window closes 2023-09-27.  
  **Happened** 2021-12-03, 67 days later: 50Hertz Transmission GmbH, Freileitungsbau 380-kV-Leitung Röhrsdorf - Weida - Remptendorf (Abschnitt Weida - Remptendorf). [ted:619798-2021](https://ted.europa.eu/en/notice/-/detail/619798-2021)
- **Saw** 2022-01-17: 50Hertz Transmission GmbH, display: project 14, Abschnitt Ost - Anhörung im Planfeststellungs-Abschnitt Ost (Vorhaben 14) (DE-0362). [source](https://www.netzausbau.de/SharedDocs/Termine/Fristen/220117_PlanSiG14-O.html)  
  **Predicted** If the Bundesnetzagentur register shows that the plan documents of a section are put on public display (public participation, § 22 NABEG), expect a works call for tenders (CPV starting 45) that names the same section or stretch from the operator of that section within 730 days. Window closes 2024-01-17.  
  **Happened** 2022-05-06, 109 days later: 50Hertz Transmission GmbH, Freileitungsbauprojekt 380kV Leitung Röhrsdorf-Weida und Pulgar - Vieselbach. [ted:245334-2022](https://ted.europa.eu/en/notice/-/detail/245334-2022)
- **Saw** 2022-02-21: 50Hertz Transmission GmbH, display: project 13, Abschnitt Mitte - Anhörungsverfahren für Vorhaben 13, Abschnitt Mitte (DE-0371). [source](https://www.netzausbau.de/SharedDocs/Termine/Fristen/220221_Unterlagen22_13-M.html)  
  **Predicted** If the Bundesnetzagentur register shows that the plan documents of a section are put on public display (public participation, § 22 NABEG), expect a works call for tenders (CPV starting 45) that names the same section or stretch from the operator of that section within 730 days. Window closes 2024-02-21.  
  **Happened** 2022-05-06, 74 days later: 50Hertz Transmission GmbH, Freileitungsbauprojekt 380kV Leitung Röhrsdorf-Weida und Pulgar - Vieselbach. [ted:245334-2022](https://ted.europa.eu/en/notice/-/detail/245334-2022)
- **Saw** 2024-02-14: 50Hertz Transmission GmbH, display: project 44, Abschnitt Süd - Öffentlichkeitsbeteiligung zu den Planunterlagen für Vorhaben 44, Abschnitt Süd (DE-0622). [source](https://www.netzausbau.de/SharedDocs/Termine/Fristen/240214_Anhoerung22_44-S.html)  
  **Predicted** If the Bundesnetzagentur register shows that the plan documents of a section are put on public display (public participation, § 22 NABEG), expect a works call for tenders (CPV starting 45) that names the same section or stretch from the operator of that section within 730 days. Window closes 2026-02-13.  
  **Happened** 2024-03-21, 36 days later: 50Hertz Transmission GmbH, Netzanbindung Südharz - Montage-/Demontageleistungen zum Ersatzneubau der 380-kV-Leitung Wolkramshausen – Vieselbach 473/474. [ted:171035-2024](https://ted.europa.eu/en/notice/-/detail/171035-2024)
- **Saw** 2024-11-13: 50Hertz Transmission GmbH, display: project 44, Abschnitt Nord - Öffentlichkeitsbeteiligung zu den Planunterlagen für Vorhaben 44, Abschnitt Nord (DE-0712). [source](https://www.netzausbau.de/SharedDocs/Termine/Fristen/241113_Anhoerung22_44-Nord.html)  
  **Predicted** If the Bundesnetzagentur register shows that the plan documents of a section are put on public display (public participation, § 22 NABEG), expect a works call for tenders (CPV starting 45) that names the same section or stretch from the operator of that section within 730 days. Window closes 2026-11-13.  
  **Happened** 2025-02-12, 91 days later: 50Hertz Transmission GmbH, Netzanbindung Südharz Abschnitt Nord (Schraplau/Obhausen - Wolkramshausen) - Montage-/Demontageleistungen zum Ersatzneubau der 380-kV-Leitung Querfurt - Wolkramshausen 469/470. [ted:95177-2025](https://ted.europa.eu/en/notice/-/detail/95177-2025)

Signals with no tender (false alarms): 2022-01-17 Amprion GmbH (DE-0363); 2023-05-26 Amprion GmbH (DE-0521); 2023-10-23 TenneT TSO GmbH (DE-0580).
Tenders with no signal (misses): [ted:794348-2026](https://ted.europa.eu/en/notice/-/detail/794348-2026) 2026-11-16; [ted:794378-2026](https://ted.europa.eu/en/notice/-/detail/794378-2026) 2026-11-16; [ted:771477-2026](https://ted.europa.eu/en/notice/-/detail/771477-2026) 2026-11-06.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

# PARTIAL: Interreg Lithuania-Poland: project number on the approved-projects page

**Idea.** When the programme page lists an approved project with its number, the partners quote the number in the tenders that spend the grant.
**Rule.** If an Interreg Lithuania-Poland project is shown with its project number on the programme page of approved projects, expect a TED tender from a project partner quoting the number within 540 days. (Cautious setting 365 days, wide setting 730 days.)
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Interreg VI-A Lithuania-Poland, approved projects

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (6 of 25 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 0.85 (95% interval 0.52 to 1.39) over a baseline of 89%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (12% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 104 in the file, 104 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 20%: 21 of 104 (95% interval 14% to 29%) |
| Baseline 1: same organisations, random days away from the signal's own window | 89% (organisation level; after the signal: 75%; n=8) |
| Baseline 2: matched organisations without the signal | 57% (34 control organisations) |
| Same organisations, same length of time just before the signal | 88% |
| Lift over random days | 0.85 (95% interval 0.52 to 1.39) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.27 (95% interval 0.63 to 2.57) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 6 of 31 codes ever seen in a notice |
| Lead time (signal to tender) | median 268.0 days; middle half 99.0 to 456.0; 86% at least 30 days ahead (n=21) |
| Real tenders in scope | 155; caught 2 (1.3%); missed 153 |
| Of those in Viran's dataset | 6 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 104 | 12% (12) | 1.3% (2 of 155) | 0.75 |
| balanced | 540 | 104 | 20% (21) | 1.3% (2 of 155) | 0.85 |
| wide | 730 | 24 | 21% (5) | 1.3% (2 of 155) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 104 scoreable signals (need 30)
- PASS **hit rate**: 20%, 95% interval 14% to 29% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 6 of 25 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 0.85 (95% interval 0.52 to 1.39) over a baseline of 89%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 12% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 268.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-08-15: before 21% (5 of 24), after 20% (16 of 80)

## Leakage
- Signals with any linked tender: 25. Tender on or before the signal (and none after): 3. Same procedure as the signal: 0. Share not ahead: 12%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 104. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 31; already in a notice on or before the signal date: 6; only ever in awards, direct awards or prior notices (no call): 6.

## Out of time
- cut 2024-08-15: before 21% (5 of 24), after 20% (16 of 80). Holds.

## Organisations
- 82 organisations in the signals, 7 found as buyers in the corpus (0 exact name, 6 by name inside name, 1 by key words, 0 by national id); 75 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-08-15: M.Zyndram-Koscialkowski Hospital of the Ministry of Internal Affairs and Administration in Białystok, Implementation of the Prevention Programme of the Digestive Tract Diseases in podlaskie voivodeship and taurage county through the useness of highly specialised medical equipment and telemedicine tool (LTPL00204). [source](https://web.archive.org/web/20240815114450/https://lietuva-polska.eu/pl/projekty/)  
  **Predicted** If an Interreg Lithuania-Poland project is shown with its project number on the programme page of approved projects, expect a TED tender from a project partner quoting the number within 540 days. (Cautious setting 365 days, wide setting 730 days.). Window closes 2026-02-06.  
  **Happened** 2024-11-22, 99 days later: Samodzielny Publiczny Zakład Opieki Zdrowotnej Ministerstwa Spraw Wewnętrznych i Administracji w Białymstoku im. Mariana Zyndrama-Kościałkowskiego, Zakup systemu PACS z teleradiologią do SP ZOZ MSWiA w Białymstoku im. Mariana Zyndrama-Kościałkowskiego - Interreg VI-A Litwa-Polska (oprogramowanie + sprzęt). [ted:713513-2024](https://ted.europa.eu/en/notice/-/detail/713513-2024)
- **Saw** 2024-08-15: Independent Public Health Care Unit Voivodship Emergency Medical Station in Bialystok, We move the borders – cross-border cooperation between Poland and Lithuania (LTPL00032). [source](https://web.archive.org/web/20240815114450/https://lietuva-polska.eu/pl/projekty/)  
  **Predicted** If an Interreg Lithuania-Poland project is shown with its project number on the programme page of approved projects, expect a TED tender from a project partner quoting the number within 540 days. (Cautious setting 365 days, wide setting 730 days.). Window closes 2026-02-06.  
  **Happened** 2024-09-09, 25 days later: Greitosios medicinos pagalbos tarnyba, GREITOSIOS MEDICINOS PAGALBOS AUTOMOBILIAI (60 VNT.). [ted:538160-2024](https://ted.europa.eu/en/notice/-/detail/538160-2024)
- **Saw** 2025-04-28: Suwalki commune; Gmina Suwałki, Clean water for everyone (LTPL00377). [source](https://web.archive.org/web/20250428100629/https://lietuva-polska.eu/approved-projects/)  
  **Predicted** If an Interreg Lithuania-Poland project is shown with its project number on the programme page of approved projects, expect a TED tender from a project partner quoting the number within 540 days. (Cautious setting 365 days, wide setting 730 days.). Window closes 2026-10-20.  
  **Happened** 2026-01-21, 268 days later: UAB "Tvarkyba", Hidrodinaminio automobilio ir asenizacijos mašinos pirkimas. [ted:44867-2026](https://ted.europa.eu/en/notice/-/detail/44867-2026)
- **Saw** 2025-04-28: Independent Public Healthcare Center in Sejny, Radiology Across Borders (LTPL00443). [source](https://web.archive.org/web/20250428100629/https://lietuva-polska.eu/approved-projects/)  
  **Predicted** If an Interreg Lithuania-Poland project is shown with its project number on the programme page of approved projects, expect a TED tender from a project partner quoting the number within 540 days. (Cautious setting 365 days, wide setting 730 days.). Window closes 2026-10-20.  
  **Happened** 2026-07-28, 456 days later: SAMODZIELNY PUBLICZNY ZAKŁAD OPIEKI ZDROWOTNEJ W SEJNACH, Zakup, dostawa i instalacja tomografu komputerowego  w ramach  Projektu nr LTPL00443 pn. „Radiology Across Borders” (Radiologia ponad granicami) dofinansowany ze środków Europejskiego Funduszu Rozwoju. [ted:520762-2026](https://ted.europa.eu/en/notice/-/detail/520762-2026)
- **Saw** 2025-04-28: Alytus polyclinic, Providing high-quality medical services in the Polish-Lithuanian border area based on new digital technologies (LTPL00438). [source](https://web.archive.org/web/20250428100629/https://lietuva-polska.eu/approved-projects/)  
  **Predicted** If an Interreg Lithuania-Poland project is shown with its project number on the programme page of approved projects, expect a TED tender from a project partner quoting the number within 540 days. (Cautious setting 365 days, wide setting 730 days.). Window closes 2026-10-20.  
  **Happened** 2026-08-10, 469 days later: ,,Pro-Medica'' w Ełku Sp. z o.o., „Zakup trzech monitorów medycznych tj. komputerów medycznych AIO na potrzeby „Pro-Medica" w Ełku Sp. z o.o.”. [ted:551939-2026](https://ted.europa.eu/en/notice/-/detail/551939-2026)

Signals with no tender (false alarms): 2024-08-15 The City of Suwałki (LTPL00046); 2025-04-28 Lithuanian Police School (LTPL00382); 2025-04-28 Punsk Municipality; Gmina Puńsk (LTPL00500).
Tenders with no signal (misses): [ted:825049-2026](https://ted.europa.eu/en/notice/-/detail/825049-2026) 2026-11-27; [ted:810090-2026](https://ted.europa.eu/en/notice/-/detail/810090-2026) 2026-11-20; [ted:803841-2026](https://ted.europa.eu/en/notice/-/detail/803841-2026) 2026-11-19.

## Earlier claim
- {"where": "signals/proof/w3-codes-wide.md, Interreg Lithuania-Poland", "n_signals": 104, "hit_rate": 0.2308, "median_lead_days": 233, "baseline": null, "verdict": "WORKS", "text": "24 of 104 numbers followed by a TED competition notice"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

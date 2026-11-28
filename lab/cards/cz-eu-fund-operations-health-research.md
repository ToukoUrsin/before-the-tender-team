# PARTIAL: Czechia: EU-fund list of operations, hospitals and research bodies

**Idea.** When a project code first appears in the Czech monthly list of EU-funded operations, the beneficiary has a signed grant and will tender, quoting the same code.
**Rule.** If a hospital or research body appears with a new project code in the Czech list of EU-funded operations, expect a TED contract notice from it quoting the same code within 540 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** DotaceEU.cz Seznam operací (List of Operations 2021-2027), 43 monthly xlsx snapshots Feb 2023 to Nov 2026

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (50 of 225 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.07 (95% interval 1.03 to 1.10) over a baseline of 89%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (11% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 1322 in the file, 877 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 17%: 153 of 877 (95% interval 15% to 20%) |
| Baseline 1: same organisations, random days away from the signal's own window | 89% (organisation level; after the signal: 95%; n=796) |
| Baseline 2: matched organisations without the signal | 88% (282 control organisations) |
| Same organisations, same length of time just before the signal | 90% |
| Lift over random days | 1.07 (95% interval 1.03 to 1.10) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.08 (95% interval 1.05 to 1.12) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 70 of 397 codes ever seen in a notice |
| Lead time (signal to tender) | median 93.0 days; middle half 41.0 to 250.0; 81% at least 30 days ahead (n=153) |
| Real tenders in scope | 20746; caught 957 (4.6%); missed 19789 |
| Of those in Viran's dataset | 123 in scope, 19 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 1071 | 14% (151) | 3.6% (743 of 20746) | 1.06 |
| balanced | 540 | 877 | 17% (153) | 4.6% (957 of 20746) | 1.07 |
| wide | 730 | 585 | 21% (120) | 5.5% (1145 of 20746) | 1.05 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 877 scoreable signals (need 30)
- PASS **hit rate**: 17%, 95% interval 15% to 20% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 50 of 225 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.07 (95% interval 1.03 to 1.10) over a baseline of 89%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 11% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 93.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-07: before 18% (117 of 647), after 16% (36 of 230)

## Leakage
- Signals with any linked tender: 225. Tender on or before the signal (and none after): 25. Same procedure as the signal: 0. Share not ahead: 11%.
- Hits inside 7 days: 5 (3.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 397; already in a notice on or before the signal date: 70; only ever in awards, direct awards or prior notices (no call): 172.

## Out of time
- cut 2025-01-07: before 18% (117 of 647), after 16% (36 of 230). Holds.

## Organisations
- 375 organisations in the signals, 293 found as buyers in the corpus (38 exact name, 5 by name inside name, 58 by key words, 192 by national id); 82 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-04-17: Nemocnice následné péče LDN Horažďovice, s.r.o., Horažďovická nemocnice-Modernizace ICT pro zvýšení úrovně kybernetické bezpečnosti | Integrovaný regionální operační program | grant act signed 2023-03-16 (CZ.06.01.01/00/22_004/0000085). [source](https://dotaceeu.cz/getmedia/ed9bbe96-6e35-4ed8-94e8-b2040684cf55/2023_04_Seznam-operaci_(List-of-Operations)_21.xlsx.aspx?ext=.xlsx)  
  **Predicted** If a hospital or research body appears with a new project code in the Czech list of EU-funded operations, expect a TED contract notice from it quoting the same code within 540 days. Window closes 2024-10-08.  
  **Happened** 2023-07-19, 93 days later: Klatovská nemocnice, a.s., MODERNIZACE ICT PRO ZVÝŠENÍ KYBERNETICKÉ BEZPEČNOSTI. [ted:438254-2023](https://ted.europa.eu/en/notice/-/detail/438254-2023)
- **Saw** 2024-08-07: Zdravotnická záchranná služba Pardubického kraje, Česko-polský maják | Program Interreg Česko - Polsko | grant act signed 2024-07-19 (CZ.11.04.02/00/23_003/0000091). [source](https://dotaceeu.cz/getmedia/23d032d3-55b4-4150-9349-55a015eb4ae0/2024_08_Seznam-operaci_List-of-Operations_21.xlsx.aspx?ext=.xlsx)  
  **Predicted** If a hospital or research body appears with a new project code in the Czech list of EU-funded operations, expect a TED contract notice from it quoting the same code within 540 days. Window closes 2026-01-29.  
  **Happened** 2024-09-17, 41 days later: Zdravotnická záchranná služba Pardubického kraje, Dodávka AV techniky nového výcvikového střediska ZZSPAK. [ted:558618-2024](https://ted.europa.eu/en/notice/-/detail/558618-2024)
- **Saw** 2025-02-06: Univerzita Tomáše Bati ve Zlíně, Modernizace infrastruktury a lepší akademické nástroje | Operační program Jan Amos Komenský | grant act signed 2025-01-29 (CZ.02.02.01/00/23_023/0008905). [source](https://dotaceeu.cz/getmedia/7628e470-59bd-444b-bae0-4409e8d897aa/2025_02_Seznam-operaci_List-of-Operations_21.xlsx.aspx?ext=.xlsx)  
  **Predicted** If a hospital or research body appears with a new project code in the Czech list of EU-funded operations, expect a TED contract notice from it quoting the same code within 540 days. Window closes 2026-07-31.  
  **Happened** 2025-02-21, 15 days later: Univerzita Tomáše Bati ve Zlíně, UTB - MILAN - FAI - Výměna systému EKV – objekt U5 a U56. [ted:119117-2025](https://ted.europa.eu/en/notice/-/detail/119117-2025)
- **Saw** 2025-05-09: Nemocnice Sokolov s.r.o., Kyberbezpečnost a digitalizace v nemocnici Sokolov | Integrovaný regionální operační program | grant act signed 2025-04-23 (CZ.06.01.01/00/23_078/0006559). [source](https://dotaceeu.cz/getmedia/b9058130-58e2-45b0-a312-a5cd8c2915fb/2025_05_Seznam-operaci_List-of-Operations_21.xlsx.aspx?ext=.xlsx)  
  **Predicted** If a hospital or research body appears with a new project code in the Czech list of EU-funded operations, expect a TED contract notice from it quoting the same code within 540 days. Window closes 2026-10-31.  
  **Happened** 2026-01-14, 250 days later: Nemocnice Sokolov s.r.o., Nemocnice Sokolov s.r.o. - Modernizace vnitřního IT prostředí - eHealth. [ted:24719-2026](https://ted.europa.eu/en/notice/-/detail/24719-2026)
- **Saw** 2025-05-09: Dětská psychiatrická nemocnice Opařany, eHealth Dětská psychiatrická nemocnice Opařany | Integrovaný regionální operační program | grant act signed 2025-03-28 (CZ.06.01.01/00/23_079/0006424). [source](https://dotaceeu.cz/getmedia/b9058130-58e2-45b0-a312-a5cd8c2915fb/2025_05_Seznam-operaci_List-of-Operations_21.xlsx.aspx?ext=.xlsx)  
  **Predicted** If a hospital or research body appears with a new project code in the Czech list of EU-funded operations, expect a TED contract notice from it quoting the same code within 540 days. Window closes 2026-10-31.  
  **Happened** 2026-04-30, 356 days later: Dětská psychiatrická nemocnice Opařany, Pořízení nemocničního informačního systému pro DPN Opařany. [ted:299895-2026](https://ted.europa.eu/en/notice/-/detail/299895-2026)

Signals with no tender (false alarms): 2023-03-08 Vysoké učení technické v Brně (CZ.02.01.01/00/22_010/0002552); 2024-02-07 Strojírenský zkušební ústav, s.p. (CZ.03.01.03/00/22_035/0001908); 2024-12-17 Univerzita Karlova (CZ.02.02.01/00/23_024/0008899).
Tenders with no signal (misses): [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:824565-2026](https://ted.europa.eu/en/notice/-/detail/824565-2026) 2026-11-27; [ted:824600-2026](https://ted.europa.eu/en/notice/-/detail/824600-2026) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/cee-fund-registers.md Measured numbers (Conversion); signals_summary.csv row cee-fund-registers", "n_signals": 877, "hit_rate": 0.215, "median_lead_days": 90, "baseline": null, "verdict": "PROVEN", "text": "projects first listed Mar 2023 to Jun 2025 with a TED competition notice quoting the code (any later date): hospitals 81 of 415 (20%), universities and research institutes 108 of 462 (23%); 807 exact-code pairs, median 90 days, 67% at least 30 days ahead, 25% tender first"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

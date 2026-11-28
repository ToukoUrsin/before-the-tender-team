# PARTIAL: Czechia: EU-fund list of operations, all beneficiaries

**Idea.** When a project code first appears in the Czech monthly list of EU-funded operations, the beneficiary has a signed grant and will tender, quoting the same code.
**Rule.** If a project code first appears in the Czech list of EU-funded operations, expect a TED contract notice quoting the same code within 540 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** DotaceEU.cz Seznam operací (List of Operations 2021-2027), 43 monthly xlsx snapshots Feb 2023 to Nov 2026

**Verdict: PARTIAL.** fails: hit rate (2.0%, 95% interval 1.9% to 2.2% (lower end must reach 10%)); fails: the code is not in tenders before the signal (216 of 830 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.20 (95% interval 1.17 to 1.24) over a baseline of 54%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (21% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)); fails: holds after the cut date (cut 2024-12-17: before 2.4% (413 of 17442), after 1.2% (78 of 6691))

| | |
|---|---|
| Signals | 38750 in the file, 24133 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 2.0%: 491 of 24133 (95% interval 1.9% to 2.2%) |
| Baseline 1: same organisations, random days away from the signal's own window | 54% (organisation level; after the signal: 65%; n=6510) |
| Baseline 2: matched organisations without the signal | 51% (264 control organisations) |
| Same organisations, same length of time just before the signal | 57% |
| Lift over random days | 1.20 (95% interval 1.17 to 1.24) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.28 (95% interval 1.25 to 1.32) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 326 of 1637 codes ever seen in a notice |
| Lead time (signal to tender) | median 123.0 days; middle half 60.0 to 257.5; 87% at least 30 days ahead (n=491) |
| Real tenders in scope | 51225; caught 1720 (3.4%); missed 49505 |
| Of those in Viran's dataset | 242 in scope, 26 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 30722 | 1.5% (467) | 2.7% (1385 of 51225) | 1.23 |
| balanced | 540 | 24133 | 2.0% (491) | 3.4% (1720 of 51225) | 1.20 |
| wide | 730 | 16662 | 2.6% (437) | 3.9% (1991 of 51225) | 1.22 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 24133 scoreable signals (need 30)
- FAIL **hit rate**: 2.0%, 95% interval 1.9% to 2.2% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 216 of 830 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.20 (95% interval 1.17 to 1.24) over a baseline of 54%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 21% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 123.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-12-17: before 2.4% (413 of 17442), after 1.2% (78 of 6691)

## Leakage
- Signals with any linked tender: 830. Tender on or before the signal (and none after): 172. Same procedure as the signal: 0. Share not ahead: 21%.
- Hits inside 7 days: 8 (1.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 1637; already in a notice on or before the signal date: 326; only ever in awards, direct awards or prior notices (no call): 807.

## Out of time
- cut 2024-12-17: before 2.4% (413 of 17442), after 1.2% (78 of 6691). Does not hold.

## Organisations
- 20444 organisations in the signals, 5033 found as buyers in the corpus (367 exact name, 232 by name inside name, 1916 by key words, 2518 by national id); 15411 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-04-17: Základní škola Světlo s.r.o., Modernizace ZŠ Světlo, Třebíč | Integrovaný regionální operační program | grant act signed 2023-04-06 (CZ.06.04.01/00/22_112/0001292). [source](https://dotaceeu.cz/getmedia/ed9bbe96-6e35-4ed8-94e8-b2040684cf55/2023_04_Seznam-operaci_(List-of-Operations)_21.xlsx.aspx?ext=.xlsx)  
  **Predicted** If a project code first appears in the Czech list of EU-funded operations, expect a TED contract notice quoting the same code within 540 days. Window closes 2024-10-08.  
  **Happened** 2023-05-12, 25 days later: Základní škola Světlo s.r.o., Dodávky vybavení pro ZŠ Světlo, Třebíč. [ted:280492-2023](https://ted.europa.eu/en/notice/-/detail/280492-2023)
- **Saw** 2023-05-15: Město Český Brod, Digitalizace procesů města Český Brod | Integrovaný regionální operační program | grant act signed 2023-05-04 (CZ.06.01.01/00/22_009/0001982). [source](https://dotaceeu.cz/getmedia/318c948b-1387-49c1-9371-9600b9f424fd/Seznam-operaci-(List-of-Operations)-2021-2027_20230504.xlsx.aspx?ext=.xlsx)  
  **Predicted** If a project code first appears in the Czech list of EU-funded operations, expect a TED contract notice quoting the same code within 540 days. Window closes 2024-11-05.  
  **Happened** 2023-09-15, 123 days later: Město Český Brod, Digitalizace procesů města Český Brod. [ted:556997-2023](https://ted.europa.eu/en/notice/-/detail/556997-2023)
- **Saw** 2023-09-18: Nemocnice Třinec, příspěvková organizace, Zařízení pro úpravu zdravotnických odpadů Nemocnice Třinec | Operační program Životní prostředí 2021—2027 | grant act signed 2023-05-25 (CZ.05.01.05/11/22_014/0000587). [source](https://dotaceeu.cz/getmedia/432b6754-6df5-442c-968b-267650b13146/2023_09_Seznam-operaci_List-of-Operations_21.xlsx.aspx?ext=.xlsx)  
  **Predicted** If a project code first appears in the Czech list of EU-funded operations, expect a TED contract notice quoting the same code within 540 days. Window closes 2025-03-11.  
  **Happened** 2023-11-17, 60 days later: Nemocnice Třinec, příspěvková organizace, Zařízení pro úpravu zdravotnických odpadů Nemocnice Třinec (dodávka). [ted:698351-2023](https://ted.europa.eu/en/notice/-/detail/698351-2023)
- **Saw** 2024-02-07: Krajské ředitelství policie Královéhradeckého kraje, KŘP Khk - Dopravní technika pro krizové situace | Integrovaný regionální operační program | grant act signed 2023-12-27 (CZ.06.02.01/00/22_017/0002826). [source](https://dotaceeu.cz/getmedia/eedfa158-3748-4b00-89f3-881b372b9f90/2024_02_Seznam-operaci_List-of-Operations_21.xlsx.aspx?ext=.xlsx)  
  **Predicted** If a project code first appears in the Czech list of EU-funded operations, expect a TED contract notice quoting the same code within 540 days. Window closes 2025-07-31.  
  **Happened** 2025-03-05, 392 days later: Krajské ředitelství policie Královéhradeckého kraje, Dopravní technika pro krizové situace. [ted:143704-2025](https://ted.europa.eu/en/notice/-/detail/143704-2025)
- **Saw** 2024-03-07: Město Kuřim, Obměna gastrotechnologie ve stravovacím provozu Centrum sociálních služeb Kuřim | Operační program Životní prostředí 2021—2027 | grant act signed 2024-02-20 (CZ.05.01.01/02/22_008/0001941). [source](https://dotaceeu.cz/getmedia/72708040-55be-4a25-b094-e3a3bfc0c08e/2024_03_Seznam-operaci_List-of-Operations_21.xlsx.aspx?ext=.xlsx)  
  **Predicted** If a project code first appears in the Czech list of EU-funded operations, expect a TED contract notice quoting the same code within 540 days. Window closes 2025-08-29.  
  **Happened** 2024-11-19, 257 days later: Město Kuřim, Obměna gastrotechnologie ve stravovacím provozu Centrum sociálních služeb Kuřim. [ted:705898-2024](https://ted.europa.eu/en/notice/-/detail/705898-2024)

Signals with no tender (false alarms): 2023-03-08 Vysoké učení technické v Brně (CZ.02.01.01/00/22_010/0002552); 2023-12-01 DIKRT spol. s r.o. (CZ.01.04.01/01/22_006/0000148); 2024-11-13 Zlínský kraj (CZ.05.01.01/XX/23_037/0003261).
Tenders with no signal (misses): [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:824565-2026](https://ted.europa.eu/en/notice/-/detail/824565-2026) 2026-11-27; [ted:824600-2026](https://ted.europa.eu/en/notice/-/detail/824600-2026) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/cee-fund-registers.md Measured numbers (Conversion)", "n_signals": 24133, "hit_rate": 0.028, "median_lead_days": 90, "baseline": null, "verdict": "PROVEN", "text": "first listed Mar 2023 to Jun 2025: hospitals 81/415, research 108/462, municipalities and regions 231/5,458 (4%), others 250/17,798 (1%); total 670 of 24,133; pairs: n=807, median 90 days, 204 (25%) tender at or before listing"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

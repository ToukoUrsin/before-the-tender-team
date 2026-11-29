# PROVEN: Czech Republic: a hospital's REACT-EU application in the two large-equipment calls (99: oncology, cardiology and other vulnerable patients; 100: laboratories and infectious-disease units) is on the list of registered applications -> the hospital's call for tenders quoting that number

**Idea.** The two calls with the largest projects (typical grant CZK 40 to 150 million). The programme site published every registered application with its number on 30 Jul and 2 Aug 2021; grant decisions came from October 2021 and tenders mostly in 2022.
**Rule.** If a hospital's REACT-EU application in IROP call 99 or 100 is on the public list of registered applications with its registration number, expect the hospital's call for tenders on TED quoting that number within 540 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** IROP per-call project lists (irop.gov.cz) and the monthly list of operations 2014-2020 (dotaceeu.cz)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 55 in the file, 55 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 87%: 48 of 55 (95% interval 76% to 94%) |
| Baseline 1: same organisations, random days away from the signal's own window | 100% (organisation level; after the signal: 100%; n=55) |
| Baseline 2: matched organisations without the signal | 100% (49 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.00 (95% interval 0.97 to 1.05) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.00 (95% interval 0.97 to 1.04) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 50 codes ever seen in a notice |
| Lead time (signal to tender) | median 269.5 days; middle half 162.2 to 310.8; 98% at least 30 days ahead (n=48) |
| Real tenders in scope | 17614; caught 237 (1.4%); missed 17377 |
| Of those in Viran's dataset | 57 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 55 | 25% (14) | 0.1% (25 of 17614) | 0.99 |
| balanced | 540 | 55 | 87% (48) | 1.4% (237 of 17614) | 1.00 |
| wide | 730 | 55 | 91% (50) | 1.9% (340 of 17614) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 55 scoreable signals (need 30)
- PASS **hit rate**: 87%, 95% interval 76% to 94% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 50 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.97 to 1.05) over a baseline of 100%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 269.5 days (need 30)
- PASS **holds after the cut date**: cut 2021-07-31: before 79% (19 of 24), after 94% (29 of 31)

## Leakage
- Signals with any linked tender: 50. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 50; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2021-07-31: before 79% (19 of 24), after 94% (29 of 31). Holds.

## Organisations
- 33 organisations in the signals, 33 found as buyers in the corpus (7 exact name, 0 by name inside name, 0 by key words, 26 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-07-30: Nemocnice České Budějovice, a.s., REACT-EU project CZ.06.6.127/0.0/0.0/21_123/0016678 (IROP call 100): Modernizace a obnova laboratorních kapacit Nemocnice České Budějovice, a.s. (CZ.06.6.127/0.0/0.0/21_123/0016678). [source](https://irop.gov.cz/getmedia/4c6e0ca6-6de7-4896-85ae-977b00468c07/100-vyzva_REACT-EU_30-07-2021.pdf.aspx?ext=.pdf)  
  **Predicted** If a hospital's REACT-EU application in IROP call 99 or 100 is on the public list of registered applications with its registration number, expect the hospital's call for tenders on TED quoting that number within 540 days. Window closes 2023-01-21.  
  **Happened** 2021-12-31, 154 days later: Nemocnice České Budějovice,a.s., Automatický biochemický analyzátor. [ted:673459-2021](https://ted.europa.eu/en/notice/-/detail/673459-2021)
- **Saw** 2021-08-02: Ústřední vojenská nemocnice - Vojenská fakultní nemocnice Praha, REACT-EU project CZ.06.6.127/0.0/0.0/21_122/0016668 (IROP call 99): Pořízení ozařovače pro radioterapii řízenou obrazem magnetické rezonance (CZ.06.6.127/0.0/0.0/21_122/0016668). [source](https://irop.gov.cz/getmedia/4a982143-d353-411f-8c07-e567df0a4e90/99-vyzva_REACT-EU_30-07-2021_reg-zadosti.pdf.aspx)  
  **Predicted** If a hospital's REACT-EU application in IROP call 99 or 100 is on the public list of registered applications with its registration number, expect the hospital's call for tenders on TED quoting that number within 540 days. Window closes 2023-01-24.  
  **Happened** 2022-04-27, 268 days later: Ústřední vojenská nemocnice - Vojenská fakultní nemocnice Praha, Pořízení ozařovače pro radioterapii řízenou obrazem magnetické rezonance. [ted:220402-2022](https://ted.europa.eu/en/notice/-/detail/220402-2022)
- **Saw** 2021-08-02: Nemocnice Pardubického kraje, a.s., REACT-EU project CZ.06.6.127/0.0/0.0/21_122/0016649 (IROP call 99): NPK, a.s., Pardubická nemocnice - vybavení pro onkologické pacienty (CZ.06.6.127/0.0/0.0/21_122/0016649). [source](https://irop.gov.cz/getmedia/4a982143-d353-411f-8c07-e567df0a4e90/99-vyzva_REACT-EU_30-07-2021_reg-zadosti.pdf.aspx)  
  **Predicted** If a hospital's REACT-EU application in IROP call 99 or 100 is on the public list of registered applications with its registration number, expect the hospital's call for tenders on TED quoting that number within 540 days. Window closes 2023-01-24.  
  **Happened** 2022-06-08, 310 days later: Nemocnice Pardubického kraje, a.s., CT přístroje. [ted:307295-2022](https://ted.europa.eu/en/notice/-/detail/307295-2022)
- **Saw** 2021-08-02: Nemocnice AGEL Nový Jičín a.s., REACT-EU project CZ.06.6.127/0.0/0.0/21_122/0016655 (IROP call 99): Rozvoj a zvýšení odolnosti onkologické péče v Nemocnici AGEL Nový Jičín a.s. (CZ.06.6.127/0.0/0.0/21_122/0016655). [source](https://irop.gov.cz/getmedia/4a982143-d353-411f-8c07-e567df0a4e90/99-vyzva_REACT-EU_30-07-2021_reg-zadosti.pdf.aspx)  
  **Predicted** If a hospital's REACT-EU application in IROP call 99 or 100 is on the public list of registered applications with its registration number, expect the hospital's call for tenders on TED quoting that number within 540 days. Window closes 2023-01-24.  
  **Happened** 2021-11-29, 119 days later: Nemocnice AGEL Nový Jičín a.s., PET/CT vč. následného servisu. [ted:607887-2021](https://ted.europa.eu/en/notice/-/detail/607887-2021)
- **Saw** 2022-04-01: Nemocnice Havlíčkův Brod, příspěvková organizace, REACT-EU project CZ.06.6.127/0.0/0.0/21_123/0017225 (IROP call 100): Rozvoj infektologického pracoviště Nemocnice Havlíčkův Brod (CZ.06.6.127/0.0/0.0/21_123/0017225). [source](https://www.dotaceeu.cz/getmedia/2aef779a-fa34-47ef-9a30-7eb19a1c5a2a/2022_04_Seznam-operaci_List-of-operations.xlsx.aspx?ext=.xlsx)  
  **Predicted** If a hospital's REACT-EU application in IROP call 99 or 100 is on the public list of registered applications with its registration number, expect the hospital's call for tenders on TED quoting that number within 540 days. Window closes 2023-09-23.  
  **Happened** 2023-04-28, 392 days later: Nemocnice Havlíčkův Brod, příspěvková organizace, Nemocnice Havlíčkův Brod - přístrojové vybavení č. IV. [ted:257082-2023](https://ted.europa.eu/en/notice/-/detail/257082-2023)

Signals with no tender (false alarms): 2021-07-30 Krajská nemocnice Liberec, a.s. (CZ.06.6.127/0.0/0.0/21_123/0016674); 2021-07-30 Slezská nemocnice v Opavě, příspěvková organizace (CZ.06.6.127/0.0/0.0/21_123/0016681); 2021-07-30 Všeobecná fakultní nemocnice v Praze (CZ.06.6.127/0.0/0.0/21_123/0016694).
Tenders with no signal (misses): [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:824728-2026](https://ted.europa.eu/en/notice/-/detail/824728-2026) 2026-11-27; [ted:825045-2026](https://ted.europa.eu/en/notice/-/detail/825045-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

# PARTIAL: Czech Republic: a hospital's REACT-EU equipment project is on a public list with its registration number -> the hospital's call for tenders quoting that number

**Idea.** REACT-EU money in the Czech regional programme paid for hospital equipment in 2021 to 2023. Every project has a registration number, public on the programme's lists. Czech hospitals print that number in their TED notices, so each listed project is a dated forecast of the hospital's device tenders.
**Rule.** If a hospital's REACT-EU project is on a public list with its registration number, expect the hospital's call for tenders on TED quoting that number within 540 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** IROP per-call project lists (irop.gov.cz) and the monthly list of operations 2014-2020 (dotaceeu.cz)

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (17 of 165 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.01 (95% interval 0.98 to 1.05) over a baseline of 96%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 212 in the file, 212 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 75%: 159 of 212 (95% interval 69% to 80%) |
| Baseline 1: same organisations, random days away from the signal's own window | 96% (organisation level; after the signal: 97%; n=207) |
| Baseline 2: matched organisations without the signal | 58% (75 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.01 (95% interval 0.98 to 1.05) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.68 (95% interval 1.49 to 1.89) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 20 of 167 codes ever seen in a notice |
| Lead time (signal to tender) | median 177.0 days; middle half 97.5 to 257.5; 91% at least 30 days ahead (n=159) |
| Real tenders in scope | 20977; caught 990 (4.7%); missed 19987 |
| Of those in Viran's dataset | 79 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 212 | 39% (82) | 1.1% (223 of 20977) | 1.01 |
| balanced | 540 | 212 | 75% (159) | 4.7% (990 of 20977) | 1.01 |
| wide | 730 | 212 | 77% (164) | 6.7% (1400 of 20977) | 1.01 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 212 scoreable signals (need 30)
- PASS **hit rate**: 75%, 95% interval 69% to 80% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 17 of 165 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.01 (95% interval 0.98 to 1.05) over a baseline of 96%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.6% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 177.0 days (need 30)
- PASS **holds after the cut date**: cut 2021-10-08: before 88% (85 of 97), after 64% (74 of 115)

## Leakage
- Signals with any linked tender: 165. Tender on or before the signal (and none after): 1. Same procedure as the signal: 0. Share not ahead: 0.6%.
- Hits inside 7 days: 2 (1.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 167; already in a notice on or before the signal date: 20; only ever in awards, direct awards or prior notices (no call): 2.

## Out of time
- cut 2021-10-08: before 88% (85 of 97), after 64% (74 of 115). Holds.

## Organisations
- 113 organisations in the signals, 109 found as buyers in the corpus (28 exact name, 0 by name inside name, 1 by key words, 80 by national id); 4 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-08-02: Fakultní nemocnice Brno, REACT-EU project CZ.06.6.127/0.0/0.0/21_122/0016656 (IROP call 99): Přístrojové vybavení onkologie v rámci KOC Brno (CZ.06.6.127/0.0/0.0/21_122/0016656). [source](https://irop.gov.cz/getmedia/4a982143-d353-411f-8c07-e567df0a4e90/99-vyzva_REACT-EU_30-07-2021_reg-zadosti.pdf.aspx)  
  **Predicted** If a hospital's REACT-EU project is on a public list with its registration number, expect the hospital's call for tenders on TED quoting that number within 540 days. Window closes 2023-01-24.  
  **Happened** 2022-01-26, 177 days later: Fakultní nemocnice Brno, LSK věže. [ted:42828-2022](https://ted.europa.eu/en/notice/-/detail/42828-2022)
- **Saw** 2021-08-02: Fakultní nemocnice Plzeň, REACT-EU project CZ.06.6.127/0.0/0.0/21_122/0016652 (IROP call 99): OBNOVA VYBAVENÍ ONKOLOGICKÝCH PRACOVIŠŤ FN PLZEŇ (CZ.06.6.127/0.0/0.0/21_122/0016652). [source](https://irop.gov.cz/getmedia/4a982143-d353-411f-8c07-e567df0a4e90/99-vyzva_REACT-EU_30-07-2021_reg-zadosti.pdf.aspx)  
  **Predicted** If a hospital's REACT-EU project is on a public list with its registration number, expect the hospital's call for tenders on TED quoting that number within 540 days. Window closes 2023-01-24.  
  **Happened** 2022-07-06, 338 days later: Fakultní nemocnice Plzeň, Obnova vybavení onkologických pracovišť FN Plzeň. [ted:363838-2022](https://ted.europa.eu/en/notice/-/detail/363838-2022)
- **Saw** 2021-09-01: Fakultní nemocnice Ostrava, REACT-EU project CZ.06.6.127/0.0/0.0/21_121/0016274 (IROP call 98): A1 REKONSTRUKCE KARIM - JEDNOTKY ORIM 1, 2 VČETNĚ VYBAVENÍ ZDRAVOTNICKOU TECHNIKOU KARIM A JIP (CZ.06.6.127/0.0/0.0/21_121/0016274). [source](https://www.dotaceeu.cz/getmedia/47884143-6367-4ab3-ae32-d4a45b9d5ad5/2021_09_Seznam-operaci-_-List-of-operations.xlsx.aspx?ext=.xlsx)  
  **Predicted** If a hospital's REACT-EU project is on a public list with its registration number, expect the hospital's call for tenders on TED quoting that number within 540 days. Window closes 2023-02-23.  
  **Happened** 2021-12-07, 97 days later: Fakultní nemocnice Ostrava, FN Ostrava - Generátor pro pulzní radiofrekvenční terapii s příslušenstvím. [ted:623473-2021](https://ted.europa.eu/en/notice/-/detail/623473-2021)
- **Saw** 2021-09-01: Fakultní nemocnice Královské Vinohrady, REACT-EU project CZ.06.6.127/0.0/0.0/21_121/0016385 (IROP call 98): Pořízení přístrojové techniky a vybavení pracovišť FNKV s ohledem na potenciální hrozby (CZ.06.6.127/0.0/0.0/21_121/0016385). [source](https://www.dotaceeu.cz/getmedia/47884143-6367-4ab3-ae32-d4a45b9d5ad5/2021_09_Seznam-operaci-_-List-of-operations.xlsx.aspx?ext=.xlsx)  
  **Predicted** If a hospital's REACT-EU project is on a public list with its registration number, expect the hospital's call for tenders on TED quoting that number within 540 days. Window closes 2023-02-23.  
  **Happened** 2022-05-13, 254 days later: Fakultní nemocnice Královské Vinohrady, Pořízení přístrojové techniky a vybavení pracovišť navazující na UP - I. [ted:253595-2022](https://ted.europa.eu/en/notice/-/detail/253595-2022)
- **Saw** 2021-09-01: Oblastní nemocnice Náchod a.s., REACT-EU project CZ.06.6.127/0.0/0.0/21_121/0016262 (IROP call 98): Rozvoj a modernizace zdravotní péče v ON Náchod - UP Náchod (CZ.06.6.127/0.0/0.0/21_121/0016262). [source](https://www.dotaceeu.cz/getmedia/47884143-6367-4ab3-ae32-d4a45b9d5ad5/2021_09_Seznam-operaci-_-List-of-operations.xlsx.aspx?ext=.xlsx)  
  **Predicted** If a hospital's REACT-EU project is on a public list with its registration number, expect the hospital's call for tenders on TED quoting that number within 540 days. Window closes 2023-02-23.  
  **Happened** 2021-10-18, 47 days later: Oblastní nemocnice Náchod a.s., Oblastní nemocnice Náchod a.s. - Barvící automat. [ted:527062-2021](https://ted.europa.eu/en/notice/-/detail/527062-2021)

Signals with no tender (false alarms): 2021-07-30 Krajská nemocnice Liberec, a.s. (CZ.06.6.127/0.0/0.0/21_123/0016674); 2022-01-04 Všeobecná fakultní nemocnice v Praze (CZ.06.6.127/0.0/0.0/21_121/0016299); 2022-04-05 Nemocnice Strakonice, a.s. (CZ.06.6.127/0.0/0.0/21_125/0017505).
Tenders with no signal (misses): [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:824728-2026](https://ted.europa.eu/en/notice/-/detail/824728-2026) 2026-11-27; [ted:825045-2026](https://ted.europa.eu/en/notice/-/detail/825045-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

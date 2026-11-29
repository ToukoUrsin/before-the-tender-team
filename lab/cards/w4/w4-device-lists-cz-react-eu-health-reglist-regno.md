# PARTIAL: Czech Republic: a hospital's REACT-EU application is on the programme's list of registered applications (calls 99, 100, 102) with its registration number -> the hospital's call for tenders quoting that number

**Idea.** For three of the four REACT-EU health calls the programme site published the list of registered applications with registration numbers within days of the deadline, months before any grant decision. Call 98 had no such list (names only), so there the number is first public after the grant decision and some hospitals had already tendered.
**Rule.** If a hospital's REACT-EU application (IROP calls 99, 100, 102) is on a public list with its registration number, expect the hospital's call for tenders on TED quoting that number within 540 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** IROP per-call project lists (irop.gov.cz) and the monthly list of operations 2014-2020 (dotaceeu.cz)

**Verdict: PARTIAL.** fails: holds after the cut date (cut 2021-12-01: before 87% (46 of 53), after 32% (15 of 47))

| | |
|---|---|
| Signals | 100 in the file, 100 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 61%: 61 of 100 (95% interval 51% to 70%) |
| Baseline 1: same organisations, random days away from the signal's own window | 94% (organisation level; after the signal: 95%; n=96) |
| Baseline 2: matched organisations without the signal | 91% (84 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.00 (95% interval 0.94 to 1.08) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.04 (95% interval 0.96 to 1.13) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 64 codes ever seen in a notice |
| Lead time (signal to tender) | median 271.0 days; middle half 165.0 to 329.0; 98% at least 30 days ahead (n=61) |
| Real tenders in scope | 19939; caught 259 (1.3%); missed 19680 |
| Of those in Viran's dataset | 71 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 100 | 19% (19) | 0.1% (30 of 19939) | 1.03 |
| balanced | 540 | 100 | 61% (61) | 1.3% (259 of 19939) | 1.00 |
| wide | 730 | 100 | 64% (64) | 1.8% (364 of 19939) | 1.04 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 100 scoreable signals (need 30)
- PASS **hit rate**: 61%, 95% interval 51% to 70% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 64 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.94 to 1.08) over a baseline of 94%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 271.0 days (need 30)
- FAIL **holds after the cut date**: cut 2021-12-01: before 87% (46 of 53), after 32% (15 of 47)

## Leakage
- Signals with any linked tender: 64. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 64; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2021-12-01: before 87% (46 of 53), after 32% (15 of 47). Does not hold.

## Organisations
- 69 organisations in the signals, 65 found as buyers in the corpus (12 exact name, 0 by name inside name, 1 by key words, 52 by national id); 4 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-07-30: Nemocnice Pardubického kraje, a.s., REACT-EU project CZ.06.6.127/0.0/0.0/21_123/0016673 (IROP call 100): NPK, a.s., Pardubická nemocnice - laboratorní vybavení (CZ.06.6.127/0.0/0.0/21_123/0016673). [source](https://irop.gov.cz/getmedia/4c6e0ca6-6de7-4896-85ae-977b00468c07/100-vyzva_REACT-EU_30-07-2021.pdf.aspx?ext=.pdf)  
  **Predicted** If a hospital's REACT-EU application (IROP calls 99, 100, 102) is on a public list with its registration number, expect the hospital's call for tenders on TED quoting that number within 540 days. Window closes 2023-01-21.  
  **Happened** 2022-04-27, 271 days later: Nemocnice Pardubického kraje, a.s., Lékařské mikroskopy. [ted:220406-2022](https://ted.europa.eu/en/notice/-/detail/220406-2022)
- **Saw** 2021-07-30: Fakultní nemocnice Ostrava, REACT-EU project CZ.06.6.127/0.0/0.0/21_123/0016691 (IROP call 100): C1 Vybavení laboratorní technikou ÚLM a ostatních odborných pracovišť (CZ.06.6.127/0.0/0.0/21_123/0016691). [source](https://irop.gov.cz/getmedia/4c6e0ca6-6de7-4896-85ae-977b00468c07/100-vyzva_REACT-EU_30-07-2021.pdf.aspx?ext=.pdf)  
  **Predicted** If a hospital's REACT-EU application (IROP calls 99, 100, 102) is on a public list with its registration number, expect the hospital's call for tenders on TED quoting that number within 540 days. Window closes 2023-01-21.  
  **Happened** 2022-01-11, 165 days later: Fakultní nemocnice Ostrava, Montovací automat (krytí preparátů). [ted:13349-2022](https://ted.europa.eu/en/notice/-/detail/13349-2022)
- **Saw** 2021-08-02: Fakultní nemocnice Královské Vinohrady, REACT-EU project CZ.06.6.127/0.0/0.0/21_122/0016650 (IROP call 99): Pořízení přístrojové techniky a vybavení pro onkologické pacienty (CZ.06.6.127/0.0/0.0/21_122/0016650). [source](https://irop.gov.cz/getmedia/4a982143-d353-411f-8c07-e567df0a4e90/99-vyzva_REACT-EU_30-07-2021_reg-zadosti.pdf.aspx)  
  **Predicted** If a hospital's REACT-EU application (IROP calls 99, 100, 102) is on a public list with its registration number, expect the hospital's call for tenders on TED quoting that number within 540 days. Window closes 2023-01-24.  
  **Happened** 2022-06-27, 329 days later: Fakultní nemocnice Královské Vinohrady, Pořízení přístrojové techniky a vybavení pro onkologické pacienty - I. [ted:343455-2022](https://ted.europa.eu/en/notice/-/detail/343455-2022)
- **Saw** 2021-08-02: Centrum kardiovaskulární a transplantační chirurgie Brno, REACT-EU project CZ.06.6.127/0.0/0.0/21_122/0016664 (IROP call 99): Modernizace přístrojového vybavení CKTCH (CZ.06.6.127/0.0/0.0/21_122/0016664). [source](https://irop.gov.cz/getmedia/4a982143-d353-411f-8c07-e567df0a4e90/99-vyzva_REACT-EU_30-07-2021_reg-zadosti.pdf.aspx)  
  **Predicted** If a hospital's REACT-EU application (IROP calls 99, 100, 102) is on a public list with its registration number, expect the hospital's call for tenders on TED quoting that number within 540 days. Window closes 2023-01-24.  
  **Happened** 2022-08-30, 393 days later: Centrum kardiovaskulární a transplantační chirurgie Brno, Klinický informační systém CKTCH. [ted:470875-2022](https://ted.europa.eu/en/notice/-/detail/470875-2022)
- **Saw** 2022-03-01: Klatovská nemocnice, a.s., REACT-EU project CZ.06.6.127/0.0/0.0/21_125/0016983 (IROP call 102): Klatovská nemocnice - rozvoj laboratorních kapacit (CZ.06.6.127/0.0/0.0/21_125/0016983). [source](https://www.dotaceeu.cz/getmedia/d950e48b-ffae-4ff4-a9ac-27bca0528d3a/2022_03_Seznam-operaci_List-of-operations_1.xlsx.aspx?ext=.xlsx)  
  **Predicted** If a hospital's REACT-EU application (IROP calls 99, 100, 102) is on a public list with its registration number, expect the hospital's call for tenders on TED quoting that number within 540 days. Window closes 2023-08-23.  
  **Happened** 2022-06-21, 112 days later: Klatovská nemocnice, a.s., ZDRAVOTNICKÉ PŘÍSTROJE PRO KLATOVSKOU NEMOCNICI, A.S. - NÁKUP LABORATORNÍCH PŘÍSTROJŮ PRO VIROLOGII. [ted:332543-2022](https://ted.europa.eu/en/notice/-/detail/332543-2022)

Signals with no tender (false alarms): 2021-07-30 Krajská nemocnice Liberec, a.s. (CZ.06.6.127/0.0/0.0/21_123/0016674); 2022-04-01 Nemocnice Nové Město na Moravě, příspěvková organizace (CZ.06.6.127/0.0/0.0/21_125/0017306); 2022-04-05 AGEL Středomoravská nemocniční a.s. (CZ.06.6.127/0.0/0.0/21_125/0017520).
Tenders with no signal (misses): [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:824728-2026](https://ted.europa.eu/en/notice/-/detail/824728-2026) 2026-11-27; [ted:825045-2026](https://ted.europa.eu/en/notice/-/detail/825045-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

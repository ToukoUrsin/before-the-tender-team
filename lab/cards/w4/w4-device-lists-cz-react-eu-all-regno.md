# PARTIAL: Czech Republic: any REACT-EU project (hospitals, emergency services, social care) on a public list with its registration number -> a call for tenders quoting that number

**Idea.** The same list for every REACT-EU project of the Czech regional programme: hospitals, ambulance services, police and fire brigades, social-care homes. Most social projects are small and stay below the EU threshold.
**Rule.** If a REACT-EU project is on a public list with its registration number, expect a call for tenders on TED quoting that number within 540 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** IROP per-call project lists (irop.gov.cz) and the monthly list of operations 2014-2020 (dotaceeu.cz)

**Verdict: PARTIAL.** fails: holds after the cut date (cut 2021-12-01: before 57% (124 of 219), after 24% (99 of 419))

| | |
|---|---|
| Signals | 638 in the file, 638 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 35%: 223 of 638 (95% interval 31% to 39%) |
| Baseline 1: same organisations, random days away from the signal's own window | 80% (organisation level; after the signal: 86%; n=443) |
| Baseline 2: matched organisations without the signal | 61% (321 control organisations) |
| Same organisations, same length of time just before the signal | 56% |
| Lift over random days | 1.07 (95% interval 1.01 to 1.14) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.40 (95% interval 1.29 to 1.52) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 29 of 242 codes ever seen in a notice |
| Lead time (signal to tender) | median 144.0 days; middle half 91.0 to 235.5; 92% at least 30 days ahead (n=223) |
| Real tenders in scope | 26519; caught 1106 (4.2%); missed 25413 |
| Of those in Viran's dataset | 92 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 638 | 21% (132) | 1.1% (285 of 26519) | 1.06 |
| balanced | 540 | 638 | 35% (223) | 4.2% (1106 of 26519) | 1.07 |
| wide | 730 | 638 | 36% (228) | 5.7% (1517 of 26519) | 1.04 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 638 scoreable signals (need 30)
- PASS **hit rate**: 35%, 95% interval 31% to 39% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 23 of 233 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.07 (95% interval 1.01 to 1.14) over a baseline of 80%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 2.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 144.0 days (need 30)
- FAIL **holds after the cut date**: cut 2021-12-01: before 57% (124 of 219), after 24% (99 of 419)

## Leakage
- Signals with any linked tender: 233. Tender on or before the signal (and none after): 5. Same procedure as the signal: 0. Share not ahead: 2.1%.
- Hits inside 7 days: 2 (0.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 242; already in a notice on or before the signal date: 29; only ever in awards, direct awards or prior notices (no call): 9.

## Out of time
- cut 2021-12-01: before 57% (124 of 219), after 24% (99 of 419). Does not hold.

## Organisations
- 454 organisations in the signals, 272 found as buyers in the corpus (46 exact name, 3 by name inside name, 15 by key words, 208 by national id); 182 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-07-30: Nemocnice s poliklinikou Havířov, příspěvková organizace, REACT-EU project CZ.06.6.127/0.0/0.0/21_123/0016693 (IROP call 100): Rekonstrukce a modernizace infekčního oddělení (CZ.06.6.127/0.0/0.0/21_123/0016693). [source](https://irop.gov.cz/getmedia/4c6e0ca6-6de7-4896-85ae-977b00468c07/100-vyzva_REACT-EU_30-07-2021.pdf.aspx?ext=.pdf)  
  **Predicted** If a REACT-EU project is on a public list with its registration number, expect a call for tenders on TED quoting that number within 540 days. Window closes 2023-01-21.  
  **Happened** 2021-12-21, 144 days later: Nemocnice Havířov, příspěvková organizace, Rekonstrukce a modernizace infekčního oddělení - Modernizace přístrojové techniky Infekčního oddělení (přístroje). [ted:652546-2021](https://ted.europa.eu/en/notice/-/detail/652546-2021)
- **Saw** 2021-08-02: Fakultní nemocnice Královské Vinohrady, REACT-EU project CZ.06.6.127/0.0/0.0/21_122/0016650 (IROP call 99): Pořízení přístrojové techniky a vybavení pro onkologické pacienty (CZ.06.6.127/0.0/0.0/21_122/0016650). [source](https://irop.gov.cz/getmedia/4a982143-d353-411f-8c07-e567df0a4e90/99-vyzva_REACT-EU_30-07-2021_reg-zadosti.pdf.aspx)  
  **Predicted** If a REACT-EU project is on a public list with its registration number, expect a call for tenders on TED quoting that number within 540 days. Window closes 2023-01-24.  
  **Happened** 2022-06-27, 329 days later: Fakultní nemocnice Královské Vinohrady, Pořízení přístrojové techniky a vybavení pro onkologické pacienty - I. [ted:343455-2022](https://ted.europa.eu/en/notice/-/detail/343455-2022)
- **Saw** 2021-09-01: Fakultní Thomayerova nemocnice, REACT-EU project CZ.06.6.127/0.0/0.0/21_121/0016252 (IROP call 98): Multioborový rozvoj terapeutických a intervenčních postupů v péči o pacienty Fakultní Thomayerovy nemocnice v návaznosti na urgentní příjem (CZ.06.6.127/0.0/0.0/21_121/0016252). [source](https://www.dotaceeu.cz/getmedia/47884143-6367-4ab3-ae32-d4a45b9d5ad5/2021_09_Seznam-operaci-_-List-of-operations.xlsx.aspx?ext=.xlsx)  
  **Predicted** If a REACT-EU project is on a public list with its registration number, expect a call for tenders on TED quoting that number within 540 days. Window closes 2023-02-23.  
  **Happened** 2021-12-01, 91 days later: Fakultní Thomayerova nemocnice, Dodávky RTG techniky. [ted:613008-2021](https://ted.europa.eu/en/notice/-/detail/613008-2021)
- **Saw** 2021-09-01: Moravskoslezský kraj, REACT-EU project CZ.06.6.127/0.0/0.0/21_120/0016314 (IROP call 96/97 (emergency services)): Záchranný komunikační systém (CZ.06.6.127/0.0/0.0/21_120/0016314). [source](https://www.dotaceeu.cz/getmedia/47884143-6367-4ab3-ae32-d4a45b9d5ad5/2021_09_Seznam-operaci-_-List-of-operations.xlsx.aspx?ext=.xlsx)  
  **Predicted** If a REACT-EU project is on a public list with its registration number, expect a call for tenders on TED quoting that number within 540 days. Window closes 2023-02-23.  
  **Happened** 2021-10-08, 37 days later: Moravskoslezský kraj, Pořízení odolných notebooků. [ted:508339-2021](https://ted.europa.eu/en/notice/-/detail/508339-2021)
- **Saw** 2021-11-03: NH Hospital a.s., REACT-EU project CZ.06.6.127/0.0/0.0/21_121/0016359 (IROP call 98): POŘÍZENÍ PŘÍSTROJOVÉHO VYBAVENÍ PRO URGENTNÍ PRACOVIŠTĚ 2. TYPU NEMOCNICE HOŘOVICE (CZ.06.6.127/0.0/0.0/21_121/0016359). [source](https://www.dotaceeu.cz/getmedia/4a2e595b-42ca-421b-abef-3cb971388a75/2021_11_Seznam-operaci-_-List-of-operations.xlsx.aspx?ext=.xlsx)  
  **Predicted** If a REACT-EU project is on a public list with its registration number, expect a call for tenders on TED quoting that number within 540 days. Window closes 2023-04-27.  
  **Happened** 2022-06-24, 233 days later: NH Hospital a.s., Dodávka ultrazvukových skenerů. [ted:337868-2022](https://ted.europa.eu/en/notice/-/detail/337868-2022)

Signals with no tender (false alarms): 2021-07-30 Krajská nemocnice Liberec, a.s. (CZ.06.6.127/0.0/0.0/21_123/0016674); 2022-03-01 Nemocnice Tábor, a.s. (CZ.06.6.127/0.0/0.0/21_125/0017296); 2022-07-05 Charita Litoměřice (CZ.06.6.127/0.0/0.0/21_124/0017307).
Tenders with no signal (misses): [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:824595-2026](https://ted.europa.eu/en/notice/-/detail/824595-2026) 2026-11-27; [ted:824728-2026](https://ted.europa.eu/en/notice/-/detail/824728-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

# PARTIAL: Czech Republic: a health project of the 2021-2027 regional programme (IROP specific objective 4.3) first appears in the monthly list of operations -> a call for tenders quoting its registration number

**Idea.** The successor of the REACT-EU hospital calls: follow-up and long-term care, urgent admissions, oncology, psychiatry, public health labs. Same mechanism: the hospital prints the project registration number in its TED notice. Here only the monthly list is used as the signal, so the number is public only after the grant decision.
**Rule.** If a health project of IROP 2021-2027 (specific objective 4.3) first appears in the monthly list of operations, expect a call for tenders on TED quoting its registration number within 540 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** DotaceEU.cz Seznam operací (List of Operations 2021-2027), 43 monthly xlsx snapshots Feb 2023 to Nov 2026

**Verdict: PARTIAL.** fails: hit rate (14%, 95% interval 8.5% to 24% (lower end must reach 10%)); fails: the code is not in tenders before the signal (4 of 33 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.33 (95% interval 1.10 to 1.62) over a baseline of 67%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2023-12-31: before 20% (8 of 41), after 9.5% (4 of 42))

| | |
|---|---|
| Signals | 193 in the file, 83 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 14%: 12 of 83 (95% interval 8.5% to 24%) |
| Baseline 1: same organisations, random days away from the signal's own window | 67% (organisation level; after the signal: 90%; n=60) |
| Baseline 2: matched organisations without the signal | 77% (159 control organisations) |
| Same organisations, same length of time just before the signal | 72% |
| Lift over random days | 1.33 (95% interval 1.10 to 1.62) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.16 (95% interval 0.99 to 1.37) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 9 of 52 codes ever seen in a notice |
| Lead time (signal to tender) | median 184.0 days; middle half 78.5 to 395.0; 100% at least 30 days ahead (n=12) |
| Real tenders in scope | 13492; caught 109 (0.8%); missed 13383 |
| Of those in Viran's dataset | 56 in scope, 4 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 153 | 7.8% (12) | 0.4% (53 of 13492) | 1.13 |
| balanced | 540 | 83 | 14% (12) | 0.8% (109 of 13492) | 1.33 |
| wide | 730 | 66 | 17% (11) | 0.9% (117 of 13492) | 1.33 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 83 scoreable signals (need 30)
- FAIL **hit rate**: 14%, 95% interval 8.5% to 24% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 4 of 33 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.33 (95% interval 1.10 to 1.62) over a baseline of 67%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 6.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 184.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-12-31: before 20% (8 of 41), after 9.5% (4 of 42)

## Leakage
- Signals with any linked tender: 33. Tender on or before the signal (and none after): 2. Same procedure as the signal: 0. Share not ahead: 6.1%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 52; already in a notice on or before the signal date: 9; only ever in awards, direct awards or prior notices (no call): 19.

## Out of time
- cut 2023-12-31: before 20% (8 of 41), after 9.5% (4 of 42). Does not hold.

## Organisations
- 140 organisations in the signals, 108 found as buyers in the corpus (12 exact name, 0 by name inside name, 2 by key words, 94 by national id); 32 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-05-15: Sanatorium Jablunkov, a.s., Obměna a doplnění interiérového a přístrojového vybavení v Sanatoriu Jablunkov, a.s. | Integrovaný regionální operační program | grant act signed 2023-04-23 (CZ.06.04.03/00/22_031/0001987). [source](https://dotaceeu.cz/getmedia/318c948b-1387-49c1-9371-9600b9f424fd/Seznam-operaci-(List-of-Operations)-2021-2027_20230504.xlsx.aspx?ext=.xlsx)  
  **Predicted** If a health project of IROP 2021-2027 (specific objective 4.3) first appears in the monthly list of operations, expect a call for tenders on TED quoting its registration number within 540 days. Window closes 2024-11-05.  
  **Happened** 2023-10-20, 158 days later: Sanatorium Jablunkov, a.s., „Nemocniční lůžka a stolky – Sanatorium Jablunkov a.s.“. [ted:639352-2023](https://ted.europa.eu/en/notice/-/detail/639352-2023)
- **Saw** 2023-05-15: Olomoucký kraj, OLÚ Paseka - Modernizace lůžkového fondu pavilonu A | Integrovaný regionální operační program | grant act signed 2023-04-23 (CZ.06.04.03/00/22_031/0002069). [source](https://dotaceeu.cz/getmedia/318c948b-1387-49c1-9371-9600b9f424fd/Seznam-operaci-(List-of-Operations)-2021-2027_20230504.xlsx.aspx?ext=.xlsx)  
  **Predicted** If a health project of IROP 2021-2027 (specific objective 4.3) first appears in the monthly list of operations, expect a call for tenders on TED quoting its registration number within 540 days. Window closes 2024-11-05.  
  **Happened** 2023-07-28, 74 days later: Olomoucký kraj, OLÚ Paseka – Modernizace lůžkového fondu pavilonu A. [ted:455798-2023](https://ted.europa.eu/en/notice/-/detail/455798-2023)
- **Saw** 2023-05-15: Rehabilitační ústav Brandýs nad Orlicí, Rekonstrukce a pořízení vybavení pro Rehabilitační ústav Brandýs nad Orlicí | Integrovaný regionální operační program | grant act signed 2023-05-05 (CZ.06.04.03/00/22_031/0001997). [source](https://dotaceeu.cz/getmedia/318c948b-1387-49c1-9371-9600b9f424fd/Seznam-operaci-(List-of-Operations)-2021-2027_20230504.xlsx.aspx?ext=.xlsx)  
  **Predicted** If a health project of IROP 2021-2027 (specific objective 4.3) first appears in the monthly list of operations, expect a call for tenders on TED quoting its registration number within 540 days. Window closes 2024-11-05.  
  **Happened** 2023-07-28, 74 days later: Rehabilitační ústav Brandýs nad Orlicí, Vybavení pro Rehabilitační ústav Brandýs nad Orlicí. [ted:461757-2023](https://ted.europa.eu/en/notice/-/detail/461757-2023)
- **Saw** 2023-07-18: Fakultní nemocnice u sv. Anny v Brně, Zvýšení kvality následné zdravotní péče ve Fakultní nemocnici u sv. Anny v Brně | Integrovaný regionální operační program | grant act signed 2023-06-30 (CZ.06.04.03/00/22_032/0002220). [source](https://dotaceeu.cz/getmedia/7ad49b66-b608-42c7-9261-850848c2ffc4/2023_07_Seznam-operaci_List-of-Operations_21.xlsx.aspx?ext=.xlsx)  
  **Predicted** If a health project of IROP 2021-2027 (specific objective 4.3) first appears in the monthly list of operations, expect a call for tenders on TED quoting its registration number within 540 days. Window closes 2025-01-08.  
  **Happened** 2024-08-07, 386 days later: Fakultní nemocnice u sv. Anny v Brně, Robot rehabilitační pro DRO. [ted:474333-2024](https://ted.europa.eu/en/notice/-/detail/474333-2024)
- **Saw** 2025-03-10: Rehabilitační ústav Kladruby, Podpora rozvoje a dostupnosti zdravotní následné péče v Rehabilitačním ústavu Kladruby | Integrovaný regionální operační program | grant act signed 2025-02-06 (CZ.06.04.03/00/22_032/0005504). [source](https://dotaceeu.cz/getmedia/10cbf319-d20c-45d1-a7b3-12dc5b0d1133/2025_03_Seznam-operaci_List-of-Operations_21.xlsx.aspx?ext=.xlsx)  
  **Predicted** If a health project of IROP 2021-2027 (specific objective 4.3) first appears in the monthly list of operations, expect a call for tenders on TED quoting its registration number within 540 days. Window closes 2026-09-01.  
  **Happened** 2026-05-06, 422 days later: Rehabilitační ústav Kladruby, Polohovací nemocniční lůžka – Spinální rehabilitační jednotka. [ted:310501-2026](https://ted.europa.eu/en/notice/-/detail/310501-2026)

Signals with no tender (false alarms): 2023-05-15 Odborný léčebný ústav Jevíčko (CZ.06.04.03/00/22_031/0001991); 2023-09-18 Hospic sv. Alžběty o.p.s. (CZ.06.04.03/00/23_072/0002666); 2024-06-14 Lázně Bělohrad a.s. (CZ.06.04.03/00/22_031/0003623).
Tenders with no signal (misses): [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:824728-2026](https://ted.europa.eu/en/notice/-/detail/824728-2026) 2026-11-27; [ted:825037-2026](https://ted.europa.eu/en/notice/-/detail/825037-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

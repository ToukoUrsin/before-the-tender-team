# PARTIAL: Czech Republic: a REACT-EU hospital project whose public name or summary names a device type -> the hospital's own tender naming that device

**Idea.** Some REACT-EU project names and summaries say what will be bought (a CT, a PET/CT, laboratory equipment, operating rooms). The hospital then tenders for exactly that, whether or not the notice quotes the project number.
**Rule.** If a hospital's REACT-EU project names a device type in its public name or summary, expect the hospital's own call for tenders on TED (CPV 33 or 38) naming that device type within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** IROP per-call project lists (irop.gov.cz) and the monthly list of operations 2014-2020 (dotaceeu.cz)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.29 (95% interval 1.08 to 1.54) over a baseline of 62%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 104 in the file, 104 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 81%: 84 of 104 (95% interval 72% to 87%) |
| Baseline 1: same organisations, random days away from the signal's own window | 62% (organisation level; after the signal: 81%; n=104) |
| Baseline 2: matched organisations without the signal | 36% (43 control organisations) |
| Same organisations, same length of time just before the signal | 46% |
| Lift over random days | 1.29 (95% interval 1.08 to 1.54) |
| Lift over matched organisations | 2.25 (95% interval 1.71 to 2.96) |
| Lead time (signal to tender) | median 113.5 days; middle half 46.8 to 212.8; 86% at least 30 days ahead (n=84) |
| Real tenders in scope | 13189; caught 301 (2.3%); missed 12888 |
| Of those in Viran's dataset | 41 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 104 | 55% (57) | 1.2% (164 of 13189) | 1.08 |
| balanced | 365 | 104 | 81% (84) | 2.3% (301 of 13189) | 1.29 |
| wide | 730 | 104 | 90% (94) | 4.0% (521 of 13189) | 1.23 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 104 scoreable signals (need 30)
- PASS **hit rate**: 81%, 95% interval 72% to 87% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.29 (95% interval 1.08 to 1.54) over a baseline of 62%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.25 (95% interval 1.71 to 2.96) over a baseline of 36%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 113.5 days (need 30)
- PASS **holds after the cut date**: cut 2021-09-15: before 80% (33 of 41), after 81% (51 of 63)

## Leakage
- Signals with any linked tender: 95. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (2.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2021-09-15: before 80% (33 of 41), after 81% (51 of 63). Holds.

## Organisations
- 58 organisations in the signals, 58 found as buyers in the corpus (10 exact name, 0 by name inside name, 0 by key words, 48 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-08-02: Nemocnice Na Homolce, REACT-EU project CZ.06.6.127/0.0/0.0/21_122/0016670 (IROP call 99) names PET scanner (PET/CT, PET/MR) in its project name: Pořízení hybridního PET/MR skeneru. [source](https://irop.gov.cz/getmedia/4a982143-d353-411f-8c07-e567df0a4e90/99-vyzva_REACT-EU_30-07-2021_reg-zadosti.pdf.aspx)  
  **Predicted** If a hospital's REACT-EU project names a device type in its public name or summary, expect the hospital's own call for tenders on TED (CPV 33 or 38) naming that device type within 365 days. Window closes 2022-08-02.  
  **Happened** 2022-05-16, 287 days later: Nemocnice Na Homolce, Pořízení hybridního PET/MR skeneru. [ted:258724-2022](https://ted.europa.eu/en/notice/-/detail/258724-2022)
- **Saw** 2021-09-01: Stodská nemocnice, a.s., REACT-EU project CZ.06.6.127/0.0/0.0/21_121/0016255 (IROP call 98) names laboratory equipment in its operation summary: Stodská nemocnice - rozvoj a posílení odolnosti a připravenosti zdravotnického zařízení. [source](https://www.dotaceeu.cz/getmedia/47884143-6367-4ab3-ae32-d4a45b9d5ad5/2021_09_Seznam-operaci-_-List-of-operations.xlsx.aspx?ext=.xlsx)  
  **Predicted** If a hospital's REACT-EU project names a device type in its public name or summary, expect the hospital's own call for tenders on TED (CPV 33 or 38) naming that device type within 365 days. Window closes 2022-09-01.  
  **Happened** 2022-03-30, 210 days later: Klatovská nemocnice, a.s., ZDRAVOTNICKÉ PŘÍSTROJE PRO KLATOVSKOU NEMOCNICI, A.S. - LABORATORNÍ TECHNIKA. [ted:165194-2022](https://ted.europa.eu/en/notice/-/detail/165194-2022)
- **Saw** 2021-09-01: Fakultní nemocnice Olomouc, REACT-EU project CZ.06.6.127/0.0/0.0/21_121/0016332 (IROP call 98) names operating-room equipment in its operation summary: Modernizace pracovišť operačních a akutních oborů. [source](https://www.dotaceeu.cz/getmedia/47884143-6367-4ab3-ae32-d4a45b9d5ad5/2021_09_Seznam-operaci-_-List-of-operations.xlsx.aspx?ext=.xlsx)  
  **Predicted** If a hospital's REACT-EU project names a device type in its public name or summary, expect the hospital's own call for tenders on TED (CPV 33 or 38) naming that device type within 365 days. Window closes 2022-09-01.  
  **Happened** 2021-09-29, 28 days later: Fakultní nemocnice Olomouc, Systém ohřevu pacienta. [ted:490824-2021](https://ted.europa.eu/en/notice/-/detail/490824-2021)
- **Saw** 2021-10-07: Fakultní nemocnice Brno, REACT-EU project CZ.06.6.127/0.0/0.0/21_122/0016656 (IROP call 99) names CT scanner in its operation summary: Přístrojové vybavení onkologie v rámci KOC Brno. [source](https://www.dotaceeu.cz/getmedia/11f4e647-003b-4e6d-ab73-0e8ede615b01/2021_10_01_Seznam-operaci_List-of-operations_1.xlsx.aspx?ext=.xlsx)  
  **Predicted** If a hospital's REACT-EU project names a device type in its public name or summary, expect the hospital's own call for tenders on TED (CPV 33 or 38) naming that device type within 365 days. Window closes 2022-10-07.  
  **Happened** 2021-11-19, 43 days later: Fakultní nemocnice Hradec Králové, FN Hradec Králové - Multidetektorový počítačový tomograf  včetně zajištění jeho pozáručního servisu. [ted:589328-2021](https://ted.europa.eu/en/notice/-/detail/589328-2021)
- **Saw** 2022-04-01: Uherskohradišťská nemocnice a.s., REACT-EU project CZ.06.6.127/0.0/0.0/21_125/0017497 (IROP call 102) names laboratory equipment in its project name: Zvýšení laboratorních kapacit pro PCR testování v Uherskohradišťské nemocnici a.s.. [source](https://www.dotaceeu.cz/getmedia/2aef779a-fa34-47ef-9a30-7eb19a1c5a2a/2022_04_Seznam-operaci_List-of-operations.xlsx.aspx?ext=.xlsx)  
  **Predicted** If a hospital's REACT-EU project names a device type in its public name or summary, expect the hospital's own call for tenders on TED (CPV 33 or 38) naming that device type within 365 days. Window closes 2023-04-01.  
  **Happened** 2022-07-20, 110 days later: Uherskohradišťská nemocnice a.s., Reagencie pro PCR diagnostiku SARS CoV-2. [ted:393861-2022](https://ted.europa.eu/en/notice/-/detail/393861-2022)

Signals with no tender (false alarms): 2021-09-01 Fakultní Thomayerova nemocnice; 2021-07-30 Nemocnice Pardubického kraje, a.s.; 2022-03-01 Nemocnice Tábor, a.s..
Tenders with no signal (misses): [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:824728-2026](https://ted.europa.eu/en/notice/-/detail/824728-2026) 2026-11-27; [ted:825045-2026](https://ted.europa.eu/en/notice/-/detail/825045-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

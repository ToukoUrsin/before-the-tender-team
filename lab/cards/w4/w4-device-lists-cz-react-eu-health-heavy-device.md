# PARTIAL: Czech Republic: a REACT-EU hospital project whose public name or summary names a large device (CT, MRI, PET, linear accelerator, angiography, X-ray, SPECT, surgical robot) -> the hospital's own tender naming that device

**Idea.** Some REACT-EU project names and summaries say what will be bought (a CT, a PET/CT, laboratory equipment, operating rooms). The hospital then tenders for exactly that, whether or not the notice quotes the project number.
**Rule.** If a hospital's REACT-EU project names a large device (CT, MRI, PET, linear accelerator, angiography, X-ray, SPECT, surgical robot) in its public name or summary, expect the hospital's own call for tenders on TED (CPV 33 or 38) naming that device type within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** IROP per-call project lists (irop.gov.cz) and the monthly list of operations 2014-2020 (dotaceeu.cz)

**Verdict: PARTIAL.** fails: enough signals (20 scoreable signals (need 30)); fails: beats the same organisations on random days (lift 1.75 (95% interval 1.07 to 2.85) over a baseline of 47%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2021-09-15: before 82% (9 of 11), after 89% (8 of 9); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 20 in the file, 20 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 85%: 17 of 20 (95% interval 64% to 95%) |
| Baseline 1: same organisations, random days away from the signal's own window | 47% (organisation level; after the signal: 85%; n=20) |
| Baseline 2: matched organisations without the signal | 25% (31 control organisations) |
| Same organisations, same length of time just before the signal | 33% |
| Lift over random days | 1.75 (95% interval 1.07 to 2.85) |
| Lift over matched organisations | 3.18 (95% interval 1.51 to 6.69) |
| Lead time (signal to tender) | median 203.0 days; middle half 97.0 to 287.0; 94% at least 30 days ahead (n=17) |
| Real tenders in scope | 8873; caught 33 (0.4%); missed 8840 |
| Of those in Viran's dataset | 21 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 20 | 40% (8) | 0.2% (15 of 8873) | 1.25 |
| balanced | 365 | 20 | 85% (17) | 0.4% (33 of 8873) | 1.75 |
| wide | 730 | 20 | 95% (19) | 0.5% (44 of 8873) | 1.56 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 20 scoreable signals (need 30)
- PASS **hit rate**: 85%, 95% interval 64% to 95% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.75 (95% interval 1.07 to 2.85) over a baseline of 47%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.18 (95% interval 1.51 to 6.69) over a baseline of 25%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 203.0 days (need 30)
- FAIL **holds after the cut date**: cut 2021-09-15: before 82% (9 of 11), after 89% (8 of 9); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 19. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2021-09-15: before 82% (9 of 11), after 89% (8 of 9); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 13 organisations in the signals, 13 found as buyers in the corpus (3 exact name, 0 by name inside name, 0 by key words, 10 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-05-13: Nemocnice Vyškov, příspěvková organizace, REACT-EU project CZ.06.6.127/0.0/0.0/21_121/0016266 (IROP call 98) names MRI scanner in its project name: Nemocnice Vyškov - Magnetická rezonance a stavební úpravy křídla D3. [source](https://irop.gov.cz/getmedia/e9d87adb-b19d-44b6-a169-4bbeb09d9f69/11-5-2021-REACT_98vyzva_podane_s-casy.xlsx.aspx?ext=.xlsx)  
  **Predicted** If a hospital's REACT-EU project names a large device (CT, MRI, PET, linear accelerator, angiography, X-ray, SPECT, surgical robot) in its public name or summary, expect the hospital's own call for tenders on TED (CPV 33 or 38) naming that device type within 365 days. Window closes 2022-05-13.  
  **Happened** 2022-02-25, 288 days later: Nemocnice Vyškov, příspěvková organizace, MAGNETICKÁ REZONANCE. [ted:100988-2022](https://ted.europa.eu/en/notice/-/detail/100988-2022)
- **Saw** 2021-08-02: Nemocnice Na Homolce, REACT-EU project CZ.06.6.127/0.0/0.0/21_122/0016670 (IROP call 99) names MRI scanner in its project name: Pořízení hybridního PET/MR skeneru. [source](https://irop.gov.cz/getmedia/4a982143-d353-411f-8c07-e567df0a4e90/99-vyzva_REACT-EU_30-07-2021_reg-zadosti.pdf.aspx)  
  **Predicted** If a hospital's REACT-EU project names a large device (CT, MRI, PET, linear accelerator, angiography, X-ray, SPECT, surgical robot) in its public name or summary, expect the hospital's own call for tenders on TED (CPV 33 or 38) naming that device type within 365 days. Window closes 2022-08-02.  
  **Happened** 2022-05-16, 287 days later: Nemocnice Na Homolce, Pořízení hybridního PET/MR skeneru. [ted:258724-2022](https://ted.europa.eu/en/notice/-/detail/258724-2022)
- **Saw** 2021-09-01: Klatovská nemocnice, a.s., REACT-EU project CZ.06.6.127/0.0/0.0/21_121/0016251 (IROP call 98) names X-ray system in its operation summary: Klatovská nemocnice - rozvoj a posílení odolnosti a připravenosti zdravotnického zařízení. [source](https://www.dotaceeu.cz/getmedia/47884143-6367-4ab3-ae32-d4a45b9d5ad5/2021_09_Seznam-operaci-_-List-of-operations.xlsx.aspx?ext=.xlsx)  
  **Predicted** If a hospital's REACT-EU project names a large device (CT, MRI, PET, linear accelerator, angiography, X-ray, SPECT, surgical robot) in its public name or summary, expect the hospital's own call for tenders on TED (CPV 33 or 38) naming that device type within 365 days. Window closes 2022-09-01.  
  **Happened** 2022-03-23, 203 days later: Klatovská nemocnice, a.s., Zdravotnické přístroje pro Klatovskou nemocnici, a.s. - Zobrazovací technika. [ted:151264-2022](https://ted.europa.eu/en/notice/-/detail/151264-2022)
- **Saw** 2021-10-07: Fakultní nemocnice Olomouc, REACT-EU project CZ.06.6.127/0.0/0.0/21_122/0016653 (IROP call 99) names PET scanner (PET/CT, PET/MR) in its operation summary: Rekonstrukce a modernizace Kliniky nukleární medicíny FN Olomouc. [source](https://www.dotaceeu.cz/getmedia/11f4e647-003b-4e6d-ab73-0e8ede615b01/2021_10_01_Seznam-operaci_List-of-operations_1.xlsx.aspx?ext=.xlsx)  
  **Predicted** If a hospital's REACT-EU project names a large device (CT, MRI, PET, linear accelerator, angiography, X-ray, SPECT, surgical robot) in its public name or summary, expect the hospital's own call for tenders on TED (CPV 33 or 38) naming that device type within 365 days. Window closes 2022-10-07.  
  **Happened** 2022-01-12, 97 days later: Fakultní nemocnice Olomouc, Izolátor pro přípravu radiofarmak PET. [ted:15045-2022](https://ted.europa.eu/en/notice/-/detail/15045-2022)
- **Saw** 2021-10-07: Nemocnice Na Homolce, REACT-EU project CZ.06.6.127/0.0/0.0/21_122/0016669 (IROP call 99) names angiography system in its operation summary: Obnova přístrojové techniky Komplexního Kardiovaskulárního centra Nemocnice Na Homolce. [source](https://www.dotaceeu.cz/getmedia/11f4e647-003b-4e6d-ab73-0e8ede615b01/2021_10_01_Seznam-operaci_List-of-operations_1.xlsx.aspx?ext=.xlsx)  
  **Predicted** If a hospital's REACT-EU project names a large device (CT, MRI, PET, linear accelerator, angiography, X-ray, SPECT, surgical robot) in its public name or summary, expect the hospital's own call for tenders on TED (CPV 33 or 38) naming that device type within 365 days. Window closes 2022-10-07.  
  **Happened** 2021-11-16, 40 days later: Nemocnice Na Homolce, Intervenční kardiologie II. [ted:584600-2021](https://ted.europa.eu/en/notice/-/detail/584600-2021)

Signals with no tender (false alarms): 2021-05-13 Fakultní Thomayerova nemocnice; 2021-08-02 Krajská nemocnice Liberec, a.s.; 2021-10-07 Fakultní nemocnice v Motole.
Tenders with no signal (misses): [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:825045-2026](https://ted.europa.eu/en/notice/-/detail/825045-2026) 2026-11-27; [ted:825074-2026](https://ted.europa.eu/en/notice/-/detail/825074-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

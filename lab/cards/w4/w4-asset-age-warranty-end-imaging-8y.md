# DEAD: Warranty and service end after the buyer's own award: a CT, MRI or radiotherapy unit, 8 years on -> maintenance tender

**Idea.** A new scanner comes with a warranty or a first service period. When it ends, the hospital must buy maintenance. The award notice dates the start of that clock.
**Rule.** If a buyer's TED award notice shows it bought a CT, MRI or radiotherapy unit, expect its call for repair and maintenance of medical equipment that names that kind of device within one year either side of the 8th anniversary of the award.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED contract award notices (Commission TED CSV open data 2006-2023, TED 2023-2026)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.06, interval 0.79 to 1.40, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 1003 in the file, 878 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 11%: 100 of 878 (95% interval 9.4% to 14%) |
| Baseline 1: same organisations, random days away from the signal's own window | 11% (organisation level; after the signal: 11%; n=756) |
| Baseline 2: matched organisations without the signal | 8.1% (771 control organisations) |
| Same organisations, same length of time just before the signal | 11% |
| Lift over random days | 1.06 (95% interval 0.79 to 1.40) |
| Lift over matched organisations | 1.40 (95% interval 1.05 to 1.87) |
| Lead time (signal to tender) | median 214.0 days; middle half 95.8 to 422.5; 91% at least 30 days ahead (n=100) |
| Real tenders in scope | 3701; caught 196 (5.3%); missed 3505 |
| Of those in Viran's dataset | 45 in scope, 6 caught |

## What to tune: how far after the anniversary we still wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 878 | 10% (88) | 4.1% (152 of 3701) | 1.05 |
| balanced | 365 | 878 | 11% (100) | 5.3% (196 of 3701) | 1.06 |
| wide | 730 | 657 | 14% (94) | 7.2% (265 of 3701) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 878 scoreable signals (need 30)
- FAIL **hit rate**: 11%, 95% interval 9.4% to 14% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.06 (95% interval 0.79 to 1.40) over a baseline of 11%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.40 (95% interval 1.05 to 1.87) over a baseline of 8.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 214.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-09-10: before 11% (69 of 615), after 12% (31 of 263)

## Leakage
- Signals with any linked tender: 139. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1003.

## Out of time
- cut 2023-09-10: before 11% (69 of 615), after 12% (31 of 263). Does not hold.

## Organisations
- 794 organisations in the signals, 693 found as buyers in the corpus (558 exact name, 88 by name inside name, 47 by key words, 0 by national id); 101 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-02-14: Krajská nemocnice Liberec; a.s., a CT, MRI or radiotherapy unit (award notice of 2014-02-14, CPV 33115100). [source](https://ted.europa.eu/en/notice/-/detail/57295-2014)  
  **Predicted** If a buyer's TED award notice shows it bought a CT, MRI or radiotherapy unit, expect its call for repair and maintenance of medical equipment that names that kind of device within one year either side of the 8th anniversary of the award. Window closes 2023-02-14.  
  **Happened** 2022-04-12, 422 days later: Krajská nemocnice Liberec, a.s., Pozáruční servis pro zdravotnický prostředek - výpočetní tomograf Somatom Definition Flash. [ted:192526-2022](https://ted.europa.eu/en/notice/-/detail/192526-2022)
- **Saw** 2021-03-25: Śląskie Centrum Chorób Serca w Zabrzu, Tomograf komputerowy umożliwiający pełen zakres badań układu krążenia ze strzykawką automatyczną dwutłokową (award notice of 2014-03-25, CPV 33115000). [source](https://ted.europa.eu/en/notice/-/detail/103078-2014)  
  **Predicted** If a buyer's TED award notice shows it bought a CT, MRI or radiotherapy unit, expect its call for repair and maintenance of medical equipment that names that kind of device within one year either side of the 8th anniversary of the award. Window closes 2023-03-25.  
  **Happened** 2021-05-05, 41 days later: Śląskie Centrum Chorób Serca w Zabrzu, Usługa serwisowania tomografu komputerowego. [ted:225358-2021](https://ted.europa.eu/en/notice/-/detail/225358-2021)
- **Saw** 2021-12-11: Szpital Uniwersytecki nr 2 im. dr Jana Biziela w Bydgoszczy, a CT, MRI or radiotherapy unit (award notice of 2014-12-11, CPV 33113000). [source](https://ted.europa.eu/en/notice/-/detail/426093-2014)  
  **Predicted** If a buyer's TED award notice shows it bought a CT, MRI or radiotherapy unit, expect its call for repair and maintenance of medical equipment that names that kind of device within one year either side of the 8th anniversary of the award. Window closes 2023-12-11.  
  **Happened** 2022-07-11, 212 days later: Szpital Uniwersytecki nr 2 im. dr Jana Biziela w Bydgoszczy, Usługa serwisu pogwarancyjnego rezonansu magnetycznego 1,5T produkcji Philips system Ingenia wraz z urządzeniami pomocniczymi. [ted:373737-2022](https://ted.europa.eu/en/notice/-/detail/373737-2022)
- **Saw** 2022-07-15: Centrum Onkologii – Instytut im. M. Skłodowskiej-Curie, Dostawa Symulatora CT przystosowanego do przeprowadzania badań i planowania leczenia w radioterapii (award notice of 2015-07-15, CPV 33115000). [source](https://ted.europa.eu/en/notice/-/detail/252342-2015)  
  **Predicted** If a buyer's TED award notice shows it bought a CT, MRI or radiotherapy unit, expect its call for repair and maintenance of medical equipment that names that kind of device within one year either side of the 8th anniversary of the award. Window closes 2024-07-14.  
  **Happened** 2022-10-18, 95 days later: Narodowy Instytut Onkologii im. Marii Skłodowskiej-Curie-Państwowy Instytut Badawczy, Świadczenie pogwarancyjnej opieki serwisowej, napraw i konserwacji skanera PET/CT. PN-257/22/KT. [ted:572052-2022](https://ted.europa.eu/en/notice/-/detail/572052-2022)
- **Saw** 2023-09-16: Spitalul de Urgenta al Mai „Prof. Dr. Dimitrie Gerota” Bucuresti, a CT, MRI or radiotherapy unit (award notice of 2016-09-15, CPV 33113110). [source](https://ted.europa.eu/en/notice/-/detail/325486-2016)  
  **Predicted** If a buyer's TED award notice shows it bought a CT, MRI or radiotherapy unit, expect its call for repair and maintenance of medical equipment that names that kind of device within one year either side of the 8th anniversary of the award. Window closes 2025-09-15.  
  **Happened** 2025-05-13, 605 days later: SPITALUL DE URGENTA AL MAI "PROF. DR. DIMITRIE GEROTA"BUCURESTI, Servicii de intretinere si reparatii aparatura medicala cu furnizare piese de schimb si consumabile. [ted:302277-2025](https://ted.europa.eu/en/notice/-/detail/302277-2025)

Signals with no tender (false alarms): 2021-01-07 Ίδρυμα Ιατροβιολογικών Ερευνών της Ακαδημίας Αθηνών (Ι.ΙΒ.Ε.Α.Α.); 2022-03-25 Istituto Zooprofilattico Sperimentale della Sicilia «A. Mirri»; 2023-07-17 Spitalul Clinic de Pneumoftiziologie Leon Daniello.
Tenders with no signal (misses): [ted:825074-2026](https://ted.europa.eu/en/notice/-/detail/825074-2026) 2026-11-27; [ted:825196-2026](https://ted.europa.eu/en/notice/-/detail/825196-2026) 2026-11-27; [ted:825403-2026](https://ted.europa.eu/en/notice/-/detail/825403-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

# DEAD: Asset age from the buyer's own past award: spectrometers, analysers and microscopes, 5 years on

**Idea.** The buyer's own award notice is the birth certificate of the asset: 5 years later it is due for replacement.
**Rule.** If a buyer's TED award notice shows it bought spectrometers, analysers and microscopes, expect its call for the same class (same first five CPV digits) within one year either side of the 5th anniversary of that award.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED contract award notices 2006-2023 (Commission TED CSV open data) 

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.98, interval 0.91 to 1.05, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 3296 in the file, 3164 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 34%: 1064 of 3164 (95% interval 32% to 35%) |
| Baseline 1: same organisations, random days away from the signal's own window | 35% (organisation level; after the signal: 34%; n=2966) |
| Baseline 2: matched organisations without the signal | 21% (977 control organisations) |
| Same organisations, same length of time just before the signal | 35% |
| Lift over random days | 0.98 (95% interval 0.91 to 1.05) |
| Lift over matched organisations | 1.61 (95% interval 1.48 to 1.75) |
| Lead time (signal to tender) | median 249.0 days; middle half 80.0 to 422.8; 87% at least 30 days ahead (n=1064) |
| Real tenders in scope | 9331; caught 3196 (34%); missed 6135 |
| Of those in Viran's dataset | 139 in scope, 23 caught |

## What to tune: how far after the anniversary we still wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 3164 | 29% (910) | 26% (2469 of 9331) | 0.97 |
| balanced | 365 | 3164 | 34% (1064) | 34% (3196 of 9331) | 0.98 |
| wide | 730 | 2297 | 42% (956) | 45% (4235 of 9331) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3164 scoreable signals (need 30)
- PASS **hit rate**: 34%, 95% interval 32% to 35% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.98 (95% interval 0.91 to 1.05) over a baseline of 35%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 1.61 (95% interval 1.48 to 1.75) over a baseline of 21%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 249.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-07-02: before 33% (767 of 2297), after 34% (297 of 867)

## Leakage
- Signals with any linked tender: 1381. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 35 (3.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 3296.

## Out of time
- cut 2023-07-02: before 33% (767 of 2297), after 34% (297 of 867). Does not hold.

## Organisations
- 1926 organisations in the signals, 1816 found as buyers in the corpus (1546 exact name, 219 by name inside name, 51 by key words, 0 by national id); 110 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-07-01: Technische Universität Dortmund, HPLC-Ionenmobilitäts-CryoESI-qTOF-Massenspektrometer (award notice of 2017-07-01, CPV 38433000). [source](https://ted.europa.eu/en/notice/-/detail/335917-2017)  
  **Predicted** If a buyer's TED award notice shows it bought spectrometers, analysers and microscopes, expect its call for the same class (same first five CPV digits) within one year either side of the 5th anniversary of that award. Window closes 2023-07-01.  
  **Happened** 2023-03-01, 608 days later: Technische Universität Dortmund, Nichtlineares Spektrometer. [ted:125054-2023](https://ted.europa.eu/en/notice/-/detail/125054-2023)
- **Saw** 2023-07-02: Universität Bremen, Modul Photoelektronenspektroskopie, V0756/2019, Uni Bremen (award notice of 2019-07-01, CPV 38433000). [source](https://ted.europa.eu/en/notice/-/detail/566357-2019)  
  **Predicted** If a buyer's TED award notice shows it bought spectrometers, analysers and microscopes, expect its call for the same class (same first five CPV digits) within one year either side of the 5th anniversary of that award. Window closes 2025-07-01.  
  **Happened** 2024-03-07, 249 days later: Universität Bremen - Zentraler Einkauf, Triple Quad ICP-Massenspektrometer. [ted:139752-2024](https://ted.europa.eu/en/notice/-/detail/139752-2024)
- **Saw** 2023-07-02: Akademia Górniczo-Hutnicza im. Stanisława Staszica w Krakowie, Dostawa zainstalowanie i uruchomienie urządzenia do analiz procesów sorpcyjnych par / gazów w warunkach wysokiej próżni dla laboratorium w cz. badawczo-komercyj (award notice of 2019-07-01, CPV 38434000). [source](https://ted.europa.eu/en/notice/-/detail/356911-2019)  
  **Predicted** If a buyer's TED award notice shows it bought spectrometers, analysers and microscopes, expect its call for the same class (same first five CPV digits) within one year either side of the 5th anniversary of that award. Window closes 2025-07-01.  
  **Happened** 2023-09-20, 80 days later: Akademia Górniczo - Hutnicza im. Stanisława Staszica w Krakowie, dostawa przenośnego systemu do pomiaru fotosyntezy dla WFiIS - KC-zp.272-542/23. [ted:567837-2023](https://ted.europa.eu/en/notice/-/detail/567837-2023)
- **Saw** 2024-07-01: Université de Haute-Alsace, Système de chromatographie complet de type UPLC/HPLC (award notice of 2020-07-01, CPV 38432200). [source](https://ted.europa.eu/en/notice/-/detail/259135-2020)  
  **Predicted** If a buyer's TED award notice shows it bought spectrometers, analysers and microscopes, expect its call for the same class (same first five CPV digits) within one year either side of the 5th anniversary of that award. Window closes 2026-07-01.  
  **Happened** 2025-08-27, 422 days later: Université de Haute-Alsace (UHA), Acquisition d'un ensemble chromatographe en phase gazeuse - spectrométrie de masse. [ted:558859-2025](https://ted.europa.eu/en/notice/-/detail/558859-2025)
- **Saw** 2024-07-01: Universität des Saarlandes, Auftragsvergabe Bruker France SAS (award notice of 2020-07-01, CPV 38510000). [source](https://ted.europa.eu/en/notice/-/detail/596677-2020)  
  **Predicted** If a buyer's TED award notice shows it bought spectrometers, analysers and microscopes, expect its call for the same class (same first five CPV digits) within one year either side of the 5th anniversary of that award. Window closes 2026-07-01.  
  **Happened** 2024-07-23, 22 days later: Universität des Saarlandes - Dezernat Zentrale Beschaffung und Dienste, Mikroskopie Großgeräte. [ted:441472-2024](https://ted.europa.eu/en/notice/-/detail/441472-2024)

Signals with no tender (false alarms): 2021-07-01 Universität Bielefeld; 2022-07-01 Technische Universität Chemnitz; 2023-07-02 Sveučilište u Zagrebu; Medicinski fakultet.
Tenders with no signal (misses): [ted:824620-2026](https://ted.europa.eu/en/notice/-/detail/824620-2026) 2026-11-27; [ted:824834-2026](https://ted.europa.eu/en/notice/-/detail/824834-2026) 2026-11-27; [ted:825921-2026](https://ted.europa.eu/en/notice/-/detail/825921-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

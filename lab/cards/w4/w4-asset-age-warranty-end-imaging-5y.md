# DEAD: Warranty and service end after the buyer's own award: a CT, MRI or radiotherapy unit, 5 years on -> maintenance tender

**Idea.** A new scanner comes with a warranty or a first service period. When it ends, the hospital must buy maintenance. The award notice dates the start of that clock.
**Rule.** If a buyer's TED award notice shows it bought a CT, MRI or radiotherapy unit, expect its call for repair and maintenance of medical equipment that names that kind of device within one year either side of the 5th anniversary of the award.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED contract award notices (Commission TED CSV open data 2006-2023, TED 2023-2026)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.89, interval 0.68 to 1.16, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 966 in the file, 921 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 11%: 97 of 921 (95% interval 8.7% to 13%) |
| Baseline 1: same organisations, random days away from the signal's own window | 12% (organisation level; after the signal: 10%; n=867) |
| Baseline 2: matched organisations without the signal | 6.9% (785 control organisations) |
| Same organisations, same length of time just before the signal | 12% |
| Lift over random days | 0.89 (95% interval 0.68 to 1.16) |
| Lift over matched organisations | 1.52 (95% interval 1.12 to 2.06) |
| Lead time (signal to tender) | median 228.0 days; middle half 110.0 to 437.0; 88% at least 30 days ahead (n=97) |
| Real tenders in scope | 3837; caught 225 (5.9%); missed 3612 |
| Of those in Viran's dataset | 31 in scope, 1 caught |

## What to tune: how far after the anniversary we still wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 921 | 9.3% (86) | 4.3% (165 of 3837) | 0.98 |
| balanced | 365 | 921 | 11% (97) | 5.9% (225 of 3837) | 0.89 |
| wide | 730 | 673 | 13% (86) | 8.0% (308 of 3837) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 921 scoreable signals (need 30)
- FAIL **hit rate**: 11%, 95% interval 8.7% to 13% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.89 (95% interval 0.68 to 1.16) over a baseline of 12%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.52 (95% interval 1.12 to 2.06) over a baseline of 6.9%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 228.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-07-02: before 11% (73 of 673), after 9.7% (24 of 248)

## Leakage
- Signals with any linked tender: 122. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 5 (5.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 966.

## Out of time
- cut 2023-07-02: before 11% (73 of 673), after 9.7% (24 of 248). Does not hold.

## Organisations
- 787 organisations in the signals, 746 found as buyers in the corpus (669 exact name, 54 by name inside name, 23 by key words, 0 by national id); 41 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-07-01: Uniwersytecki Dziecięcy Szpital Kliniczny im. L. Zamenhofa w Białymstoku, Dostawa tomografu komputerowego 64-rzędowego w zestawie z 2 stacjami lekarskimi wraz z instalacją (award notice of 2017-07-01, CPV 33115000). [source](https://ted.europa.eu/en/notice/-/detail/283029-2017)  
  **Predicted** If a buyer's TED award notice shows it bought a CT, MRI or radiotherapy unit, expect its call for repair and maintenance of medical equipment that names that kind of device within one year either side of the 5th anniversary of the award. Window closes 2023-07-01.  
  **Happened** 2021-10-19, 110 days later: Uniwersytecki Dziecięcy Szpital Kliniczny im. L. Zamenhofa w Białymstoku, Serwis aparatu TK SOMATOM DEFINITION AS SN 96703 oraz przeglądy aparatów RTG. [ted:530645-2021](https://ted.europa.eu/en/notice/-/detail/530645-2021)
- **Saw** 2021-07-01: Samodzielny Publiczny Szpital Kliniczny nr 1 PUM, Dostawa tomografu komputerowego wraz z adaptacją pomieszczeń do SPSK nr 1 PUM w Policach (award notice of 2017-07-01, CPV 33115000). [source](https://ted.europa.eu/en/notice/-/detail/462601-2017)  
  **Predicted** If a buyer's TED award notice shows it bought a CT, MRI or radiotherapy unit, expect its call for repair and maintenance of medical equipment that names that kind of device within one year either side of the 5th anniversary of the award. Window closes 2023-07-01.  
  **Happened** 2023-01-27, 575 days later: SAMODZIELNY PUBLICZNY SZPITAL KLINICZNY NR 1 PUM, usługa stałej obsługi serwisowej oraz bieżących napraw urządzeń medycznych ZP-261-105/2022. [ted:54772-2023](https://ted.europa.eu/en/notice/-/detail/54772-2023)
- **Saw** 2023-07-02: Semmelweis Egyetem, Adásvételi szerződés 1 db nagy felbontású micro-CT (award notice of 2019-07-01, CPV 33115100). [source](https://ted.europa.eu/en/notice/-/detail/459258-2019)  
  **Predicted** If a buyer's TED award notice shows it bought a CT, MRI or radiotherapy unit, expect its call for repair and maintenance of medical equipment that names that kind of device within one year either side of the 5th anniversary of the award. Window closes 2025-07-01.  
  **Happened** 2023-07-25, 23 days later: Semmelweis Egyetem, Naetom Alpha CT berendezés karbantartása. [ted:450757-2023](https://ted.europa.eu/en/notice/-/detail/450757-2023)
- **Saw** 2024-07-01: Centrum Onkologii Ziemi Lubelskiej im. św. Jana z Dukli, Dostawa niezależnego systemu radiograficznego do realizacji procedur radio-chirurgii i radioterapii stereotaktycznej oraz procedur IGRT w radioterapii konwencjo (award notice of 2020-07-01, CPV 33151000). [source](https://ted.europa.eu/en/notice/-/detail/303496-2020)  
  **Predicted** If a buyer's TED award notice shows it bought a CT, MRI or radiotherapy unit, expect its call for repair and maintenance of medical equipment that names that kind of device within one year either side of the 5th anniversary of the award. Window closes 2026-07-01.  
  **Happened** 2025-02-14, 228 days later: Centrum Onkologii Ziemi Lubelskiej im. św. Jana z Dukli, „Usługa przeprowadzenia przeglądów okresowych, konserwacji, kontroli bezpieczeństwa elektrycznego oraz napraw w ramach pogwarancyjnej obsługi technicznej aparatury medycznej pracującej w COZL”.. [ted:100596-2025](https://ted.europa.eu/en/notice/-/detail/100596-2025)
- **Saw** 2024-07-01: Fundació Institut Català d'Investigació Química, Suministro e instalación de la consola y el robot automuestreador de un espectrómetro de RMN (award notice of 2020-07-01, CPV 33113100). [source](https://ted.europa.eu/en/notice/-/detail/294935-2020)  
  **Predicted** If a buyer's TED award notice shows it bought a CT, MRI or radiotherapy unit, expect its call for repair and maintenance of medical equipment that names that kind of device within one year either side of the 5th anniversary of the award. Window closes 2026-07-01.  
  **Happened** 2025-09-11, 437 days later: Fundació Institut Català d'Investigació Química, SERVICIO DE MANTENIMIENTO DE EQUIPOS DE LABORATORIO DEL INSTITUT CATALÀ D’INVESTIGACIÓ QUÍMICA. [ted:595402-2025](https://ted.europa.eu/en/notice/-/detail/595402-2025)

Signals with no tender (false alarms): 2021-07-01 CHU Saint-Étienne; 2022-07-01 Universitätsklinikum Essen, AöR; 2023-07-02 Samodzielny Publiczny Zespół Opieki Zdrowotnej nr 1 w Rzeszowie.
Tenders with no signal (misses): [ted:825074-2026](https://ted.europa.eu/en/notice/-/detail/825074-2026) 2026-11-27; [ted:825459-2026](https://ted.europa.eu/en/notice/-/detail/825459-2026) 2026-11-27; [ted:825656-2026](https://ted.europa.eu/en/notice/-/detail/825656-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

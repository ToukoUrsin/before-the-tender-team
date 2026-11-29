# DEAD: Poland: hospital on a Fundusz Medyczny result list -> its own construction tender naming Fundusz Medyczny

**Idea.** Medical Fund projects are mostly building works (emergency departments, oncology and psychiatric blocks, helipads); the same list predicts the works tender.
**Rule.** If a hospital's project is selected on a Fundusz Medyczny result list, expect its own call for tenders on TED for construction works (CPV 45) whose text names Fundusz Medyczny within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Polish Ministry of Health (gov.pl): result lists of Fundusz Medyczny (Medical Fund) competitions, PDF attachments

**Verdict: DEAD.** almost never followed by a tender: 2.2% of 369, interval tops out at 4.2%

| | |
|---|---|
| Signals | 534 in the file, 369 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 2.2%: 8 of 369 (95% interval 1.1% to 4.2%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0.3% (organisation level; after the signal: 2.2%; n=369) |
| Baseline 2: matched organisations without the signal | 0% (188 control organisations) |
| Same organisations, same length of time just before the signal | 0.3% |
| Lift over random days | 5.40 (95% interval 0.99 to 29.40) |
| Lift over matched organisations | 17.00 (95% interval 0.98 to 293.47) |
| Lead time (signal to tender) | median 203.5 days; middle half 184.2 to 272.0; 100% at least 30 days ahead (n=8) |
| Real tenders in scope | 2013; caught 22 (1.1%); missed 1991 |
| Of those in Viran's dataset | 19 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 474 | 0.4% (2) | 0.4% (7 of 2013) | 1.52 |
| balanced | 365 | 369 | 2.2% (8) | 1.1% (22 of 2013) | 5.40 |
| wide | 540 | 301 | 2.0% (6) | 1.5% (31 of 2013) | 7.28 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 369 scoreable signals (need 30)
- FAIL **hit rate**: 2.2%, 95% interval 1.1% to 4.2% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 5.40 (95% interval 0.99 to 29.40) over a baseline of 0.3%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 17.00 (95% interval 0.98 to 293.47) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 203.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-01-01: before 2.0% (6 of 301), after 2.9% (2 of 68)

## Leakage
- Signals with any linked tender: 10. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-01-01: before 2.0% (6 of 301), after 2.9% (2 of 68). Holds.

## Organisations
- 436 organisations in the signals, 383 found as buyers in the corpus (222 exact name, 156 by name inside name, 5 by key words, 0 by national id); 53 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-09-19: Szp. Powiatowy w Zawierciu, FM-SOR 2023: applicant Szpital Powiatowy w Zawierciu, project 'Modernizacja i doposażenie Szpitalnego Oddziału Ratunkowego polegająca na przebudowie i zakupie sprzętu i aparatury medycznej' selected for funding. [source](https://www.gov.pl/attachment/ad7f2fed-db84-4645-90b9-e1f53430fbc2)  
  **Predicted** If a hospital's project is selected on a Fundusz Medyczny result list, expect its own call for tenders on TED for construction works (CPV 45) whose text names Fundusz Medyczny within 365 days. Window closes 2024-09-18.  
  **Happened** 2024-04-02, 196 days later: Szpital Powiatowy w Zawierciu, Dostawa aparatu RTG wraz z przeprowadzeniem prac remontowo – budowlanych dostosowujących pracownię RTG współpracującą z SOR, zlokalizowaną na poziomie -1 budynku SOR do potrzeb nowego aparatu RTG. [ted:191802-2024](https://ted.europa.eu/en/notice/-/detail/191802-2024)
- **Saw** 2023-10-12: Szp. Powiatowy w Zawierciu, FM-REHAB-ROBOT 2023: applicant Szpital Powiatowy w Zawierciu, project 'Zakup urządzeń robotycznych do rehabilitacji pacjentów w Szpitalu Powiatowym w Zawierciu' selected for funding. [source](https://www.gov.pl/attachment/a91438d1-22cf-4bf6-a589-74b463db7f6e)  
  **Predicted** If a hospital's project is selected on a Fundusz Medyczny result list, expect its own call for tenders on TED for construction works (CPV 45) whose text names Fundusz Medyczny within 365 days. Window closes 2024-10-11.  
  **Happened** 2024-04-02, 173 days later: Szpital Powiatowy w Zawierciu, Dostawa aparatu RTG wraz z przeprowadzeniem prac remontowo – budowlanych dostosowujących pracownię RTG współpracującą z SOR, zlokalizowaną na poziomie -1 budynku SOR do potrzeb nowego aparatu RTG. [ted:191802-2024](https://ted.europa.eu/en/notice/-/detail/191802-2024)
- **Saw** 2023-10-12: Instytut ”Pomnik - Centrum Zdrowia Dziecka” w Warszawie, FM-REHAB-ROBOT 2023: applicant Instytut ”Pomnik - Centrum Zdrowia Dziecka” w Warszawie, project 'Doposażenie Kliniki Rehabilitacji Instytutu „Pomnik- Centrum Zdrowia Dziecka” w stacjonarnego robota kończyn dolnych jako wspieranie rozwoju innowacyjnych rozwi' selected for funding. [source](https://www.gov.pl/attachment/a91438d1-22cf-4bf6-a589-74b463db7f6e)  
  **Predicted** If a hospital's project is selected on a Fundusz Medyczny result list, expect its own call for tenders on TED for construction works (CPV 45) whose text names Fundusz Medyczny within 365 days. Window closes 2024-10-11.  
  **Happened** 2023-11-20, 39 days later: Instytut "Pomnik-Centrum Zdrowia Dziecka", ZP/CZD/171/23 Modernizacja oraz  doposażenie infrastruktury strategicznej w Instytucie „Pomnik-Centrum Zdrowia Dziecka” – wykończenie i wyposażenie inwestycji Centrum Psychiatrii i Onkologii dla dzieci i młodzieży w Instytucie „Pomnik-Centrum Zdrowia Dziecka” realizowanych w ramach Funduszu Medycznego.. [ted:703950-2023](https://ted.europa.eu/en/notice/-/detail/703950-2023)
- **Saw** 2025-07-01: SAMODZIELNY PUBLICZNY SZPITAL DLA NERWOWO I PSYCHICZNIE CHORYCH W MIĘDZYRZECZU, FM-SIS-PSYCH 2025: applicant SAMODZIELNY PUBLICZNY SZPITAL DLA NERWOWO I PSYCHICZNIE CHORYCH W MIĘDZYRZECZU, project '(title not printed on this list)' selected for funding. [source](https://www.gov.pl/attachment/a6745c32-84f9-4535-a867-77a08181fa27)  
  **Predicted** If a hospital's project is selected on a Fundusz Medyczny result list, expect its own call for tenders on TED for construction works (CPV 45) whose text names Fundusz Medyczny within 365 days. Window closes 2026-07-01.  
  **Happened** 2026-03-20, 262 days later: Samodzielny Publiczny Szpital dla Nerwowo i Psychicznie Chorych w Międzyrzeczu, „Przebudowa i zmiana budynku nr 19 i 21 w zakresie: Podniesienie standardu jakości usług medycznych w Całodobowym Oddziale Psychiatrii Sądowej o Wzmocnionym Zabezpieczeniu dla Młodzieży oraz Oddziale Odwykowym o Wzmocnionym Zabezpieczeniu dla Młodzieży”. [ted:196106-2026](https://ted.europa.eu/en/notice/-/detail/196106-2026)
- **Saw** 2025-10-01: Beskidzkie Centrum Onkologii – Szpital Miejski im. Jana Pawła II w Bielsku- Białej, FM-SIS-ONKO 2025: applicant Beskidzkie Centrum Onkologii – Szpital Miejski im. Jana Pawła II w Bielsku- Białej, project '(title not printed on this list)' selected for funding. [source](https://www.gov.pl/attachment/9be15ee4-8f22-49fe-9dc6-ee57f63cfd79)  
  **Predicted** If a hospital's project is selected on a Fundusz Medyczny result list, expect its own call for tenders on TED for construction works (CPV 45) whose text names Fundusz Medyczny within 365 days. Window closes 2026-10-01.  
  **Happened** 2026-07-30, 302 days later: Beskidzkie Centrum Onkologii- Szpital Miejski im. Jana Pawła II w Bielsku-Białej., Wykonanie robót budowlanych dla zadań inwestycyjnych planowanych przez Beskidzkie Centrum Onkologii – Szpital Miejski im. Jana Pawła II w Bielsku-Białej pn. „Przebudowa i nadbudowa Pawilonu nr I wraz z rozszerzeniem bazy diagnostycznej o pracownię PET/CT”  w ramach programu inwestycyjnego pn.:   „Rozbudowa infrastruktury Beskidzkiego Centrum Onkologii- Szpitala Miejskiego im. Jana Pawła II". [ted:526386-2026](https://ted.europa.eu/en/notice/-/detail/526386-2026)

Signals with no tender (false alarms): 2023-09-19 Szpital Uniwersytecki imienia Karola Marcinkowskiego w Zielonej Górze Spółka z ograniczoną odpowiedzialnością; 2023-09-19 Szpital Specjalistyczny w Kościerzynie Spółka z ograniczoną odpowiedzialnością; 2023-10-12 Szpital w Puszczykowie im. prof. S.T. Dąbrowskiego Spółka Akcyjna.
Tenders with no signal (misses): [ted:824547-2026](https://ted.europa.eu/en/notice/-/detail/824547-2026) 2026-11-27; [ted:824553-2026](https://ted.europa.eu/en/notice/-/detail/824553-2026) 2026-11-27; [ted:824691-2026](https://ted.europa.eu/en/notice/-/detail/824691-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

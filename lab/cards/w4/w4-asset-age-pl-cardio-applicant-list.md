# PROVEN: Poland: hospital on a Ministry of Health list of applicants for a grant for a named cardiology device (angiograph, echocardiograph, heart-lung machine; National Programme of Cardiovascular Diseases) -> its own tender for that device

**Idea.** Weeks before it names the winners, the Polish Ministry of Health publishes every applicant of a competition that pays hospitals to buy a named cardiology device (National Programme of Cardiovascular Diseases 2022-2032). An applicant that gets the grant has to tender for the device itself; the applicants list is the earliest public sign.
**Rule.** If a hospital is on a Ministry of Health list of applicants for a grant for a named cardiology device (angiograph, echocardiograph, heart-lung machine), expect its own call for tenders on TED (CPV 331) naming that device within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Ministry of Health (gov.pl), device competitions of the National Programme of Cardiovascular Diseases: announcement of the list of applicants ('Ogłoszenie o liście Oferentów', PDF attachment)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 207 in the file, 192 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 48%: 92 of 192 (95% interval 41% to 55%) |
| Baseline 1: same organisations, random days away from the signal's own window | 23% (organisation level; after the signal: 48%; n=192) |
| Baseline 2: matched organisations without the signal | 9.3% (96 control organisations) |
| Same organisations, same length of time just before the signal | 21% |
| Lift over random days | 2.05 (95% interval 1.53 to 2.75) |
| Lift over matched organisations | 5.05 (95% interval 3.19 to 8.01) |
| Lead time (signal to tender) | median 63.5 days; middle half 43.0 to 81.0; 83% at least 30 days ahead (n=92) |
| Real tenders in scope | 17830; caught 248 (1.4%); missed 17582 |
| Of those in Viran's dataset | 97 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 192 | 45% (86) | 1.0% (183 of 17830) | 2.72 |
| balanced | 365 | 192 | 48% (92) | 1.4% (248 of 17830) | 2.05 |
| wide | 730 | 192 | 77% (148) | 3.0% (535 of 17830) | 2.34 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 192 scoreable signals (need 30)
- PASS **hit rate**: 48%, 95% interval 41% to 55% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.05 (95% interval 1.53 to 2.75) over a baseline of 23%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 5.05 (95% interval 3.19 to 8.01) over a baseline of 9.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 63.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-01-01: before 64% (7 of 11), after 47% (85 of 181)

## Leakage
- Signals with any linked tender: 153. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (2.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-01-01: before 64% (7 of 11), after 47% (85 of 181). Holds.

## Organisations
- 120 organisations in the signals, 110 found as buyers in the corpus (109 exact name, 1 by name inside name, 0 by key words, 0 by national id); 10 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-08-01: Szpital Wojewódzki Im.Kardynała Stefana Wyszyńskiego, Łomża, on the Ministry of Health's public list of applicants for a grant to buy an echocardiograph (competition 1/NPCHUK/DL/2024, list entry no. 38). [source](https://www.gov.pl/attachment/0f00eed8-fefc-481f-aad6-3a5619d648ea)  
  **Predicted** If a hospital is on a Ministry of Health list of applicants for a grant for a named cardiology device (angiograph, echocardiograph, heart-lung machine), expect its own call for tenders on TED (CPV 331) naming that device within 365 days. Window closes 2025-08-01.  
  **Happened** 2024-10-03, 63 days later: Szpital Wojewódzki im. Kardynała Stefana Wyszyńskiego w Łomży, Zakup angiografu  i echokardiografu w ramach Narodowego Programu Chorób Układu Krążenia 
na lata 2022-2032, w zakresie zadań: „Poprawa dostępu do szpitalnej diagnostyki i leczenia chorób sercowo-naczyniowych poprzez dofinansowanie zakupu angiografu” oraz „Poprawa dostępu 
do szpitalnej diagnostyki i leczenia chorób sercowo-naczyniowych poprzez dofinansowanie zakupu echokardiografu”. [ted:594157-2024](https://ted.europa.eu/en/notice/-/detail/594157-2024)
- **Saw** 2024-08-01: Szpital Specjalistyczny W Kościerzynie Spółka Z Ograniczoną Odpowiedzialnością, on the Ministry of Health's public list of applicants for a grant to buy an echocardiograph (competition 1/NPCHUK/DL/2024, list entry no. 9). [source](https://www.gov.pl/attachment/0f00eed8-fefc-481f-aad6-3a5619d648ea)  
  **Predicted** If a hospital is on a Ministry of Health list of applicants for a grant for a named cardiology device (angiograph, echocardiograph, heart-lung machine), expect its own call for tenders on TED (CPV 331) naming that device within 365 days. Window closes 2025-08-01.  
  **Happened** 2024-09-13, 43 days later: Szpital Specjalistyczny w Kościerzynie sp. z o.o., DZP/39/24 DOSTAWA ANGIOGRAFU I ECHOKARDIOGRAFU. [ted:550968-2024](https://ted.europa.eu/en/notice/-/detail/550968-2024)
- **Saw** 2024-08-01: Szpital Kliniczny Im. Karola Jonschera Uniwersytetu Medycznego Im. Karola Marcinkowskiego W Poznaniu, on the Ministry of Health's public list of applicants for a grant to buy an echocardiograph (competition 1/NPCHUK/DL/2024, list entry no. 83). [source](https://www.gov.pl/attachment/0f00eed8-fefc-481f-aad6-3a5619d648ea)  
  **Predicted** If a hospital is on a Ministry of Health list of applicants for a grant for a named cardiology device (angiograph, echocardiograph, heart-lung machine), expect its own call for tenders on TED (CPV 331) naming that device within 365 days. Window closes 2025-08-01.  
  **Happened** 2024-10-21, 81 days later: Szpital Kliniczny im. Karola Jonschera Uniwersytetu Medycznego im. Karola Marcinkowskiego w Poznaniu, Dostawa Echokardiografu z funkcją echokardiografii przezprzełykowej. [ted:634147-2024](https://ted.europa.eu/en/notice/-/detail/634147-2024)
- **Saw** 2024-08-14: Szpital W Puszczykowie Im. Prof. S.T. Dąbrowskiego Spółka Akcyjna, on the Ministry of Health's public list of applicants for a grant to buy an angiograph (competition 2/NPCHUK/DL/2024, list entry no. 10). [source](https://www.gov.pl/attachment/7eb6d331-336f-4ff3-aba3-2e3629db7ff3)  
  **Predicted** If a hospital is on a Ministry of Health list of applicants for a grant for a named cardiology device (angiograph, echocardiograph, heart-lung machine), expect its own call for tenders on TED (CPV 331) naming that device within 365 days. Window closes 2025-08-14.  
  **Happened** 2024-08-30, 16 days later: Szpital w Puszczykowie im. prof. S.T. Dąbrowskiego S.A., Dostawa jednopłaszczyznowego angiografu cyfrowego. [ted:522816-2024](https://ted.europa.eu/en/notice/-/detail/522816-2024)
- **Saw** 2024-08-14: Instytut Centrum Zdrowia Matki Polki, Łódź, on the Ministry of Health's public list of applicants for a grant to buy an angiograph (competition 2/NPCHUK/DL/2024, list entry no. 47). [source](https://www.gov.pl/attachment/7eb6d331-336f-4ff3-aba3-2e3629db7ff3)  
  **Predicted** If a hospital is on a Ministry of Health list of applicants for a grant for a named cardiology device (angiograph, echocardiograph, heart-lung machine), expect its own call for tenders on TED (CPV 331) naming that device within 365 days. Window closes 2025-08-14.  
  **Happened** 2024-11-19, 97 days later: Instytut „Centrum Zdrowia Matki Polki”, SZP.281.92.2024 - Dostawa, montaż i uruchomienie angiografu dwupłaszyznowego wraz z zaprojektowaniem i adaptacją pomieszczeń Pracowni Hemodynamiki w Instytucie „CZMP” w Łodzi. [ted:706038-2024](https://ted.europa.eu/en/notice/-/detail/706038-2024)

Signals with no tender (false alarms): 2024-08-14 Wojewódzki Szpital Specjalistyczny W Legnicy; 2024-08-14 Wojewódzki Szpital Specjalistyczny We Wrocławiu; 2024-08-01 Samodzielny Publiczny Specjalistyczny Szpital Zachodni Im.Św. Jana Pawła Ii, Grodzisk Mazowiecki.
Tenders with no signal (misses): [ted:825130-2026](https://ted.europa.eu/en/notice/-/detail/825130-2026) 2026-11-27; [ted:825196-2026](https://ted.europa.eu/en/notice/-/detail/825196-2026) 2026-11-27; [ted:825470-2026](https://ted.europa.eu/en/notice/-/detail/825470-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

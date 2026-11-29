# PARTIAL: Poland: hospital on a Fundusz Medyczny result list -> its own medical-supplies tender naming Fundusz Medyczny

**Idea.** The Ministry of Health publishes which hospital gets Medical Fund money for which project; the hospital then tenders the equipment and writes the funding source into the notice.
**Rule.** If a hospital's project is selected on a Fundusz Medyczny result list, expect its own call for tenders on TED with a medical CPV (33) whose text names Fundusz Medyczny within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Polish Ministry of Health (gov.pl): result lists of Fundusz Medyczny (Medical Fund) competitions, PDF attachments

**Verdict: PARTIAL.** fails: hit rate (4.6%, 95% interval 2.9% to 7.2% (lower end must reach 10%))

| | |
|---|---|
| Signals | 534 in the file, 369 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 4.6%: 17 of 369 (95% interval 2.9% to 7.2%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0.7% (organisation level; after the signal: 4.6%; n=369) |
| Baseline 2: matched organisations without the signal | 0.7% (381 control organisations) |
| Same organisations, same length of time just before the signal | 0.5% |
| Lift over random days | 5.78 (95% interval 1.72 to 19.39) |
| Lift over matched organisations | 6.03 (95% interval 1.76 to 20.73) |
| Lead time (signal to tender) | median 188.0 days; middle half 42.0 to 300.0; 82% at least 30 days ahead (n=17) |
| Real tenders in scope | 27106; caught 27 (0.1%); missed 27079 |
| Of those in Viran's dataset | 102 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 474 | 1.9% (9) | 0.1% (13 of 27106) | 3.07 |
| balanced | 365 | 369 | 4.6% (17) | 0.1% (27 of 27106) | 5.78 |
| wide | 540 | 301 | 4.7% (14) | 0.1% (38 of 27106) | 15.35 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 369 scoreable signals (need 30)
- FAIL **hit rate**: 4.6%, 95% interval 2.9% to 7.2% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 5.78 (95% interval 1.72 to 19.39) over a baseline of 0.7%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 6.03 (95% interval 1.76 to 20.73) over a baseline of 0.7%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 188.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-01-01: before 4.7% (14 of 301), after 4.4% (3 of 68)

## Leakage
- Signals with any linked tender: 22. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-01-01: before 4.7% (14 of 301), after 4.4% (3 of 68). Holds.

## Organisations
- 436 organisations in the signals, 383 found as buyers in the corpus (222 exact name, 156 by name inside name, 5 by key words, 0 by national id); 53 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-09-19: Sam. Publiczny Zakład Opieki Zdrowotnej w Choszcznie, FM-SOR 2023: applicant Samodzielny Publiczny Zakład Opieki Zdrowotnej w Choszcznie, project 'Modernizacja SOR z uwzględnieniem stworzenia dodatkowego działu dekontaminacji, oraz modernizacji sali intensywnego nadzoru i sali reanimacyjnej, przebudowa wia' selected for funding. [source](https://www.gov.pl/attachment/ad7f2fed-db84-4645-90b9-e1f53430fbc2)  
  **Predicted** If a hospital's project is selected on a Fundusz Medyczny result list, expect its own call for tenders on TED with a medical CPV (33) whose text names Fundusz Medyczny within 365 days. Window closes 2024-09-18.  
  **Happened** 2023-10-31, 42 days later: Samodzielny Publiczny Zaklad Opieki Zdrowotnej w Choszcznie, Dostawa urządzeń robotycznych do rehabilitacji w ramach wsparcia rozwoju innowacyjnych rozwiązań służących do udzielania świadczeń opieki zdrowotnej w zakresie doposażenia podmiotów leczniczych w urzą. [ted:664378-2023](https://ted.europa.eu/en/notice/-/detail/664378-2023)
- **Saw** 2023-10-12: Sam. Publiczny Zakład Opieki Zdrowotnej w Lubaczowie, FM-REHAB-ROBOT 2023: applicant Samodzielny Publiczny Zakład Opieki Zdrowotnej w Lubaczowie, project 'Doposażenie SPZOZ Lubaczów w innowacyjne urządzenia robotyczne w celu rozszerzenia zakresu rehabilitacyjnych świadczeń medycznych.' selected for funding. [source](https://www.gov.pl/attachment/a91438d1-22cf-4bf6-a589-74b463db7f6e)  
  **Predicted** If a hospital's project is selected on a Fundusz Medyczny result list, expect its own call for tenders on TED with a medical CPV (33) whose text names Fundusz Medyczny within 365 days. Window closes 2024-10-11.  
  **Happened** 2024-04-17, 188 days later: Samodzielny Publiczny Zakład Opieki Zdrowotnej w Lubaczowie, Modernizacja i doposażenie SOR oraz Pracowni RTG, doposażenie pracowni diagnostycznych współpracujących z SOR w SPZOZ Lubaczów. [ted:225404-2024](https://ted.europa.eu/en/notice/-/detail/225404-2024)
- **Saw** 2023-10-12: Sam. Publiczny Zakład Opieki Zdrowotnej w Choszcznie, FM-REHAB-ROBOT 2023: applicant Samodzielny Publiczny Zakład Opieki Zdrowotnej w Choszcznie, project 'Zakup urządzenia robotycznego do rehabilitacji' selected for funding. [source](https://www.gov.pl/attachment/a91438d1-22cf-4bf6-a589-74b463db7f6e)  
  **Predicted** If a hospital's project is selected on a Fundusz Medyczny result list, expect its own call for tenders on TED with a medical CPV (33) whose text names Fundusz Medyczny within 365 days. Window closes 2024-10-11.  
  **Happened** 2023-10-31, 19 days later: Samodzielny Publiczny Zaklad Opieki Zdrowotnej w Choszcznie, Dostawa urządzeń robotycznych do rehabilitacji w ramach wsparcia rozwoju innowacyjnych rozwiązań służących do udzielania świadczeń opieki zdrowotnej w zakresie doposażenia podmiotów leczniczych w urzą. [ted:664378-2023](https://ted.europa.eu/en/notice/-/detail/664378-2023)
- **Saw** 2023-10-12: Wielospecjalistyczny Szpital -Samodzielny Publiczny Zes. Opieki Zdrowotnej w Zgorzelcu, FM-REHAB-ROBOT 2023: applicant Wielospecjalistyczny Szpital -Samodzielny Publiczny Zespół Opieki Zdrowotnej w Zgorzelcu, project 'Doposażenia podmiotów leczniczych w urządzenia robotyczne do rehabilitacji ze środków subfunduszu terapeutyczno–innowacyjnego Funduszu Medycznego' selected for funding. [source](https://www.gov.pl/attachment/a91438d1-22cf-4bf6-a589-74b463db7f6e)  
  **Predicted** If a hospital's project is selected on a Fundusz Medyczny result list, expect its own call for tenders on TED with a medical CPV (33) whose text names Fundusz Medyczny within 365 days. Window closes 2024-10-11.  
  **Happened** 2024-09-12, 336 days later: Wielospecjalistyczny Szpital - Samodzielny Publiczny Zespół Opieki Zdrowotnej w Zgorzelcu, Doposażenie w nowoczesny sprzęt medyczny Wielospecjalistycznego Szpitala – SPZOZ w Zgorzelcu – Szpitalny Oddział Ratunkowy. [ted:548196-2024](https://ted.europa.eu/en/notice/-/detail/548196-2024)
- **Saw** 2025-07-01: SAM. PUBLICZNY ZAKŁAD OPIEKI ZDROWOTNEJ CENTRALNY SZPITAL KLINICZNY UNIWERSYTETU MEDYCZNEGO W ŁODZI, FM-SIS-PSYCH 2025: applicant SAMODZIELNY PUBLICZNY ZAKŁAD OPIEKI ZDROWOTNEJ CENTRALNY SZPITAL KLINICZNY UNIWERSYTETU MEDYCZNEGO W ŁODZI, project '(title not printed on this list)' selected for funding. [source](https://www.gov.pl/attachment/a6745c32-84f9-4535-a867-77a08181fa27)  
  **Predicted** If a hospital's project is selected on a Fundusz Medyczny result list, expect its own call for tenders on TED with a medical CPV (33) whose text names Fundusz Medyczny within 365 days. Window closes 2026-07-01.  
  **Happened** 2026-04-27, 300 days later: Samodzielny Publiczny Zakład Opieki Zdrowotnej Centralny Szpital Kliniczny Uniwersytetu Medycznego w Łodzi, „Dostawa i montaż mebli medycznych i niemedycznych oraz sprzętu medycznego na potrzeby   SP ZOZ CSK UM w Łodzi w ramach programu inwestycyjnego pn.: 'Przebudowa i doposażenie UCP im. M. Konopnickiej oraz POOD" w ramach Umowy DOI/FM/SIS/9/305/388/2023 na udzielenie dotacji z Funduszu Medycznego”. [ted:287471-2026](https://ted.europa.eu/en/notice/-/detail/287471-2026)

Signals with no tender (false alarms): 2023-09-19 Szpital Uniwersytecki imienia Karola Marcinkowskiego w Zielonej Górze Spółka z ograniczoną odpowiedzialnością; 2023-09-19 Szpital Specjalistyczny w Kościerzynie Spółka z ograniczoną odpowiedzialnością; 2023-10-12 Szpital Wojewódzki im.Kardynała Stefana Wyszyńskiego w Łomży.
Tenders with no signal (misses): [ted:824620-2026](https://ted.europa.eu/en/notice/-/detail/824620-2026) 2026-11-27; [ted:824744-2026](https://ted.europa.eu/en/notice/-/detail/824744-2026) 2026-11-27; [ted:824812-2026](https://ted.europa.eu/en/notice/-/detail/824812-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

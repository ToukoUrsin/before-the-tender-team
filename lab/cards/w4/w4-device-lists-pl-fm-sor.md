# PARTIAL: Poland: hospital on the Fundusz Medyczny emergency-department (SOR) list -> its own medical-supplies tender for the emergency department

**Idea.** The list of 19 September 2023 names every hospital that gets money to modernise and equip its emergency department (SOR) in 2023-2025.
**Rule.** If a hospital's emergency-department project is selected on the Fundusz Medyczny SOR list, expect its own call for tenders on TED with a medical CPV (33) whose text names the emergency department (SOR, Szpitalny Oddział Ratunkowy) within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Polish Ministry of Health (gov.pl): result lists of Fundusz Medyczny (Medical Fund) competitions, PDF attachments

**Verdict: PARTIAL.** fails: holds after the cut date (cut 2023-09-20: before 46% (65 of 140), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 152 in the file, 140 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 46%: 65 of 140 (95% interval 38% to 55%) |
| Baseline 1: same organisations, random days away from the signal's own window | 11% (organisation level; after the signal: 46%; n=140) |
| Baseline 2: matched organisations without the signal | 5.7% (338 control organisations) |
| Same organisations, same length of time just before the signal | 4.3% |
| Lift over random days | 4.20 (95% interval 2.55 to 6.93) |
| Lift over matched organisations | 7.71 (95% interval 3.92 to 15.14) |
| Lead time (signal to tender) | median 199.0 days; middle half 160.0 to 265.0; 97% at least 30 days ahead (n=65) |
| Real tenders in scope | 9101; caught 202 (2.2%); missed 8899 |
| Of those in Viran's dataset | 36 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 140 | 19% (27) | 0.4% (41 of 9101) | 2.22 |
| balanced | 365 | 140 | 46% (65) | 2.2% (202 of 9101) | 4.20 |
| wide | 540 | 140 | 49% (69) | 2.8% (251 of 9101) | 6.18 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 140 scoreable signals (need 30)
- PASS **hit rate**: 46%, 95% interval 38% to 55% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 4.20 (95% interval 2.55 to 6.93) over a baseline of 11%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 7.71 (95% interval 3.92 to 15.14) over a baseline of 5.7%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 199.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-09-20: before 46% (65 of 140), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 85. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-09-20: before 46% (65 of 140), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 152 organisations in the signals, 140 found as buyers in the corpus (59 exact name, 80 by name inside name, 1 by key words, 0 by national id); 12 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-09-19: Sam. Publiczny Zakład Opieki Zdrowotnej w Sulęcinie, FM-SOR 2023: applicant Samodzielny Publiczny Zakład Opieki Zdrowotnej w Sulęcinie, project 'Modernizacja, przebudowa Szpitalnego Oddziału Ratunkowego i Pracowni RTG wraz z doposażeniem SOR i Pracowni Diagnostycznych' selected for funding. [source](https://www.gov.pl/attachment/ad7f2fed-db84-4645-90b9-e1f53430fbc2)  
  **Predicted** If a hospital's emergency-department project is selected on the Fundusz Medyczny SOR list, expect its own call for tenders on TED with a medical CPV (33) whose text names the emergency department (SOR, Szpitalny Oddział Ratunkowy) within 365 days. Window closes 2024-09-18.  
  **Happened** 2024-04-05, 199 days later: Samodzielny Publiczny Zakład Opieki Zdrowotnej w Sulęcinie, DOSTAWA I MONTAŻ SPRZĘTU MEDYCZNEGO. [ted:202339-2024](https://ted.europa.eu/en/notice/-/detail/202339-2024)
- **Saw** 2023-09-19: Samodzielny Publiczny Zes. Opieki Zdrowotnej w Sanoku, FM-SOR 2023: applicant Samodzielny Publiczny Zespół Opieki Zdrowotnej w Sanoku, project 'Modernizacja, przebudowa i doposażenie Szpitalnego Oddziału Ratunkowego SPZOZ w Sanoku oraz pracowni diagnostycznych współpracujących z SOR' selected for funding. [source](https://www.gov.pl/attachment/ad7f2fed-db84-4645-90b9-e1f53430fbc2)  
  **Predicted** If a hospital's emergency-department project is selected on the Fundusz Medyczny SOR list, expect its own call for tenders on TED with a medical CPV (33) whose text names the emergency department (SOR, Szpitalny Oddział Ratunkowy) within 365 days. Window closes 2024-09-18.  
  **Happened** 2024-02-26, 160 days later: Samodzielny Publiczny Zespół Opieki Zdrowotnej w Sanoku, Zakup sprzętu medycznego  w ramach zadana „Modernizacja, przebudowa i doposażenie Szpitalnego Oddziału Ratunkowego SPZOZ w Sanoku oraz pracowni diagnostycznych współpracujących z SOR”. [ted:115461-2024](https://ted.europa.eu/en/notice/-/detail/115461-2024)
- **Saw** 2023-09-19: Sam. Publiczny Zakład Opieki Zdrowotnej imienia Doktora Kazimierza Hołogi, FM-SOR 2023: applicant Samodzielny Publiczny Zakład Opieki Zdrowotnej imienia Doktora Kazimierza Hołogi, project 'Doposażenie SOR Szpitala w Nowym Tomyślu i pracowni diagnostycznych współpracujących z SOR jako istotny element poprawy działania systemu ratownictwa medycznego' selected for funding. [source](https://www.gov.pl/attachment/ad7f2fed-db84-4645-90b9-e1f53430fbc2)  
  **Predicted** If a hospital's emergency-department project is selected on the Fundusz Medyczny SOR list, expect its own call for tenders on TED with a medical CPV (33) whose text names the emergency department (SOR, Szpitalny Oddział Ratunkowy) within 365 days. Window closes 2024-09-18.  
  **Happened** 2024-06-10, 265 days later: Samodzielny Publiczny Zakład Opieki Zdrowotnej imienia doktora Kazimierza Hołogi, Zakup sprzętu medycznego i wyposażenia dla SOR Szpitala Powiatowego w Nowym Tomyślu. [ted:341376-2024](https://ted.europa.eu/en/notice/-/detail/341376-2024)
- **Saw** 2023-09-19: Zes. Opieki Zdrowotnej w Bolesławcu, FM-SOR 2023: applicant Zespół Opieki Zdrowotnej w Bolesławcu, project 'Wsparcie infrastruktury ratownictwa medycznego poprzez doposażenie Szpitalnego Oddziału Ratunkowego oraz Pracowni Diagnostycznych w Zespole Opieki Zdrowotnej w ' selected for funding. [source](https://www.gov.pl/attachment/ad7f2fed-db84-4645-90b9-e1f53430fbc2)  
  **Predicted** If a hospital's emergency-department project is selected on the Fundusz Medyczny SOR list, expect its own call for tenders on TED with a medical CPV (33) whose text names the emergency department (SOR, Szpitalny Oddział Ratunkowy) within 365 days. Window closes 2024-09-18.  
  **Happened** 2024-01-02, 105 days later: Zespół Opieki Zdrowotnej w Bolesławcu, Dostawa sprzętu i wyposażenia medycznego w ramach realizacji inwestycji „Wsparcie infrastruktury ratownictwa medycznego poprzez doposażenie Szpitalnego Oddziału Ratunkowego oraz Pracowni Diagnostycznych w Zespole Opieki Zdrowotnej w Bolesławcu". [ted:1467-2024](https://ted.europa.eu/en/notice/-/detail/1467-2024)
- **Saw** 2023-09-19: Szp. Powiatowy im. Alfreda Sokołowskiego w Złotowie, FM-SOR 2023: applicant Szpital Powiatowy im. Alfreda Sokołowskiego w Złotowie, project 'Modernizacja, doposażenie SOR oraz doposażenie Pracowni TK i RTG' selected for funding. [source](https://www.gov.pl/attachment/ad7f2fed-db84-4645-90b9-e1f53430fbc2)  
  **Predicted** If a hospital's emergency-department project is selected on the Fundusz Medyczny SOR list, expect its own call for tenders on TED with a medical CPV (33) whose text names the emergency department (SOR, Szpitalny Oddział Ratunkowy) within 365 days. Window closes 2024-09-18.  
  **Happened** 2024-07-18, 303 days later: Szpital Powiatowy im. Alfreda Sokołowskiego w Złotowie, Dostawa tomografu komputerowego wraz z adaptacją pomieszczeń oraz przenośnego aparatu RTG – ramienia „C”. [ted:431804-2024](https://ted.europa.eu/en/notice/-/detail/431804-2024)

Signals with no tender (false alarms): 2023-09-19 Szpital Uniwersytecki imienia Karola Marcinkowskiego w Zielonej Górze Spółka z ograniczoną odpowiedzialnością; 2023-09-19 Sam. Publiczny Zakład Opieki Zdrowotnej w Sokołowie Podlaskim; 2023-09-19 Sam. Publiczny Specjalistyczny Zakład Opieki Zdrowotnej w Lęborku.
Tenders with no signal (misses): [ted:824744-2026](https://ted.europa.eu/en/notice/-/detail/824744-2026) 2026-11-27; [ted:824812-2026](https://ted.europa.eu/en/notice/-/detail/824812-2026) 2026-11-27; [ted:825704-2026](https://ted.europa.eu/en/notice/-/detail/825704-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

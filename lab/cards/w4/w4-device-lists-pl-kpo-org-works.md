# PARTIAL: Poland: hospital on a KPO health ranking list -> its own construction tender naming KPO

**Idea.** Recovery-plan health projects mix building works with equipment; the same list that predicts the device tender predicts the works tender.
**Rule.** If a hospital's project is marked as supported on a Ministry of Health KPO ranking list, expect its own call for tenders on TED for construction works (CPV 45) whose text names KPO within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Polish Ministry of Health (gov.pl): ranking lists of the National Recovery Plan (KPO) health calls, PDF attachments

**Verdict: PARTIAL.** fails: hit rate (7.9%, 95% interval 5.8% to 11% (lower end must reach 10%)); fails: holds after the cut date (cut 2025-07-01: before 15% (27 of 175), after 3.8% (12 of 319))

| | |
|---|---|
| Signals | 570 in the file, 494 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 7.9%: 39 of 494 (95% interval 5.8% to 11%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0.5% (organisation level; after the signal: 7.9%; n=494) |
| Baseline 2: matched organisations without the signal | 1.8% (205 control organisations) |
| Same organisations, same length of time just before the signal | 4.0% |
| Lift over random days | 13.06 (95% interval 4.08 to 41.79) |
| Lift over matched organisations | 4.16 (95% interval 2.07 to 8.35) |
| Lead time (signal to tender) | median 74.0 days; middle half 24.5 to 125.5; 67% at least 30 days ahead (n=39) |
| Real tenders in scope | 1685; caught 141 (8.4%); missed 1544 |
| Of those in Viran's dataset | 26 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 501 | 7.0% (35) | 6.3% (106 of 1685) | 10.44 |
| balanced | 365 | 494 | 7.9% (39) | 8.4% (141 of 1685) | 13.06 |
| wide | 540 | 175 | 15% (27) | 8.4% (141 of 1685) | 47.67 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 494 scoreable signals (need 30)
- FAIL **hit rate**: 7.9%, 95% interval 5.8% to 11% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 13.06 (95% interval 4.08 to 41.79) over a baseline of 0.5%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 4.16 (95% interval 2.07 to 8.35) over a baseline of 1.8%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 74.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-07-01: before 15% (27 of 175), after 3.8% (12 of 319)

## Leakage
- Signals with any linked tender: 39. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 3 (7.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-07-01: before 15% (27 of 175), after 3.8% (12 of 319). Does not hold.

## Organisations
- 432 organisations in the signals, 375 found as buyers in the corpus (239 exact name, 133 by name inside name, 3 by key words, 0 by national id); 57 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-02-28: Megrez sp. z o.o., KPO-LTC, county: applicant Megrez sp. z o.o., project 'Przebudowa części budynku zakaźnego celem rozwoju opieki długoterminowej wraz z termomodernizacją całego budynku w Wojewódzkim Szpitalu Specjalistycznym MEGREZ ' marked as supported. [source](https://www.gov.pl/attachment/61862a35-f875-4e61-8918-a3b823976096)  
  **Predicted** If a hospital's project is marked as supported on a Ministry of Health KPO ranking list, expect its own call for tenders on TED for construction works (CPV 45) whose text names KPO within 365 days. Window closes 2026-02-28.  
  **Happened** 2025-08-14, 167 days later: Megrez Sp. z o.o., "Zaprojektowanie i wykonanie prac mających na celu dostawę i montaż urządzenia do tomografii komputerowej wraz z przebudową pomieszczeń biurowych Zakładu Diagnostyki Obrazowej na pracownię tomografii komputerowej w ramach przedsięwzięcia realizowanego z Krajowego Planu Odbudowy i Zwiększania Odporności – Komponentu D „Efektywność, dostępność i jakość systemu ochrony zdrowia” (nr spr.: 17/25/ZP/PN). [ted:534641-2025](https://ted.europa.eu/en/notice/-/detail/534641-2025)
- **Saw** 2025-10-31: Sam. Publiczny Zakład Opieki Zdrowotnej Centralny Szpital Kliniczny Uniwersytetu Medycznego w Łodzi, KPO-CARD, KSK III: applicant Samodzielny Publiczny Zakład Opieki Zdrowotnej Centralny Szpital Kliniczny Uniwersytetu Medycznego w Łodzi, project 'Rozwój i modernizacja infrastruktury Centralnego Szpitala Klinicznego Uniwersytetu Medycznego w Łodzi, jako OK III w ramach KSK, w celu poprawy dostępnośc. [source](https://www.gov.pl/attachment/426b1eea-831c-4d3b-a743-1cbf5449746a)  
  **Predicted** If a hospital's project is marked as supported on a Ministry of Health KPO ranking list, expect its own call for tenders on TED for construction works (CPV 45) whose text names KPO within 365 days. Window closes 2026-10-31.  
  **Happened** 2025-11-24, 24 days later: Samodzielny Publiczny Zakład Opieki Zdrowotnej Centralny Szpital Kliniczny Uniwersytetu Medycznego w Łodzi, Dostawa urządzeń medycznych wraz z pracami budowlanymi na potrzeby Pracowni Angiografii 
i Hemodynamiki SP ZOZ Centralnego Szpitala Klinicznego Uniwersytetu Medycznego w Łodzi. [ted:776141-2025](https://ted.europa.eu/en/notice/-/detail/776141-2025)
- **Saw** 2025-11-07: Wojewódzki Szpital Specjalistyczny nr 4 w Bytomiu, KPO-CARD, KSK II: applicant Wojewódzki Szpital Specjalistyczny nr 4 w Bytomiu, project 'Modernizacja infrastruktury oraz bazy sprzętowej Wojewódzkiego Szpitala Specjalistycznego nr 4 w Bytomiu celem poprawy dostępu oraz podniesienie jakości opieki ' marked as supported. [source](https://www.gov.pl/attachment/ed00d224-7ed9-46ba-a667-85e5831f39f5)  
  **Predicted** If a hospital's project is marked as supported on a Ministry of Health KPO ranking list, expect its own call for tenders on TED for construction works (CPV 45) whose text names KPO within 365 days. Window closes 2026-11-07.  
  **Happened** 2026-01-20, 74 days later: Wojewódzki Szpital Specjalistyczny nr 4 w Bytomiu, Zakup i montaż aparatu RTG – Angiograf – do Pracowni Hemodynamiki wraz z modernizacją i dostosowaniem pomieszczeń do wymagań technicznych nowego sprzętu  w Wojewódzkim Szpitalu Specjalistycznym Nr 4 w Bytomiu. [ted:40939-2026](https://ted.europa.eu/en/notice/-/detail/40939-2026)
- **Saw** 2025-11-07: Wojewódzki Szpital Specjalistyczny im. Stefana Kardynała Wyszyńskiego Sam. Publiczny Zakład Opieki Zdrowotnej w Lublinie, KPO-CARD, KSK II: applicant Wojewódzki Szpital Specjalistyczny im. Stefana Kardynała Wyszyńskiego Samodzielny Publiczny Zakład Opieki Zdrowotnej w L, project 'Doposażenie oddziału kardiologii wraz z pracownią i rehabilitacją kardiologiczną celem podniesienia jakości leczenia pacjentów w Wojewódzkim . [source](https://www.gov.pl/attachment/ed00d224-7ed9-46ba-a667-85e5831f39f5)  
  **Predicted** If a hospital's project is marked as supported on a Ministry of Health KPO ranking list, expect its own call for tenders on TED for construction works (CPV 45) whose text names KPO within 365 days. Window closes 2026-11-07.  
  **Happened** 2026-03-11, 124 days later: Wojewódzki Szpital Specjalistyczny im. Stefana Kardynała Wyszyńskiego Samodzielny Publiczny Zakład Opieki Zdrowotnej, Zakup i dostawa sprzętu medycznego (część III – Stacjonarny aparat RTG z technologią DSA) w ramach projektu pn. „Doposażenie oddziału kardiologii wraz z pracownią i rehabilitacją kardiologiczną celem podniesienia jakości leczenia pacjentów. [ted:167423-2026](https://ted.europa.eu/en/notice/-/detail/167423-2026)
- **Saw** 2025-11-07: Wielospecjalistyczny Szpital - Samodzielny Publiczny Zes. Opieki Zdrowotnej w Zgorzelcu, KPO-CARD, KSK II: applicant Wielospecjalistyczny Szpital - Samodzielny Publiczny Zespół Opieki Zdrowotnej w Zgorzelcu, project 'Zapewnienie pacjentom dostępu do najwyższej jakości procesów diagnostycznych i terapeutycznych oraz kompleksowej opieki kardiologicznej w WS-SP ZOZ w Zgorzelcu' marked as s. [source](https://www.gov.pl/attachment/ed00d224-7ed9-46ba-a667-85e5831f39f5)  
  **Predicted** If a hospital's project is marked as supported on a Ministry of Health KPO ranking list, expect its own call for tenders on TED for construction works (CPV 45) whose text names KPO within 365 days. Window closes 2026-11-07.  
  **Happened** 2025-11-21, 14 days later: Wielospecjalistyczny Szpital - Samodzielny Publiczny Zespół Opieki Zdrowotnej w Zgorzelcu, Rozbudowa Zakładu Opiekuńczo Leczniczego w ramach Krajowego Planu Odbudowy i Zwiększania Odporności oraz remont dachu istniejącego budynku realizowanego z  środków własnych.. [ted:775086-2025](https://ted.europa.eu/en/notice/-/detail/775086-2025)

Signals with no tender (false alarms): 2025-02-28 Samodzielny Publiczny Zes. Opieki Zdrowotnej we Włodawie; 2025-10-31 Górnośląskie Centrum Medyczne im. prof. Leszka Gieca Śląskiego Uniwersytetu Medycznego w Katowicach; 2025-11-12 Zes. Opieki Zdrowotnej w Szczytnie.
Tenders with no signal (misses): [ted:824547-2026](https://ted.europa.eu/en/notice/-/detail/824547-2026) 2026-11-27; [ted:824691-2026](https://ted.europa.eu/en/notice/-/detail/824691-2026) 2026-11-27; [ted:827436-2026](https://ted.europa.eu/en/notice/-/detail/827436-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

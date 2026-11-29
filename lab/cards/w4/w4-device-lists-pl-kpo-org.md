# PROVEN: Poland: hospital on a Ministry of Health ranking list of National Recovery Plan (KPO) health investments -> its own medical-supplies tender naming KPO

**Idea.** The Polish Ministry of Health publishes which hospital gets recovery-plan money for which project; the hospital then tenders the equipment itself and writes the funding source into the notice.
**Rule.** If a hospital's project is marked as supported on a Ministry of Health KPO ranking list (oncology network, cardiology network, county long-term care), expect its own call for tenders on TED with a medical CPV (33) whose text names KPO (Krajowy Plan Odbudowy or a KPOD number) within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Polish Ministry of Health (gov.pl): ranking lists of the National Recovery Plan (KPO) health calls, PDF attachments

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 570 in the file, 494 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 37%: 185 of 494 (95% interval 33% to 42%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0.9% (organisation level; after the signal: 37%; n=494) |
| Baseline 2: matched organisations without the signal | 12% (343 control organisations) |
| Same organisations, same length of time just before the signal | 6.7% |
| Lift over random days | 39.23 (95% interval 15.88 to 96.90) |
| Lift over matched organisations | 3.14 (95% interval 2.41 to 4.09) |
| Lead time (signal to tender) | median 98.0 days; middle half 49.0 to 140.0; 81% at least 30 days ahead (n=185) |
| Real tenders in scope | 20551; caught 1260 (6.1%); missed 19291 |
| Of those in Viran's dataset | 152 in scope, 6 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 501 | 30% (151) | 4.8% (991 of 20551) | 12.56 |
| balanced | 365 | 494 | 37% (185) | 6.1% (1260 of 20551) | 39.23 |
| wide | 540 | 175 | 42% (73) | 6.3% (1287 of 20551) | 117.60 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 494 scoreable signals (need 30)
- PASS **hit rate**: 37%, 95% interval 33% to 42% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 39.23 (95% interval 15.88 to 96.90) over a baseline of 0.9%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.14 (95% interval 2.41 to 4.09) over a baseline of 12%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 98.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-07-01: before 39% (68 of 175), after 37% (117 of 319)

## Leakage
- Signals with any linked tender: 192. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 3 (1.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-07-01: before 39% (68 of 175), after 37% (117 of 319). Holds.

## Organisations
- 432 organisations in the signals, 375 found as buyers in the corpus (239 exact name, 133 by name inside name, 3 by key words, 0 by national id); 57 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-03-10: SAMODZIELNY PUBLICZNY ZES. OPIEKI ZDROWOTNEJ W PROSZOWICACH, KPO-ONC, SOLO I: applicant SAMODZIELNY PUBLICZNY ZESPÓŁ OPIEKI ZDROWOTNEJ W PROSZOWICACH, project 'Zakup sprzętu medycznego oraz prace dostosowawczo-modernizacyjne niezbędne w podniesieniu jakości świadczonych usług w diagnostyce i leczeniu nowotworów w SP ZO' marked as supported. [source](https://www.gov.pl/attachment/a70f214c-3f24-43e2-89f1-51fcf21bdbaa)  
  **Predicted** If a hospital's project is marked as supported on a Ministry of Health KPO ranking list (oncology network, cardiology network, county long-term care), expect its own call for tenders on TED with a medical CPV (33) whose text names KPO (Krajowy Plan Odbudowy or a KPOD number) within 365 days. Window closes 2026-03-10.  
  **Happened** 2025-04-28, 49 days later: Samodzielny Publiczny Zespół Opieki Zdrowotnej w Proszowicach, Dostawa sprzętu medycznego: systemów ogrzewania pacjenta (3 szt.), artroskopu, defibrylatorów (9 szt.), kardiomonitorów (2 szt.), resektoskopu i cystoskopu oraz pompy do laparoskopii w ramach Krajowego Planu Odbudowy i Zwiększenia Odporności.. [ted:272264-2025](https://ted.europa.eu/en/notice/-/detail/272264-2025)
- **Saw** 2025-04-18: SZPITAL POWIATOWY IM.A.WOLAŃCZYKA SPÓŁKA Z OGRANICZONĄ ODPOWIEDZIALNOŚCIĄ, KPO-LTC, county: applicant SZPITAL POWIATOWY IM.A.WOLAŃCZYKA SPÓŁKA Z OGRANICZONĄ ODPOWIEDZIALNOŚCIĄ, project 'Modernizacja infrastruktury budowlanej oraz aparatury medycznej Szpitala Powiatowego w Złotoryi wraz z utworzeniem nowych miejsc opieki długoterminowej z niezbę' marked as supported. [source](https://www.gov.pl/attachment/a94c25c8-7439-47c3-8703-8527c0b6cf88)  
  **Predicted** If a hospital's project is marked as supported on a Ministry of Health KPO ranking list (oncology network, cardiology network, county long-term care), expect its own call for tenders on TED with a medical CPV (33) whose text names KPO (Krajowy Plan Odbudowy or a KPOD number) within 365 days. Window closes 2026-04-18.  
  **Happened** 2026-01-20, 277 days later: Szpital Powiatowy im. A. Wolańczyka Sp. z o.o., Dostawa sprzętu medycznego: łóżka szpitalne i drobny sprzęt medyczny dla Szpitala Powiatowego im. A. Wolańczyka Sp. z o.o. w Złotoryi w ramach projektu pn.: "Modernizacja infrastruktury budowlanej oraz aparatury medycznej Szpitala Powiatowego w Złotoryi wraz z utworzeniem nowych miejsc opieki długoterminowej z niezbędnym wyposażeniem" (...) - PEŁNA NAZWA POST. W INF. DODATKOWYCH.. [ted:40069-2026](https://ted.europa.eu/en/notice/-/detail/40069-2026)
- **Saw** 2025-11-07: Wojewódzki Szpital Specjalistyczny we Wrocławiu, KPO-CARD, KSK II: applicant Wojewódzki Szpital Specjalistyczny we Wrocławiu, project 'Kardiologia przyszłości - Wzmocnienie potencjału Wojewódzkiego Szpitala Specjalistycznego we Wrocławiu do realizowania wysokospecjalistycznej opieki kardiologic' marked as supported. [source](https://www.gov.pl/attachment/ed00d224-7ed9-46ba-a667-85e5831f39f5)  
  **Predicted** If a hospital's project is marked as supported on a Ministry of Health KPO ranking list (oncology network, cardiology network, county long-term care), expect its own call for tenders on TED with a medical CPV (33) whose text names KPO (Krajowy Plan Odbudowy or a KPOD number) within 365 days. Window closes 2026-11-07.  
  **Happened** 2025-11-25, 18 days later: Wojewódzki Szpital Specjalistyczny we Wrocławiu, KPO D1 - 5.1 - Zakup specjalistycznego sprzętu do diagnostyki obrazowej – Aparaty RTG z ramieniem C - Powtórka. [ted:780472-2025](https://ted.europa.eu/en/notice/-/detail/780472-2025)
- **Saw** 2025-11-12: Sam. Publiczny Zakład Opieki Zdrowotnej w Przeworsku, KPO-CARD, KSK I: applicant Samodzielny Publiczny Zakład Opieki Zdrowotnej w Przeworsku, project 'Poprawa jakości opieki kardiologicznej i dostępności do usług medycznych w Samodzielnym Publicznym Zakładzie Opieki Zdrowotnej w Przeworsku' marked as supported. [source](https://www.gov.pl/attachment/0633b0e1-7c92-4925-9184-43b1e9b9cf0f)  
  **Predicted** If a hospital's project is marked as supported on a Ministry of Health KPO ranking list (oncology network, cardiology network, county long-term care), expect its own call for tenders on TED with a medical CPV (33) whose text names KPO (Krajowy Plan Odbudowy or a KPOD number) within 365 days. Window closes 2026-11-12.  
  **Happened** 2026-02-18, 98 days later: Samodzielny Publiczny Zakład Opieki Zdrowotnej w Przeworsku, Dostawa wyposażenia niezbędnego do sprawowania opieki kardiologicznej. [ted:114887-2026](https://ted.europa.eu/en/notice/-/detail/114887-2026)
- **Saw** 2025-11-12: Sam. Publiczny Zespół Zakładów Opieki Zdrowotnej w Wyszkowie, KPO-CARD, KSK I: applicant Samodzielny Publiczny Zespół Zakładów Opieki Zdrowotnej w Wyszkowie, project 'Rozwój kardiologii w SPZZOZ w Wyszkowie' marked as supported. [source](https://www.gov.pl/attachment/0633b0e1-7c92-4925-9184-43b1e9b9cf0f)  
  **Predicted** If a hospital's project is marked as supported on a Ministry of Health KPO ranking list (oncology network, cardiology network, county long-term care), expect its own call for tenders on TED with a medical CPV (33) whose text names KPO (Krajowy Plan Odbudowy or a KPOD number) within 365 days. Window closes 2026-11-12.  
  **Happened** 2026-04-01, 140 days later: Samodzielny Publiczny Zespół Zakładów Opieki Zdrowotnej w Wyszkowie, Rozwój kardiologii w SPZZOZ w Wyszkowie. [ted:225775-2026](https://ted.europa.eu/en/notice/-/detail/225775-2026)

Signals with no tender (false alarms): 2025-02-28 Sam. Publiczny Zakład Opieki Zdrowotnej w Międzyrzecu Podlaskim; 2025-04-18 Szpital Powiatowy w Rawiczu Sp. z o.o.; 2025-11-12 Sam. Publiczny Zakład Opieki Zdrowotnej w Nowym Mieście Nad Pilicą.
Tenders with no signal (misses): [ted:824618-2026](https://ted.europa.eu/en/notice/-/detail/824618-2026) 2026-11-27; [ted:824744-2026](https://ted.europa.eu/en/notice/-/detail/824744-2026) 2026-11-27; [ted:824812-2026](https://ted.europa.eu/en/notice/-/detail/824812-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

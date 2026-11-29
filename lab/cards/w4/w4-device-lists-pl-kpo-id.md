# PARTIAL: Poland: KPO application number on the Ministry of Health ranking list -> medical-supplies tender quoting the same number

**Idea.** The application number printed on the ranking list (KPOD.07.02-IP.10-0052/24) becomes the first part of the grant agreement number, and hospitals quote it in their tender notices.
**Rule.** If a project number (KPOD.07.0x-IP.10-nnnn/24) is marked as supported on a Ministry of Health KPO ranking list, expect a call for tenders on TED with a medical CPV (33) that quotes the same number within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Polish Ministry of Health (gov.pl): ranking lists of the National Recovery Plan (KPO) health calls, PDF attachments

**Verdict: PARTIAL.** fails: hit rate (7.0%, 95% interval 4.2% to 11% (lower end must reach 10%)); fails: holds after the cut date (cut 2025-04-01: before 7.6% (14 of 185), after 0% (0 of 14))

| | |
|---|---|
| Signals | 201 in the file, 199 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 7.0%: 14 of 199 (95% interval 4.2% to 11%) |
| Baseline 1: same organisations, random days away from the signal's own window | 82% (organisation level; after the signal: 91%; n=175) |
| Baseline 2: matched organisations without the signal | 81% (318 control organisations) |
| Same organisations, same length of time just before the signal | 90% |
| Lift over random days | 1.11 (95% interval 1.02 to 1.21) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.13 (95% interval 1.04 to 1.23) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 18 codes ever seen in a notice |
| Lead time (signal to tender) | median 77.5 days; middle half 35.5 to 204.8; 79% at least 30 days ahead (n=14) |
| Real tenders in scope | 10859; caught 246 (2.3%); missed 10613 |
| Of those in Viran's dataset | 83 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 201 | 5.0% (10) | 1.1% (118 of 10859) | 1.12 |
| balanced | 365 | 199 | 7.0% (14) | 2.3% (246 of 10859) | 1.11 |
| wide | 540 | 199 | 8.0% (16) | 2.6% (284 of 10859) | 1.09 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 199 scoreable signals (need 30)
- FAIL **hit rate**: 7.0%, 95% interval 4.2% to 11% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 16 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.11 (95% interval 1.02 to 1.21) over a baseline of 82%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 77.5 days (need 30)
- FAIL **holds after the cut date**: cut 2025-04-01: before 7.6% (14 of 185), after 0% (0 of 14)

## Leakage
- Signals with any linked tender: 16. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 18; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 2.

## Out of time
- cut 2025-04-01: before 7.6% (14 of 185), after 0% (0 of 14). Does not hold.

## Organisations
- 189 organisations in the signals, 168 found as buyers in the corpus (111 exact name, 55 by name inside name, 2 by key words, 0 by national id); 21 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-03-10: SAMODZIELNY PUBLICZNY ZES. OPIEKI ZDROWOTNEJ W PROSZOWICACH, KPO-ONC, SOLO I: applicant SAMODZIELNY PUBLICZNY ZESPÓŁ OPIEKI ZDROWOTNEJ W PROSZOWICACH, project 'Zakup sprzętu medycznego oraz prace dostosowawczo-modernizacyjne niezbędne w podniesieniu jakości świadczonych usług w diagnostyce i leczeniu nowotworów w SP ZO' marked as supported (KPOD.07.02-IP.10-0120/24). [source](https://www.gov.pl/attachment/a70f214c-3f24-43e2-89f1-51fcf21bdbaa)  
  **Predicted** If a project number (KPOD.07.0x-IP.10-nnnn/24) is marked as supported on a Ministry of Health KPO ranking list, expect a call for tenders on TED with a medical CPV (33) that quotes the same number within 365 days. Window closes 2026-03-10.  
  **Happened** 2025-05-23, 74 days later: Samodzielny Publiczny Zespół Opieki Zdrowotnej w Proszowicach, Dostawa i montaż aparatury medycznej i wyposażenia oraz przebudowa pomieszczeń budynku głównego pod Pracownię Endoskopii, pod nową Pracownię Tomografii Komputerowej i RTG oraz Pracownię Mammografii i Densytometrii wraz z rozbudową i przebudową budynku pod utworzenie Pracowni Rezonansu Magnetycznego z towarzyszącą infrastrukturą zewnętrzną w formacie zaprojektuj i wybuduj.. [ted:333932-2025](https://ted.europa.eu/en/notice/-/detail/333932-2025)
- **Saw** 2025-03-10: Wojewódzkie Wielospecjalistyczne Centrum Onkologii i Traumatologii im. M. Kopernika w Łodzi, KPO-ONC, SOLO III: applicant Wojewódzkie Wielospecjalistyczne Centrum Onkologii i Traumatologii im. M. Kopernika w Łodzi, project 'Rozwój Onkologicznych Centrów Kompetencji w oparciu o innowacyjne techniki diagnostyczne i terapeutyczne' marked as supported (KPOD.07.02-IP.10-0081/24). [source](https://www.gov.pl/attachment/6c0b3a8f-f843-42b6-a8e6-e3d727c612a4)  
  **Predicted** If a project number (KPOD.07.0x-IP.10-nnnn/24) is marked as supported on a Ministry of Health KPO ranking list, expect a call for tenders on TED with a medical CPV (33) that quotes the same number within 365 days. Window closes 2026-03-10.  
  **Happened** 2025-04-14, 35 days later: Wojewódzkie Wielospecjalistyczne Centrum Onkologii i Traumatologii im. M. Kopernika w Łodzi, EZ.28.70.2025 Postępowanie o udzielenie zamówienia publicznego na dostawę mobilnego dyspensera do rozdozowywania radiofarmaceutyków dla Wojewódzkiego Wielospecjalistycznego Centrum Onkologii i Traumatologii im. M. Kopernika w Łodzi prowadzonego w trybie przetargu nieograniczonego o wartości powyżej 10 000 000 Euro.. [ted:241824-2025](https://ted.europa.eu/en/notice/-/detail/241824-2025)
- **Saw** 2025-03-10: SAMODZIELNY PUBLICZNY WOJ. SZPITAL ZESPOLONY W SZCZECINIE, KPO-ONC, SOLO II: applicant SAMODZIELNY PUBLICZNY WOJEWÓDZKI SZPITAL ZESPOLONY W SZCZECINIE, project 'Wzmocnienie kompetencji onkologicznych w Samodzielnym Publicznym Wojewódzkim Szpitalu Zespolonym w Szczecinie poprzez modernizację infrastruktury i zakup nowocz' marked as supported (KPOD.07.02-IP.10-0052/24). [source](https://www.gov.pl/attachment/0abc785b-6a9d-4453-abfd-fe45621bd4a3)  
  **Predicted** If a project number (KPOD.07.0x-IP.10-nnnn/24) is marked as supported on a Ministry of Health KPO ranking list, expect a call for tenders on TED with a medical CPV (33) that quotes the same number within 365 days. Window closes 2026-03-10.  
  **Happened** 2025-08-01, 144 days later: Samodzielny Publiczny Wojewódzki Szpital Zespolony w Szczecinie, Dostawa, instalacja i uruchomienie sprzętu diagnostycznego wraz z modernizacją pracowni RTG dla SPWSZ w Szczecinie w ramach przedsięwzięcia pn. „Wzmocnienie kompetencji onkologicznych w Samodzielnym Publicznym Wojewódzkim Szpitalu Zespolonym w Szczecinie poprzez modernizację infrastruktury i zakup nowoczesnej aparatury medycznej, umożliwiających wdrożenie zaawansowanych metod diagnostyki i .... [ted:505147-2025](https://ted.europa.eu/en/notice/-/detail/505147-2025)
- **Saw** 2025-03-10: Wojewódzki Szpital Specjalistyczny w Białej Podlaskiej, KPO-ONC, SOLO I: applicant Wojewódzki Szpital Specjalistyczny w Białej Podlaskiej, project 'Poprawa dostępności i jakości świadczeń medycznych w dziedzinie onkologii w Wojewódzkim Szpitalu Specjalistycznym w Białej Podlaskiej.' marked as supported (KPOD.07.02-IP.10-0113/24). [source](https://www.gov.pl/attachment/a70f214c-3f24-43e2-89f1-51fcf21bdbaa)  
  **Predicted** If a project number (KPOD.07.0x-IP.10-nnnn/24) is marked as supported on a Ministry of Health KPO ranking list, expect a call for tenders on TED with a medical CPV (33) that quotes the same number within 365 days. Window closes 2026-03-10.  
  **Happened** 2025-04-02, 23 days later: Wojewódzki Szpital Specjalistyczny w Białej Podlaskiej, Dostawa zestawów laparoskopowych, zestawów endoskopowych oraz zestawu histeroskopu, w podziale na 7 części.. [ted:210666-2025](https://ted.europa.eu/en/notice/-/detail/210666-2025)
- **Saw** 2025-03-10: Wojewódzki Szpital Specjalistyczny im. bł. księdza Jerzego Popiełuszki we Włocławku, KPO-ONC, SOLO I: applicant Wojewódzki Szpital Specjalistyczny im. bł. księdza Jerzego Popiełuszki we Włocławku, project 'Podniesienie jakości usług zdrowotnych oraz zwiększenie dostępu do usług medycznych w Wojewódzkim Szpitalu Specjalistycznym im. błogosławionego księdza Jerzego ' marked as support (KPOD.07.02-IP.10-0159/24). [source](https://www.gov.pl/attachment/a70f214c-3f24-43e2-89f1-51fcf21bdbaa)  
  **Predicted** If a project number (KPOD.07.0x-IP.10-nnnn/24) is marked as supported on a Ministry of Health KPO ranking list, expect a call for tenders on TED with a medical CPV (33) that quotes the same number within 365 days. Window closes 2026-03-10.  
  **Happened** 2025-11-05, 240 days later: WOJEWÓDZKI SZPITAL SPECJALISTYCZNY IM. BŁOGOSŁAWIONEGO KSIĘDZA JERZEGO POPIEŁUSZKI WE WŁOCŁAWKU, Dostawa sprzętu medycznego  i wyposażenia z Krajowego Planu Odbudowy  dla Wojewódzkiego Szpitala Specjalistycznego im. błogosławionego księdza Jerzego Popiełuszki we Włocławku - Część nr IV. [ted:731201-2025](https://ted.europa.eu/en/notice/-/detail/731201-2025)

Signals with no tender (false alarms): 2025-02-28 Samodzielny Publiczny Zes. Opieki Zdrowotnej we Włodawie (KPOD.07.08-IP.10-0099/24); 2025-02-28 NOVUM-MED Sp. z o.o. w Więcborku (KPOD.07.08-IP.10-0131/24); 2025-03-10 SZPITAL GŁOWNO GRUPA ZDROWIE SPÓŁKA Z OGRANICZONĄ ODPOWIEDZIALNOŚCIĄ (KPOD.07.02-IP.10-0218/24).
Tenders with no signal (misses): [ted:824744-2026](https://ted.europa.eu/en/notice/-/detail/824744-2026) 2026-11-27; [ted:825124-2026](https://ted.europa.eu/en/notice/-/detail/825124-2026) 2026-11-27; [ted:825130-2026](https://ted.europa.eu/en/notice/-/detail/825130-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

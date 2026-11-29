# PARTIAL: Poland: hospital on the Ministry of Health list of applicants for an angiograph grant (14 Aug 2024; National Programme of Cardiovascular Diseases) -> its own tender for an angiograph

**Idea.** Weeks before it names the winners, the Polish Ministry of Health publishes every applicant of a competition that pays hospitals to buy a named cardiology device (National Programme of Cardiovascular Diseases 2022-2032). An applicant that gets the grant has to tender for the device itself; the applicants list is the earliest public sign.
**Rule.** If a hospital is on the Ministry of Health list of applicants for an angiograph grant, expect its own call for tenders on TED (CPV 331) naming an angiograph within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Ministry of Health (gov.pl), device competitions of the National Programme of Cardiovascular Diseases: announcement of the list of applicants ('Ogłoszenie o liście Oferentów', PDF attachment)

**Verdict: PARTIAL.** fails: holds after the cut date (cut 2024-08-14: before 61% (53 of 87), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 94 in the file, 87 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 61%: 53 of 87 (95% interval 50% to 70%) |
| Baseline 1: same organisations, random days away from the signal's own window | 26% (organisation level; after the signal: 61%; n=87) |
| Baseline 2: matched organisations without the signal | 15% (108 control organisations) |
| Same organisations, same length of time just before the signal | 24% |
| Lift over random days | 2.32 (95% interval 1.57 to 3.42) |
| Lift over matched organisations | 3.85 (95% interval 2.31 to 6.41) |
| Lead time (signal to tender) | median 63.0 days; middle half 36.0 to 84.0; 79% at least 30 days ahead (n=53) |
| Real tenders in scope | 11636; caught 168 (1.4%); missed 11468 |
| Of those in Viran's dataset | 83 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 87 | 56% (49) | 1.0% (121 of 11636) | 2.92 |
| balanced | 365 | 87 | 61% (53) | 1.4% (168 of 11636) | 2.32 |
| wide | 730 | 87 | 86% (75) | 2.8% (331 of 11636) | 2.38 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 87 scoreable signals (need 30)
- PASS **hit rate**: 61%, 95% interval 50% to 70% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.32 (95% interval 1.57 to 3.42) over a baseline of 26%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.85 (95% interval 2.31 to 6.41) over a baseline of 15%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 63.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-08-14: before 61% (53 of 87), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 76. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (1.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-08-14: before 61% (53 of 87), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 94 organisations in the signals, 87 found as buyers in the corpus (86 exact name, 1 by name inside name, 0 by key words, 0 by national id); 7 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-08-14: Samodzielny Publiczny Zakład Opieki Zdrowotnej Ministerstwa Spraw Wewnętrznych I Administracji W Białymstoku Im. Mariana Zyndrama- Kościałkowskiego, on the Ministry of Health's public list of applicants for a grant to buy an angiograph (competition 2/NPCHUK/DL/2024, list entry no. 71). [source](https://www.gov.pl/attachment/7eb6d331-336f-4ff3-aba3-2e3629db7ff3)  
  **Predicted** If a hospital is on the Ministry of Health list of applicants for an angiograph grant, expect its own call for tenders on TED (CPV 331) naming an angiograph within 365 days. Window closes 2025-08-14.  
  **Happened** 2024-10-16, 63 days later: Samodzielny Publiczny Zakład Opieki Zdrowotnej Ministerstwa Spraw Wewnętrznych i Administracji w Białymstoku im. Mariana Zyndrama-Kościałkowskiego, Przetarg nieograniczony na dostawę angiografu jednopłaszczyznowego na potrzeby SP ZOZ MSWiA w Białymstoku im. Mariana Zyndrama–Kościałkowskiego. [ted:625156-2024](https://ted.europa.eu/en/notice/-/detail/625156-2024)
- **Saw** 2024-08-14: Specjalistyczny Szpital Im. E. Szczeklika W Tarnowie, on the Ministry of Health's public list of applicants for a grant to buy an angiograph (competition 2/NPCHUK/DL/2024, list entry no. 50). [source](https://www.gov.pl/attachment/7eb6d331-336f-4ff3-aba3-2e3629db7ff3)  
  **Predicted** If a hospital is on the Ministry of Health list of applicants for an angiograph grant, expect its own call for tenders on TED (CPV 331) naming an angiograph within 365 days. Window closes 2025-08-14.  
  **Happened** 2024-09-19, 36 days later: Specjalistyczny Szpital im. E. Szczeklika w Tarnowie, Dostawa angiografu jednopłaszczyznowego.. [ted:564694-2024](https://ted.europa.eu/en/notice/-/detail/564694-2024)
- **Saw** 2024-08-14: Samodzielny Publiczny Szpital Wojewódzki Im. Papieża Jana Pawła Ii W Zamościu, on the Ministry of Health's public list of applicants for a grant to buy an angiograph (competition 2/NPCHUK/DL/2024, list entry no. 56). [source](https://www.gov.pl/attachment/7eb6d331-336f-4ff3-aba3-2e3629db7ff3)  
  **Predicted** If a hospital is on the Ministry of Health list of applicants for an angiograph grant, expect its own call for tenders on TED (CPV 331) naming an angiograph within 365 days. Window closes 2025-08-14.  
  **Happened** 2024-11-06, 84 days later: Samodzielny Publiczny Szpital Wojewódzki im. Papieża Jana Pawła II w Zamościu, Dostawa angiografu jednopłaszczyznowego wraz z elektrofizjografem i adaptacją pomieszczeń Pracowni Hemodynamicznej.. [ted:674028-2024](https://ted.europa.eu/en/notice/-/detail/674028-2024)
- **Saw** 2024-08-14: Samodzielny Publiczny Zakład Opieki Zdrowotnej Centralny Szpital Kliniczny Uniwersytetu Medycznego W Łodzi, on the Ministry of Health's public list of applicants for a grant to buy an angiograph (competition 2/NPCHUK/DL/2024, list entry no. 12). [source](https://www.gov.pl/attachment/7eb6d331-336f-4ff3-aba3-2e3629db7ff3)  
  **Predicted** If a hospital is on the Ministry of Health list of applicants for an angiograph grant, expect its own call for tenders on TED (CPV 331) naming an angiograph within 365 days. Window closes 2025-08-14.  
  **Happened** 2024-08-28, 14 days later: SP ZOZ Centralny Szpital Kliniczny Uniwersytetu Medycznego w Łodzi, Dostawa Angiografu na potrzeby SOR-u w CKD 2 w Centralnym Szpitalu Klinicznym Uniwersytetu Medycznego w Łodzi. [ted:514906-2024](https://ted.europa.eu/en/notice/-/detail/514906-2024)
- **Saw** 2024-08-14: Samodzielny Publiczny Zakład Opieki Zdrowotnej Ministerstwa Spraw Wewnętrznych I Administracji W Łodzi, on the Ministry of Health's public list of applicants for a grant to buy an angiograph (competition 2/NPCHUK/DL/2024, list entry no. 63). [source](https://www.gov.pl/attachment/7eb6d331-336f-4ff3-aba3-2e3629db7ff3)  
  **Predicted** If a hospital is on the Ministry of Health list of applicants for an angiograph grant, expect its own call for tenders on TED (CPV 331) naming an angiograph within 365 days. Window closes 2025-08-14.  
  **Happened** 2024-11-18, 96 days later: Samodzielny Publiczny Zakład Opieki Zdrowotnej Ministerstwa Spraw Wewnętrznych i Administracji w Łodzi, Dostawa angiografu dwupłaszczyznowego. [ted:702100-2024](https://ted.europa.eu/en/notice/-/detail/702100-2024)

Signals with no tender (false alarms): 2024-08-14 Wojewódzki Szpital Specjalistyczny W Legnicy; 2024-08-14 Wojewódzki Specjalistyczny Szpital Im. Dr Wł. Biegańskiego, Łódź; 2024-08-14 Mazowiecki Szpital Specjalistyczny Spółka Z Ograniczoną Odpowiedzialnością, Radom.
Tenders with no signal (misses): [ted:825130-2026](https://ted.europa.eu/en/notice/-/detail/825130-2026) 2026-11-27; [ted:825196-2026](https://ted.europa.eu/en/notice/-/detail/825196-2026) 2026-11-27; [ted:825470-2026](https://ted.europa.eu/en/notice/-/detail/825470-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

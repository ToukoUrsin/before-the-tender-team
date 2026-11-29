# PROVEN: Contract end date as a date: the same object, close to the stated end (stricter: first 80 characters of the title must match)

**Idea.** An award notice says when the contract ends. The buyer has to re-tender before that date, unless the contract can be renewed.
**Rule.** If an award notice states the contract's end date and no renewal, expect the same buyer's new call in the same CPV group (first 4 digits) whose text contains the first 80 characters of the earlier notice's title between 6 months before and 2 months after that date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED award notices (eForms): contract start, duration or end date, and maximum number of renewals (fields BT-536, BT-36, BT-537, BT-58)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 104559 in the file, 60453 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 21%: 12625 of 60453 (95% interval 21% to 21%) |
| Baseline 1: same organisations, random days away from the signal's own window | 12% (organisation level; after the signal: 21%; n=59363) |
| Baseline 2: matched organisations without the signal | 0.1% (10173 control organisations) |
| Same organisations, same length of time just before the signal | 13% |
| Lift over random days | 1.78 (95% interval 1.73 to 1.83) |
| Lift over matched organisations | 395.78 (95% interval 279.66 to 560.12) |
| Lead time (signal to tender) | median 274.0 days; middle half 219.0 to 333.0; 99% at least 30 days ahead (n=12625) |
| Real tenders in scope | 841186; caught 19344 (2.3%); missed 821842 |
| Of those in Viran's dataset | 6576 in scope, 143 caught |

## What to tune: how far around the end date we look
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [-120, 30] | 64421 | 18% (11659) | 1.9% (15712 of 841186) | 2.20 |
| balanced | 60 | 60453 | 21% (12625) | 2.3% (19344 of 841186) | 1.78 |
| wide | [-365, 90] | 56455 | 23% (13215) | 2.9% (24081 of 841186) | 1.43 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 60453 scoreable signals (need 30)
- PASS **hit rate**: 21%, 95% interval 21% to 21% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.78 (95% interval 1.73 to 1.83) over a baseline of 12%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 395.78 (95% interval 279.66 to 560.12) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 1.3% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 274.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-04-24: before 22% (9280 of 42366), after 18% (3345 of 18087)

## Leakage
- Signals with any linked tender: 37488. Tender on or before the signal (and none after): 16344. Same procedure as the signal: 527. Share not ahead: 1.3%.
- Hits inside 7 days: 47 (0.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 104559.

## Out of time
- cut 2025-04-24: before 22% (9280 of 42366), after 18% (3345 of 18087). Holds.

## Organisations
- 19532 organisations in the signals, 19531 found as buyers in the corpus (19531 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-01-29: Skarb Państwa - Państwowe Gospodarstwo Leśne Lasy Państwowe Nadleśnictwo Przasnysz, Award notice: Wykonywanie usług z zakresu gospodarki leśnej na terenie Nadleśnictwa Przasnysz w roku 2024. Term 11 months, ends 2024-12-31; not stated.. [source](https://ted.europa.eu/en/notice/-/detail/58879-2024)  
  **Predicted** If an award notice states the contract's end date and no renewal, expect the same buyer's new call in the same CPV group (first 4 digits) whose text contains the first 80 characters of the earlier notice's title between 6 months before and 2 months after that date. Window closes 2025-03-01.  
  **Happened** 2024-10-29, 274 days later: Skarb Państwa - Państwowe Gospodarstwo Leśne Lasy Państwowe Nadleśnictwo Przasnysz, Wykonywanie usług z zakresu gospodarki leśnej na terenie Nadleśnictwa Przasnysz w roku 2025. [ted:657933-2024](https://ted.europa.eu/en/notice/-/detail/657933-2024)
- **Saw** 2024-07-11: Samodzielny Publiczny Wojewódzki Szpital Zespolony w Szczecinie, Award notice: Dostawa odczynników i materiałów kontrolnych wraz z dzierżawą analizatorów dla SPWSZ w Szczecinie. Term 24 months, ends 2026-07-30; not stated.. [source](https://ted.europa.eu/en/notice/-/detail/416139-2024)  
  **Predicted** If an award notice states the contract's end date and no renewal, expect the same buyer's new call in the same CPV group (first 4 digits) whose text contains the first 80 characters of the earlier notice's title between 6 months before and 2 months after that date. Window closes 2026-09-28.  
  **Happened** 2026-02-05, 574 days later: Samodzielny Publiczny Wojewódzki Szpital Zespolony w Szczecinie, Dostawa odczynników i materiałów kontrolnych wraz z dzierżawą analizatorów dla SPWSZ w Szczecinie. [ted:86080-2026](https://ted.europa.eu/en/notice/-/detail/86080-2026)
- **Saw** 2025-01-29: Związek Międzygminny "Czysty Region", Award notice: ODBIÓR ODPADÓW KOMUNALNYCH POCHODZĄCYCH OD WŁAŚCICIELI  NIERUCHOMOŚCI Z TERENU ZWIĄZKU MIĘDZYGMINNEGO „CZYSTY REGION” w . Term 12 months, ends 2025-12-31; not stated.. [source](https://ted.europa.eu/en/notice/-/detail/63435-2025)  
  **Predicted** If an award notice states the contract's end date and no renewal, expect the same buyer's new call in the same CPV group (first 4 digits) whose text contains the first 80 characters of the earlier notice's title between 6 months before and 2 months after that date. Window closes 2026-03-01.  
  **Happened** 2025-09-05, 219 days later: Związek Międzygminny "Czysty Region", ODBIÓR ODPADÓW KOMUNALNYCH POCHODZĄCYCH OD WŁAŚCICIELI NIERUCHOMOŚCI Z TERENU ZWIĄZKU MIĘDZYGMINNEGO „CZYSTY REGION” w obrębie Sektora Nr 5 – Kolonowskie - nieruchomości niezamieszkałe. [ted:579895-2025](https://ted.europa.eu/en/notice/-/detail/579895-2025)
- **Saw** 2025-03-17: 45 Wojskowy Oddział Gospodarczy, Award notice: Usługę polegającą na odbiorze nieczystości stałych komunalnych i przekazania ich do utylizacji lub zagospodarowania z ko. Term 12 months, ends 2025-12-31; not stated.. [source](https://ted.europa.eu/en/notice/-/detail/171039-2025)  
  **Predicted** If an award notice states the contract's end date and no renewal, expect the same buyer's new call in the same CPV group (first 4 digits) whose text contains the first 80 characters of the earlier notice's title between 6 months before and 2 months after that date. Window closes 2026-03-01.  
  **Happened** 2026-02-13, 333 days later: 45 Wojskowy Oddział Gospodarczy, Usługę polegającą na odbiorze nieczystości stałych komunalnych i przekazania ich do utylizacji lub zagospodarowania z kompleksów wojskowych administrowanych przez 45 WOG obsługiwanych przez Sekcje Obsługi Infrastruktury w miejscowości Krosno Odrzańskie, Sulechów, Nowogród Bobrzański, m. Szklarka - Skład Radnica. [ted:103774-2026](https://ted.europa.eu/en/notice/-/detail/103774-2026)
- **Saw** 2025-11-11: MESTNA OBČINA LJUBLJANA, Award notice: Nakup vozil za vzpostavitev brezemisijske linije v JPP MOL. Term 6 months, ends 2026-04-22; not stated.. [source](https://ted.europa.eu/en/notice/-/detail/746287-2025)  
  **Predicted** If an award notice states the contract's end date and no renewal, expect the same buyer's new call in the same CPV group (first 4 digits) whose text contains the first 80 characters of the earlier notice's title between 6 months before and 2 months after that date. Window closes 2026-06-21.  
  **Happened** 2026-04-01, 141 days later: MESTNA OBČINA LJUBLJANA, Nakup vozil za vzpostavitev brezemisijske linije v JPP MOL. [ted:222598-2026](https://ted.europa.eu/en/notice/-/detail/222598-2026)

Signals with no tender (false alarms): 2023-06-08 Eesti Energia AS; 2024-09-16 Scoala de Agenti de Politie '' VASILE LASCAR'' Campina; 2025-04-08 GIRONDE HABITAT.
Tenders with no signal (misses): [ted:824547-2026](https://ted.europa.eu/en/notice/-/detail/824547-2026) 2026-11-27; [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27; [ted:824552-2026](https://ted.europa.eu/en/notice/-/detail/824552-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

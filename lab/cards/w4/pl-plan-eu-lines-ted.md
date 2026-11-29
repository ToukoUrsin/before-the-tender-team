# PROVEN: Poland: above-threshold lines (2.x.x) of the yearly procurement plans, checked against TED

**Idea.** A line in the above-threshold part of a Polish buyer's plan is an EU-level tender that should appear on TED from the same buyer with the same object words.
**Rule.** If an above-threshold line (2.x.x) appears in a Polish buyer's procurement plan, expect a TED contract notice from the same buyer whose text holds the line's three rarest object words within 365 days of the day the line first appeared.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Plan postępowań o udzielenie zamówień (Pzp art. 23), Biuletyn Zamówień Publicznych on e-Zamówienia

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 31172 in the file, 28642 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 51%: 14713 of 28642 (95% interval 51% to 52%) |
| Baseline 1: same organisations, random days away from the signal's own window | 23% (organisation level; after the signal: 51%; n=26256) |
| Baseline 2: matched organisations without the signal | 2.4% (768 control organisations) |
| Same organisations, same length of time just before the signal | 29% |
| Lift over random days | 2.21 (95% interval 2.16 to 2.27) |
| Lift over matched organisations | 21.21 (95% interval 19.69 to 22.85) |
| Lead time (signal to tender) | median 66.0 days; middle half 16.0 to 185.0; 65% at least 30 days ahead (n=14713) |
| Real tenders in scope | 93677; caught 33314 (36%); missed 60363 |
| Of those in Viran's dataset | 564 in scope, 64 caught |

## What to tune: how long we wait for the TED notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 30860 | 33% (10094) | 19% (17508 of 93677) | 2.80 |
| balanced | 365 | 28642 | 51% (14713) | 36% (33314 of 93677) | 2.21 |
| wide | 540 | 21766 | 52% (11235) | 42% (39729 of 93677) | 1.74 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 28642 scoreable signals (need 30)
- PASS **hit rate**: 51%, 95% interval 51% to 52% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.21 (95% interval 2.16 to 2.27) over a baseline of 23%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 21.21 (95% interval 19.69 to 22.85) over a baseline of 2.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 66.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-04-17: before 47% (9487 of 20051), after 61% (5226 of 8591)

## Leakage
- Signals with any linked tender: 17086. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2046 (14%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-04-17: before 47% (9487 of 20051), after 61% (5226 of 8591). Holds.

## Organisations
- 4422 organisations in the signals, 4402 found as buyers in the corpus (1347 exact name, 104 by name inside name, 12 by key words, 2939 by national id); 20 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-14: Miasto Białystok, 2.3.15 | Rozbudowa Systemu ITS w celu usprawnienia mobilności miejskiej i promowania ruchu pieszego i rowerowego w ramach projektu: "Rozwój zrównoważonego trans. miejskiego w B-stok i miejskim obszarze funk." | planned start: II kwartał | in first plan version (2025/BZP 00030031/P/2.3.15). [source](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetTenderPlanFile?bzpNoticeNumber=2025%2FBZP%2000030031%2F01%2FP)  
  **Predicted** If an above-threshold line (2.x.x) appears in a Polish buyer's procurement plan, expect a TED contract notice from the same buyer whose text holds the line's three rarest object words within 365 days of the day the line first appeared. Window closes 2026-01-14.  
  **Happened** 2025-07-18, 185 days later: Miasto Białystok, Rozbudowa Systemu ITS w celu usprawnienia mobilności miejskiej i promowania ruchu pieszego i rowerowego wraz z wdrożeniem systemu pomiaru zajętości miejsc postojowych oraz miejsc dedykowanych osobom niepełnosprawnym w strefie płatnego parkowania w ramach projektu: „Rozwój zrównoważonego transportu miejskiego w Białymstoku  i miejskim obszarze funkcjonalnym”.. [ted:470475-2025](https://ted.europa.eu/en/notice/-/detail/470475-2025)
- **Saw** 2025-01-21: GMINA SĘDZISZÓW, 2.3.1 | Odbieranie i zagospodarowanie odpadów komunalnych od właścicieli nieruchomości zamieszkałych i niezamieszkałych z terenu gminy Sędziszów oraz z Punktu Selektywnej Zbiórki Odpadów Komunalnych | planned start: III/IV kwartał | in first plan version (2025/BZP 00053368/P/2.3.1). [source](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetTenderPlanFile?bzpNoticeNumber=2025%2FBZP%2000053368%2F01%2FP)  
  **Predicted** If an above-threshold line (2.x.x) appears in a Polish buyer's procurement plan, expect a TED contract notice from the same buyer whose text holds the line's three rarest object words within 365 days of the day the line first appeared. Window closes 2026-01-21.  
  **Happened** 2025-10-17, 269 days later: Gmina Sędziszów, „Odbieranie i zagospodarowanie odpadów komunalnych od właścicieli nieruchomości zamieszkałych i niezamieszkałych z terenu Gminy Sędziszów oraz z Punktu Selektywnej Zbiórki Odpadów Komunalnych”. [ted:686046-2025](https://ted.europa.eu/en/notice/-/detail/686046-2025)
- **Saw** 2025-05-27: Morska Służba Poszukiwania i Ratownictwa, 2.3.3 | Modernizacja 3 specjalistycznych ratowniczych jednostek pływających SAR-3000: Orkan, Pasat i Sztorm | planned start: II kwartał 2025 | added in plan update no 3 (2025/BZP 00128937/P/2.3.3). [source](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetTenderPlanFile?bzpNoticeNumber=2025%2FBZP%2000128937%2F03%2FP)  
  **Predicted** If an above-threshold line (2.x.x) appears in a Polish buyer's procurement plan, expect a TED contract notice from the same buyer whose text holds the line's three rarest object words within 365 days of the day the line first appeared. Window closes 2026-05-27.  
  **Happened** 2025-06-12, 16 days later: Morska Służba Poszukiwania i Ratownictwa, Modernizacja 3 specjalistycznych ratowniczych jednostek pływających SAR-3000: Orkan, Pasat i Sztorm. [ted:378819-2025](https://ted.europa.eu/en/notice/-/detail/378819-2025)
- **Saw** 2025-07-11: Ochotnicza Straż Pożarna w Księżpolu, 2.2.1 | Zapewnienie gotowości bojowej jednostki ochrony przeciwpożarowej włączonej do krajowego systemu ratowniczo-gaśniczego | planned start: III;IV kwartał | in first plan version (2025/BZP 00321458/P/2.2.1). [source](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetTenderPlanFile?bzpNoticeNumber=2025%2FBZP%2000321458%2F01%2FP)  
  **Predicted** If an above-threshold line (2.x.x) appears in a Polish buyer's procurement plan, expect a TED contract notice from the same buyer whose text holds the line's three rarest object words within 365 days of the day the line first appeared. Window closes 2026-07-11.  
  **Happened** 2025-07-15, 4 days later: Ochotnicza Straż Pożarna w Księżpolu, Zapewnienie gotowości bojowej jednostki ochrony przeciwpożarowej włączonej do krajowego systemu ratowniczo-gaśniczego. [ted:462270-2025](https://ted.europa.eu/en/notice/-/detail/462270-2025)
- **Saw** 2025-10-24: Komenda Wojewódzka Policji w Szczecinie, 2.3.20 | Badania osób zatrzymanych | planned start: I kwartał | added in plan update no 44 (2025/BZP 00095311/P/2.3.20). [source](https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetTenderPlanFile?bzpNoticeNumber=2025%2FBZP%2000095311%2F44%2FP)  
  **Predicted** If an above-threshold line (2.x.x) appears in a Polish buyer's procurement plan, expect a TED contract notice from the same buyer whose text holds the line's three rarest object words within 365 days of the day the line first appeared. Window closes 2026-10-24.  
  **Happened** 2025-12-29, 66 days later: Komenda Wojewódzka Policji w Szczecinie, Świadczenia usług medycznych obejmujących badanie osób zatrzymanych zlecanych przez:
KMP Szczecin- badania psychiatryczne
KPP Białogard
KPP Choszczno
KPP Drawsko Pomorskie
KPP Gryfice
KPP Gryfino
KPP Łobez
KPP Pyrzyce
KPP Świdwin. [ted:865194-2025](https://ted.europa.eu/en/notice/-/detail/865194-2025)

Signals with no tender (false alarms): 2025-01-01 Samodzielny Publiczny Wojewódzki Szpital Chirurgii Urazowej im. dr. Janusza Daaba w Piekarach Śląskich (2025/BZP 00000032/P/2.2.1); 2025-01-17 Gmina Baranów (2025/BZP 00043386/P/2.3.1); 2025-02-13 UNIWERSYTECKI SZPITAL KLINICZNY W BIAŁYMSTOKU (2025/BZP 00102969/P/2.2.36).
Tenders with no signal (misses): [ted:824547-2026](https://ted.europa.eu/en/notice/-/detail/824547-2026) 2026-11-27; [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27; [ted:824553-2026](https://ted.europa.eu/en/notice/-/detail/824553-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

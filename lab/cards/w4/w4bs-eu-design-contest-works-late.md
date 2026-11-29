# PARTIAL: EU: design contest for a named building, then the works call one to four years later

**Idea.** A design contest names a building; design and permits take a year or more, so the works call comes between year one and year four.
**Rule.** If a buyer publishes a design contest naming a building, expect a works call from the same buyer naming the same building between 365 and 1460 days later.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED notices (design contest notices; architectural service notices, CPV 712)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window))

| | |
|---|---|
| Signals | 4435 in the file, 1518 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 15%: 222 of 1518 (95% interval 13% to 16%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 0.7% (3455 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 21.19 (95% interval 11.46 to 39.19) |
| Lead time (signal to tender) | median 971.0 days; middle half 832.2 to 1168.0; 100% at least 30 days ahead (n=222) |
| Real tenders in scope | 89479; caught 2425 (2.7%); missed 87054 |
| Of those in Viran's dataset | 269 in scope, 6 caught |

## What to tune: which years after the contest we watch
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [730, 1095] | 2375 | 9.5% (226) | 1.0% (934 of 89479) | 1.38 |
| balanced | 1460 | 1518 | 15% (222) | 2.7% (2425 of 89479) | n/a |
| wide | [0, 1460] | 1518 | 15% (222) | 3.0% (2682 of 89479) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1518 scoreable signals (need 30)
- PASS **hit rate**: 15%, 95% interval 13% to 16% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **beats matched organisations without the signal**: lift 21.19 (95% interval 11.46 to 39.19) over a baseline of 0.7%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 2.3% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 971.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-05-17: before 15% (156 of 1062), after 14% (66 of 456)

## Leakage
- Signals with any linked tender: 666. Tender on or before the signal (and none after): 0. Same procedure as the signal: 19. Share not ahead: 2.3%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 4435.

## Out of time
- cut 2022-05-17: before 15% (156 of 1062), after 14% (66 of 456). Holds.

## Organisations
- 3155 organisations in the signals, 3155 found as buyers in the corpus (3155 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-04-02: Stadt Dingolfing, Nichtoffener interdisziplinärer Realisierungswettbewerb mit Ideenteil und vorgeschaltetem Auswahl-/Losverfahren "Parken am Herrenweiher", Stadt Dingolfing. [source](https://ted.europa.eu/en/notice/-/detail/168170-2021)  
  **Predicted** If a buyer publishes a design contest naming a building, expect a works call from the same buyer naming the same building between 365 and 1460 days later. Window closes 2025-04-01.  
  **Happened** 2024-12-17, 1355 days later: Stadt Dingolfing, Neubau Quartier Am Herrenweiher. [ted:772873-2024](https://ted.europa.eu/en/notice/-/detail/772873-2024)
- **Saw** 2021-09-08: Salzburg Museum GmbH, Standorterweiterung  Salzburg Museum Neue Residenz / „Belvedere Salzburg“. [source](https://ted.europa.eu/en/notice/-/detail/454702-2021)  
  **Predicted** If a buyer publishes a design contest naming a building, expect a works call from the same buyer naming the same building between 365 and 1460 days later. Window closes 2025-09-07.  
  **Happened** 2023-12-19, 832 days later: Land Salzburg, Amt der Salzburger Landesregierung, Land Salzburg / Generalunternehmerleistungen Neue Residenz Salzburg – Dach. [ted:769524-2023](https://ted.europa.eu/en/notice/-/detail/769524-2023)
- **Saw** 2022-04-05: Régie Immobilière de la Ville de Paris, Mission complète de maîtrise d'oeuvre relative à la construction neuve d'un ensemble immobilier lot 4 Zac Python-Duvernois, Paris 20è (logements, maison de santé, activités et parc de stationnement). [source](https://ted.europa.eu/en/notice/-/detail/178177-2022)  
  **Predicted** If a buyer publishes a design contest naming a building, expect a works call from the same buyer naming the same building between 365 and 1460 days later. Window closes 2026-04-04.  
  **Happened** 2024-03-07, 702 days later: Régie Immobilière de la Ville de Paris, Marché de travaux de curage, désamiantage et de déconstruction partielle du bâtiment A, situé 4-16 rue Joseph Python, 3 et 12 rue Henri Duvernois, sur le périmètre de la ZAC Python-Duvernois (lot 11), à Paris 20ème. [ted:141498-2024](https://ted.europa.eu/en/notice/-/detail/141498-2024)
- **Saw** 2022-09-16: MESTNA OBČINA KRŠKO, OSNOVNA ŠOLA DR. MIHAJLA ROSTOHARJA KRŠKO. [source](https://ted.europa.eu/en/notice/-/detail/507174-2022)  
  **Predicted** If a buyer publishes a design contest naming a building, expect a works call from the same buyer naming the same building between 365 and 1460 days later. Window closes 2026-09-15.  
  **Happened** 2025-11-21, 1162 days later: MESTNA OBČINA KRŠKO, Novogradnja OŠ dr. Mihajla Rostoharja Krško. [ted:773623-2025](https://ted.europa.eu/en/notice/-/detail/773623-2025)
- **Saw** 2022-09-23: Bundesimmobiliengesellschaft m.b.H. Unternehmensbereich Schulen, 5020  Salzburg Erentrudisstraße 4, Praxismittelschule der Pädagogischen Hochschule Salzburg, Sanierung und Erweiterung, Generalplanerleistungen. [source](https://ted.europa.eu/en/notice/-/detail/521363-2022)  
  **Predicted** If a buyer publishes a design contest naming a building, expect a works call from the same buyer naming the same building between 365 and 1460 days later. Window closes 2026-09-22.  
  **Happened** 2025-05-20, 970 days later: Bundesimmobiliengesellschaft m.b.H. Unternehmensbereich Schulen, 5020  Salzburg Erentrudisstraße 4, Praxismittelschule der Pädagogischen Hochschule Salzburg, Sanierung und Erweiterung, Lüftungstechnische Anlagen. [ted:322275-2025](https://ted.europa.eu/en/notice/-/detail/322275-2025)

Signals with no tender (false alarms): 2021-01-05 CHU de Nantes; 2021-08-30 Fraunhofer Gesellschaft zur Förderung der angewandten Forschung e.V.; 2022-04-26 ville de Sens.
Tenders with no signal (misses): [ted:824578-2026](https://ted.europa.eu/en/notice/-/detail/824578-2026) 2026-11-27; [ted:824646-2026](https://ted.europa.eu/en/notice/-/detail/824646-2026) 2026-11-27; [ted:824771-2026](https://ted.europa.eu/en/notice/-/detail/824771-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

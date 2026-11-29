# DEAD: Germany: design contest for a named building, then the works call

**Idea.** Same rule, one country.
**Rule.** If a buyer in Germany publishes a design contest naming a building, expect a works call from the same buyer naming the same building within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED notices (design contest notices; architectural service notices, CPV 712)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.26, interval 0.15 to 0.44, a lift of 1.5 is ruled out; almost never followed by a tender: 2.9% of 649, interval tops out at 4.5%

| | |
|---|---|
| Signals | 871 in the file, 649 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 2.9%: 19 of 649 (95% interval 1.9% to 4.5%) |
| Baseline 1: same organisations, random days away from the signal's own window | 11% (organisation level; after the signal: 2.9%; n=557) |
| Baseline 2: matched organisations without the signal | 0.2% (751 control organisations) |
| Same organisations, same length of time just before the signal | 3.3% |
| Lift over random days | 0.26 (95% interval 0.15 to 0.44) |
| Lift over matched organisations | 10.26 (95% interval 2.32 to 45.34) |
| Lead time (signal to tender) | median 438.0 days; middle half 356.0 to 608.0; 95% at least 30 days ahead (n=19) |
| Real tenders in scope | 46301; caught 116 (0.2%); missed 46185 |
| Of those in Viran's dataset | 40 in scope, 0 caught |

## What to tune: how long we wait for the works call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 758 | 2.2% (17) | 0.1% (52 of 46301) | 0.34 |
| balanced | 730 | 649 | 2.9% (19) | 0.2% (116 of 46301) | 0.26 |
| wide | 1095 | 492 | 9.6% (47) | 1.2% (547 of 46301) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 649 scoreable signals (need 30)
- FAIL **hit rate**: 2.9%, 95% interval 1.9% to 4.5% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.26 (95% interval 0.15 to 0.44) over a baseline of 11%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 10.26 (95% interval 2.32 to 45.34) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 2.3% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 438.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-08-25: before 2.0% (9 of 454), after 5.1% (10 of 195)

## Leakage
- Signals with any linked tender: 132. Tender on or before the signal (and none after): 0. Same procedure as the signal: 5. Share not ahead: 2.3%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 871.

## Out of time
- cut 2023-08-25: before 2.0% (9 of 454), after 5.1% (10 of 195). Holds.

## Organisations
- 679 organisations in the signals, 679 found as buyers in the corpus (679 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-02-15: ProPotsdam GmbH, Wohnungsneubau Slatan-Dudow-Straße - Gartenstadt Drewitz, Potsdam - Nichtoffener Realisierungswettbewerb gem. RPW 2013 und VgV (§ 74) mit vorgeschaltetem Teilnahmewettbewerb mit 15 Teilnehmern. [source](https://ted.europa.eu/en/notice/-/detail/82852-2022)  
  **Predicted** If a buyer in Germany publishes a design contest naming a building, expect a works call from the same buyer naming the same building within 730 days. Window closes 2024-02-15.  
  **Happened** 2023-12-21, 674 days later: ProPotsdam GmbH, Umbau Straßenraum Slatan-Dudow-Straße, Wolfgang-Staudte-Straße und Willy-A.-Kleinau-Weg Bauphase 1 bis 3 - Straßenbau, Beleuchtung, Entwässerung, TW, SW. [ted:775467-2023](https://ted.europa.eu/en/notice/-/detail/775467-2023)
- **Saw** 2022-12-23: Staatliches Bauamt Rosenheim, 88160E001 Neubau Bundesamt für Strahlenschutz in Neuherberg; Realisierungswettbewerb; Der Wettbewerb unterliegt den Regelungen der RPW 2013. [source](https://ted.europa.eu/en/notice/-/detail/715653-2022)  
  **Predicted** If a buyer in Germany publishes a design contest naming a building, expect a works call from the same buyer naming the same building within 730 days. Window closes 2024-12-22.  
  **Happened** 2024-03-05, 438 days later: Staatliches Bauamt Rosenheim, Erdarbeiten. [ted:135502-2024](https://ted.europa.eu/en/notice/-/detail/135502-2024)
- **Saw** 2023-05-02: Dortmunder Stadtentwicklungsgesellschaft mbH & Co.KG (DSG KG), Realisierungswettbewerb westl. Wellinghofer Str.. [source](https://ted.europa.eu/en/notice/-/detail/261197-2023)  
  **Predicted** If a buyer in Germany publishes a design contest naming a building, expect a works call from the same buyer naming the same building within 730 days. Window closes 2025-05-01.  
  **Happened** 2024-04-18, 352 days later: Dortmunder Stadtentwicklungsgesellschaft mbH & Co. KG, Wohnungsbau Stettiner Straße, Erdarbeiten. [ted:229125-2024](https://ted.europa.eu/en/notice/-/detail/229125-2024)
- **Saw** 2023-06-06: Investitionen für Beschäftigung (Investing for Employment) GmbH, Wettbewerbsrunden der Fazilität IFB in Ägypten, Äthiopien, Côte d’Ivoire, Ghana, Ruanda, Senegal und Tunesien. [source](https://ted.europa.eu/en/notice/-/detail/336034-2023)  
  **Predicted** If a buyer in Germany publishes a design contest naming a building, expect a works call from the same buyer naming the same building within 730 days. Window closes 2025-06-05.  
  **Happened** 2025-02-03, 608 days later: Investitionen für Beschäftigung (Investing for Employment) GmbH - Fazilität Investitionen für Beschäftigung, Wettbewerbsrunden der IFB in Ghana, Marokko, Ruanda und Senegal, mit Fokus auf Arbeitsplätze und den Zugang zu sozialen Sicherungsleistungen. [ted:71998-2025](https://ted.europa.eu/en/notice/-/detail/71998-2025)
- **Saw** 2023-10-03: GWG Städtische Wohnungsgesellschaft München mbH, Nichtoffener Realisierungswettbewerb Neufreimann WA 4 Wohnungsneubau mit Kindertagesstätte und Tiefgarage und Freianlagen-0355_RPW hla. [source](https://ted.europa.eu/en/notice/-/detail/593346-2023)  
  **Predicted** If a buyer in Germany publishes a design contest naming a building, expect a works call from the same buyer naming the same building within 730 days. Window closes 2025-10-02.  
  **Happened** 2023-11-27, 55 days later: GWG Städtische Wohnungsgesellschaft München mbH, Aufzug, kep. [ted:719247-2023](https://ted.europa.eu/en/notice/-/detail/719247-2023)

Signals with no tender (false alarms): 2021-01-08 Stuttgarter Straßenbahnen AG (im Einvernehmen mit LHS Stuttgart); 2022-02-15 Hamburger Hochbahn AG; 2023-06-07 Investitionen für Beschäftigung (Investing for Employment) GmbH.
Tenders with no signal (misses): [ted:824792-2026](https://ted.europa.eu/en/notice/-/detail/824792-2026) 2026-11-27; [ted:824822-2026](https://ted.europa.eu/en/notice/-/detail/824822-2026) 2026-11-27; [ted:825157-2026](https://ted.europa.eu/en/notice/-/detail/825157-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

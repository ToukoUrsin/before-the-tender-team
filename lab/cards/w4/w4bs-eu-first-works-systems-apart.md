# PROVEN: EU: first works call for a named building without installation lots, then the building-systems call

**Idea.** When the first works procedure for a named building carries no building installation lot, the heating, ventilation, plumbing and electrical lots are tendered apart, later.
**Rule.** If a buyer publishes the first works call naming a building and that procedure has no building installation lot (CPV 453), expect a separate later call for building installation work (CPV 453) from the same buyer naming the same building within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED notices (first works call for a building named earlier in a design contest or architect call)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 2464 in the file, 1839 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 16%: 286 of 1839 (95% interval 14% to 17%) |
| Baseline 1: same organisations, random days away from the signal's own window | 3.0% (organisation level; after the signal: 16%; n=1839) |
| Baseline 2: matched organisations without the signal | 0.4% (1967 control organisations) |
| Same organisations, same length of time just before the signal | 0.9% |
| Lift over random days | 5.17 (95% interval 3.91 to 6.84) |
| Lift over matched organisations | 35.37 (95% interval 17.65 to 70.90) |
| Lead time (signal to tender) | median 156.5 days; middle half 56.2 to 241.0; 87% at least 30 days ahead (n=286) |
| Real tenders in scope | 23620; caught 1041 (4.4%); missed 22579 |
| Of those in Viran's dataset | 64 in scope, 0 caught |

## What to tune: how long after the first works call we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 2133 | 9.7% (206) | 2.2% (524 of 23620) | 3.78 |
| balanced | 365 | 1839 | 16% (286) | 4.4% (1041 of 23620) | 5.17 |
| wide | 730 | 1253 | 21% (261) | 6.8% (1604 of 23620) | 8.46 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1839 scoreable signals (need 30)
- PASS **hit rate**: 16%, 95% interval 14% to 17% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 5.17 (95% interval 3.91 to 6.84) over a baseline of 3.0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 35.37 (95% interval 17.65 to 70.90) over a baseline of 0.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 156.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-12-17: before 16% (201 of 1288), after 15% (85 of 551)

## Leakage
- Signals with any linked tender: 452. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 15 (5.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 2464.

## Out of time
- cut 2024-12-17: before 16% (201 of 1288), after 15% (85 of 551). Holds.

## Organisations
- 1425 organisations in the signals, 1425 found as buyers in the corpus (1425 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-09-24: ARE Austrian Real Estate GmbH. vertreten durch die Bundesimmobiliengesellschaft m.b.H., 7000 Eisenstadt, Neusiedler Straße 84, Neubau, Einsatztrainingszentrum Eisenstadt, Baumeisterarbeiten. [source](https://ted.europa.eu/en/notice/-/detail/480601-2021)  
  **Predicted** If a buyer publishes the first works call naming a building and that procedure has no building installation lot (CPV 453), expect a separate later call for building installation work (CPV 453) from the same buyer naming the same building within 365 days. Window closes 2022-09-24.  
  **Happened** 2021-10-13, 19 days later: ARE Austrian Real Estate GmbH. vertreten durch die Bundesimmobiliengesellschaft m.b.H., 7000 Eisenstadt, Neusiedler Straße 84, Neubau, Einsatztrainingszentrum Eisenstadt, HKLS-, MSR-, wärmedämmungs- und brandschutztechnische Arbeiten. [ted:517921-2021](https://ted.europa.eu/en/notice/-/detail/517921-2021)
- **Saw** 2023-05-12: SBH | Schulbau Hamburg, Schadstoffsanierung, Hebebrandstraße 1. [source](https://ted.europa.eu/en/notice/-/detail/284312-2023)  
  **Predicted** If a buyer publishes the first works call naming a building and that procedure has no building installation lot (CPV 453), expect a separate later call for building installation work (CPV 453) from the same buyer naming the same building within 365 days. Window closes 2024-05-11.  
  **Happened** 2023-10-13, 154 days later: SBH | Schulbau Hamburg, Elektro, Hebebrandstraße 1. [ted:619002-2023](https://ted.europa.eu/en/notice/-/detail/619002-2023)
- **Saw** 2023-12-26: Stadt Nürnberg - Hochbauamt, Zeppelinstraße 10, Lernort Zeppelinfeld, Bautafel. [source](https://ted.europa.eu/en/notice/-/detail/788578-2023)  
  **Predicted** If a buyer publishes the first works call naming a building and that procedure has no building installation lot (CPV 453), expect a separate later call for building installation work (CPV 453) from the same buyer naming the same building within 365 days. Window closes 2024-12-25.  
  **Happened** 2024-08-23, 241 days later: Stadt Nürnberg Hochbauamt, Zeppelinstraße, Lernort Zeppelinfeld - ehemaliger Bahnhof Dutzendteich - 2_1_107 Zimmerer und Dachdeckerarbeiten. [ted:507948-2024](https://ted.europa.eu/en/notice/-/detail/507948-2024)
- **Saw** 2024-09-20: GMH | Gebäudemanagement Hamburg GmbH, GaLa-Bau, Heubergredder 38. [source](https://ted.europa.eu/en/notice/-/detail/568126-2024)  
  **Predicted** If a buyer publishes the first works call naming a building and that procedure has no building installation lot (CPV 453), expect a separate later call for building installation work (CPV 453) from the same buyer naming the same building within 365 days. Window closes 2025-09-20.  
  **Happened** 2025-07-15, 298 days later: GMH | Gebäudemanagement Hamburg GmbH, Heubergredder 38 - Elektro. [ted:462277-2025](https://ted.europa.eu/en/notice/-/detail/462277-2025)
- **Saw** 2025-02-06: MINISTARSTVO PROSTORNOGA UREĐENJA, GRADITELJSTVA I DRŽAVNE IMOVINE, Izvođenje radova energetske obnove i ostalih radova koje je potrebno izvesti za funkcionalnost devet višestambenih zgrada u Ličko-senjskoj, Karlovačkoj, Sisačko-moslavačkoj i Zadarskoj županiji. [source](https://ted.europa.eu/en/notice/-/detail/80525-2025)  
  **Predicted** If a buyer publishes the first works call naming a building and that procedure has no building installation lot (CPV 453), expect a separate later call for building installation work (CPV 453) from the same buyer naming the same building within 365 days. Window closes 2026-02-06.  
  **Happened** 2025-04-03, 56 days later: MINISTARSTVO PROSTORNOGA UREĐENJA, GRADITELJSTVA I DRŽAVNE IMOVINE, Nabava izrade projektne dokumentacije s projektantskim nadzorom i izvođenje radova obnove potresom oštećenih višestambenih i stambeno – poslovnih zgrada u Zagrebu - Blok Medulić, POZIV 1. [ted:215714-2025](https://ted.europa.eu/en/notice/-/detail/215714-2025)

Signals with no tender (false alarms): 2021-06-25 Agentur für die Verfahren und die Aufsicht im Bereich öffentliche Bau- Dienstleistungs- und Lieferaufträge; 2022-10-28 Kölner Sportstätten GmbH; 2023-08-08 DB Netz AG (Bukr 16).
Tenders with no signal (misses): [ted:824566-2026](https://ted.europa.eu/en/notice/-/detail/824566-2026) 2026-11-27; [ted:824647-2026](https://ted.europa.eu/en/notice/-/detail/824647-2026) 2026-11-27; [ted:824705-2026](https://ted.europa.eu/en/notice/-/detail/824705-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

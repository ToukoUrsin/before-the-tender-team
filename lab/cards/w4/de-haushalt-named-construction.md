# PARTIAL: Germany: municipal budget plans that name a building measure (fire station, school, day-care centre, sports hall, town hall)

**Idea.** A German town or county budget plan lists each building measure by name (Neubau Rettungswache Bornheim, Sanierung Grundschule Oberndorf) with money per year; the works or planning call naming the same building follows.
**Rule.** If a German municipal or county budget plan names a building measure with money, expect a TED works or planning call from the same body naming the same building within 730 days of the day the plan was public.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Haushaltsplan / Investitionsprogramm PDFs on municipal websites and council information systems

**Verdict: PARTIAL.** fails: hit rate (7.3%, 95% interval 4.2% to 12% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.35 (95% interval 0.58 to 3.17) over a baseline of 6.5%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 222 in the file, 165 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 7.3%: 12 of 165 (95% interval 4.2% to 12%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.5% (organisation level; after the signal: 8.9%; n=123) |
| Baseline 2: matched organisations without the signal | 0.1% (150 control organisations) |
| Same organisations, same length of time just before the signal | 8.1% |
| Lift over random days | 1.35 (95% interval 0.58 to 3.17) |
| Lift over matched organisations | 17.86 (95% interval 1.62 to 196.39) |
| Lead time (signal to tender) | median 309.0 days; middle half 94.5 to 635.0; 83% at least 30 days ahead (n=12) |
| Real tenders in scope | 2224; caught 96 (4.3%); missed 2128 |
| Of those in Viran's dataset | 1 in scope, 0 caught |

## What to tune: how long we wait for the works or planning call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 217 | 5.1% (11) | 2.6% (59 of 2224) | 1.21 |
| balanced | 730 | 165 | 7.3% (12) | 4.3% (96 of 2224) | 1.35 |
| wide | 1095 | 90 | 8.9% (8) | 4.6% (103 of 2224) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 165 scoreable signals (need 30)
- FAIL **hit rate**: 7.3%, 95% interval 4.2% to 12% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.35 (95% interval 0.58 to 3.17) over a baseline of 6.5%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 17.86 (95% interval 1.62 to 196.39) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 309.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-12-11: before 6.7% (8 of 119), after 8.7% (4 of 46)

## Leakage
- Signals with any linked tender: 23. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 7. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-12-11: before 6.7% (8 of 119), after 8.7% (4 of 46). Holds.

## Organisations
- 48 organisations in the signals, 47 found as buyers in the corpus (46 exact name, 1 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-11-25: Landkreis Northeim, Haushaltsplan 2022 names a school measure: "Anbau Löns-Realschule Einbeck mit rd. 1.000.000 Euro." (p. 54). [source](https://www.landkreis-northeim.de/allris/wicket/resource/org.apache.wicket.Application/doc1132650.pdf#page=54)  
  **Predicted** If a German municipal or county budget plan names a building measure with money, expect a TED works or planning call from the same body naming the same building within 730 days of the day the plan was public. Window closes 2024-11-24.  
  **Happened** 2024-08-30, 644 days later: Landkreis Northeim, Goetheschule Einbeck - Neubau und Sanierung - Beratungsleistungen und Wirtschaftlichkeitsuntersuchung. [ted:520419-2024](https://ted.europa.eu/en/notice/-/detail/520419-2024)
- **Saw** 2023-05-30: Rhein-Sieg-Kreis, Haushaltsplan 2023 names a fire station measure: "Neubau Rettungswache Bornheim  3.000.000  -  2.500.000  9.800.000  -  -  129" (p. 69). [source](https://www.rhein-sieg-kreis.de/vv/ressourcen/medien/downloads/Dezernat_1/Amt_20_-_Amt_fuer_Finanzwesen/Haushaltsplan-Rhein-Sieg-Kreis-2023_2024.pdf#page=69)  
  **Predicted** If a German municipal or county budget plan names a building measure with money, expect a TED works or planning call from the same body naming the same building within 730 days of the day the plan was public. Window closes 2025-05-29.  
  **Happened** 2024-02-01, 247 days later: Rhein-Sieg-Kreis, Elektroarbeiten - Netzersatzanlage - Neubau Rettungswache Bornheim. [ted:67149-2024](https://ted.europa.eu/en/notice/-/detail/67149-2024)
- **Saw** 2023-05-30: Rhein-Sieg-Kreis, Haushaltsplan 2023 names a school measure: "Sanierung Berufskolleg Troisdorf  30.000  10.000  10.000  10.000" (p. 105). [source](https://www.rhein-sieg-kreis.de/vv/ressourcen/medien/downloads/Dezernat_1/Amt_20_-_Amt_fuer_Finanzwesen/Haushaltsplan-Rhein-Sieg-Kreis-2023_2024.pdf#page=105)  
  **Predicted** If a German municipal or county budget plan names a building measure with money, expect a TED works or planning call from the same body naming the same building within 730 days of the day the plan was public. Window closes 2025-05-29.  
  **Happened** 2023-06-26, 27 days later: Rhein-Sieg-Kreis, Der Landrat, Allgemeine Dienste und Zentrale Vergabestelle, Planungsleistungen Technische Gebäudeausrüstung (TGA)-Elektro (KG 440 + KG 450) - Brandschutzsanierung und WLAN-Ausbau Hauptgebäude Georg-Kerschensteiner-Berufskolleg in Troisdorf. [ted:381215-2023](https://ted.europa.eu/en/notice/-/detail/381215-2023)
- **Saw** 2023-07-26: Stadt Kaiserslautern, Haushaltsplan 2024 names a school measure: "Nach Abschluss des Neubaus der Grundschule Schillerschule wird eine ergänzende Neuausstattung mit Schulmobiliar (Schränke, Klassenmobiliar, Lehrerzimmer, Sekret" (p. 29). [source](https://www.kaiserslautern.de/mb/themen/finanzen/haushalt/muster_11_haushalt_2024.pdf#page=29)  
  **Predicted** If a German municipal or county budget plan names a building measure with money, expect a TED works or planning call from the same body naming the same building within 730 days of the day the plan was public. Window closes 2025-07-25.  
  **Happened** 2023-08-25, 30 days later: Stadtverwaltung Kaiserslautern - Stabstelle IV.1 Zentrale Vergabestelle, Neubau der Grundschule Schillerschule, Kaiserslautern, Estricharbeiten, DIN 18353 und Abdichtungsarbeiten, DIN 18 354. [ted:511539-2023](https://ted.europa.eu/en/notice/-/detail/511539-2023)
- **Saw** 2024-02-12: Stadt Helmstedt, Haushaltsplan 2024 names a school measure: "I21110245 Neubau Grundschule Pestalozzistraße  -5.000.000  -5.000.000  -5.000.000  -5.000.000  -5.000.000" (p. 145). [source](https://www.stadt-helmstedt.de/fileadmin/user_upload/01_Rathaus/Haushalt/Haushalt2024Entwurf/Haushalt_2024.pdf#page=145)  
  **Predicted** If a German municipal or county budget plan names a building measure with money, expect a TED works or planning call from the same body naming the same building within 730 days of the day the plan was public. Window closes 2026-02-11.  
  **Happened** 2025-11-05, 632 days later: Stadt Helmstedt, Planung und Neubau einer vierzügigen Grundschule an der Pestalozzistraße in Helmstedt. [ted:733631-2025](https://ted.europa.eu/en/notice/-/detail/733631-2025)

Signals with no tender (false alarms): 2022-12-15 Gemeinde Wachtendonk; 2024-07-11 Stadt Brandenburg an der Havel; 2024-07-09 Stadt Pattensen.
Tenders with no signal (misses): [ted:826654-2026](https://ted.europa.eu/en/notice/-/detail/826654-2026) 2026-11-27; [ted:826866-2026](https://ted.europa.eu/en/notice/-/detail/826866-2026) 2026-11-27; [ted:827550-2026](https://ted.europa.eu/en/notice/-/detail/827550-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

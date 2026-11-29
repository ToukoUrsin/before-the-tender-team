# PARTIAL: Germany: federal audit office report naming one building, structure or IT system to be replaced, renewed or completed

**Idea.** The German federal audit office publishes every report on its site. When a report names one federal building, lock, bridge or IT system that is unfit or late, the responsible buyer should tender that object.
**Rule.** If the German federal audit office (Bundesrechnungshof) publishes a report naming one federal building, structure or IT system that must be replaced, renewed or completed, the responsible buyer publishes a tender naming the same object within 730 days.
**Kind of demand.** not stated. **Join.** same organisation plus the rule. **Source.** Bundesrechnungshof report pages (bundesrechnungshof.de/berichte): all 959 reports dated 2021-01-01 to 2026-11-02 (1,481 report pages on the site in all, read from the site map)

**Verdict: PARTIAL.** fails: enough signals (21 scoreable signals (need 30)); fails: beats the same organisations on random days (lift 0.87 (95% interval 0.38 to 2.00) over a baseline of 39%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 10.71 (95% interval 0.99 to 115.44) over a baseline of 0.9%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2023-09-15: before 45% (5 of 11), after 20% (2 of 10))

| | |
|---|---|
| Signals | 31 in the file, 21 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 33%: 7 of 21 (95% interval 17% to 55%) |
| Baseline 1: same organisations, random days away from the signal's own window | 39% (organisation level; after the signal: 33%; n=18) |
| Baseline 2: matched organisations without the signal | 0.9% (53 control organisations) |
| Same organisations, same length of time just before the signal | 36% |
| Lift over random days | 0.87 (95% interval 0.38 to 2.00) |
| Lift over matched organisations | 10.71 (95% interval 0.99 to 115.44) |
| Lead time (signal to tender) | median 142.0 days; middle half 101.0 to 189.5; 100% at least 30 days ahead (n=7) |
| Real tenders in scope | 49166; caught 123 (0.2%); missed 49043 |
| Of those in Viran's dataset | 69 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 26 | 35% (9) | 0.1% (65 of 49166) | 1.56 |
| balanced | 730 | 21 | 33% (7) | 0.2% (123 of 49166) | 0.87 |
| wide | 1095 | 12 | 42% (5) | 0.3% (130 of 49166) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 21 scoreable signals (need 30)
- PASS **hit rate**: 33%, 95% interval 17% to 55% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.87 (95% interval 0.38 to 2.00) over a baseline of 39%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 10.71 (95% interval 0.99 to 115.44) over a baseline of 0.9%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 142.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-09-15: before 45% (5 of 11), after 20% (2 of 10)

## Leakage
- Signals with any linked tender: 11. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-09-15: before 45% (5 of 11), after 20% (2 of 10). Does not hold.

## Organisations
- 30 organisations in the signals, 30 found as buyers in the corpus (30 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-03-03: Stiftung Preußischer Kulturbesitz, New museum of 20th-century art, Berlin (Kulturforum) | Neubau eines Museums für die Kunst des 20. Jahrhunderts (Beratungsbericht an den Haushaltsausschuss des Deutschen Bundestages) (BRH-M20). [source](https://bundesrechnungshof.de/berichte/neubau-eines-museums-fuer-die-kunst-des-20-jahrhunderts)  
  **Predicted** If the German federal audit office (Bundesrechnungshof) publishes a report naming one federal building, structure or IT system that must be replaced, renewed or completed, the responsible buyer publishes a tender naming the same object within 730 days. Window closes 2023-03-03.  
  **Happened** 2021-07-23, 142 days later: Stiftung Preußischer Kulturbesitz, vertreten durch die Oberfinanzidirektion Karlsruhe Abteilung Bundesbau – Betriebsleitung, vertreten durch das Staatliche Hochbauamt Karlsruhe, Leistungen Inbetriebnahmemanagement und Technisches Monitoring. [ted:374567-2021](https://ted.europa.eu/en/notice/-/detail/374567-2021)
- **Saw** 2021-04-13: Stadt Hildesheim, New motorway junction on the A 7 near Hildesheim | Bund ignoriert Wirtschaftlichkeit und Verkehrssicherheit bei der Planung einer Autobahnanschlussstelle (Bemerkungen 2020 Nr. 27) (BRH-A7-HILDESHEIM). [source](https://bundesrechnungshof.de/berichte/bund-ignoriert-wirtschaftlichkeit-und-verkehrssicherheit-bei-der-planung-einer-autobahnanschlussstelle)  
  **Predicted** If the German federal audit office (Bundesrechnungshof) publishes a report naming one federal building, structure or IT system that must be replaced, renewed or completed, the responsible buyer publishes a tender naming the same object within 730 days. Window closes 2023-04-13.  
  **Happened** 2021-10-22, 192 days later: Stadt Hildesheim, A7 Neubau der AS Hildesheim-Nord, Baugrunderkundungen. [ted:535061-2021](https://ted.europa.eu/en/notice/-/detail/535061-2021)
- **Saw** 2023-09-15: Bundesrepublik Deutschland, vertreten durch das Bundesministerium des , Federal travel management system (TMS) | Aspekte der Digitalisierung und Nachhaltigkeit bei der Weiterentwicklung des Travel Management Systems des Bundes (Beratungsbericht an das Bundesministerium des Innern und für Heimat und an das Bundesministerium der Finanzen) (BRH-TMS). [source](https://bundesrechnungshof.de/berichte/aspekte-der-digitalisierung-und-nachhaltigkeit-bei-der-weiterentwicklung-des-travel-management-systems-des-bundes)  
  **Predicted** If the German federal audit office (Bundesrechnungshof) publishes a report naming one federal building, structure or IT system that must be replaced, renewed or completed, the responsible buyer publishes a tender naming the same object within 730 days. Window closes 2025-09-14.  
  **Happened** 2023-12-21, 97 days later: Bundesrepublik Deutschland, vertreten durch das Bundesministerium des Innern und für Heimat, vertreten durch das Beschaffungsamt des BMI, Software für das Travel Management des Bundes. [ted:775040-2023](https://ted.europa.eu/en/notice/-/detail/775040-2023)
- **Saw** 2023-12-07: Wasserstraßen-Neubauamt Magdeburg, Kachlet lock on the Danube (renewal of both chambers) | Erneuerung der Schleuse Kachlet zu spät und teuer – Schifffahrt auf Donau gefährdet (Bemerkungen 2023 Nr. 13) (BRH-KACHLET). [source](https://bundesrechnungshof.de/berichte/erneuerung-der-schleuse-kachlet-zu-spaet-und-teuer-schifffahrt-auf-donau-gefaehrdet)  
  **Predicted** If the German federal audit office (Bundesrechnungshof) publishes a report naming one federal building, structure or IT system that must be replaced, renewed or completed, the responsible buyer publishes a tender naming the same object within 730 days. Window closes 2025-12-06.  
  **Happened** 2024-06-11, 187 days later: Wasserstraßen- und Schifffahrtsamt Standort Regensburg, Schleuse Kachlet - Planung und Herstellung sowie Lieferung von Ersatztoren. [ted:345109-2024](https://ted.europa.eu/en/notice/-/detail/345109-2024)
- **Saw** 2024-04-12: Deutsche Bundesbank, Zentralbereich Beschaffungen, Bundesbank head office campus, Frankfurt | Baumaßnahmen für die Erweiterung der Zentrale der Deutschen Bundesbank in Frankfurt/Main zu einem Campus – Teil 1: Bedarfsplanung und Kosten (Abschließende Prüfungsmitteilung an die Deutsche Bundesbank) (BRH-BBK). [source](https://bundesrechnungshof.de/berichte/baumassnahmen-fuer-die-erweiterung-der-zentrale-der-deutschen-bundesbank-in-frankfurt/main-zu-einem-campus-teil-1-bedarfsplanung-und-kosten)  
  **Predicted** If the German federal audit office (Bundesrechnungshof) publishes a report naming one federal building, structure or IT system that must be replaced, renewed or completed, the responsible buyer publishes a tender naming the same object within 730 days. Window closes 2026-04-12.  
  **Happened** 2024-05-29, 47 days later: Deutsche Bundesbank, Zentralbereich Beschaffungen, Deutsche Bundesbank, Zentrale, Campus Ginnheim - Ankauf von Containern für die Baustelle. [ted:315945-2024](https://ted.europa.eu/en/notice/-/detail/315945-2024)

Signals with no tender (false alarms): 2021-04-13 BWI GmbH (BRH-BWK-KIS); 2023-10-09 Bundesanstalt Technisches Hilfswerk THW (BRH-THW-LOG); 2024-09-13 Stiftung Historische Museen Hamburg (BRH-HAFENMUSEUM).
Tenders with no signal (misses): [ted:824577-2026](https://ted.europa.eu/en/notice/-/detail/824577-2026) 2026-11-27; [ted:824640-2026](https://ted.europa.eu/en/notice/-/detail/824640-2026) 2026-11-27; [ted:824709-2026](https://ted.europa.eu/en/notice/-/detail/824709-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

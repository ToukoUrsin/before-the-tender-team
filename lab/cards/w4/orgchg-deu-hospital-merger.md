# PARTIAL: Germany: the Bundeskartellamt clears a hospital merger or take-over -> medical equipment call (CPV 33) from the merged body

**Idea.** A merged hospital group has to bring two sets of equipment, laboratories and IT into one; if that leads to buying, the merged body should publish medical equipment calls soon after the clearance.
**Rule.** If the Bundeskartellamt clears a merger or take-over of an acute hospital, expect a call for competition for medical equipment or supplies (CPV 33) on TED from the merged body within 730 days of the clearance.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Bundeskartellamt: yearly archive lists of all notified merger control proceedings (PDF)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.11 (95% interval 0.62 to 1.98) over a baseline of 42%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 0.74 (95% interval 0.46 to 1.21) over a baseline of 58%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2024-02-07: before 43% (10 of 23), after 40% (4 of 10))

| | |
|---|---|
| Signals | 54 in the file, 33 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 42%: 14 of 33 (95% interval 27% to 59%) |
| Baseline 1: same organisations, random days away from the signal's own window | 42% (organisation level; after the signal: 46%; n=28) |
| Baseline 2: matched organisations without the signal | 58% (70 control organisations) |
| Same organisations, same length of time just before the signal | 60% |
| Lift over random days | 1.11 (95% interval 0.62 to 1.98) |
| Lift over matched organisations | 0.74 (95% interval 0.46 to 1.21) |
| Lead time (signal to tender) | median 68.0 days; middle half 42.2 to 129.0; 79% at least 30 days ahead (n=14) |
| Real tenders in scope | 450; caught 189 (42%); missed 261 |
| Of those in Viran's dataset | 8 in scope, 4 caught |

## What to tune: how long after the clearance we wait for the medical equipment call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 39 | 36% (14) | 28% (125 of 450) | 1.03 |
| balanced | 730 | 33 | 42% (14) | 42% (189 of 450) | 1.11 |
| wide | 1095 | 19 | 42% (8) | 53% (238 of 450) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 33 scoreable signals (need 30)
- PASS **hit rate**: 42%, 95% interval 27% to 59% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.11 (95% interval 0.62 to 1.98) over a baseline of 42%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.74 (95% interval 0.46 to 1.21) over a baseline of 58%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 68.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-02-07: before 43% (10 of 23), after 40% (4 of 10)

## Leakage
- Signals with any linked tender: 18. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (14%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-02-07: before 43% (10 of 23), after 40% (4 of 10). Does not hold.

## Organisations
- 53 organisations in the signals, 40 found as buyers in the corpus (35 exact name, 3 by name inside name, 2 by key words, 0 by national id); 13 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-03-23: Klinikum Niederlausitz, Bundeskartellamt case B3-42/21, notified 25.02.2021, closed 23.03.2021 (Freigabe): Sana Kliniken AG, Ismaning (D); Anteilserwerb an der Klinikum Niederlausitz GmbH (D) (Gemeinschaftsunternehmen mit dem Landkreis Oberspreewald-Lausitz) (B3-42/21). [source](https://www.bundeskartellamt.de/SharedDocs/Publikation/DE/Archiv_Fuko_Listen/2021.pdf?__blob=publicationFile&v=4)  
  **Predicted** If the Bundeskartellamt clears a merger or take-over of an acute hospital, expect a call for competition for medical equipment or supplies (CPV 33) on TED from the merged body within 730 days of the clearance. Window closes 2023-03-23.  
  **Happened** 2021-10-15, 206 days later: Klinikum Esslingen GmbH, Lieferung von Visitenwagen und All-in-One-PC´s. [ted:522229-2021](https://ted.europa.eu/en/notice/-/detail/522229-2021)
- **Saw** 2021-06-07: Deutsches Herzzentrum Berlin, Bundeskartellamt case B3-67/21, notified 07.05.2021, closed 07.06.2021 (Freigabe): Charité-Universitätsmedizin Berlin, (Land Berlin); Erwerb des Krankenhausbetriebs der Deutschen Herzzentrum Berlin, Stiftung bR (DHZB), Berlin (B3-67/21). [source](https://www.bundeskartellamt.de/SharedDocs/Publikation/DE/Archiv_Fuko_Listen/2021.pdf?__blob=publicationFile&v=4)  
  **Predicted** If the Bundeskartellamt clears a merger or take-over of an acute hospital, expect a call for competition for medical equipment or supplies (CPV 33) on TED from the merged body within 730 days of the clearance. Window closes 2023-06-07.  
  **Happened** 2021-08-13, 67 days later: Deutsches Herzzentrum Berlin, DHZB - Beschaffung von erweitertem hämodynamischen Monitoring. [ted:411568-2021](https://ted.europa.eu/en/notice/-/detail/411568-2021)
- **Saw** 2023-11-15: Universitätsklinikum Halle (Saale) AöR, Bundeskartellamt case B3-104/23, notified 17.10.2023, closed 15.11.2023 (Freigabe): 1. Evangelisches Diakonissenhaus Berlin Teltow Lehnin; Erwerb des Vermögens der Diakoniewerk Halle; 2. Universitätsklinikum Halle A.ö.R., Halle/Saale; Erwerb einer Minderheitsbeteiligung an der sowie Mitkontrolle übe (B3-104/23). [source](https://www.bundeskartellamt.de/SharedDocs/Publikation/DE/Archiv_Fuko_Listen/2023.pdf?__blob=publicationFile&v=4)  
  **Predicted** If the Bundeskartellamt clears a merger or take-over of an acute hospital, expect a call for competition for medical equipment or supplies (CPV 33) on TED from the merged body within 730 days of the clearance. Window closes 2025-11-14.  
  **Happened** 2024-03-08, 114 days later: Universitätsklinikum Halle (Saale) AöR, Zahnärztlicher Simulationssaal. [ted:143282-2024](https://ted.europa.eu/en/notice/-/detail/143282-2024)
- **Saw** 2024-02-07: Friedrich-Ebert-Krankenhaus Neumünster GmbH, Bundeskartellamt case B3-30/24, notified 24.01.2024, closed 07.02.2024 (Freigabe): FEK - Friedrich-Ebert-Krankenhaus Neumünster / Klinikum Bad Bramstedt (akutmedizinischer Bereich) (Vermögenserwerb, Anteils- und Kontrollerwerb) (B3-30/24). [source](https://www.bundeskartellamt.de/SharedDocs/Publikation/DE/Archiv_Fuko_Listen/2024.pdf?__blob=publicationFile&v=7)  
  **Predicted** If the Bundeskartellamt clears a merger or take-over of an acute hospital, expect a call for competition for medical equipment or supplies (CPV 33) on TED from the merged body within 730 days of the clearance. Window closes 2026-02-06.  
  **Happened** 2024-03-19, 41 days later: EK-UNICO GmbH, Aufsaugende Inkontinenzprodukte. [ted:164846-2024](https://ted.europa.eu/en/notice/-/detail/164846-2024)
- **Saw** 2024-02-08: Universitätsklinikum Köln AöR, Bundeskartellamt case B3-29/24, notified 18.01.2024, closed 08.02.2024 (Freigabe): Universitätsklinikum Köln, AöR, Köln; Erwerb der restlichen 51% der Anteile an und alleiniger Kontrolle über die Evangelisches Klinikum Köln Weyertal GmbH, Köln (B3-29/24). [source](https://www.bundeskartellamt.de/SharedDocs/Publikation/DE/Archiv_Fuko_Listen/2024.pdf?__blob=publicationFile&v=7)  
  **Predicted** If the Bundeskartellamt clears a merger or take-over of an acute hospital, expect a call for competition for medical equipment or supplies (CPV 33) on TED from the merged body within 730 days of the clearance. Window closes 2026-02-07.  
  **Happened** 2024-02-12, 4 days later: EK-UNICO GmbH, Wirbelsäulenimplantate / Kyphoplastie. [ted:89462-2024](https://ted.europa.eu/en/notice/-/detail/89462-2024)

Signals with no tender (false alarms): 2021-09-23 DRK-Kliniken Nordhessen GGmbH (B3-121/21); 2023-03-21 St. Johannisstift Evangelisches Krankenhaus Paderborn GmbH (B3-37/23); 2023-12-19 Klinikum der Landeshauptstadt Stuttgart gKAöR (B3-110/23).
Tenders with no signal (misses): [ted:822035-2026](https://ted.europa.eu/en/notice/-/detail/822035-2026) 2026-11-26; [ted:808145-2026](https://ted.europa.eu/en/notice/-/detail/808145-2026) 2026-11-20; [ted:789290-2026](https://ted.europa.eu/en/notice/-/detail/789290-2026) 2026-11-12.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

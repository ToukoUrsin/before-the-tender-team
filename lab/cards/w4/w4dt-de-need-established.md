# PARTIAL: Germany: council paper establishes the need for a purchase (Bedarfsfeststellung) -> the tender

**Idea.** Some cities vote a formal statement of need before a purchase is tendered.
**Rule.** If a council paper of a German public body establishes the need for a named object (title word Bedarfsfeststellung, and no tender or purchase word), expect a competition notice of the same body naming that object within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** German council information systems (Ratsinformationssysteme) read through their open OParl interfaces, 41 public bodies

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.79 (95% interval 1.01 to 3.18) over a baseline of 17%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 110 in the file, 82 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 30%: 25 of 82 (95% interval 22% to 41%) |
| Baseline 1: same organisations, random days away from the signal's own window | 17% (organisation level; after the signal: 30%; n=82) |
| Baseline 2: matched organisations without the signal | 3.9% (26 control organisations) |
| Same organisations, same length of time just before the signal | 19% |
| Lift over random days | 1.79 (95% interval 1.01 to 3.18) |
| Lift over matched organisations | 6.89 (95% interval 2.42 to 19.64) |
| Lead time (signal to tender) | median 151.0 days; middle half 58.0 to 265.0; 88% at least 30 days ahead (n=25) |
| Real tenders in scope | 8477; caught 58 (0.7%); missed 8419 |
| Of those in Viran's dataset | 5 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 97 | 11% (11) | 0.2% (19 of 8477) | 1.49 |
| balanced | 365 | 82 | 30% (25) | 0.7% (58 of 8477) | 1.79 |
| wide | 540 | 73 | 36% (26) | 0.9% (75 of 8477) | 1.70 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 82 scoreable signals (need 30)
- PASS **hit rate**: 30%, 95% interval 22% to 41% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.79 (95% interval 1.01 to 3.18) over a baseline of 17%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 6.89 (95% interval 2.42 to 19.64) over a baseline of 3.9%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 151.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-08-29: before 33% (19 of 57), after 24% (6 of 25)

## Leakage
- Signals with any linked tender: 35. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (4.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-08-29: before 33% (19 of 57), after 24% (6 of 25). Holds.

## Organisations
- 6 organisations in the signals, 6 found as buyers in the corpus (6 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-05-25: Stadt Köln, Bedarfsfeststellungs- und Mittelfreigabebeschluss zum Stadtentwicklungskonzept Wirtschaft (KOELN:1319/2023). [source](https://ratsinformation.stadt-koeln.de/oparl/bodies/stadtverwaltung_koeln/papers/vo/114663)  
  **Predicted** If a council paper of a German public body establishes the need for a named object (title word Bedarfsfeststellung, and no tender or purchase word), expect a competition notice of the same body naming that object within 365 days. Window closes 2024-05-24.  
  **Happened** 2023-06-22, 28 days later: Stadt Köln - Amt für Recht, Vergabe und Versicherungen, Stadtentwicklungskonzept Wirtschaft für die Stadt Köln. [bkms:20232978](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=20232978)
- **Saw** 2023-10-24: Landeshauptstadt Düsseldorf, Klärwerk-Süd, Neubau Sozialgebäude (I-8030616003) - Bedarfsbeschluss - (DUESSELDORF:SEBD/034/2023). [source](http://ris-oparl.itk-rheinland.de/Oparl/bodies/0015/papers/vo/100730)  
  **Predicted** If a council paper of a German public body establishes the need for a named object (title word Bedarfsfeststellung, and no tender or purchase word), expect a competition notice of the same body naming that object within 365 days. Window closes 2024-10-23.  
  **Happened** 2024-07-15, 265 days later: Landeshauptstadt Düsseldorf, Der Oberbürgermeister, Stadtentwässerungsbetrieb, Leitungsumbau für Sozialgebäude sowie Erneuerung Tank- und Waschplatz auf dem Klärwerk Düsseldorf-Süd. [bkms:22400620](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=22400620)
- **Saw** 2024-04-29: Landeshauptstadt Düsseldorf, Deutsche Oper am Rhein - Opernhaus der Zukunft: Beschlussvorlage zur Herbeiführung eines Bedarfsbeschlusses für die Standortentscheidung auf dem Gelände der Messe GmbH Düsseldorf und Errichtung einer Interimsspielstätte (DUESSELDORF:KUA/064/2024). [source](http://ris-oparl.itk-rheinland.de/Oparl/bodies/0015/papers/vo/103198)  
  **Predicted** If a council paper of a German public body establishes the need for a named object (title word Bedarfsfeststellung, and no tender or purchase word), expect a competition notice of the same body naming that object within 365 days. Window closes 2025-04-29.  
  **Happened** 2024-06-26, 58 days later: Landeshauptstadt Düsseldorf, Der Oberbürgermeister, Amt für Recht, Vergabe und Versicherungen, Zentrale Vergabestelle, Wartung Inspizientenanlage Deutsche Oper am Rhein. [bkms:22299888](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=22299888)
- **Saw** 2024-05-28: Landeshauptstadt Düsseldorf, Kittelbach-Renaturierung Niederrheinstraße - Mündung (W-0002000000) - Bedarfsbeschluss - (DUESSELDORF:SEBD/015/2024). [source](http://ris-oparl.itk-rheinland.de/Oparl/bodies/0015/papers/vo/103209)  
  **Predicted** If a council paper of a German public body establishes the need for a named object (title word Bedarfsfeststellung, and no tender or purchase word), expect a competition notice of the same body naming that object within 365 days. Window closes 2025-05-28.  
  **Happened** 2025-04-16, 323 days later: Landeshauptstadt Düsseldorf, Der Oberbürgermeister, Stadtentwässerungsbetrieb, Leistungen nach HOAI Phasen 5ff. bezüglich der naturnahen Umgestaltung des Kittelbachs Düsseldorf. [bkms:23740514](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=23740514)
- **Saw** 2025-03-20: Landeshauptstadt Düsseldorf, Beschlussvorlage zur Herbeiführung eines Bedarfsbeschlusses für das Projekt "Planung und Errichtung einer Oberflächenabdichtung zur Sicherung der PFAS-Eintragsstelle Lager 61" (DUESSELDORF:AUS/016/2025). [source](http://ris-oparl.itk-rheinland.de/Oparl/bodies/0015/papers/vo/106709)  
  **Predicted** If a council paper of a German public body establishes the need for a named object (title word Bedarfsfeststellung, and no tender or purchase word), expect a competition notice of the same body naming that object within 365 days. Window closes 2026-03-20.  
  **Happened** 2025-08-18, 151 days later: Landeshauptstadt Düsseldorf, Der Oberbürgermeister, Amt für Recht, Vergabe und Versicherungen, Zentrale Vergabestelle, Planung Ingenieurbauwerk Oberflächenabdichtung. [ted:537684-2025](https://ted.europa.eu/en/notice/-/detail/537684-2025)

Signals with no tender (false alarms): 2025-03-13 Kreisstadt Bergheim (BERGHEIM:79/2025); 2025-09-04 Stadt Köln (KOELN:1432/2025); 2022-11-28 Stadt Köln (KOELN:3296/2022).
Tenders with no signal (misses): [ted:825513-2026](https://ted.europa.eu/en/notice/-/detail/825513-2026) 2026-11-27; [ted:827622-2026](https://ted.europa.eu/en/notice/-/detail/827622-2026) 2026-11-27; [bkms:26090870](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=26090870) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-04-09 to 2026-11-27; plus lab/corpus_extra/w4dt-de-national-notices.jsonl (470624 tenders). Thresholds: lab/bench.py, top of file.

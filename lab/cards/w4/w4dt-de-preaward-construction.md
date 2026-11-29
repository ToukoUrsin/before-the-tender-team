# PARTIAL: Germany: council paper before a purchase, sector construction -> the tender

**Idea.** Rules 1 and 2 together (tender authorised or purchase approved), only papers of sector construction.
**Rule.** If a council paper of a German public body authorises a tender or approves a purchase of a named object in sector construction, expect a competition notice of the same body naming that object within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** German council information systems (Ratsinformationssysteme) read through their open OParl interfaces, 41 public bodies

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.70 (95% interval 0.84 to 3.45) over a baseline of 12%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 112 in the file, 79 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 22%: 17 of 79 (95% interval 14% to 32%) |
| Baseline 1: same organisations, random days away from the signal's own window | 12% (organisation level; after the signal: 22%; n=79) |
| Baseline 2: matched organisations without the signal | 0.8% (111 control organisations) |
| Same organisations, same length of time just before the signal | 18% |
| Lift over random days | 1.70 (95% interval 0.84 to 3.45) |
| Lift over matched organisations | 15.91 (95% interval 2.38 to 106.53) |
| Lead time (signal to tender) | median 41.0 days; middle half 15.0 to 146.0; 59% at least 30 days ahead (n=17) |
| Real tenders in scope | 20181; caught 83 (0.4%); missed 20098 |
| Of those in Viran's dataset | 18 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 94 | 15% (14) | 0.2% (41 of 20181) | 2.01 |
| balanced | 365 | 79 | 22% (17) | 0.4% (83 of 20181) | 1.70 |
| wide | 540 | 72 | 22% (16) | 0.5% (108 of 20181) | 1.54 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 79 scoreable signals (need 30)
- PASS **hit rate**: 22%, 95% interval 14% to 32% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.70 (95% interval 0.84 to 3.45) over a baseline of 12%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 15.91 (95% interval 2.38 to 106.53) over a baseline of 0.8%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 41.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-07-02: before 22% (12 of 55), after 21% (5 of 24)

## Leakage
- Signals with any linked tender: 25. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (12%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-07-02: before 22% (12 of 55), after 21% (5 of 24). Holds.

## Organisations
- 27 organisations in the signals, 27 found as buyers in the corpus (27 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-04-26: Stadt Erftstadt, Wirtschaftsplan Immobilienwirtschaft 2021 Neubeschaffung Lastenaufzug für das Rathaus in Erftstadt-Liblar (ERFTSTADT:203/2022). [source](https://sdnetrim.kdvz-frechen.de/rim4490/vorgang/?__=UGhVM0hpd2NXNFdFcExjZUDhbIV5IedWqDitEAhMp2A)  
  **Predicted** If a council paper of a German public body authorises a tender or approves a purchase of a named object in sector construction, expect a competition notice of the same body naming that object within 365 days. Window closes 2023-04-26.  
  **Happened** 2022-05-11, 15 days later: Stadt Erftstadt, Rathaus Liblar Lastenaufzug. [bkms:17894798](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=17894798)
- **Saw** 2022-06-07: Stadt Bad Münstereifel, Neubau Feuerwehrgerätehaus Hohn Hier: Ausschreibung der Architektenleistung LP 4-9, Tragwerksplanung LP 1-6, Technische Gebäudeausrüstung ( TGA ) LP 1-9 (BAD-MUENSTEREIFEL:734-XI). [source](https://ratsinfo.bad-muenstereifel.de/vorgang/?__=UGhVM0hpd2NXNFdFcExjZdwFiVDinpHKDIrd4eT7mG0)  
  **Predicted** If a council paper of a German public body authorises a tender or approves a purchase of a named object in sector construction, expect a competition notice of the same body naming that object within 365 days. Window closes 2023-06-07.  
  **Happened** 2022-07-18, 41 days later: Stadt Bad Münstereifel, Tragwerksplanung - Neubau Feuerwehrgerätehaus Hohn. [bkms:18271454](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=18271454)
- **Saw** 2023-02-06: Landeshauptstadt Dresden, Veränderungen im Finanzhaushalt 2022 des Straßen- und Tiefbauamtes zur finanziellen Absicherung der Ausschreibung Blasewitzer-/Loschwitzer Straße (DRESDEN:V2017/23). [source](http://oparl.dresden.de/bodies/0001/papers/vo/24409)  
  **Predicted** If a council paper of a German public body authorises a tender or approves a purchase of a named object in sector construction, expect a competition notice of the same body naming that object within 365 days. Window closes 2024-02-06.  
  **Happened** 2023-02-12, 6 days later: Landeshauptstadt Dresden, Blasewitzer Straße_Loschwitzer Straße_Los 1 Straßen- und Gleisbau. [bkms:19475476](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=19475476)
- **Saw** 2023-05-09: Kreisstadt Bergheim, Erweiterung der Albert-Schweitzer-Schule Einleitung Verhandlungsverfahren mit Teilnahmewettbewerb zur Beauftragung eines Generalplaners (BERGHEIM:207/2023). [source](https://sdnetrim.kdvz-frechen.de/rim4800/vorgang/?__=UGhVM0hpd2NXNFdFcExjZfZJBowSVBpsMRpmwEIeS4c)  
  **Predicted** If a council paper of a German public body authorises a tender or approves a purchase of a named object in sector construction, expect a competition notice of the same body naming that object within 365 days. Window closes 2024-05-08.  
  **Happened** 2023-10-02, 146 days later: Kreisstadt Bergheim Der Bürgermeister, Erweiterung Albert-Schweitzer-Grundschule - Generalplaner. [ted:590914-2023](https://ted.europa.eu/en/notice/-/detail/590914-2023)
- **Saw** 2025-09-23: Stadt Bad Münstereifel, Sanierungs- und Entwicklungskonzept Grundschule Bad Münstereifel hier: Baufortschritt, Ausschreibung Fensteranlage (BAD-MUENSTEREIFEL:1345-XI/Z-5). [source](https://ratsinfo.bad-muenstereifel.de/vorgang/?__=UGhVM0hpd2NXNFdFcExjZdFv5-IAKr1cF-nf1e-FooM)  
  **Predicted** If a council paper of a German public body authorises a tender or approves a purchase of a named object in sector construction, expect a competition notice of the same body naming that object within 365 days. Window closes 2026-09-23.  
  **Happened** 2026-03-11, 169 days later: Stadt Bad Münstereifel, Grundschule Bad Münstereifel - Erneuerung Fensteranlage auf der Süd-Seite nach Denkmalschutzvorgaben. [bkms:25103924](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=25103924)

Signals with no tender (false alarms): 2024-10-01 Stadt Bad Kreuznach (BAD-KREUZNACH:24/286-1); 2022-08-22 Stadt Köln (KOELN:2208/2022); 2024-09-11 Kreisstadt Bergheim (BERGHEIM:303/2024).
Tenders with no signal (misses): [ted:824567-2026](https://ted.europa.eu/en/notice/-/detail/824567-2026) 2026-11-27; [ted:824811-2026](https://ted.europa.eu/en/notice/-/detail/824811-2026) 2026-11-27; [ted:825425-2026](https://ted.europa.eu/en/notice/-/detail/825425-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-04-09 to 2026-11-27; plus lab/corpus_extra/w4dt-de-national-notices.jsonl (470624 tenders). Thresholds: lab/bench.py, top of file.

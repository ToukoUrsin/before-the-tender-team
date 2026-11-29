# PROVEN: Germany: council paper before a purchase, sector transport -> the tender

**Idea.** Rules 1 and 2 together (tender authorised or purchase approved), only papers of sector transport.
**Rule.** If a council paper of a German public body authorises a tender or approves a purchase of a named object in sector transport, expect a competition notice of the same body naming that object within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** German council information systems (Ratsinformationssysteme) read through their open OParl interfaces, 41 public bodies

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 120 in the file, 98 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 21%: 21 of 98 (95% interval 14% to 31%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.4% (organisation level; after the signal: 21%; n=98) |
| Baseline 2: matched organisations without the signal | 0.4% (124 control organisations) |
| Same organisations, same length of time just before the signal | 8.7% |
| Lift over random days | 2.78 (95% interval 1.28 to 6.01) |
| Lift over matched organisations | 23.89 (95% interval 2.95 to 193.21) |
| Lead time (signal to tender) | median 82.0 days; middle half 28.0 to 220.0; 67% at least 30 days ahead (n=21) |
| Real tenders in scope | 14185; caught 31 (0.2%); missed 14154 |
| Of those in Viran's dataset | 8 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 113 | 11% (12) | 0.1% (18 of 14185) | 2.54 |
| balanced | 365 | 98 | 21% (21) | 0.2% (31 of 14185) | 2.78 |
| wide | 540 | 88 | 25% (22) | 0.2% (36 of 14185) | 2.14 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 98 scoreable signals (need 30)
- PASS **hit rate**: 21%, 95% interval 14% to 31% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.78 (95% interval 1.28 to 6.01) over a baseline of 7.4%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 23.89 (95% interval 2.95 to 193.21) over a baseline of 0.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 1 of 120 dates are estimates and the file does not say how late the real public day can be (limit 10%)
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 82.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-07-02: before 19% (13 of 69), after 28% (8 of 29)

## Leakage
- Signals with any linked tender: 30. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (4.8%). Signals dated by an archive copy or an estimate: 1. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-07-02: before 19% (13 of 69), after 28% (8 of 29). Holds.

## Organisations
- 30 organisations in the signals, 30 found as buyers in the corpus (30 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-10-13: Landeshauptstadt Dresden, Bereitstellung von Finanzmitteln des Ortschaftsrates Mobschatz für die Ersatzbeschaffung eines Fahrzeuges im Bauhof Mobschatz (DRESDEN:V-MB0102/22). [source](http://oparl.dresden.de/bodies/0001/papers/vo/24082)  
  **Predicted** If a council paper of a German public body authorises a tender or approves a purchase of a named object in sector transport, expect a competition notice of the same body naming that object within 365 days. Window closes 2023-10-13.  
  **Happened** 2022-11-10, 28 days later: Landeshauptstadt Dresden, 37_Gerätehaus Mobschatz_Los 12 - Fliesen. [bkms:18915328](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=18915328)
- **Saw** 2023-11-23: Stadt Köln, Make or Buy Konzept Baumpflege Beschaffung 6 Hubsteiger, 1 Lkw mit Ladekran, hier:Mitteilung über die Erhöhung der Investitionsauszahlungen (KOELN:3176/2023). [source](https://ratsinformation.stadt-koeln.de/oparl/bodies/stadtverwaltung_koeln/papers/vo/117693)  
  **Predicted** If a council paper of a German public body authorises a tender or approves a purchase of a named object in sector transport, expect a competition notice of the same body naming that object within 365 days. Window closes 2024-11-22.  
  **Happened** 2024-06-30, 220 days later: Stadt Köln - Amt für Recht, Vergabe und Versicherungen, Rahmenvertrag für die Anmietung von Hubsteiger auf Raupenfahrwerk. [bkms:22314182](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=22314182)
- **Saw** 2024-04-17: Stadt Bad Münstereifel, Kündigung der aktuellen Winterdienstverträge mit privaten Dienstleistern zum 30.04.2024; hier.: Gestaltung und Ausschreibung aktualisierter Winterdienstverträge (BAD-MUENSTEREIFEL:1313-XI). [source](https://ratsinfo.bad-muenstereifel.de/vorgang/?__=UGhVM0hpd2NXNFdFcExjZcqGmzqiS3OQe6C7iNj31wk)  
  **Predicted** If a council paper of a German public body authorises a tender or approves a purchase of a named object in sector transport, expect a competition notice of the same body naming that object within 365 days. Window closes 2025-04-17.  
  **Happened** 2024-07-08, 82 days later: Stadt Bad Münstereifel, Winterdienst maschinell 2024-2027 für die Stadt Bad Münstereifel. [ted:405498-2024](https://ted.europa.eu/en/notice/-/detail/405498-2024)
- **Saw** 2024-09-12: Kreisstadt Bergheim, Freigabe der wesentlichen Eckpunkte der Leistungsinhalte zur Beschaffung von zwei Pritschentransportern mit Doppelkabine und Dreiseitenkipper (BERGHEIM:302/2024). [source](https://sdnetrim.kdvz-frechen.de/rim4800/vorgang/?__=UGhVM0hpd2NXNFdFcExjZYSnScDWwxMiuRScCA5fKYk)  
  **Predicted** If a council paper of a German public body authorises a tender or approves a purchase of a named object in sector transport, expect a competition notice of the same body naming that object within 365 days. Window closes 2025-09-12.  
  **Happened** 2024-09-26, 14 days later: Kreisstadt Bergheim Der Bürgermeister, Beschaffung von zwei Doppelkabinen-Pritschenfahrzeugen mit Dreiseitenkipper. [bkms:22783248](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=22783248)
- **Saw** 2024-10-31: Stadt Jülich, überplanmäßige Bereitstellung von Mitteln im Haushalt 2024 für die Beschaffung von zwei TLF für die Feuerwehren in Mersch und Koslar (JUELICH:279/2024). [source](https://sdnetrim.kdvz-frechen.de/rim4240/vorgang/?__=UGhVM0hpd2NXNFdFcExjZUkTB3WwlHEy4_tUojF-9xg)  
  **Predicted** If a council paper of a German public body authorises a tender or approves a purchase of a named object in sector transport, expect a competition notice of the same body naming that object within 365 days. Window closes 2025-10-31.  
  **Happened** 2025-07-30, 272 days later: Stadt Jülich Vergabestelle, TLF Mersch-Pattern und Koslar. [ted:496850-2025](https://ted.europa.eu/en/notice/-/detail/496850-2025)

Signals with no tender (false alarms): 2022-05-04 Stadt Bad Kreuznach (BAD-KREUZNACH:22/147); 2022-11-15 Stadt Bad Münstereifel (BAD-MUENSTEREIFEL:889-XI); 2025-07-07 Stadt Freiburg im Breisgau (FREIBURG:G-25/141).
Tenders with no signal (misses): [ted:824811-2026](https://ted.europa.eu/en/notice/-/detail/824811-2026) 2026-11-27; [ted:825425-2026](https://ted.europa.eu/en/notice/-/detail/825425-2026) 2026-11-27; [ted:825486-2026](https://ted.europa.eu/en/notice/-/detail/825486-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-04-09 to 2026-11-27; plus lab/corpus_extra/w4dt-de-national-notices.jsonl (470624 tenders). Thresholds: lab/bench.py, top of file.

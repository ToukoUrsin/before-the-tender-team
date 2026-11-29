# PARTIAL: Germany: council paper approves a purchase -> EU-level tender only (TED)

**Idea.** Same signals as w4dt-de-purchase-approved, scored on TED alone.
**Rule.** If a council paper of a German public body approves a purchase of a named object, expect a TED competition notice of the same body naming that object within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** German council information systems (Ratsinformationssysteme) read through their open OParl interfaces, 41 public bodies

**Verdict: PARTIAL.** fails: hit rate (7.1%, 95% interval 4.9% to 10% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 2.24 (95% interval 1.13 to 4.43) over a baseline of 3.1%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 437 in the file, 352 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 7.1%: 25 of 352 (95% interval 4.9% to 10%) |
| Baseline 1: same organisations, random days away from the signal's own window | 3.1% (organisation level; after the signal: 7.1%; n=352) |
| Baseline 2: matched organisations without the signal | 0.5% (168 control organisations) |
| Same organisations, same length of time just before the signal | 3.4% |
| Lift over random days | 2.24 (95% interval 1.13 to 4.43) |
| Lift over matched organisations | 11.09 (95% interval 2.90 to 42.40) |
| Lead time (signal to tender) | median 136.0 days; middle half 65.0 to 203.0; 84% at least 30 days ahead (n=25) |
| Real tenders in scope | 9077; caught 37 (0.4%); missed 9040 |
| Of those in Viran's dataset | 18 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 412 | 3.6% (15) | 0.2% (18 of 9077) | 2.07 |
| balanced | 365 | 352 | 7.1% (25) | 0.4% (37 of 9077) | 2.24 |
| wide | 540 | 315 | 9.5% (30) | 0.4% (41 of 9077) | 2.39 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 352 scoreable signals (need 30)
- FAIL **hit rate**: 7.1%, 95% interval 4.9% to 10% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 2.24 (95% interval 1.13 to 4.43) over a baseline of 3.1%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 11.09 (95% interval 2.90 to 42.40) over a baseline of 0.5%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 3 of 437 dates are estimates and the file does not say how late the real public day can be (limit 10%)
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 136.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-09-17: before 7.3% (18 of 247), after 6.7% (7 of 105)

## Leakage
- Signals with any linked tender: 42. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (8.0%). Signals dated by an archive copy or an estimate: 3. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-09-17: before 7.3% (18 of 247), after 6.7% (7 of 105). Holds.

## Organisations
- 39 organisations in the signals, 39 found as buyers in the corpus (39 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-04-20: Stadt Münster, Beschaffung neuer Parkscheinautomaten (MUENSTER:V/0171/2023). [source](https://oparl.stadt-muenster.de/bodies/0001/papers/vo/2004052579)  
  **Predicted** If a council paper of a German public body approves a purchase of a named object, expect a TED competition notice of the same body naming that object within 365 days. Window closes 2024-04-19.  
  **Happened** 2023-11-09, 203 days later: Stadt Münster - Zentrale Rechtsdienstleistungen und Vergabemanagement, Parkraumbewirtschaftung 2024-2028. [ted:679676-2023](https://ted.europa.eu/en/notice/-/detail/679676-2023)
- **Saw** 2023-05-16: Landeshauptstadt Magdeburg, Erteilung einer Zustimmung zu Mehrausgaben für das Einzelvorhaben Beschaffung eines Abrollkipper-LKW mit alternativem Antrieb (E-Variante) (MAGDEBURG:DS0261/23). [source](https://ratsinfo.magdeburg.de/oparl/bodies/0001/papers/vo/241037)  
  **Predicted** If a council paper of a German public body approves a purchase of a named object, expect a TED competition notice of the same body naming that object within 365 days. Window closes 2024-05-15.  
  **Happened** 2023-06-13, 28 days later: Landeshauptstadt Magdeburg Eigenbetrieb Städtischer Abfallwirtschaftsbetrieb, Lieferung eines 27 t Abrollkipperfahrzeuges mit alternativ Antrieb. [ted:352047-2023](https://ted.europa.eu/en/notice/-/detail/352047-2023)
- **Saw** 2024-09-10: Stadt Köln, Bedarfsfeststellung über die Ersatzbeschaffung von Fahrzeugen und Geräten für das Amt für Verkehrsmanagement (KOELN:1547/2024). [source](https://ratsinformation.stadt-koeln.de/oparl/bodies/stadtverwaltung_koeln/papers/vo/121491)  
  **Predicted** If a council paper of a German public body approves a purchase of a named object, expect a TED competition notice of the same body naming that object within 365 days. Window closes 2025-09-10.  
  **Happened** 2025-01-24, 136 days later: AWB Abfallwirtschaftsbetriebe Köln GmbH Einkauf im Auftrag und auf Rechnung des Amtes für Verkehrsmanagement der Stadt Köln, 3 Beschilderungsfahrzeuge 7,49to für das Amt für Verkehrsmanagement der Stadt Köln. [ted:51725-2025](https://ted.europa.eu/en/notice/-/detail/51725-2025)
- **Saw** 2024-10-31: Stadt Jülich, überplanmäßige Bereitstellung von Mitteln im Haushalt 2024 für die Beschaffung von zwei TLF für die Feuerwehren in Mersch und Koslar (JUELICH:279/2024). [source](https://sdnetrim.kdvz-frechen.de/rim4240/vorgang/?__=UGhVM0hpd2NXNFdFcExjZUkTB3WwlHEy4_tUojF-9xg)  
  **Predicted** If a council paper of a German public body approves a purchase of a named object, expect a TED competition notice of the same body naming that object within 365 days. Window closes 2025-10-31.  
  **Happened** 2025-07-30, 272 days later: Stadt Jülich Vergabestelle, TLF Mersch-Pattern und Koslar. [ted:496850-2025](https://ted.europa.eu/en/notice/-/detail/496850-2025)
- **Saw** 2025-03-11: Landeshauptstadt Dresden, Finanzmittel für die Anschaffung von neuen Medien und einer Dokumentenkamera für die Bibliothek "Johannes Ludewig" Cossebaude (DRESDEN:V-CB0021/25). [source](http://oparl.dresden.de/bodies/0001/papers/vo/28389)  
  **Predicted** If a council paper of a German public body approves a purchase of a named object, expect a TED competition notice of the same body naming that object within 365 days. Window closes 2026-03-11.  
  **Happened** 2025-05-15, 65 days later: Landeshauptstadt Dresden, GB Umwelt und Klima, Recht und Ordnung, RB Zentrale Technische Dienstleistungen, Reinigungsdienstleistungen für 20 Bibliotheken der Landeshauptstadt Dresden. [ted:314422-2025](https://ted.europa.eu/en/notice/-/detail/314422-2025)

Signals with no tender (false alarms): 2023-06-27 Stadt Bad Kreuznach (BAD-KREUZNACH:23/298); 2025-11-03 Landeshauptstadt Dresden (DRESDEN:V-GP0040/25); 2024-07-02 Kolpingstadt Kerpen (KERPEN:290.24).
Tenders with no signal (misses): [ted:824567-2026](https://ted.europa.eu/en/notice/-/detail/824567-2026) 2026-11-27; [ted:824811-2026](https://ted.europa.eu/en/notice/-/detail/824811-2026) 2026-11-27; [ted:825425-2026](https://ted.europa.eu/en/notice/-/detail/825425-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

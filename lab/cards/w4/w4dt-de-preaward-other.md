# PROVEN: Germany: council paper before a purchase, sector other -> the tender

**Idea.** Rules 1 and 2 together (tender authorised or purchase approved), only papers of sector other.
**Rule.** If a council paper of a German public body authorises a tender or approves a purchase of a named object in sector other, expect a competition notice of the same body naming that object within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** German council information systems (Ratsinformationssysteme) read through their open OParl interfaces, 41 public bodies

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 407 in the file, 314 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 20%: 62 of 314 (95% interval 16% to 24%) |
| Baseline 1: same organisations, random days away from the signal's own window | 8.3% (organisation level; after the signal: 20%; n=314) |
| Baseline 2: matched organisations without the signal | 1.2% (162 control organisations) |
| Same organisations, same length of time just before the signal | 15% |
| Lift over random days | 2.34 (95% interval 1.53 to 3.58) |
| Lift over matched organisations | 14.53 (95% interval 5.54 to 38.14) |
| Lead time (signal to tender) | median 62.5 days; middle half 26.2 to 178.5; 69% at least 30 days ahead (n=62) |
| Real tenders in scope | 22837; caught 92 (0.4%); missed 22745 |
| Of those in Viran's dataset | 18 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 362 | 12% (45) | 0.3% (59 of 22837) | 3.05 |
| balanced | 365 | 314 | 20% (62) | 0.4% (92 of 22837) | 2.34 |
| wide | 540 | 282 | 22% (63) | 0.5% (114 of 22837) | 2.10 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 314 scoreable signals (need 30)
- PASS **hit rate**: 20%, 95% interval 16% to 24% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.34 (95% interval 1.53 to 3.58) over a baseline of 8.3%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 14.53 (95% interval 5.54 to 38.14) over a baseline of 1.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 3 of 407 dates are estimates and the file does not say how late the real public day can be (limit 10%)
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 62.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-11-13: before 18% (39 of 220), after 24% (23 of 94)

## Leakage
- Signals with any linked tender: 86. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 3 (4.8%). Signals dated by an archive copy or an estimate: 3. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-11-13: before 18% (39 of 220), after 24% (23 of 94). Holds.

## Organisations
- 40 organisations in the signals, 40 found as buyers in the corpus (40 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-09-13: Stadt Bad Münstereifel, Integriertes Stadtentwicklungs- und Handlungskonzept (ISEK) hier: A.15 Stadteingang Nord – Ausschreibung der Leistungsphasen (LP) 4-8 (BAD-MUENSTEREIFEL:366-XI/Z-4). [source](https://ratsinfo.bad-muenstereifel.de/vorgang/?__=UGhVM0hpd2NXNFdFcExjZRjz8J4oJLNRIg1je_DRQD8)  
  **Predicted** If a council paper of a German public body authorises a tender or approves a purchase of a named object in sector other, expect a competition notice of the same body naming that object within 365 days. Window closes 2023-09-13.  
  **Happened** 2023-06-25, 285 days later: Stadt Bad Münstereifel, Vergabe von Verkehrsanlagenplanung "Stadteingang Nord - Kölner Straße". [bkms:20245132](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=20245132)
- **Saw** 2024-05-14: Landeshauptstadt Dresden, Finanzmittel für die Anschaffung einer Rüttelplatte für den Bauhof Cossebaude (DRESDEN:V-CB0225/24). [source](http://oparl.dresden.de/bodies/0001/papers/vo/27005)  
  **Predicted** If a council paper of a German public body authorises a tender or approves a purchase of a named object in sector other, expect a competition notice of the same body naming that object within 365 days. Window closes 2025-05-14.  
  **Happened** 2024-10-29, 168 days later: Landeshauptstadt Dresden, B6 Cossebaude Los 4.5.2 Öffentliche Beleuchtung. [bkms:22933100](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=22933100)
- **Saw** 2024-06-06: Stadt Krefeld, EU-weite Vergabe der Beschaffung von Hygieneartikeln für alle städt. Kindertageseinrichtungen (KREFELD:6234/24 ). [source](https://ris.krefeld.de/vorgang/?__=UGhVM0hpd2NXNFdFcExjZfz4hSYYzzq31ykUAJpooN0)  
  **Predicted** If a council paper of a German public body authorises a tender or approves a purchase of a named object in sector other, expect a competition notice of the same body naming that object within 365 days. Window closes 2025-06-06.  
  **Happened** 2024-08-05, 60 days later: Stadt Krefeld, Beschaffung und Lieferung von Hygieneartikeln für alle städtischen Krefelder Kindertageseinrichtungen für den Zeitraum 01.01.2025 bis 31.12.2027, mit Option der Verlängerung um ein Jahr. [ted:468168-2024](https://ted.europa.eu/en/notice/-/detail/468168-2024)
- **Saw** 2025-03-19: Stadt Wesseling, Interimsgebäude Bildungspark Urfeld Hier: Freigabe des Vergabeverfahrens (WESSELING:41/2025). [source](https://ratsinfo.wesseling.de/vorgang/?__=UGhVM0hpd2NXNFdFcExjZQf-pPCubORmOMl4dBgtu_c)  
  **Predicted** If a council paper of a German public body authorises a tender or approves a purchase of a named object in sector other, expect a competition notice of the same body naming that object within 365 days. Window closes 2026-03-19.  
  **Happened** 2025-04-14, 26 days later: Stadt Wesseling, Neubau eines dauerhaften Grundschul-Interimsgebäudes am Bildungspark Urfeld mit Folgenutzung. [ted:239631-2025](https://ted.europa.eu/en/notice/-/detail/239631-2025)
- **Saw** 2025-05-06: Stadt Münster, Bedarfsfeststellung Ausschreibung Dolmetscherdienstleistungen (MUENSTER:V/0147/2025). [source](https://oparl.stadt-muenster.de/bodies/0001/papers/vo/2004054907)  
  **Predicted** If a council paper of a German public body authorises a tender or approves a purchase of a named object in sector other, expect a competition notice of the same body naming that object within 365 days. Window closes 2026-05-06.  
  **Happened** 2025-05-22, 16 days later: Stadt Münster - Zentrale Rechtsdienstleistungen und Vergabemanagement, Rahmenvereinbarung über Dolmetscherdienstleistungen für die Ämter und Einrichtungen der Stadt Münster. [ted:329163-2025](https://ted.europa.eu/en/notice/-/detail/329163-2025)

Signals with no tender (false alarms): 2023-09-05 Stadt Bad Münstereifel (BAD-MUENSTEREIFEL:1095-XI/Z-1); 2025-06-23 Stadt Rheda-Wiedenbrück (RHEDA-WIEDENBRUECK:V-156/2025); 2022-05-25 Landeshauptstadt Dresden (DRESDEN:V-BL00098/22).
Tenders with no signal (misses): [ted:824567-2026](https://ted.europa.eu/en/notice/-/detail/824567-2026) 2026-11-27; [ted:824811-2026](https://ted.europa.eu/en/notice/-/detail/824811-2026) 2026-11-27; [ted:825425-2026](https://ted.europa.eu/en/notice/-/detail/825425-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-04-09 to 2026-11-27; plus lab/corpus_extra/w4dt-de-national-notices.jsonl (470624 tenders). Thresholds: lab/bench.py, top of file.

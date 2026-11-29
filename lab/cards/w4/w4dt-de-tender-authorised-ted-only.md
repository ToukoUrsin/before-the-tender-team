# PROVEN: Germany: council paper authorises a tender -> EU-level tender only (TED)

**Idea.** Same signals as w4dt-de-tender-authorised, scored on TED alone to show what the national notice register adds.
**Rule.** If a council paper of a German public body authorises or prepares a tender for a named object, expect a TED competition notice of the same body naming that object within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** German council information systems (Ratsinformationssysteme) read through their open OParl interfaces, 41 public bodies

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 285 in the file, 239 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 15%: 35 of 239 (95% interval 11% to 20%) |
| Baseline 1: same organisations, random days away from the signal's own window | 5.7% (organisation level; after the signal: 15%; n=239) |
| Baseline 2: matched organisations without the signal | 0.7% (163 control organisations) |
| Same organisations, same length of time just before the signal | 6.7% |
| Lift over random days | 2.51 (95% interval 1.39 to 4.52) |
| Lift over matched organisations | 16.90 (95% interval 4.25 to 67.22) |
| Lead time (signal to tender) | median 60.0 days; middle half 28.0 to 145.5; 74% at least 30 days ahead (n=35) |
| Real tenders in scope | 8850; caught 66 (0.8%); missed 8784 |
| Of those in Viran's dataset | 18 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 273 | 9.2% (25) | 0.5% (46 of 8850) | 3.28 |
| balanced | 365 | 239 | 15% (35) | 0.8% (66 of 8850) | 2.51 |
| wide | 540 | 219 | 15% (33) | 0.9% (84 of 8850) | 2.14 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 239 scoreable signals (need 30)
- PASS **hit rate**: 15%, 95% interval 11% to 20% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.51 (95% interval 1.39 to 4.52) over a baseline of 5.7%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 16.90 (95% interval 4.25 to 67.22) over a baseline of 0.7%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 1 of 285 dates are estimates and the file does not say how late the real public day can be (limit 10%)
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 60.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-09-11: before 11% (18 of 167), after 24% (17 of 72)

## Leakage
- Signals with any linked tender: 45. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 3 (8.6%). Signals dated by an archive copy or an estimate: 1. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-09-11: before 11% (18 of 167), after 24% (17 of 72). Holds.

## Organisations
- 38 organisations in the signals, 38 found as buyers in the corpus (38 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-04-10: Stadt Gronau, Ausschreibung Trägerschaft OGS und ÜMI Zusätzlicher Finanzbedarf für den Haushalt 2024 Ansatzerhöhung im Produkt 03.01.01 (GRONAU:192/2024). [source](https://gronau.ratsinfomanagement.net/vorgang/?__=UGhVM0hpd2NXNFdFcExjZat8ZyubWITq5mB-WYqNjyg)  
  **Predicted** If a council paper of a German public body authorises or prepares a tender for a named object, expect a TED competition notice of the same body naming that object within 365 days. Window closes 2025-04-10.  
  **Happened** 2025-01-16, 281 days later: Stadt Gronau, Trägerschaft OGS (Buterlandschule, Eilermarkschule und Viktoriaschule). [ted:30875-2025](https://ted.europa.eu/en/notice/-/detail/30875-2025)
- **Saw** 2024-06-06: Stadt Krefeld, EU-weite Vergabe der Beschaffung von Hygieneartikeln für alle städt. Kindertageseinrichtungen (KREFELD:6234/24 ). [source](https://ris.krefeld.de/vorgang/?__=UGhVM0hpd2NXNFdFcExjZfz4hSYYzzq31ykUAJpooN0)  
  **Predicted** If a council paper of a German public body authorises or prepares a tender for a named object, expect a TED competition notice of the same body naming that object within 365 days. Window closes 2025-06-06.  
  **Happened** 2024-08-05, 60 days later: Stadt Krefeld, Beschaffung und Lieferung von Hygieneartikeln für alle städtischen Krefelder Kindertageseinrichtungen für den Zeitraum 01.01.2025 bis 31.12.2027, mit Option der Verlängerung um ein Jahr. [ted:468168-2024](https://ted.europa.eu/en/notice/-/detail/468168-2024)
- **Saw** 2025-03-19: Stadt Wesseling, Interimsgebäude Bildungspark Urfeld Hier: Freigabe des Vergabeverfahrens (WESSELING:41/2025). [source](https://ratsinfo.wesseling.de/vorgang/?__=UGhVM0hpd2NXNFdFcExjZQf-pPCubORmOMl4dBgtu_c)  
  **Predicted** If a council paper of a German public body authorises or prepares a tender for a named object, expect a TED competition notice of the same body naming that object within 365 days. Window closes 2026-03-19.  
  **Happened** 2025-04-14, 26 days later: Stadt Wesseling, Neubau eines dauerhaften Grundschul-Interimsgebäudes am Bildungspark Urfeld mit Folgenutzung. [ted:239631-2025](https://ted.europa.eu/en/notice/-/detail/239631-2025)
- **Saw** 2025-05-06: Stadt Münster, Bedarfsfeststellung Ausschreibung Dolmetscherdienstleistungen (MUENSTER:V/0147/2025). [source](https://oparl.stadt-muenster.de/bodies/0001/papers/vo/2004054907)  
  **Predicted** If a council paper of a German public body authorises or prepares a tender for a named object, expect a TED competition notice of the same body naming that object within 365 days. Window closes 2026-05-06.  
  **Happened** 2025-05-22, 16 days later: Stadt Münster - Zentrale Rechtsdienstleistungen und Vergabemanagement, Rahmenvereinbarung über Dolmetscherdienstleistungen für die Ämter und Einrichtungen der Stadt Münster. [ted:329163-2025](https://ted.europa.eu/en/notice/-/detail/329163-2025)
- **Saw** 2025-06-11: Stadt Münster, Beseitigung von tierischen Nebenprodukten in der Stadt Münster ab dem 01.03.2026 - Vergabe in einer EU-weiten Ausschreibung (MUENSTER:V/0195/2025). [source](https://oparl.stadt-muenster.de/bodies/0001/papers/vo/2004054998)  
  **Predicted** If a council paper of a German public body authorises or prepares a tender for a named object, expect a TED competition notice of the same body naming that object within 365 days. Window closes 2026-06-11.  
  **Happened** 2025-11-03, 145 days later: Stadt Münster - Zentrale Rechtsdienstleistungen und Vergabemanagement, Beseitigung tierischer Nebenprodukte in der Stadt Münster 2026 - 2030. [ted:723752-2025](https://ted.europa.eu/en/notice/-/detail/723752-2025)

Signals with no tender (false alarms): 2024-10-01 Stadt Bad Kreuznach (BAD-KREUZNACH:24/286-1); 2024-09-12 Kreisstadt Bergheim (BERGHEIM:302/2024); 2023-05-25 Stadt Krefeld (KREFELD:4732/23 ).
Tenders with no signal (misses): [ted:824567-2026](https://ted.europa.eu/en/notice/-/detail/824567-2026) 2026-11-27; [ted:824811-2026](https://ted.europa.eu/en/notice/-/detail/824811-2026) 2026-11-27; [ted:825425-2026](https://ted.europa.eu/en/notice/-/detail/825425-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

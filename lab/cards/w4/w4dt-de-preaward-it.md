# PARTIAL: Germany: council paper before a purchase, sector it -> the tender

**Idea.** Rules 1 and 2 together (tender authorised or purchase approved), only papers of sector it.
**Rule.** If a council paper of a German public body authorises a tender or approves a purchase of a named object in sector it, expect a competition notice of the same body naming that object within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** German council information systems (Ratsinformationssysteme) read through their open OParl interfaces, 41 public bodies

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 3.40 (95% interval 0.98 to 11.76) over a baseline of 7.4%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 43 in the file, 31 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 29%: 9 of 31 (95% interval 16% to 47%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.4% (organisation level; after the signal: 29%; n=31) |
| Baseline 2: matched organisations without the signal | 0.7% (66 control organisations) |
| Same organisations, same length of time just before the signal | 18% |
| Lift over random days | 3.40 (95% interval 0.98 to 11.76) |
| Lift over matched organisations | 13.57 (95% interval 1.26 to 146.26) |
| Lead time (signal to tender) | median 151.0 days; middle half 93.0 to 233.0; 89% at least 30 days ahead (n=9) |
| Real tenders in scope | 11035; caught 8 (0.1%); missed 11027 |
| Of those in Viran's dataset | 6 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 39 | 10% (4) | 0.1% (5 of 11035) | 3.55 |
| balanced | 365 | 31 | 29% (9) | 0.1% (8 of 11035) | 3.40 |
| wide | 540 | 25 | 24% (6) | 0.1% (8 of 11035) | 3.67 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 31 scoreable signals (need 30)
- PASS **hit rate**: 29%, 95% interval 16% to 47% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 3.40 (95% interval 0.98 to 11.76) over a baseline of 7.4%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 13.57 (95% interval 1.26 to 146.26) over a baseline of 0.7%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 151.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-06-20: before 29% (6 of 21), after 30% (3 of 10)

## Leakage
- Signals with any linked tender: 10. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (11%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-06-20: before 29% (6 of 21), after 30% (3 of 10). Holds.

## Organisations
- 14 organisations in the signals, 14 found as buyers in the corpus (14 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-07-18: Stadt Lahr, Mobilitätsnetzwerk Ortenau - Ausschreibung eins öffentlichen Fahrradverleihsystems als Bestandteil der in den Netzwerkkommunen geplanten Mobilitätsstationen (LAHR:132/2022). [source](https://lahr.ratsinfomanagement.net/vorgang/?__=UGhVM0hpd2NXNFdFcExjZeZgbZ7gdjhbMykSNwFnY40)  
  **Predicted** If a council paper of a German public body authorises a tender or approves a purchase of a named object in sector it, expect a competition notice of the same body naming that object within 365 days. Window closes 2023-07-18.  
  **Happened** 2022-12-16, 151 days later: Stadt Lahr, Einrichtung und Betrieb  eines öffentlichen Mietradsystems  in den Netzwerkkommunen des Mobilitätsnetzwerks Ortenau. [ted:702540-2022](https://ted.europa.eu/en/notice/-/detail/702540-2022)
- **Saw** 2022-12-19: Stadt Lahr, Beschaffung Aktiver Komponenten für die Netzwerksmodernisierung im Rathaus II Umstellung auf Glasfasertechnik (überplanmäßige Mittelumschichtung / Umwidmung im Haushaltsjahr 2022) (LAHR:251/2022). [source](https://lahr.ratsinfomanagement.net/vorgang/?__=UGhVM0hpd2NXNFdFcExjZfmQnsFUlQAZXnkjJrxOJt0)  
  **Predicted** If a council paper of a German public body authorises a tender or approves a purchase of a named object in sector it, expect a competition notice of the same body naming that object within 365 days. Window closes 2023-12-19.  
  **Happened** 2022-12-20, 1 days later: Stadt Lahr, Aktive Netzwerkskomponenten Rathausgebäude II. [bkms:19169216](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=19169216)
- **Saw** 2023-12-06: Stadt Krefeld, Rahmenvertrag digitale Schließanlagen zur Sicherung der Gebäudehüllen von städtischen Gebäuden (KREFELD:5607/23 ). [source](https://ris.krefeld.de/vorgang/?__=UGhVM0hpd2NXNFdFcExjZbS2-QJcv2efDLoCsz3sDSE)  
  **Predicted** If a council paper of a German public body authorises a tender or approves a purchase of a named object in sector it, expect a competition notice of the same body naming that object within 365 days. Window closes 2024-12-05.  
  **Happened** 2024-03-08, 93 days later: Stadt Krefeld - Zentrales Gebäudemanagement, Rahmenvereinbarung: Digitale Schließanlagen in div. Gebäuden der Stadt Krefeld (Laufzeit 2 Jahre + 1 Jahr Verlängerungsoption). [ted:143778-2024](https://ted.europa.eu/en/notice/-/detail/143778-2024)
- **Saw** 2025-10-02: Landeshauptstadt Dresden, Beschluss über die Umverteilung von Finanzmitteln aus dem Projekt GI.67990/0004 Festplatz Podemus an das Straßen- und Tiefbauamt für die Anschaffung und Montage von Dialogdisplays (DRESDEN:V-MB0040/25). [source](http://oparl.dresden.de/bodies/0001/papers/vo/28907)  
  **Predicted** If a council paper of a German public body authorises a tender or approves a purchase of a named object in sector it, expect a competition notice of the same body naming that object within 365 days. Window closes 2026-10-02.  
  **Happened** 2026-06-24, 265 days later: Landeshauptstadt Dresden, Kauf und Lieferung von fabrikneuen Solar-Dialogdisplays (Geschwindigkeitsanzeigetafeln). [bkms:25503362](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=25503362)
- **Saw** 2025-11-03: Landeshauptstadt Dresden, Beschluss zur Bereitstellung von Investitionsmitteln des Ortschaftsrates Gompitz 2025 für die Anschaffung und Montage von Dialogdisplays (Geschwindigkeitsanzeigetafeln) (DRESDEN:V-GP0040/25). [source](http://oparl.dresden.de/bodies/0001/papers/vo/29501)  
  **Predicted** If a council paper of a German public body authorises a tender or approves a purchase of a named object in sector it, expect a competition notice of the same body naming that object within 365 days. Window closes 2026-11-03.  
  **Happened** 2026-06-24, 233 days later: Landeshauptstadt Dresden, Kauf und Lieferung von fabrikneuen Solar-Dialogdisplays (Geschwindigkeitsanzeigetafeln). [bkms:25503362](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=25503362)

Signals with no tender (false alarms): 2022-04-26 Stadt Bad Münstereifel (BAD-MUENSTEREIFEL:690-XI); 2023-06-19 Stadt Bad Kreuznach (BAD-KREUZNACH:23/291); 2023-04-27 Stadt Castrop-Rauxel (CASTROP-RAUXEL:2023/110).
Tenders with no signal (misses): [ted:824811-2026](https://ted.europa.eu/en/notice/-/detail/824811-2026) 2026-11-27; [ted:825513-2026](https://ted.europa.eu/en/notice/-/detail/825513-2026) 2026-11-27; [ted:827746-2026](https://ted.europa.eu/en/notice/-/detail/827746-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-04-09 to 2026-11-27; plus lab/corpus_extra/w4dt-de-national-notices.jsonl (470624 tenders). Thresholds: lab/bench.py, top of file.

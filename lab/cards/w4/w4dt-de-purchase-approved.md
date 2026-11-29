# PROVEN: Germany: council paper approves a purchase or its budget -> the tender

**Idea.** Councils vote on purchases (vehicles, equipment, IT) and on the extra budget for them before the administration tenders.
**Rule.** If a council paper of a German public body approves a purchase of a named object (title words Beschaffung, Ersatzbeschaffung, Neubeschaffung, Anschaffung, Rahmenvertrag), expect a competition notice of the same body naming that object within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** German council information systems (Ratsinformationssysteme) read through their open OParl interfaces, 41 public bodies

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 437 in the file, 332 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 17%: 56 of 332 (95% interval 13% to 21%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.9% (organisation level; after the signal: 17%; n=332) |
| Baseline 2: matched organisations without the signal | 1.3% (158 control organisations) |
| Same organisations, same length of time just before the signal | 14% |
| Lift over random days | 2.41 (95% interval 1.53 to 3.80) |
| Lift over matched organisations | 11.53 (95% interval 4.64 to 28.66) |
| Lead time (signal to tender) | median 93.5 days; middle half 28.0 to 220.8; 71% at least 30 days ahead (n=56) |
| Real tenders in scope | 22234; caught 99 (0.4%); missed 22135 |
| Of those in Viran's dataset | 18 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 392 | 8.9% (35) | 0.2% (50 of 22234) | 2.38 |
| balanced | 365 | 332 | 17% (56) | 0.4% (99 of 22234) | 2.41 |
| wide | 540 | 295 | 18% (54) | 0.5% (110 of 22234) | 1.81 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 332 scoreable signals (need 30)
- PASS **hit rate**: 17%, 95% interval 13% to 21% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.41 (95% interval 1.53 to 3.80) over a baseline of 6.9%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 11.53 (95% interval 4.64 to 28.66) over a baseline of 1.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 3 of 437 dates are estimates and the file does not say how late the real public day can be (limit 10%)
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 93.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-09-26: before 18% (41 of 233), after 15% (15 of 99)

## Leakage
- Signals with any linked tender: 72. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (3.6%). Signals dated by an archive copy or an estimate: 3. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-09-26: before 18% (41 of 233), after 15% (15 of 99). Holds.

## Organisations
- 39 organisations in the signals, 39 found as buyers in the corpus (39 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-04-26: Stadt Erftstadt, Wirtschaftsplan Immobilienwirtschaft 2021 Neubeschaffung Lastenaufzug für das Rathaus in Erftstadt-Liblar (ERFTSTADT:203/2022). [source](https://sdnetrim.kdvz-frechen.de/rim4490/vorgang/?__=UGhVM0hpd2NXNFdFcExjZUDhbIV5IedWqDitEAhMp2A)  
  **Predicted** If a council paper of a German public body approves a purchase of a named object (title words Beschaffung, Ersatzbeschaffung, Neubeschaffung, Anschaffung, Rahmenvertrag), expect a competition notice of the same body naming that object within 365 days. Window closes 2023-04-26.  
  **Happened** 2022-05-11, 15 days later: Stadt Erftstadt, Rathaus Liblar Lastenaufzug. [bkms:17894798](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=17894798)
- **Saw** 2022-10-13: Landeshauptstadt Dresden, Bereitstellung von Finanzmitteln des Ortschaftsrates Mobschatz für die Ersatzbeschaffung eines Fahrzeuges im Bauhof Mobschatz (DRESDEN:V-MB0102/22). [source](http://oparl.dresden.de/bodies/0001/papers/vo/24082)  
  **Predicted** If a council paper of a German public body approves a purchase of a named object (title words Beschaffung, Ersatzbeschaffung, Neubeschaffung, Anschaffung, Rahmenvertrag), expect a competition notice of the same body naming that object within 365 days. Window closes 2023-10-13.  
  **Happened** 2022-11-10, 28 days later: Landeshauptstadt Dresden, 37_Gerätehaus Mobschatz_Los 16 - Bodenbelag. [bkms:18915324](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=18915324)
- **Saw** 2023-11-23: Stadt Köln, Make or Buy Konzept Baumpflege Beschaffung 6 Hubsteiger, 1 Lkw mit Ladekran, hier:Mitteilung über die Erhöhung der Investitionsauszahlungen (KOELN:3176/2023). [source](https://ratsinformation.stadt-koeln.de/oparl/bodies/stadtverwaltung_koeln/papers/vo/117693)  
  **Predicted** If a council paper of a German public body approves a purchase of a named object (title words Beschaffung, Ersatzbeschaffung, Neubeschaffung, Anschaffung, Rahmenvertrag), expect a competition notice of the same body naming that object within 365 days. Window closes 2024-11-22.  
  **Happened** 2024-06-30, 220 days later: Stadt Köln - Amt für Recht, Vergabe und Versicherungen, Rahmenvertrag für die Anmietung von Hubsteiger auf Raupenfahrwerk. [bkms:22314182](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=22314182)
- **Saw** 2023-12-06: Stadt Krefeld, Rahmenvertrag digitale Schließanlagen zur Sicherung der Gebäudehüllen von städtischen Gebäuden (KREFELD:5607/23 ). [source](https://ris.krefeld.de/vorgang/?__=UGhVM0hpd2NXNFdFcExjZbS2-QJcv2efDLoCsz3sDSE)  
  **Predicted** If a council paper of a German public body approves a purchase of a named object (title words Beschaffung, Ersatzbeschaffung, Neubeschaffung, Anschaffung, Rahmenvertrag), expect a competition notice of the same body naming that object within 365 days. Window closes 2024-12-05.  
  **Happened** 2024-03-08, 93 days later: Stadt Krefeld - Zentrales Gebäudemanagement, Rahmenvereinbarung: Digitale Schließanlagen in div. Gebäuden der Stadt Krefeld (Laufzeit 2 Jahre + 1 Jahr Verlängerungsoption). [ted:143778-2024](https://ted.europa.eu/en/notice/-/detail/143778-2024)
- **Saw** 2024-10-31: Stadt Jülich, überplanmäßige Bereitstellung von Mitteln im Haushalt 2024 für die Beschaffung von zwei TLF für die Feuerwehren in Mersch und Koslar (JUELICH:279/2024). [source](https://sdnetrim.kdvz-frechen.de/rim4240/vorgang/?__=UGhVM0hpd2NXNFdFcExjZUkTB3WwlHEy4_tUojF-9xg)  
  **Predicted** If a council paper of a German public body approves a purchase of a named object (title words Beschaffung, Ersatzbeschaffung, Neubeschaffung, Anschaffung, Rahmenvertrag), expect a competition notice of the same body naming that object within 365 days. Window closes 2025-10-31.  
  **Happened** 2025-07-30, 272 days later: Stadt Jülich Vergabestelle, TLF Mersch-Pattern und Koslar. [ted:496850-2025](https://ted.europa.eu/en/notice/-/detail/496850-2025)

Signals with no tender (false alarms): 2023-06-27 Stadt Bad Kreuznach (BAD-KREUZNACH:23/298); 2025-06-10 Landeshauptstadt Dresden (DRESDEN:V-CB0038/25); 2023-10-19 Stadt Jülich (JUELICH:273/2023).
Tenders with no signal (misses): [ted:824567-2026](https://ted.europa.eu/en/notice/-/detail/824567-2026) 2026-11-27; [ted:824811-2026](https://ted.europa.eu/en/notice/-/detail/824811-2026) 2026-11-27; [ted:825425-2026](https://ted.europa.eu/en/notice/-/detail/825425-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-04-09 to 2026-11-27; plus lab/corpus_extra/w4dt-de-national-notices.jsonl (470624 tenders). Thresholds: lab/bench.py, top of file.

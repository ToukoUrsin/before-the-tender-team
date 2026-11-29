# PARTIAL: Germany: council paper on a fire or rescue purchase -> the tender

**Idea.** Fire engines, rescue vehicles and fire stations are voted in council before they are tendered.
**Rule.** If a council paper of a German public body authorises a tender or approves a purchase for the fire brigade or rescue service (vehicle, equipment, station), expect a competition notice of the same body naming that object within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** German council information systems (Ratsinformationssysteme) read through their open OParl interfaces, 41 public bodies

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 2.48 (95% interval 1.05 to 5.85) over a baseline of 9.7%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 77 in the file, 59 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 25%: 15 of 59 (95% interval 16% to 38%) |
| Baseline 1: same organisations, random days away from the signal's own window | 9.7% (organisation level; after the signal: 25%; n=59) |
| Baseline 2: matched organisations without the signal | 1.7% (111 control organisations) |
| Same organisations, same length of time just before the signal | 11% |
| Lift over random days | 2.48 (95% interval 1.05 to 5.85) |
| Lift over matched organisations | 10.33 (95% interval 2.01 to 53.13) |
| Lead time (signal to tender) | median 66.0 days; middle half 19.5 to 250.0; 60% at least 30 days ahead (n=15) |
| Real tenders in scope | 13165; caught 33 (0.2%); missed 13132 |
| Of those in Viran's dataset | 14 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 73 | 12% (9) | 0.2% (21 of 13165) | 2.93 |
| balanced | 365 | 59 | 25% (15) | 0.2% (33 of 13165) | 2.48 |
| wide | 540 | 54 | 26% (14) | 0.4% (50 of 13165) | 1.71 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 59 scoreable signals (need 30)
- PASS **hit rate**: 25%, 95% interval 16% to 38% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 2.48 (95% interval 1.05 to 5.85) over a baseline of 9.7%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 10.33 (95% interval 2.01 to 53.13) over a baseline of 1.7%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 66.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-09-24: before 24% (10 of 41), after 28% (5 of 18)

## Leakage
- Signals with any linked tender: 19. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (13%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-09-24: before 24% (10 of 41), after 28% (5 of 18). Holds.

## Organisations
- 26 organisations in the signals, 26 found as buyers in the corpus (26 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-10-18: Kolpingstadt Kerpen, Überplanmäßige Mittelbereitstellung zur Ersatzbeschaffung von Wechselladerfahrzeug (WLF 26 to.) und Mannschaftstransportfahrzeug (MTF)für die Einheit Kerpen (KERPEN:540.22). [source](https://ratsinfo.stadt-kerpen.de/vorgang/?__=UGhVM0hpd2NXNFdFcExjZcCj3ndOMTakSTwjeAkgTyI)  
  **Predicted** If a council paper of a German public body authorises a tender or approves a purchase for the fire brigade or rescue service (vehicle, equipment, station), expect a competition notice of the same body naming that object within 365 days. Window closes 2023-10-18.  
  **Happened** 2022-12-23, 66 days later: Kolpingstadt Kerpen, Lieferung eines Wechselladerfahrzeuges (WLF 26/6900) nach DIN 14505:2015-01. [ted:723691-2022](https://ted.europa.eu/en/notice/-/detail/723691-2022)
- **Saw** 2024-04-25: Kolpingstadt Kerpen, Prioritätenliste mit Vorhalte- und Umsetzungskonzept für die Ersatzbeschaffung von Einsatzfahrzeugen und feuerwehrtechnischen Gerätschaften für die Feuerwehr der Kolpingstadt Kerpen im Zeitraum von 2027 bis 2035 (KERPEN:148.24). [source](https://ratsinfo.stadt-kerpen.de/vorgang/?__=UGhVM0hpd2NXNFdFcExjZRGZ8q7WM4xvPPiEYxRZBP4)  
  **Predicted** If a council paper of a German public body authorises a tender or approves a purchase for the fire brigade or rescue service (vehicle, equipment, station), expect a competition notice of the same body naming that object within 365 days. Window closes 2025-04-25.  
  **Happened** 2024-12-17, 236 days later: Kolpingstadt Kerpen, Feuerwehrtechnische Gerätschaften als Beladung für ein LF 10 nach DIN 14530. [bkms:23182316](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=23182316)
- **Saw** 2024-10-31: Stadt Jülich, überplanmäßige Bereitstellung von Mitteln im Haushalt 2024 für die Beschaffung von zwei TLF für die Feuerwehren in Mersch und Koslar (JUELICH:279/2024). [source](https://sdnetrim.kdvz-frechen.de/rim4240/vorgang/?__=UGhVM0hpd2NXNFdFcExjZUkTB3WwlHEy4_tUojF-9xg)  
  **Predicted** If a council paper of a German public body authorises a tender or approves a purchase for the fire brigade or rescue service (vehicle, equipment, station), expect a competition notice of the same body naming that object within 365 days. Window closes 2025-10-31.  
  **Happened** 2025-07-30, 272 days later: Stadt Jülich Vergabestelle, TLF Mersch-Pattern und Koslar. [ted:496850-2025](https://ted.europa.eu/en/notice/-/detail/496850-2025)
- **Saw** 2025-02-06: Stadt Castrop-Rauxel, Neubau der Feuer- und Rettungswache Castrop-Rauxel, hier: Start der externen Umsetzung des Vergabeverfahrens (CASTROP-RAUXEL:2025/008). [source](https://castroprauxel.gremien.info/oparl/paper/382001100007)  
  **Predicted** If a council paper of a German public body authorises a tender or approves a purchase for the fire brigade or rescue service (vehicle, equipment, station), expect a competition notice of the same body naming that object within 365 days. Window closes 2026-02-06.  
  **Happened** 2025-02-24, 18 days later: Stadt Castrop-Rauxel, Neubau & Betrieb der Feuer- und Rettungswache Castrop-Rauxel. [ted:120728-2025](https://ted.europa.eu/en/notice/-/detail/120728-2025)
- **Saw** 2025-07-24: Stadt Jülich, Außerplanmäßige Bereitstellung von Mitteln im Haushalt 2025 für die Beschaffung von zwei TLF 3000 für die Feuerwehren Mersch und Koslar. (JUELICH:200/2025). [source](https://sdnetrim.kdvz-frechen.de/rim4240/vorgang/?__=UGhVM0hpd2NXNFdFcExjZcikYn-vzN035O6CxAD025w)  
  **Predicted** If a council paper of a German public body authorises a tender or approves a purchase for the fire brigade or rescue service (vehicle, equipment, station), expect a competition notice of the same body naming that object within 365 days. Window closes 2026-07-24.  
  **Happened** 2025-07-30, 6 days later: Stadt Jülich Vergabestelle, TLF Mersch-Pattern und Koslar. [ted:496850-2025](https://ted.europa.eu/en/notice/-/detail/496850-2025)

Signals with no tender (false alarms): 2023-09-05 Stadt Bad Münstereifel (BAD-MUENSTEREIFEL:1137-XI); 2023-09-26 Stadt Bad Münstereifel (BAD-MUENSTEREIFEL:1137-XI/Z-1); 2024-11-12 Landeshauptstadt Dresden (DRESDEN:V-CB0236/24).
Tenders with no signal (misses): [ted:824567-2026](https://ted.europa.eu/en/notice/-/detail/824567-2026) 2026-11-27; [ted:824811-2026](https://ted.europa.eu/en/notice/-/detail/824811-2026) 2026-11-27; [ted:825486-2026](https://ted.europa.eu/en/notice/-/detail/825486-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-04-09 to 2026-11-27; plus lab/corpus_extra/w4dt-de-national-notices.jsonl (470624 tenders). Thresholds: lab/bench.py, top of file.

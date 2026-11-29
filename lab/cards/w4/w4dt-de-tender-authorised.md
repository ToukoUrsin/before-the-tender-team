# PROVEN: Germany: council paper authorises or prepares a tender -> the tender

**Idea.** Before a larger tender a German council or committee often votes on a paper that authorises the tender, fixes its key points or approves the specification. The paper is public with the meeting agenda.
**Rule.** If a council paper of a German public body authorises or prepares a tender for a named object (title words such as Ausschreibung, Vergabeermächtigung, Eckpunkte, Leistungsverzeichnis), expect a competition notice of the same body naming that object within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** German council information systems (Ratsinformationssysteme) read through their open OParl interfaces, 41 public bodies

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 285 in the file, 220 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 26%: 57 of 220 (95% interval 21% to 32%) |
| Baseline 1: same organisations, random days away from the signal's own window | 12% (organisation level; after the signal: 26%; n=220) |
| Baseline 2: matched organisations without the signal | 0.4% (157 control organisations) |
| Same organisations, same length of time just before the signal | 14% |
| Lift over random days | 2.23 (95% interval 1.46 to 3.41) |
| Lift over matched organisations | 38.33 (95% interval 7.66 to 191.83) |
| Lead time (signal to tender) | median 58.0 days; middle half 21.0 to 146.0; 65% at least 30 days ahead (n=57) |
| Real tenders in scope | 22164; caught 124 (0.6%); missed 22040 |
| Of those in Viran's dataset | 18 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 254 | 17% (42) | 0.3% (76 of 22164) | 3.09 |
| balanced | 365 | 220 | 26% (57) | 0.6% (124 of 22164) | 2.23 |
| wide | 540 | 200 | 28% (57) | 0.7% (165 of 22164) | 1.90 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 220 scoreable signals (need 30)
- PASS **hit rate**: 26%, 95% interval 21% to 32% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.23 (95% interval 1.46 to 3.41) over a baseline of 12%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 38.33 (95% interval 7.66 to 191.83) over a baseline of 0.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 1 of 285 dates are estimates and the file does not say how late the real public day can be (limit 10%)
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 58.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-09-17: before 21% (32 of 154), after 38% (25 of 66)

## Leakage
- Signals with any linked tender: 84. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 5 (8.8%). Signals dated by an archive copy or an estimate: 1. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-09-17: before 21% (32 of 154), after 38% (25 of 66). Holds.

## Organisations
- 38 organisations in the signals, 38 found as buyers in the corpus (38 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-05-31: Stadt Bad Münstereifel, Beschaffung Sportgeräte Heinz-Gerlach-Halle hier: Leistungsverzeichnis (BAD-MUENSTEREIFEL:745-XI). [source](https://ratsinfo.bad-muenstereifel.de/vorgang/?__=UGhVM0hpd2NXNFdFcExjZfga6CBjhgXq9LE__4sZz4A)  
  **Predicted** If a council paper of a German public body authorises or prepares a tender for a named object (title words such as Ausschreibung, Vergabeermächtigung, Eckpunkte, Leistungsverzeichnis), expect a competition notice of the same body naming that object within 365 days. Window closes 2023-05-31.  
  **Happened** 2022-06-21, 21 days later: Stadt Bad Münstereifel, Umrüstung der Innenbeleuchtung der Heinz-Gerlach-Halle auf LED. [bkms:18106088](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=18106088)
- **Saw** 2023-04-18: Stadt Brühl, Ausschreibung „Nahverkehrskonzept Brühl 2024-2030“ (BRUEHL:137/2023). [source](https://ratsinfo.bruehl.de/vorgang/?__=UGhVM0hpd2NXNFdFcExjZZPCxLTjDivp5FJID0DnWs0)  
  **Predicted** If a council paper of a German public body authorises or prepares a tender for a named object (title words such as Ausschreibung, Vergabeermächtigung, Eckpunkte, Leistungsverzeichnis), expect a competition notice of the same body naming that object within 365 days. Window closes 2024-04-17.  
  **Happened** 2023-06-15, 58 days later: Stadt Brühl - Der Bürgermeister, Nahverkehrskonzept. [bkms:20191288](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=20191288)
- **Saw** 2023-05-09: Kreisstadt Bergheim, Erweiterung der Albert-Schweitzer-Schule Einleitung Verhandlungsverfahren mit Teilnahmewettbewerb zur Beauftragung eines Generalplaners (BERGHEIM:207/2023). [source](https://sdnetrim.kdvz-frechen.de/rim4800/vorgang/?__=UGhVM0hpd2NXNFdFcExjZfZJBowSVBpsMRpmwEIeS4c)  
  **Predicted** If a council paper of a German public body authorises or prepares a tender for a named object (title words such as Ausschreibung, Vergabeermächtigung, Eckpunkte, Leistungsverzeichnis), expect a competition notice of the same body naming that object within 365 days. Window closes 2024-05-08.  
  **Happened** 2023-10-02, 146 days later: Kreisstadt Bergheim Der Bürgermeister, Erweiterung Albert-Schweitzer-Grundschule - Generalplaner. [ted:590914-2023](https://ted.europa.eu/en/notice/-/detail/590914-2023)
- **Saw** 2024-07-02: Stadt Bad Münstereifel, Errichtung eines neuen Außenbeckens im eifelbad Hier: Ausschreibung und Auftragsvergabe der Abbrucharbeiten (BAD-MUENSTEREIFEL:518-XI/Z-2). [source](https://ratsinfo.bad-muenstereifel.de/vorgang/?__=UGhVM0hpd2NXNFdFcExjZWal2jMX63BfcgEejfT2xYI)  
  **Predicted** If a council paper of a German public body authorises or prepares a tender for a named object (title words such as Ausschreibung, Vergabeermächtigung, Eckpunkte, Leistungsverzeichnis), expect a competition notice of the same body naming that object within 365 days. Window closes 2025-07-02.  
  **Happened** 2024-07-10, 8 days later: Stadt Bad Münstereifel, Rückbau, Schadstoffsanierung und Baugrube -  Außenbecken eifelbad. [bkms:22378824](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=22378824)
- **Saw** 2024-09-17: Stadt Bad Münstereifel, Vergabe Rechtsberatungsleistungen im Rahmen der Vergabeverfahren des Wiederaufbaus (BAD-MUENSTEREIFEL:1450-XI). [source](https://ratsinfo.bad-muenstereifel.de/vorgang/?__=UGhVM0hpd2NXNFdFcExjZSSlrXgucsBSL2Nmnm2ypCY)  
  **Predicted** If a council paper of a German public body authorises or prepares a tender for a named object (title words such as Ausschreibung, Vergabeermächtigung, Eckpunkte, Leistungsverzeichnis), expect a competition notice of the same body naming that object within 365 days. Window closes 2025-09-17.  
  **Happened** 2025-07-08, 294 days later: Stadt Bad Münstereifel, Rechtsberatungsleistungen Vergabe-, Bau und Vertragsrecht - Planungsvergaben LOS 1. [ted:441145-2025](https://ted.europa.eu/en/notice/-/detail/441145-2025)

Signals with no tender (false alarms): 2024-10-01 Stadt Bad Kreuznach (BAD-KREUZNACH:24/286-1); 2023-11-14 Stadt Brühl (BRUEHL:492/2023); 2023-03-01 Kreis Euskirchen (KREIS-EUSKIRCHEN:D 44/2023).
Tenders with no signal (misses): [ted:824567-2026](https://ted.europa.eu/en/notice/-/detail/824567-2026) 2026-11-27; [ted:824811-2026](https://ted.europa.eu/en/notice/-/detail/824811-2026) 2026-11-27; [ted:825425-2026](https://ted.europa.eu/en/notice/-/detail/825425-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-04-09 to 2026-11-27; plus lab/corpus_extra/w4dt-de-national-notices.jsonl (470624 tenders). Thresholds: lab/bench.py, top of file.

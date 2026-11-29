# PARTIAL: Germany: approval decision in an EIA procedure of a public developer, then its works tender for the same named scheme (TED plus national notices)

**Idea.** When a German public developer receives the approval decision (Planfeststellungsbeschluss or permit) for a scheme that needed an environmental impact assessment, the works tender for the same named scheme follows.
**Rule.** If a German public developer has the approval decision (Entscheidung über die Zulassung) of an EIA procedure entered on the states' EIA portal, expect its call for tenders for works (CPV 45) naming the same scheme on TED or the national notice service within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** UVP-Portal der Länder (uvp-verbund.de), joint EIA portal of the 16 German states

**Verdict: PARTIAL.** fails: hit rate (14%, 95% interval 8.9% to 22% (lower end must reach 10%)); fails: beats the same organisations on random days (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window))

| | |
|---|---|
| Signals | 305 in the file, 104 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 14%: 15 of 104 (95% interval 8.9% to 22%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 0% (415 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 31.00 (95% interval 1.88 to 511.41) |
| Lead time (signal to tender) | median 290.0 days; middle half 145.5 to 519.0; 93% at least 30 days ahead (n=15) |
| Real tenders in scope | 42091; caught 121 (0.3%); missed 41970 |
| Of those in Viran's dataset | 15 in scope, 0 caught |

## What to tune: how long we wait for the works tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 163 | 11% (18) | 0.1% (59 of 42091) | 1.23 |
| balanced | 730 | 104 | 14% (15) | 0.3% (121 of 42091) | n/a |
| wide | 1095 | 60 | 20% (12) | 0.4% (170 of 42091) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 104 scoreable signals (need 30)
- FAIL **hit rate**: 14%, 95% interval 8.9% to 22% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **beats matched organisations without the signal**: lift 31.00 (95% interval 1.88 to 511.41) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 305 of 305 dates are estimates; scored 78 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 290.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-03-07: before 14% (10 of 73), after 16% (5 of 31)

## Leakage
- Signals with any linked tender: 60. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 305. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-03-07: before 14% (10 of 73), after 16% (5 of 31). Holds.

## Organisations
- 154 organisations in the signals, 154 found as buyers in the corpus (154 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-12-13: Staatliches Bauamt Würzburg, Bundesautobahn A 45: Erneuerung der Mainbrücke Mainflingen (Bauwerk BW 253b) (3D183A1D-DC42-425B-AF5F-3C473D1C1B26). [source](https://www.uvp-verbund.de/trefferanzeige?docuuid=3D183A1D-DC42-425B-AF5F-3C473D1C1B26)  
  **Predicted** If a German public developer has the approval decision (Entscheidung über die Zulassung) of an EIA procedure entered on the states' EIA portal, expect its call for tenders for works (CPV 45) naming the same scheme on TED or the national notice service within 730 days. Window closes 2024-12-12.  
  **Happened** 2023-05-03, 141 days later: Die Autobahn GmbH des Bundes - Niederlassung Nordbayern, Ersatzneubau Mainbrücke Mainflingen. [ted:266132-2023](https://ted.europa.eu/en/notice/-/detail/266132-2023)
- **Saw** 2023-01-14: EVS Euregio Verkehrsschienennetz GmbH, Elektrifizierung der Euregiobahn auf der Strecke 2570 zwischen Stolberg-Bahnhof und Herzogenrath-Bahnhof (5FF82748-614D-49D8-AFA8-36DDD2522541). [source](https://www.uvp-verbund.de/trefferanzeige?docuuid=5FF82748-614D-49D8-AFA8-36DDD2522541)  
  **Predicted** If a German public developer has the approval decision (Entscheidung über die Zulassung) of an EIA procedure entered on the states' EIA portal, expect its call for tenders for works (CPV 45) naming the same scheme on TED or the national notice service within 730 days. Window closes 2025-01-13.  
  **Happened** 2023-10-31, 290 days later: EVS Euregio Verkehrsschienennetz, Elektrifizierung der Strecke 2570. [ted:662858-2023](https://ted.europa.eu/en/notice/-/detail/662858-2023)
- **Saw** 2024-04-04: EnBW Energie Baden-Württemberg AG, Errichtung und Betrieb eines Gas- und Dampfturbinenkraftwerks sowie einer Heißwasserkesselanlage (Fuel-Switch-Anlage) der EnBW Energie Baden-Württemberg AG am Standort Altbach/Deizisau (8EA610CB-12F5-4BC6-8DC7-439498B5E991). [source](https://www.uvp-verbund.de/trefferanzeige?docuuid=8ea610cb-12f5-4bc6-8dc7-439498b5e991)  
  **Predicted** If a German public developer has the approval decision (Entscheidung über die Zulassung) of an EIA procedure entered on the states' EIA portal, expect its call for tenders for works (CPV 45) naming the same scheme on TED or the national notice service within 730 days. Window closes 2026-04-04.  
  **Happened** 2024-05-21, 47 days later: EnBW Energie Baden-Württemberg AG, Rahmenverträge zur mechanischen Instandhaltung konventioneller Kraftwerke der EnBW AG. [ted:294987-2024](https://ted.europa.eu/en/notice/-/detail/294987-2024)
- **Saw** 2024-07-13: Landesamt für Straßenbau und Verkehr, Niederlassung Meißen, S 81 - Anbau eines Radweges zwischen Zschauitz und Lenz (A165A759-0A96-4C4E-A331-C79B68472E82). [source](https://www.uvp-verbund.de/trefferanzeige?docuuid=A165A759-0A96-4C4E-A331-C79B68472E82)  
  **Predicted** If a German public developer has the approval decision (Entscheidung über die Zulassung) of an EIA procedure entered on the states' EIA portal, expect its call for tenders for works (CPV 45) naming the same scheme on TED or the national notice service within 730 days. Window closes 2026-07-13.  
  **Happened** 2025-12-03, 508 days later: Landesamt für Straßenbau und Verkehr, Niederlassung Meißen, S 81 Anbau eines Radweges zwischen Zschauitz und Lenz - Los 1 Baumfällungen. [oev:24725096](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=24725096)
- **Saw** 2024-11-19: Landesamt für Straßenbau und Verkehr, Niederlassung Meißen, S 171 Erneuerung von Stützwänden im Bielatal (EF1DE1CF-F0E7-4498-8B96-588B234BF690). [source](https://www.uvp-verbund.de/trefferanzeige?docuuid=ef1de1cf-f0e7-4498-8b96-588b234bf690)  
  **Predicted** If a German public developer has the approval decision (Entscheidung über die Zulassung) of an EIA procedure entered on the states' EIA portal, expect its call for tenders for works (CPV 45) naming the same scheme on TED or the national notice service within 730 days. Window closes 2026-11-19.  
  **Happened** 2026-06-06, 564 days later: Landesamt für Straßenbau und Verkehr, Niederlassung Meißen, S 171 Sanierung der Stützwand 63 in Bahratal, Markersbach. [oev:25432238](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=25432238)

Signals with no tender (false alarms): 2022-12-21 Niedersachsen Ports GmbH & Co. KG (60601FBD-438C-4888-9117-7A49735A2065); 2023-07-14 Mainova AG (431801D8-3925-49A6-AFE0-6A2BEADF2611); 2024-02-13 DEGES Deutsche Einheit Fernstraßenplanungs- und -bau GmbH (8700F56F-167B-4036-BF7F-5E47928E60C3).
Tenders with no signal (misses): [ted:824709-2026](https://ted.europa.eu/en/notice/-/detail/824709-2026) 2026-11-27; [ted:824733-2026](https://ted.europa.eu/en/notice/-/detail/824733-2026) 2026-11-27; [ted:824750-2026](https://ted.europa.eu/en/notice/-/detail/824750-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-12-13 to 2026-11-27; plus lab/corpus_extra/w4pi-de-oev-works.jsonl (256040 tenders). Thresholds: lab/bench.py, top of file.

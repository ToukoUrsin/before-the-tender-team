# PARTIAL: Germany: public display of an EIA approval procedure of a public developer, then its works tender for the same named scheme

**Idea.** When the plans of a public developer (road agency, city, water body, utility) go on public display in a German approval procedure with environmental impact assessment, the works tender for the same named scheme follows.
**Rule.** If a German public developer has the first public display (Auslegung) of an approval procedure with EIA start on the states' EIA portal, expect its call for tenders for works (CPV 45) naming the same scheme on TED within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** UVP-Portal der Länder (uvp-verbund.de), joint EIA portal of the 16 German states

**Verdict: PARTIAL.** fails: hit rate (6.8%, 95% interval 4.3% to 11% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 2.34 (95% interval 0.93 to 5.88) over a baseline of 2.6%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 374 in the file, 249 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 6.8%: 17 of 249 (95% interval 4.3% to 11%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.6% (organisation level; after the signal: 6.5%; n=217) |
| Baseline 2: matched organisations without the signal | 0.1% (400 control organisations) |
| Same organisations, same length of time just before the signal | 1.8% |
| Lift over random days | 2.34 (95% interval 0.93 to 5.88) |
| Lift over matched organisations | 25.00 (95% interval 2.31 to 270.83) |
| Lead time (signal to tender) | median 353.0 days; middle half 218.0 to 568.0; 100% at least 30 days ahead (n=17) |
| Real tenders in scope | 15530; caught 48 (0.3%); missed 15482 |
| Of those in Viran's dataset | 15 in scope, 0 caught |

## What to tune: how long we wait for the works tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 305 | 2.9% (9) | 0.1% (19 of 15530) | 1.10 |
| balanced | 730 | 249 | 6.8% (17) | 0.3% (48 of 15530) | 2.34 |
| wide | 1095 | 197 | 8.6% (17) | 0.5% (73 of 15530) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 249 scoreable signals (need 30)
- FAIL **hit rate**: 6.8%, 95% interval 4.3% to 11% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 2.34 (95% interval 0.93 to 5.88) over a baseline of 2.6%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 25.00 (95% interval 2.31 to 270.83) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 353.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-08-21: before 5.1% (9 of 175), after 11% (8 of 74)

## Leakage
- Signals with any linked tender: 25. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-08-21: before 5.1% (9 of 175), after 11% (8 of 74). Holds.

## Organisations
- 174 organisations in the signals, 174 found as buyers in the corpus (174 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-03-15: AKN Eisenbahn GmbH, Schiene – AKN, Kiel - Schönberger Strand, PFA 2, Kreis Plön (66369A6D-67D7-4DBF-BC7F-24226F2E1782). [source](https://www.uvp-verbund.de/trefferanzeige?docuuid=66369a6d-67d7-4dbf-bc7f-24226f2e1782)  
  **Predicted** If a German public developer has the first public display (Auslegung) of an approval procedure with EIA start on the states' EIA portal, expect its call for tenders for works (CPV 45) naming the same scheme on TED within 730 days. Window closes 2025-03-14.  
  **Happened** 2024-10-11, 576 days later: AKN Eisenbahn GmbH, Rahmenvertrag über Garten-Landschaftsbau. [ted:615284-2024](https://ted.europa.eu/en/notice/-/detail/615284-2024)
- **Saw** 2023-05-02: Landesamt für Straßenbau und Verkehr, Niederlassung Meißen, S 24 Ausbau nördlich Schmannewitz (8A26C289-EA2E-47A6-8D48-120423336989). [source](https://www.uvp-verbund.de/trefferanzeige?docuuid=8a26c289-ea2e-47a6-8d48-120423336989)  
  **Predicted** If a German public developer has the first public display (Auslegung) of an approval procedure with EIA start on the states' EIA portal, expect its call for tenders for works (CPV 45) naming the same scheme on TED within 730 days. Window closes 2025-05-01.  
  **Happened** 2023-12-06, 218 days later: Landesamt für Straßenbau und Verkehr, Niederlassung Leipzig, S 24 Schmannewitz; Los 3: Straßenbau mit Leitungsbau. [ted:740962-2023](https://ted.europa.eu/en/notice/-/detail/740962-2023)
- **Saw** 2023-09-11: Staatliches Bauamt Würzburg, Bundesautobahn A 7: Ersatzneubau der Mainbrücke Marktbreit (Bauwerk 682a) (205EEE7C-236D-4ECA-B0B7-FA5547345E94). [source](https://www.uvp-verbund.de/trefferanzeige?docuuid=205eee7c-236d-4eca-b0b7-fa5547345e94)  
  **Predicted** If a German public developer has the first public display (Auslegung) of an approval procedure with EIA start on the states' EIA portal, expect its call for tenders for works (CPV 45) naming the same scheme on TED within 730 days. Window closes 2025-09-10.  
  **Happened** 2024-08-29, 353 days later: Die Autobahn GmbH des Bundes - NL Nordbayern, Ersatzneubau Mainbrücke Marktbreit BW 682a  (BMP). [ted:518988-2024](https://ted.europa.eu/en/notice/-/detail/518988-2024)
- **Saw** 2024-03-13: Freie Hansestadt Bremen (Stadtgemeinde), Sonstiges Sondervermögen Hafen vertreten durch die Senatorin für Wissenschaft und Häfen, diese vertreten durch die bremenports GmbH &Co. KG, Neubau der Nordmole in Bremerhaven (0EDA162E-BCE9-4F9B-B8F9-AF19613CDEF4). [source](https://www.uvp-verbund.de/trefferanzeige?docuuid=0eda162e-bce9-4f9b-b8f9-af19613cdef4)  
  **Predicted** If a German public developer has the first public display (Auslegung) of an approval procedure with EIA start on the states' EIA portal, expect its call for tenders for works (CPV 45) naming the same scheme on TED within 730 days. Window closes 2026-03-13.  
  **Happened** 2024-05-21, 69 days later: Freie Hansestadt Bremen (Land), Sonstiges Sondervermögen Fischereihafen, vertr.d.d. bremenports GmbH & Co. KG, diese vertreten durch die bremenports Beteiligungs GmbH, diese vertr.d.d. Geschäftsführung, Neubau der Nordmole in Bremerhaven. [ted:294735-2024](https://ted.europa.eu/en/notice/-/detail/294735-2024)
- **Saw** 2024-04-25: DEGES Deutsche Einheit Fernstraßenplanungs- und -bau GmbH, Planfeststellung für den 6-streifigen Ausbau der A 565 zwischen der Anschlussstelle Bonn-Endenich und dem Autobahnkreuz Bonn-Nord in Bonn von Bau - km 10+ 108 bis Bau - km 11+ 900 (DF7F980A-63E4-4BBC-A08C-30485C2BE788). [source](https://www.uvp-verbund.de/trefferanzeige?docuuid=DF7F980A-63E4-4BBC-A08C-30485C2BE788)  
  **Predicted** If a German public developer has the first public display (Auslegung) of an approval procedure with EIA start on the states' EIA portal, expect its call for tenders for works (CPV 45) naming the same scheme on TED within 730 days. Window closes 2026-04-25.  
  **Happened** 2025-11-14, 568 days later: Die Autobahn GmbH des Bundes - NL Rheinland, A565 AS Bonn-Poppelsdorf bis AK Bonn-Nord; Umbau AK Bonn-Nord, Teil 1. [ted:756831-2025](https://ted.europa.eu/en/notice/-/detail/756831-2025)

Signals with no tender (false alarms): 2021-01-04 Berliner Stadtreinigungsbetriebe AöR (995203C0-E169-4AA3-A5A2-1FDC281A971E); 2021-12-13 DEGES Deutsche Einheit Fernstraßenplanungs- und -bau GmbH (BEBAE049-AF22-4976-AC51-00B92D628C11); 2023-07-24 Landesamt für Straßenbau und Verkehr, Niederlassung Meißen (3F3AF024-B971-4B5B-A54A-BAA26CBD8C6A).
Tenders with no signal (misses): [ted:824709-2026](https://ted.europa.eu/en/notice/-/detail/824709-2026) 2026-11-27; [ted:824733-2026](https://ted.europa.eu/en/notice/-/detail/824733-2026) 2026-11-27; [ted:824750-2026](https://ted.europa.eu/en/notice/-/detail/824750-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

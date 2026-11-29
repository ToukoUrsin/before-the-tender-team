# PARTIAL: Germany: approval decision in an EIA procedure of a state road body, then its works tender for the same road and place

**Idea.** Variant of the decision signal restricted to state road bodies and the federal motorway company: after the approval decision for a named road scheme, the works tender for that road and place follows.
**Rule.** If a German state road body has the approval decision of an EIA procedure for a named road scheme entered on the states' EIA portal, expect its call for tenders for works (CPV 45) naming the same road and place on TED within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** UVP-Portal der Länder (uvp-verbund.de), joint EIA portal of the 16 German states

**Verdict: PARTIAL.** fails: hit rate (11%, 95% interval 5.4% to 19% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.62 (95% interval 0.49 to 5.36) over a baseline of 5.9%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 17.00 (95% interval 1.00 to 289.42) over a baseline of 0%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2023-07-11: before 13% (7 of 53), after 4.3% (1 of 23))

| | |
|---|---|
| Signals | 121 in the file, 76 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 11%: 8 of 76 (95% interval 5.4% to 19%) |
| Baseline 1: same organisations, random days away from the signal's own window | 5.9% (organisation level; after the signal: 10%; n=59) |
| Baseline 2: matched organisations without the signal | 0% (81 control organisations) |
| Same organisations, same length of time just before the signal | 0% |
| Lift over random days | 1.62 (95% interval 0.49 to 5.36) |
| Lift over matched organisations | 17.00 (95% interval 1.00 to 289.42) |
| Lead time (signal to tender) | median 218.5 days; middle half 103.8 to 355.8; 100% at least 30 days ahead (n=8) |
| Real tenders in scope | 6774; caught 24 (0.4%); missed 6750 |
| Of those in Viran's dataset | 12 in scope, 0 caught |

## What to tune: how long we wait for the works tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 96 | 9.4% (9) | 0.2% (15 of 6774) | 1.90 |
| balanced | 730 | 76 | 11% (8) | 0.4% (24 of 6774) | 1.62 |
| wide | 1095 | 61 | 20% (12) | 0.5% (35 of 6774) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 76 scoreable signals (need 30)
- FAIL **hit rate**: 11%, 95% interval 5.4% to 19% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.62 (95% interval 0.49 to 5.36) over a baseline of 5.9%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 17.00 (95% interval 1.00 to 289.42) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 121 of 121 dates are estimates; scored 78 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 218.5 days (need 30)
- FAIL **holds after the cut date**: cut 2023-07-11: before 13% (7 of 53), after 4.3% (1 of 23)

## Leakage
- Signals with any linked tender: 20. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 121. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-07-11: before 13% (7 of 53), after 4.3% (1 of 23). Does not hold.

## Organisations
- 27 organisations in the signals, 27 found as buyers in the corpus (27 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-09-21: Landesbetrieb Straßenbau und Verkehr Schleswig-Holstein, B 404, Bau von Überholfahrstreifen zw. der A 1 und A 24, 1. Bauabschnitt, zw. der AS Bargteheide bis ca. 1 km südlich der AS Todendorf/Sprenge (5B67DCA0-581C-4833-BC97-C7F208D4F26C). [source](https://www.uvp-verbund.de/trefferanzeige?docuuid=5B67DCA0-581C-4833-BC97-C7F208D4F26C)  
  **Predicted** If a German state road body has the approval decision of an EIA procedure for a named road scheme entered on the states' EIA portal, expect its call for tenders for works (CPV 45) naming the same road and place on TED within 730 days. Window closes 2023-09-21.  
  **Happened** 2021-10-25, 34 days later: Landesbetrieb Straßenbau und Verkehr Schleswig-Holstein, Ausbau A1 (Bargteheide) u. A24 (Schwarzenbek) 1.-3., 00_25321_070602. [ted:540416-2021](https://ted.europa.eu/en/notice/-/detail/540416-2021)
- **Saw** 2021-12-09: Niedersächsische Landesbehörde für Straßenbau und Verkehr - Geschäftsbereich Nienburg, B 3 Südschnellweg Hannover (C3B43C6F-C3D6-4F79-8351-C263CFA6860F). [source](https://www.uvp-verbund.de/trefferanzeige?docuuid=C3B43C6F-C3D6-4F79-8351-C263CFA6860F)  
  **Predicted** If a German state road body has the approval decision of an EIA procedure for a named road scheme entered on the states' EIA portal, expect its call for tenders for works (CPV 45) naming the same road and place on TED within 730 days. Window closes 2023-12-09.  
  **Happened** 2022-01-21, 43 days later: Niedersächsische Landesbehörde für Straßenbau und Verkehr - Zentrale Geschäftsbereiche, B3|SSW Landwehrkreisel bis DB-Trog - VE 1 - Behelfsbauwerk, Tunnel, Verkehrsanlagen. [ted:31313-2022](https://ted.europa.eu/en/notice/-/detail/31313-2022)
- **Saw** 2022-07-08: Hessen Mobil, Straßen- und Verkehrsmanagement, Heppenheim, B 426 Neubau der Ortsumgehung Ober-Ramstadt Hahn (89C787A4-B810-4ADA-AE11-3EB35B8C7563). [source](https://www.uvp-verbund.de/trefferanzeige?docuuid=89C787A4-B810-4ADA-AE11-3EB35B8C7563)  
  **Predicted** If a German state road body has the approval decision of an EIA procedure for a named road scheme entered on the states' EIA portal, expect its call for tenders for works (CPV 45) naming the same road and place on TED within 730 days. Window closes 2024-07-07.  
  **Happened** 2023-07-25, 382 days later: Hessen Mobil Straßen- und Verkehrsmanagement Heppenheim, B 426 Umlegung OD Ober-Ramstadt / Hahn - KVP. [ted:451765-2023](https://ted.europa.eu/en/notice/-/detail/451765-2023)
- **Saw** 2022-12-13: Staatliches Bauamt Würzburg, Bundesautobahn A 45: Erneuerung der Mainbrücke Mainflingen (Bauwerk BW 253b) (3D183A1D-DC42-425B-AF5F-3C473D1C1B26). [source](https://www.uvp-verbund.de/trefferanzeige?docuuid=3D183A1D-DC42-425B-AF5F-3C473D1C1B26)  
  **Predicted** If a German state road body has the approval decision of an EIA procedure for a named road scheme entered on the states' EIA portal, expect its call for tenders for works (CPV 45) naming the same road and place on TED within 730 days. Window closes 2024-12-12.  
  **Happened** 2023-05-03, 141 days later: Die Autobahn GmbH des Bundes - Niederlassung Nordbayern, Ersatzneubau Mainbrücke Mainflingen. [ted:266132-2023](https://ted.europa.eu/en/notice/-/detail/266132-2023)
- **Saw** 2024-10-03: Landesstraßenbaubehörde Sachsen-Anhalt RB Süd, L 121 OD Coswig (Anhalt) – Ersatzneubau der Brücke über die DB AG (Bauwerk 0012) in der Gemarkung Coswig, Stadt Coswig (Anhalt) im Landkreis Wittenberg (D85CF40A-BB33-4E87-B653-BC61744ED47B). [source](https://www.uvp-verbund.de/trefferanzeige?docuuid=d85cf40a-bb33-4e87-b653-bc61744ed47b)  
  **Predicted** If a German state road body has the approval decision of an EIA procedure for a named road scheme entered on the states' EIA portal, expect its call for tenders for works (CPV 45) naming the same road and place on TED within 730 days. Window closes 2026-10-03.  
  **Happened** 2025-09-15, 347 days later: Landesstraßenbaubehörde Sachsen-Anhalt RB Ost, L 121 OD Coswig (Anhalt) BW 0012 Ersatzneubau über die DB AG. [ted:601289-2025](https://ted.europa.eu/en/notice/-/detail/601289-2025)

Signals with no tender (false alarms): 2021-04-06 Landesamt für Straßenbau und Verkehr, Niederlassung Meißen (72927F50-203B-4A5C-8B7E-3CB0C1E72D02); 2022-08-18 Staatliches Bauamt Würzburg (2D1D2D86-3DE6-41A7-8C0B-49E64933B4DC); 2023-06-13 Landesamt für Straßenbau und Verkehr, Niederlassung Meißen (390861C4-8A40-42A1-AA76-4004106F0CE3).
Tenders with no signal (misses): [ted:824709-2026](https://ted.europa.eu/en/notice/-/detail/824709-2026) 2026-11-27; [ted:824733-2026](https://ted.europa.eu/en/notice/-/detail/824733-2026) 2026-11-27; [ted:824750-2026](https://ted.europa.eu/en/notice/-/detail/824750-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

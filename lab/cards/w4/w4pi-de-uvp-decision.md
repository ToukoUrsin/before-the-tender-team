# PARTIAL: Germany: approval decision in an EIA procedure of a public developer, then its works tender for the same named scheme

**Idea.** When a German public developer receives the approval decision (Planfeststellungsbeschluss or permit) for a scheme that needed an environmental impact assessment, the works tender for the same named scheme follows.
**Rule.** If a German public developer has the approval decision (Entscheidung über die Zulassung) of an EIA procedure entered on the states' EIA portal, expect its call for tenders for works (CPV 45) naming the same scheme on TED within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** UVP-Portal der Länder (uvp-verbund.de), joint EIA portal of the 16 German states

**Verdict: PARTIAL.** fails: hit rate (8.1%, 95% interval 5.0% to 13% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.65 (95% interval 0.60 to 4.54) over a baseline of 3.5%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 305 in the file, 185 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 8.1%: 15 of 185 (95% interval 5.0% to 13%) |
| Baseline 1: same organisations, random days away from the signal's own window | 3.5% (organisation level; after the signal: 6.0%; n=149) |
| Baseline 2: matched organisations without the signal | 0% (349 control organisations) |
| Same organisations, same length of time just before the signal | 1.0% |
| Lift over random days | 1.65 (95% interval 0.60 to 4.54) |
| Lift over matched organisations | 31.00 (95% interval 1.87 to 514.32) |
| Lead time (signal to tender) | median 159.0 days; middle half 85.5 to 364.5; 93% at least 30 days ahead (n=15) |
| Real tenders in scope | 12904; caught 65 (0.5%); missed 12839 |
| Of those in Viran's dataset | 15 in scope, 0 caught |

## What to tune: how long we wait for the works tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 244 | 5.7% (14) | 0.2% (32 of 12904) | 1.86 |
| balanced | 730 | 185 | 8.1% (15) | 0.5% (65 of 12904) | 1.65 |
| wide | 1095 | 141 | 12% (17) | 0.8% (97 of 12904) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 185 scoreable signals (need 30)
- FAIL **hit rate**: 8.1%, 95% interval 5.0% to 13% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.65 (95% interval 0.60 to 4.54) over a baseline of 3.5%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 31.00 (95% interval 1.87 to 514.32) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 305 of 305 dates are estimates; scored 78 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 159.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-09-22: before 7.8% (10 of 129), after 8.9% (5 of 56)

## Leakage
- Signals with any linked tender: 29. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 305. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-09-22: before 7.8% (10 of 129), after 8.9% (5 of 56). Holds.

## Organisations
- 154 organisations in the signals, 154 found as buyers in the corpus (154 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-09-21: Landesbetrieb Straßenbau und Verkehr Schleswig-Holstein, B 404, Bau von Überholfahrstreifen zw. der A 1 und A 24, 1. Bauabschnitt, zw. der AS Bargteheide bis ca. 1 km südlich der AS Todendorf/Sprenge (5B67DCA0-581C-4833-BC97-C7F208D4F26C). [source](https://www.uvp-verbund.de/trefferanzeige?docuuid=5B67DCA0-581C-4833-BC97-C7F208D4F26C)  
  **Predicted** If a German public developer has the approval decision (Entscheidung über die Zulassung) of an EIA procedure entered on the states' EIA portal, expect its call for tenders for works (CPV 45) naming the same scheme on TED within 730 days. Window closes 2023-09-21.  
  **Happened** 2021-10-25, 34 days later: Landesbetrieb Straßenbau und Verkehr Schleswig-Holstein, Ausbau A1 (Bargteheide) u. A24 (Schwarzenbek) 1.-3., 00_25321_070602. [ted:540416-2021](https://ted.europa.eu/en/notice/-/detail/540416-2021)
- **Saw** 2022-01-12: LBM Diez, B 414, Ersatzneubau der Nisterbrücke im Zuge der Bundesstraße Nr. 414 in den Gemarkungen Hachenburg und Nister (31C2ADC4-623D-40CF-B7AC-EAF28E4CDB50). [source](https://www.uvp-verbund.de/trefferanzeige?docuuid=31C2ADC4-623D-40CF-B7AC-EAF28E4CDB50)  
  **Predicted** If a German public developer has the approval decision (Entscheidung über die Zulassung) of an EIA procedure entered on the states' EIA portal, expect its call for tenders for works (CPV 45) naming the same scheme on TED within 730 days. Window closes 2024-01-12.  
  **Happened** 2022-06-20, 159 days later: LBM Diez, B414,5312506,Nisterbrücke. [ted:329023-2022](https://ted.europa.eu/en/notice/-/detail/329023-2022)
- **Saw** 2022-02-16: Niedersächsische Landesbehörde für Straßenbau und Verkehr - Geschäftsbereich Nienburg, Planfeststellungsverfahren für den Neubau der Brücke über die Weser im Zuge der B 215 in den Gemeinden Leese und Stolzenau (85C1186C-C3CF-452A-9B0B-505B6DACAD5C). [source](https://www.uvp-verbund.de/trefferanzeige?docuuid=85C1186C-C3CF-452A-9B0B-505B6DACAD5C)  
  **Predicted** If a German public developer has the approval decision (Entscheidung über die Zulassung) of an EIA procedure entered on the states' EIA portal, expect its call for tenders for works (CPV 45) naming the same scheme on TED within 730 days. Window closes 2024-02-16.  
  **Happened** 2023-03-24, 401 days later: Niedersächsische Landesbehörde für Straßenbau und Verkehr - Geschäftsbereich Nienburg, B215 Ersatzneubau Weserbrücke Stolzenau. [ted:175468-2023](https://ted.europa.eu/en/notice/-/detail/175468-2023)
- **Saw** 2024-04-04: EnBW Energie Baden-Württemberg AG, Errichtung und Betrieb eines Gas- und Dampfturbinenkraftwerks sowie einer Heißwasserkesselanlage (Fuel-Switch-Anlage) der EnBW Energie Baden-Württemberg AG am Standort Altbach/Deizisau (8EA610CB-12F5-4BC6-8DC7-439498B5E991). [source](https://www.uvp-verbund.de/trefferanzeige?docuuid=8ea610cb-12f5-4bc6-8dc7-439498b5e991)  
  **Predicted** If a German public developer has the approval decision (Entscheidung über die Zulassung) of an EIA procedure entered on the states' EIA portal, expect its call for tenders for works (CPV 45) naming the same scheme on TED within 730 days. Window closes 2026-04-04.  
  **Happened** 2024-05-21, 47 days later: EnBW Energie Baden-Württemberg AG, Rahmenverträge zur mechanischen Instandhaltung konventioneller Kraftwerke der EnBW AG. [ted:294987-2024](https://ted.europa.eu/en/notice/-/detail/294987-2024)
- **Saw** 2024-10-03: Landesstraßenbaubehörde Sachsen-Anhalt RB Süd, L 121 OD Coswig (Anhalt) – Ersatzneubau der Brücke über die DB AG (Bauwerk 0012) in der Gemarkung Coswig, Stadt Coswig (Anhalt) im Landkreis Wittenberg (D85CF40A-BB33-4E87-B653-BC61744ED47B). [source](https://www.uvp-verbund.de/trefferanzeige?docuuid=d85cf40a-bb33-4e87-b653-bc61744ed47b)  
  **Predicted** If a German public developer has the approval decision (Entscheidung über die Zulassung) of an EIA procedure entered on the states' EIA portal, expect its call for tenders for works (CPV 45) naming the same scheme on TED within 730 days. Window closes 2026-10-03.  
  **Happened** 2025-09-15, 347 days later: Landesstraßenbaubehörde Sachsen-Anhalt RB Ost, L 121 OD Coswig (Anhalt) BW 0012 Ersatzneubau über die DB AG. [ted:601289-2025](https://ted.europa.eu/en/notice/-/detail/601289-2025)

Signals with no tender (false alarms): 2021-03-30 Freistaat Bayern, vertreten durch Wasserwirtschaftsamt Donauwörth (467C12E2-C038-471B-AC73-D53DD64A0EB9); 2022-09-06 Landesamt für Straßenbau und Verkehr, Niederlassung Meißen (52094E19-6A53-4496-A261-2A9A0742D168); 2023-09-01 MVV Industriepark Gersthofen GmbH (43422D35-E159-4D9B-ABCF-F4B9DED1B019).
Tenders with no signal (misses): [ted:824709-2026](https://ted.europa.eu/en/notice/-/detail/824709-2026) 2026-11-27; [ted:824733-2026](https://ted.europa.eu/en/notice/-/detail/824733-2026) 2026-11-27; [ted:824750-2026](https://ted.europa.eu/en/notice/-/detail/824750-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

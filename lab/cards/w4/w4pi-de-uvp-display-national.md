# PARTIAL: Germany: public display of an EIA approval procedure of a public developer, then its works tender for the same named scheme (TED plus national notices)

**Idea.** When the plans of a public developer (road agency, city, water body, utility) go on public display in a German approval procedure with environmental impact assessment, the works tender for the same named scheme follows.
**Rule.** If a German public developer has the first public display (Auslegung) of an approval procedure with EIA start on the states' EIA portal, expect its call for tenders for works (CPV 45) naming the same scheme on TED or the national notice service within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** UVP-Portal der Länder (uvp-verbund.de), joint EIA portal of the 16 German states

**Verdict: PARTIAL.** fails: beats the same organisations on random days (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window))

| | |
|---|---|
| Signals | 374 in the file, 116 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 16%: 18 of 116 (95% interval 10% to 23%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 0% (421 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 37.00 (95% interval 2.26 to 606.84) |
| Lead time (signal to tender) | median 339.5 days; middle half 172.2 to 478.2; 100% at least 30 days ahead (n=18) |
| Real tenders in scope | 45603; caught 87 (0.2%); missed 45516 |
| Of those in Viran's dataset | 15 in scope, 0 caught |

## What to tune: how long we wait for the works tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 172 | 7.0% (12) | 0.1% (33 of 45603) | 0.78 |
| balanced | 730 | 116 | 16% (18) | 0.2% (87 of 45603) | n/a |
| wide | 1095 | 64 | 20% (13) | 0.3% (131 of 45603) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 116 scoreable signals (need 30)
- PASS **hit rate**: 16%, 95% interval 10% to 23% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **beats matched organisations without the signal**: lift 37.00 (95% interval 2.26 to 606.84) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 339.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-03-25: before 15% (12 of 82), after 18% (6 of 34)

## Leakage
- Signals with any linked tender: 57. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-03-25: before 15% (12 of 82), after 18% (6 of 34). Holds.

## Organisations
- 175 organisations in the signals, 175 found as buyers in the corpus (175 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-02-20: Landesstraßenbaubehörde Sachsen-Anhalt RB Süd, L 121 OD Coswig (Anhalt) – Ersatzneubau der Brücke über die DB AG (Bauwerk 0012) in der Gemarkung Coswig, Stadt Coswig (Anhalt) im Landkreis Wittenberg (D85CF40A-BB33-4E87-B653-BC61744ED47B). [source](https://www.uvp-verbund.de/trefferanzeige?docuuid=d85cf40a-bb33-4e87-b653-bc61744ed47b)  
  **Predicted** If a German public developer has the first public display (Auslegung) of an approval procedure with EIA start on the states' EIA portal, expect its call for tenders for works (CPV 45) naming the same scheme on TED or the national notice service within 730 days. Window closes 2025-02-19.  
  **Happened** 2024-09-13, 571 days later: Landesstraßenbaubehörde Sachsen-Anhalt RB Ost, L 121BW 0012 OD Coswig (Anhalt) Ersatzneubau über die DB AG. [oev:37a66b7d-cd07-4b0a-918d-2458aabcadb7](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=37a66b7d-cd07-4b0a-918d-2458aabcadb7)
- **Saw** 2023-12-04: Ochtumverband, Planfeststellungsbeschluss für Hochwasserschutzmaßnahmen am Klosterbach/Varreler Bäke in der Gemeinde Stuhr (09B4F2E4-62B7-4242-A6EB-371194560247). [source](https://www.uvp-verbund.de/trefferanzeige?docuuid=09b4f2e4-62b7-4242-a6eb-371194560247)  
  **Predicted** If a German public developer has the first public display (Auslegung) of an approval procedure with EIA start on the states' EIA portal, expect its call for tenders for works (CPV 45) naming the same scheme on TED or the national notice service within 730 days. Window closes 2025-12-03.  
  **Happened** 2025-03-18, 470 days later: Ochtumverband, Vergabe von Generalplanungsleistungen. [ted:172785-2025](https://ted.europa.eu/en/notice/-/detail/172785-2025)
- **Saw** 2024-03-01: Landeshauptstadt Magdeburg Eigenbetrieb Städtischer Abfallwirtschaftsbetrieb, Planfeststellungsverfahren - Erweiterung der Deponie DK II Hängelsberge (D119E939-F620-4D2A-83E2-EDDFF62021C7). [source](https://www.uvp-verbund.de/trefferanzeige?docuuid=d119e939-f620-4d2a-83e2-eddff62021c7)  
  **Predicted** If a German public developer has the first public display (Auslegung) of an approval procedure with EIA start on the states' EIA portal, expect its call for tenders for works (CPV 45) naming the same scheme on TED or the national notice service within 730 days. Window closes 2026-03-01.  
  **Happened** 2025-01-29, 334 days later: Landeshauptstadt Magdeburg Eigenbetrieb Städtischer Abfallwirtschaftsbetrieb, „Umsetzung der aeroben In-Situ-Stabilisierung“ auf der Deponie Hängelsberge. [oev:22bb45c8-5379-4747-9f3a-7aa7225e788a](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=22bb45c8-5379-4747-9f3a-7aa7225e788a)
- **Saw** 2024-03-13: Freie Hansestadt Bremen (Stadtgemeinde), Sonstiges Sondervermögen Hafen vertreten durch die Senatorin für Wissenschaft und Häfen, diese vertreten durch die bremenports GmbH &Co. KG, Neubau der Nordmole in Bremerhaven (0EDA162E-BCE9-4F9B-B8F9-AF19613CDEF4). [source](https://www.uvp-verbund.de/trefferanzeige?docuuid=0eda162e-bce9-4f9b-b8f9-af19613cdef4)  
  **Predicted** If a German public developer has the first public display (Auslegung) of an approval procedure with EIA start on the states' EIA portal, expect its call for tenders for works (CPV 45) naming the same scheme on TED or the national notice service within 730 days. Window closes 2026-03-13.  
  **Happened** 2024-05-21, 69 days later: Freie Hansestadt Bremen (Land), Sonstiges Sondervermögen Fischereihafen, vertr.d.d. bremenports GmbH & Co. KG, diese vertreten durch die bremenports Beteiligungs GmbH, diese vertr.d.d. Geschäftsführung, Neubau der Nordmole in Bremerhaven. [ted:294735-2024](https://ted.europa.eu/en/notice/-/detail/294735-2024)
- **Saw** 2024-07-15: Hessen Mobil Straßen- und Verkehrsmanagement Marburg, Ersatzneubau der Brücke Gräveneck einschl. Abbruch des vorhandenen Brückenbauwerks auf der freien Strecke zwischen Runkel / Wirbelau und Weinbach / Gräveneck im Zuge der L 3452 2. Planänderung (AD5B6786-A4BC-4C9F-BE13-91C3E141F280). [source](https://www.uvp-verbund.de/trefferanzeige?docuuid=ad5b6786-a4bc-4c9f-be13-91c3e141f280)  
  **Predicted** If a German public developer has the first public display (Auslegung) of an approval procedure with EIA start on the states' EIA portal, expect its call for tenders for works (CPV 45) naming the same scheme on TED or the national notice service within 730 days. Window closes 2026-07-15.  
  **Happened** 2024-12-19, 157 days later: Hessen Mobil Dillenburg, L3452 UFLahn und DB Gräveneck Rodungsarbeiten. [oev:23181838](https://oeffentlichevergabe.de/ui/de/search/details?noticeId=23181838)

Signals with no tender (false alarms): 2022-12-20 Müllheizkraftwerk Kassel GmbH (3B4081D9-675C-4D5F-805E-D28206E82A3D); 2023-08-14 Landesbetrieb Straßenbau NRW - Regionalniederlassung Niederrhein (23AAFAE8-A471-4FB0-B58F-D8A09E6EAE61); 2024-02-12 Stadt Osterode am Harz (56E66BCA-FBA9-47D3-8600-5FA34B1C78AA).
Tenders with no signal (misses): [ted:824709-2026](https://ted.europa.eu/en/notice/-/detail/824709-2026) 2026-11-27; [ted:824733-2026](https://ted.europa.eu/en/notice/-/detail/824733-2026) 2026-11-27; [ted:824750-2026](https://ted.europa.eu/en/notice/-/detail/824750-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-12-13 to 2026-11-27; plus lab/corpus_extra/w4pi-de-oev-works.jsonl (256040 tenders). Thresholds: lab/bench.py, top of file.
